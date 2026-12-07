#!/usr/bin/env python3
"""import_lot.py — importe un lot de guides rédigés par ChatGPT (tableau JSON) et les publie dans la rubrique voulue.
Usage : python3 import_lot.py _outils/ai/lots/lot_X.json <univers> [ancre-hub]
 - découpe le tableau en _outils/pages_lots/<slug>.json, génère chaque page (newpages_v20.build),
 - ajoute CAT (icône par défaut), UNIV, cartes dans tous-les-guides + page pilier, sitemap.
Le reste (redesign, liens contextuels) est fait par l'appelant."""
import os, sys, json, re, html, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(HERE)
sys.path.insert(0, HERE); import newpages_v20 as base
base.DATE, base.DATE_FR = "2026-12-07", "7 décembre 2026"
lot, univ = sys.argv[1], sys.argv[2]
data = json.load(open(lot, encoding="utf-8"))
ICON = {"reagir": ("siren", "#8A1F2E", "#B83A4A"), "foyer": ("house", "#2E4A6B", "#466E94"), "comprendre": ("book-open", "#1E3A64", "#3462A3")}
os.makedirs(os.path.join(HERE, "pages_lots"), exist_ok=True)
rp = os.path.join(HERE, "redesign.py"); rs = open(rp, encoding="utf-8").read()
slugs = []
for d in data:
    s = d["slug"]; slugs.append(s)
    assert re.fullmatch(r"[a-z0-9-]+", s), s
    assert 25 <= len(d["title"]) <= 65 and 110 <= len(d["desc"]) <= 165, (s, len(d["title"]), len(d["desc"]))
    json.dump(d, open(os.path.join(HERE, "pages_lots", s + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
    out = os.path.join(SITE, s + ".html")
    if os.path.exists(out): print(s, ": existe déjà, ignorée"); continue
    P = dict(slug=s, emoji="📘", title=d["title"], desc=d["desc"], h1=d["h1"], lead=d["lead"], source=d["source"],
             nav_label=d.get("nav_label", d["title"].split(" :")[0]), sections=[tuple(x) for x in d["sections"]],
             faq=[tuple(q) for q in d["faq"]], related=[r for r in d.get("related", []) if os.path.exists(os.path.join(SITE, r + ".html"))])
    base.PAGES.clear(); base.PAGES.append(P); open(out, "w", encoding="utf-8").write(base.build(P))
    if f'"{s}": (' not in rs:
        ic, c1, c2 = ICON.get(univ, ICON["reagir"])
        lab = d.get("nav_label", s).replace('"', "'")
        rs = rs.replace("\n}\nGROUPS = [", f'\n "{s}": ("{univ}", "{ic}", "{c1}", "{c2}", "{lab}"),\n}}\nGROUPS = [', 1)
    print(s, ": écrite", len(d["title"]), len(d["desc"]))
# UNIV
m = re.search(r'\n "%s": \[' % univ, rs)
if m:
    j = rs.find("]", m.end()); body = rs[m.end():j]
    add = "".join(f',"{s}"' for s in slugs if f'"{s}"' not in body)
    rs = rs[:j] + add + rs[j:]
open(rp, "w", encoding="utf-8").write(rs)
# cartes + sitemap
spec = importlib.util.spec_from_file_location("rd", rp); rd = importlib.util.module_from_spec(spec)
os.environ["TP_SITE"] = SITE; spec.loader.exec_module(rd)
pil = rd.PILLARS.get(univ)
for hub in ["tous-les-guides", pil]:
    if not hub: continue
    f = os.path.join(SITE, hub + ".html"); s = open(f, encoding="utf-8").read()
    new = [x for x in slugs if f'class="gcard" href="{x}.html"' not in s]
    if not new: continue
    extra = f' data-u="{univ}" data-p="{univ}"' if hub == "tous-les-guides" else ""
    last = [u for u in rd.UNIV[univ] if f'class="gcard" href="{u}.html"' in s and u not in slugs]
    i = s.find(f'class="gcard" href="{last[-1]}.html"') if last else -1
    if i < 0: print(hub, ": ancre introuvable"); continue
    k = s.find("</a>", i) + 4
    s = s[:k] + "".join(rd.card(x).replace(f'class="gcard" href="{x}.html"', f'class="gcard" href="{x}.html"{extra}', 1) for x in new) + s[k:]
    open(f, "w", encoding="utf-8").write(s); print(hub, ": +", len(new))
sp = os.path.join(SITE, "sitemap.xml"); sm = open(sp, encoding="utf-8").read()
add = "".join(f"  <url><loc>https://tousprets.fr/{x}.html</loc><lastmod>2026-12-07</lastmod></url>\n" for x in slugs if f"/{x}.html<" not in sm)
open(sp, "w", encoding="utf-8").write(sm.replace("</urlset>", add + "</urlset>")); print("sitemap +", add.count("<url>"))
