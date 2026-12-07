# -*- coding: utf-8 -*-
"""newpages_v58 : 4 guides outre-mer (eau, moustiques, volcan, submersion) rédigés par ChatGPT, relus.
Lit _outils/pages_v58/<slug>.json ({slug,title,desc,h1,lead,source,sections,faq,related}) et construit chaque page.
Usage : python3 newpages_v58.py /chemin/du/site [--force]"""
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newpages_v20 as base

base.DATE, base.DATE_FR = "2026-12-07", "7 décembre 2026"
EMOJI = {"gestes-premiers-secours-urgence": "⛑️", "incendie-habitation-evacuation": "🔥", "catastrophe-naturelle-assurance-indemnisation": "📄", "fuite-gaz-odeur-gaz-que-faire": "⚠️"}

if __name__ == "__main__":
    SITE = base.SITE
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages_v58", "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        P = dict(slug=d["slug"], emoji=EMOJI.get(d["slug"], "📘"), title=d["title"], desc=d["desc"], h1=d["h1"],
                 lead=d["lead"], source=d["source"], nav_label=d.get("nav_label", d["title"].split(" :")[0]),
                 sections=[tuple(s) for s in d["sections"]], faq=[tuple(q) for q in d["faq"]],
                 related=d.get("related", []))
        base.PAGES.clear(); base.PAGES.append(P)
        out = os.path.join(SITE, P["slug"] + ".html")
        if os.path.exists(out) and "--force" not in sys.argv:
            print(P["slug"], ": existe déjà"); continue
        open(out, "w", encoding="utf-8").write(base.build(P))
        print(P["slug"], ": écrite", len(P["title"]), len(P["desc"]))
