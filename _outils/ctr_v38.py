"""CTR v38 : titres/descriptions réécrits (synthèse Gemini + DeepSeek + Claude). Idempotent."""
import json, os, re, html, sys
SITE = os.environ.get('TP_SITE', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
N = {
 "index": ("Kit d'urgence 72h : checklist gratuite et calcul par foyer",
  "Checklist 72h gratuite à cocher ou à imprimer : eau, nourriture, radio, papiers. Calcul automatique des quantités pour votre foyer, même hors ligne."),
 "kit-urgence-72h-gouvernement": ("Kit d'urgence 72h gouvernement : gratuit, vrai ou arnaque ?",
  "L'État ne distribue pas de kit 72h gratuit : le guide « Tous responsables » du SGDSN, lui, est gratuit. Pourquoi 72 h, quoi stocker, quelles arnaques éviter."),
 "kit-de-survie-72h": ("Kit de survie 72h : liste complète, besoin par besoin",
  "Constituez votre kit de survie 72h : 6 L d'eau par personne, aliments sans cuisson, radio à piles, lampe, trousse et papiers. La liste complète par besoin."),
 "aliments-sans-cuisson-kit-urgence": ('Aliments sans cuisson pour 72 h : la liste du kit d’urgence',
  'Que manger pendant une coupure de courant ? Conserves, légumineuses, crackers et fruits secs : composez votre réserve de 72 h avec des aliments prêts à manger.'),
 "radio-a-piles-kit-urgence": ("Radio à piles kit d'urgence : bien la choisir et l'utiliser",
  "Pourquoi le guide officiel recommande une radio à piles dans le kit 72h. Critères de choix, stations à écouter et alternatives manivelle ou solaire."),
 "checklist-kit-urgence-72h": ("Checklist kit d'urgence 72h : liste à imprimer gratuitement",
  "Checklist gratuite du kit d'urgence 72h à imprimer, tirée du guide public « Tous responsables ». Ou cochez-la en ligne, quantités adaptées à votre foyer."),
 "guide-tous-responsables-resume": ("Guide « Tous responsables » : le résumé clair en 5 minutes",
  "Résumé du guide officiel « Tous responsables » : se préparer, connaître les risques, réagir à l'alerte et s'entraider. L'essentiel en 5 minutes."),
 "preparation-catastrophe-naturelle": ("Préparation catastrophe naturelle : kit 72h et bons réflexes",
  "Inondation, tempête, séisme, feu de forêt ou canicule : connaître les risques près de chez vous, préparer un kit 72h et savoir réagir à l'alerte."),
 "tempete-que-faire": ("Tempête : que faire avant, pendant et après vents violents",
  "Comment protéger votre logement et votre famille face à une tempête ? Vigilance, mise à l'abri, kit 72h et vérifications après le passage."),
 "questions-reponses-kit-urgence": ("Questions fréquentes kit d'urgence 72h : réponses pratiques",
  "Coupure réseau, toilettes sèches, réserve d'eau du chauffe-eau, talkies, rangement : des réponses concrètes pour organiser votre kit 72h sans rien oublier."),
 "coupure-electricite-que-faire": ("Coupure d'électricité longue : que faire pendant 72h ?",
  "Que faire dès les premières minutes d'une coupure de courant : conservation des aliments, chauffage, sécurité et checklist du kit d'urgence 72h."),
 "entraide-voisins-crise": ("Entraide entre voisins en crise : mode d'emploi simple",
  "Comment créer un réseau d'entraide de voisinage avant une crise. Ce que recommande le guide « Tous responsables » et des outils concrets pour s'organiser."),
 "kit-de-survie-72h-pas-cher": ("Kit de survie 72h pas cher : le constituer sans gaspillage",
  "Constituer un vrai kit d'urgence 72h à moindre coût avec ce que vous avez déjà. Liste officielle et achats utiles, sans gaspillage ni matériel superflu."),
 "attaque-terroriste-que-faire": ("Attaque terroriste : que faire ? Les 3 réflexes officiels",
  "Attaque terroriste : la consigne officielle s'échapper, se cacher, alerter. Les bons gestes expliqués simplement pour se protéger et protéger les autres."),
 "tensions-internationales-se-preparer": ("Tensions internationales : se préparer sans paniquer",
  "Face aux tensions internationales, une préparation citoyenne calme, comme le recommande le guide « Tous responsables » : kit 72h, infos fiables, entraide."),
 "combien-eau-stocker-par-personne": ("Combien d'eau stocker par personne en cas de crise ? 6 L",
  "Le guide « Tous responsables » prévoit 6 litres d'eau par personne pour 72 h. Tableau par foyer et conseils pour stocker et renouveler sans se tromper."),
 "panne-numerique-cyberattaque-72h": ("Panne numérique : tenir 72h sans réseau ni carte bancaire",
  "Paiement par carte bloqué, réseau coupé, rumeurs : les réflexes simples pour tenir 72h pendant une panne numérique ou une cyberattaque, sans paniquer."),
 "frigo-congelateur-coupure-electricite": ("Frigo et congélateur sans électricité : combien de temps ?",
  "Sans électricité, un frigo fermé tient environ 4 h, un congélateur plein 48 h (24 h à moitié plein). Gestes utiles et aliments à jeter."),
 "kit-de-survie-gouvernement-pdf": ("Kit de survie gouvernement PDF : guide officiel et liste 72h",
  "Guide officiel « Tous responsables » du SGDSN en PDF gratuit sur .gouv.fr : liens directs, contenu du kit 72h et checklist gratuite à imprimer."),
}
def esc(s): return html.escape(s, quote=True)
def sub_meta(h, attr, name, val):
    pat = re.compile(r'(<meta\s+%s="%s"\s+content=")[^"]*(")' % (attr, re.escape(name)))
    h2, n = pat.subn(lambda m: m.group(1)+esc(val)+m.group(2), h)
    if n == 0:  # content before attr
        pat = re.compile(r'(<meta\s+content=")[^"]*("\s+%s="%s")' % (attr, re.escape(name)))
        h2, n = pat.subn(lambda m: m.group(1)+esc(val)+m.group(2), h)
    return h2, n
seo_p = os.path.join(SITE, '_outils', 'seo_v8.json')
seo = json.load(open(seo_p, encoding='utf-8'))
bad = []
for slug, (t, d) in N.items():
    if not (40 <= len(t) <= 62) or not (130 <= len(d) <= 160): bad.append((slug, len(t), len(d)))
    fn = slug + '.html'
    p = os.path.join(SITE, fn)
    h = open(p, encoding='utf-8').read()
    h, n = re.subn(r'<title>[^<]*</title>', '<title>'+esc(t)+'</title>', h, count=1); assert n, fn
    h, n = sub_meta(h, 'name', 'description', d); assert n, fn
    for a, k, v in (('property','og:title',t),('property','og:description',d),('name','twitter:title',t),('name','twitter:description',d)):
        h, _ = sub_meta(h, a, k, v)
    open(p, 'w', encoding='utf-8').write(h)
    if fn in seo['pages']:
        seo['pages'][fn]['title'] = t; seo['pages'][fn]['description'] = d
        seo['pages'][fn]['source_title'] = seo['pages'][fn]['source_description'] = 'CTR v38 (Gemini+DeepSeek+Claude)'
json.dump(seo, open(seo_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(N), 'longueurs hors cible:', bad)
