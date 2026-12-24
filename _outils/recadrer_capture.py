#!/usr/bin/env python3
"""recadrer_capture.py SLUG [CAPTURE [DOSSIER]] : prend la capture (par défaut la plus récente de /tmp/claude-tool-results),
enlève le fond uni autour de l'image et l'enregistre dans ../lot/SLUG.jpg (ou DOSSIER/SLUG.jpg). À lancer depuis la racine du dépôt."""
import sys, os, glob
from PIL import Image, ImageChops
slug = sys.argv[1]
cap = sys.argv[2] if len(sys.argv) > 2 else max(glob.glob('/tmp/claude-tool-results/**/*.[jp][pn]*g', recursive=True), key=os.path.getmtime)
im = Image.open(cap).convert('RGB')
fond = Image.new('RGB', im.size, im.getpixel((2, 2)))
m = ImageChops.difference(im, fond).convert('L').point(lambda v: 255 if v > 24 else 0)
W, H = im.size; px = m.load()
lig = [y for y in range(H) if sum(1 for x in range(0, W, 4) if px[x, y]) > W / 4 * .3]
col = [x for x in range(W) if sum(1 for y in range(0, H, 4) if px[x, y]) > H / 4 * .3]
if not lig or not col: sys.exit('image introuvable dans la capture : %s' % cap)
im = im.crop((col[0], lig[0], col[-1] + 1, lig[-1] + 1)); w, h = im.size
if w < 1000 or not 1.5 < w / h < 2: sys.exit('capture à refaire : image de %d×%d (il faut du 16:9, 1 000 pixels de large au minimum)' % (w, h))
dos = sys.argv[3] if len(sys.argv) > 3 else '../lot'
os.makedirs(dos, exist_ok=True); im.save('%s/%s.jpg' % (dos, slug), quality=95); print('ok', slug, im.size, os.path.basename(cap))
