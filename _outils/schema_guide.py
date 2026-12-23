#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""schema_guide : schéma 1200 x 630 d'un guide (image d'en-tête et de partage), aux couleurs du site.

Usage : from schema_guide import schema ; schema('slug', 'Titre', [('icone', 'Mot fort', 'précision', 'ok|non|attention|info')], 'Pied')
Écrit img/og/<slug>.jpg et .webp. Prérequis : playwright (chromium) et Pillow. Une page qui l'affiche doit porter "visuel": "graphique"
dans _outils/catalogue.json. Icônes : Lucide (licence ISC, https://lucide.dev/license)."""
import html, os, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
IC = {"wind": "<path d=\"M12.8 19.6A2 2 0 1 0 14 16H2\" /> <path d=\"M17.5 8a2.5 2.5 0 1 1 2 4H2\" /> <path d=\"M9.8 4.4A2 2 0 1 1 11 8H2\" />",
    "house": "<path d=\"M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8\" /> <path d=\"M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z\" />",
    "droplet": "<path d=\"M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5S5 13 5 15a7 7 0 0 0 7 7\" />",
    "utensils": "<path d=\"M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2\" /> <path d=\"M7 2v20\" /> <path d=\"M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2zm0 0v7\" />",
    "circle-check": "<circle cx=\"12\" cy=\"12\" r=\"10\" /> <path d=\"m16 9-5.5 5.5L8 12\" />",
    "circle-x": "<circle cx=\"12\" cy=\"12\" r=\"10\" /> <path d=\"m15 9-6 6\" /> <path d=\"m9 9 6 6\" />",
    "triangle-alert": "<path d=\"m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3\" /> <path d=\"M12 9v4\" /> <path d=\"M12 17h.01\" />",
    "door-open": "<path d=\"M10 21H2\" /> <path d=\"M10 3H7a2 2 0 0 0-2 2v16\" /> <path d=\"M14 12h.01\" /> <path d=\"M19 21V5a2 2 0 0 0-1.675-1.974l-6.163-1.013A1 1 0 0 0 10 3v18a1 1 0 0 0 1.124.992z\" /> <path d=\"M22 21h-3\" />",
    "hand": "<path d=\"M18 11V6a2 2 0 0 0-2-2 2 2 0 0 0-2 2\" /> <path d=\"M14 10V4a2 2 0 0 0-2-2 2 2 0 0 0-2 2v2\" /> <path d=\"M10 10.5V6a2 2 0 0 0-2-2 2 2 0 0 0-2 2v8\" /> <path d=\"M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15\" />",
    "shower-head": "<path d=\"m4 4 2.5 2.5\" /> <path d=\"M13.5 6.5a4.95 4.95 0 0 0-7 7\" /> <path d=\"M15 5 5 15\" /> <path d=\"M14 17v.01\" /> <path d=\"M10 16v.01\" /> <path d=\"M13 13v.01\" /> <path d=\"M16 10v.01\" /> <path d=\"M11 20v.01\" /> <path d=\"M17 14v.01\" /> <path d=\"M20 11v.01\" />",
    "phone-call": "<path d=\"M13 2a9 9 0 0 1 9 9\" /> <path d=\"M13 6a5 5 0 0 1 5 5\" /> <path d=\"M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384\" />",
    "camera": "<path d=\"M13.997 4a2 2 0 0 1 1.76 1.05l.486.9A2 2 0 0 0 18.003 7H20a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2h1.997a2 2 0 0 0 1.759-1.048l.489-.904A2 2 0 0 1 10.004 4z\" /> <circle cx=\"12\" cy=\"13\" r=\"3\" />",
    "file-text": "<path d=\"M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z\" /> <path d=\"M14 2v5a1 1 0 0 0 1 1h5\" /> <path d=\"M10 9H8\" /> <path d=\"M16 13H8\" /> <path d=\"M16 17H8\" />",
    "landmark": "<path d=\"M10 18v-7\" /> <path d=\"M11.119 2.205a2 2 0 0 1 1.762 0l7.84 3.846A.5.5 0 0 1 20.5 7h-17a.5.5 0 0 1-.22-.949z\" /> <path d=\"M14 18v-7\" /> <path d=\"M18 18v-7\" /> <path d=\"M3 22h18\" /> <path d=\"M6 18v-7\" />",
    "mail-check": "<path d=\"M22 13V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12c0 1.1.9 2 2 2h8\" /> <path d=\"m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7\" /> <path d=\"m16 19 2 2 4-4\" />",
    "key-round": "<path d=\"M2.586 17.414A2 2 0 0 0 2 18.828V21a1 1 0 0 0 1 1h3a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h1a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h.172a2 2 0 0 0 1.414-.586l.814-.814a6.5 6.5 0 1 0-4-4z\" /> <circle cx=\"16.5\" cy=\"7.5\" r=\".5\" fill=\"currentColor\" />",
    "building-2": "<path d=\"M10 12h4\" /> <path d=\"M10 8h4\" /> <path d=\"M14 21v-3a2 2 0 0 0-4 0v3\" /> <path d=\"M6 10H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-2\" /> <path d=\"M6 21V5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v16\" />",
    "scan-search": "<path d=\"M3 7V5a2 2 0 0 1 2-2h2\" /> <path d=\"M17 3h2a2 2 0 0 1 2 2v2\" /> <path d=\"M21 17v2a2 2 0 0 1-2 2h-2\" /> <path d=\"M7 21H5a2 2 0 0 1-2-2v-2\" /> <circle cx=\"12\" cy=\"12\" r=\"3\" /> <path d=\"m16 16-1.9-1.9\" />",
    "eye-off": "<path d=\"M10.733 5.076a10.744 10.744 0 0 1 11.205 6.575 1 1 0 0 1 0 .696 10.8 10.8 0 0 1-1.444 2.49\" /> <path d=\"M14.084 14.158a3 3 0 0 1-4.242-4.242\" /> <path d=\"M17.479 17.499a10.75 10.75 0 0 1-15.417-5.151 1 1 0 0 1 0-.696 10.75 10.75 0 0 1 4.446-5.143\" /> <path d=\"m2 2 20 20\" />",
    "list-checks": "<path d=\"M13 5h8\" /> <path d=\"M13 12h8\" /> <path d=\"M13 19h8\" /> <path d=\"m3 17 2 2 4-4\" /> <path d=\"m3 7 2 2 4-4\" />",
    "heart": "<path d=\"M2 9.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5\" />",
    "shopping-cart": "<path d=\"m2.05 2.05 1.099-.028a1 1 0 0 1 1.008.815l2.69 14.347A1 1 0 0 0 7.83 18H18\" /> <path d=\"M4.563 5h16.435a1 1 0 0 1 .981 1.204l-1.026 6.226A2 2 0 0 1 18.962 14H6.25\" /> <circle cx=\"18\" cy=\"20\" r=\"2\" /> <circle cx=\"8\" cy=\"20\" r=\"2\" />",
    "refresh-cw": "<path d=\"M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8\" /> <path d=\"M21 3v5h-5\" /> <path d=\"M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16\" /> <path d=\"M8 16H3v5\" />",
    "lightbulb": "<path d=\"M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5\" /> <path d=\"M9 18h6\" /> <path d=\"M10 22h4\" />",
    "router": "<rect width=\"20\" height=\"8\" x=\"2\" y=\"14\" rx=\"2\" /> <path d=\"M6.01 18H6\" /> <path d=\"M10.01 18H10\" /> <path d=\"M15 10v4\" /> <path d=\"M17.84 7.17a4 4 0 0 0-5.66 0\" /> <path d=\"M20.66 4.34a8 8 0 0 0-11.31 0\" />",
    "refrigerator": "<path d=\"M5 6a4 4 0 0 1 4-4h6a4 4 0 0 1 4 4v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2z\" /> <path d=\"M5 10h14\" /> <path d=\"M15 7v6\" />",
    "bed": "<path d=\"M2 4v16\" /> <path d=\"M2 8h18a2 2 0 0 1 2 2v10\" /> <path d=\"M2 17h20\" /> <path d=\"M6 8v9\" />",
    "cooking-pot": "<path d=\"M2 12h20\" /> <path d=\"M20 12v8a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-8\" /> <path d=\"m4 8 16-4\" /> <path d=\"m8.86 6.78-.45-1.81a2 2 0 0 1 1.45-2.43l1.94-.48a2 2 0 0 1 2.43 1.46l.45 1.8\" />",
    "flame": "<path d=\"M12 3q1 4 4 6.5t3 5.5a1 1 0 0 1-14 0 5 5 0 0 1 1-3 1 1 0 0 0 5 0c0-2-1.5-3-1.5-5q0-2 2.5-4\" />",
    "battery-charging": "<path d=\"m11 7-3 5h4l-3 5\" /> <path d=\"M14.856 6H16a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-2.935\" /> <path d=\"M22 14v-4\" /> <path d=\"M5.14 18H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h2.936\" />",
    "sandwich": "<path d=\"m2.37 11.223 8.372-6.777a2 2 0 0 1 2.516 0l8.371 6.777\" /> <path d=\"M21 15a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1h-5.25\" /> <path d=\"M3 15a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h9\" /> <path d=\"m6.67 15 6.13 4.6a2 2 0 0 0 2.8-.4l3.15-4.2\" /> <rect width=\"20\" height=\"4\" x=\"2\" y=\"11\" rx=\"1\" />",
    "shield": "<path d=\"M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z\" />",
    "message-square-warning": "<path d=\"M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z\" /> <path d=\"M12 15h.01\" /> <path d=\"M12 7v4\" />",
    "zap-off": "<path d=\"M10.768 5.111 13.44 2.44a1.5 1.5 0 0 1 2.474 1.561l-1.633 4.625\" /> <path d=\"m18.889 13.232.672-.672A1.5 1.5 0 0 0 18.5 10h-2.844\" /> <path d=\"m2 2 20 20\" /> <path d=\"m7.94 7.94-3.5 3.499A1.5 1.5 0 0 0 5.5 14h4.002a.5.5 0 0 1 .471.666L8.086 20a1.5 1.5 0 0 0 2.475 1.56l5.5-5.5\" />",
    "faucet": "<path d=\"M10.083 5.428 5.57 4.083a2 2 0 1 0 .001 3.834l4.512-1.345\" /> <path d=\"M12 8v3\" /> <path d=\"m13.917 5.428 4.511-1.345a2 2 0 1 1 0 3.834l-4.51-1.345\" /> <path d=\"M18 17v-4.006\" /> <path d=\"M22 11v8\" /> <path d=\"M22 12h-3a1 1 0 0 0-1 .994h-2.539a4 4 0 0 0-6.915-.012L7 13a5 5 0 0 0-5 5v1a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1v-1a1 1 0 0 1 .995-1l1.552.018a4 4 0 0 0 6.907 0L18 17a1 1 0 0 0 1 1h3\" /> <circle cx=\"12\" cy=\"6\" r=\"2\" />",
    "snowflake": "<path d=\"m10 20-1.25-2.5L6 18\" /> <path d=\"M10 4 8.75 6.5 6 6\" /> <path d=\"m14 20 1.25-2.5L18 18\" /> <path d=\"m14 4 1.25 2.5L18 6\" /> <path d=\"m17 21-3-6h-4\" /> <path d=\"m17 3-3 6 1.5 3\" /> <path d=\"M2 12h6.5L10 9\" /> <path d=\"m20 10-1.5 2 1.5 2\" /> <path d=\"M22 12h-6.5L14 15\" /> <path d=\"m4 10 1.5 2L4 14\" /> <path d=\"m7 21 3-6-1.5-3\" /> <path d=\"m7 3 3 6h4\" />",
    "waves": "<path d=\"M2 12q2.5 2 5 0t5 0 5 0 5 0\" /> <path d=\"M2 19q2.5 2 5 0t5 0 5 0 5 0\" /> <path d=\"M2 5q2.5 2 5 0t5 0 5 0 5 0\" />",
    "car": "<path d=\"M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2\" /> <circle cx=\"7\" cy=\"17\" r=\"2\" /> <path d=\"M9 17h6\" /> <circle cx=\"17\" cy=\"17\" r=\"2\" />",
    "flask-conical": "<path d=\"M14 2v6a2 2 0 0 0 .245.96l5.51 10.08A2 2 0 0 1 18 22H6a2 2 0 0 1-1.755-2.96l5.51-10.08A2 2 0 0 0 10 8V2\" /> <path d=\"M6.453 15h11.094\" /> <path d=\"M8.5 2h7\" />",
    "scale": "<path d=\"M12 3v18\" /> <path d=\"m19 8 3 8a5 5 0 0 1-6 0zV7\" /> <path d=\"M3 7h1a17 17 0 0 0 8-2 17 17 0 0 0 8 2h1\" /> <path d=\"m5 8 3 8a5 5 0 0 1-6 0zV7\" /> <path d=\"M7 21h10\" />",
    "power": "<path d=\"M12 2v10\" /> <path d=\"M18.4 6.6a9 9 0 1 1-12.77.04\" />",
    "paint-bucket": "<path d=\"M11 7 6 2\" /> <path d=\"M18.992 12H2.041\" /> <path d=\"M21.145 18.38A3.34 3.34 0 0 1 20 16.5a3.3 3.3 0 0 1-1.145 1.88c-.575.46-.855 1.02-.855 1.595A2 2 0 0 0 20 22a2 2 0 0 0 2-2.025c0-.58-.285-1.13-.855-1.595\" /> <path d=\"m8.5 4.5 2.148-2.148a1.205 1.205 0 0 1 1.704 0l7.296 7.296a1.205 1.205 0 0 1 0 1.704l-7.592 7.592a3.615 3.615 0 0 1-5.112 0l-3.888-3.888a3.615 3.615 0 0 1 0-5.112L5.67 7.33\" />",
    "mountain": "<path d=\"M9.895 2.553a1 1 0 0 0-1.777-.021l-.061.135-6 17A1 1 0 0 0 3 21h18a1 1 0 0 0 .942-1.336l-5-14a1 1 0 0 0-1.717-.296l-1.208 1.993a1 1 0 0 1-1.752-.067z\" />",
    "cloud-rain": "<path d=\"M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242\" /> <path d=\"M16 14v6\" /> <path d=\"M8 14v6\" /> <path d=\"M12 16v6\" />",
    "lock": "<rect width=\"18\" height=\"11\" x=\"3\" y=\"11\" rx=\"2\" ry=\"2\" /> <path d=\"M7 11V7a5 5 0 0 1 10 0v4\" />",
    "thermometer-snowflake": "<path d=\"m10 20-1.25-2.5L6 18\" /> <path d=\"M10 4 8.75 6.5 6 6\" /> <path d=\"M10.585 15H10\" /> <path d=\"M2 12h6.5L10 9\" /> <path d=\"M20 14.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0z\" /> <path d=\"m4 10 1.5 2L4 14\" /> <path d=\"m7 21 3-6-1.5-3\" /> <path d=\"m7 3 3 6h2\" />"}
COUL = {'ok': '#1F6B4A', 'non': '#A5352B', 'attention': '#A84F0A', 'info': '#2A5F9E'}

def page(titre, lignes, pied):
    n = len(lignes); h, ic, fs, fe = (96, 54, 52, 37) if n <= 4 else (76, 44, 43, 32); gap = 12 if n <= 4 else 10; e = html.escape
    r = ''.join('<div class="r" style="background:%s"><svg viewBox="0 0 24 24">%s</svg><strong>%s</strong><em>%s</em></div>' % (COUL[t], IC[i], e(a), e(b)) for i, a, b, t in lignes)
    return """<!doctype html><html lang="fr"><meta charset="utf-8"><style>
@font-face{font-family:I;src:url(file://%s/fonts/inter-latin-wght-normal.woff2);font-weight:100 900}
*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;font-family:I;color:#fff;background:linear-gradient(135deg,#1E4F8C,#0F2440);position:relative;overflow:hidden;padding:38px 60px 0}
body:before{content:"";position:absolute;width:600px;height:600px;border-radius:50%%;right:-300px;top:-300px;background:rgba(255,255,255,.06)}
.h{display:flex;align-items:center;gap:20px;position:relative}.h img{width:68px;height:68px;border-radius:16px}.h b{font-size:44px;font-weight:800;letter-spacing:-1px;line-height:1.05}.h span{margin-left:auto;font-size:26px;color:#9EC2F0;font-weight:600}
.r{display:flex;align-items:center;height:%dpx;border-radius:18px;padding:0 26px;margin-top:%dpx;position:relative;white-space:nowrap}.h+.r{margin-top:26px}
.r svg{width:%dpx;height:%dpx;flex:none;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;margin-right:22px}
.r strong{font-size:%dpx;font-weight:800;letter-spacing:-1.2px;margin-right:18px}.r em{font-style:normal;font-size:%dpx;font-weight:600;letter-spacing:-.4px}
p{position:absolute;left:60px;bottom:24px;font-size:27px;color:#C9DDF7;font-weight:500}</style>
<body><div class="h"><img src="file://%s/icon-512.png"><b>%s</b><span>tousprets.fr</span></div>%s<p>%s</p></body></html>""" % (ROOT, h, gap, ic, ic, fs, fe, ROOT, e(titre), r, e(pied))

def schema(*series):
    """series : tuples (slug, titre, lignes, pied)."""
    from PIL import Image
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={'width': 1200, 'height': 630})
        for slug, titre, lignes, pied in series:
            with tempfile.TemporaryDirectory() as d:
                f = os.path.join(d, 's.html'); open(f, 'w', encoding='utf-8').write(page(titre, lignes, pied))
                g.goto('file://' + f); g.wait_for_timeout(250)
                trop = g.evaluate("[...document.querySelectorAll('.r')].filter(r=>[...r.children].pop().getBoundingClientRect().right>r.getBoundingClientRect().right-20).map(r=>r.innerText).concat(document.querySelector('.h b').getBoundingClientRect().right>document.querySelector('.h span').getBoundingClientRect().left-10?['TITRE']:[])")
                if trop: print('TROP LONG', slug, trop)
                q = os.path.join(d, 's.png'); g.screenshot(path=q); im = Image.open(q).convert('RGB'); s = os.path.join(ROOT, 'img/og', slug)
                im.save(s + '.jpg', 'JPEG', quality=88, progressive=True); im.save(s + '.webp', 'WEBP', quality=86, method=6)
        b.close()

def figure(slug, alt):
    """Balise de la figure à placer en tête de page (gabarit_guide.guide, argument figure)."""
    return ('<figure class="hero-img guide-photo schema"><picture><source srcset="img/og/%s.webp" type="image/webp"><img src="img/og/%s.jpg" alt="%s" '
            'width="1200" height="630" fetchpriority="high" decoding="async"></picture></figure>\n') % (slug, slug, html.escape(alt, quote=True))

def partage(series):
    """Image de partage 1200 x 630 : titre et quatre images (img/picto). series : (slug, titre, cartes de gabarit_guide.images)."""
    from PIL import Image
    from playwright.sync_api import sync_playwright
    C = {'ok': '#256B42', 'non': '#B8352A', 'att': '#D9731A', '': '#1E4F8C'}; e = html.escape
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={'width': 1200, 'height': 630})
        for slug, titre, cartes in series:
            k = ''.join('<li style="border-bottom-color:%s"><img src="file://%s/img/picto/%s.webp"><b>%s</b><i>%s</i></li>' % (C[t], ROOT, i, e(a), e(z)) for i, a, z, t in cartes)
            h = """<!doctype html><meta charset="utf-8"><style>@font-face{font-family:I;src:url(file://%s/fonts/inter-latin-wght-normal.woff2);font-weight:100 900}*{box-sizing:border-box;margin:0;padding:0}
body{width:1200px;height:630px;font-family:I;background:linear-gradient(160deg,#F7FAFD,#DCE8F6);padding:44px 50px;color:#14233A}h1{font-size:50px;line-height:1.12;letter-spacing:-1.2px;height:116px;display:flex;align-items:center;font-weight:800}
ul{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:20px}li{background:#fff;border-radius:26px;border-bottom:9px solid;height:330px;padding:24px 12px 0;text-align:center;box-shadow:0 10px 30px rgba(15,36,64,.10)}li img{width:158px;height:158px}
b{display:block;font-size:30px;line-height:1.12;letter-spacing:-.6px;margin-top:12px}i{display:block;font-style:normal;font-size:22px;color:#4A5B72;margin-top:6px;line-height:1.2}p{margin-top:22px;display:flex;align-items:center;gap:14px;font-size:27px;font-weight:700;color:#1E4F8C}p img{width:50px;border-radius:12px}</style>
<h1>%s</h1><ul>%s</ul><p><img src="file://%s/icon-512.png">tousprets.fr</p>""" % (ROOT, e(titre), k, ROOT)
            with tempfile.TemporaryDirectory() as d:
                f = os.path.join(d, 's.html'); open(f, 'w', encoding='utf-8').write(h); g.goto('file://' + f); g.wait_for_timeout(250); q = os.path.join(d, 's.png'); g.screenshot(path=q)
                im = Image.open(q).convert('RGB'); s = os.path.join(ROOT, 'img/og', slug); im.save(s + '.jpg', 'JPEG', quality=88, progressive=True); im.save(s + '.webp', 'WEBP', quality=86, method=6)
        b.close()
