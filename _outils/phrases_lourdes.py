#!/usr/bin/env python3
"""phrases_lourdes.py : repère les phrases écrites dans une langue administrative, à réécrire en français simple.
L'IA (mission « clair » de atelier_gemini.py) propose, valider() refuse toute version qui change un chiffre, une négation, une condition ou une nuance ; relire ensuite chaque paire.
Usage : python3 _outils/phrases_lourdes.py [N]                     affiche les N phrases les plus lourdes
        python3 _outils/phrases_lourdes.py --poser RESULTATS.json  remplace les phrases dans les pages (texte et données structurées)"""
import glob, html, os, re, sys
import phrases_longues
from phrases_longues import CLES, ROOT, SERVICE, coupe, net, sa

LOURDS = re.compile(r"""\b(?:notamment|éventuel(?:le)?(?:s|ment|lement)?|manifestations?|susceptibles?|effectue[rz]?|effectuée?s?|compromett?(?:re|ent|ant)|compromise?s?|constitu(?:e|ent|er|ant)|appropriée?s?|adéquate?s?|procéde[rz]|procède|convient|préconisée?s?|préalable(?:ment)?|ultérieure?(?:s|ment)?|
|nécessit(?:e|ent|er|ant)|présent(?:er|ent) (?:un|une|des)|permet(?:tent|tant)? de|en matière de|dans le cadre d|au sein d|à proximité|en cas de nécessité|le cas échéant|sous réserve|en vue de|afin de|s['’]avér|requi(?:s|ert|èrent)|requises?|solliciter|sollicitez|prise en charge|mise en œuvre|mettre en œuvre|mettez en œuvre|
|particulièrement|relativement|potentiel(?:le)?s?|potentiellement|conformément|relatives? (?:à|aux)|relatifs? (?:à|aux)|concernée?s?|identifie[rz]|identifiée?s?|privilégie[rz]|contribue(?:nt|r)?|entraîne(?:r|nt)?|favorise(?:r|nt)?|dispose[rz]? d|occasionn|engendr|altér|dégradation|dispositifs?|modalités?|dispositions?|procédures?|interventions?)\b""".replace('\n|', ''), re.I)


def valider(avant, apres):
    """Raison du refus, ou None. Les mots peuvent changer, pas les chiffres, les négations, les conditions, l'ordre dans le temps ni la prudence."""
    a, b = net(avant), net(apres); P = coupe(b)
    if a == b: return 'inchangée'
    if re.search(r'[<>{}\[\];]', b): return 'signes interdits'
    if not re.search(r'[.!?»)]$', b) or not re.match(r'[A-ZÀ-Ý«0-9]', b): return 'début ou fin de phrase'
    if max(len(p.split()) for p in P) > 28 or min(len(p.split()) for p in P) < 3: return 'longueur des phrases'
    if len(b.split()) > 1.3 * len(a.split()) + 2 or len(b.split()) < .45 * len(a.split()): return 'longueur'
    if sorted(re.findall(r'\d+(?:[.,]\d+)?', a)) != sorted(re.findall(r'\d+(?:[.,]\d+)?', b)): return 'chiffres changés'
    if len(LOURDS.findall(b)) > len(LOURDS.findall(a)) // 2: return 'encore lourde'
    R = {'ne': CLES['ne'], 'si': r"\b(?:si|s'ils?|sauf|sinon|hors|seulement|uniquement|exclusivement|a condition|a moins|tant que|jusqu\w*)(?!\w)", 'temps': r"\b(?:avant|apres|pendant|des que|immediate?ment|immediate?|sans attendre|tout de suite|d'abord|aussitot|urgen\w*|vite|rapidement)(?!\w)"}
    n = {k: (len(re.findall(r, sa(a))), len(re.findall(r, sa(b)))) for k, r in R.items()}
    for k, (x, y) in n.items():
        if (x > 0) != (y > 0): return 'mot clé changé (%s)' % k
    doute = r"\b(?:peut|peuvent|pourrai\w*|possibles?|risqu\w*|parfois|souvent|generalement|en principe|presque|eventuel\w*|susceptibles?|potentiel\w*|certaine?s)\b"
    if bool(re.search(doute, sa(a))) != bool(re.search(doute, sa(b))): return 'nuance changée'
    noms = lambda x: {w for w in re.findall(r'(?<![.!?«:] )(?<!^)\b[A-ZÀ-Ý][\w’\'-]{2,}', x)}
    if noms(a) != noms(b) and noms(a) - {w for w in re.findall(r"[\w’'-]+", b)}: return 'nom propre perdu'
    if noms(b) - {w for w in re.findall(r"[\w’'-]+", a)}: return 'nom propre ajouté'
    return None


def trouver(n=300, mini=2):
    L = []
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        s = os.path.basename(f)[:-5]; t = open(f, encoding='utf-8').read()
        if s in SERVICE or 'http-equiv="refresh"' in t: continue
        m = re.search(r'<main.*?</main>', t, re.S); b = m[0] if m else ''
        b = re.sub(r'<(script|style|svg|nav|figure|noscript)\b.*?</\1>|<section[^>]*(?:id="(?:sources|voir-aussi)"|class="(?:src-off|v56-liens|tp-parcours)[^"]*")[^>]*>.*?</section>|<p class="(?:v14-src|byline|limite-ed|photo-credit)[^"]*".*?</p>', ' ', b, flags=re.S)
        for m in re.finditer(r'<(p|li|dd)\b[^>]*>(.*?)</\1>', b, re.S):
            for ph in coupe(m[2]):
                if '<' in ph or '>' in ph or not re.match(r'[A-ZÀ-Ý«]', net(ph)) or not re.search(r'[.!?]$', net(ph)): continue
                k, w = len(LOURDS.findall(net(ph))), len(net(ph).split())
                if k >= mini and w >= 10: L.append((k / w ** .5, k, s, ph.strip()))
    L.sort(key=lambda x: -x[0]); vu, out = set(), []
    for _, k, s, p in L:
        if (s, net(p)) not in vu: vu.add((s, net(p))); out.append({'slug': s, 'phrase': p, 'lourds': k})
    return out[:n]


if __name__ == '__main__':
    if '--poser' in sys.argv: phrases_longues.poser(sys.argv[sys.argv.index('--poser') + 1], valider); sys.exit()
    L = trouver(10 ** 6); print(len(L), 'phrases avec deux tournures lourdes ou plus,', sum(x['lourds'] > 2 for x in L), 'avec trois ou plus, sur', len({x['slug'] for x in L}), 'guides')
    for x in L[:int(sys.argv[1]) if len(sys.argv) > 1 else 0]: print(x['lourds'], x['slug'], '|', net(x['phrase']))
