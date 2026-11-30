# -*- coding: utf-8 -*-
"""newpages_v26 : guide « Tempête solaire : que faire ? » (30 novembre 2026).
Brief envoyé à 4 IA (Gemini, DeepSeek, Mistral, Perplexity), consensus retenu, chaque fait vérifié sur une source
française ou européenne : OPECST (note n° 43, novembre 2023), CNES (dossier météo spatiale), OFPP suisse (dossier
« Tempête solaire » 2025), E-SWAN / STCE (Belgique), IPGP, guide « Tous responsables » (SGDSN). Aucune source américaine.
Écrit la page seulement si elle n'existe pas (redesign.py la transforme ensuite). Réutilise build() de newpages_v20.
Usage : python3 newpages_v26.py /chemin/du/site [--force]"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newpages_v20 as base

base.PAGES.clear()
P = dict(
 slug="tempete-solaire-que-faire", emoji="☀️",
 title="Tempête solaire : que faire ? Risques réels et consignes",
 desc="Tempête solaire : panne d'électricité, GPS et radio perturbés, aucun danger pour la santé au sol. Ce qui peut arriver en France et comment préparer son foyer.",
 h1="Tempête solaire : que faire ? Les risques réels et les bons réflexes",
 lead="Une tempête solaire ne présente pas de danger pour la santé au sol. Elle peut perturber les satellites, le GPS, la radio et, dans les cas extrêmes, le réseau électrique. La bonne préparation est celle d'une coupure d'électricité et de communications de quelques heures à quelques jours, avec votre kit d'urgence 72 h.",
 source="OPECST (Assemblée nationale et Sénat, 2023), CNES, E-SWAN, Office fédéral suisse de la protection de la population (2025), guide « Tous responsables » (SGDSN), code de la santé publique (plan blanc)",
 nav_label="Tempête solaire",
 sections=[
  ("comprendre", "Qu'est-ce qu'une tempête solaire ?", """
<p>Le Soleil connaît des périodes de forte activité, selon un cycle d'environ 11 ans (de 10 à 13 ans). Le maximum du cycle actuel a été atteint vers 2024-2025 et l'activité reste élevée avant de décroître. Une « tempête solaire » regroupe trois phénomènes qui n'arrivent pas sur Terre au même moment :</p>
<table class="tbl"><thead><tr><th>Phénomène</th><th>Délai avant d'atteindre la Terre</th><th>Effets principaux</th></tr></thead><tbody>
<tr><td><strong>Éruption solaire</strong> (rayons X)</td><td>environ 8 minutes</td><td>coupures brèves de la radio à ondes courtes, côté jour</td></tr>
<tr><td><strong>Particules à haute énergie</strong></td><td>environ 1 heure (de quelques dizaines de minutes à quelques heures)</td><td>satellites, astronautes, vols en haute altitude</td></tr>
<tr><td><strong>Éjection de masse coronale</strong> (nuage de plasma)</td><td>1 à 3 jours, parfois plus</td><td>orage géomagnétique : réseaux électriques, GPS, radio</td></tr>
</tbody></table>
<p>L'éjection de masse coronale est la plus surveillée, car elle laisse en général <strong>un à trois jours d'avance</strong> pour se préparer. Les spécialistes classent les orages géomagnétiques sur une échelle de G1 (faible) à G5 (extrême).</p>"""),
  ("histoire", "Les tempêtes solaires qui ont marqué l'histoire", """
<ul class="check">
<li><strong>Septembre 1859, l'événement de Carrington</strong> : la tempête la plus intense observée à l'époque moderne. Des aurores ont été vues jusque sous les tropiques et le télégraphe a été perturbé. Il n'existait pas encore de réseau électrique.</li>
<li><strong>13 mars 1989, Québec</strong> : environ 6 millions de personnes ont été privées d'électricité pendant <strong>9 heures</strong>. Le réseau s'est coupé de lui-même pour se protéger d'une surcharge.</li>
<li><strong>Octobre 2003, « tempête d'Halloween »</strong> : satellites et liaisons radio perturbés ; à Malmö, en Suède, environ <strong>50 000 habitants</strong> ont subi une coupure de courant.</li>
<li><strong>Février 2022</strong> : une quarantaine de satellites de télécommunication venaient d'être lancés et ont été perdus, l'atmosphère gonflée par une tempête les ayant freinés.</li>
<li><strong>10 et 11 mai 2024</strong> : un orage géomagnétique exceptionnel. Des aurores ont été observées dans de nombreuses régions de France, sans conséquence grave pour la population.</li>
</ul>"""),
  ("effets", "Ce qui peut arriver en France aujourd'hui", """
<ul class="check">
<li><strong>Électricité</strong> : un orage géomagnétique crée des courants dans les longues lignes à haute tension, qui peuvent endommager des transformateurs. Les gestionnaires de réseau peuvent couper certaines lignes par précaution. Une coupure étendue reste un scénario rare, lié aux tempêtes extrêmes.</li>
<li><strong>GPS et Galileo</strong> : la position peut devenir imprécise ou indisponible pendant quelques heures. Ne comptez pas uniquement sur le GPS pour vous déplacer.</li>
<li><strong>Radio à ondes courtes et satellites</strong> : coupures temporaires, surtout pour l'aviation, la marine et les radioamateurs. La radio FM locale n'est en général pas concernée.</li>
<li><strong>Téléphone et internet</strong> : les antennes ne sont pas touchées directement par le Soleil, mais elles s'arrêtent si l'électricité est coupée longtemps.</li>
<li><strong>Avions</strong> : certains vols sur les routes polaires peuvent être déviés ou retardés.</li>
</ul>
<p>Pour préparer ses services, l'Office fédéral suisse de la protection de la population a étudié le scénario d'une tempête « majeure » : il y décrit <strong>environ une semaine de perturbations</strong> (pannes de courant par régions, communications dégradées), puis un mois avant le retour complet à la normale. C'est un scénario d'exercice, pas une prévision. Les personnes qui dépendent chez elles d'un appareil médical électrique sont les plus exposées.</p>"""),
  ("surveillance", "Qui surveille, et serez-vous prévenu ?", """
<ul class="check">
<li><strong>En France</strong> : Météo-France et CLS fournissent depuis 2019 des avis de météorologie de l'espace à l'aviation civile internationale. L'armée de l'Air dispose de son propre système d'alerte. La recherche est menée notamment par le CNES, le CNRS, le CEA et l'ONERA, qui soutiennent l'OFRAME (Organisation française de recherche applicative en météorologie de l'espace), ainsi que par l'Observatoire de Paris et l'IPGP.</li>
<li><strong>En Europe</strong> : l'Agence spatiale européenne (ESA) fait fonctionner un réseau de services de météorologie de l'espace et prépare la mission Vigil pour mieux anticiper les éjections de masse coronale.</li>
<li><strong>Alerte du public</strong> : il n'existe pas d'alerte « tempête solaire » pour la population. Si une crise touchait les réseaux, les autorités informeraient par les canaux habituels : <a href="fr-alert-que-faire.html">FR-Alert</a>, radio, préfecture et mairie.</li>
</ul>"""),
  ("avant", "Avant : préparer son foyer", """
<ul class="check">
<li><strong>Le <a href="kit-de-survie-72h.html">kit d'urgence 72 h</a></strong> : 6 litres d'eau par personne, des <a href="aliments-sans-cuisson-kit-urgence.html">aliments sans cuisson</a>, une lampe et des piles, vos médicaments.</li>
<li><strong>Une <a href="radio-a-piles-kit-urgence.html">radio à piles</a> ou à manivelle</strong> : c'est elle qui vous donnera les consignes si internet et le téléphone ne passent plus.</li>
<li><strong>Une <a href="batterie-externe-station-electrique.html">batterie externe</a> chargée</strong> pour le téléphone.</li>
<li><strong>Un peu d'<a href="argent-liquide-kit-urgence.html">argent liquide</a></strong> : sans électricité, les distributeurs et le paiement par carte s'arrêtent.</li>
<li><strong>Une carte routière papier</strong> et les numéros importants écrits sur une feuille, au cas où le GPS et le répertoire du téléphone ne seraient plus accessibles.</li>
<li><strong>Appareil médical électrique à domicile</strong> (oxygène, respirateur, pompe) : demandez dès maintenant à votre prestataire quelle solution de secours prévoir et faites-vous connaître du CCAS de votre mairie (registre des personnes fragiles).</li>
</ul>"""),
  ("pendant", "Pendant : si l'électricité ou les réseaux sont coupés", """
<ul class="check">
<li>Écoutez la radio et suivez les consignes des autorités. N'appelez pas les secours pour vous informer : gardez les lignes pour les urgences (112).</li>
<li>Appliquez les réflexes d'une <a href="coupure-electricite-que-faire.html">coupure d'électricité</a> : lampe plutôt que bougie, réfrigérateur et congélateur fermés, appareils sensibles débranchés.</li>
<li>Économisez la batterie du téléphone : mode économie d'énergie, SMS plutôt qu'appels.</li>
<li>Ne faites jamais fonctionner un <a href="groupe-electrogene-securite.html">groupe électrogène</a> ou un chauffage d'appoint à combustion à l'intérieur : risque mortel d'intoxication au monoxyde de carbone.</li>
<li>Voiture électrique : gardez une charge suffisante tant que le courant est là, car les bornes s'arrêtent avec le réseau.</li>
<li>Prenez des nouvelles de vos voisins âgés ou isolés.</li>
</ul>"""),
  ("soignants", "Vous êtes personnel médical ?", """
<p>Médecin, infirmier, aide-soignant, ambulancier, pharmacien, personnel d'un hôpital ou d'un Ehpad : votre établissement peut avoir besoin de vous si les réseaux tombent.</p>
<ul class="check">
<li><strong>Chaque établissement de santé a un « plan blanc »</strong>, déclenché par son directeur en situation de crise. Il prévoit notamment le rappel des personnels.</li>
<li><strong>Connaissez à l'avance la procédure de rappel</strong> de votre service : qui vous appelle, par quel moyen, où vous présenter.</li>
<li><strong>Préparez un petit sac de service</strong> : badge et carte professionnelle, tenue de rechange, chargeur et batterie externe, eau, encas, vos propres médicaments.</li>
<li><strong>Professionnels libéraux</strong> : en cas d'afflux de patients, l'État peut mobiliser les professionnels de santé dans le cadre du « plan blanc élargi » du département. Restez à l'écoute de l'ARS et de la préfecture.</li>
</ul>"""),
  ("travail", "Je contacte mon lieu de travail ou je m'y rends si possible", """
<p>Pour tous, et surtout si vous travaillez dans un service essentiel (santé, secours, énergie, eau, transports, alimentation) :</p>
<ul class="check">
<li><strong>Contactez votre lieu de travail</strong> (responsable, standard, cellule de crise) pour savoir si vous êtes attendu, et suivez ses consignes.</li>
<li><strong>Si le téléphone et internet ne passent plus, rendez-vous sur votre lieu de travail si c'est possible</strong> sans vous mettre en danger : feux de circulation parfois éteints, trajet à connaître sans GPS.</li>
<li><strong>Les consignes des autorités passent avant</strong> : si l'on vous demande de rester chez vous ou de vous mettre à l'abri, restez-y.</li>
<li><strong>Prévenez vos proches</strong> de l'endroit où vous allez et organisez à l'avance la garde de vos enfants ou de la personne dont vous vous occupez.</li>
<li><strong>Convenez dès maintenant avec votre employeur</strong> d'un moyen de contact et d'un point de rendez-vous en cas de panne des réseaux.</li>
</ul>"""),
  ("apres", "Après : quand tout redevient normal", """
<ul class="check">
<li>Rebranchez vos appareils un par un, pas tous en même temps.</li>
<li>Triez les aliments du réfrigérateur et du congélateur selon le temps de coupure (<a href="frigo-congelateur-coupure-electricite.html">les repères</a>).</li>
<li>Rechargez la batterie externe, remplacez les piles et l'eau utilisées : votre kit doit être prêt pour la prochaine fois.</li>
</ul>"""),
  ("idees-recues", "Idées reçues", """
<ul class="check">
<li><strong>« Une tempête solaire est dangereuse pour la santé »</strong> : faux au sol. L'atmosphère et le champ magnétique terrestre nous protègent. Selon la note de l'OPECST (Parlement), le risque au sol est « extrêmement faible ». Les astronautes sont les plus exposés ; en avion, la dose supplémentaire reste faible et rarement mesurable.</li>
<li><strong>« Des aurores en France annoncent une catastrophe »</strong> : non. En mai 2024, les aurores étaient spectaculaires et la vie quotidienne n'a pas été perturbée.</li>
<li><strong>« Tous les appareils vont griller »</strong> : non. Les appareils de la maison ne sont pas touchés directement ; le risque vient d'une coupure de courant et des variations de tension au moment où le courant revient.</li>
<li><strong>« Il faut acheter un boîtier ou une cage anti-tempête solaire »</strong> : aucune recommandation officielle n'existe, à notre connaissance. Le kit d'urgence 72 h suffit.</li>
</ul>"""),
 ],
 faq=[
  ("Une tempête solaire est-elle dangereuse pour la santé ?", "Non, pas au sol. L'atmosphère et le champ magnétique terrestre protègent la population. La note de l'Office parlementaire d'évaluation des choix scientifiques et technologiques (OPECST, 2023) juge le risque au sol extrêmement faible. Les astronautes sont les plus exposés ; en avion, la dose supplémentaire reste faible."),
  ("Une tempête solaire peut-elle couper l'électricité en France ?", "C'est possible lors d'une tempête extrême, mais rare. Les orages géomagnétiques créent des courants dans les lignes à haute tension, qui peuvent endommager des transformateurs ou obliger à couper des lignes par précaution. En mars 1989, au Québec, 6 millions de personnes ont été privées de courant pendant 9 heures."),
  ("Combien de temps à l'avance une tempête solaire est-elle prévue ?", "L'éjection de masse coronale, responsable des orages géomagnétiques, met en général 1 à 3 jours pour atteindre la Terre, ce qui laisse le temps de vérifier son kit. Les rayons X d'une éruption arrivent en 8 minutes environ, mais ne perturbent que la radio à ondes courtes."),
  ("Que faire si une tempête solaire est annoncée ?", "Vérifiez votre kit d'urgence 72 h, chargez téléphone et batterie externe, gardez un peu d'argent liquide et une radio à piles, et notez les numéros importants sur papier. Si vous dépendez d'un appareil médical électrique, contactez votre prestataire. Ensuite, suivez les consignes des autorités."),
  ("Le GPS et le téléphone fonctionnent-ils pendant une tempête solaire ?", "Le GPS peut devenir imprécis ou indisponible pendant quelques heures. Le téléphone mobile n'est pas touché directement par le Soleil, mais il s'arrête si les antennes n'ont plus d'électricité. Gardez une carte papier et une radio à piles."),
  ("Existe-t-il une alerte tempête solaire en France ?", "Non, il n'existe pas d'alerte spécifique pour la population. Météo-France et ses partenaires surveillent la météorologie de l'espace pour l'aviation. En cas de crise touchant les réseaux, les autorités informeraient par FR-Alert, la radio, la préfecture et la mairie."),
 ],
 related=["coupure-electricite-que-faire", "panne-numerique-cyberattaque-72h", "radio-a-piles-kit-urgence", "recharger-telephone-coupure-courant", "argent-liquide-kit-urgence", "groupe-electrogene-securite"],
)
base.PAGES.append(P)

if __name__ == "__main__":
    SITE = base.SITE
    lw = len(re.sub(r"<[^>]+>", "", P["lead"]).split())
    print(P["slug"], "title", len(P["title"]), "desc", len(P["desc"]), "lead", lw, "mots")
    f = os.path.join(SITE, P["slug"] + ".html")
    if os.path.exists(f) and "--force" not in sys.argv:
        print("  existe déjà, non réécrite")
    else:
        open(f, "w", encoding="utf-8").write(base.build(P))
        print("  écrite")
