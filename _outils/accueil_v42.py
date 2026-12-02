#!/usr/bin/env python3
"""accueil_v42.py — accueil épuré sur le modèle de simplicité de 72heures.eu. Idempotent.

Usage : python3 accueil_v42.py /chemin/du/site   (lancé en fin de chaîne par redesign.py)

1. Héros : fond nuit uni (plus de photo : meilleur LCP), surtitre, H1 en deux temps
   (« Votre kit d'urgence 72 h, » + « calculé pour votre foyer. » en couleur), une phrase, 2 boutons, garanties.
2. Corrige les blocs « Créer la checklist complète » en double (et les </section> orphelins
   qui sortaient la suite de l'accueil de #screen-home).
3. « Pourquoi 72 heures » : 3 cartes courtes au lieu d'une liste de définitions.
4. Situations / publics / ressources : grilles de pastilles sur 2 colonnes (mobile) au lieu de longues listes.
5. Bloc « Soutenir » discret avant l'appel final ; pied de page au vouvoiement, sans « V1 ».
6. Bloc CSS <style id="v42-css"> (remplacé à chaque passage).
"""
import os, re, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "."
IDX = os.path.join(SITE, "index.html")

HERO = '''<div class="lp-hero v42-hero">
        <div class="lp-hero-in">
          <p class="v15-kicker">Gratuit · Hors ligne · Sans compte</p>
          <h1 id="lpT">Votre kit d’urgence 72 h, <span class="v42-hl">calculé pour votre foyer.</span></h1>
          <p class="lp-value">Indiquez qui vit chez vous : les quantités d’eau, de nourriture et d’équipement s’affichent tout de suite. Cochez ensuite ce que vous avez déjà.</p>
          <p class="lp-cta v14-cta"><a class="lp-btn lp-btn1" href="#v22-calc">Calculer ma liste</a><a class="lp-btn lp-btn2" href="reagir-en-cas-de-crise.html" data-v14go="guides">Bons réflexes</a></p>
          <p class="v30-mention">Outil citoyen indépendant, d’après le guide public <a href="https://www.sgdsn.gouv.fr/publications/guide-tous-responsables">« Tous responsables »</a> (SGDSN).</p>
        </div>
      </div>'''

WHY = '''<div class="lp-sec v30-sec" aria-labelledby="v30-72"><h2 class="lp-h" id="v30-72">Pourquoi 72 heures</h2><ul class="v42-cards" role="list"><li><span class="v42-em" aria-hidden="true">🚒</span><b>Les secours priorisent</b><span>Pendant une crise, ils vont d’abord vers les situations les plus graves.</span></li><li><span class="v42-em" aria-hidden="true">💧</span><b>Tenir sans réseau</b><span>Eau, repas, lumière et soins, le temps que l’électricité ou les commerces reviennent.</span></li><li><span class="v42-em" aria-hidden="true">🧭</span><b>Garder la tête froide</b><span>Ce qui est préparé à l’avance n’est plus à improviser dans l’urgence.</span></li></ul><p class="v42-src">Durée recommandée par le <a href="https://www.sgdsn.gouv.fr/publications/guide-tous-responsables">SGDSN</a> et la <a href="https://commission.europa.eu/topics/preparedness_fr">stratégie européenne de préparation</a>.</p></div>'''

SUPPORT = '<div class="lp-sec v30-sec v42-support"><p><span aria-hidden="true">♥</span> Tous prêts est gratuit, sans publicité, tenu par une seule personne. <a href="soutenir.html">Soutenir le projet</a></p></div>'

CSS = '''<style id="v42-css">
/* v42 : accueil épuré (_outils/accueil_v42.py) */
#screen-home .lp-hero.v42-hero{position:relative;background:var(--night,#0F2440);color:#fff;border-radius:20px;padding:44px 22px 36px;margin:0 0 22px;min-height:0;overflow:hidden}
#screen-home .lp-hero.v42-hero::before,#screen-home .lp-hero.v42-hero::after{display:none}
#screen-home .v42-hero .lp-hero-in{position:static;max-width:44rem;margin:0 auto;padding:0;background:none;text-align:left}
#screen-home .v42-hero .v15-kicker{margin:0 0 14px;color:#F4B37A;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
#screen-home .v42-hero h1{margin:0 0 16px;color:#fff;font-size:clamp(2rem,1.2rem + 4.2vw,3.6rem);line-height:1.06;letter-spacing:-.02em;font-weight:800}
#screen-home .v42-hl{color:#F0923A;display:block}
#screen-home .v42-hero .lp-value{margin:0 0 24px;color:#D6DEE8;font-size:1.08rem;line-height:1.55;max-width:36rem;font-weight:400}
#screen-home .v42-hero .lp-cta{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 18px}
#screen-home .v42-hero .lp-btn{min-height:48px;display:inline-flex;align-items:center;padding:0 22px;border-radius:12px;font-weight:700;text-decoration:none}
#screen-home .v42-hero .lp-btn1{background:var(--accent,#D9731A);color:#fff;border:0}
#screen-home .v42-hero .lp-btn2{background:transparent;color:#fff;border:1.5px solid rgba(255,255,255,.55)}
#screen-home .v42-hero .lp-btn2:hover{background:rgba(255,255,255,.1)}
#screen-home .v42-hero .v30-mention{margin:0;color:#AEBBCD;font-size:13.5px}
#screen-home .v42-hero .v30-mention a{color:#fff}
#screen-home .v42-hero .v30-garanties{display:none}
#screen-home .v30-sec{margin:46px 0 0}
#screen-home .v30-sec .lp-h{font-size:clamp(1.35rem,1.1rem + 1vw,1.75rem);margin:0 0 14px;letter-spacing:-.01em}
.v42-cards{display:grid;grid-template-columns:1fr;gap:10px;list-style:none;margin:0;padding:0}
.v42-cards li{display:grid;grid-template-columns:auto 1fr;gap:2px 12px;align-items:start;padding:16px;border:1px solid var(--line,#D6DEE8);border-radius:14px;background:var(--bg-raised,#fff)}
.v42-cards .v42-em{grid-row:span 2;font-size:24px;line-height:1.2}
.v42-cards b{font-size:16.5px}
.v42-cards li>span:last-child{color:var(--text-dim,#4A5B72);font-size:15px;line-height:1.45}
.v42-src{margin:10px 2px 0;font-size:13.5px;color:var(--text-dim,#4A5B72)}
@media (min-width:700px){.v42-cards{grid-template-columns:repeat(3,1fr)}.v42-cards li{grid-template-columns:1fr}.v42-cards .v42-em{grid-row:auto}#screen-home .lp-hero.v42-hero{padding:64px 48px 52px}}
#screen-home .v30-links{display:grid;grid-template-columns:1fr 1fr;gap:8px}
#screen-home .v30-links li{margin:0}
#screen-home .v30-links li a{display:flex;align-items:center;min-height:48px;height:100%;box-sizing:border-box}
#screen-home .v30-links li.v30-two{grid-column:span 2}
@media (min-width:700px){#screen-home .v30-links{grid-template-columns:repeat(3,1fr)}#screen-home .v30-links li.v30-two{grid-column:auto}}
#screen-home .v30-paths{gap:10px}
.v42-support{text-align:center}
.v42-support p{margin:0;padding:14px 16px;border-radius:14px;background:var(--bg-soft,#EAF0F7);font-size:15px}
.v42-support span{color:#D64545}
.v42-support a{font-weight:700}
#screen-home .v30-links{grid-auto-flow:row dense}
@media (max-width:699px){#screen-home .v42-hero .lp-btn{flex:1 1 auto;justify-content:center}}
@media (min-width:700px){#screen-home .v31-menu,#screen-home #v30-home{--v42w:min(1120px,calc(100vw - 48px));width:var(--v42w);max-width:none;margin-left:calc((100% - var(--v42w))/2)}#screen-home .v31-menu ul{width:100%}#screen-home .v31-menu ul{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}#screen-home .v31-menu a{flex-direction:row;min-height:44px;padding:8px 14px;font-size:14px;white-space:nowrap}}
</style>'''


def main():
    s = open(IDX, encoding="utf-8").read()
    o = s
    # 1. héros
    s = re.sub(r'<div class="lp-hero[^"]*">.*?</div>\s*</div>(?=\s*<section class="v22-calc")', lambda m: HERO, s, count=1, flags=re.S)
    # 2. CTA en double + </section> orphelins (on garde la 1re occurrence, celle qui ferme #v22-calc)
    dup = re.compile(r'\n?<!--/v31-stock--><p class="v22-cta">.*?</p>\s*</section>', re.S)
    ms = list(dup.finditer(s))
    for m in reversed(ms[1:]):
        s = s[:m.start()] + s[m.end():]
    # 3. pourquoi 72 h
    s = re.sub(r'<div class="lp-sec v30-sec" aria-labelledby="v30-72">.*?</div>(?=\s*<div class="lp-sec v30-sec" aria-labelledby="v30-paths">)',
               lambda m: WHY, s, count=1, flags=re.S)
    # 5. soutenir avant l'appel final
    s = re.sub(r'\n?<div class="lp-sec v30-sec v42-support">.*?</div>', "", s, flags=re.S)
    s = s.replace('<div class="lp-sec v30-sec v30-final">', SUPPORT + '\n<div class="lp-sec v30-sec v30-final">', 1)
    # pied de page : vouvoiement, plus de « V1 »
    s = s.replace("V1 gratuite — tout reste enregistré uniquement sur cet appareil",
                  "Gratuit — tout reste enregistré uniquement sur cet appareil")
    s = s.replace("En cas de doute, suis toujours les consignes des autorités locales.",
                  "En cas de doute, suivez toujours les consignes des autorités locales.")
    # 6. CSS
    s = re.sub(r'\n?<style id="v42-css">.*?</style>', "", s, flags=re.S)
    s = s.replace("</head>", CSS + "\n</head>", 1)
    if s != o:
        open(IDX, "w", encoding="utf-8").write(s)
    print("accueil_v42 :", "modifié" if s != o else "inchangé", f"(CTA en double retirés : {max(0, len(ms) - 1)})")


if __name__ == "__main__":
    main()
