#!/usr/bin/env python3
"""zoom_v50.py — Accueil : corrige le débordement horizontal quand le réglage
« Grand texte » / « Très grand texte » est actif (body zoom 1.15 / 1.3).
Les largeurs pleine page en 100vw ignorent le zoom : on les divise par --zf.
Idempotent. À relancer après tout script qui réécrit le CSS de index.html."""
import os, re, sys
SITE = sys.argv[1] if len(sys.argv) > 1 else "."
def main():
    p = os.path.join(SITE, "index.html"); s = open(p, encoding="utf-8").read(); o = s
    s = re.sub(r"100vw(?! / var\(--zf)", "100vw / var(--zf,1)", s)
    css = '<style id="v50-zoom">:root{--zf:1}html.ts-large{--zf:1.15}html.ts-xlarge{--zf:1.3}html.ts-large .topbar .v9-lbl,html.ts-xlarge .topbar .v9-lbl{display:none}@media (max-width:1499px){html.ts-xlarge .v21-site a:not(.v21-cta){display:none}}@media (max-width:1299px){html.ts-large .v21-site a:not(.v21-cta){display:none}}</style>'
    s = re.sub(r'\n?<style id="v50-zoom">.*?</style>', "", s, flags=re.S).replace("</head>", css + "\n</head>", 1)
    if s != o: open(p, "w", encoding="utf-8").write(s)
    print("zoom_v50 :", "modifié" if s != o else "inchangé", s.count("100vw / var(--zf,1)"))
if __name__ == "__main__": main()
