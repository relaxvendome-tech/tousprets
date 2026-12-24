#!/usr/bin/env python3
"""phrases_longues.py : repère les phrases trop longues des guides, contrôle les versions coupées par une IA, puis les pose.
L'IA (mission « phrases » de atelier_gemini.py) ne décide de rien : valider() refuse toute version qui change un chiffre, une négation, une condition ou un mot important.
Usage : python3 _outils/phrases_longues.py                         compte les phrases de 36 mots et plus
        python3 _outils/phrases_longues.py --poser RESULTATS.json  remplace les phrases dans les pages (texte et données structurées)"""
import collections, glob, html, json, os, re, sys, unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SEUIL = 36
SERVICE = {'accessibilite', 'confidentialite', 'mentions-legales', 'cgu', 'charte-editoriale', 'sources', 'licence-visuels', 'index', '404', 'aide-application', 'emergency-numbers-france-english'}
VIDES = set("a au aux avec ce ces cet cette ceux celle celles celui dans de des du elle elles en et eux il ils la le les leur leurs lui ma mais me mes mon ne nos notre nous on ou par pas pour qu que qui quoi sa se ses son sur ta te tes ton tu un une vos votre vous c d j l m n s t y est sont ete etre sera seront soit doit doivent peut peuvent a ont fait faites font cela ceci ainsi donc alors aussi puis ensuite enfin car comme dont ou lors lorsque quand tout tous toute toutes plus moins tres bien meme memes autre autres afin permet permettent faut concerne agit s'agit cas".split())
CLES = {'ne': r"\b(?:ne|n'|ni|sans|jamais|aucune?s?|rien|pas)(?=\W)", 'si': r"\b(?:si|s'il|s'ils|sauf|sinon|hors|seulement|uniquement|exclusivement|a condition|a moins|tant que|jusqu)", 'temps': r"\b(?:avant|apres|pendant|des que|immediatement|sans attendre|d'abord)",
        'nuance': r"\b(?:peut|peuvent|pourrai\w*|risquent?|generalement|souvent|parfois|notamment|surtout|particulier|particulierement|habituellement|en principe|presque|toujours|rarement|doit|doivent|devrai\w*)\b",
        'obligation': r"\b(?:obligatoire|interdit|interdite|recommande|conseille|deconseille|maximum|minimum|au moins|au plus|environ)"}
sa = lambda x: ''.join(c for c in unicodedata.normalize('NFD', x.lower().replace('’', "'")) if unicodedata.category(c) != 'Mn')
net = lambda x: re.sub(r'\s+', ' ', html.unescape(x)).replace('’', "'").strip()
coupe = lambda x: [p for p in re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ý«])', x) if p.strip()]


def racines(x):
    return [w[:5] for w in re.findall(r"[a-z]{3,}", sa(x)) if w not in VIDES]


def valider(avant, apres):
    """Raison du refus, ou None si la version coupée dit exactement la même chose avec les mêmes mots."""
    a, b = net(avant), net(apres); P = coupe(b)
    if re.search(r'[<>{}\[\]]', b): return 'signes interdits'
    if len(P) < 2: return 'pas coupée'
    if max(len(p.split()) for p in P) > 28: return 'encore trop longue'
    if min(len(p.split()) for p in P) < 3: return 'morceau trop court'
    if any(re.match(r'(?:Ou|Et|Car|Dont|Qui|Que|Puis|Cela s.applique|C.est (?:aussi|le cas|notamment|également))\b', p) for p in P): return 'morceau de phrase'
    if not re.search(r'[.!?»)]$', b) or not re.match(r'[A-ZÀ-Ý«0-9]', b): return 'début ou fin de phrase'
    if re.findall(r'\d+(?:[.,]\d+)?', a) != re.findall(r'\d+(?:[.,]\d+)?', b): return 'chiffres changés'
    if len(b.split()) > 1.25 * len(a.split()) + 3 or len(b.split()) < .8 * len(a.split()): return 'longueur'
    for k, r in CLES.items():
        x, y = (sorted(re.findall(r, sa(t))) for t in (a, b))
        if x != y: return 'mot clé changé (%s) %s / %s' % (k, ','.join(x), ','.join(y))
    ra, rb = racines(a), racines(b); neufs = [w for w in set(rb) if w not in ra]; perdus = [w for w in set(ra) if w not in rb]
    if len(neufs) > 1: return 'mots ajoutés : ' + ', '.join(neufs[:4])
    if len(perdus) > max(1, .05 * len(set(ra))): return 'mots perdus : ' + ', '.join(perdus[:4])
    return None


def trouver():
    L = []
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        s = os.path.basename(f)[:-5]; t = open(f, encoding='utf-8').read()
        if s in SERVICE or 'http-equiv="refresh"' in t: continue
        m = re.search(r'<main.*?</main>', t, re.S); b = m[0] if m else ''
        b = re.sub(r'<(script|style|svg|nav|figure|noscript)\b.*?</\1>|<section[^>]*(?:id="(?:sources|voir-aussi)"|class="(?:src-off|v56-liens|tp-parcours)[^"]*")[^>]*>.*?</section>|<p class="(?:v14-src|byline|limite-ed|photo-credit)[^"]*".*?</p>', ' ', b, flags=re.S)
        for m in re.finditer(r'<(p|li|dd)\b[^>]*>(.*?)</\1>', b, re.S):
            for ph in coupe(m[2]):
                if '<' in ph or '>' in ph: continue
                if len(net(ph).split()) >= SEUIL and re.match(r'[A-ZÀ-Ý«]', net(ph)) and re.search(r'[.!?]$', net(ph)): L.append((s, ph.strip()))
    vu, out = set(), []
    for s, p in L:
        if (s, net(p)) not in vu: vu.add((s, net(p))); out.append({'slug': s, 'phrase': p})
    return out


def motif(phrase):
    """Expression qui retrouve la phrase quelle que soit la forme des apostrophes et des espaces."""
    return re.compile(r'\s+'.join(re.escape(w).replace("'", "(?:'|’|&#x27;|&#39;)").replace('&', '(?:&amp;|&)') for w in net(phrase).split(' ')))


def poser(chemin, valider=valider):
    R = json.load(open(chemin, encoding='utf-8'))['phrases']; n = collections.Counter()
    for x in R:
        f = os.path.join(ROOT, x['slug'] + '.html'); t = o = open(f, encoding='utf-8').read(); neuf = re.sub(r"(?<=\w)'(?=\w)", '’', net(x['coupee'])); m = motif(x['phrase'])
        if valider(x['phrase'], x['coupee']): n['refusée'] += 1; continue

        def ld(b):  # données structurées : mêmes phrases que dans le texte visible
            def v(y): return [v(z) for z in y] if isinstance(y, list) else {k: v(z) for k, z in y.items()} if isinstance(y, dict) else m.sub(lambda _: neuf, y) if isinstance(y, str) else y
            d = json.loads(b[2]); e = v(d); return b[0] if e == d else b[1] + json.dumps(e, ensure_ascii=False) + b[3]
        i = t.find('<main'); corps = m.sub(lambda _: html.escape(neuf, quote=False), t[i:]); t = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, t[:i], flags=re.S) + re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, corps, flags=re.S)
        if t != o: open(f, 'w', encoding='utf-8').write(t); n['posée'] += 1
        else: n['introuvable'] += 1
    print(dict(n))


if __name__ == '__main__':
    if '--poser' in sys.argv: poser(sys.argv[sys.argv.index('--poser') + 1])
    else: L = trouver(); print(len(L), 'phrases de %d mots et plus sur' % SEUIL, len({x['slug'] for x in L}), 'guides')
