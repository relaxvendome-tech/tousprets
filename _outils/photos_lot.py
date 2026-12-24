#!/usr/bin/env python3
"""photos_lot.py DOSSIER : pose d'un coup toutes les photos SLUG.(png|webp|jpg) du dossier dans leurs guides, puis aligne le site.
Les demandes en anglais et les textes alternatifs sont dans photos_ia.json (corriger « alt » après avoir REGARDÉ la photo).
À lancer depuis la racine du dépôt, EXIFTOOL défini. Ensuite : controle.py, test_site.py --rapide, commit."""
import sys, os, re, json, subprocess
dos = sys.argv[1]; fait = []
for x in json.load(open('_outils/photos_ia.json', encoding='utf-8')):
    f = next((p for p in (os.path.join(dos, x['slug'] + e) for e in ('.png', '.webp', '.jpg')) if os.path.exists(p)), None)
    if f:
        subprocess.run([sys.executable, '_outils/pose_image_guide.py', x['slug'], f, x['alt']], check=True); fait.append(x['slug'])
if fait:
    t = open('sw.js', encoding='utf-8').read()
    n = int(re.search(r'tous-prets-v(\d+)', t).group(1)) + 1
    open('sw.js', 'w', encoding='utf-8').write(re.sub(r'tous-prets-v\d+', 'tous-prets-v%d' % n, t))
    for s in (['grandes_images.py', dos], ['balises_images.py'], ['metadonnees.py'], ['dates_editoriales.py', '--ecrire'], ['catalogue.py']):
        subprocess.run([sys.executable, '_outils/' + s[0]] + s[1:], check=True, stdout=subprocess.DEVNULL)
print(len(fait), 'photo(s) posée(s)', *fait)
