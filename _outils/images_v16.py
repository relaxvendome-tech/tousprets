# -*- coding: utf-8 -*-
"""images_v16 : balises de chaque image du site (idempotent, lancé par redesign.py).
1. HTML : alt descriptif pour les photos (img/photos) et les illustrations (img/cards), decoding="async" ;
   les logos dans un lien déjà nommé gardent alt="" (décoratifs).
2. JSON-LD : chaque ImageObject de photo reçoit creator, creditText, copyrightNotice, license, acquireLicensePage.
3. Fichiers : métadonnées XMP/IPTC intégrées (titre, description, auteur, crédit, droits, page de licence) via exiftool.
Descriptions : _outils/images_v16.json (slug -> texte). Usage : python3 images_v16.py /chemin/du/site"""
import os, re, sys, json, glob, html, subprocess, shutil

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
ALT = json.load(open(os.path.join(HERE, 'images_v16.json'), encoding='utf-8'))
CRED = {c['slug']: dict(c, auteur=c.get('auteur') or c['source'], anonyme=not c.get('auteur')) for c in json.load(open(os.path.join(ROOT, 'img/photos/credits.json'), encoding='utf-8'))}
LIC_PAGE = 'https://tousprets.fr/licence-visuels.html'
CC0 = 'https://creativecommons.org/publicdomain/zero/1.0/'
PDM = 'https://creativecommons.org/publicdomain/mark/1.0/'

def card_labels():
    src = open(os.path.join(HERE, 'redesign.py'), encoding='utf-8').read()
    return {k: v for k, v in re.findall(r'^\s*"([\w-]+)": \("[^"]*", "[^"]*", "[^"]*", "[^"]*", "([^"]+)"\)', src, re.M)}

def lic(c):
    return PDM if c['licence'].lower().startswith('public') else CC0

def notice(c):
    l = 'domaine public' if c['licence'].lower().startswith('public') else 'licence CC0'
    return 'Photo : %s (%s, %s)' % (c['auteur'], c['source'], l)

def fix_img(tag, labels):
    m = re.search(r'src="(?:\./)?img/(photos|cards)/(?:\d+/)?([\w-]+)\.(?:jpg|webp|svg|png)"', tag)
    if not m: return tag
    kind, slug = m.groups()
    if kind == 'photos': txt = ALT.get(slug)
    else: txt = ('Illustration : ' + labels[slug]) if slug in labels else None
    if txt and re.search(r'\balt=""', tag):
        tag = tag.replace('alt=""', 'alt="%s"' % html.escape(txt, quote=True), 1)
    if 'decoding=' not in tag and 'fetchpriority' not in tag:
        tag = tag[:-1].rstrip('/').rstrip() + ' decoding="async">'
    return tag

def fix_ld(s):
    def rep(m):
        try: d = json.loads(m.group(2))
        except ValueError: return m.group(0)
        def walk(o):
            if isinstance(o, dict):
                if o.get('@type') == 'ImageObject':
                    u = o.get('contentUrl') or o.get('url') or ''
                    mm = re.search(r'/img/photos/([\w-]+)\.', u)
                    if mm and mm.group(1) in CRED:
                        c = CRED[mm.group(1)]
                        o['creator'] = {'@type': 'Organization' if c['anonyme'] else 'Person', 'name': c['auteur']}
                        o['creditText'] = c['auteur'] if c['anonyme'] else c['auteur'] + ' / ' + c['source']
                        o['copyrightNotice'] = notice(c)
                        o['license'] = lic(c)
                        o['acquireLicensePage'] = LIC_PAGE
                        if mm.group(1) in ALT: o.setdefault('description', ALT[mm.group(1)])
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        walk(d)
        return m.group(1) + json.dumps(d, ensure_ascii=False) + '</script>'
    return re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)</script>', rep, s, flags=re.S)

def pages():
    labels = card_labels(); n = 0
    for p in glob.glob(os.path.join(ROOT, '*.html')):
        s = open(p, encoding='utf-8').read()
        t = re.sub(r'<img\b[^>]*>', lambda m: fix_img(m.group(0), labels), s)
        t = fix_ld(t)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t); n += 1
    return n

def files():
    if not shutil.which('exiftool'):
        print('  (exiftool absent : métadonnées des fichiers non écrites)'); return 0
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'img/photos/**/*.*'), recursive=True)):
        if not f.endswith(('.jpg', '.webp')): continue
        slug = os.path.splitext(os.path.basename(f))[0]
        if slug not in CRED or slug not in ALT: continue
        c = CRED[slug]; desc = ALT[slug]
        cur = subprocess.run(['exiftool', '-s3', '-XMP-dc:Description', f], capture_output=True, text=True).stdout.strip()
        if cur == desc: continue
        args = ['exiftool', '-q', '-overwrite_original', '-P', '-charset', 'iptc=UTF8',
                '-XMP-dc:Title=' + desc, '-XMP-dc:Description=' + desc, '-XMP-dc:Creator=' + c['auteur'],
                '-XMP-dc:Rights=' + notice(c), '-XMP-photoshop:Credit=' + c['auteur'] + ' / ' + c['source'],
                '-XMP-xmpRights:WebStatement=' + LIC_PAGE, '-XMP-plus:LicensorURL=' + LIC_PAGE,
                '-XMP-iptcCore:AltTextAccessibility=' + desc, '-XMP-dc:Language=fr']
        if f.endswith('.jpg'):
            args += ['-IPTC:ObjectName=' + desc[:64], '-IPTC:Caption-Abstract=' + desc, '-IPTC:By-line=' + c['auteur'],
                     '-IPTC:Credit=' + c['auteur'], '-IPTC:CopyrightNotice=' + notice(c)[:128], '-IPTC:CodedCharacterSet=UTF8']
        subprocess.run(args + [f], check=True); n += 1
    return n

if __name__ == '__main__':
    print('images_v16 : %d pages, %d fichiers image balisés' % (pages(), files()))
