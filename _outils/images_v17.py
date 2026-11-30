# -*- coding: utf-8 -*-
"""images_v17 : référencement de chaque image du site (idempotent, lancé par redesign.py après images_v16).
1. HTML : alt optimisé (description fidèle + mot-clé de la page) pour chaque photo et illustration,
   y compris les variantes 480/640 ; les logos décoratifs gardent alt="".
2. JSON-LD : chaque ImageObject de photo ou d'illustration reçoit name, caption, description et keywords.
3. sitemap.xml : chaque URL déclare toutes les images qu'elle affiche (photos, illustrations, QR codes).
Textes : _outils/images_v17.json ({"photos": {slug: alt}, "cards": {slug: alt}}).
Usage : python3 images_v17.py /chemin/du/site"""
import os, re, sys, json, glob, html

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
ALT = json.load(open(os.path.join(HERE, 'images_v17.json'), encoding='utf-8'))
BASE = 'https://tousprets.fr/'
IMG_RE = re.compile(r'(?:\./|/)?img/(photos|cards|qr)/(?:\d+/)?([\w-]+)\.(jpg|jpeg|webp|svg|png)')
SEP = re.compile(r'\s+[—|–-]\s+|\s*:\s+')


def page_keywords():
    """slug de page -> mot-clé principal (début du <title>)."""
    kw = {}
    for p in glob.glob(os.path.join(ROOT, '*.html')):
        s = open(p, encoding='utf-8').read(6000)
        m = re.search(r'<title>([^<]+)</title>', s)
        if m:
            t = html.unescape(m.group(1))
            kw[os.path.basename(p)[:-5]] = SEP.split(t)[0].strip()
    return kw


KW = page_keywords()


def alt_for(kind, slug):
    return ALT.get(kind, {}).get(slug)


def fix_img(tag):
    m = IMG_RE.search(re.search(r'\bsrc="([^"]*)"', tag).group(1) if re.search(r'\bsrc="', tag) else '')
    if not m:
        return tag
    txt = alt_for(m.group(1), m.group(2))
    if not txt:
        return tag
    new = 'alt="%s"' % html.escape(txt, quote=True)
    if re.search(r'\balt="[^"]*"', tag):
        return re.sub(r'\balt="[^"]*"', lambda _: new, tag, count=1)
    return tag.replace('<img', '<img ' + new, 1)


def fix_ld(s):
    def rep(m):
        try:
            d = json.loads(m.group(2))
        except ValueError:
            return m.group(0)

        def walk(o):
            if isinstance(o, dict):
                if o.get('@type') == 'ImageObject':
                    mm = IMG_RE.search(o.get('contentUrl') or o.get('url') or '')
                    if mm:
                        txt = alt_for(mm.group(1), mm.group(2))
                        if txt:
                            nm = txt.split(' : ', 1)[-1] if ' : ' in txt else txt
                            o['name'] = nm[:1].upper() + nm[1:]
                            o['caption'] = txt
                            o['description'] = txt
                            k = KW.get(mm.group(2))
                            if k:
                                o['keywords'] = k
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(d)
        return m.group(1) + json.dumps(d, ensure_ascii=False) + '</script>'
    return re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)</script>', rep, s, flags=re.S)


def pages():
    n = 0
    used = {}
    for p in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        s = open(p, encoding='utf-8').read()
        t = re.sub(r'<img\b[^>]*>', lambda m: fix_img(m.group(0)), s)
        t = fix_ld(t)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)
            n += 1
        imgs = []
        for src in re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', t):
            mm = IMG_RE.search(src)
            if not mm:
                continue
            kind, slug, ext = mm.groups()
            full = 'img/%s/%s.%s' % (kind, slug, ext)
            if not os.path.exists(os.path.join(ROOT, full)):
                full = src.lstrip('./')
            if full not in imgs:
                imgs.append(full)
        used[os.path.basename(p)] = imgs
    return n, used


def sitemap(used):
    f = os.path.join(ROOT, 'sitemap.xml')
    if not os.path.exists(f):
        return 0
    s = open(f, encoding='utf-8').read()
    count = 0

    def rep(m):
        nonlocal count
        block = m.group(0)
        loc = re.search(r'<loc>([^<]+)</loc>', block).group(1)
        name = loc[len(BASE):] or 'index.html'
        imgs = used.get(name)
        if imgs is None:
            return block
        block = re.sub(r'<image:image>.*?</image:image>', '', block, flags=re.S)
        add = ''.join('<image:image><image:loc>%s%s</image:loc></image:image>' % (BASE, html.escape(i)) for i in imgs[:1000])
        count += len(imgs)
        return block.replace('</url>', add + '</url>')
    t = re.sub(r'<url>.*?</url>', rep, s, flags=re.S)
    if 'xmlns:image=' not in t:
        t = t.replace('<urlset ', '<urlset xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" ', 1)
    if t != s:
        open(f, 'w', encoding='utf-8').write(t)
    return count


if __name__ == '__main__':
    n, used = pages()
    c = sitemap(used)
    print('images_v17 : %d pages mises à jour, %d images déclarées dans le sitemap' % (n, c))
