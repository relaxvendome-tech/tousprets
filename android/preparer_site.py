"""Copie allégée du site dans l'appli : pas d'outils ni de cartes de partage, une seule version de chaque photo (WebP).
Usage : python3 android/preparer_site.py site-src android/app/src/main/assets/site"""
import os, re, shutil, sys
src, dst = sys.argv[1:3]
shutil.rmtree(dst, ignore_errors=True)
def ignore(d, noms):
    r = os.path.relpath(d, src); out = {n for n in noms if n.startswith('.') or n.startswith('_')}
    if r == '.': out |= {n for n in noms if n.endswith(('.txt', '.md', '.xml')) or n in ('CNAME', 'favicon.ico')}
    if r == 'img': out |= {'og', 'large'} & set(noms)  # cartes et grandes images de partage : inutiles dans l'appli
    if r.startswith(os.path.join('img', 'photos')): out |= {n for n in noms if n.endswith('.jpg') and n[:-4] + '.webp' in noms}
    return out
shutil.copytree(src, dst, ignore=ignore)
n = manque = 0
for f in sorted(os.listdir(dst)):
    if not f.endswith('.html'): continue
    p = os.path.join(dst, f); t = open(p, encoding='utf-8').read()
    def r(m):
        w = m.group(2) + '.webp'
        return m.group(1) + w if os.path.exists(os.path.join(dst, w)) else m.group(0)
    # Aucune statistique dans l'appli (fiche Play : aucune donnée collectée)
    t = re.sub(r'<script[^>]*data-goatcounter=[^>]*></script>', '', t)
    if 'data-goatcounter=' in t: sys.exit('statistiques encore présentes : ' + f)
    t = re.sub(r'(\bsrc=")(img/[^"]+)\.jpg', r, t); open(p, 'w', encoding='utf-8').write(t); n += 1
    for x in set(re.findall(r'img/og/[^"\')\s]+', re.sub(r'<(?:meta|script)\b.*?>(?:[^<]*</script>)?', '', t, flags=re.S))):
        if os.path.exists(os.path.join(src, x)): os.makedirs(os.path.join(dst, 'img/og'), exist_ok=True); shutil.copy(os.path.join(src, x), os.path.join(dst, x))
    for x in re.findall(r'<img[^>]+src="((?!https?:|data:)[^"\'+]+)"', t):
        if not os.path.exists(os.path.join(dst, x.split('?')[0])): manque += 1; print('image absente', f, x)
taille = sum(os.path.getsize(os.path.join(a, x)) for a, _, b in os.walk(dst) for x in b)
print(n, 'pages,', round(taille / 1e6, 1), 'Mo,', manque, 'image(s) absente(s)')
sys.exit(1 if manque or not os.path.exists(os.path.join(dst, 'index.html')) else 0)
