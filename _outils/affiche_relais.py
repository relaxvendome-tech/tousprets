#!/usr/bin/env python3
"""affiche_relais.py : affiche A4 « Mon kit d'urgence 72 h » (PDF et image) pour les mairies, écoles et associations.
Écrit affiche-kit-urgence-72h.pdf et img/affiche-kit-urgence-72h.{jpg,webp}. Dépendances : playwright, segno, pillow."""
import base64, io, os, segno
from playwright.sync_api import sync_playwright
from PIL import Image
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')) + '/'
b64 = lambda p, m: 'data:%s;base64,%s' % (m, base64.b64encode(open(R + p, 'rb').read()).decode())
O = [('goutte', 'Eau', '6 litres par personne'), ('conserve', 'Nourriture', '3 jours, sans cuisson, avec un ouvre-boîte'), ('radio', 'Radio', 'à piles ou à manivelle'), ('lampe', 'Lampe', 'de poche ou frontale, avec des piles'),
     ('batterie', 'Batterie externe', 'chargée, avec le câble'), ('pansement', 'Trousse de secours', 'et vos médicaments'), ('papiers', 'Papiers', 'copies dans une pochette étanche'), ('billet', 'Argent liquide', 'en petites coupures'),
     ('manteau', 'Vêtements chauds', 'et une couverture'), ('cle', 'Double des clés', 'maison et voiture')]
q = io.BytesIO(); segno.make('https://tousprets.fr/kit-de-survie-72h.html', error='m').save(q, kind='svg', border=2, scale=4, dark='#14213d')
qr = 'data:image/svg+xml;base64,' + base64.b64encode(q.getvalue()).decode()
H = '''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Mon kit d'urgence 72 h – affiche Tous prêts</title><style>
@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;width:210mm;height:297mm;font-family:Inter,"DejaVu Sans",Arial,sans-serif;color:#14213d;background:#fff;display:flex;flex-direction:column}
header{background:#14213d;color:#fff;padding:13mm 14mm 10mm}h1{font-size:46pt;line-height:1;margin:0;letter-spacing:-1pt}header p{font-size:17pt;margin:4mm 0 0;color:#dfe7f4}
main{flex:1;padding:8mm 14mm 0;display:grid;grid-template-columns:1fr 1fr;gap:4mm 6mm;align-content:start}
div.c{display:flex;align-items:center;gap:4mm;border:.5mm solid #d5dbe6;border-radius:4mm;padding:3mm 4mm;height:27mm}.c img{width:20mm;height:20mm}.c b{display:block;font-size:17pt;line-height:1.1}.c span{font-size:12.5pt;line-height:1.25;color:#33415c}
.plus{margin:5mm 14mm 0;background:#fff4e8;border-left:2mm solid #d9731a;border-radius:2mm;padding:4mm 5mm;font-size:13.5pt;line-height:1.35}
footer{display:flex;align-items:center;gap:7mm;padding:6mm 14mm 9mm}footer .qr{width:31mm;height:31mm}footer .t{flex:1;font-size:13pt;line-height:1.35}footer .t strong{font-size:21pt;display:block}footer .t small{font-size:9.5pt;color:#4a5670;display:block;margin-top:1.5mm;line-height:1.35}
footer .u{background:#b8352a;color:#fff;border-radius:3mm;padding:3mm 5mm;text-align:center;font-size:11pt;line-height:1.25}footer .u b{display:block;font-size:25pt;line-height:1}
</style></head><body><header><h1>Mon kit d’urgence 72 h</h1><p>De quoi tenir trois jours chez soi, sans eau ni électricité.</p></header><main>%s</main>
<p class="plus"><b>Et chez vous ?</b> Bébé, animal, lunettes, appareil médical : ajoutez ce dont votre foyer ne peut pas se passer.</p>
<footer><img class="qr" src="%s" alt=""><div class="t">La liste complète, gratuite et sans inscription<strong>tousprets.fr</strong><small>Initiative citoyenne indépendante, pas un service de l’État. D’après le guide « Tous responsables » (SGDSN, 2025).</small></div><div class="u">Urgence<b>112</b>par SMS : 114</div></footer></body></html>''' % (
    ''.join('<div class="c"><img src="%s" alt=""><p style="margin:0"><b>%s</b><span>%s</span></p></div>' % (b64('img/picto/%s.webp' % p, 'image/webp'), a, d) for p, a, d in O), qr)
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2); g.set_content(H, wait_until='load')
    g.pdf(path=R + 'affiche-kit-urgence-72h.pdf', format='A4', print_background=True, prefer_css_page_size=True, tagged=True)
    im = Image.open(io.BytesIO(g.screenshot(clip={'x': 0, 'y': 0, 'width': 794, 'height': 1123}))).convert('RGB'); b.close()
im = im.resize((1240, 1754), Image.LANCZOS); im.save(R + 'img/affiche-kit-urgence-72h.jpg', quality=86, optimize=True, progressive=True); im.save(R + 'img/affiche-kit-urgence-72h.webp', quality=82, method=6)
print('affiche', os.path.getsize(R + 'affiche-kit-urgence-72h.pdf') // 1024, 'Ko')
