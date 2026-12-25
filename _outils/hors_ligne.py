#!/usr/bin/env python3
"""Génère les lots de guides hors ligne et leur manifeste SHA-256.
Python 3 standard, sans accès réseau. --verifie n'écrit rien.
"""
import argparse
import collections
import gzip
import hashlib
import json
import re
import sys
from pathlib import Path

NLOTS = 19
ROOT = Path(__file__).resolve().parent.parent
MANIFEST = 'cache-manifest.json'
TOKEN = re.compile(r'\x1e(0|[1-9][0-9]*)\x1f')
DIGEST = re.compile(r'[0-9a-f]{64}\Z')
PART = re.compile(r'<(header|footer|svg)\b[^>]*>.*?</\1\s*>', re.I | re.S)
HEAD = re.compile(r'<head(?:\s[^>]*)?>[\s\S]*?</head\s*>', re.I)
SCRIPT = re.compile(r"<script\b(?:[^>\"']|\"[^\"]*\"|'[^']*')*>[\s\S]*?</script\s*>", re.I)
LD = re.compile(r"^<script\b[^>]*\btype\s*=\s*([\"'])application/ld\+json\1", re.I)
META = re.compile(r"<meta\b(?:[^>\"']|\"[^\"]*\"|'[^']*')*>", re.I)
SHARE = re.compile(r"\b(?:name|property)\s*=\s*([\"'])(?:og|twitter):[^\"']+\1", re.I)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def compact(html):
    """Retire uniquement les balises SEO ciblées du head, jamais celles du body."""
    def clean(m):
        return META.sub(lambda t: '' if SHARE.search(t.group()) else t.group(),
                        SCRIPT.sub(lambda t: '' if LD.match(t.group()) else t.group(), m.group()))
    return HEAD.sub(clean, html, count=1)


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':')).encode('utf-8')


def expand(html, dictionary):
    result = TOKEN.sub(lambda m: dictionary[int(m[1])], html)
    if '\x1e' in result or '\x1f' in result:
        raise ValueError('marqueur non reconnu')
    return result


def lot_number(page):
    return int(sha(page.encode('utf-8')), 16) % NLOTS + 1


def lot_url(n):
    return f'offline-guides/lot-{n:02}.json.gz'


def simple_path(s):
    return isinstance(s, str) and bool(re.fullmatch(r'[a-zA-Z0-9_.-]+(?:/[a-zA-Z0-9_.-]+)*', s)) and all(p not in ('.','..') for p in s.split('/'))


def source(root):
    sw = (root / 'sw.js').read_text(encoding='utf-8')
    versions = re.findall(r'\bconst\s+CACHE_VERSION\s*=\s*["\']([^"\']+)["\']', sw)
    if len(versions) != 1:
        raise ValueError('CACHE_VERSION introuvable ou ambigu')
    entries = json.loads((root / 'search-index.json').read_bytes())
    pages = sorted({e['u'].removeprefix('./') for e in entries if e['u'].endswith('.html')})
    if not pages or any(not simple_path(p) for p in pages):
        raise ValueError('search-index.json : chemin guide invalide')
    paths = set(pages)
    for name in ('CRITICAL_URLS', 'OPTIONAL_URLS'):
        match = re.search(r'\bconst\s+' + name + r'\s*=\s*\[(.*?)\]\s*;', sw, re.S)
        if not match:
            raise ValueError('Liste SW introuvable : ' + name)
        # Les listes de précache sont résolument littérales ; échec explicite sinon.
        literal = re.sub(r'//[^\n]*|/\*.*?\*/', '', match[1], flags=re.S)
        for url in re.findall(r'["\']([^"\']+)["\']', literal):
            path = url.removeprefix('./')
            if not simple_path(path):
                raise ValueError('Chemin de précache invalide : ' + path)
            if path != MANIFEST:
                paths.add(path)
    current = {p: sha((root / p).read_bytes()) for p in sorted(paths)}
    return versions[0], pages, current


def make_lot(root, pages, current):
    htmls = [(p, compact((root / p).read_bytes().decode('utf-8-sig'))) for p in pages]
    counters = collections.Counter(m.group() for _, h in htmls for m in PART.finditer(h))
    dictionary = sorted(s for s,c in counters.items() if c > 1 and len(s) > 48)
    indices = {s:i for i,s in enumerate(dictionary)}
    rows = []
    for page, h in htmls:
        if '\x1e' in h or '\x1f' in h:
            raise ValueError('Marqueur réservé dans ' + page)
        coded = PART.sub(lambda m: '\x1e' + str(indices[m.group()]) + '\x1f' if m.group() in indices else m.group(), h)
        assert expand(coded, dictionary) == h
        rows.append([page, current[page], sha(h.encode('utf-8')), coded])
    return gzip.compress(encode([dictionary, rows]), compresslevel=9, mtime=0)


def read_lot(root, n, data, current):
    decoded = json.loads(gzip.decompress(data))
    if not isinstance(decoded, list) or len(decoded) != 2:
        raise ValueError('format ancien/invalide')
    dictionary, rows = decoded
    if not isinstance(dictionary, list) or not isinstance(rows, list):
        raise ValueError('format dictionnaire/lignes invalide')
    if any(not isinstance(v,str) or not PART.fullmatch(v) or '\x1e' in v or '\x1f' in v for v in dictionary):
        raise ValueError('entrée dictionnaire invalide')
    if len(dictionary) != len(set(dictionary)):
        raise ValueError('dictionnaire dupliqué')
    paths, changed = [], 0
    for row in rows:
        if not isinstance(row,list) or len(row) != 4 or any(not isinstance(v,str) for v in row):
            raise ValueError('ligne invalide')
        p, orig, reduced, html = row
        if not simple_path(p) or not p.endswith('.html') or lot_number(p) != n or not DIGEST.fullmatch(orig) or not DIGEST.fullmatch(reduced):
            raise ValueError('chemin/empreinte invalide')
        h = expand(html,dictionary)
        if sha(h.encode('utf-8')) != reduced:
            raise ValueError('SHA-256 HTML réduit invalide : ' + p)
        if current.get(p) == orig:
            if h != compact((root / p).read_bytes().decode('utf-8-sig')):
                raise ValueError('format réduction ancien : ' + p)
        else:
            changed += 1
        paths.append(p)
    if paths != sorted(set(paths)):
        raise ValueError('pages dupliquées ou désordonnées')
    return paths, changed


def generate(root, verify=False):
    root = Path(root).resolve()
    version, pages, current = source(root)
    expected = {n:[] for n in range(1,NLOTS+1)}
    guide_hashes = {p:current[p] for p in pages}
    for p in pages:
        expected[lot_number(p)].append(p)
    # Retient aussi la valeur publiée dans le manifeste précédent pour détecter
    # une corruption ou altération silencieuse d'un lot, même structure valide.
    try:
        previous = json.loads((root / MANIFEST).read_bytes())
        old_hashes = {x['url']:x['sha256'] for x in previous['packs']}
    except (OSError, ValueError, TypeError, KeyError):
        old_hashes = {}
    # Le seuil porte sur l'ensemble des guides depuis le contenu des lots, pas
    # sur la dernière version, ni sur un lot isolé. Les nouveaux guides peuvent
    # être téléchargés individuellement jusqu'à ce que le seuil soit atteint.
    valid, invalid, old_pages = {}, {}, set()
    stale = 0
    for n, wanted in expected.items():
        url = lot_url(n)
        try:
            data = (root / url).read_bytes()
            if old_hashes.get(url) != sha(data):
                raise ValueError('lot absent du manifeste ou SHA-256 diverge')
            got, changes = read_lot(root,n,data,guide_hashes)
            valid[n] = (data,got,changes)
            old_pages.update(got)
            stale += changes
        except (OSError, ValueError, TypeError, KeyError, IndexError, EOFError) as exc:
            invalid[n] = str(exc)
    changed = stale + len(set(pages) - old_pages)
    # stale compte déjà les pages retirées (current.get(p) != orig).
    refresh = changed * 4 > max(len(pages),len(old_pages),1)
    print(f'{changed} guides nouveaux/modifiés/retirés depuis les lots ; seuil global 25 % : {"dépassé" if refresh else "non dépassé"}')
    records, problems = [], []
    for n, wanted in expected.items():
        url = lot_url(n); target = root / url
        item = valid.get(n)
        reason = invalid.get(n)
        if refresh and item and (item[2] or item[1]!=wanted):
            reason = 'seuil global de 25 % dépassé'
        if reason:
            if verify:
                problems.append(f'{url} : régénération nécessaire ({reason})')
                continue
            data = make_lot(root,wanted,current); read_lot(root,n,data,guide_hashes)
            target.parent.mkdir(parents=True,exist_ok=True)
            tmp = target.with_suffix('.tmp'); tmp.write_bytes(data); tmp.replace(target)
            got = wanted
            print(f'{url} : reconstruit ({reason})')
        else:
            data,got,changes = item
            print(f'{url} : conservé ({changes}/{len(got)} pages modifiées)')
        records.append(dict(url=url,sha256=sha(data),pages=got))
    expected_manifest = encode(dict(version=version,sha256=current,packs=records)) + b'\n'
    m = root / MANIFEST
    if verify:
        if not m.is_file() or m.read_bytes() != expected_manifest:
            problems.append(f'{MANIFEST} : version, SHA-256 ou lots incohérents ; relancer hors_ligne.py')
    elif not m.is_file() or m.read_bytes() != expected_manifest:
        tmp = m.with_suffix('.tmp')
        tmp.write_bytes(expected_manifest)
        tmp.replace(m)
    return problems


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--verifie',action='store_true')
    ap.add_argument('--racine',type=Path,default=ROOT)
    a=ap.parse_args()
    try:
        errors=generate(a.racine,a.verifie)
    except (OSError, ValueError, KeyError, TypeError) as e:
        errors=[str(e)]
    for e in errors:
        print('ERREUR : '+e,file=sys.stderr)
    print(f'{len(errors)} erreur(s) hors ligne')
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main())
