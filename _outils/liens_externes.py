#!/usr/bin/env python3
"""liens_externes.py : vérifie dans GitHub Actions que les pages officielles citées existent toujours (mission « liens » de l'atelier).
Une seule lecture par adresse, une à la fois par site, avec notre nom ; robots.txt respecté. Rapport : resultats/ID.json {mortes, deplacees, bloquees, bonnes}.
Usage : python3 _outils/liens_externes.py   liste les adresses (sans les ouvrir)
Dans GitHub Actions (liens.yml), commande _outils/commande_liens.json : {"id": "2026-12-24-l", "tout": true} relit tout ;
{"id": …, "tester": ["https://…"], "chercher": [{"site": "https://www.pompiers.fr", "mots": "incendie|feu"}]} essaie des adresses et cherche dans les plans de site."""
import collections, glob, gzip, html, json, os, re, socket, ssl, sys, time, urllib.error, urllib.parse, urllib.request, urllib.robotparser
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
AGENT = 'tousprets-liens/1.0 (+https://tousprets.fr/charte-editoriale.html)'
PERDU = re.compile(r"\b404\b|introuvable|page non trouv|not found|n.existe (?:pas|plus)|page inexistante|contenu indisponible", re.I)


def adresses():
    U = collections.defaultdict(set)
    for f in glob.glob(os.path.join(ROOT, '*.html')):
        for u in re.findall(r'<a\b[^>]*href="(https?://[^"]+)"', open(f, encoding='utf-8').read()):
            u = html.unescape(u).split('#')[0]
            if 'tousprets.fr' not in u and 'goatcounter' not in u: U[u].add(os.path.basename(f)[:-5])
    return U


def lire(u):
    r = urllib.request.Request(urllib.parse.quote(u, safe=":/?&=%#+,;@!$'()*~[]-._"), headers={'User-Agent': AGENT, 'Accept': 'text/html,application/pdf,*/*;q=0.8', 'Accept-Language': 'fr'})
    try:
        with urllib.request.urlopen(r, timeout=30) as f:
            x = f.read(200000); t = re.search(rb'<title[^>]*>(.*?)</title>', x, re.S | re.I)
            return f.status, f.geturl(), re.sub(r'\s+', ' ', html.unescape(t[1].decode('utf-8', 'ignore'))).strip()[:140] if t else ''
    except urllib.error.HTTPError as e: return e.code, u, ''
    except (urllib.error.URLError, socket.timeout, TimeoutError, ssl.SSLError, ConnectionError, ValueError, OSError) as e: return 0, u, str(getattr(e, 'reason', e))[:120]


def site(L):
    out, h = [], urllib.parse.urlparse(L[0]); rp = urllib.robotparser.RobotFileParser()
    try:
        with urllib.request.urlopen(urllib.request.Request('%s://%s/robots.txt' % (h.scheme, h.netloc), headers={'User-Agent': AGENT}), timeout=20) as f: rp.parse(f.read().decode('utf-8', 'ignore').splitlines())
    except Exception: rp.parse([])
    for u in L:
        if not rp.can_fetch(AGENT, u): out.append((u, -1, u, 'fermé par robots.txt')); continue
        c = lire(u)
        if c[0] in (0, 429, 500, 502, 503, 504): time.sleep(6); c = lire(u)
        out.append((u,) + c); time.sleep(1)
    return out


def main(ident, dossier):
    U = adresses(); S = collections.defaultdict(list)
    for u in sorted(U): S[urllib.parse.urlparse(u).netloc].append(u)
    R = {'id': ident, 'mortes': [], 'deplacees': [], 'bloquees': [], 'bonnes': 0}
    with ThreadPoolExecutor(12) as pool:
        for L in pool.map(site, S.values()):
            for u, code, fin, titre in L:
                x = {'url': u, 'code': code, 'fin': fin, 'titre': titre, 'pages': sorted(U[u])}; a, b = (urllib.parse.urlparse(v) for v in (u, fin))
                perdu = code in (404, 410) or code == 0 and re.search('not known|No address|Name or service', titre) or code == 200 and PERDU.search(titre)
                if perdu: R['mortes'].append(x)
                elif code != 200: R['bloquees'].append(x)
                elif (a.path.rstrip('/') and not b.path.rstrip('/')) or a.netloc.replace('www.', '') != b.netloc.replace('www.', '') or a.path.rstrip('/').lower() != b.path.rstrip('/').lower(): R['deplacees'].append(x)
                else: R['bonnes'] += 1
    json.dump(R, open(os.path.join(dossier, ident + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(U), 'adresses :', R['bonnes'], 'bonnes,', len(R['deplacees']), 'déplacées,', len(R['mortes']), 'mortes,', len(R['bloquees']), 'non vérifiables')


def plan(q, limite=60):
    """Adresses du plan de site public dont l'adresse contient un des mots."""
    b, mots = q['site'].rstrip('/'), re.compile(q['mots'], re.I); rp = urllib.robotparser.RobotFileParser(); out, vus, n = [], set(), 0
    try:
        with urllib.request.urlopen(urllib.request.Request(b + '/robots.txt', headers={'User-Agent': AGENT}), timeout=20) as f: rp.parse(f.read().decode('utf-8', 'ignore').splitlines())
    except Exception as e: rp.parse([])
    file = list(rp.site_maps() or [b + '/sitemap.xml', b + '/sitemap_index.xml'])
    while file and len(vus) < 60 and len(out) < limite:
        u = file.pop(0)
        if u in vus or not rp.can_fetch(AGENT, u): continue
        vus.add(u); time.sleep(.5)
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': AGENT}), timeout=40) as f: x = f.read(30_000_000)
            if x[:2] == b'\x1f\x8b': x = gzip.decompress(x)
        except Exception as e: out.append('illisible : %s %s' % (u, str(e)[:60])); continue
        L = [html.unescape(z.strip()) for z in re.findall(r'<loc>\s*(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?\s*</loc>', x.decode('utf-8', 'ignore'), re.S)]; n += len(L)
        if b'<sitemapindex' in x[:3000]: file += L; continue
        out += [z for z in L if mots.search(urllib.parse.unquote(urllib.parse.urlparse(z).path))]
    return {'site': b, 'lues': n, 'trouvees': out[:limite]}


def enquete(C, dossier):
    S = collections.defaultdict(list); [S[urllib.parse.urlparse(u).netloc].append(u) for u in C.get('tester', [])]; R = {'id': C['id'], 'tests': [], 'plans': []}
    with ThreadPoolExecutor(8) as pool:
        for L in pool.map(site, S.values()): R['tests'] += [{'url': u, 'code': c, 'fin': f if f != u else '', 'titre': t} for u, c, f, t in L]
        R['plans'] = list(pool.map(plan, C.get('chercher', [])))
    json.dump(R, open(os.path.join(dossier, C['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(json.dumps(R, ensure_ascii=False)[:3000])


if __name__ == '__main__':
    f = os.path.join(ROOT, '_outils/commande_liens.json')
    if '--commande' in sys.argv:
        C = json.load(open(f, encoding='utf-8')); d = os.path.join(ROOT, 'resultats'); os.makedirs(d, exist_ok=True); main(C['id'], d) if C.get('tout') else enquete(C, d)
    else: U = adresses(); print(len(U), 'adresses')
