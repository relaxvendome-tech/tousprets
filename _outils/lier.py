#!/usr/bin/env python3
"""lier.py CIBLE "Texte du lien" PAGE [PAGE…] : ajoute le lien vers CIBLE.html en tête de la liste
« À lire aussi » de chaque page (section voir-aussi, sinon tp-related, sinon dernière liste de guides). Rien si le lien y est déjà."""
import sys, re, html
cible, texte = sys.argv[1], html.escape(sys.argv[2], quote=False).replace("'", '’')
for page in sys.argv[3:]:
    p = page.replace('.html', '') + '.html'; t = open(p, encoding='utf-8').read()
    m = re.search(r'(<section[^>]*id="voir-aussi"(?:(?!</section>).)*?<ul[^>]*>)', t, re.S) or re.search(r'(<(?:section|aside|div|nav)[^>]*(?:id|aria-labelledby)="tp-related[^"]*"(?:(?!</ul>).)*?<ul[^>]*>)', t, re.S)
    if not m: print('PAS DE LISTE', p); continue
    fin = t.index('</ul>', m.end())
    if 'href="%s.html"' % cible in t[m.end():fin]: print('déjà', p); continue
    open(p, 'w', encoding='utf-8').write(t[:m.end()] + '<li><a href="%s.html">%s</a></li>' % (cible, texte) + t[m.end():]); print('ok', p)
