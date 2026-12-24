#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v406 : bloqué par la neige, accident de ski, frelon asiatique, couchage du bébé.
Faits lus sur les pages officielles citées en SRC de chaque guide."""
from gabarit_guide import guide, tb, ul, L, P

# ---------------------------------------------------------------- 1. voiture bloquée par la neige
SANTEFR = 'https://www.sante.fr/que-faire-en-cas-de-vigilance-meteo-neige-et-verglas'
OISE = 'https://www.oise.gouv.fr/index.php/contenu/telechargement/12251/77567/file/Circuler%20en%20hiver%20les%20r%C3%A8gles%20de%20base%20du%20bon%20usage%20de%20la%20route%20en%20p%C3%A9riode%20hivernale.pdf'
MORBIHAN = 'https://www.morbihan.gouv.fr/index.php/contenu/telechargement/16910/115961/file/2_Adapter_sa_conduite_3_.pdf'
VRAIFAUX = 'https://www.ecologie.gouv.fr/actualites/vrai-du-faux-circulation-cas-neige-verglas'
MF = 'https://vigilance.meteofrance.fr/dangers-meteorologiques-neige-verglas'

guide('bloque-voiture-neige-que-faire', rub='naturels', fil=[('tous-les-guides.html', 'Tous les guides'), ('neige-verglas-deplacements-securite.html', 'Neige et verglas')], court='Bloqué par la neige', emoji='🚗',
  T='Bloqué en voiture par la neige : que faire ?', H='Bloqué en voiture par la neige : que faire ?',
  D='Restez dans la voiture, coupez le moteur, dégagez le pot d’échappement : les bons gestes si la neige vous bloque, et ce qu’il faut avoir à bord.',
  KW='bloqué dans la neige en voiture, voiture bloquée neige que faire, coincé autoroute neige, moteur allumé neige pot d’échappement, nuit dans la voiture neige',
  LEAD='Restez dans votre voiture et attendez les secours : à pied, vous risquez de vous perdre ou d’être renversé. Coupez le moteur et allumez les feux de détresse. Avant de remettre le chauffage, vérifiez que la neige ne bouche pas le pot d’échappement. En cas de malaise ou de danger, appelez le 112.',
  ORG=['Santé.fr', 'Ministère chargé des Transports', 'Préfecture du Morbihan', 'Météo-France'],
  DO=['Restez dans la voiture, sauf si les secours vous demandent de sortir', 'Coupez le moteur et allumez les feux de détresse', 'Dégagez la neige autour du pot d’échappement avant de relancer le moteur', 'Couvrez-vous avant d’avoir froid, buvez et mangez un peu', 'Écoutez la radio : 107.7 sur l’autoroute'],
  NO=['Ne partez pas à pied dans la neige ou dans la nuit', 'Ne laissez pas tourner le moteur avec un pot d’échappement bouché', 'Ne vous arrêtez pas sur la bande d’arrêt d’urgence', 'Ne buvez pas d’alcool pour vous réchauffer'],
  SEC=[
   ('gestes', 'Que faire tout de suite ?', ul(['Arrêtez-vous avant la difficulté. N’essayez pas de forcer le passage.', 'Sur route, rangez-vous sur le bas-côté. Sur autoroute, restez sur la voie de droite et gardez libre la bande d’arrêt d’urgence.', 'Coupez le moteur et allumez les feux de détresse.', 'Mettez votre gilet jaune avant d’ouvrir la portière.', 'Prévenez un proche : où vous êtes, combien vous êtes, combien il reste de batterie.', 'Écoutez la radio et suivez les panneaux. Les secours peuvent donner une autre consigne.'], 'ol')),
   ('moteur', 'Peut-on laisser tourner le moteur pour se chauffer ?', P('Seulement par courts moments, et jamais sans vérifier le pot d’échappement. S’il est bouché par la neige, les gaz reviennent dans l’habitacle. Le monoxyde de carbone ne se voit pas et ne sent rien. Il peut tuer en peu de temps.')
      + ul(['Sortez avec votre gilet et dégagez la neige autour du pot d’échappement, moteur coupé.', 'Relancez le moteur quelques minutes, puis coupez-le.', 'Recommencez la vérification chaque fois : la neige continue de tomber.'], 'ol')
      + P('<strong>Mal de tête, nausées, vertiges ?</strong> Coupez le moteur, ouvrez les portières, sortez tout le monde et appelez le 15, le 18 ou le 112. Les signes sont décrits dans le guide ' + L('monoxyde-de-carbone-detecteur.html', 'monoxyde de carbone') + '.')),
   ('attendre', 'Comment tenir plusieurs heures ?', tb('Tenir au froid dans la voiture', ['Besoin', 'Le bon réflexe'], [
        ['Chaleur', 'Bonnet, gants, couverture. Couvrez-vous avant de trembler et bougez les bras et les jambes.'],
        ['Eau et repas', 'Buvez par petites gorgées et mangez un peu, souvent. Pas d’alcool.'],
        ['Téléphone', 'Mode économie d’énergie, écran peu lumineux. Gardez de la batterie pour les secours.'],
        ['Voiture', 'Éteignez ce qui ne sert pas. Gardez les feux de détresse si un véhicule peut arriver.'],
        ['Bébé, personne âgée ou malade', 'Vérifiez souvent ses mains, son visage et ses réponses. Prévenez les secours de sa présence.']])
      + P('Des frissons, une parole difficile ou une envie de dormir sont des signes d’' + L('hypothermie-rechauffement-secours.html', 'hypothermie') + '. Appelez le 15 ou le 112.')),
   ('sortir', 'Peut-on abandonner sa voiture ?', P('Non, sauf si les secours vous le demandent. Une voiture vide gêne le passage des chasse-neige et retarde tout le monde. Si on vous évacue, laissez votre numéro de téléphone bien visible derrière le pare-brise. Prenez vos papiers, vos médicaments et vos vêtements chauds.')),
   ('avant', 'Que mettre dans la voiture avant de partir ?', ul(['Une couverture et des vêtements chauds par personne, avec des gants.', 'De l’eau, des biscuits et une boisson chaude dans un thermos.', 'Une lampe de poche et un chargeur de téléphone.', 'Une raclette, une balayette et une petite pelle.', 'Des chaînes ou des chaussettes à neige si vous allez en montagne.', 'Les médicaments pris chaque jour, et de quoi nourrir et changer bébé.'])
      + P('Du 1er novembre au 31 mars, des équipements d’hiver sont obligatoires dans certaines communes de montagne. La liste complète est dans le guide ' + L('kit-urgence-voiture.html', 'kit d’urgence en voiture') + '.')),
   ('partir', 'Faut-il prendre la route ?', P('En vigilance orange neige-verglas, limitez vos trajets. En vigilance rouge, restez chez vous si vous le pouvez : la route risque de devenir impraticable. Regardez la carte de Météo-France et le site Bison Futé avant de partir, puis dites à un proche où vous allez.', 'Si vous roulez, réduisez votre vitesse au moins de moitié et allongez beaucoup les distances. Il est interdit de dépasser un engin de déneigement en action sur une route enneigée ou verglacée.'))],
  FAQ=[('Quel numéro appeler si on est bloqué dans la neige ?', 'Le 112 en cas de danger, de malaise ou de personne fragile à bord. Sur l’autoroute, une borne d’appel orange fonctionne aussi. Si personne n’est en danger, écoutez la radio et laissez les lignes libres pour les urgences.'),
       ('Combien de temps peut-on rester bloqué ?', 'Souvent quelques heures, parfois toute la nuit. Partez toujours avec de quoi tenir une nuit : couverture, eau, biscuits, lampe et chargeur.'),
       ('Voiture électrique bloquée : peut-on garder le chauffage ?', 'Oui, sans risque de monoxyde de carbone : elle n’a pas de pot d’échappement. Mais le chauffage vide la batterie. Chauffez par moments et surveillez la charge restante.'),
       ('Faut-il déneiger toute la voiture avant de repartir ?', 'Oui : les vitres, les feux, le toit et le capot. La neige du toit peut glisser sur le pare-brise ou tomber sur la voiture qui suit.')],
  SRC=[(SANTEFR, 'Santé.fr : vigilance neige et verglas, les bons gestes (mis à jour en 2026)'), (OISE, 'Ministère chargé des Transports, préfecture de l’Oise : circuler en hiver (PDF)'), (MORBIHAN, 'Préfecture du Morbihan : adapter sa conduite aux dangers de l’hiver (PDF)'), (VRAIFAUX, 'Ministère de la Transition écologique : circuler par temps de neige, le vrai du faux'), (MF, 'Météo-France : la neige et le verglas')],
  REL=[('neige-verglas-deplacements-securite', 'Neige et verglas : se déplacer sans danger'), ('kit-urgence-voiture', 'Kit d’urgence en voiture : la liste'), ('hypothermie-rechauffement-secours', 'Hypothermie : réchauffer une personne'), ('monoxyde-de-carbone-detecteur', 'Monoxyde de carbone : signes et détecteur'), ('vigilance-meteo-orange-rouge', 'Vigilance orange ou rouge : que faire')])

# ---------------------------------------------------------------- 2. accident de ski
MEMENTO = 'https://www.pompiers.fr/sites/default/files/publications/file/mementopreventionhiver2017_fr_v2.pdf'
INC = 'https://www.inc-conso.fr/content/vigilance-et-responsabilite-sur-les-pistes-de-ski-avec-le-ministere-des-sports-et-des-jeux'
GRENOBLE = 'https://sorties-scolaires-haute-savoie.web.ac-grenoble.fr/sites/default/files/media-d7/porter_secours_2023.pdf'
SENATSKI = 'https://www.senat.fr/questions/base/2025/qSEQ250203383.html'
CASQUE = 'https://www.assemblee-nationale.fr/dyn/17/textes/l17b2489_proposition-loi.pdf'

guide('accident-ski-piste-que-faire', rub='blessures', fil=[('tous-les-guides.html', 'Tous les guides'), ('accident-randonnee-montagne-secours.html', 'Accident en montagne')], court='Accident de ski', emoji='⛷️',
  T='Accident de ski : que faire sur la piste ?', H='Accident de ski : que faire sur la piste ?',
  D='Plantez deux skis en croix au-dessus du blessé, appelez les pisteurs ou le 112, couvrez-le. Les gestes utiles, et qui paie les secours sur piste.',
  KW='accident de ski que faire, secours piste de ski numéro, skis croisés accident, qui paie les secours au ski, collision ski responsabilité',
  LEAD='Protégez d’abord le blessé : plantez deux skis en croix plus haut sur la piste. Appelez ensuite les pisteurs-secouristes, dont le numéro est sur le plan des pistes, ou le 112. Donnez le nom de la piste et le numéro de la balise. Ne déplacez pas le blessé et couvrez-le.',
  ORG=['Ministère des Sports', 'Institut national de la consommation', 'Académie de Grenoble', 'Sénat'],
  DO=['Plantez deux skis ou deux bâtons en croix plus haut que le blessé', 'Appelez les pisteurs de la station ou le 112', 'Donnez le nom de la piste et le numéro de la balise', 'Couvrez le blessé et parlez-lui jusqu’à l’arrivée des secours', 'Restez sur place et donnez votre identité'],
  NO=['Ne déplacez pas le blessé et ne l’aidez pas à redescendre', 'N’enlevez pas son casque s’il respire', 'Ne restez pas arrêté derrière une bosse ou dans un passage étroit', 'Ne partez pas après une collision'],
  SEC=[
   ('gestes', 'Quels sont les trois gestes à faire ?', tb('Protéger, alerter, secourir', ['Dans l’ordre', 'Ce qu’il faut faire'], [
        ['1. Protéger', 'Plantez les skis ou les bâtons en croix, plus haut sur la piste. Une personne se place juste en dessous du blessé pour l’empêcher de glisser. Les autres attendent au bord.'],
        ['2. Alerter', 'Appelez les pisteurs ou le 112. Sans réseau, un bon skieur descend à la remontée la plus proche : l’agent prévient les secours par radio.'],
        ['3. Secourir', 'Ne bougez pas le blessé. Couvrez-le avec des vestes ou une ' + L('couverture-de-survie.html', 'couverture de survie') + '. Surveillez sa respiration et rassurez-le.']])),
   ('dire', 'Que dire aux secours ?', ul(['Le nom de la piste et le numéro de la balise la plus proche.', 'Le nombre de blessés, et s’il s’agit d’un enfant ou d’un adulte.', 'Ce qui s’est passé et où il a mal.', 'S’il répond, s’il respire, s’il saigne.', 'Votre numéro de téléphone. Ne raccrochez pas le premier.'])
      + P('Les balises portent le nom de la piste et un numéro, qui diminue à mesure que l’on descend. Le haut des jalons est orange du côté droit de la piste. Ces repères aident à se situer dans le brouillard.')),
   ('grave', 'Quels signes sont graves ?', tb('Réagir selon ce que vous voyez', ['Vous voyez', 'Que faire'], [
        ['Il ne répond pas mais respire', 'Dites-le tout de suite aux secours et surveillez son souffle. ' + L('personne-inconsciente-position-laterale-securite.html', 'Que faire si une personne est inconsciente ?')],
        ['Il ne respire pas', L('arret-cardiaque-massage-defibrillateur.html', 'Massage cardiaque') + ' sans attendre. Demandez un défibrillateur à la remontée.'],
        ['Choc à la tête, confusion, vomissements', 'Urgence, même s’il dit aller bien : ' + L('traumatisme-cranien-chute.html', 'traumatisme crânien') + '.'],
        ['Douleur au cou ou au dos', 'Ne le bougez surtout pas : ' + L('traumatisme-colonne-vertebrale.html', 'colonne vertébrale') + '.'],
        ['Jambe ou bras déformé', 'N’essayez pas de le remettre droit : ' + L('fracture-ouverte-fermee-immobilisation.html', 'fracture') + '.']])),
   ('collision', 'Que faire après une collision ?', P('Arrêtez-vous et portez secours, même si vous pensez n’être pas en tort. Selon le ministère des Sports, une personne sur trois prend la fuite. Donnez votre nom aux secouristes : ils peuvent avoir besoin de vous pour comprendre la chute.', 'Échangez vos noms, vos numéros et le nom de vos assurances. Notez les coordonnées des témoins. Déclarez ensuite l’accident à votre assurance, sans attendre votre retour de vacances.')),
   ('frais', 'Qui paie les secours sur piste ?', P('En France, les secours sont en principe gratuits. Il existe une exception : une commune peut demander le remboursement des secours pour le ski alpin et le ski de fond sur son domaine skiable. Le Gouvernement l’a rappelé au Sénat en juin 2025.', 'Vérifiez avant de partir si votre assurance ou votre carte bancaire couvre ces frais, hors-piste compris. Sinon, une assurance à petit prix se vend en station, souvent avec le forfait.')),
   ('prevenir', 'Comment éviter l’accident ?', ul(['Portez un casque à votre taille, et faites-en porter un aux enfants. On peut le louer avec les skis.', 'Laissez toujours la priorité au skieur situé plus bas : il ne vous voit pas.', 'Ralentissez en bas des pistes, près des débutants et des files d’attente.', 'Arrêtez-vous au bord, là où l’on vous voit de loin.', 'Hors-piste, ne partez jamais seul. Lisez le guide ' + L('avalanche-prevention-alerte-secours.html', 'avalanche') + ' avant.']))],
  FAQ=[('Quel est le numéro des secours sur les pistes ?', 'Chaque station a le sien : il est imprimé sur le plan des pistes. Enregistrez-le dans votre téléphone le premier jour. Le 112 fonctionne partout où il y a du réseau.'),
       ('Peut-on redescendre un blessé soi-même ?', 'Non. Vous risquez d’aggraver une fracture ou une blessure du dos. Les pisteurs ont une barquette et l’habitude de ces descentes.'),
       ('Le casque de ski est-il obligatoire en France ?', 'Non, aucune loi ne l’impose sur les pistes françaises. Une proposition de loi a été déposée en février 2026. Le ministère des Sports conseille de le porter à tout âge.'),
       ('Que faire si le blessé dit que tout va bien ?', 'Faites-le asseoir au bord de la piste et surveillez-le. S’il a reçu un choc à la tête, s’il a la tête qui tourne ou s’il a mal, appelez les pisteurs.')],
  SRC=[(MEMENTO, 'Ministère des Sports : mémento prévention hiver (PDF)'), (INC, 'Institut national de la consommation et ministère des Sports : responsabilité sur les pistes'), (GRENOBLE, 'Académie de Grenoble : porter secours sur un site de ski (PDF, 2023)'), (SENATSKI, 'Sénat : réponse du Gouvernement sur les frais de secours (5 juin 2025)'), (CASQUE, 'Assemblée nationale : proposition de loi sur le casque de ski (17 février 2026)')],
  REL=[('avalanche-prevention-alerte-secours', 'Avalanche : prévenir et réagir'), ('accident-randonnee-montagne-secours', 'Accident de randonnée en montagne'), ('traumatisme-cranien-chute', 'Choc à la tête : quand s’inquiéter'), ('fracture-ouverte-fermee-immobilisation', 'Fracture : les bons gestes'), ('gelures-extremites-premiers-secours', 'Gelures : que faire')], sante=True)

# ---------------------------------------------------------------- 3. frelon asiatique
ANSES = 'https://www.anses.fr/fr/content/piqures-de-guepes-frelons-abeilles-quel-bilan-depuis-2014'
ARSN = 'https://www.normandie.ars.sante.fr/media/41126/download'
SAVOIE = 'https://www.savoie.fr/web/sw_174775/maquette-mode-d-emploi-11-02-26'
DPFRELON = 'https://www.ecologie.gouv.fr/sites/default/files/documents/27.03.2026-DP-frelon.pdf'
SENATFR = 'https://www.senat.fr/rap/l18-475/l18-4752.html'

guide('frelon-asiatique-nid-piqure-que-faire', rub='blessures', fil=[('tous-les-guides.html', 'Tous les guides'), ('morsures-piqures-que-faire.html', 'Morsures et piqûres')], court='Frelon asiatique', emoji='🐝',
  T='Frelon asiatique : nid, piqûre, que faire ?', H='Frelon asiatique : que faire face à un nid ou une piqûre ?',
  D='Nid de frelons asiatiques : éloignez-vous, prévenez la mairie et appelez un professionnel. Piqûre : les signes graves et quand appeler le 15 ou le 112.',
  KW='frelon asiatique que faire, nid de frelons asiatiques, piqûre de frelon, reconnaître frelon asiatique, destruction nid frelon, signaler nid frelon',
  LEAD='Éloignez-vous du nid, à dix mètres si possible, et n’essayez pas de le détruire. Prévenez vos voisins et la mairie : un professionnel doit s’en charger. Appelez tout de suite le 15 ou le 112 après plusieurs piqûres, une piqûre dans la bouche ou une gêne pour respirer.',
  ORG=['Anses', 'ARS Normandie', 'Ministère de la Transition écologique', 'Département de la Savoie', 'Sénat'],
  DO=['Éloignez les enfants et les animaux du nid', 'Prévenez vos voisins et votre mairie', 'Confiez la destruction à un professionnel', 'Après une piqûre, lavez à l’eau et au savon et retirez vos bagues', 'Appelez le 15 ou le 112 au moindre signe grave'],
  NO=['Ne détruisez pas le nid vous-même', 'Ne taillez pas une haie et ne débroussaillez pas près d’un nid', 'N’accrochez pas de bouteille-piège au sirop', 'N’attendez pas si la gorge gonfle ou si la respiration est gênée'],
  SEC=[
   ('nid', 'Que faire si vous trouvez un nid ?', ul(['Reculez lentement. L’Anses conseille de rester à cinq mètres au moins, l’ARS Normandie à dix mètres.', 'Arrêtez les travaux à côté : tondeuse, taille-haie, débroussailleuse. Les vibrations font sortir les frelons.', 'Prenez une photo de loin et notez l’endroit exact.', 'Prévenez la maison, les voisins et la mairie. Elle vous dira comment signaler le nid dans votre département.', 'Faites appel à un professionnel pour le détruire.'], 'ol')
      + P('Vous pouvez aussi signaler le nid sur le site de l’Inventaire national du patrimoine naturel. Ces données aident à suivre l’espèce.')),
   ('reconnaitre', 'Comment reconnaître le frelon asiatique ?', tb('Frelon asiatique ou frelon européen ?', ['Partie', 'Frelon asiatique', 'Frelon européen'], [
        ['Tête', 'Noire', 'Rousse'],
        ['Thorax', 'Noir', 'Roux et noir'],
        ['Pattes', 'Bout jaune', 'Rousses'],
        ['Abdomen', 'Noir, avec une large bande orangée', 'Jaune, avec des bandes noires']])
      + P('Au printemps, le premier nid est petit et rond, à l’abri, avec l’entrée en bas. En été, le nid définitif est gros, souvent haut dans un arbre, avec l’entrée sur le côté.')),
   ('piqure', 'Que faire en cas de piqûre ?', ul(['Éloignez-vous du nid pour ne pas être piqué à nouveau.', 'Retirez bagues et bracelets avant que la peau gonfle.', 'Lavez à l’eau et au savon, puis désinfectez.', 'Surveillez la personne. Consultez si la zone gonfle encore dans les heures qui suivent, ou en cas de fièvre.', 'Vérifiez que son vaccin contre le tétanos est à jour.'], 'ol')
      + P('Une piqûre dans la bouche ou la gorge est une urgence, même sans allergie. Faites sucer un glaçon à la personne et appelez le 15.')),
   ('grave', 'Quand appeler le 15 ou le 112 ?', ul(['Plaques rouges sur le corps, visage ou langue qui gonfle.', 'Gêne pour respirer, malaise, douleur dans la poitrine.', 'Plusieurs piqûres à la fois.', 'Piqûre dans la bouche, la gorge ou venin dans les yeux.', 'Allergie connue au venin.'])
      + P('Allongez la personne, jambes surélevées. Si elle respire mal, laissez-la assise. Elle a un stylo d’adrénaline ? Utilisez-le tout de suite, puis appelez : tout est expliqué dans le guide ' + L('choc-anaphylactique-adrenaline.html', 'choc anaphylactique') + '.', 'Une seule piqûre peut suffire. C’était le cas pour près de la moitié des cas graves étudiés par l’Anses entre 2014 et 2023.')),
   ('saison', 'À quelle saison faut-il agir ?', tb('Le frelon asiatique au fil de l’année', ['Période', 'Ce qui se passe', 'Que faire'], [
        ['Mars et avril', 'Une reine seule construit un petit nid', 'Signalez-le : c’est le meilleur moment'],
        ['Mai à septembre', 'La colonie grandit', 'Signalez et faites détruire le gros nid'],
        ['Juillet et août', 'Le plus grand nombre de piqûres', 'Regardez avant de tailler une haie'],
        ['Octobre et novembre', 'La colonie décline', 'Gardez vos distances : il reste des frelons'],
        ['Décembre à février', 'La colonie est morte, les reines se cachent', 'Rien à faire']])),
   ('paie', 'Qui paie la destruction du nid ?', P('Demandez d’abord à la mairie : la règle change selon le département. Certains départements, communes et intercommunalités paient une partie de l’intervention. Une loi de mars 2025 a créé un plan national de lutte, adopté en 2026. Il aide surtout les collectivités et les associations.', 'Demandez un devis avant l’intervention. Le nid est parfois très haut, et le prix en dépend.')),
   ('pieges', 'Faut-il poser des pièges ?', P('Pas de bouteille en plastique avec du sirop. Selon l’Anses, ces pièges tuent d’autres insectes utiles et n’ont presque aucun effet sur le nid. Le plan national prévoit un piégeage de printemps, organisé, avec des pièges qui laissent sortir les autres insectes.'))],
  FAQ=[('Le frelon asiatique est-il plus dangereux qu’une guêpe ?', 'Sa piqûre n’est pas plus dangereuse que celle d’une guêpe ou d’une abeille, rappelle un rapport du Sénat. Le vrai danger est de s’approcher du nid : les frelons attaquent alors en groupe.'),
       ('Les pompiers viennent-ils détruire les nids ?', 'Pas d’office. Appelez d’abord la mairie, qui connaît la règle de votre département. En cas de danger immédiat pour des personnes, appelez le 18 ou le 112.'),
       ('Quel numéro pour un conseil après une piqûre ?', 'Le centre antipoison répond jour et nuit au 01 45 42 59 59. Si un signe grave apparaît, appelez plutôt le 15 ou le 112, ou le 114 par SMS.'),
       ('Un nid vu en hiver est-il dangereux ?', 'En plein hiver, non : la colonie n’est plus active et il n’y a rien à faire. En octobre et en novembre, gardez vos distances, car il peut rester des frelons. Ne grimpez jamais pour décrocher un nid.')],
  SRC=[(ANSES, 'Anses : piqûres de guêpes, frelons et abeilles, bilan 2014-2023 (17 juillet 2025)'), (ARSN, 'ARS Normandie : frelon asiatique, les bons réflexes (PDF)'), (SAVOIE, 'Département de la Savoie : frelon asiatique, mode d’emploi (2026)'), (DPFRELON, 'Ministère de la Transition écologique : plan national de lutte (PDF, mars 2026)'), (SENATFR, 'Sénat : l’arrivée du frelon asiatique en France')],
  REL=[('morsures-piqures-que-faire', 'Morsures et piqûres : les premiers gestes'), ('choc-anaphylactique-adrenaline', 'Choc anaphylactique et adrénaline'), ('chenilles-processionnaires-contact-que-faire', 'Chenilles processionnaires'), ('intoxication-produits-menagers-centre-antipoison', 'Joindre un centre antipoison'), ('gestes-premiers-secours-urgence', 'Les gestes de premiers secours')], sante=True)

# ---------------------------------------------------------------- 4. couchage du bébé
SPF = 'https://www.santepubliquefrance.fr/mort-inattendue-du-nourrisson/le-syndrome'
AFPA = 'https://www.sante.fr/la-chambre-le-lit-le-couchage-prevenir-la-min-mort-inattendue-du-nourrisson'
CHU = 'https://www.chu-st-etienne.fr/Reseaux/Elena/Public/Nouveau_Ne/Prevention_MIN/Je_fais_dodo_sur_le_dos.pdf'
URML = 'https://urml-normandie.org/wp-content/uploads/2025/01/A5-coucher-bebe.pdf'

guide('mort-inattendue-nourrisson-coucher-bebe', rub='enfants', fil=[('tous-les-guides.html', 'Tous les guides'), ('kit-urgence-bebe.html', 'Bébé')], court='Coucher bébé sans danger', emoji='👶',
  T='Mort subite du nourrisson : bien coucher bébé', H='Mort inattendue du nourrisson : comment bien coucher bébé ?',
  D='Sur le dos, à plat, matelas ferme, lit vide, chambre à 18-20 °C : les gestes qui protègent bébé de la mort inattendue, et que faire s’il ne réagit plus.',
  KW='mort subite du nourrisson, mort inattendue du nourrisson prévention, coucher bébé sur le dos, bébé dort sur le ventre, cododo danger, température chambre bébé',
  LEAD='Couchez toujours bébé sur le dos, à plat, dans son propre lit, sur un matelas ferme. Mettez-lui une turbulette, sans oreiller, couette, tour de lit ni peluche. Gardez la chambre entre 18 et 20 °C, sans tabac. S’il ne réagit plus ou respire mal, appelez tout de suite le 15.',
  ORG=['Santé publique France', 'Association française de pédiatrie ambulatoire', 'CHU de Saint-Étienne', 'URML Normandie'],
  DO=['Couchez bébé sur le dos, à chaque sieste et chaque nuit', 'Choisissez un matelas ferme, à la taille exacte du lit', 'Mettez-lui une turbulette à sa taille', 'Gardez son lit dans votre chambre les six premiers mois', 'Réglez la chambre entre 18 et 20 °C'],
  NO=['Ne le couchez ni sur le ventre ni sur le côté', 'Ne mettez rien d’autre dans le lit : ni oreiller, ni couette, ni peluche', 'Ne dormez pas avec lui dans le lit des parents, ni sur un canapé', 'Ne fumez pas près de lui, ni pendant la grossesse', 'Ne le secouez jamais'],
  SEC=[
   ('regles', 'Quelles sont les règles du couchage ?', tb('Le lit de bébé, jusqu’à un an', ['Quoi', 'Oui', 'Non'], [
        ['Position', 'Sur le dos, à plat', 'Ventre, côté, position inclinée'],
        ['Matelas', 'Ferme, à la taille du lit', 'Matelas mou, matelas ajouté'],
        ['Couverture', 'Turbulette à sa taille', 'Couette, drap, couverture, oreiller'],
        ['Autour de lui', 'Rien', 'Tour de lit, cale-bébé, peluche, coussin'],
        ['Lieu', 'Son lit, dans la chambre des parents', 'Lit des parents, canapé, fauteuil'],
        ['Chambre', '18 à 20 °C, air renouvelé', 'Pièce surchauffée, fumée']])),
   ('urgence', 'Bébé ne réagit plus : que faire ?', ul(['Touchez-le et parlez-lui. Ne le secouez jamais.', 'Regardez son ventre et sa poitrine pendant dix secondes au plus : respire-t-il ?', 'Appelez le 15 ou le 112, haut-parleur allumé. S’il y a quelqu’un, faites-le appeler.', 'S’il ne respire pas, commencez le ' + L('arret-cardiaque-massage-defibrillateur.html', 'massage cardiaque du nourrisson') + '. La personne au téléphone vous guide.', 'S’il respire, gardez-le contre vous et surveillez-le jusqu’à l’arrivée des secours.'], 'ol')
      + P('Un bébé tout mou, bleu ou gris, ou qui fait des pauses pour respirer, est une urgence. Appelez le 15 même s’il va mieux ensuite.')),
   ('risque', 'Pourquoi ces gestes sont-ils si importants ?', P('La mort inattendue touche un bébé de moins d’un an qui allait bien. Elle arrive presque toujours pendant le sommeil. En France, 250 à 350 bébés en meurent chaque année, dont les trois quarts avant six mois.', 'Depuis les années 1990, le couchage sur le dos a fait baisser ces décès de plus de 75 %. Santé publique France estime qu’environ la moitié des cas pourraient être évités.')),
   ('situations', 'Que faire dans ces situations ?', tb('Les questions que se posent les parents', ['Situation', 'Le bon réflexe'], [
        ['Il se retourne tout seul', 'Couchez-le toujours sur le dos. S’il se tourne ensuite, laissez-le faire, dans un lit vide.'],
        ['Il régurgite', 'Gardez-le sur le dos : un réflexe naturel protège sa respiration. Si cela lui fait mal, parlez-en au médecin.'],
        ['Il s’endort dans le siège auto', 'Le siège sert au trajet. À l’arrivée, couchez-le à plat dans son lit.'],
        ['Lit parapluie', 'Pour dépanner, avec son matelas d’origine. N’ajoutez jamais un second matelas : il peut se coincer entre les deux.'],
        ['Il fait très chaud', 'Un simple body suffit. Aérez, et suivez les conseils du guide ' + L('canicule-que-faire.html', 'canicule') + '.'],
        ['Chez la nounou ou les grands-parents', 'Donnez les mêmes règles, par écrit si besoin.']])),
   ('plate', 'Comment éviter la tête plate ?', P('Posez bébé sur le ventre quand il est réveillé, sur un tapis ferme et sous vos yeux. Changez souvent l’orientation du lit pour qu’il tourne la tête des deux côtés. N’utilisez pas de coussin « anti-tête plate » : il peut être dangereux.')),
   ('deces', 'Qui aide les parents après un décès ?', P('Une équipe médicale vient sur place. Un centre de référence de la mort inattendue du nourrisson reçoit ensuite les parents, cherche la cause et les accompagne. Demandez ses coordonnées au Samu ou à la maternité.'))],
  FAQ=[('Jusqu’à quel âge faut-il coucher bébé sur le dos ?', 'Jusqu’à un an. Quand il sait se retourner seul, couchez-le encore sur le dos et laissez-le choisir sa position dans un lit vide.'),
       ('Peut-on coucher bébé sur le côté ?', 'Non. Il peut basculer sur le ventre pendant son sommeil. Le dos est la seule position conseillée.'),
       ('La tétine protège-t-elle de la mort subite ?', 'Oui, elle a un effet protecteur quand elle est proposée au moment de l’endormissement. Ne l’attachez jamais à l’enfant pendant son sommeil : il pourrait s’étrangler.'),
       ('Faut-il acheter un moniteur ou un tapis qui surveille la respiration ?', 'Ce n’est pas conseillé d’office. Aucun appareil ne remplace le couchage sur le dos dans un lit vide. Parlez-en au médecin si bébé est né très tôt ou malade.'),
       ('Peut-on dormir avec son bébé ?', 'Pas dans le même lit : le risque est cinq fois plus élevé avant trois mois. Placez plutôt son lit à côté du vôtre.')],
  SRC=[(SPF, 'Santé publique France : la mort inattendue du nourrisson'), (AFPA, 'Santé.fr et Association française de pédiatrie ambulatoire : la chambre, le lit, le couchage'), (CHU, 'CHU de Saint-Étienne : je fais dodo sur le dos (PDF)'), (URML, 'URML Normandie : bien coucher mon bébé (PDF, 2025)')],
  REL=[('arret-cardiaque-massage-defibrillateur', 'Arrêt cardiaque : adulte, enfant, nourrisson'), ('etouffement-bebe-nourrisson', 'Bébé s’étouffe : les gestes'), ('syndrome-bebe-secoue-symptomes-prevention', 'Bébé secoué : reconnaître et prévenir'), ('bronchiolite-detresse-respiratoire-bebe', 'Bronchiolite : quand s’inquiéter'), ('kit-urgence-bebe', 'Kit d’urgence pour bébé')], sante=True)
