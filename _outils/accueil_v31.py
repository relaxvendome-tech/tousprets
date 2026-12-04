#!/usr/bin/env python3
"""accueil_v31.py — la liste du stock (comme dans l'appli) sur l'accueil + menu de l'appli en haut. Idempotent.

Usage : python3 accueil_v31.py /chemin/du/site   (lancé en fin de chaîne par redesign.py, après accueil_v30)

1. Appli (app-v19.json) : ajoute à « Santé & hygiène » la sciure / litière pour chat (toilettes sèches,
   animaux) et les sacs poubelle épais ; recalcule l'empreinte du chargeur (app-v19.json?v=…).
2. Accueil : menu de l'appli en haut de l'écran d'accueil (Ma préparation, Checklist 72 h, Stock, Foyer,
   Contacts, Voisins, Par situation, Bons réflexes, Mode exercice, Tous les guides).
3. Accueil : la checklist « Pour 3 jours » (k72) et l'aperçu eau/repas sont remplacés par la liste
   complète de l'écran Stock (durée 72 h → 3 mois, préférence alimentaire, toutes les catégories,
   eau, santé & hygiène, équipement, compteurs − / +, cibles). Mêmes clés localStorage que l'appli :
   les deux restent synchronisées dans les deux sens. Le foyer de l'accueil règle le foyer de l'appli.
"""
import hashlib, html, json, math, os, re, subprocess, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "."
IDX = os.path.join(SITE, "index.html")
APP = os.path.join(SITE, "app-v19.json")
ICONS = "/home/claude/icons/node_modules/lucide-static/icons"

NEW_HEALTH = [
    "  {name:'Sciure ou litière pour chat (toilettes sèches, animaux)', unit:'sacs', target:1, perWeek:true},",
    "  {name:'Sacs poubelle épais (toilettes sèches, déchets)', unit:'rouleaux', target:1, perWeek:true}",
]
NEW_GEAR = [
    "  {name:'Sifflet (se signaler aux secours)', unit:'unités', target:1},",
    "  {name:'Pastilles de purification de l’eau', unit:'boîtes', target:1},",
    "  {name:'Ruban adhésif large (calfeutrer portes et fenêtres)', unit:'rouleaux', target:1}",
]
DUR = [(3, "72 h", "72 heures"), (7, "1 semaine", "1 semaine"), (14, "2 semaines", "2 semaines"),
       (30, "1 mois", "1 mois"), (90, "3 mois", "3 mois")]
DIETS = [("", "Aucune préférence"), ("halal", "Halal"), ("sans-porc", "Sans porc"), ("vege", "Végétarien")]
E = html.escape


# ---------------------------------------------------------------- 1. appli
def patch_app():
    raw = open(APP, encoding="utf-8").read()
    d = json.loads(raw)
    t = d["js"][0]["t"]
    if "Sciure ou litière pour chat" not in t:
        a = t.index("const HEALTH_ITEMS = [")
        b = t.index("];", a)
        body = t[a:b].rstrip()
        t = t[:a] + body + ",\n" + "\n".join(NEW_HEALTH) + "\n" + t[b:]
        d["js"][0]["t"] = t
    if "Sifflet (se signaler aux secours)" not in t:
        a = t.index("const GEAR_ITEMS = [")
        b = t.index("];", a)
        t = t[:a] + t[a:b].rstrip() + ",\n" + "\n".join(NEW_GEAR) + "\n" + t[b:]
        d["js"][0]["t"] = t
    payload = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
    if payload != raw:
        open(APP, "w", encoding="utf-8").write(payload)
    h = hashlib.md5(payload.encode("utf-8")).hexdigest()[:10]
    s = open(IDX, encoding="utf-8").read()
    s2 = re.sub(r"app-v19\.json\?v=[0-9a-f]{10}", "app-v19.json?v=" + h, s)
    if s2 != s:
        open(IDX, "w", encoding="utf-8").write(s2)
    # données du stock, lues dans le code même de l'appli (une seule source)
    a = t.index("const FOOD_CATEGORIES")
    b = t.index("/* ================= STORAGE HELPERS")
    js = t[a:b] + "\nprocess.stdout.write(JSON.stringify({F:FOOD_CATEGORIES,H:HEALTH_ITEMS,G:GEAR_ITEMS}));"
    out = subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


# ---------------------------------------------------------------- 2. menu
def icon(name):
    p = os.path.join(ICONS, name + ".svg")
    if not os.path.exists(p):
        return ""
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S).strip()
    s = re.sub(r'\s(width|height)="\d+"', ' \\1="20"', s)
    s = s.replace("<svg", '<svg aria-hidden="true" focusable="false"', 1)
    s = re.sub(r'\sclass="[^"]*"', ' class="v31-ic"', s, count=1)
    return re.sub(r"\s+", " ", s)




MENU = [
    ("#app-start", "prep", "clipboard-check", "Ma préparation"),
    ("#screen-scenarios", "kit", "list-checks", "Checklist 72 h"),
    ("#screen-profils", "profils", "users", "Mon foyer"),
    ("#screen-contacts", "contacts", "phone", "Contacts"),
    ("#screen-guides", "guides", "compass", "Bons réflexes"),
    ("tous-les-guides.html", None, "book-open", "Guides"),
]


def menu_html():
    lis = []
    for href, go, ic, lab in MENU:
        at = f' data-v14go="{go}"' if go else ""
        lis.append(f'<li><a href="{href}"{at}>{icon(ic)}<span>{lab}</span></a></li>')
    return ('<!--v31-menu--><nav class="v31-menu" aria-label="Menu de l’application"><ul role="list">'
            + "".join(lis) + "</ul></nav><!--/v31-menu-->")


# ---------------------------------------------------------------- 3. liste du stock (rendu serveur = état par défaut)
def fmt(v):
    return (("%.1f" % v).rstrip("0").rstrip(".")) if isinstance(v, float) else str(v)


def scaled(pp, unit, hh, days):
    raw = pp * hh * days / 14
    return math.ceil(raw * 10 - 1e-9) / 10 if unit in ("kg", "litres") else max(1, math.ceil(raw - 1e-9))


def row(name, unit, key, kind):
    lab = E(name)
    return (f'<div class="inv-item v31-row"><div><div class="name">{lab}</div><div class="unit">{unit}</div></div>'
            f'<div class="stepper"><button type="button" data-t="{kind}" data-key="{E(key)}" data-act="dec" aria-label="Un de moins : {lab}">−</button>'
            f'<div class="val low-val">0</div>'
            f'<button type="button" data-t="{kind}" data-key="{E(key)}" data-act="inc" aria-label="Un de plus : {lab}">+</button></div></div>')


TIP_H = ('<p class="v31-tip">Toilettes sèches : un seau, des sacs poubelle épais et une poignée de sciure ou de litière après chaque passage. '
         '<a href="toilettes-seches-hygiene-sans-eau.html">Le guide</a> · <a href="trousse-de-secours-kit-urgence.html">Composer sa trousse</a></p>')
TIP_G = ('<p class="v31-tip v31-tipw">Réchaud, barbecue et groupe électrogène : jamais à l’intérieur (monoxyde de carbone). '
         '<a href="groupe-electrogene-securite.html">Les règles</a></p>')
TIP_F = ('<p class="v31-tip">Sans courant ni gaz, il faut pouvoir manger froid : conserves et aliments sans cuisson. '
         '<a href="aliments-sans-cuisson-kit-urgence.html">Voir la liste des aliments sans cuisson</a></p>')


def det(gid, icon_, label, rows, tot, tip=""):
    return (f'<details class="v31-d" data-g="{gid}"><summary><span class="v31-di" aria-hidden="true">{icon_}</span>'
            f'<span class="v31-dn">{E(label)}</span><span class="v31-dc">0/{tot}</span></summary>'
            f'<div class="v31-card">{rows}</div>{tip}</details>')


def groups_html(D, hh, days):
    out = []
    for cat in D["F"]:
        if cat.get("diet") == "vegeOnly":
            continue
        rows = "".join(row(it["name"], f'{E(it["unit"])} · cible {fmt(scaled(it["perPerson"], it["unit"], hh, days))}',
                           f'{cat["id"]}::{it.get("k") or it["name"]}', "f") for it in cat["items"])
        out.append(det(cat["id"], cat["icon"], cat["label"], rows, len(cat["items"])))
    out.append(TIP_F)
    for gid, ic, lab, items, tip in (("healthBlock", "🩹", "Santé & hygiène", D["H"], TIP_H),
                                     ("gearBlock", "🔦", "Équipement", D["G"], TIP_G)):
        rows = "".join(row(it["name"], f'{E(it["unit"])} · cible {max(1, math.ceil(days / 7)) if it.get("perWeek") else it["target"]}',
                           f"{gid}_{i}", "s") for i, it in enumerate(items))
        out.append(det(gid, ic, lab, rows, len(items), tip))
    return "".join(out)


def stock_html(D, hh=2, days=3):
    chips = "".join(f'<button type="button" class="v31-chip" data-days="{d}" aria-pressed="{"true" if d == days else "false"}">{lab}</button>'
                    for d, lab, _ in DUR)
    opts = "".join(f'<option value="{v}">{l}</option>' for v, l in DIETS)
    tot = 1 + sum(len(c["items"]) for c in D["F"] if c.get("diet") != "vegeOnly") + len(D["H"]) + len(D["G"])
    water = row("Eau potable", f"litres · cible {hh * 2 * days} L (2 L par personne et par jour)", "eau", "w")
    return ('<!--v31-stock--><section class="v31-stock" id="v31-stock" aria-labelledby="v31T">\n'
            '<span id="checklist-72h" class="v31-anchor" data-on="1"></span><div class="v31-top"><h3 id="v31T">Cochez ce que vous avez</h3>\n'
            f'<p class="v31-sum" aria-live="polite"><b data-v31="done">0</b> / <b data-v31="tot">{tot}</b> · <span data-v31="for">{hh} personnes · 72 h</span></p>'
            '<div class="v31-bar" aria-hidden="true"><span></span></div></div>\n'
            f'<div class="v31-chips" role="group" aria-label="Durée du stock">{chips}</div>\n'
            '<p class="v31-warn" role="note">N’achetez que ce que vous aimez et avez l’habitude de manger.</p>\n'
            f'<div class="v31-card v31-water" data-v31="water">{water}</div>\n'
            '<p class="v31-tip">L’eau d’abord : 6 L par personne pour 72 h, l’hygiène en plus. <a href="combien-eau-stocker-par-personne.html">Le guide</a></p>\n'
            f'<p class="v31-diet"><label for="v31diet">Alimentation</label> <select id="v31diet">{opts}</select></p>\n'
            f'<div data-v31="groups">{groups_html(D, hh, days)}</div>\n'
            '</section><!--/v31-stock-->')


CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "accueil_v31.css"), encoding="utf-8").read()
JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "accueil_v31.js"), encoding="utf-8").read()

V22_HOOK = ("window.tpV22=function(o){if(o)for(var k in st)if(o[k]!=null&&isFinite(+o[k]))st[k]=Math.max(min[k],Math.min(max[k],+o[k]));"
            "draw();return {a:st.a,e:st.e,b:st.b,p:st.p};};\n")


def patch_home(D):
    s = open(IDX, encoding="utf-8").read()
    o = s
    # menu en haut de l'écran d'accueil
    s = re.sub(r"\n?<!--v31-menu-->.*?<!--/v31-menu-->", "", s, flags=re.S)
    s = s.replace('<section class="screen active" id="screen-home">',
                  '<section class="screen active" id="screen-home">\n' + menu_html(), 1)
    # aperçu eau/repas et résumé sous le foyer : doublons de la liste, retirés
    s = re.sub(r'\s*<ul class="v30-apercu"[^>]*>.*?</ul>', "", s, count=1, flags=re.S)
    s = re.sub(r'<ul class="v22-res"[^>]*>.*?</ul>\s*', "", s, count=1, flags=re.S)
    if "function anim(el,to){if(!el)return;" not in s:
        s = s.replace("function anim(el,to){var from", "function anim(el,to){if(!el)return;var from", 1)
    # checklist k72 (3 jours, cases à cocher) → liste du stock
    blk = stock_html(D)
    if "<!--v31-stock-->" in s:
        s = re.sub(r"<!--v31-stock-->.*?<!--/v31-stock-->", lambda m: blk, s, count=1, flags=re.S)
    else:
        s, n = re.subn(r'<div class="k72" id="checklist-72h".*?<!--/k72--></div>', lambda m: blk, s, count=1, flags=re.S)
        if not n:
            s = s.replace('<p class="v22-cta">', blk + '<p class="v22-cta">', 1)
    # foyer de l'accueil réglable depuis le script v31
    if "window.tpV22=" not in s:
        s = s.replace(" if(calc){calc.addEventListener('click',function(e){var b=e.target.closest('.v22-b')",
                      " " + V22_HOOK + " if(calc){calc.addEventListener('click',function(e){var b=e.target.closest('.v22-b')", 1)
    # CSS + JS (juste après le script v22, avant le chargeur de l'appli)
    s = re.sub(r'<style id="v31-css">.*?</style>\s*', "", s, flags=re.S)
    s = re.sub(r'<script id="v31-js">.*?</script>\s*', "", s, flags=re.S)
    data = json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    tips = json.dumps({"F": TIP_F, "healthBlock": TIP_H, "gearBlock": TIP_G}, ensure_ascii=False).replace("</", "<\\/")
    js = JS.replace("__DATA__", data).replace("__TIPS__", tips)
    i = s.index("</script>", s.index('<script id="v22-js">')) + len("</script>")
    s = s[:i] + '\n<style id="v31-css">' + CSS + '</style>\n<script id="v31-js">' + js + "</script>" + s[i:]
    if s != o:
        open(IDX, "w", encoding="utf-8").write(s)
        print("accueil_v31 : liste du stock + menu de l'appli sur l'accueil")
    else:
        print("accueil_v31 : déjà à jour")


if __name__ == "__main__":
    D = patch_app()
    patch_home(D)
