# -*- coding: utf-8 -*-
"""newpages_v27 : guide « Black-out : que faire ? » (1er décembre 2026).
Consensus de 4 IA (Gemini, DeepSeek, Mistral, Perplexity) + 9 agents (faits, concurrence, questions des internautes,
citabilité, présence hors site, robots IA, Bing, Google AI Overviews) + agent superviseur.
Faits : FAQ RTE sur le black-out ibérique (mise à jour du 25 mars 2026), guide « Tous responsables » (SGDSN).
Aucune source américaine. Écrit la page seulement si elle n'existe pas (redesign.py la transforme ensuite).
Usage : python3 newpages_v27.py /chemin/du/site [--force]"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newpages_v20 as base

base.PAGES.clear()
P = dict(
 slug="black-out-que-faire", emoji="🔌",
 title="Black-out : que faire ? Les réflexes et le kit 72 h",
 desc="Black-out ou coupure de courant généralisée : les réflexes heure par heure, ce qui s'arrête (téléphone, paiement, chauffage) et le kit 72 h pour votre foyer.",
 h1="Black-out : que faire en cas de coupure de courant généralisée ?",
 lead="Un black-out est une coupure de courant généralisée : le réseau électrique s'effondre sur une région ou un pays entier, et le courant ne revient pas en quelques minutes. Restez chez vous, éclairez-vous à la lampe, gardez le réfrigérateur fermé, écoutez la radio à piles et vivez sur votre kit d'urgence 72 h.",
 source="RTE (FAQ sur le black-out ibérique, mise à jour du 25 mars 2026), guide « Tous responsables » (SGDSN), info.gouv.fr (EcoWatt)",
 nav_label="Black-out",
 sections=[
  ("definition", "Qu'est-ce qu'un black-out ?", """
<p>Un <strong>black-out</strong> est l'effondrement du réseau électrique sur une très grande zone. Il ne faut pas le confondre avec les autres coupures :</p>
<table class="tbl"><thead><tr><th>Type de coupure</th><th>Étendue</th><th>Ce qui se passe</th></tr></thead><tbody>
<tr><td><strong>Panne locale</strong></td><td>un logement, une rue, un quartier</td><td>disjoncteur, câble ou poste endommagé ; le gestionnaire du réseau intervient</td></tr>
<tr><td><strong>Délestage</strong></td><td>des secteurs choisis, à tour de rôle</td><td>coupures tournantes, maîtrisées et ciblées, décidées pour éviter un effondrement</td></tr>
<tr><td><strong>Black-out</strong></td><td>une région, un pays, plusieurs pays</td><td>le réseau s'effondre ; il faut le reconstruire progressivement</td></tr>
</tbody></table>
<p>Pour redémarrer, les exploitants s'appuient sur des centrales dotées d'une fonction « black-start », c'est-à-dire capables de démarrer sans source d'énergie extérieure, puis réalimentent le réseau zone par zone.</p>"""),
  ("france", "Un black-out peut-il arriver en France ?", """
<p>C'est rare, mais possible. RTE, le gestionnaire du réseau de transport d'électricité, l'écrit lui-même : « aucun expert du système électrique ne dira qu'un black-out est impossible ».</p>
<ul class="check">
<li><strong>1978</strong> : un black-out a touché la quasi-totalité de la France.</li>
<li><strong>1987</strong> : un black-out a touché l'ouest du pays.</li>
<li><strong>28 avril 2025</strong> : l'Espagne et le Portugal ont été plongés dans le noir à 12 h 33. Des protections installées sur les interconnexions ont isolé la France et le reste de l'Europe de l'incident ; en France, les effets sont restés limités.</li>
</ul>
<p>Selon le rapport final du panel d'experts européens (20 mars 2026), présenté par RTE, le black-out ibérique n'a pas eu une cause unique, mais plusieurs facteurs combinés : un réglage de la tension insuffisamment efficace, des protections mal paramétrées qui ont déconnecté des moyens de production, et une mauvaise coordination entre les acteurs du système électrique.</p>
<p><strong>Méfiez-vous des rumeurs.</strong> Aucune date de black-out n'est annoncée à l'avance. L'application EcoWatt de RTE signale les périodes de tension sur le réseau, sans prédire un black-out ; l'information officielle passe aussi par les médias, la préfecture et <a href="fr-alert-que-faire.html">FR-Alert</a>.</p>"""),
  ("reflexes", "Que faire pendant un black-out ? Les réflexes dans l'ordre", """
<h3>Dans les premières minutes</h3>
<ul class="check">
<li>Regardez si vos voisins et l'éclairage public sont aussi dans le noir : si oui, ce n'est pas votre installation.</li>
<li>Allumez une <a href="lampe-frontale-lanterne-kit-urgence.html">lampe</a> plutôt qu'une bougie, et débranchez les appareils sensibles (ordinateur, télévision) pour les protéger au retour du courant.</li>
<li>Écoutez la <a href="radio-a-piles-kit-urgence.html">radio à piles ou à manivelle</a> : c'est elle qui donnera les consignes si internet ne passe plus.</li>
<li>N'appelez pas les secours pour vous informer : gardez le 112 pour les urgences.</li>
</ul>
<h3>Dans les premières heures</h3>
<ul class="check">
<li>Gardez le réfrigérateur et le congélateur fermés : le réfrigérateur garde le froid quelques heures seulement, un congélateur plein environ 48 heures porte fermée (<a href="frigo-congelateur-coupure-electricite.html">les repères</a>).</li>
<li>Économisez la batterie du téléphone : mode économie d'énergie, SMS plutôt qu'appels (<a href="recharger-telephone-coupure-courant.html">comment le recharger</a>).</li>
<li>Restez chez vous si possible : les feux de circulation, les ascenseurs et les transports peuvent être arrêtés.</li>
<li>Prenez des nouvelles des voisins âgés, isolés ou qui dépendent d'un appareil médical.</li>
</ul>
<h3>Si la coupure dure plus d'une journée</h3>
<ul class="check">
<li>Vivez sur votre <a href="kit-de-survie-72h.html">kit d'urgence 72 h</a> : l'eau en bouteille et les aliments qui se mangent sans cuisson.</li>
<li>Couvrez-vous et regroupez-vous dans une seule pièce pour garder la chaleur.</li>
<li>Ne faites jamais fonctionner un <a href="groupe-electrogene-securite.html">groupe électrogène</a>, un barbecue ou un chauffage d'appoint à combustion à l'intérieur : risque mortel d'intoxication au monoxyde de carbone.</li>
</ul>"""),
  ("ce-qui-s-arrete", "Ce qui s'arrête avec l'électricité", """
<ul class="check">
<li><strong>Téléphone et internet</strong> : les antennes et les box s'arrêtent quand leurs batteries de secours sont vides.</li>
<li><strong>Paiement</strong> : distributeurs de billets et terminaux de carte bancaire ne fonctionnent plus. Gardez un peu d'<a href="argent-liquide-kit-urgence.html">argent liquide</a>.</li>
<li><strong>Chauffage</strong> : la plupart des chaudières au gaz ou au fioul ont besoin d'électricité pour fonctionner.</li>
<li><strong>Froid</strong> : réfrigérateur et congélateur ; les médicaments qui se gardent au frais demandent une solution prévue à l'avance.</li>
<li><strong>Accès au logement</strong> : ascenseurs, portails, digicodes et volets roulants électriques.</li>
<li><strong>Carburant</strong> : les pompes des stations-service fonctionnent généralement à l'électricité ; le réservoir plein à l'avance reste un bon réflexe.</li>
</ul>"""),
  ("kit", "Le kit pour tenir 72 heures", """
<p>Le guide public « Tous responsables » (SGDSN) évoque la panne de chauffage et d'électricité prolongée et propose un kit pour les 72 premières heures. L'essentiel :</p>
<ul class="check">
<li><strong>6 litres d'eau par personne pour les 72 heures</strong>, en bouteilles (<a href="combien-eau-stocker-par-personne.html">combien en stocker</a>).</li>
<li>Des <a href="aliments-sans-cuisson-kit-urgence.html">aliments qui se mangent sans cuisson</a> : conserves, compotes, biscuits.</li>
<li>Une lampe, une radio à piles ou à manivelle et des piles de rechange.</li>
<li>Une batterie externe chargée, un peu d'argent liquide, vos médicaments et la copie de vos papiers.</li>
<li>Des vêtements chauds et une couverture de survie.</li>
</ul>
<p><a href="./#checklist-72h">Calculez votre liste avec les quantités exactes pour votre foyer</a> : elle se coche sur votre appareil, même hors ligne.</p>"""),
  ("soignants", "Vous êtes personnel médical ?", """
<ul class="check">
<li><strong>Chaque établissement de santé a un « plan blanc »</strong>, déclenché par son directeur en situation de crise. Il prévoit notamment le rappel des personnels.</li>
<li><strong>Connaissez à l'avance la procédure de rappel</strong> de votre service et préparez un petit sac de service (badge, tenue, chargeur, eau, vos médicaments).</li>
<li><strong>Professionnels libéraux</strong> : l'État peut mobiliser les professionnels de santé dans le cadre du « plan blanc élargi » du département. Restez à l'écoute de l'ARS et de la préfecture.</li>
</ul>"""),
  ("travail", "Je contacte mon lieu de travail ou je m'y rends si possible", """
<ul class="check">
<li><strong>Contactez votre lieu de travail</strong> pour savoir si vous êtes attendu, surtout si vous travaillez dans un service essentiel (santé, secours, énergie, eau, transports, alimentation).</li>
<li><strong>Si le téléphone ne passe plus, rendez-vous sur votre lieu de travail si c'est possible</strong> sans vous mettre en danger : feux de circulation éteints, trajet à connaître sans GPS.</li>
<li><strong>Les consignes des autorités passent avant</strong> : si l'on vous demande de rester chez vous, restez-y.</li>
<li>Prévenez vos proches et organisez à l'avance la garde de vos enfants ou de la personne dont vous vous occupez.</li>
</ul>"""),
  ("apres", "Quand le courant revient", """
<ul class="check">
<li>Rebranchez vos appareils un par un, pas tous en même temps.</li>
<li>Triez les aliments du réfrigérateur et du congélateur selon la durée de la coupure, et ne recongelez jamais un aliment cru décongelé (<a href="frigo-congelateur-coupure-electricite.html">les repères</a>).</li>
<li>Rechargez la batterie externe, remplacez l'eau, les piles et les aliments utilisés : votre kit doit être prêt pour la prochaine fois.</li>
</ul>"""),
 ],
 faq=[
  ("Qu'est-ce qu'un black-out ?", "Un black-out est une coupure de courant généralisée : le réseau électrique s'effondre sur une région, un pays ou plusieurs pays. Il se distingue d'une panne locale (un quartier) et du délestage, qui consiste en coupures tournantes, maîtrisées et ciblées, décidées pour éviter justement un effondrement du réseau."),
  ("Un black-out peut-il arriver en France ?", "C'est rare mais possible : selon RTE, aucun expert du système électrique ne dira qu'un black-out est impossible. La France en a connu en 1978, sur la quasi-totalité du pays, et en 1987 dans l'ouest. Lors du black-out ibérique du 28 avril 2025, des protections sur les interconnexions ont isolé la France et le reste de l'Europe."),
  ("Combien de temps dure un black-out ?", "Il n'existe pas de durée type : elle dépend de l'ampleur de l'incident. Le réseau est reconstruit zone par zone à partir de centrales capables de démarrer seules (fonction « black-start »). C'est pourquoi le guide public « Tous responsables » recommande d'être autonome 72 heures."),
  ("Que faire en premier pendant un black-out ?", "Vérifiez si les voisins sont aussi dans le noir, allumez une lampe plutôt qu'une bougie, débranchez les appareils sensibles, écoutez la radio à piles et gardez le réfrigérateur fermé. N'appelez le 112 qu'en cas d'urgence."),
  ("Combien de temps tient un congélateur pendant un black-out ?", "Environ 48 heures s'il est plein et environ 24 heures s'il est à moitié rempli, à condition de ne pas l'ouvrir."),
  ("Une date de black-out a-t-elle été annoncée en France ?", "Non, aucune date de black-out n'est annoncée à l'avance : méfiez-vous des rumeurs qui circulent sur les réseaux sociaux. L'application EcoWatt de RTE signale les périodes de tension sur le réseau, et l'information officielle passe par les médias, la préfecture et FR-Alert."),
  ("Que mettre dans un kit de survie pour un black-out ?", "6 litres d'eau par personne, des aliments sans cuisson, une lampe, une radio à piles ou à manivelle, des piles, une batterie externe chargée, un peu d'argent liquide, vos médicaments, la copie de vos papiers, des vêtements chauds et une couverture de survie."),
 ],
 related=["coupure-electricite-que-faire", "kit-de-survie-72h", "frigo-congelateur-coupure-electricite", "recharger-telephone-coupure-courant", "radio-a-piles-kit-urgence", "groupe-electrogene-securite"],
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
