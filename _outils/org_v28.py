#!/usr/bin/env python3
"""org_v28.py — organisation du site (audit 20 agents + Gemini, 01/12/2026). Idempotent.

Usage : python3 org_v28.py /chemin/du/site   (lancé en fin de chaîne par redesign.py)
1. Pied de page allégé : 7 rubriques (hubs) + essentiels + à propos (au lieu de 38 liens vers des guides profonds).
2. tous-les-guides.html : lien « Voir la rubrique » vers le hub sous chaque titre de section.
3. preparation-outre-mer.html : lien vers le guide séisme à côté du guide cyclone.
5. Dédoublonnage du bloc « À ne surtout pas faire ».
4. llms.txt : lien du hub en tête de chaque rubrique + pages légales.
"""
import os, re, sys, glob

SITE = sys.argv[1] if len(sys.argv) > 1 else "."

RUBRIQUES = [
    ("kit-de-survie-72h.html", "Le kit 72 h"),
    ("reagir-en-cas-de-crise.html", "Réagir en cas de crise"),
    ("proteger-son-foyer.html", "Protéger son foyer"),
    ("s-equiper-kit-urgence.html", "S'équiper"),
    ("anticiper-s-entraider.html", "Anticiper et s'entraider"),
    ("preparation-outre-mer.html", "Outre-mer"),
    ("comprendre-s-informer.html", "Comprendre et s'informer"),
    ("tous-les-guides.html", "Tous les guides"),
]
ESSENTIELS = [
    ("checklist-kit-urgence-72h.html", "Checklist à imprimer"),
    ("diagnostic-suis-je-pret.html", "Suis-je prêt ?"),
    ("que-mettre-dans-un-kit-d-urgence.html", "Que mettre dans un kit"),
    ("combien-eau-stocker-par-personne.html", "Réserve d'eau"),
    ("kit-urgence-72h-gouvernement.html", "Le guide du gouvernement"),
    ("fr-alert-que-faire.html", "Alerte FR-Alert"),
    ("coupure-electricite-que-faire.html", "Coupure d'électricité"),
    ("couper-gaz-eau-electricite.html", "Couper gaz, eau, électricité"),
]
APROPOS = [
    ("./", "L'appli Tous prêts"),
    ("pourquoi.html", "Pourquoi cette appli"),
    ("sources.html", "Sources et méthode"),
    ("charte-editoriale.html", "Charte éditoriale"),
    ("glossaire-preparation-crise.html", "Glossaire"),
    ("mentions-legales.html", "Mentions légales"),
    ("confidentialite.html", "Confidentialité"),
    ("accessibilite.html", "Accessibilité"),
    ("licence-visuels.html", "Droits d'auteur"),
]


def col(title, links, fname):
    lis = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a></li>'
        for h, t in links)
    return f'<div><strong>{title}</strong><ul>{lis}</ul></div>'


def footer_grid(fname):
    return ('<div class="foot-grid">' + col("Rubriques", RUBRIQUES, fname) + col("Essentiels", ESSENTIELS, fname)
            + col("À propos", APROPOS, fname) + '</div>')


GRID = re.compile(r'(<footer class="site-foot"><div class="wrap">)<div class="foot-grid">.*?</ul></div></div>', re.S)

HUB_OF_SECTION = {"kit-t": "kit-de-survie-72h.html", "reagir-t": "reagir-en-cas-de-crise.html",
                  "foyer-t": "proteger-son-foyer.html", "equiper-t": "s-equiper-kit-urgence.html",
                  "anticiper-t": "anticiper-s-entraider.html", "outremer-t": "preparation-outre-mer.html",
                  "comprendre-t": "comprendre-s-informer.html"}


def main():
    n = 0
    for p in sorted(glob.glob(os.path.join(SITE, "*.html"))):
        f = os.path.basename(p)
        s = open(p, encoding="utf-8").read()
        o = s
        s = GRID.sub(lambda m: m.group(1) + footer_grid(f), s, count=1)
        # dédoublonnage du bloc « À ne surtout pas faire » (essentiels.py le dupliquait à chaque passage)
        blocks = re.findall(r'<!-- int:v4 --><aside class="box box--interdit">.*?</aside>\n?', s, re.S)
        s = re.sub(r'<!-- int:v4 -->\n?(?!<aside)', '', s)
        toc = '<li><a href="#ess-t">L\'essentiel</a></li>'
        if s.count(toc) > 1:
            k = s.find(toc) + len(toc)
            s = s[:k] + s[k:].replace(toc, '')
        for b in blocks[1:]:
            k = s.rfind(b)
            s = s[:k] + s[k + len(b):]
        if f == "tous-les-guides.html":
            for sid, hub in HUB_OF_SECTION.items():
                s = re.sub(rf'(<h2 id="{sid}">([^<]*)</h2><p>)(?!<a class="hub-l")',
                           lambda m: f'{m.group(1)}<a class="hub-l" href="{hub}">Voir la rubrique « {m.group(2)} »</a>. ',
                           s, count=1)
        if f == "preparation-outre-mer.html" and 'href="seisme-que-faire.html"' not in s:
            s = s.replace('<li><a href="cyclone-que-faire.html">Cyclone en outre-mer : alertes et réflexes</a></li>',
                          '<li><a href="cyclone-que-faire.html">Cyclone en outre-mer : alertes et réflexes</a></li>'
                          '<li><a href="seisme-que-faire.html">Séisme : que faire pendant et après une secousse</a></li>', 1)
        if s != o:
            open(p, "w", encoding="utf-8").write(s)
            n += 1
    # llms.txt
    lp = os.path.join(SITE, "llms.txt")
    if os.path.exists(lp):
        t = open(lp, encoding="utf-8").read()
        o = t
        heads = {"## Réagir en cas de crise": ("reagir-en-cas-de-crise.html", "Rubrique Réagir en cas de crise"),
                 "## Selon votre foyer": ("proteger-son-foyer.html", "Rubrique Protéger son foyer"),
                 "## Bien s’équiper": ("s-equiper-kit-urgence.html", "Rubrique S'équiper"),
                 "## Anticiper": ("anticiper-s-entraider.html", "Rubrique Anticiper et s'entraider"),
                 "## Outre-mer": ("preparation-outre-mer.html", "Rubrique Préparation outre-mer"),
                 "## Comprendre": ("comprendre-s-informer.html", "Rubrique Comprendre et s'informer")}
        for h, (u, lab) in heads.items():
            line = f"- [{lab}](https://tousprets.fr/{u}): page d'accueil de la rubrique"
            if line not in t:
                t = t.replace(h + "\n", h + "\n" + line + "\n", 1)
        if "## Informations légales" not in t:
            t = t.rstrip("\n") + ("\n\n## Informations légales\n"
                                  "- [Mentions légales](https://tousprets.fr/mentions-legales.html)\n"
                                  "- [Confidentialité](https://tousprets.fr/confidentialite.html)\n"
                                  "- [Accessibilité](https://tousprets.fr/accessibilite.html)\n")
        if t != o:
            open(lp, "w", encoding="utf-8").write(t)
            n += 1
    print(f"org_v28 : {n} fichier(s) modifié(s)")


if __name__ == "__main__":
    main()
