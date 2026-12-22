# -*- coding: utf-8 -*-
"""index_v75 : refait search-index.json COMPLET à partir de tous-les-guides.html (thème « s ») et des pages elles-mêmes.
L'index alimente la recherche, l'écran Guides de l'appli et l'enregistrement hors ligne : un guide absent n'est ni trouvé ni lisible sans réseau.
Usage : python3 index_v75.py /chemin/du/site   (relancé automatiquement à la fin de redesign.search_index)"""
import html, json, os, re, sys
def rebuild(root):
    rd = lambda f: open(os.path.join(root, f), encoding='utf-8').read()
    hub = rd('tous-les-guides.html'); theme = {}; nom = {}
    for sid, body in re.findall(r'<section[^>]*id="([a-z]+)"[^>]*>(.*?)</section>', hub, re.S):
        if sid in ('apropos', 'faq'): continue
        h = re.search(r'<h2[^>]*>(.*?)</h2>', body, re.S)
        nom[sid] = html.unescape(re.sub('<[^>]+>', '', h.group(1))).strip() if h else sid
        for u in re.findall(r'<a[^>]+href="([a-z0-9-]+\.html)"', body): theme.setdefault(u, sid)
    old = json.load(open(os.path.join(root, 'search-index.json'), encoding='utf-8'))
    out, seen = [], set()
    for x in old:
        if not os.path.exists(os.path.join(root, x['u'])) or x['u'] in seen: continue
        x.pop('s', None)
        if x['u'] in theme: x['s'] = theme[x['u']]
        out.append(x); seen.add(x['u'])
    for u, sid in theme.items():
        if u in seen or not os.path.exists(os.path.join(root, u)): continue
        s = rd(u); h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        d = re.search(r'<meta name="description" content="([^"]*)"', s)
        clean = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', t))).strip()
        q = re.findall(r'"@type":\s*"Question",\s*"name":\s*"((?:[^"\\]|\\.)*)"', s)
        out.append({'u': u, 'c': nom[sid], 't': clean(h1.group(1)) if h1 else u, 'd': clean(d.group(1)) if d else '',
                    'k': ' '.join(json.loads('"%s"' % x) for x in q)[:1500], 's': sid}); seen.add(u)
    json.dump(out, open(os.path.join(root, 'search-index.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    return len(out), sum('s' in x for x in out)
if __name__ == '__main__': print('entrées, dont guides classés :', rebuild(sys.argv[1]))
