#!/usr/bin/env python3
"""seveso_v32.py — « Accident Seveso et nuage toxique : que faire ? ». Idempotent.

Usage : python3 seveso_v32.py /chemin/du/site   (lancé en fin de chaîne par redesign.py, après accueil_v31)

1. Appli (app-v19.json) : nouvelle situation « Accident Seveso » dans Ma checklist (Par situation),
   + clé de sauvegarde checklist_seveso ; recalcule l'empreinte du chargeur (app-v19.json?v=…).
2. Page reagir-en-cas-de-crise.html : section « Accident Seveso et nuage toxique : que faire ? »
   juste après « Les premiers réflexes ».
Consignes : préfectures (DDRM, plaquettes risque industriel), PPRT, guide « Tous responsables ».
"""
import hashlib, json, os, re, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "."
IDX = os.path.join(SITE, "index.html")
APP = os.path.join(SITE, "app-v19.json")
PAGE = os.path.join(SITE, "reagir-en-cas-de-crise.html")

# (titre, danger, items) — une seule source pour l'appli et la page
PHASES = [
    ("Avant : connaître son risque", False, [
        "Vérifier sur georisques.gouv.fr (ou en mairie) s'il y a un site Seveso ou un axe de transport de matières dangereuses près de chez soi, de son travail ou de l'école",
        "Connaître le signal national d'alerte : son montant et descendant, 3 fois 1 min 41 s ; la fin de l'alerte est un son continu de 30 s",
        "Choisir une pièce pour s'abriter, avec peu d'ouvertures, et y garder ruban adhésif, linges à mouiller, radio à piles, eau et kit d'urgence",
    ]),
    ("Dès l'alerte ou si un nuage arrive", True, [
        "Se mettre à l'abri dans le bâtiment le plus proche, sans attendre : un nuage toxique est souvent invisible et sans odeur",
        "Fermer portes et fenêtres, arrêter ventilation, VMC, chauffage et climatisation",
        "Calfeutrer les ouvertures avec du ruban adhésif et des linges mouillés au bas des portes, et se tenir loin des fenêtres",
        "Ne pas fumer, ni flamme ni étincelle : le gaz peut être inflammable",
        "Ne pas aller chercher les enfants à l'école : ils y sont mis à l'abri",
        "Ne pas téléphoner, sauf urgence vitale : laisser les lignes aux secours",
        "Écouter la radio locale de service public (« ici », ex-France Bleu) et suivre FR-Alert ; ne partir que sur ordre d'évacuation",
    ]),
    ("Si vous êtes dehors ou en voiture", True, [
        "S'éloigner perpendiculairement au vent (ni dans sa direction, ni face à lui) et entrer dans le premier bâtiment",
        "Une voiture protège mal : fermer les vitres, couper l'aération et rejoindre un bâtiment au plus vite",
    ]),
    ("En cas d'exposition", True, [
        "Irritation des yeux, de la peau ou de la gorge : se laver à l'eau claire et changer de vêtements (les mettre dans un sac fermé)",
        "Gêne respiratoire ou malaise : appeler le 15 ou le 112",
        "Ne pas déplacer une victime, sauf en cas d'incendie",
        "Les comprimés d'iode ne servent qu'en cas d'accident nucléaire, pas contre un nuage chimique",
    ]),
    ("Après la fin de l'alerte", False, [
        "Attendre le son continu de 30 s ou l'annonce officielle avant de sortir",
        "Aérer la pièce où l'on s'est abrité",
        "Suivre les consignes des autorités sur l'eau du robinet, les légumes du jardin et les œufs avant d'en consommer",
    ]),
]
LABEL = "Accident Seveso"
INTRO = ("Usine chimique, dépôt ou transport de matières dangereuses : en cas de fuite ou d'incendie, un nuage toxique peut se "
         "déplacer avec le vent. Le bon réflexe est presque toujours de s'abriter, pas de fuir. Consignes des préfectures "
         "(dossiers des risques majeurs, plans de prévention des risques technologiques).")


def nb(s):
    s = re.sub(r" ([;:?!])", "\u00a0\\1", s)
    return re.sub(r"(\d) (min|s|h)\b", "\\1\u00a0\\2", s).replace("'", "’")


def js_str(s):
    s = nb(s)
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"


def patch_app():
    raw = open(APP, encoding="utf-8").read()
    d = json.loads(raw)
    t = d["js"][0]["t"]
    t = re.sub(r"  seveso: \{ label:.*?\n    \]\},\n", "", t, count=1, flags=re.S)
    if True:
        ph = ",\n".join("      {title:" + js_str(ti) + (", danger:true" if dg else "") + ", items:[" + ",".join(js_str(i) for i in it) + "]}"
                        for ti, dg, it in PHASES)
        block = f"  seveso: {{ label:{js_str(LABEL)}, intro:{js_str(INTRO)},\n    phases:[\n{ph}\n    ]}},\n"
        t = t.replace("  attaque: { label:'Attaque terroriste'", block + "  attaque: { label:'Attaque terroriste'", 1)
    if "'checklist_seveso'" not in t:
        t = t.replace("'checklist_cyber',", "'checklist_cyber','checklist_seveso',", 1)
    d["js"][0]["t"] = t
    payload = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
    if payload != raw:
        open(APP, "w", encoding="utf-8").write(payload)
    h = hashlib.md5(payload.encode("utf-8")).hexdigest()[:10]
    s = open(IDX, encoding="utf-8").read()
    s2 = re.sub(r"app-v19\.json\?v=[0-9a-f]{10}", "app-v19.json?v=" + h, s)
    if s2 != s:
        open(IDX, "w", encoding="utf-8").write(s2)


def esc(s):
    s = nb(s)
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def section():
    parts = []
    for ti, dg, it in PHASES:
        parts.append(f'<h3>{esc(ti)}</h3><ul{" class=\"seveso-danger\"" if dg else ""}>' + "".join(f"<li>{esc(i)}.</li>" for i in it) + "</ul>")
    return ('<!--v32-seveso--><section id="seveso" aria-labelledby="seveso-t"><h2 id="seveso-t">Accident Seveso et nuage toxique : que faire ?</h2>'
            f'<p>{esc(INTRO.split(" Consignes")[0])}</p>' + "".join(parts) +
            '<p>À lire aussi : <a href="confinement-que-faire.html">se confiner, pièce par pièce</a> · '
            '<a href="signal-alerte-sirene.html">reconnaître la sirène d’alerte</a>. '
            'La liste à cocher est aussi dans l’appli : Ma checklist → Accident Seveso.</p></section><!--/v32-seveso-->')


def patch_page():
    s = open(PAGE, encoding="utf-8").read()
    o = s
    s = re.sub(r"<!--v32-seveso-->.*?<!--/v32-seveso-->", "", s, flags=re.S)
    i = s.index("</section>", s.index('id="reflexes-t"')) + len("</section>")
    s = s[:i] + section() + s[i:]
    if "#seveso" not in s.split('<section id="seveso"')[0]:
        pass
    if s != o:
        open(PAGE, "w", encoding="utf-8").write(s)
        print("seveso_v32 : section Seveso / nuage toxique ajoutée (page + appli)")
    else:
        print("seveso_v32 : déjà à jour")


if __name__ == "__main__":
    patch_app()
    patch_page()
