# -*- coding: utf-8 -*-
"""pdf_bible_v63 : « Tous prêts — le guide hors ligne » (PDF gratuit à imprimer) : checklist 72 h + guides essentiels,
extraits des pages du site (texte seul). Sortie : tous-prets-guide-hors-ligne.pdf. Usage : python3 _outils/pdf_bible_v63.py"""
import os, json, re, datetime
from bs4 import BeautifulSoup
from weasyprint import HTML

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'tous-prets-guide-hors-ligne.pdf')
PARTIES = [
    ("Avant la crise : se préparer", ["que-mettre-dans-un-kit-d-urgence", "combien-eau-stocker-par-personne", "aliments-sans-cuisson-kit-urgence", "plan-familial-mise-en-surete", "couper-gaz-eau-electricite"]),
    ("Black-out et pannes", ["black-out-total-premieres-24-heures", "black-out-que-faire", "black-out-immeuble-appartement-que-faire", "black-out-circulation-feux-carburant-deplacements", "retour-courant-apres-black-out-surtension", "frigo-congelateur-coupure-electricite", "coupure-eau-que-faire", "se-chauffer-sans-electricite", "communiquer-sans-reseau"]),
    ("Réagir aux risques majeurs", ["signal-alerte-sirene", "confinement-que-faire", "inondation-que-faire", "tempete-que-faire", "canicule-que-faire", "seisme-que-faire", "feu-de-foret-que-faire", "accident-industriel-nuage-toxique", "accident-nucleaire-iode", "attaque-terroriste-que-faire"]),
    ("Danger à la maison", ["monoxyde-de-carbone-detecteur", "fuite-gaz-odeur-gaz-que-faire", "incendie-habitation-evacuation"]),
    ("Premiers secours", ["gestes-premiers-secours-urgence", "arret-cardiaque-massage-defibrillateur", "personne-inconsciente-position-laterale-securite", "etouffement-adulte-enfant", "hemorragie-compression-garrot", "brulure-thermique-que-faire"]),
    ("Crise durable", ["crise-humanitaire-eau-hygiene-cholera", "crise-humanitaire-alimentation-abri-protection", "purifier-eau-pastilles-filtre", "toilettes-seches-hygiene-sans-eau", "gerer-stress-crise"]),
]
SKIP_IDS = {'faq', 'voir-aussi', 'tp-related', 'partager', 'sources-page'}

def guide(slug):
    s = BeautifulSoup(open(os.path.join(ROOT, slug + '.html'), encoding='utf-8').read(), 'html.parser')
    m = s.find('main')
    h1 = m.find('h1').get_text(' ', strip=True)
    lead = m.find('p', class_='lead'); lead = lead.get_text(' ', strip=True) if lead else ''
    out = ['<section class="g"><h2>%s</h2><p class="lead">%s</p>' % (h1, lead)]
    for sec in m.find_all('section'):
        if sec.get('id') in SKIP_IDS or 'faq' in (sec.get('class') or []) or 'cta-box' in (sec.get('class') or []): continue
        if sec.find_parent('section'): continue
        for t in sec.find_all(['img', 'figure', 'picture', 'svg', 'script', 'button', 'nav']): t.decompose()
        for a in sec.find_all('a'): a.unwrap()
        for h in sec.find_all('h2'): h.name = 'h3'
        for h in sec.find_all('h3'):
            if h.find_parent('section') is not sec: pass
        html = sec.decode_contents()
        if len(BeautifulSoup(html, 'html.parser').get_text(strip=True)) > 40: out.append(html)
    out.append('<p class="src">En ligne : tousprets.fr/%s.html</p></section>' % slug)
    return h1, ''.join(out)

def checklist():
    d = json.load(open(os.path.join(ROOT, 'checklist-kit-urgence-72h.json'), encoding='utf-8'))
    h = ['<section class="g"><h2>Checklist du kit d’urgence 72 h</h2><p class="lead">D’après le guide public « Tous responsables » (SGDSN). Cochez au fur et à mesure.</p><div class="cols">']
    for c in d['categories']:
        h.append('<h3>%s</h3><ul class="ck">%s</ul>' % (c['nom'], ''.join('<li>%s</li>' % e for e in c['elements'])))
    h.append('</div></section>'); return ''.join(h)

CSS = """@page{size:A4;margin:16mm 15mm 18mm;@bottom-center{content:"Tous prêts — guide hors ligne · tousprets.fr · page " counter(page);font:8pt Inter;color:#667}}
@page:first{@bottom-center{content:none}}
body{font:10.5pt/1.45 Inter,DejaVu Sans,sans-serif;color:#1d2420}
.cover{page-break-after:always;text-align:center;padding-top:55mm}
.cover h1{font-size:34pt;margin:0;color:#1f4d3a}.cover .st{font-size:15pt;margin:6mm 0 18mm}
.urg{display:inline-block;border:2px solid #b3261e;border-radius:8px;padding:5mm 8mm;font-size:13pt;color:#b3261e;font-weight:700}
.cover .mini{margin-top:30mm;font-size:9pt;color:#556}
.partie{page-break-before:always;font-size:22pt;color:#1f4d3a;border-bottom:3px solid #1f4d3a;padding-bottom:2mm}
.g{page-break-before:always}.partie+.g{page-break-before:avoid}
h2{font-size:16pt;color:#1f4d3a;margin:0 0 2mm}h3{font-size:12pt;margin:5mm 0 1mm;color:#24342c}
.lead{background:#eef4ef;border-left:4px solid #1f4d3a;padding:3mm 4mm;margin:0 0 3mm}
ul,ol{margin:1mm 0 2mm;padding-left:6mm}li{margin:.6mm 0}p{margin:1.5mm 0}
.ck{list-style:none;padding-left:0}.ck li:before{content:"☐  "}
.cols{columns:2;column-gap:8mm}.src{font-size:8pt;color:#667;margin-top:3mm}
.toc li{margin:1mm 0}.toc{columns:2;font-size:9.5pt}
table{border-collapse:collapse;width:100%}td{border:1px solid #bbb;padding:2mm;font-size:10pt}"""

def main():
    today = datetime.date.today()
    mois = ['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'][today.month-1]
    body = ['<div class="cover"><h1>Tous prêts</h1><p class="st">Le guide hors ligne des situations d’urgence<br>à imprimer et à garder avec votre kit 72 h</p>'
            '<div class="urg">Urgence : 112 · SAMU 15 · Police 17 · Pompiers 18<br>Sourds et malentendants : 114 (SMS) · Prévention du suicide : 3114</div>'
            '<p class="mini">Édition du %d %s %d · Gratuit · tousprets.fr<br>Outil citoyen indépendant, d’après le guide public « Tous responsables » (SGDSN). '
            'Ce document ne remplace ni les consignes des autorités ni un avis médical.</p></div>' % (today.day, mois, today.year)]
    toc = []; parts = []
    for titre, slugs in PARTIES:
        g = [guide(s) for s in slugs if os.path.exists(os.path.join(ROOT, s + '.html'))]
        toc.append('<li><strong>%s</strong><ul>%s</ul></li>' % (titre, ''.join('<li>%s</li>' % h for h, _ in g)))
        parts.append('<h1 class="partie">%s</h1>%s' % (titre, ''.join(x for _, x in g)))
    body.append('<h2>Sommaire</h2><ul class="toc"><li><strong>Checklist du kit d’urgence 72 h</strong></li>%s</ul>' % ''.join(toc))
    body.append('<h2 style="page-break-before:always">Mes contacts d’urgence</h2><table>%s</table>' % ''.join('<tr><td style="width:45%%">%s</td><td>&nbsp;</td></tr>' % l for l in
                ['Médecin traitant', 'Pharmacie', 'Mairie', 'Proche référent hors de la région', 'Voisin de confiance', 'Point de rendez-vous familial', 'Fournisseur d’électricité (dépannage)', 'Distributeur d’eau']))
    body.append(checklist()); body += parts
    HTML(string='<html lang="fr"><head><meta charset="utf-8"><title>Tous prêts — guide hors ligne</title><style>%s</style></head><body>%s</body></html>' % (CSS, ''.join(body)), base_url=ROOT).write_pdf(OUT)
    print('PDF :', OUT, os.path.getsize(OUT) // 1024, 'ko')

if __name__ == '__main__':
    main()
