#!/usr/bin/env python3
"""hub_v44.py — relie le guide tsunami : carte dans « Réagir en cas de crise » (après Séisme), lead du hub, sitemap. Idempotent."""
import os, sys
SITE = sys.argv[1] if len(sys.argv) > 1 else "."
CARD = ('<a class="gcard" href="tsunami-que-faire.html"><picture><source srcset="img/photos/preparation-outre-mer.webp" type="image/webp">'
        '<img src="img/photos/preparation-outre-mer.jpg" alt="Illustration : mer agitée sur un littoral : que faire en cas de tsunami" width="480" height="270" loading="lazy" decoding="async"></picture>'
        '<span class="gcard-b"><strong>Tsunami</strong><span>Les signes qui doivent faire partir, l\'alerte CENALT et FR-Alert, l\'évacuation en hauteur et les zones exposées en France…</span></span></a>')
p = os.path.join(SITE, "reagir-en-cas-de-crise.html"); s = open(p, encoding="utf-8").read(); o = s
if 'href="tsunami-que-faire.html"' not in s:
    i = s.find('<a class="gcard" href="seisme-que-faire.html">'); j = s.find("</a>", i) + 4
    if i >= 0: s = s[:j] + CARD + s[j:]
s = s.replace("(inondation, tempête, séisme, feu de forêt,", "(inondation, tempête, séisme, tsunami, feu de forêt,")
if s != o: open(p, "w", encoding="utf-8").write(s)
sm = os.path.join(SITE, "sitemap.xml"); t = open(sm, encoding="utf-8").read()
if "tsunami-que-faire.html" not in t:
    open(sm, "w", encoding="utf-8").write(t.replace("</urlset>", "<url><loc>https://tousprets.fr/tsunami-que-faire.html</loc><lastmod>2026-12-03</lastmod></url>\n</urlset>"))
print("hub_v44 :", "modifié" if s != o else "inchangé")
