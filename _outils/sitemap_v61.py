# -*- coding: utf-8 -*-
"""sitemap_v61 : régénère sitemap.xml à partir des pages indexables : lastmod = date du dernier commit git
de la page (ou aujourd'hui si modifiée), images de chaque page (photos locales et Wikimedia Commons), accueil en tête.
Usage : python3 _outils/sitemap_v61.py"""
import os, re, glob, subprocess, html, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TODAY = datetime.date.today().isoformat()

def lastmod(f):
    if subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', f], cwd=ROOT).returncode: return TODAY
    d = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', f], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return d or TODAY

def main():
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        b = os.path.basename(f); t = open(f, encoding='utf-8').read()
        head = t[:t.find('</head>')]
        if re.search(r'<meta name="robots" content="[^"]*noindex', head) or b in ('404.html', 'privacy.html'): continue
        can = re.search(r'<link rel="canonical" href="([^"]+)"', head)
        loc = can.group(1) if can else 'https://tousprets.fr/' + ('' if b == 'index.html' else b)
        if b != 'index.html' and can and not can.group(1).endswith('/' + b): continue  # page canonicalisée ailleurs
        main_ = t[t.find('<main'):t.find('</main>')] if '<main' in t else t
        imgs = []
        for src in re.findall(r'<img[^>]+src="([^"]+)"', main_):
            src = html.unescape(src)
            if src.endswith('.svg') or 'icon-' in src or 'goatcounter' in src: continue
            u = src if src.startswith('http') else 'https://tousprets.fr/' + src.lstrip('./')
            if u not in imgs: imgs.append(u)
        im = ''.join('<image:image><image:loc>%s</image:loc></image:image>' % html.escape(u) for u in imgs[:20])
        rows.append((0 if b == 'index.html' else 1, '  <url><loc>%s</loc><lastmod>%s</lastmod>%s</url>' % (html.escape(loc), lastmod(f), im)))
    rows.sort(key=lambda r: r[0])
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + '\n'.join(r[1] for r in rows) + '\n</urlset>\n')
    print('sitemap :', len(rows), 'URL')

if __name__ == '__main__':
    main()
