#!/usr/bin/env python3
"""sources_liens.py : relie chaque guide à ses sources officielles, pour les lecteurs, Google et les moteurs IA. Idempotent.
1. sources_officielles.json {slug: [{org, titre, url}]} : ajoute une section « Sources » cliquable aux guides qui n'en ont pas.
2. Tous les guides : recopie les liens officiels du texte dans le JSON-LD de l'article (champ « citation »).
Une adresse n'entre dans sources_officielles.json qu'après lecture de la page : elle doit confirmer la consigne du guide.
Usage : python3 _outils/sources_liens.py, puis metadonnees.py, catalogue.py, controle.py."""
import glob, html, json, os, re
from urllib.parse import urlparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OFFICIEL = re.compile(r'(\.gouv\.fr|service-public\.(fr|pf)|\.sante\.fr|^sante\.fr|ameli\.fr|anses\.fr|has-sante\.fr|santepubliquefrance\.fr|inrs\.fr|ineris\.fr|cnil\.fr|'
                      r'amf-france\.org|banque-france\.fr|europa\.eu|ademe\.fr|asnr\.fr|arcep\.fr|meteofrance\.(com|fr)|enedis\.fr|rte-france\.com|grdf\.fr|croix-rouge\.fr|'
                      r'pompiers\.fr|justice\.fr|assemblee-nationale\.fr|senat\.fr|who\.int|unicef\.org|inc-conso\.fr|urssaf\.fr|ordre\.pharmacien\.fr|centres?-?antipoisons?\.(net|be|fr)|'
                      r'admin\.ch|belgium\.be|pasteur\.fr|chu-[a-z]+\.fr|ign\.fr|snsm\.org|mangerbouger\.fr|cnes\.fr|vigicrues)$')


def officiel(u):
    return bool(OFFICIEL.search(re.sub(r'^www\.', '', urlparse(u).netloc)))


def texte(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()


def section(L):
    li = ''.join('<li><a href="%s" rel="noopener">%s — %s</a></li>' % (html.escape(s['url'], quote=True), html.escape(s['org'], quote=False), html.escape(s['titre'], quote=False)) for s in L)
    return '<section id="sources" class="src-off" aria-labelledby="sources-t"><h2 id="sources-t">Sources officielles</h2><ul>%s</ul></section>\n' % li


def main():
    p = os.path.join(ROOT, '_outils/sources_officielles.json')
    S = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
    for b, L in S.items():
        for s in L:
            assert (officiel(s['url']) or s.get('reconnue')) and s['url'].startswith('https://'), (b, s['url'])  # reconnue : organisme étranger ou privé cité à la main
    ajout = cites = 0
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        b = os.path.basename(f)[:-5]; t = t0 = open(f, encoding='utf-8').read()
        if '"@type": "Article"' not in t: continue
        t = re.sub(r'<section id="sources" class="src-off".*?</section>\n?', '', t, flags=re.S)
        t = re.sub(r'<ul class="src-off-ul">.*?</ul>', '', t, flags=re.S)
        z = re.search(r'<section id="sources".*?</section>', t, re.S)
        if S.get(b) and z and 'href="https://' not in z.group(0):   # section existante sans lien : on ajoute les adresses à la fin
            t = t[:z.end() - 10] + section(S[b]).split('</h2>')[1].replace('<ul>', '<ul class="src-off-ul">').split('</section>')[0] + t[z.end() - 10:]; ajout += 1
        if S.get(b) and 'id="sources"' not in t:
            i = t.find('<section id="voir-aussi"')
            if i < 0: i = t.rindex('</main>')
            t = t[:i] + section(S[b]) + t[i:]; ajout += 1
        m = re.search(r'<main.*?</main>', t, re.S).group(0)
        z = re.search(r'<section id="sources".*?</section>', m, re.S)
        C = []
        for u, x in re.findall(r'<a [^>]*href="(https://[^"]+)"[^>]*>(.*?)</a>', (z.group(0) if z else '') + m, re.S):
            u = html.unescape(u)
            if officiel(u) and u not in [c['url'] for c in C] and len(urlparse(u).path) > 1: C.append({'@type': 'WebPage', 'name': texte(x)[:140], 'url': u})

        def bloc(k):
            d = json.loads(k.group(2)); N = d.get('@graph', [d]) if isinstance(d, dict) else d
            for n in N:
                if n.get('@type') == 'Article':
                    if C: n['citation'] = C[:8]
                    else: n.pop('citation', None)
            return k.group(1) + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + k.group(3)
        t = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', lambda k: bloc(k) if '"Article"' in k.group(2) else k.group(0), t, flags=re.S)
        cites += bool(C)
        if t != t0: open(f, 'w', encoding='utf-8').write(t)
    print('%d section(s) de sources, %d guides avec citation officielle' % (ajout, cites))


if __name__ == '__main__': main()
