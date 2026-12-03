#!/usr/bin/env python3
"""faq_v43.py — FAQ GEO de l'accueil (8 Q/R citables par les moteurs IA) + FAQPage JSON-LD. Idempotent.
Premier jet rédigé par Gemini, relu et corrigé (déc. 2026)."""
import json, os, re, sys, html
SITE = sys.argv[1] if len(sys.argv) > 1 else "."
QA = [
("Que mettre dans un kit d'urgence 72 h ?", "Un kit d'urgence 72 h regroupe de quoi tenir trois jours en autonomie : eau potable, nourriture qui se mange sans cuisson, radio et lampe à piles ou à dynamo, trousse de premiers secours, médicaments habituels et copies des papiers importants. Ajoutez des vêtements chauds, un double des clés, un peu d'argent liquide et une batterie pour le téléphone."),
("Combien d'eau prévoir par personne pour 72 heures ?", "Prévoyez au minimum 6 litres d'eau potable par personne pour 72 heures, soit 2 litres par jour pour boire et préparer les repas. L'hygiène demande de l'eau en plus. Le calculateur de Tous prêts donne la quantité exacte selon le nombre d'adultes, d'enfants, de bébés et d'animaux du foyer."),
("Pourquoi un kit d'urgence prévu pour 72 heures ?", "Trois jours, c'est la durée d'autonomie recommandée en France par le SGDSN et dans l'Union européenne par la Commission européenne. Pendant une crise majeure, les secours vont d'abord vers les situations les plus graves et les réseaux (électricité, eau, téléphone) peuvent mettre du temps à revenir."),
("Quel est le kit d'urgence recommandé par le gouvernement français ?", "Le gouvernement français recommande le kit décrit dans le guide « Tous responsables » du SGDSN : de l'eau, des aliments non périssables, une radio et une lampe à piles, une trousse de secours, des médicaments, des vêtements chauds, des espèces et des copies des papiers d'identité, rangés dans un sac facile à emporter."),
("Comment adapter son kit d'urgence pour un bébé ou des animaux ?", "Ajoutez au kit familial trois jours de réserves pour chaque bébé et chaque animal du foyer. Pour un nourrisson : lait infantile, eau adaptée, petits pots, couches et sérum physiologique. Pour un animal : nourriture, eau, laisse ou caisse de transport, et son carnet de santé."),
("Où ranger son kit d'urgence à la maison ?", "Rangez le kit dans un endroit frais, sec et facile d'accès, près de la sortie principale du logement. Tous les membres du foyer doivent savoir où il se trouve, pour pouvoir le prendre en quelques secondes en cas d'évacuation, ou l'utiliser sur place en cas de confinement."),
("Tous les combien faut-il renouveler son kit d'urgence ?", "Vérifiez votre kit d'urgence au moins une fois par an, par exemple au changement d'heure. Contrôlez les dates de péremption de l'eau, des conserves et des médicaments, remplacez ce qui arrive à échéance et testez les piles de la lampe et de la radio."),
("Que faire en cas de coupure de courant prolongée ?", "En cas de coupure de courant prolongée, éclairez-vous avec une lampe plutôt qu'avec des bougies, écoutez les consignes officielles à la radio et économisez la batterie du téléphone pour les appels importants. Débranchez les appareils sensibles et ouvrez le moins possible le réfrigérateur et le congélateur."),
("Comment éviter une intoxication au monoxyde de carbone pendant une coupure de courant ?", "N'utilisez jamais de groupe électrogène, de barbecue, de brasero ni de chauffage d'appoint à combustion à l'intérieur, même dans un garage ou une cave : ils dégagent du monoxyde de carbone, un gaz invisible, inodore et mortel. Installez un détecteur de monoxyde de carbone. En cas de maux de tête, vertiges ou nausées, aérez, sortez et appelez le 15, le 18 ou le 112."),
("Quels sont les principaux risques auxquels se préparer en France ?", "En France, les risques majeurs à préparer sont naturels et technologiques. Risques naturels : inondations, tempêtes, canicules, feux de forêt, séismes, mouvements de terrain, avalanches et éruptions volcaniques outre-mer. Risques technologiques : accidents industriels ou nucléaires, rupture de barrage, transport de matières dangereuses. Le site Géorisques indique ceux qui concernent votre commune."),
("Quels autres dangers surveiller à la maison pendant une crise ?", "Pendant une crise à la maison, éclairez-vous avec des lampes plutôt qu'avec des bougies, qui provoquent des incendies. Ouvrez le moins possible le réfrigérateur et le congélateur, et ne recongelez jamais un aliment décongelé. Contre le froid, regroupez-vous dans une seule pièce et superposez vêtements chauds et couvertures."),
]
def main():
    p = os.path.join(SITE, "index.html"); s = open(p, encoding="utf-8").read(); o = s
    items = "".join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in QA)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in QA]}
    block = (f'<!--v43-faq--><div class="lp-sec v30-sec v43-faq" aria-labelledby="v43-faq-h"><h2 class="lp-h" id="v43-faq-h">Questions fréquentes</h2>{items}</div>'
             f'<script type="application/ld+json" id="v43-ld">{json.dumps(ld, ensure_ascii=False)}</script><!--/v43-faq-->')
    s = re.sub(r'\n?<!--v43-faq-->.*?<!--/v43-faq-->', "", s, flags=re.S)
    s = s.replace('<div class="lp-sec v30-sec v42-support">', block + '\n<div class="lp-sec v30-sec v42-support">', 1)
    css = '<style id="v43-css">.v43-faq details{border:1px solid var(--line,#D6DEE8);border-radius:12px;background:var(--bg-raised,#fff);margin:0 0 8px;padding:0 16px}.v43-faq summary{cursor:pointer;font-weight:700;padding:14px 0;min-height:24px}.v43-faq details p{margin:0 0 14px;line-height:1.55;color:var(--text-dim,#4A5B72)}</style>'
    s = re.sub(r'\n?<style id="v43-css">.*?</style>', "", s, flags=re.S).replace("</head>", css + "\n</head>", 1)
    if s != o: open(p, "w", encoding="utf-8").write(s)
    print("faq_v43 :", "modifié" if s != o else "inchangé", s.count("<!--v43-faq-->"))
if __name__ == "__main__": main()
