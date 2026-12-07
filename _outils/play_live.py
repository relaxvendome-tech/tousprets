#!/usr/bin/env python3
"""play_live.py — à lancer UNE FOIS l'appli publique sur Google Play (app.thesurvivaliste.prep).
- aide-application.html : réponse « L'application Android est-elle disponible ? » -> lien Google Play ;
- manifest.json : related_applications (sans prefer_related_applications, la PWA reste proposée).
Idempotent. Usage : python3 _outils/play_live.py ."""
import sys, os, re, json
SITE = sys.argv[1] if len(sys.argv) > 1 else "."
URL = "https://play.google.com/store/apps/details?id=app.thesurvivaliste.prep"
p = os.path.join(SITE, "aide-application.html"); s = open(p, encoding="utf-8").read()
old = re.search(r"(<summary>L&#x27;application Android est-elle disponible\s?\?</summary><p>)(.*?)(</p>)", s)
if old and URL not in s:
    new = ("Oui. L'application Android est disponible gratuitement sur Google Play : "
           f'<a href="{URL}" rel="noopener">télécharger Tous prêts sur Google Play</a>. '
           "La PWA reste disponible pour les autres appareils, avec le même contenu.")
    s = s[:old.start(2)] + new + s[old.end(2):]
    s = s.replace("Elle est en cours de publication sur Google Play", "Elle est disponible sur Google Play")
    open(p, "w", encoding="utf-8").write(s); print("aide-application : lien Google Play ajouté")
m = os.path.join(SITE, "manifest.json"); d = json.load(open(m, encoding="utf-8"))
if not any(a.get("id") == "app.thesurvivaliste.prep" for a in d.get("related_applications", [])):
    d.setdefault("related_applications", []).append({"platform": "play", "url": URL, "id": "app.thesurvivaliste.prep"})
    json.dump(d, open(m, "w", encoding="utf-8"), ensure_ascii=False, indent=2); print("manifest : related_applications ajouté")
