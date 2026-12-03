#!/usr/bin/env python3
"""liens_v46.py — ajoute la carte du guide radioamateurs/ADRASEC dans « Réagir en cas de crise » (après Black-out)
et dans « Tous les guides » (après Radio à piles). Idempotent."""
import os, sys
SITE = sys.argv[1] if len(sys.argv) > 1 else "."
CARD = ('<a class="gcard" href="radioamateurs-adrasec-black-out.html"><picture><source srcset="img/photos/radioamateurs-adrasec-black-out.webp" type="image/webp">'
        '<img src="img/photos/radioamateurs-adrasec-black-out.jpg" alt="Illustration générée par IA : station de radioamateur sur batterie, éclairée à la lampe pendant une coupure de courant" width="480" height="270" loading="lazy" decoding="async"></picture>'
        '<span class="gcard-b"><strong>Radioamateurs et ADRASEC</strong><span>Quand téléphone et internet tombent : le rôle des radioamateurs ADRASEC, comment les rejoindre, CB et PMR446…</span></span></a>')
for f, after in (("reagir-en-cas-de-crise.html", "black-out-que-faire.html"), ("tous-les-guides.html", "radio-a-piles-kit-urgence.html")):
    p = os.path.join(SITE, f); s = open(p, encoding="utf-8").read()
    if 'class="gcard" href="radioamateurs-adrasec-black-out.html"' in s: print(f, ": déjà"); continue
    i = s.find(f'<a class="gcard" href="{after}"'); j = s.find("</a>", i) + 4
    card = CARD.replace('href="radioamateurs-adrasec-black-out.html">', 'href="radioamateurs-adrasec-black-out.html" data-u="equiper" data-p="">', 1) if f == "tous-les-guides.html" else CARD
    if i < 0: print(f, ": ancre absente"); continue
    open(p, "w", encoding="utf-8").write(s[:j] + card + s[j:]); print(f, ": ajouté")
