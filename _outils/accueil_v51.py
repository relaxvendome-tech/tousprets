#!/usr/bin/env python3
"""accueil_v51.py — Accueil, meilleure configuration après comparaison (déc. 2026) :
- un seul menu (72heures.eu) : en-tête = logo + « Ouvrir ma checklist » + Réglages/Urgence,
  les liens en double avec la barre de menu de l'appli sont masqués ;
- bandeau compact (kitdurgence72h.org) : la liste du stock arrive plus vite ;
- encadré « L'essentiel en 30 secondes » (4 faits citables) sous le bandeau.
Idempotent."""
import os, re, sys
SITE = sys.argv[1] if len(sys.argv) > 1 else "."
TILES = [
    ("Pourquoi 72 heures ?", "Lors d'une crise majeure, les secours vont d'abord aux situations les plus graves : chaque foyer doit pouvoir tenir 3 jours seul.", "kit-urgence-72h-gouvernement.html", "Le guide de l'État"),
    ("Combien d'eau ?", "6 litres par personne pour 72 heures, en bouteilles. L'hygiène demande de l'eau en plus.", "combien-eau-stocker-par-personne.html", "Calculer l'eau"),
    ("Quand vérifier ?", "Au moins une fois par an, idéalement deux, par exemple à chaque changement d'heure.", "checklist-kit-urgence-72h.html", "La checklist"),
    ("Est-ce obligatoire ?", "Non : c'est une recommandation de l'État, dans le guide « Tous responsables ». Le kit se réunit soi-même, sans rien acheter de spécial.", "kit-de-survie-72h-pas-cher.html", "Petit budget"),
]
CSS = """<style id="v51-css">
/* v51 : un seul menu, bandeau compact, encadré L'essentiel (_outils/accueil_v51.py) */
html:not(.in-app):has(#screen-home.active) .topbar .v21-site a:not(.v21-cta){display:none}
#screen-home .lp-hero.v42-hero{padding:34px 22px 28px;margin:0 0 16px}
@media (min-width:700px){#screen-home .lp-hero.v42-hero{padding:40px 48px 34px}}
#screen-home .v42-hero h1{font-size:clamp(1.85rem,1.2rem + 2.6vw,2.8rem);margin:0 0 12px}
#screen-home .v42-hero .v15-kicker{margin:0 0 10px}
#screen-home .v42-hero .lp-value{margin:0 0 18px}
#screen-home .v42-hero .lp-cta{margin:0 0 12px}
.v51-ess{margin:0 0 22px;padding:18px 18px 16px;border:1px solid var(--line,#D6DEE8);border-radius:16px;background:var(--bg-soft,#F2F5F9)}
.v51-ess h2{font-size:1.05rem;margin:0 0 12px;font-weight:800;letter-spacing:0}
.v51-ess ul{list-style:none;margin:0;padding:0;display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr))}
.v51-ess li{margin:0}
.v51-ess .v51-q{display:block;font-size:13px;font-weight:700;color:var(--text-dim,#4A5B72);text-transform:uppercase;letter-spacing:.04em;margin:0 0 4px}
.v51-ess p{margin:0 0 4px;font-size:15px;line-height:1.45;color:var(--text,#1F2D3D)}
.v51-ess a{font-size:14px;font-weight:600}
</style>"""
def main():
    p = os.path.join(SITE, "index.html"); s = open(p, encoding="utf-8").read(); o = s
    items = "".join(f'<li><span class="v51-q">{q}</span><p>{a}</p><a href="{h}">{l}</a></li>' for q, a, h, l in TILES)
    block = f'<!--v51--><section class="v51-ess" aria-labelledby="v51T"><h2 id="v51T">L’essentiel en 30 secondes</h2><ul>{items}</ul></section><!--/v51-->'
    s = re.sub(r'<!--v51-->.*?<!--/v51-->', "", s, flags=re.S)
    anchor = '<section class="v22-calc" id="v22-calc"'
    assert anchor in s
    s = s.replace(anchor, block + "\n\n      " + anchor, 1)
    s = re.sub(r'\n?<style id="v51-css">.*?</style>', "", s, flags=re.S).replace("</head>", CSS + "\n</head>", 1)
    if s != o: open(p, "w", encoding="utf-8").write(s)
    print("accueil_v51 :", "modifié" if s != o else "inchangé")
if __name__ == "__main__": main()
