# -*- coding: utf-8 -*-
"""images_v17 : référencement de chaque image du site (idempotent, lancé par redesign.py après images_v16).
1. HTML : alt optimisé (description fidèle + mot-clé de la page) pour chaque photo et illustration,
   y compris les variantes 480/640 ; les logos décoratifs gardent alt="".
2. JSON-LD : chaque ImageObject de photo ou d'illustration reçoit name, caption, description et keywords.
3. sitemap.xml : chaque URL déclare toutes les images qu'elle affiche (photos, illustrations, QR codes).
Textes : _outils/images_v17.json ({"photos": {slug: alt}, "cards": {slug: alt}}).
Usage : python3 images_v17.py /chemin/du/site"""
import os, re, sys, json, glob, html, shutil, subprocess

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
ALT = json.load(open(os.path.join(HERE, 'images_v17.json'), encoding='utf-8'))
_KWF = os.path.join(HERE, 'images_v17_mots.json')
MOTS = json.load(open(_KWF, encoding='utf-8')) if os.path.exists(_KWF) else {}
COMMUNS = ['kit de survie', "kit d'urgence 72h", 'préparation aux crises', 'Tous prêts']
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
            k = re.sub(r'\s*\([^)]*\)|[?!]', '', SEP.split(t)[0]).strip()
            kw[os.path.basename(p)[:-5]] = k[:1].lower() + k[1:] if k[1:2].islower() else k
    return kw


KW = page_keywords()
PAGE = {}
FORCE = '--force' in sys.argv


def alt_for(kind, slug):
    return ALT.get(kind, {}).get(slug)


_CR = os.path.join(ROOT, 'img/photos/credits.json')
CRED = {c['slug']: c for c in json.load(open(_CR, encoding='utf-8'))} if os.path.exists(_CR) else {}
LIC_PAGE = 'https://tousprets.fr/licence-visuels.html'


def mot_principal(slug):
    ks = MOTS.get(slug) or ([KW[slug]] if slug in KW else [])
    return ks[0] if ks else 'kit de survie'


def credit(slug):
    """Ligne de crédit : marque + mot-clé de la page, puis le vrai auteur de la photo (jamais retiré)."""
    c = CRED.get(slug)
    auteur = (c.get('auteur') or c['source']) if c else None
    base = 'Tous prêts (tousprets.fr) · %s' % mot_principal(slug)
    return base + (' · photo : %s' % auteur if auteur else '')


def copyright_notice(slug):
    c = CRED.get(slug)
    auteur = (c.get('auteur') or c['source']) if c else 'Tous prêts'
    return 'Photo : %s · textes, sélection et mise en page © Tous prêts, tousprets.fr, guide %s' % (auteur, mot_principal(slug))


def mots_for(slug):
    """Mots-clés d'une image : Google Trends + IA (images_v17_mots.json), mot-clé de la page, termes communs."""
    out = []
    for k in MOTS.get(slug, []) + ([KW[slug]] if slug in KW else []) + COMMUNS:
        k = k.strip()
        if k and k.lower() not in [x.lower() for x in out]:
            out.append(k)
    return out[:15]


def files():
    """Écrit titre, description, texte alternatif et mots-clés (XMP + IPTC) dans chaque photo et illustration."""
    if not shutil.which('exiftool'):
        print('  (exiftool absent : mots-clés des fichiers non écrits)'); return 0
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'img/photos/**/*.*'), recursive=True) + glob.glob(os.path.join(ROOT, 'img/cards/*.png'))):
        if not f.endswith(('.jpg', '.jpeg', '.webp', '.png')):
            continue
        slug = os.path.splitext(os.path.basename(f))[0]
        kind = 'photos' if '/photos/' in f else 'cards'
        desc = alt_for(kind, slug)
        if not desc:
            continue
        ks = mots_for(slug)
        cur = subprocess.run(['exiftool', '-s3', '-sep', ', ', '-XMP-dc:Subject', '-XMP-iptcCore:AltTextAccessibility', '-XMP-photoshop:Credit', f], capture_output=True, text=True).stdout.strip().split('\n')
        if cur == [', '.join(ks), desc, credit(slug)] and not FORCE:
            continue
        args = ['exiftool', '-q', '-overwrite_original', '-P', '-charset', 'iptc=UTF8', '-XMP-dc:Subject=', '-XMP-dc:Language=fr',
                '-XMP-dc:Title=' + desc, '-XMP-dc:Description=' + desc, '-XMP-iptcCore:AltTextAccessibility=' + desc,
                '-XMP-photoshop:Headline=' + (KW.get(slug) or desc)[:64],
                '-XMP-iptcCore:CountryCode=FR', '-XMP-photoshop:Country=France',
                '-XMP-photoshop:Credit=' + credit(slug), '-XMP-dc:Rights=' + copyright_notice(slug),
                '-XMP-photoshop:Source=tousprets.fr', '-XMP-xmpRights:WebStatement=' + LIC_PAGE,
                '-XMP-xmpRights:UsageTerms=Voir ' + LIC_PAGE]
        args += ['-XMP-dc:Subject+=' + k for k in ks]
        if f.endswith(('.jpg', '.jpeg')):
            args += ['-IPTC:Keywords=', '-IPTC:CodedCharacterSet=UTF8', '-IPTC:Caption-Abstract=' + desc,
                     '-IPTC:Headline=' + (KW.get(slug) or desc)[:256], '-IPTC:Credit=Tous prêts · tousprets.fr',
                     '-IPTC:Source=tousprets.fr', '-IPTC:CopyrightNotice=' + copyright_notice(slug)[:128]]
            args += ['-IPTC:Keywords+=' + k[:64] for k in ks]
        subprocess.run(['exiftool', '-q', '-overwrite_original', '-P', '-XMP-dc:Subject='] + (['-IPTC:Keywords='] if f.endswith(('.jpg', '.jpeg')) else []) + [f], capture_output=True)
        args = [a for a in args if a not in ('-XMP-dc:Subject=', '-IPTC:Keywords=')]
        r = subprocess.run(args + [f], capture_output=True, text=True)
        if r.returncode == 0:
            n += 1
    return n


def svgs():
    """Illustrations SVG : <title>, <desc> et métadonnées Dublin Core (mots-clés) intégrés au fichier."""
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'img/cards/*.svg'))):
        slug = os.path.splitext(os.path.basename(f))[0]
        desc = alt_for('cards', slug)
        if not desc:
            continue
        s = open(f, encoding='utf-8').read()
        t = re.sub(r'<title>.*?</title>|<desc>.*?</desc>|<metadata>.*?</metadata>', '', s, flags=re.S)
        e = lambda x: html.escape(x, quote=False)
        titre = desc.split(' : ', 1)[-1]
        titre = titre[:1].upper() + titre[1:]
        meta = ('<title>%s</title><desc>%s</desc><metadata><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" '
                'xmlns:dc="http://purl.org/dc/elements/1.1/"><rdf:Description><dc:title>%s</dc:title><dc:description>%s</dc:description>'
                '<dc:subject>%s</dc:subject><dc:creator>Tous prêts</dc:creator><dc:rights>© Tous prêts, tous droits réservés</dc:rights>'
                '<dc:language>fr</dc:language></rdf:Description></rdf:RDF></metadata>') % (
                e(titre), e(desc), e(titre), e(desc), e(', '.join(mots_for(slug))))
        t = re.sub(r'(<svg\b[^>]*>)', lambda m: m.group(1) + meta, t, count=1)
        if t != s:
            open(f, 'w', encoding='utf-8').write(t); n += 1
    return n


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
                            ks = mots_for(mm.group(2))
                            if ks:
                                o['keywords'] = ', '.join(ks)
                            o['inLanguage'] = 'fr-FR'
                            if mm.group(1) == 'photos' and mm.group(2) in CRED:
                                o['creditText'] = credit(mm.group(2))
                                o['copyrightNotice'] = copyright_notice(mm.group(2))
                                o['license'] = LIC_PAGE
                                o['acquireLicensePage'] = LIC_PAGE
                            if PAGE.get('slug') == mm.group(2):
                                o['representativeOfPage'] = True
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(d)
        return m.group(1) + json.dumps(d, ensure_ascii=False) + '</script>'
    return re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)</script>', rep, s, flags=re.S)


def fix_og(s):
    """og:image:alt et twitter:image:alt = alt de l'image de partage."""
    m = re.search(r'<meta property="og:image" content="([^"]+)"\s*/?>', s)
    if not m:
        return s
    mm = IMG_RE.search(m.group(1))
    txt = alt_for(mm.group(1), mm.group(2)) if mm else None
    if not txt:
        return s
    a = html.escape(txt, quote=True)
    s = re.sub(r'\s*<meta (?:property="og:image:alt"|name="twitter:image:alt") content="[^"]*"\s*/?>', '', s)
    return s.replace(m.group(0), m.group(0) + '\n<meta property="og:image:alt" content="%s">\n<meta name="twitter:image:alt" content="%s">' % (a, a), 1)


def pages():
    n = 0
    used = {}
    for p in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        s = open(p, encoding='utf-8').read()
        PAGE['slug'] = os.path.basename(p)[:-5]
        t = re.sub(r'<img\b[^>]*>', lambda m: fix_img(m.group(0)), s)
        t = fix_ld(t)
        t = fix_og(t)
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
    f = files()
    v = svgs()
    print('images_v17 : %d pages mises à jour, %d images déclarées dans le sitemap, %d fichiers image et %d SVG balisés' % (n, c, f, v))
