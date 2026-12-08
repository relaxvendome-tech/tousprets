# -*- coding: utf-8 -*-
"""revue_v65 : applique les corrections de la relecture ChatGPT (rôle médecin urgentiste / officier de sécurité civile)
stockées dans _outils/pages_v63/revue*.json. Une correction n'est appliquée que si l'extrait « avant » est retrouvé tel quel
dans la page (texte visible ou JSON-LD) ; sinon elle est listée pour contrôle manuel. Les corrections refusées après
contrôle sont dans REFUS. Usage : python3 _outils/revue_v65.py"""
import os, re, json, glob, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pages_v63')
REFUS = set()

T = [lambda x: x, lambda x: html.escape(x, quote=False), lambda x: x.replace('’', "'"), lambda x: x.replace("'", '’'),
     lambda x: x.replace('’', "'").replace("'", '&#x27;'), lambda x: x.replace("'", '&#x27;')]
def variants(s): return [f(s) for f in T]

def balanced(x):
    import collections
    o = collections.Counter(re.findall(r'<([a-z]+)[\s>]', x)); c = collections.Counter(re.findall(r'</([a-z]+)>', x))
    return o == c

def fuzzy(a):
    w = re.findall(r"\w+|[^\w\s]", a.replace('’', "'"))
    if len(w) < 4: return None
    G = r"(?:\s|<[^>]{0,200}>)*"
    def tok(x):
        if x == "'": return r"(?:'|’|&#x27;|&#39;)"
        if x == '&': return r"(?:&|&amp;)"
        return re.escape(x)
    return re.compile(G.join(tok(x) for x in w))

def main():
    ok, ko = 0, []
    for f in sorted(glob.glob(os.path.join(D, 'revue*.json'))):
        txt = open(f, encoding="utf-8").read(); items = []; dec = json.JSONDecoder(strict=False); i = 0
        while True:
            j = txt.find('[', i)
            if j < 0: break
            try: arr, i = dec.raw_decode(txt, j); items += arr if isinstance(arr, list) else []
            except Exception: i = j + 1
        for c in items:
            s, a, b = c.get('slug'), c.get('avant', ''), c.get('apres', '')
            if not s or not b or a == 'NON LUE' or (s, a) in REFUS: continue
            p = os.path.join(ROOT, s + '.html')
            if not os.path.exists(p): ko.append((s, 'page absente')); continue
            t = open(p, encoding='utf-8').read(); done = False
            if any(vb in t for vb in variants(b)) or any((vb[0].lower() + vb[1:]) in t for vb in variants(b) if vb): continue  # déjà appliquée (idempotence)
            for va, vb in zip(variants(a), variants(b)):
                if va in t:
                    i = t.find(va); prev = t[:i].rstrip()[-1:]
                    if prev and prev not in '.!?>:"' and vb[:1].isupper() and not vb[:3].isupper():
                        vb = vb[0].lower() + vb[1:]
                    t = t.replace(va, vb); done = True
            if not done:  # tolérance aux balises inline (<strong>, <a>…) et aux espaces, dans le <body> seulement
                rx = fuzzy(a); h = t.find('<body'); m = rx.search(t, max(h, 0)) if rx else None
                if m and '<script' not in m.group(0) and '</li>' not in m.group(0) and '</p>' not in m.group(0) and balanced(m.group(0)):
                    vb = html.escape(b.replace('’', "'"), quote=False).replace("'", '’')
                    prev = t[:m.start()].rstrip()[-1:]
                    if prev and prev not in '.!?>:"' and vb[:1].isupper() and not vb[:3].isupper(): vb = vb[0].lower() + vb[1:]
                    t = t[:m.start()] + vb + t[m.end():]; done = True
            if done: open(p, 'w', encoding='utf-8').write(t); ok += 1
            else: ko.append((s, a[:80]))
    print('corrections appliquées :', ok)
    for k in ko: print('non trouvée :', k)

if __name__ == '__main__':
    main()
    import dedup_v72; dedup_v72.main()
