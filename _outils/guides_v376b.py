#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v376 (2/2) : logement, lacrymogène, identité, cryptomonnaies. Contenu original, vérifié sur les sources citées en bas de chaque guide."""
from gabarit_guide import guide, images, tb, ul, L, P, H3
TOUS = ('tous-les-guides.html', 'Tous les guides'); PF = ('proteger-son-foyer.html', 'Protéger son foyer'); RE = ('reagir-en-cas-de-crise.html', 'Réagir en cas de crise'); CY = ('cyberattaque-que-faire.html', 'Cyberattaque')
FIN = 'https://www.finistere.gouv.fr/contenu/telechargement/29383/225318/file/Bons%20r%C3%A9flexes%20contre%20cambriolage.pdf'
MOR = 'https://www.morbihan.gouv.fr/index.php/contenu/telechargement/61890/436419/file/Flyer_contre_les_cambriolages-1.pdf'
PDD = 'https://www.puy-de-dome.gouv.fr/contenu/telechargement/8508/103785/file/depliant.pdf'
BEL = 'https://news.belgium.be/fr/node/42239/pdf'
SP1 = 'https://www.service-public.gouv.fr/particuliers/vosdroits/F33658?lang=fr'
SP2 = 'https://www.service-public.gouv.fr/particuliers/vosdroits/F2251'
JLD = 'https://www.justice.fr/fiche/legitime-defense'
AN1 = 'https://questions.assemblee-nationale.fr/dyn/14/questions/QANR5L14QE32241.pdf'
AN2 = 'https://questions.assemblee-nationale.fr/dyn/14/questions/QANR5L14QE79021.pdf'
GEN = 'https://www.gendarmerie.interieur.gouv.fr/unpj/nos-publications2/l-expertise-decodee2/analyse-chimique/l-analyse-de-traces-de-gaz-lacrymogene'
OFSP = 'https://www.bag.admin.ch/dam/fr/sd-web/MjsmbmjXmrUQ/2025_Factsheet_Abwehrspray_FR.pdf'
ORDRE = 'https://www.ordre.pharmacien.fr/mediatheque/fichiers/documents-pages/le-vol-a-main-armee'
ECO = 'https://www.economie.gouv.fr/particuliers/numerique-et-cybersecurite/usurpation-didentite-comment-sen-proteger'
JUS = 'https://www.justice.fr/fiche/usurpation-identite'
BDF = 'https://www.banque-france.fr/system/files/2025-02/Flyer_usurpation_identite.pdf'
CNIL = 'https://cnil.fr/fr/comment-reagir-face-une-usurpation-didentite'
THE = 'https://www.masecurite.interieur.gouv.fr/fr/demarches-en-ligne/thesee-arnaques-internet-plainte-en-ligne'
CYB = 'https://17cyber.gouv.fr/'
ABE = 'https://www.eba.europa.eu/sites/default/files/2026-01/911f4244-9ffa-4326-9106-1f5e8d879b98/Factsheet%20on%20crypto%20fraud%20and%20scams_FR.pdf'
AMF = 'https://www.amf-france.org/fr/espace-epargnants/actualites-mises-en-garde/entree-en-application-du-reglement-europeen-mica-quelles-consequences-pour-les-detenteurs-de-cryptos'
INT = 'https://www.interieur.gouv.fr/actualites/actualites-du-ministere/criminalite-dans-domaine-des-cryptomonnaies-halte-aux-idees-recues'
INFO = '<a href="tel:0805805817">0 805 805 817</a>'; DROIT = 'Informations générales, à jour au 23 décembre 2026, sans valeur de conseil juridique.'

# 6. ------------------------------------------------------------------ cambriolage et coupure de courant
S = 'cambriolage-coupure-courant-proteger-logement'
guide(S, rub='maison', fil=[TOUS, PF], court='Cambriolage et coupure de courant', emoji='🔐',
  figure=images('Quelqu’un entre chez vous', [('porte', '1. S’abriter', 'sortir ou s’enfermer', ''), ('telephone', '2. Alerter', '17, 112 ou SMS 114', 'non'), ('chut', '3. Ne pas affronter', 'un bien se remplace', 'att'), ('police', '4. Ne rien toucher', 'avant la police', '')]),
  T='Cambriolage et coupure de courant : protéger son logement', H='Comment protéger son logement d’un cambriolage, même sans électricité ?',
  D='Sans courant, alarme et caméras peuvent s’arrêter. Les bons gestes pour protéger votre logement, et que faire si quelqu’un entre quand vous êtes là.',
  KW='cambriolage coupure de courant, protéger sa maison sans alarme, intrusion domicile que faire, sécuriser logement panne électricité',
  LEAD='Sans courant, l’alarme et les caméras peuvent s’arrêter. Restent de bonnes serrures, de la lumière, des voisins et un téléphone chargé.',
  ORG=['préfectures du Finistère, du Morbihan et du Puy-de-Dôme', 'Service public fédéral Intérieur (Belgique)', 'justice.fr'],
  DO=['Fermez à clé portes, fenêtres et volets, même pour une courte absence', 'Vérifiez la batterie de secours de l’alarme', 'Gardez une lampe et un téléphone chargé près du lit', 'Convenez d’un signal avec deux voisins', 'En cas d’intrusion : isolez-vous, puis 17, 112 ou SMS au 114'],
  NO=['Ne vous interposez pas et ne poursuivez personne', 'N’annoncez pas vos absences sur les réseaux sociaux', 'Ne laissez dehors ni clé cachée, ni échelle, ni outils', 'N’installez aucun piège : il peut blesser un proche ou un secouriste'],
  SEC=[
   ('sans-courant', 'Ce qui s’arrête sans électricité, ce qui marche encore', tb('Vos protections pendant une coupure', ['Équipement', 'Sans courant', 'À prévoir'], [
        ['Serrure, verrou, volet manuel', 'Fonctionne', 'C’est votre première protection'], ['Alarme', 'S’arrête, sauf batterie', 'Testez la batterie et notez sa durée'], ['Caméra connectée', 'S’arrête avec la box', 'Ne comptez pas dessus'],
        ['Volet roulant électrique', 'Bloqué', 'Fermez-le avant une coupure annoncée ; repérez la manivelle'], ['Éclairage extérieur', 'S’éteint', 'Lampe solaire ou à piles, avec détecteur'], ['Gâche ou portail électrique', 'Ouvert ou bloqué, selon le modèle', 'Fermez la porte à clé']])
      + P('Le détail des équipements connectés est dans <a href="logement-alarme-domotique-coupure-internet.html">alarme et domotique sans Internet</a>.')),
   ('avant', 'Les gestes qui comptent le plus', ul(['<strong>Les accès.</strong> Fermez aussi les fenêtres du sous-sol, du garage et du toit. Changez les serrures en arrivant dans un logement, ou si vos clés perdues permettent de trouver votre adresse.', '<strong>La vue.</strong> Rangez bijoux, argent et ordinateurs. Gardez des photos de vos objets de valeur et les factures.',
        '<strong>Les voisins.</strong> Échangez vos numéros et prévenez-vous de tout fait inhabituel. Certaines communes ont un dispositif de ' + L(FIN, 'participation citoyenne') + ' : demandez à la mairie.', '<strong>Les absences.</strong> Faites relever le courrier. L’opération tranquillité vacances, gratuite, permet de signaler votre départ à la police ou à la gendarmerie.', '<strong>La lumière.</strong> Une lampe à piles ou solaire suffit à montrer que quelqu’un est là. Pas de bougie sans surveillance.'])),
   ('presence', 'Quelqu’un entre alors que vous êtes là', ul(['<strong>Mettez-vous à l’abri.</strong> Sortez si la voie est libre. Sinon, rejoignez avec vos proches une pièce qui ferme.', '<strong>Alertez.</strong> Appelez le <a href="tel:17">17</a> ou le <a href="tel:112">112</a>. Si parler vous met en danger, envoyez un SMS au <a href="sms:114">114</a> avec votre adresse et ce qui se passe.',
        '<strong>Ne vous opposez pas.</strong> Les consignes officielles sont claires : ne prenez pas de risque. Laissez le passage vers la sortie.', '<strong>Observez de loin.</strong> Taille, vêtements, véhicule, plaque, direction prise.', '<strong>Ne touchez à rien</strong> avant l’arrivée de la police ou de la gendarmerie.'], 'ol')),
   ('defense', 'Se défendre : que dit la loi ?', P('La riposte n’est admise qu’en légitime défense : immédiate, nécessaire et proportionnée à l’attaque. Les conditions sont expliquées dans <a href="bombe-lacrymogene-loi-legitime-defense.html">bombe lacrymogène : ce que dit la loi</a>.')),
   ('apres', 'Après un cambriolage', P('Appelez la police ou la gendarmerie, ne rangez rien, puis faites opposition sur vos moyens de paiement et prévenez votre assurance. Les délais et les documents sont dans <a href="cambriolage-que-faire-demarches.html">que faire après un cambriolage</a>.'))],
  FAQ=[('Une alarme fonctionne-t-elle pendant une coupure de courant ?', 'Seulement si elle a une batterie de secours. Sa durée dépend du modèle : demandez-la à l’installateur. L’envoi d’alerte peut aussi être coupé si la box ou le réseau mobile s’arrête.'),
       ('Comment prévenir la police sans parler ?', 'Envoyez un SMS au 114, gratuitement, 24 h/24. Donnez l’adresse, l’étage et le nombre de personnes entrées.'),
       ('Peut-on poser un piège chez soi ?', 'Non. Un piège peut blesser un enfant, un voisin ou un pompier, et vous en seriez responsable.'),
       ('L’opération tranquillité vacances est-elle gratuite ?', 'Oui. Vous signalez vos dates d’absence à la police ou à la gendarmerie, qui passent alors près de votre logement pendant leurs patrouilles.')],
  SRC=[(FIN, 'Préfecture du Finistère – Contre les cambriolages, les bons réflexes'), (MOR, 'Préfecture du Morbihan – Contre les cambriolages'), (PDD, 'Préfecture du Puy-de-Dôme – Dépliant cambriolages'), (BEL, 'Service public fédéral Intérieur, Belgique – Prévention du vol'), (JLD, 'justice.fr – La légitime défense')],
  REL=[('cambriolage-que-faire-demarches', 'Que faire après un cambriolage ?'), ('bombe-lacrymogene-loi-legitime-defense', 'Bombe lacrymogène : ce que dit la loi'), ('logement-alarme-domotique-coupure-internet', 'Alarme et domotique sans Internet'), ('securiser-portes-fenetres-vitres-brisees', 'Sécuriser une porte ou une vitre cassée'), ('entraide-voisins-crise', 'S’organiser avec ses voisins')])

# 7. ------------------------------------------------------------------ bombe lacrymogène : la loi
S = 'bombe-lacrymogene-loi-legitime-defense'
guide(S, rub='maison', fil=[TOUS, PF], court='Bombe lacrymogène : la loi', emoji='⚖️', note=DROIT + ' En cas de doute, demandez conseil à un avocat ou à un point-justice.',
  figure=images('Ce que dit la loi', [('maison', 'Chez soi', '100 ml maximum, dès 18 ans', 'ok'), ('voiture', 'Sur soi, en voiture', 'interdit sans motif', 'non'), ('balance', 'S’en servir', 'légitime défense seulement', 'att'), ('telephone', 'D’abord', 'fuir, appeler le 17', '')]),
  T='Bombe lacrymogène : ce que dit la loi en France', H='Bombe lacrymogène : a-t-on le droit d’en avoir une et de s’en servir ?',
  D='Achat dès 18 ans, 100 ml maximum, port interdit sans motif légitime : la loi sur la bombe lacrymogène, la légitime défense et les précautions.',
  KW='bombe lacrymogène loi, bombe lacrymogène légal, bombe au poivre France, légitime défense domicile, lacrymogène voiture',
  LEAD='Un adulte peut en acheter une et la garder chez lui. Pas la porter dans la rue ou en voiture sans motif légitime.',
  ORG=['Service Public', 'justice.fr', 'Assemblée nationale', 'Gendarmerie nationale', 'Office fédéral suisse de la santé publique'],
  DO=['Vérifiez la contenance : 100 ml au maximum', 'Gardez-la chez vous, hors de portée des enfants', 'Lisez la notice et la date limite à l’avance', 'Cherchez d’abord à fuir et à appeler le 17 ou le 112', 'Après usage, sortez, aérez et prévenez la police'],
  NO=['Ne la transportez pas sans motif légitime', 'Ne l’achetez pas pour un mineur', 'Ne vous en servez pas pour menacer, vous venger ou régler une dispute', 'Évitez de l’utiliser dans une petite pièce fermée'],
  SEC=[
   ('loi', 'Acheter, garder, porter : les règles', tb('Ce qui est permis et ce qui ne l’est pas', ['Situation', 'Permis ?', 'Précision'], [
        ['L’acheter, majeur', 'Oui', 'Catégorie D, 100 ml au maximum, sans autorisation'], ['L’acheter, mineur', 'Non', 'Il faut avoir 18 ans'], ['Plus de 100 ml', 'Non, sauf autorisation', 'Catégorie B'],
        ['La garder chez soi', 'Oui', 'Hors de portée des enfants'], ['La porter ou l’avoir en voiture', 'Non, sans motif légitime', 'Craindre une agression ne suffit pas']])
      + P('Le port ou le transport sans motif légitime est puni d’un an de prison et de 15 000 € d’amende au maximum, indique ' + L(SP1, 'Service Public') + '. Si vous remettez la bombe aux forces de l’ordre lors du contrôle, une amende forfaitaire de 500 € peut s’appliquer. La loi ne donne pas de liste de motifs : les policiers, les gendarmes, puis le juge décident selon le lieu et les circonstances.')),
   ('legitime-defense', 'Quand peut-on s’en servir ?', P('Uniquement en légitime défense. Selon ' + L(JLD, 'justice.fr') + ', cinq conditions doivent être réunies en même temps :')
      + ul(['l’attaque est injustifiée ;', 'vous vous défendez, ou vous défendez quelqu’un d’autre ;', 'votre réaction est immédiate ;', 'elle est nécessaire : il n’y a pas d’autre solution ;', 'elle est proportionnée à la gravité de l’attaque.'])
      + P('La loi présume la légitime défense dans deux cas : repousser, la nuit, une personne entrée dans un lieu habité par effraction, violence ou ruse, et se défendre contre un vol ou un pillage commis avec violence. Cette ' + L(AN2, 'présomption') + ' peut être écartée par la justice.',
          'Dès que l’agresseur s’enfuit, la défense n’est plus immédiate. Ne le poursuivez pas.')),
   ('choisir', 'Gel, gaz, CS ou poivre : que regarder ?', P('Il existe deux familles, explique la ' + L(GEN, 'Gendarmerie nationale') + '. Les produits de synthèse, comme le CS, font pleurer et piquent les yeux. Les produits tirés du piment, dits « au poivre », font aussi gonfler les muqueuses.')
      + ul(['<strong>La contenance :</strong> 100 ml au maximum.', '<strong>La forme :</strong> d’après les fabricants, le gel part en jet et se disperse moins dans l’air qu’un gaz. C’est un point utile à l’intérieur.', '<strong>La date limite :</strong> après, la pression peut manquer.', '<strong>La sécurité :</strong> un bouton protégé contre un appui accidentel et une notice en français.'])
      + tb('Quelle taille pour la maison ?', ['Format', 'Pour qui ?'], [['25 ml', 'Petite, tient dans un tiroir ; peu de produit'], ['50 à 75 ml', 'Bon compromis pour un logement'], ['100 ml', 'Le maximum légal ; plus encombrante']])
      + P('Notre repère pour un logement : un gel de 50 à 100 ml, rangé en hauteur dans la chambre, hors de portée des enfants. Aucun produit n’est sûr à tous les coups, et il peut aussi vous toucher.')),
   ('dangers', 'Les dangers à connaître', ul(['<strong>Pour vous.</strong> Dans une chambre ou un couloir, le produit revient vers vous. L’' + L(OFSP, 'Office fédéral suisse de la santé publique') + ' rappelle qu’il doit s’utiliser en plein air ou dans un endroit bien ventilé.', '<strong>Asthme et bronchite.</strong> Les symptômes peuvent s’aggraver.', '<strong>Yeux.</strong> Douleur et larmes ; à forte dose, lésions possibles de la cornée.',
        '<strong>Enfants.</strong> Rangez-la en hauteur, dans un endroit fermé.', '<strong>Chaleur.</strong> C’est un aérosol sous pression : jamais près d’une flamme ni en plein soleil.'])),
   ('apres', 'Après l’avoir utilisée', ul(['Quittez la pièce et fermez la porte derrière vous.', 'Appelez le 17 ou le 112 et dites ce qui s’est passé.', 'Rincez les yeux et la peau de toute personne touchée : voir <a href="gaz-lacrymogene-yeux-que-faire.html">gaz lacrymogène dans les yeux</a>.', 'Appelez le 15 si quelqu’un respire mal.', 'Aérez longtemps avant de revenir, puis déposez plainte.'], 'ol'))],
  FAQ=[('Peut-on garder une bombe lacrymogène dans sa voiture ?', 'Non, sauf motif légitime. La voiture n’est pas votre domicile : c’est un transport.'),
       ('Quel motif est considéré comme légitime ?', 'La loi ne donne pas de liste. Tout dépend du lieu, des circonstances et du contexte. Dire que l’on craint une agression ne suffit pas en soi.'),
       ('Faut-il déclarer une bombe lacrymogène ?', 'Non, pas pour une contenance de 100 ml au maximum : l’achat et la détention sont libres pour un majeur.'),
       ('Une bombe au poivre suit-elle les mêmes règles ?', 'Oui. La loi vise les aérosols lacrymogènes ou incapacitants, quel que soit le produit actif.'),
       ('Que faire d’une bombe périmée ?', 'Ne la percez pas et ne la jetez pas au feu. Demandez à votre déchèterie si elle accepte les aérosols non vides.')],
  SRC=[(SP1, 'Service Public – Peut-on porter une arme pour se défendre ?'), (SP2, 'Service Public – Armes de catégorie D'), (JLD, 'justice.fr – La légitime défense'), (AN1, 'Assemblée nationale – Classement des aérosols lacrymogènes (question 32241)'), (AN2, 'Assemblée nationale – Présomption de légitime défense (question 79021)'), (GEN, 'Gendarmerie nationale – L’analyse de traces de gaz lacrymogène'), (OFSP, 'Office fédéral de la santé publique, Suisse – Sprays d’autodéfense (2025)')],
  REL=[('gaz-lacrymogene-yeux-que-faire', 'Gaz lacrymogène dans les yeux : que faire ?'), ('cambriolage-coupure-courant-proteger-logement', 'Protéger son logement, même sans courant'), ('numeros-urgence-france', 'Les numéros d’urgence'), ('cambriolage-que-faire-demarches', 'Que faire après un cambriolage ?')])

# 8. ------------------------------------------------------------------ lacrymogène dans les yeux
ANTIBE = 'https://www.centreantipoisons.be/tox-infos/sprays-dauto-defense/'
S = 'gaz-lacrymogene-yeux-que-faire'
guide(S, rub='blessures', fil=[TOUS, RE], court='Lacrymogène dans les yeux', emoji='👁️', sante=True,
  figure=images('Les quatre gestes', [('vent', '1. Sortir', 'à l’air libre', ''), ('oeil', '2. Ne pas frotter', 'ni les yeux, ni la peau', 'non'), ('douche', '3. Rincer', '15 minutes au moins', ''), ('ambulance', '4. Appeler le 15', 'si la personne respire mal', 'att')]),
  T='Gaz lacrymogène dans les yeux : que faire ?', H='Gaz lacrymogène ou bombe au poivre dans les yeux : que faire ?',
  D='Sortez à l’air libre, ne frottez pas, rincez longuement à l’eau froide. Les gestes après une projection de lacrymogène et les signes qui doivent alerter.',
  KW='gaz lacrymogène yeux que faire, bombe au poivre rincer, soulager lacrymogène, lacrymogène asthme',
  LEAD='La gêne passe le plus souvent en une demi-heure. Commencez par l’eau : ni lait, ni huile, ni remède maison dans les yeux.',
  ORG=['Ordre national des pharmaciens', 'Centre antipoisons belge', 'Office fédéral suisse de la santé publique', 'Gendarmerie nationale'],
  DO=['Allez à l’air libre, loin du nuage', 'Rincez les yeux au moins 15 minutes à l’eau froide', 'Rincez la peau à grande eau, sans frotter', 'Retirez les lentilles et les vêtements touchés', 'Appelez le 15 en cas de gêne pour respirer'],
  NO=['Ne frottez ni les yeux ni la peau', 'Ne mettez ni lait, ni crème, ni huile dans les yeux', 'Ne restez pas dans la pièce', 'Ne touchez pas votre visage avec des mains contaminées'],
  SEC=[
   ('gestes', 'Les bons gestes, dans l’ordre', ul(['<strong>Sortez</strong> de la pièce ou du nuage, et fermez la porte derrière vous.', '<strong>Respirez calmement.</strong> Toux et larmes sont des réactions habituelles.', '<strong>Lavez-vous les mains</strong>, puis retirez les lentilles de contact si elles viennent facilement.',
        '<strong>Rincez les yeux</strong> à l’eau froide, paupières ouvertes, pendant au moins 15 minutes. Laissez l’eau couler vers l’extérieur du visage.', '<strong>Rincez la peau</strong> à l’eau froide, sans frotter, puis laissez-la à l’air libre.', '<strong>Enlevez les vêtements touchés</strong> sans les passer sur le visage et mettez-les dans un sac plastique. Lavez aussi vos cheveux au shampooing.'], 'ol')
      + P('L’' + L(ORDRE, 'Ordre national des pharmaciens') + ' recommande l’eau froide pour les yeux et la peau. Il met en garde : un produit inadapté peut aggraver la situation. La durée de 15 minutes pour les yeux vient du ' + L(ANTIBE, 'Centre antipoisons belge') + '.')),
   ('effets', 'Quels effets, et pendant combien de temps ?', tb('Les effets habituels', ['Partie du corps', 'Ce que l’on ressent'], [['Yeux', 'Brûlure, larmes, paupières qui se ferment'], ['Peau', 'Picotements, rougeur, sensation de brûlure'], ['Nez, gorge, poumons', 'Toux, écoulement, gêne pour respirer'], ['Autres', 'Nausées, angoisse']])
      + P('D’après l’' + L(OFSP, 'Office fédéral suisse de la santé publique') + ', ces effets commencent en quelques secondes et disparaissent en général en une demi-heure. Ils durent plus longtemps si la dose est forte ou si l’on reste dans une pièce fermée.')),
   ('urgence', 'Quand appeler les secours ?', P('<strong>Appelez le 15 ou le 112 sans attendre</strong> en cas de :')
      + ul(['gêne pour respirer qui dure ou s’aggrave ;', '<a href="crise-asthme-difficulte-respiratoire.html">crise d’asthme</a> ;', 'malaise, confusion ou perte de connaissance ;', 'douleur ou oppression dans la poitrine.'])
      + P('<strong>Voyez un médecin le jour même</strong> si la vue reste trouble, si l’œil reste rouge ou douloureux après le rinçage, si des cloques apparaissent, ou si la personne touchée est un bébé, une femme enceinte ou une personne qui a une maladie des poumons. Un <a href="intoxication-produits-menagers-centre-antipoison.html">centre antipoison</a> peut aussi vous conseiller par téléphone.')),
   ('logement', 'Nettoyer la pièce', P('Le ' + L(ANTIBE, 'Centre antipoisons belge') + ' donne la marche à suivre :')
      + ul(['aérez en grand avant de commencer ;', 'lavez tout à l’eau et au savon, y compris les rideaux, les stores et les tapis ;', 'lavez les vêtements touchés, et jetez ceux qui sont très imprégnés.'])
      + P('Un nettoyage incomplet peut faire revenir l’effet dès que l’on rentre dans la pièce. Par prudence, portez des gants et jetez les aliments restés à l’air.'))],
  FAQ=[('Combien de temps dure l’effet ?', 'Une demi-heure en général. Il dure plus longtemps après une forte dose ou dans une pièce fermée.'),
       ('Le lait soulage-t-il ?', 'Préférez l’eau. Aucune des sources que nous citons ne recommande de verser du lait dans les yeux.'),
       ('Peut-on mettre une crème ou une huile sur la peau ?', 'Les conseils officiels diffèrent. L’Ordre français des pharmaciens recommande l’eau froide et met en garde contre les produits inadaptés. Le Centre antipoisons belge conseille, sur la peau seulement, un lait démaquillant ou une huile, par petites touches. Dans le doute, restez à l’eau et appelez un centre antipoison.'),
       ('Est-ce dangereux pour une personne asthmatique ?', 'Oui, les symptômes peuvent s’aggraver. Une crise peut aussi survenir plus tard, même sans gêne au début. Éloignez-la tout de suite, aidez-la à prendre son traitement habituel et appelez le 15 si elle ne va pas mieux rapidement.'),
       ('Peut-on conduire après une projection ?', 'Non, pas tant que la vue n’est pas redevenue nette et que les yeux pleurent.')],
  SRC=[(ORDRE, 'Ordre national des pharmaciens – Conseils en cas d’attaque au gaz lacrymogène'), (ANTIBE, 'Centre antipoisons, Belgique – Sprays d’autodéfense'), (OFSP, 'Office fédéral de la santé publique, Suisse – Sprays d’autodéfense (2025)'), (GEN, 'Gendarmerie nationale – L’analyse de traces de gaz lacrymogène')],
  REL=[('brulure-chimique-peau-yeux', 'Brûlure chimique de la peau ou des yeux'), ('blessure-oeil-corps-etranger', 'Blessure de l’œil et corps étranger'), ('crise-asthme-difficulte-respiratoire', 'Crise d’asthme : que faire ?'), ('bombe-lacrymogene-loi-legitime-defense', 'Bombe lacrymogène : ce que dit la loi')])

# 9. ------------------------------------------------------------------ usurpation d'identité
S = 'usurpation-identite-que-faire'
guide(S, rub='pannes', fil=[CY], court='Usurpation d’identité', emoji='🪪', note=DROIT + ' Pour être accompagné gratuitement : France Victimes, 116 006.',
  figure=images('Les quatre étapes', [('photo', '1. Garder', 'toutes les preuves', ''), ('plainte', '2. Porter plainte', 'police ou gendarmerie', 'att'), ('banque', '3. Vérifier', 'banques et Ficoba', ''), ('lettre', '4. Contester', 'par écrit', '')]),
  T='Usurpation d’identité : que faire, étape par étape', H='Usurpation d’identité : que faire si quelqu’un se sert de votre nom ?',
  D='Crédit, compte ou amende à votre nom ? Plainte, banques, Ficoba, Banque de France, papiers : les démarches dans l’ordre après une usurpation d’identité.',
  KW='usurpation d’identité que faire, crédit à mon nom, FICOBA demande, plainte usurpation identité, Banque de France usurpation',
  LEAD='Un crédit, un compte ou une amende à votre nom ? Portez plainte vite et envoyez-en une copie à chaque organisme qui vous réclame de l’argent.',
  ORG=['ministère de l’Économie', 'justice.fr', 'Banque de France', 'CNIL'],
  DO=['Portez plainte et gardez le récépissé', 'Prévenez vos banques et surveillez vos comptes', 'Demandez la liste des comptes ouverts à votre nom (Ficoba)', 'Vérifiez votre situation à la Banque de France', 'Contestez par écrit, avec une copie de la plainte'],
  NO=['Ne payez pas une dette qui n’est pas la vôtre', 'N’ignorez pas une relance ou un avis de contravention', 'Ne supprimez rien avant d’avoir fait des captures d’écran', 'N’envoyez pas vos papiers à un contact non vérifié'],
  SEC=[
   ('signes', 'Les signes qui doivent alerter', ul(['une opération bancaire que vous ne reconnaissez pas ;', 'une relance pour un crédit ou un abonnement inconnu ;', 'une contravention pour un véhicule ou un lieu qui ne vous concerne pas ;', 'une alerte de connexion inhabituelle ;', 'un profil à votre nom sur un réseau social.'])),
   ('demarches', 'Les démarches, dans l’ordre', ul(['<strong>Réunissez les preuves.</strong> Courriers, captures d’écran, adresses des pages, dates et numéros.',
        '<strong>Portez plainte</strong> au commissariat ou à la gendarmerie. En cas de piratage d’une messagerie ou d’un réseau social, la plateforme ' + L(THE, 'THESEE') + ' permet de le faire en ligne. L’usurpation d’identité est un délit, puni d’un an de prison et de 15 000 € d’amende, et de deux ans et 30 000 € quand l’auteur est le conjoint, le concubin ou le partenaire de Pacs de la victime.',
        '<strong>Prévenez vos banques.</strong> Faites opposition si vos données bancaires ont servi.', '<strong>Interrogez Ficoba</strong>, le fichier des comptes bancaires. La demande se fait en ligne dans votre espace particulier sur impots.gouv.fr (rubrique « Autres services », puis « Accéder au fichier FICOBA »), ou par courrier à votre service des impôts.',
        '<strong>Vérifiez les fichiers de la ' + L(BDF, 'Banque de France') + '.</strong> Si vous y êtes inscrit à tort, vous pouvez y déposer un dossier d’usurpation d’identité.', '<strong>Écrivez à chaque organisme</strong> qui vous met en cause : une attestation sur l’honneur et une copie de la plainte.',
        '<strong>Changez vos mots de passe</strong>, en commençant par la messagerie, et activez la double authentification.', '<strong>Faites renouveler</strong> les papiers d’identité utilisés par les escrocs.'], 'ol')),
   ('selon', 'Que faire selon la situation ?', tb('Le bon contact, le bon document', ['Situation', 'Qui contacter', 'Quoi envoyer'], [
        ['Crédit ou compte ouvert à votre nom', 'L’organisme, puis la Banque de France', 'Plainte, attestation sur l’honneur, copie de votre pièce d’identité'], ['Amende', 'Le service indiqué sur l’avis, dans le délai écrit', 'Courrier et plainte'],
        ['Faux profil', 'Le réseau social', 'Adresse du profil et captures'], ['Messagerie piratée', L(CYB, '17Cyber') + ' et THESEE', 'Messages reçus, alertes de connexion'], ['Papiers volés', 'Police ou gendarmerie, puis mairie', '<a href="documents-identite-perdus-detruits-sinistre.html">Démarches pour refaire ses papiers</a>']])),
   ('prevenir', 'Éviter que cela recommence', ul(['N’envoyez une copie de vos papiers qu’à un organisme vérifié. Écrivez dessus le nom du destinataire et la date.', 'Utilisez un mot de passe différent pour chaque compte.', 'Regardez vos relevés bancaires chaque mois.', 'Déchirez les courriers sensibles avant de les jeter.', 'Limitez ce que l’on peut lire sur vous en ligne : date de naissance, adresse, téléphone.'])),
   ('aide', 'Se faire aider gratuitement', ul(['<strong>Info Escroqueries</strong>, ministère de l’Intérieur : ' + INFO + '.', '<strong>17Cyber</strong> : un ' + L(CYB, 'diagnostic en ligne') + ', 24 h/24.', '<strong>France Victimes</strong> : <a href="tel:116006">116 006</a>.']))],
  FAQ=[('Main courante ou plainte ?', 'La plainte. Une main courante signale des faits sans demander de poursuites. Pour contester un crédit ou une amende, il vous faut une copie de plainte.'),
       ('Dois-je rembourser un crédit pris à mon nom ?', 'Contestez-le tout de suite par écrit, avec la plainte. Ne reconnaissez pas la dette et ne payez rien avant d’avoir pris conseil, par exemple auprès de France Victimes.'),
       ('Ficoba montre-t-il combien il y a sur les comptes ?', 'Non. Il indique quels comptes sont ouverts à votre nom, pas ce qu’ils contiennent.'),
       ('Peut-on se faire inscrire à titre préventif à la Banque de France ?', 'Non, elle précise qu’elle ne peut pas le faire. Surveillez vos comptes et refaites la demande Ficoba quelques mois plus tard.')],
  SRC=[(ECO, 'Ministère de l’Économie – Usurpation d’identité : comment s’en protéger ?'), (JUS, 'justice.fr – Usurpation d’identité'), (BDF, 'Banque de France – Agir face à l’usurpation d’identité'), (CNIL, 'CNIL – Comment réagir face à une usurpation d’identité ?')],
  REL=[('fuite-donnees-personnelles-que-faire', 'Vos données ont fuité : que faire ?'), ('hameconnage-sms-mail-que-faire', 'Hameçonnage : que faire si vous avez cliqué ?'), ('faux-conseiller-bancaire-que-faire', 'Faux conseiller bancaire'), ('documents-identite-perdus-detruits-sinistre', 'Refaire ses papiers d’identité'), ('se-proteger-cyberattaques-avant-crise', 'Protéger ses comptes avant une attaque')])

# 10. ----------------------------------------------------------------- cryptomonnaies
S = 'cryptomonnaies-vol-arnaques-protection'
guide(S, rub='pannes', fil=[CY], court='Cryptomonnaies', emoji='🪙', note='Ce guide ne conseille ni d’acheter ni de vendre des cryptomonnaies. ' + DROIT,
  figure=images('Quatre réflexes', [('cle', 'Phrase secrète', 'à personne, jamais', 'non'), ('loupe', 'Plateforme', 'sur la liste blanche de l’AMF', 'ok'), ('lettre', 'Adresse d’envoi', 'relue en entier', 'ok'), ('chut', 'Discrétion', 'en ligne et en famille', 'att')]),
  T='Cryptomonnaies : éviter le vol, l’arnaque et l’agression', H='Cryptomonnaies : comment se protéger du vol, des arnaques et des agressions ?',
  D='Phrase de récupération secrète, plateforme autorisée, discrétion : protéger ses cryptomonnaies et ses proches, et que faire après un vol.',
  KW='cryptomonnaie arnaque que faire, phrase de récupération sécurité, plateforme crypto autorisée AMF, vol de cryptomonnaies, enlèvement crypto',
  LEAD='Gardez votre phrase de récupération secrète, vérifiez la plateforme et restez discret. Menacé ? La vie d’abord, puis le 17.',
  ORG=['Autorité des marchés financiers', 'autorités européennes de surveillance (ABE, AEMF, AEAPP)', 'ministère de l’Intérieur'],
  DO=['Gardez la phrase de récupération hors ligne, en lieu sûr', 'Vérifiez la plateforme sur la liste blanche de l’AMF', 'Utilisez un mot de passe unique et la double authentification', 'Relisez l’adresse entière avant chaque envoi', 'Restez discret, en ligne comme en famille'],
  NO=['Ne donnez jamais vos clés privées ni votre phrase de récupération', 'Ne la photographiez pas et ne la stockez pas en ligne', 'Ne croyez pas à un gain rapide et garanti', 'Ne payez pas un « service de récupération » après un vol'],
  SEC=[
   ('phrase', 'La phrase de récupération : la clé du coffre', P('C’est une suite de mots qui permet de rouvrir votre portefeuille sur un autre appareil. Celui qui la connaît prend tout, sans mot de passe. Aucune entreprise sérieuse ne vous la demandera, rappellent les ' + L(ABE, 'autorités européennes') + '.')
      + ul(['Écrivez-la sur papier, sans photo ni copie en ligne.', 'Rangez-la dans un endroit fermé, à l’abri du feu et de l’eau.', 'Ne la gardez pas au même endroit que l’appareil qui signe vos transactions.', 'Prévoyez qui pourra la retrouver s’il vous arrive quelque chose.'])),
   ('plateforme', 'Vérifier sa plateforme en deux minutes', P('Depuis le 1er juillet 2026, seuls les prestataires autorisés, appelés PSCA, peuvent proposer des services sur cryptomonnaies en France, indique l’' + L(AMF, 'Autorité des marchés financiers') + '.')
      + ul(['Cherchez le nom exact sur la liste blanche des PSCA, sur le site de l’AMF.', 'Vérifiez qu’il n’est pas sur ses listes noires.', 'Tapez vous-même l’adresse du site : ne passez ni par une publicité, ni par un lien reçu.'], 'ol')),
   ('arnaques', 'Les arnaques les plus courantes', tb('Reconnaître le piège', ['Arnaque', 'Comment elle marche', 'Le bon réflexe'], [
        ['Faux service client', 'On vous contacte et on demande votre phrase ou un code', 'Raccrochez, passez par le site officiel'], ['Argent doublé', 'Une vedette promet de rendre deux fois votre envoi', 'N’envoyez rien'],
        ['Rencontre en ligne', 'Une relation s’installe, puis vient un « bon placement »', 'Parlez-en à un proche avant tout envoi'], ['Adresse jumelle', 'Une adresse presque identique apparaît dans votre historique', 'Comparez tous les caractères'],
        ['Jeton miracle', 'Le cours grimpe, puis le créateur disparaît', 'Méfiez-vous de l’urgence'], ['Fausse aide', 'Après un vol, on vous promet de tout retrouver contre des frais', 'Refusez : c’est une seconde arnaque']])),
   ('discretion', 'Protéger sa famille : la discrétion', P('Le ' + L(INT, 'ministère de l’Intérieur') + ' signale des violences et des enlèvements qui visent surtout des professionnels du secteur et leurs proches. La discrétion réduit le risque.')
      + ul(['Ne publiez ni montant, ni capture d’écran, ni photo de matériel.', 'Ne parlez pas de vos avoirs à un inconnu, même sympathique.', 'Après une fuite de données d’une plateforme, considérez que votre adresse est connue.', 'Dites à vos proches de ne pas ouvrir à une livraison non attendue.', 'Si vous vous sentez visé, demandez conseil à votre commissariat ou à votre brigade.'])),
   ('agression', 'En cas de menace ou d’agression', ul(['Ne résistez pas. Votre vie et celle de vos proches passent avant tout.', 'Appelez le <a href="tel:17">17</a> ou le <a href="tel:112">112</a> dès que c’est possible, ou le <a href="sms:114">114</a> par SMS.', 'Notez ou retenez ce que vous pouvez : voix, véhicule, adresse d’envoi exigée.', 'Prévenez la plateforme ensuite : elle peut parfois bloquer un compte.'], 'ol')),
   ('vol', 'Vos cryptomonnaies ont disparu : que faire ?', ul(['Arrêtez tout envoi et tout échange avec l’escroc.', 'Déplacez ce qui reste vers un nouveau portefeuille.', 'Changez tous vos mots de passe, à commencer par celui de la messagerie.', 'Retirez les autorisations données à des applications suspectes.', 'Prévenez la plateforme par ses canaux officiels.',
        'Portez plainte avec les adresses, les identifiants de transaction et les captures. ' + L(CYB, '17Cyber') + ' vous oriente 24 h/24.', 'Signalez l’arnaque à l’AMF.'], 'ol'))],
  FAQ=[('Peut-on annuler une transaction ?', 'En général, non. Prévenez vite la plateforme : elle peut parfois bloquer le compte ou l’adresse de l’escroc.'),
       ('Les cryptomonnaies sont-elles anonymes ?', 'Non. Les transactions sont inscrites dans un registre consultable, et les enquêteurs peuvent remonter jusqu’à une personne.'),
       ('Comment savoir si une plateforme est autorisée ?', 'Cherchez son nom exact sur la liste blanche des prestataires autorisés (PSCA) publiée par l’AMF. Une publicité ou un sigle affiché sur le site ne prouve rien.'),
       ('Où garder sa phrase de récupération ?', 'Sur papier, dans un endroit fermé, loin du téléphone et de l’ordinateur. Jamais dans une photo, un mail ou un service en ligne.')],
  SRC=[(AMF, 'Autorité des marchés financiers – Règlement MiCA : quelles conséquences pour les détenteurs de cryptos ?'), (ABE, 'ABE, AEMF et AEAPP – Fraudes et escroqueries liées aux crypto-actifs (fiche)'), (INT, 'Ministère de l’Intérieur – Cryptomonnaies : halte aux idées reçues')],
  REL=[('usurpation-identite-que-faire', 'Usurpation d’identité : que faire ?'), ('hameconnage-sms-mail-que-faire', 'Hameçonnage : que faire si vous avez cliqué ?'), ('fuite-donnees-personnelles-que-faire', 'Vos données ont fuité : que faire ?'), ('se-proteger-cyberattaques-avant-crise', 'Protéger ses comptes avant une attaque'), ('cambriolage-coupure-courant-proteger-logement', 'Quelqu’un entre chez vous : que faire ?')])
