#!/usr/bin/env python3
"""textes_abimes.py : trouve les phrases abîmées par une correction automatique (appelé par controle.py).
1. un morceau de phrase resté collé après un point (« … face à l'attente.resse psychologique … ») ;
2. un même passage de 8 mots donné deux fois dans le même paragraphe ;
3. une liste entière donnée deux fois dans la page ;
4. une réponse ou une étape des données structurées (FAQ, mode d'emploi) qui n'est pas dans le texte visible : Google l'exige.
Usage : python3 _outils/textes_abimes.py"""
import collections, glob, html, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
net = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x)).replace('’', "'")).strip()
plat = lambda x: re.sub(r'\W+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', html.unescape(x))).lower().replace('’', "'")).strip()
ADRESSE = re.compile(r'(?:https?://\S+|\b[\w-]+(?:\.[\w-]+)*\.(?:fr|com|org|eu|net|int|html|pdf|js|pm|nc|pf|re|gp|yt|be|ch|es|pt|uk|gov|info)\b\S*)')


def corps(t):
    m = re.search(r'<main.*?</main>', t, re.S); b = m[0] if m else t
    b = re.sub(r'<(script|style|svg|nav|noscript|template|code|pre)\b.*?</\1>', ' ', b, flags=re.S)
    return re.sub(r'<section[^>]*(?:id="voir-aussi"|class="(?:v56-liens|tp-parcours)[^"]*").*?</section>', ' ', b, flags=re.S)


def verifier():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        n = os.path.basename(f); t = open(f, encoding='utf-8').read()
        if 'http-equiv="refresh"' in t: continue
        b = corps(t)
        for m in re.finditer(r'<(p|li|td|dd|h[1-4]|summary)\b[^>]*>(.*?)</\1>', b, re.S):
            x = net(m[2]); y = ADRESSE.sub('X', x)
            c = re.search(r'[a-zà-ÿ»)]{3}[.!?][a-zà-ÿ]{2,}', y)
            if c: out.append('%s : phrase abîmée « …%s… »' % (n, y[max(0, c.start() - 30):c.end() + 30]))
            w = x.lower().split(); g = collections.Counter(tuple(w[i:i + 8]) for i in range(len(w) - 7))
            r = next((k for k, v in g.items() if v > 1), None)
            if r and 'chargée de sa' not in ' '.join(r): out.append('%s : passage répété « %s »' % (n, ' '.join(r)))
        U = [tuple(net(x) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', m[0], re.S)) for m in re.finditer(r'<(ul|ol)\b[^>]*>.*?</\1>', b, re.S)]
        for u, k in collections.Counter(u for u in U if len(u) > 2).items():
            if k > 1: out.append('%s : liste donnée %d fois « %s… »' % (n, k, u[0][:60]))
        vis = plat(re.sub(r'<(script|style)\b.*?</\1>', ' ', t[t.find('<body'):], flags=re.S))
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            d = json.loads(m)
            for x in d.get('@graph', [d]) if isinstance(d, dict) else d:
                for e in [x] + (x.get('hasPart') if isinstance(x.get('hasPart'), list) else []):
                    for a in [y['name'] for y in e.get('mainEntity', [])] + [y['acceptedAnswer']['text'] for y in e.get('mainEntity', [])] if e.get('@type') == 'FAQPage' else [s.get('text') or s.get('name') for s in e.get('step', [])] if e.get('@type') == 'HowTo' else []:
                        if plat(a) not in vis: out.append('%s : donnée structurée absente du texte visible « %s… »' % (n, a[:70]))
    return out


if __name__ == '__main__':
    L = verifier(); print(len(L), 'texte(s) abîmé(s)'); [print('  ', x) for x in L]
