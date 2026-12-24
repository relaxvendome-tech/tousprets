#!/usr/bin/env python3
"""liens_externes.py : vérifie dans GitHub Actions que les pages officielles citées existent toujours (mission « liens » de l'atelier).
Une seule lecture par adresse, une à la fois par site, avec notre nom ; robots.txt respecté. Rapport : resultats/ID.json {mortes, deplacees, bloquees, bonnes}.
Usage : python3 _outils/liens_externes.py   liste les adresses (sans les ouvrir)"""
import collections, glob, html, json, os, re, socket, ssl, time, urllib.error, urllib.parse, urllib.request, urllib.robotparser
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


if __name__ == '__main__': U = adresses(); print(len(U), 'adresses')
