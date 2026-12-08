#!/usr/bin/env python3
"""Traduction automatique de tousprets.fr en EN / ES / DE (Gemini, palier gratuit).

Étape 1 « traduire » : traduit au plus MAX_PAGES pages manquantes (ou dont le
source français a changé) et range le HTML brut dans _outils/i18n/cache/<lang>/.
Étape 2 « construire » : régénère en/, es/, de/ depuis le cache (chemins, canonical,
hreflang, sélecteur de langue à drapeaux), ajoute hreflang + sélecteur aux pages
françaises déjà traduites, et écrit sitemap-i18n.xml.

Usage : python3 _outils/i18n/traduire.py [traduire|construire|tout]
Variables : GEMINI_API_KEY, GEMINI_MODEL (défaut gemini-flash-latest), MAX_PAGES (défaut 40).
"""
import functools, hashlib, json, os, re, sys, time, urllib.request, urllib.error
from pathlib import Path
print = functools.partial(print, flush=True)

RACINE = Path(__file__).resolve().parents[2]
CACHE = RACINE / "_outils/i18n/cache"
ETAT = RACINE / "_outils/i18n/etat.json"
SITE = "https://tousprets.fr/"
LANGUES = {"en": "English", "es": "Español", "de": "Deutsch"}
NOMS_LANGUE = {"en": "English (international audience)", "es": "Spanish (Spain)", "de": "German (Germany)"}
OG = {"fr": "fr_FR", "en": "en_GB", "es": "es_ES", "de": "de_DE"}
# Pages juridiques/techniques propres à la France : non traduites.
EXCLUS = {"mentions-legales.html", "confidentialite.html", "privacy.html", "licence-visuels.html"}

PROMPT = """You are a professional translator for a French civil-protection website (crisis preparedness, first aid).
Translate the HTML document below from French into {lang}.

STRICT RULES:
- Return ONLY the complete HTML document, from <!DOCTYPE html> to </html>, no markdown fences, no comments.
- Keep EVERY tag, attribute name, class, id, href, src, data-* value, inline script and style EXACTLY as they are.
- Translate: visible text, <title>, meta description, og:title/og:description, twitter:* text, and the values of alt, title, aria-label, placeholder attributes.
- Inside <script type="application/ld+json">, translate only human-readable string values (name, text, description, headline...); never URLs, @type, @id or keys. Keep valid JSON.
- Do not translate other <script> contents.
- Medical and safety content must stay exactly faithful: same quantities, doses, durations, phone numbers (15, 17, 18, 112, 114, 119...). Never add or remove advice.
- Keep French proper names of institutions (SGDSN, Météo-France, Enedis, préfecture...) and add a short explanation in parentheses only the first time if needed.
- Natural, clear, plain {lang}, as a native civil-protection writer would write it.

HTML:
"""


def charger_etat():
    return json.loads(ETAT.read_text()) if ETAT.exists() else {}


def pages_sources():
    return sorted(p.name for p in RACINE.glob("*.html") if p.name not in EXCLUS)


def empreinte(nom):
    return hashlib.sha1((RACINE / nom).read_bytes()).hexdigest()[:12]


def appeler_gemini(html, lang):
    cle = os.environ["GEMINI_API_KEY"]
    modele = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{modele}:generateContent"
    corps = {
        "contents": [{"parts": [{"text": PROMPT.format(lang=NOMS_LANGUE[lang]) + html}]}],
        "generationConfig": {"temperature": 0.2, "maxOutputTokens": 65536, "thinkingConfig": {"thinkingBudget": 0}},
    }
    req = urllib.request.Request(url, data=json.dumps(corps).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": cle})
    with urllib.request.urlopen(req, timeout=600) as r:
        rep = json.load(r)
    cand = rep.get("candidates", [{}])[0]
    texte = "".join(p.get("text", "") for p in cand.get("content", {}).get("parts", []))
    return re.sub(r"^```(?:html)?\s*|\s*```\s*$", "", texte.strip())


def valide(src, out):
    if not out.lstrip().lower().startswith("<!doctype html") or not out.rstrip().endswith("</html>"):
        return "document incomplet"
    a, b = src.count("<"), out.count("<")
    if abs(a - b) > max(10, a * 0.02):
        return f"balises {a} -> {b}"
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', out, re.S):
        try:
            json.loads(m.group(1))
        except ValueError:
            return "JSON-LD invalide"
    return None


def traduire():
    etat = charger_etat()
    restant = int(os.environ.get("MAX_PAGES", "40"))
    a_faire = [(n, l) for n in pages_sources() for l in LANGUES
               if etat.get(f"{l}/{n}") != empreinte(n)]
    print(f"{len(a_faire)} traductions restantes, {restant} dans ce passage")
    erreurs_quota = 0
    for nom, lang in a_faire:
        if restant <= 0:
            break
        src = (RACINE / nom).read_text(encoding="utf-8")
        try:
            out = appeler_gemini(src, lang)
        except urllib.error.HTTPError as e:
            print(f"  {lang}/{nom} : HTTP {e.code}")
            if e.code in (500, 502, 503, 504):
                time.sleep(30)  # surcharge passagère : réessayée au prochain passage
            if e.code == 429:
                erreurs_quota += 1
                if erreurs_quota >= 3:
                    print("  quota du jour atteint, reprise au prochain passage")
                    break
                time.sleep(65)
            continue
        except Exception as e:  # réseau, délai
            print(f"  {lang}/{nom} : {e}")
            continue
        pb = valide(src, out)
        if pb:
            print(f"  {lang}/{nom} : rejetée ({pb})")
            continue
        (CACHE / lang).mkdir(parents=True, exist_ok=True)
        (CACHE / lang / nom).write_text(out, encoding="utf-8")
        etat[f"{lang}/{nom}"] = empreinte(nom)
        ETAT.write_text(json.dumps(etat, indent=0, sort_keys=True))
        restant -= 1
        print(f"  ok {lang}/{nom}")
        time.sleep(7)  # reste sous ~10 requêtes/minute


# ---------- construction ----------

DRAPEAUX = {
    "fr": '<svg viewBox="0 0 3 2" width="22" height="15" aria-hidden="true"><path fill="#002395" d="M0 0h1v2H0z"/><path fill="#fff" d="M1 0h1v2H1z"/><path fill="#ED2939" d="M2 0h1v2H2z"/></svg>',
    "en": '<svg viewBox="0 0 60 30" width="22" height="15" aria-hidden="true"><path fill="#012169" d="M0 0h60v30H0z"/><path stroke="#fff" stroke-width="6" d="m0 0 60 30m0-30L0 30"/><path stroke="#C8102E" stroke-width="2" d="m0 0 60 30m0-30L0 30"/><path stroke="#fff" stroke-width="10" d="M30 0v30M0 15h60"/><path stroke="#C8102E" stroke-width="6" d="M30 0v30M0 15h60"/></svg>',
    "es": '<svg viewBox="0 0 3 2" width="22" height="15" aria-hidden="true"><path fill="#AA151B" d="M0 0h3v2H0z"/><path fill="#F1BF00" d="M0 .5h3v1H0z"/></svg>',
    "de": '<svg viewBox="0 0 5 3" width="22" height="15" aria-hidden="true"><path d="M0 0h5v1H0z"/><path fill="#DD0000" d="M0 1h5v1H0z"/><path fill="#FFCE00" d="M0 2h5v1H0z"/></svg>',
}
NOMS = {"fr": "Français", **LANGUES}
LIBELLE = {"fr": "Langue", "en": "Language", "es": "Idioma", "de": "Sprache"}


def url_page(lang, nom):
    chemin = "" if nom == "index.html" else nom
    return SITE + (chemin if lang == "fr" else f"{lang}/{chemin}")


def selecteur(lang_courante, nom, dispo):
    items = []
    for l in ["fr", "en", "es", "de"]:
        if l not in dispo:
            continue
        cur = ' aria-current="true"' if l == lang_courante else ""
        items.append(f'<li><a href="{url_page(l, nom)}" hreflang="{l}" lang="{l}"{cur}>{DRAPEAUX[l]}<span>{NOMS[l]}</span></a></li>')
    return (f'<!--i18n-sel--><details class="lang-sel"><summary aria-label="{LIBELLE[lang_courante]} : {NOMS[lang_courante]}">'
            f'{DRAPEAUX[lang_courante]}<span class="lang-cur">{lang_courante.upper()}</span></summary>'
            f'<ul>{"".join(items)}</ul></details><!--/i18n-sel-->')


def bloc_hreflang(nom, dispo):
    lignes = [f'<link rel="alternate" hreflang="{l}" href="{url_page(l, nom)}">' for l in ["fr", "en", "es", "de"] if l in dispo]
    lignes.append(f'<link rel="alternate" hreflang="x-default" href="{url_page("fr", nom)}">')
    return "<!--i18n-hl-->" + "".join(lignes) + "<!--/i18n-hl-->"


def poser(html, nom, lang, dispo):
    html = re.sub(r"<!--i18n-hl-->.*?<!--/i18n-hl-->", "", html, flags=re.S)
    html = re.sub(r"<!--i18n-sel-->.*?<!--/i18n-sel-->", "", html, flags=re.S)
    html = re.sub(r'(<link rel="canonical"[^>]*>)', lambda m: m.group(1) + bloc_hreflang(nom, dispo), html, count=1)
    sel = selecteur(lang, nom, dispo)
    if 'class="nav-sos"' in html:
        html = html.replace('<a class="nav-sos"', sel + '<a class="nav-sos"', 1)
    else:
        html = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + sel.replace('class="lang-sel"', 'class="lang-sel lang-fixe"'), html, count=1)
    return html


ATTR = re.compile(r'(\s(?:href|src|action|poster|data-src)=")([^"]*)(")')
SRCSET = re.compile(r'(\ssrcset=")([^"]*)(")')


def reecrire_liens(html, lang, traduites):
    def fix(url):
        if not url or re.match(r"^(?:[a-z]+:|#|/|//)", url):
            return url
        chemin, _, reste = url.partition("#")
        chemin_seul, _, req = chemin.partition("?")
        base = chemin_seul[2:] if chemin_seul.startswith("./") else chemin_seul
        if base in ("", "index.html") and "index.html" in traduites:
            return url  # accueil de la même langue
        if base.endswith(".html") and base in traduites:
            return url  # page traduite : rester dans /<lang>/
        return "../" + url[2:] if url.startswith("./") else "../" + url

    html = ATTR.sub(lambda m: m.group(1) + fix(m.group(2)) + m.group(3), html)
    html = SRCSET.sub(lambda m: m.group(1) + ", ".join(
        fix(p.strip().split(" ")[0]) + (" " + " ".join(p.strip().split(" ")[1:]) if " " in p.strip() else "")
        for p in m.group(2).split(",")) + m.group(3), html)
    # la recherche, le service worker et nav.js chargent des chemins relatifs : on fixe une base pour le JS
    return html


def construire():
    dispo_par_page = {}
    for lang in LANGUES:
        for f in (CACHE / lang).glob("*.html") if (CACHE / lang).exists() else []:
            dispo_par_page.setdefault(f.name, {"fr"}).add(lang)
    total = 0
    for lang in LANGUES:
        dossier = RACINE / lang
        dossier.mkdir(exist_ok=True)
        traduites = {n for n, d in dispo_par_page.items() if lang in d}
        for nom in traduites:
            html = (CACHE / lang / nom).read_text(encoding="utf-8")
            html = re.sub(r'<html lang="[^"]*"', f'<html lang="{lang}"', html, count=1)
            html = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url_page(lang, nom), html, count=1)
            html = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url_page(lang, nom), html, count=1)
            html = re.sub(r'(<meta property="og:locale" content=")[^"]*', lambda m: m.group(1) + OG[lang], html, count=1)
            html = html.replace('"inLanguage": "fr-FR"', f'"inLanguage": "{lang}"')
            html = reecrire_liens(html, lang, traduites)
            html = poser(html, nom, lang, dispo_par_page[nom])
            (dossier / nom).write_text(html, encoding="utf-8")
            total += 1
        # retire les pages qui ne sont plus dans le cache
        for f in dossier.glob("*.html"):
            if f.name not in traduites:
                f.unlink()
    # pages françaises : hreflang + sélecteur
    for nom, dispo in dispo_par_page.items():
        p = RACINE / nom
        if p.exists():
            p.write_text(poser(p.read_text(encoding="utf-8"), nom, "fr", dispo), encoding="utf-8")
    # sitemap des versions traduites
    jour = time.strftime("%Y-%m-%d")
    urls = [f"  <url><loc>{url_page(l, n)}</loc><lastmod>{jour}</lastmod></url>"
            for n, d in sorted(dispo_par_page.items()) for l in sorted(d - {"fr"})]
    (RACINE / "sitemap-i18n.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    rob = RACINE / "robots.txt"
    t = rob.read_text()
    if "sitemap-i18n.xml" not in t:
        rob.write_text(t.rstrip() + "\nSitemap: https://tousprets.fr/sitemap-i18n.xml\n")
    print(f"{total} pages traduites construites, {len(dispo_par_page)} pages françaises reliées")


if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) > 1 else "tout"
    if action in ("traduire", "tout"):
        traduire()
    if action in ("construire", "tout"):
        construire()
