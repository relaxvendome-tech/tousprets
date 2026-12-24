#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""balises_images : inscrit dans les fichiers JPG et WebP leurs métadonnées IPTC/XMP (titre, description, créateur, crédit,
copyright, page des droits, contact pour autorisation, origine IA). L'image elle-même n'est pas recompressée. Idempotent.

Source : img/photos/credits.json. Une photo libre garde le nom et la licence de son auteur ; une image générée est déclarée
« trainedAlgorithmicMedia » (vocabulaire IPTC). Ces champs informent Google Images ; ils ne font pas indexer une page.
Prérequis : exiftool (paquet libimage-exiftool-perl) ou variable EXIFTOOL=/chemin/exiftool.
Usage : python3 _outils/balises_images.py [--verifie]"""
import glob, json, os, shutil, subprocess, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
B = 'https://tousprets.fr/'; DROITS = B + 'licence-visuels.html'
IA = 'http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia'
LIBRE = {'CC0': 'https://creativecommons.org/publicdomain/zero/1.0/', 'CC0 1.0': 'https://creativecommons.org/publicdomain/zero/1.0/',
         'Public domain': 'https://creativecommons.org/publicdomain/mark/1.0/'}

CAT = json.load(open('_outils/catalogue.json', encoding='utf-8'))['pages']
def titre_guide(slug):
    """Vrai titre du guide (avec accents) ; à défaut, le nom de fichier."""
    for s in (slug, slug.removesuffix('-guide').removesuffix('-illustration')):
        if CAT.get(s + '.html', {}).get('titre'): return CAT[s + '.html']['titre']
    return slug.replace('-', ' ').capitalize()

def champs(c):
    ia = 'IA' in c['licence']
    x = {'XMP-dc:Title': titre_guide(c["slug"]) if ia else c['titre'], 'XMP-dc:Description': c['titre'], 'XMP-dc:Creator': 'Tous prêts' if ia else c['auteur']}
    if ia:
        x.update({'XMP-photoshop:Credit': 'Tous prêts (illustration générée par IA)', 'XMP-dc:Rights': '© Tous prêts. Tous droits réservés.', 'XMP-xmpRights:Marked': 'True',
                  'XMP-xmpRights:WebStatement': DROITS, 'XMP-plus:LicensorName': 'Tous prêts', 'XMP-plus:LicensorURL': DROITS, 'XMP-iptcExt:DigitalSourceType': IA})
    else:
        x.update({'XMP-photoshop:Credit': '%s (%s)' % (c['auteur'], c['source']), 'XMP-xmpRights:WebStatement': LIBRE[c['licence']],
                  'XMP-plus:LicensorName': c['auteur'], 'XMP-plus:LicensorURL': c['page']})
    if c['auteur'] == 'auteur non précisé':
        del x['XMP-dc:Creator']; x['XMP-plus:LicensorName'] = c['source']; x['XMP-photoshop:Credit'] = c['source']
    return x

# Images du site hors guides : fichier, titre, description, générée par IA
SITE = [('og-image.png', 'Tous prêts : votre kit 72 h, pas à pas', "Sac à dos orange avec gourde, radio et lampe torche, et le texte « Votre kit 72 h, pas à pas »", True),
        ('icon-512.png', 'Icône de Tous prêts', "Bouteille d'eau, lampe torche et radio orange sur fond bleu nuit", True),
        ('img/accueil-appli.webp', 'Application Tous prêts : Ma préparation', "Écran « Ma préparation » de l'application Tous prêts : niveau de préparation, prochaine action conseillée et liste des indispensables", False)]

IIM = {'XMP-dc:Title': ('IPTC:ObjectName', 64), 'XMP-dc:Description': ('IPTC:Caption-Abstract', 2000), 'XMP-dc:Creator': ('IPTC:By-line', 32),
       'XMP-photoshop:Credit': ('IPTC:Credit', 32), 'XMP-dc:Rights': ('IPTC:CopyrightNotice', 128)}
def court(s, n):
    while len(s.encode()) > n: s = s[:-1]
    return s.strip()

def main():
    exe = os.environ.get('EXIFTOOL') or shutil.which('exiftool')
    if not exe: sys.exit('exiftool introuvable : apt install libimage-exiftool-perl')
    credits = {c['slug']: c for c in json.load(open('img/photos/credits.json', encoding='utf-8'))}
    att = {}
    for p in sorted(glob.glob('img/og/*.jpg') + glob.glob('img/og/*.webp')):  # cartes graphiques du site, sans photo ni IA
        s = titre_guide(os.path.splitext(os.path.basename(p))[0])
        att[p] = {'XMP-dc:Title': s, 'XMP-dc:Description': 'Carte de partage du guide : ' + s, 'XMP-dc:Creator': 'Tous prêts', 'XMP-photoshop:Credit': 'Tous prêts',
                  'XMP-dc:Rights': '© Tous prêts. Tous droits réservés.', 'XMP-xmpRights:WebStatement': DROITS, 'XMP-plus:LicensorName': 'Tous prêts', 'XMP-plus:LicensorURL': DROITS}
    for p in sorted(glob.glob('img/photos/*.jpg') + glob.glob('img/photos/*.webp') + glob.glob('img/large/*.jpg')):
        c = credits.get(os.path.splitext(os.path.basename(p))[0])
        if not c: continue
        a = champs(c)
        if p.endswith('.jpg'): a.update({IIM[k][0]: court('Tous prêts (image IA)' if k == 'XMP-photoshop:Credit' and 'IA' in c['licence'] else v, IIM[k][1]) for k, v in list(a.items()) if k in IIM})
        att[p] = a
    for p in sorted(glob.glob('img/photos/480/*.webp') + glob.glob('img/photos/640/*.webp')):  # vignettes : mêmes champs que la photo
        c = credits.get(os.path.splitext(os.path.basename(p))[0])
        if c: att[p] = champs(c)
    for p, titre, desc, ia in SITE:
        a = champs({'slug': titre, 'titre': desc, 'auteur': 'Tous prêts', 'licence': 'IA', 'source': 'ia', 'page': DROITS})
        a['XMP-dc:Title'] = titre
        if not ia: a['XMP-photoshop:Credit'] = 'Tous prêts'; del a['XMP-iptcExt:DigitalSourceType']
        att[p] = a
    lu = {}
    L = list(att)
    r = subprocess.run([exe, '-json', '-G1', '-struct', '-n', '-charset', 'iptc=UTF8', '-XMP:all', '-IPTC:all', '-@', '-'], input='\n'.join(L), capture_output=True, text=True)
    for e in json.loads(r.stdout or '[]'): lu[e['SourceFile']] = e
    def present(p):
        e = lu.get(p, {}); lic = (e.get('XMP-plus:Licensor') or [{}])[0]
        for k, v in att[p].items():
            g = {'XMP-plus:LicensorName': lic.get('LicensorName'), 'XMP-plus:LicensorURL': lic.get('LicensorURL')}.get(k, e.get(k))
            if isinstance(g, list): g = g[0]
            if str(g) != str(v): return False
        return True
    faire = [p for p in L if not present(p)]
    if '--verifie' in sys.argv:
        print(len(L), 'images créditées,', len(faire), 'à baliser', faire[:5]); return 1 if faire else 0
    if faire:
        cles = sorted({k for p in faire for k in att[p]})
        with tempfile.NamedTemporaryFile('w', suffix='.args', delete=False, encoding='utf-8') as f:
            for p in faire:
                f.write('-overwrite_original\n-n\n-api\nCompact=NoPadding,Shorthand\n')
                f.write('-XMP:all=\n-IPTC:all=\n')  # repart de zéro : pas d'ancien crédit ni de mots-clés empilés
                if p.endswith('.jpg'): f.write('-IPTC:CodedCharacterSet=\x1b%G\n')
                for k, v in att[p].items(): f.write('-%s=%s\n' % (k, v.replace('\n', ' ')))
                f.write(p + '\n-execute\n')
        r = subprocess.run([exe, '-charset', 'iptc=UTF8', '-@', f.name], capture_output=True, text=True); os.unlink(f.name)
        if r.stderr.strip(): print(r.stderr[:1500])
    print(len(L), 'images créditées,', len(faire), 'balisées'); return 0
if __name__ == '__main__': sys.exit(main())
