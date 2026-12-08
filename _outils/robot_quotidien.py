# -*- coding: utf-8 -*-
"""Robot quotidien (GitHub Actions) : vérifie JSON-LD et liens internes, puis signale à IndexNow
(Bing, Yandex, Seznam, Naver) l'accueil, le hub et les pages modifiées depuis 25 h. Une fois par jour, sans spam."""
import glob, re, json, os, sys, subprocess, urllib.request

err = 0
for f in glob.glob('*.html'):
    t = open(f, encoding='utf-8').read()
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try: json.loads(m.group(1))
        except Exception as e: print('JSON-LD invalide :', f, e); err += 1
    for h in set(re.findall(r'href="([a-z0-9-]+\.html)', t)):
        if not os.path.exists(h): print('Lien cassé :', f, '->', h); err += 1
print(err, 'problème(s)')

out = subprocess.run(['git', 'log', '--since=25 hours ago', '--name-only', '--pretty=format:', '--', '*.html'], capture_output=True, text=True).stdout
pages = sorted({'index.html', 'tous-les-guides.html'} | {l.strip() for l in out.splitlines() if l.strip().endswith('.html') and os.path.exists(l.strip())})
key = open('aea1717efb494432bd8e77addca31ca4.txt').read().strip()
body = json.dumps({'host': 'tousprets.fr', 'key': key, 'keyLocation': 'https://tousprets.fr/aea1717efb494432bd8e77addca31ca4.txt',
                   'urlList': ['https://tousprets.fr/' + ('' if p == 'index.html' else p) for p in pages][:10000]}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
try: print('IndexNow :', urllib.request.urlopen(req, timeout=30).status, '-', len(pages), 'pages')
except Exception as e: print('IndexNow :', e)
sys.exit(1 if err else 0)
