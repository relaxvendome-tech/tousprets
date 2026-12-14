# -*- coding: utf-8 -*-
"""newpages_v20 : 4 guides issus de la comparaison avec les guides de préparation étrangers
(Suède, Finlande, Pays-Bas, Belgique, Allemagne, Suisse, Japon, Nouvelle-Zélande, Canada), sujets absents du site :
argent liquide, couper gaz/eau/électricité, feu de casserole et début d'incendie, toilettes sèches et hygiène sans eau.
Faits vérifiés sur des sources françaises (guide « Tous responsables », info.gouv.fr, préfecture, Ville de Paris, GRDF).
Écrit une page seulement si elle n'existe pas (redesign.py la transforme ensuite).
Usage : python3 newpages_v20.py /chemin/du/site"""
import os, sys, json, re, html

SITE = (sys.argv[1] if not sys.argv[1].startswith("--") else ".") if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TPL = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template_old.html'), encoding='utf-8').read()
DATE, DATE_FR = '2026-11-30', '30 novembre 2026'
PAGES = []
page = lambda **kw: PAGES.append(kw)

# ------------------------------------------------------------------ 1. Argent liquide
page(
 slug="argent-liquide-kit-urgence", emoji="💶",
 title="Argent liquide en cas de crise : combien garder chez soi ?",
 desc="Distributeurs et paiement par carte en panne : le guide « Tous responsables » conseille d'avoir du liquide. Combien garder, en quelles coupures, où le ranger.",
 h1="Argent liquide dans le kit d'urgence : combien garder et où le ranger",
 lead="Le guide « Tous responsables » place l'argent liquide parmi les essentiels du kit d'urgence, car les distributeurs peuvent ne plus fonctionner. Lors d'une coupure de courant ou d'une cyberattaque, la carte et le sans contact s'arrêtent aussi. Gardez une petite somme en billets de 5, 10 et 20 € et en pièces, rangée avec vos papiers.",
 source="guide « Tous responsables » (SGDSN), Banque centrale européenne",
 nav_label="Argent liquide",
 sections=[
  ("pourquoi", "Pourquoi garder de l'argent liquide ?", """
<ul class="check">
<li><strong>Les distributeurs dépendent de l'électricité et du réseau</strong> : en cas de coupure de courant, de panne informatique ou de cyberattaque, ils peuvent cesser de fonctionner.</li>
<li><strong>Les terminaux de paiement aussi</strong> : sans courant ni connexion, la carte bancaire et le paiement sur téléphone ne passent plus. Les commerces encore ouverts ne prennent alors que des espèces.</li>
<li><strong>Le guide « Tous responsables »</strong> cite l'argent liquide dans la liste du kit d'urgence, à côté des copies de papiers et du double des clés.</li>
<li><strong>La Banque centrale européenne</strong> recommande elle aussi de garder un peu d'argent liquide pour les périodes de crise (étude publiée en septembre 2025).</li>
</ul>"""),
  ("combien", "Combien prévoir ?", """
<p>Aucun montant officiel n'est fixé en France. Plusieurs pays européens donnent un repère : aux Pays-Bas, les autorités conseillent <strong>environ 70 € par adulte et 30 € par enfant</strong>, soit de quoi couvrir trois jours d'achats essentiels.</p>
<table class="tbl"><thead><tr><th>Foyer</th><th>Repère indicatif</th></tr></thead><tbody>
<tr><td>1 adulte</td><td>environ 70 €</td></tr>
<tr><td>2 adultes</td><td>environ 140 €</td></tr>
<tr><td>2 adultes et 2 enfants</td><td>environ 200 €</td></tr></tbody></table>
<p class="note">C'est un repère, pas une obligation : adaptez-le à votre budget. Même 20 ou 50 € de côté permettent d'acheter de l'eau, un médicament ou du pain si les paiements électroniques tombent en panne.</p>"""),
  ("coupures", "Quels billets et quelles pièces ?", """
<ul class="check">
<li><strong>Des petites coupures</strong> : billets de 5, 10 et 20 €. Pendant une crise, les commerçants manquent souvent de monnaie à rendre.</li>
<li><strong>Quelques pièces</strong> de 1 et 2 €, utiles pour un appoint exact.</li>
<li><strong>Évitez les gros billets</strong> de 100 € ou plus, difficiles à utiliser pour de petits achats.</li>
</ul>"""),
  ("ranger", "Où ranger l'argent du kit ?", """
<ul class="check">
<li>Dans une <strong>pochette étanche</strong>, avec les photocopies de vos papiers d'identité et ordonnances.</li>
<li><strong>Répartissez</strong> : une partie dans le kit qui reste à la maison, une partie dans le <a href="sac-de-secours.html">sac d'évacuation</a>.</li>
<li>Restez <strong>discret</strong> : ne laissez pas l'argent en évidence et n'en parlez pas autour de vous.</li>
<li>Vérifiez la somme <strong>deux fois par an</strong>, en même temps que les piles et les dates de péremption : il est facile d'y piocher sans le remplacer.</li>
</ul>
<p class="note">Il n'existe pas de plafond légal pour conserver des espèces chez soi. En revanche, un particulier résidant en France ne peut pas payer un professionnel plus de 1 000 € en espèces. Votre assurance habitation couvre souvent mal le vol d'espèces : vérifiez votre contrat.</p>"""),
 ],
 faq=[
  ("Combien d'argent liquide garder chez soi en cas de crise ?", "Aucun montant officiel n'existe en France. Un repère européen courant est d'environ 70 € par adulte et 30 € par enfant, en petites coupures, de quoi faire trois jours d'achats essentiels."),
  ("Pourquoi le guide « Tous responsables » conseille-t-il de l'argent liquide ?", "Parce que les distributeurs peuvent ne pas fonctionner pendant une crise. Une coupure d'électricité ou une cyberattaque peut aussi bloquer la carte bancaire et le paiement sans contact."),
  ("Y a-t-il une limite pour garder des espèces chez soi ?", "Non, aucun plafond légal ne limite les espèces conservées à domicile. Pour payer un professionnel en espèces, un particulier résidant en France est en revanche limité à 1 000 €."),
  ("Faut-il retirer de l'argent avant une tempête annoncée ?", "Oui, si votre kit n'en contient pas : retirez une somme raisonnable quelques jours avant, sans attendre la dernière minute, quand les distributeurs sont pris d'assaut ou à court de billets."),
 ],
 related=["kit-de-survie-72h", "cyberattaque-que-faire", "coupure-electricite-que-faire", "sac-de-secours"],
)

# ------------------------------------------------------------------ 2. Couper gaz, eau, électricité
page(
 slug="couper-gaz-eau-electricite", emoji="🔧",
 title="Couper le gaz, l'eau et l'électricité en urgence",
 desc="Où trouver le disjoncteur, le robinet de gaz et la vanne d'eau, quand les couper (inondation, fuite, séisme) et qui appeler : GRDF 0 800 47 33 33, Enedis.",
 h1="Couper le gaz, l'eau et l'électricité : où, quand et comment",
 lead="Savoir couper l'eau, l'électricité et le gaz fait partie des réflexes de sécurité du logement cités par le guide « Tous responsables ». Repérez dès aujourd'hui le disjoncteur général, le robinet de gaz et la vanne d'arrêt d'eau. En cas d'odeur de gaz, ne touchez à aucun interrupteur, sortez, puis appelez le 0 800 47 33 33 ou le 18.",
 source="guide « Tous responsables » et info.gouv.fr, GRDF, Enedis",
 nav_label="Couper gaz, eau, électricité",
 sections=[
  ("reperer", "Repérer les trois commandes, avant la crise", """
<table class="tbl"><thead><tr><th>Réseau</th><th>Où la trouver</th><th>Comment couper</th></tr></thead><tbody>
<tr><td>Électricité</td><td>Disjoncteur général, sur le tableau électrique ou près du compteur</td><td>Basculez le bouton ou la manette sur 0 (OFF)</td></tr>
<tr><td>Gaz</td><td>Robinet sur le tuyau avant le compteur, et robinet avant chaque appareil</td><td>Un quart de tour : poignée en travers du tuyau = fermé</td></tr>
<tr><td>Eau</td><td>Robinet d'arrêt général près du compteur d'eau (cave, placard technique, sous l'évier, regard extérieur)</td><td>Tournez dans le sens des aiguilles d'une montre jusqu'à la butée</td></tr></tbody></table>
<ul class="check">
<li>Faites le tour <strong>en famille</strong> : chaque adulte et chaque adolescent doit savoir où sont les trois commandes.</li>
<li>Collez une <strong>étiquette</strong> sur chaque commande et gardez une lampe à proximité du tableau électrique.</li>
<li>Testez la vanne d'eau une fois par an : une vanne jamais manœuvrée peut se bloquer.</li>
<li>En appartement, demandez au syndic ou au gardien où se trouvent les vannes générales de l'immeuble.</li>
</ul>"""),
  ("quand", "Quand faut-il couper ?", """
<div class="cards">
<div class="card"><h3><span class="ic" aria-hidden="true">👃</span>Odeur de gaz</h3><ul><li>N'actionnez aucun interrupteur ni appareil électrique, n'allumez aucune flamme</li><li>Si c'est sans risque, fermez le robinet de gaz et ouvrez les fenêtres</li><li>Sortez avec tous les occupants, prévenez les voisins</li><li>Une fois dehors, appelez le 0 800 47 33 33 (GRDF, gratuit, 24 h/24) ou le 18</li></ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">🌊</span>Inondation</h3><ul><li>Coupez l'électricité et le gaz avant que l'eau n'arrive</li><li>Ne touchez jamais le tableau électrique les pieds dans l'eau ou les mains mouillées</li><li>Montez dans les étages, ne descendez pas à la cave</li></ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">🏚️</span>Séisme, évacuation</h3><ul><li>Après les secousses, coupez le gaz et l'électricité avant de sortir</li><li>En cas d'évacuation demandée par les autorités, coupez gaz, électricité et eau si vous en avez le temps</li></ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">💧</span>Fuite d'eau, gel</h3><ul><li>Fermez la vanne générale pour limiter les dégâts</li><li>En cas de grand froid et de départ prolongé, coupez l'eau et videz les canalisations exposées</li></ul></div>
</div>"""),
  ("remettre", "Remettre en service", """
<ul class="check">
<li><strong>Électricité</strong> : vérifiez que les appareils et les prises sont secs, puis réenclenchez le disjoncteur. Après une inondation, faites contrôler l'installation par un électricien avant de remettre le courant.</li>
<li><strong>Gaz</strong> : ne rouvrez qu'en l'absence d'odeur. Si la coupure vient du réseau ou si un appareil ne redémarre pas, appelez GRDF ou votre chauffagiste plutôt que de bricoler.</li>
<li><strong>Eau</strong> : rouvrez doucement la vanne et laissez couler le robinet quelques minutes avant de boire. Respectez les consignes de la mairie si l'eau a été déclarée non potable.</li>
</ul>"""),
  ("numeros", "Les numéros à noter dans votre kit", """
<table class="tbl"><thead><tr><th>Problème</th><th>Numéro</th></tr></thead><tbody>
<tr><td>Odeur ou fuite de gaz</td><td>0 800 47 33 33 (Urgence sécurité gaz GRDF, gratuit, 24 h/24)</td></tr>
<tr><td>Panne ou danger électrique sur le réseau</td><td>09 726 750 suivi des 2 chiffres de votre département (dépannage Enedis)</td></tr>
<tr><td>Eau</td><td>Numéro d'urgence indiqué sur votre facture d'eau</td></tr>
<tr><td>Danger immédiat, personne en malaise</td><td>18 (pompiers) ou 112</td></tr></tbody></table>"""),
 ],
 faq=[
  ("Comment couper le gaz en urgence ?", "Tournez d'un quart de tour le robinet situé avant le compteur : la poignée en travers du tuyau signifie fermé. En cas d'odeur de gaz, n'actionnez aucun interrupteur, sortez et appelez le 0 800 47 33 33 ou le 18 depuis l'extérieur."),
  ("Où se trouve le robinet d'arrêt d'eau ?", "Le plus souvent près du compteur d'eau : à la cave, dans un placard technique, sous l'évier ou dans un regard à l'extérieur. En immeuble, le syndic ou le gardien connaît l'emplacement des vannes générales."),
  ("Faut-il couper l'électricité en cas d'inondation ?", "Oui, avant que l'eau n'atteigne le logement, et jamais les pieds dans l'eau ou les mains mouillées. Faites vérifier l'installation par un électricien avant de remettre le courant."),
  ("Quel numéro appeler pour une odeur de gaz ?", "Le 0 800 47 33 33, Urgence sécurité gaz de GRDF, gratuit et joignable 24 h/24, ou le 18. Appelez toujours depuis l'extérieur du logement."),
 ],
 related=["inondation-que-faire", "seisme-que-faire", "coupure-electricite-que-faire", "groupe-electrogene-securite"],
)

# ------------------------------------------------------------------ 3. Feu de casserole, début d'incendie
page(
 slug="feu-casserole-debut-incendie", emoji="🧯",
 title="Feu de casserole ou début d'incendie : les bons gestes",
 desc="Feu d'huile : jamais d'eau, coupez la chaleur et couvrez. Feu naissant, extincteur, couverture anti-feu, quand sortir et appeler le 18 : les gestes à connaître.",
 h1="Feu de casserole, début d'incendie : que faire ?",
 lead="Sur un feu d'huile, ne jetez jamais d'eau : coupez la chaleur et couvrez la casserole avec un couvercle ou un linge humide. Sur un petit feu de papier ou de tissu, jetez de l'eau à la base des flammes. Si le feu persiste quelques secondes, sortez, fermez les portes et appelez le 18 ou le 112.",
 source="préfecture de l'Oise (risque d'incendie domestique), Ville de Paris, sapeurs-pompiers",
 nav_label="Feu de casserole",
 sections=[
  ("huile", "Feu d'huile ou de friture", """
<ul class="check">
<li><strong>Ne jetez jamais d'eau</strong> : au contact de l'huile en feu, l'eau provoque une boule de feu qui embrase toute la pièce.</li>
<li><strong>Coupez la chaleur</strong> sous la casserole, et la hotte si elle fonctionne.</li>
<li><strong>Couvrez</strong> avec un couvercle, une couverture anti-feu ou un linge humide bien essoré, en protégeant vos bras.</li>
<li><strong>Ne déplacez pas</strong> la casserole et ne soulevez pas le couvercle avant que l'huile ait refroidi.</li>
</ul>"""),
  ("naissant", "Feu naissant : papier, poubelle, rideau, canapé", """
<ul class="check">
<li>Jetez de l'eau <strong>à la base des flammes</strong>, près du sol, pas sur le haut du feu.</li>
<li>Si le feu vient d'un appareil électrique, <strong>coupez d'abord le courant</strong> au disjoncteur. Ne jetez jamais d'eau sur un appareil encore branché.</li>
<li>Un extincteur ne sert que si vous savez l'utiliser et que la sortie reste dans votre dos.</li>
</ul>
<p class="note">Les pompiers résument ainsi la vitesse d'un incendie : il faut un verre d'eau la première minute, un seau la deuxième, une citerne la troisième. Passé les premières secondes, ne luttez pas.</p>"""),
  ("sortir", "Quand renoncer et sortir", """
<ul class="check">
<li><strong>Sortez</strong> si le feu grandit, si la fumée envahit la pièce ou au moindre doute. Faites sortir tout le monde.</li>
<li><strong>Fermez</strong> la porte de la pièce en feu, puis la porte d'entrée : cela ralentit le feu et la fumée.</li>
<li><strong>Ne prenez jamais l'ascenseur.</strong> Dans la fumée, baissez-vous : l'air est plus respirable près du sol.</li>
<li>Si la fumée passe sous la porte d'entrée et que la porte est chaude, <strong>ne l'ouvrez pas</strong> : restez dans une pièce, calfeutrez la porte avec des linges mouillés et signalez-vous à la fenêtre.</li>
<li><strong>Appelez le 18 ou le 112</strong> une fois à l'abri.</li>
</ul>"""),
  ("equiper", "S'équiper : quatre achats utiles", """
<div class="cards">
<div class="card"><h3><span class="ic" aria-hidden="true">🔔</span>Détecteur de fumée</h3><ul><li>Obligatoire dans chaque logement</li><li>À tester tous les mois</li><li><a href="detecteur-de-fumee.html">Où l'installer</a></li></ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">🧶</span>Couverture anti-feu</h3><ul><li>Norme EN 1869</li><li>Fixée près de la cuisine, pas au-dessus des plaques</li><li>Étouffe un feu de casserole ou un vêtement en feu</li></ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">🧯</span>Extincteur</h3><ul><li>Un modèle pour usage domestique, adapté aux feux de cuisine (classe F pour les huiles)</li><li>Près de la sortie, pas au fond de la cuisine</li><li>Lisez le mode d'emploi à l'achat, pas le jour du feu</li></ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">☁️</span>Détecteur de monoxyde de carbone</h3><ul><li>Indispensable avec une chaudière, un poêle ou une cheminée</li><li>Norme NF EN 50291</li><li><a href="detecteur-de-fumee.html#monoxyde">Pourquoi et comment</a></li></ul></div>
</div>"""),
 ],
 faq=[
  ("Que faire si l'huile prend feu dans une casserole ?", "Ne jetez jamais d'eau. Coupez la chaleur, couvrez avec un couvercle, une couverture anti-feu ou un linge humide, et ne déplacez pas la casserole avant qu'elle ait refroidi. Si le feu continue, sortez et appelez le 18."),
  ("Pourquoi ne faut-il pas jeter d'eau sur de l'huile en feu ?", "L'eau se vaporise instantanément au contact de l'huile brûlante et projette des gouttes d'huile enflammées : une boule de feu se forme et embrase la pièce."),
  ("Faut-il un extincteur à la maison ?", "Il n'est pas obligatoire, contrairement au détecteur de fumée. Une couverture anti-feu près de la cuisine et un petit extincteur domestique sont utiles, à condition de savoir s'en servir et de garder la sortie dans son dos."),
  ("Quel numéro appeler en cas d'incendie ?", "Le 18 pour les pompiers ou le 112, numéro d'urgence européen. Appelez une fois sorti et à l'abri, en donnant l'adresse exacte et l'étage."),
 ],
 related=["detecteur-de-fumee", "trousse-de-secours-kit-urgence", "plan-familial-mise-en-surete", "couper-gaz-eau-electricite"],
)

# ------------------------------------------------------------------ 4. Toilettes sèches et hygiène sans eau
page(
 slug="toilettes-seches-hygiene-sans-eau", emoji="🚽",
 title="Toilettes sans eau : faire des toilettes sèches d'urgence",
 desc="Coupure d'eau, inondation ou séisme : fabriquer des toilettes sèches avec un seau et des sacs, rester propre sans eau et éviter les maladies.",
 h1="Toilettes sèches d'urgence et hygiène sans eau",
 lead="Quand l'eau est coupée, gardez votre réserve pour boire et cuisiner, pas pour la chasse d'eau. Un seau de 15 à 20 litres, deux sacs poubelle solides et de la sciure ou de la litière suffisent pour faire des toilettes sèches. Lavez-vous les mains au gel hydroalcoolique après chaque passage pour éviter les maladies.",
 source="guide « Tous responsables » (hygiène du kit d'urgence), autorités sanitaires",
 nav_label="Toilettes sans eau",
 sections=[
  ("fabriquer", "Fabriquer des toilettes sèches en 5 minutes", """
<ol class="steps-list">
<li><strong>Un seau</strong> de 15 à 20 litres, idéalement avec couvercle.</li>
<li><strong>Deux sacs poubelle épais</strong> l'un dans l'autre, rabattus sur le bord du seau.</li>
<li><strong>Une assise</strong> : la lunette de vos toilettes posée dessus, ou une frite de piscine fendue sur le bord.</li>
<li><strong>Un fond</strong> de sciure, de litière pour chat ou de papier journal déchiré.</li>
<li><strong>Après chaque passage</strong>, couvrez d'une poignée de sciure ou de litière, puis refermez le couvercle.</li>
</ol>
<p class="note">Vous pouvez aussi garder vos toilettes : videz la cuvette, placez les deux sacs dans la cuvette et utilisez-les de la même façon, sans tirer la chasse.</p>"""),
  ("utiliser", "Utiliser et vider sans risque", """
<ul class="check">
<li><strong>Changez le sac à moitié plein</strong> : un sac trop lourd se déchire.</li>
<li>Si possible, <strong>urinez à part</strong> (bouteille ou seau séparé) : les déchets sentent moins et le sac se remplit moins vite.</li>
<li><strong>Fermez le sac par un double nœud</strong> et stockez-le dehors, à l'ombre, dans une poubelle fermée, hors de portée des enfants et des animaux.</li>
<li>Suivez les <strong>consignes de la mairie</strong> pour l'évacuation des déchets. Ne les jetez jamais dans la nature ni dans un cours d'eau.</li>
<li>Après une inondation, n'utilisez pas les toilettes de la maison tant que les égouts ne sont pas déclarés en état de marche.</li>
</ul>"""),
  ("hygiene", "Rester propre avec très peu d'eau", """
<ul class="check">
<li><strong>Les mains d'abord</strong> : gel hydroalcoolique après les toilettes et avant de manger ou de cuisiner.</li>
<li><strong>Lingettes</strong> pour la toilette du corps, en commençant par le visage et en finissant par les pieds.</li>
<li><strong>Un verre d'eau</strong> suffit pour se brosser les dents.</li>
<li>Gardez l'eau de rinçage de la vaisselle pour <strong>nettoyer le sol</strong>, jamais pour boire.</li>
</ul>"""),
  ("kit", "À ajouter au kit d'urgence", """
<ul class="check">
<li>Un rouleau de sacs poubelle épais (30 à 50 litres)</li>
<li>Un sac de sciure ou de litière pour chat</li>
<li>Du papier toilette et des mouchoirs</li>
<li>Du gel hydroalcoolique et des lingettes</li>
<li>Des gants jetables</li>
<li>Des protections périodiques et des couches si besoin</li>
</ul>"""),
 ],
 faq=[
  ("Comment faire des toilettes quand l'eau est coupée ?", "Placez deux sacs poubelle épais dans un seau de 15 à 20 litres ou dans la cuvette vidée, couvrez chaque passage d'une poignée de sciure ou de litière et changez le sac quand il est à moitié plein."),
  ("Peut-on tirer la chasse d'eau avec sa réserve d'eau ?", "Mieux vaut l'éviter : la réserve sert d'abord à boire et à cuisiner, à raison d'au moins 6 litres par personne pour 3 jours. Utilisez plutôt des toilettes sèches."),
  ("Que faire des sacs de toilettes sèches ?", "Fermez-les par un double nœud et stockez-les dehors dans une poubelle fermée, à l'ombre et hors de portée des enfants et des animaux, puis suivez les consignes de la mairie pour leur évacuation."),
  ("Comment se laver sans eau ?", "Gel hydroalcoolique pour les mains, lingettes pour le corps et un verre d'eau pour les dents. Gardez l'eau propre pour boire."),
 ],
 related=["combien-eau-stocker-par-personne", "purifier-eau-pastilles-filtre", "inondation-que-faire", "seisme-que-faire"],
)

# ------------------------------------------------------------------ 5. Bloqué dans un ascenseur
page(
 slug="bloque-ascenseur-que-faire", emoji="🛗",
 title="Bloqué dans un ascenseur : que faire ? Les bons réflexes",
 desc="Panne ou coupure de courant : appuyez sur l'alarme (cloche jaune), ne forcez jamais les portes, patientez. Si personne ne répond ou en cas de malaise : le 112.",
 h1="Bloqué dans un ascenseur : que faire ?",
 lead="Appuyez quelques secondes sur le bouton d'alarme marqué d'une cloche jaune : il relie la cabine à un centre d'assistance. Ne forcez jamais les portes et ne sortez pas seul si la cabine est entre deux étages. Restez calme, l'air se renouvelle. Si personne ne répond après quelques minutes, ou en cas de malaise, appelez le 112.",
 source="ministère de la Transition écologique (sécurité des ascenseurs), sapeurs-pompiers, Fédération des ascenseurs",
 nav_label="Bloqué dans un ascenseur",
 sections=[
  ("reflexes", "Les 6 bons réflexes", """
<ol class="steps-list">
<li><strong>Appuyez sur le bouton d'alarme</strong> (cloche jaune) pendant quelques secondes, puis attendez la réponse par le haut-parleur.</li>
<li><strong>Indiquez</strong> l'adresse, le bâtiment, l'ascenseur concerné, le nombre de personnes et si quelqu'un a un problème de santé.</li>
<li><strong>Essayez le bouton d'ouverture des portes</strong> : si la cabine est bien arrêtée à un étage, les portes peuvent s'ouvrir normalement.</li>
<li><strong>Patientez assis</strong> : une cabine à l'arrêt est retenue par ses freins de sécurité et l'air s'y renouvelle, elle n'est pas étanche.</li>
<li><strong>Économisez votre téléphone</strong> : baissez la luminosité, gardez-le pour appeler ou vous éclairer.</li>
<li><strong>Appelez le 112</strong> si personne ne répond à l'alarme après quelques minutes, ou tout de suite en cas de malaise, de fumée ou de personne fragile. Les personnes sourdes ou malentendantes peuvent écrire au 114 par SMS.</li>
</ol>"""),
  ("jamais", "Ce qu'il ne faut jamais faire", """
<ul class="check">
<li><strong>Forcer ou écarter les portes</strong> : vous risquez de débloquer la cabine au mauvais moment ou de vous blesser.</li>
<li><strong>Sortir si la cabine est entre deux étages</strong>, même si les portes s'ouvrent : le vide sous la cabine donne directement sur la cage d'ascenseur.</li>
<li><strong>Passer par la trappe du plafond</strong> ou escalader : elle sert uniquement aux techniciens.</li>
<li><strong>Sauter ou secouer la cabine</strong> pour « la relancer » : cela peut déclencher un nouveau blocage.</li>
<li><strong>Laisser un voisin ouvrir les portes palières</strong> avec un outil : seuls l'ascensoriste et les pompiers savent sécuriser la cabine avant de vous faire sortir.</li>
</ul>"""),
  ("calme", "Dans le noir, la chaleur ou l'angoisse", """
<ul class="check">
<li>Si la lumière s'éteint pendant une coupure de courant, utilisez la lampe de votre téléphone quelques secondes, puis éteignez-la pour garder de la batterie.</li>
<li><strong>Respirez lentement</strong> : inspirez par le nez en comptant jusqu'à 4, expirez par la bouche en comptant jusqu'à 6. Recommencez plusieurs fois.</li>
<li>Asseyez-vous, desserrez vos vêtements, buvez un peu d'eau si vous en avez.</li>
<li>Parlez aux autres passagers, rassurez les enfants en leur expliquant que les secours arrivent et en leur donnant une petite mission (compter, chanter, tenir la lampe).</li>
<li>Si vous êtes claustrophobe, dites-le à l'opérateur de l'alarme : il peut rester en ligne avec vous.</li>
</ul>"""),
  ("alarme", "Et si le bouton d'alarme ne répond pas ?", """
<p>Chaque cabine doit disposer d'une téléalarme, reconnaissable à son bouton marqué d'une cloche jaune. Mais certaines téléalarmes anciennes fonctionnent encore sur le réseau mobile 2G : la Fédération des ascenseurs a prévenu qu'à l'arrêt de ce réseau, une personne bloquée qui appuie sur le bouton risque de n'avoir aucune réponse.</p>
<ul class="check">
<li>Sans réponse après deux ou trois appuis espacés, <strong>appelez le 112</strong> avec votre portable : ce numéro passe par n'importe quel réseau mobile disponible.</li>
<li>Pas de réseau ? <strong>Tapez fort et régulièrement</strong> sur la porte et appelez à l'aide, surtout aux heures de passage.</li>
<li>Copropriétaires et locataires : demandez au syndic ou au bailleur si la téléalarme de l'immeuble a été mise à jour vers la 4G.</li>
</ul>"""),
  ("crise", "Pendant une crise : laissez l'ascenseur", """
<div class="cards">
<div class="card"><h3><span class="ic" aria-hidden="true">🔥</span>Incendie</h3><ul><li>Jamais l'ascenseur : prenez l'escalier</li><li>La cabine peut s'arrêter à l'étage du feu</li><li><a href="detecteur-de-fumee.html">Réflexes incendie</a></li></ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">🏚️</span>Séisme</h3><ul><li>Pas d'ascenseur après les secousses</li><li>Évacuez par l'escalier, calmement</li><li><a href="seisme-que-faire.html">Que faire en cas de séisme</a></li></ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">⚡</span>Coupure de courant</h3><ul><li>Coupures annoncées, orages, tempêtes : prenez l'escalier</li><li><a href="coupure-electricite-que-faire.html">Que faire en cas de coupure</a></li></ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">🌊</span>Inondation</h3><ul><li>Ne descendez jamais au parking ou au sous-sol en ascenseur</li><li><a href="inondation-que-faire.html">Consignes inondation</a></li></ul></div>
</div>"""),
  ("temoin", "Vous êtes témoin, ou vous vivez en étage", """
<ul class="check">
<li><strong>Témoin</strong> : parlez à la personne à travers la porte pour la rassurer, appelez le numéro de l'ascensoriste affiché dans le hall ou dans la cabine, ou le gardien. Appelez le 18 ou le 112 en cas de malaise. N'ouvrez jamais les portes vous-même.</li>
<li><strong>Vous ne pouvez pas descendre à pied</strong> (fauteuil roulant, âge, maladie) : prévoyez avec vos voisins qui vous aidera en cas de panne prolongée, et gardez chez vous de quoi tenir quelques jours. Voir le <a href="kit-urgence-handicap.html">kit d'urgence en situation de handicap</a>.</li>
<li>Notez dans votre téléphone et sur papier le <strong>numéro de l'ascensoriste et du syndic</strong> de votre immeuble.</li>
</ul>"""),
 ],
 faq=[
  ("Que faire si je suis bloqué dans un ascenseur ?", "Appuyez sur le bouton d'alarme marqué d'une cloche jaune, donnez l'adresse et le nombre de personnes, puis patientez sans forcer les portes. Si personne ne répond après quelques minutes ou en cas de malaise, appelez le 112."),
  ("Un ascenseur bloqué peut-il tomber ?", "Une cabine à l'arrêt est retenue par ses câbles et par des freins de sécurité. Le vrai danger, c'est d'essayer de sortir seul entre deux étages : la cage d'ascenseur est ouverte sous la cabine."),
  ("Peut-on manquer d'air dans un ascenseur bloqué ?", "Non. Une cabine d'ascenseur n'est pas hermétique : l'air se renouvelle par les jours autour des portes et par la ventilation. La sensation d'étouffement vient surtout du stress : respirez lentement."),
  ("Que faire si le bouton d'alarme ne répond pas ?", "Réessayez deux ou trois fois, puis appelez le 112 avec votre portable : ce numéro passe par n'importe quel réseau disponible. Sans réseau, tapez fort sur la porte et appelez à l'aide."),
  ("Faut-il prendre l'ascenseur pendant une coupure de courant ou un incendie ?", "Non. En cas d'incendie, de séisme, d'orage violent ou de coupure de courant annoncée, prenez l'escalier : une cabine peut s'arrêter entre deux étages ou à l'étage du feu."),
 ],
 related=["coupure-electricite-que-faire", "detecteur-de-fumee", "kit-urgence-handicap", "seisme-que-faire"],
)

# ------------------------------------------------------------------ 6. Coupure d'eau (avec section bord de mer)
page(
 slug="coupure-eau-que-faire", emoji="🚱",
 title="Coupure d'eau : que faire ? Les bons réflexes",
 desc="Plus d'eau au robinet ou eau déclarée non potable : qui prévenir, comment économiser, où trouver de l'eau, et en bord de mer, l'entraide des bateaux.",
 h1="Coupure d'eau : que faire ?",
 lead="Vérifiez d'abord si vos voisins sont aussi privés d'eau, puis consultez le site ou le numéro d'urgence de votre service des eaux, indiqué sur la facture. Gardez votre réserve pour boire et cuisiner : au moins 6 litres par personne pour 3 jours. Si la coupure dure, la mairie organise une distribution d'eau en bouteille.",
 source="ARS (restrictions de consommation), DGCCRF, mairies et services des eaux, guide « Tous responsables »",
 nav_label="Coupure d'eau",
 sections=[
  ("avant-coupure", "Coupure annoncée : remplissez vos réserves", """
<p>Travaux annoncés par le service des eaux, tempête, cyclone ou grand froid prévus : profitez des heures qui précèdent pour remplir tout ce que vous pouvez.</p>
<ul class="check">
<li><strong>Bouteilles et bidons alimentaires propres</strong>, bien fermés : c'est l'eau pour boire et cuisiner. Comptez au moins 6 litres par personne pour 3 jours, plus pour les bébés et les animaux.</li>
<li><strong>Casseroles, marmites et faitouts</strong>, couverts d'un couvercle : une réserve d'appoint pour la cuisine et la vaisselle des premières heures.</li>
<li><strong>La baignoire</strong>, bonde bien fermée : souvent plus de 100 litres pour la chasse d'eau, la toilette et le ménage. Ne buvez pas cette eau.</li>
<li><strong>Seaux, bassines et arrosoirs</strong> : utiles pour la chasse d'eau et le nettoyage.</li>
<li><strong>Le ballon d'eau chaude</strong> garde de l'eau, mais n'y touchez pas sans savoir le couper et le vidanger en sécurité.</li>
</ul>
<p class="note">Avec de jeunes enfants à la maison, ne laissez jamais une baignoire ou un seau rempli sans surveillance : quelques centimètres d'eau suffisent pour une noyade. Si un avis « eau à ne pas consommer » est déjà en vigueur, ne stockez pas l'eau du robinet pour la boire.</p>"""),
  ("reflexes", "Les premiers réflexes", """
<ol class="steps-list">
<li><strong>Demandez aux voisins</strong> : si eux ont de l'eau, le problème vient sans doute de chez vous (fuite, vanne fermée, compteur).</li>
<li><strong>Contactez le service des eaux</strong> : son numéro d'urgence figure sur votre facture d'eau. Beaucoup publient aussi les coupures en cours sur leur site.</li>
<li><strong>Suivez les informations de la mairie</strong> : affichage, site internet, réseaux sociaux, alertes par SMS. Le maire doit afficher les restrictions d'usage de l'eau.</li>
<li><strong>Fermez les robinets</strong> restés ouverts, pour éviter un dégât des eaux au retour de l'eau.</li>
<li><strong>Mettez votre réserve de côté</strong> : elle sert d'abord à boire, cuisiner et se laver les mains.</li>
</ol>"""),
  ("avis", "Eau coupée ou eau non potable : ne confondez pas", """
<div class="cards">
<div class="card"><h3><span class="ic" aria-hidden="true">🚱</span>Coupure</h3><ul><li>Plus d'eau au robinet</li><li>Utilisez votre réserve et la distribution de la mairie</li></ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">♨️</span>Eau à faire bouillir</h3><ul><li>L'eau coule mais doit être bouillie avant de la boire ou de cuisiner</li><li>Suivez la durée d'ébullition indiquée dans l'avis</li></ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">⛔</span>Eau à ne pas consommer</h3><ul><li>Ne la buvez pas, même bouillie</li><li>Eau en bouteille pour boire, cuisiner, préparer les biberons</li></ul></div>
</div>
<p class="note">Lisez l'avis exact diffusé par la mairie, le service des eaux ou l'Agence régionale de santé (ARS) : c'est lui qui dit ce que vous pouvez faire avec l'eau du robinet, et quand la restriction est levée.</p>"""),
  ("economiser", "Faire durer votre réserve", """
<ul class="check">
<li><strong>Priorité</strong> : boire, préparer les repas et les biberons, se laver les mains.</li>
<li><strong>Toilettes</strong> : ne tirez pas la chasse avec l'eau potable, passez aux <a href="toilettes-seches-hygiene-sans-eau.html">toilettes sèches d'urgence</a>.</li>
<li><strong>Hygiène</strong> : gel hydroalcoolique et lingettes à la place de la douche.</li>
<li><strong>Vaisselle</strong> : assiettes réutilisées, papier ou vaisselle jetable le temps de la coupure.</li>
<li>Pour savoir combien en garder chez soi : <a href="combien-eau-stocker-par-personne.html">combien d'eau stocker par personne</a>.</li>
</ul>"""),
  ("trouver", "Où trouver de l'eau ?", """
<ul class="check">
<li><strong>Distribution organisée par la mairie</strong> ou le service des eaux : eau en bouteille ou citernes. Venez avec des récipients alimentaires propres et fermés.</li>
<li><strong>Signalez à la mairie</strong> les voisins qui ne peuvent pas se déplacer : personnes âgées, malades, parents seuls avec de jeunes enfants.</li>
<li><strong>Eau de pluie, de puits ou de rivière</strong> : réservez-la aux toilettes et au nettoyage, ou <a href="purifier-eau-pastilles-filtre.html">rendez-la potable</a> avant de la boire.</li>
</ul>"""),
  ("bord-de-mer", "Vous êtes en bord de mer : l'entraide des bateaux", """
<p>Certains bateaux de plaisance, surtout ceux de grande croisière, sont équipés d'un <strong>dessalinisateur</strong> (ou osmoseur), qui transforme l'eau de mer en eau douce. Pendant une coupure longue, c'est une piste d'entraide à proposer.</p>
<ul class="check">
<li><strong>Contactez la capitainerie du port</strong> : elle connaît les bateaux présents et peut relayer un appel aux plaisanciers équipés d'un dessalinisateur.</li>
<li><strong>Prévenez la mairie</strong> : une distribution d'eau à la population est encadrée par l'ARS. La mairie peut coordonner cette entraide avec la distribution officielle.</li>
<li><strong>Restez réaliste</strong> : un dessalinisateur de bateau produit en général 30 à 150 litres par heure. De quoi dépanner quelques foyers, pas un quartier.</li>
<li><strong>Eau claire, pas eau du port</strong> : la qualité de l'eau produite dépend de l'eau aspirée. L'eau du bassin, souvent trouble ou polluée, encrasse la membrane. Les plaisanciers produisent de préférence au large ou en eau claire.</li>
<li><strong>Récipients propres</strong> : utilisez des bidons ou bouteilles alimentaires, consommez l'eau dans les jours qui suivent et, en cas de doute, faites-la bouillir.</li>
<li><strong>L'eau de mer</strong> peut servir à la chasse d'eau ou au nettoyage, jamais à boire ni à cuisiner.</li>
</ul>"""),
  ("retour", "Quand l'eau revient", """
<ul class="check">
<li>Laissez couler l'eau froide quelques minutes, jusqu'à ce qu'elle soit claire.</li>
<li>Une eau un peu trouble ou blanchâtre au retour est fréquente. Si elle reste colorée ou a un goût inhabituel, appelez le service des eaux.</li>
<li>Si un avis « eau à faire bouillir » ou « eau à ne pas consommer » a été publié, respectez-le jusqu'à sa levée officielle, même si l'eau paraît normale.</li>
<li>Refaites votre réserve d'eau dès que possible.</li>
</ul>"""),
 ],
 faq=[
  ("Que faire en cas de coupure d'eau ?", "Vérifiez si vos voisins sont touchés, contactez le service des eaux (numéro sur la facture) et suivez les informations de la mairie. Gardez votre réserve pour boire et cuisiner, et passez aux toilettes sèches pour économiser l'eau."),
  ("Faut-il remplir la baignoire avant une coupure d'eau ?", "Oui, si la coupure est annoncée ou probable : l'eau de la baignoire sert à la chasse d'eau, à la toilette et au ménage, pas à boire. Pour boire et cuisiner, remplissez des bouteilles, des bidons alimentaires propres et des casseroles couvertes. Ne laissez jamais une baignoire pleine sans surveillance avec de jeunes enfants."),
  ("Qui appeler en cas de coupure d'eau ?", "Le numéro d'urgence de votre service des eaux, indiqué sur votre facture d'eau. La mairie informe aussi des coupures en cours et des points de distribution d'eau en bouteille."),
  ("Quelle différence entre eau coupée et eau non potable ?", "En cas de coupure, l'eau ne coule plus. En cas d'eau non potable, elle coule mais ne doit pas être bue, ou seulement après ébullition, selon l'avis diffusé par la mairie, le service des eaux ou l'ARS."),
  ("Peut-on demander de l'eau aux bateaux pendant une coupure ?", "Oui, en bord de mer, la capitainerie peut relayer un appel aux plaisanciers équipés d'un dessalinisateur. Prévenez aussi la mairie, car la distribution d'eau à la population est encadrée par l'ARS. Un dessalinisateur de bateau produit en général 30 à 150 litres par heure."),
  ("L'eau est trouble quand elle revient : peut-on la boire ?", "Laissez couler l'eau froide quelques minutes. Si elle reste trouble, colorée ou a un goût inhabituel, ne la buvez pas et appelez le service des eaux. Respectez tout avis de restriction jusqu'à sa levée."),
 ],
 related=["combien-eau-stocker-par-personne", "toilettes-seches-hygiene-sans-eau", "purifier-eau-pastilles-filtre", "couper-gaz-eau-electricite"],
)


def build(p):
    url = f"https://tousprets.fr/{p['slug']}.html"
    head_end = TPL.index('<script type="application/ld+json">')
    nav_start = TPL.index('<div class="layout">')
    main_start = TPL.index('<main id="contenu">')
    foot_start = TPL.index('<footer')
    head = TPL[:head_end]
    old_title = re.search(r"<title>(.*?)</title>", head).group(1)
    old_desc = re.search(r'name="description" content="(.*?)"', head).group(1)
    head = head.replace(old_title, html.escape(p["title"], quote=False)).replace(old_desc, html.escape(p["desc"]))
    head = head.replace("https://tousprets.fr/radio-a-piles-kit-urgence.html", url)
    head = head.replace("kit d'urgence 72h, radio à piles", "kit d'urgence 72h, " + p["nav_label"].lower())
    g = [
      {"@type": "Article", "headline": p["h1"], "description": p["desc"], "inLanguage": "fr-FR",
       "author": {"@type": "Organization", "name": "Tous prêts", "url": "https://tousprets.fr/"},
       "publisher": {"@type": "Organization", "name": "Tous prêts", "logo": {"@type": "ImageObject", "url": "https://tousprets.fr/icon-512.png"}},
       "datePublished": DATE, "dateModified": DATE, "mainEntityOfPage": url, "image": "https://tousprets.fr/og-image.png"},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Tous prêts", "item": "https://tousprets.fr/"},
        {"@type": "ListItem", "position": 2, "name": p["h1"], "item": url}]},
      {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
    ]
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + "</script>\n"
    rest_head = TPL[TPL.index("</script>", head_end) + len("</script>\n"):nav_start]
    nav = TPL[nav_start:main_start].replace(' aria-current="page"', "")
    toc = "".join(f'<li><a href="#{sid}">{t}</a></li>' for sid, t, _ in p["sections"]) + '<li><a href="#faq">Questions fréquentes</a></li>'
    secs = "".join(f'<section id="{sid}" aria-labelledby="{sid}-t"><h2 id="{sid}-t">{t}</h2>{body.strip()}</section>' for sid, t, body in p["sections"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in p["faq"])
    titles = {}
    for r in p["related"]:
        f = os.path.join(SITE, r + ".html")
        if os.path.exists(f):
            m = re.search(r"<h1[^>]*>(.*?)</h1>", open(f, encoding="utf-8").read(), re.S)
            titles[r] = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else r
        else:
            titles[r] = next((q["h1"] for q in PAGES if q["slug"] == r), r)
    rel = "".join(f'<li><a href="{r}.html">{titles[r]}</a></li>' for r in p["related"]) + '<li><a href="./">Checklist du kit d\'urgence 72h (appli gratuite)</a></li>'
    main = (f'<main id="contenu"><div class="hero"><div class="wrap">\n'
            f'<div class="crumbs"><a href="./">Tous prêts</a> › {p["h1"]}</div>\n'
            f'<span class="emoji" aria-hidden="true">{p["emoji"]}</span>\n<h1>{p["h1"]}</h1>\n'
            f'<p class="lead">{p["lead"]}</p>\n'
            f'<div class="meta"><span>Mis à jour le {DATE_FR}</span><span>Sources : {p["source"]}</span></div>\n</div></div>\n<div class="wrap">\n'
            f'<nav class="toc" aria-label="Sommaire"><strong>Sommaire</strong><ol>{toc}</ol></nav>\n{secs}\n'
            f'<section id="faq" class="faq" aria-labelledby="faq-t"><h2 id="faq-t">Questions fréquentes</h2>{faq}</section>\n'
            f'<section id="voir-aussi" aria-labelledby="voir-aussi-t"><h2 id="voir-aussi-t">À lire aussi</h2><ul>{rel}</ul></section>\n'
            f'<div class="cta-box noprint"><p>Cochez votre liste, adaptez-la à votre foyer, même hors ligne.</p><a class="btn" href="./">Préparer mon kit dans l\'appli gratuite</a></div>\n</div></main>')
    return head + ld + rest_head + nav + main + "</div>\n" + TPL[foot_start:]


if __name__ == "__main__":
    for p in PAGES:
        lw = len(re.sub(r"<[^>]+>", "", p["lead"]).split())
        print(p["slug"], "title", len(p["title"]), "desc", len(p["desc"]), "lead", lw, "mots")
        f = os.path.join(SITE, p["slug"] + ".html")
        if os.path.exists(f) and "--force" not in sys.argv:
            print("  existe déjà, non réécrite"); continue
        open(f, "w", encoding="utf-8").write(build(p))
        print("  écrite")
