#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v401 : quatre guides de saison (pétards, coma éthylique, soumission chimique, accidents des fêtes). Faits lus sur les pages officielles citées en SRC."""
from gabarit_guide import guide, tb, ul, L, P, H3

DGCCRF = 'https://www.sante.fr/petards-et-feux-dartifice-quels-sont-les-risques'
STRAS = 'https://www.strasbourg.eu/-/petards-artifices-attention-aux-blessures'
CLASSES = 'https://www.haute-savoie.gouv.fr/contenu/telechargement/42692/273332/file/Classification+des+artifices+190723.pdf'
AIS = 'https://alcool-info-service.fr/sinformer-et-evaluer-sa-consommation/alcool-et-fetes/alcool-et-fete-quels-sont-les-risques'
SFR = 'https://www.sante.fr/alcool-et-fete-quels-sont-les-risques-0'
HAS = 'https://www.has-sante.fr/upload/docs/application/pdf/2023-10/fiche_6.reduire_les_risques_et_les_dommages_des_alcoolisations_ponctuelles_importantes_binge_drinkings__actions_pratiques_ap.pdf'
SPALC = 'https://www.service-public.gouv.fr/particuliers/vosdroits/F2881?lang=fr'
PIQ = 'https://www.info.gouv.fr/actualite/piqures-suspectes-que-faire'
EXP = 'https://sante.gouv.fr/experimentation-de-lutte-contre-la-soumission-chimique'
ARS = 'https://www.hauts-de-france.ars.sante.fr/soumission-chimique'
JUS = 'https://www.justice.fr/je-suis-victime/116006'
FETE = 'https://sante.gouv.fr/bons-reflexes-sante-pour-des-fetes-de-fin-dannee-en-toute-securite'
FETE2 = 'https://www.info.gouv.fr/actualite/fetes-de-fin-d-annee-les-bons-reflexes-sante-pour-celebrer-en-toute-serenite'
HUITRE = 'https://www.economie.gouv.fr/dgccrf/Publications/Vie-pratique/Fiches-pratiques/Huitres'

guide('petards-feux-artifice-accident-que-faire', rub='blessures', fil=[('tous-les-guides.html', 'Tous les guides'), ('brulure-thermique-que-faire.html', 'Brûlures')], court='Pétards et feux d’artifice', emoji='🎆', sante=True,
  T='Pétards et feux d’artifice : règles et gestes d’urgence', H='Pétards et feux d’artifice : éviter l’accident et réagir vite',
  D='Pétards et feux d’artifice : âges F1 à F4, interdictions du préfet au Nouvel An, et gestes en cas de brûlure, de doigt arraché ou de blessure à l’œil.',
  KW='pétard accident que faire, feux d’artifice interdiction nouvel an, âge pétard F1 F2 F3, brûlure pétard, doigt arraché pétard, pétard œil',
  LEAD='Ne tenez jamais un pétard allumé dans la main : chaque année, des doigts sont arrachés. Avant d’acheter ou de tirer, vérifiez l’arrêté de votre préfecture, car beaucoup d’artifices sont interdits autour du Nouvel An. En cas de blessure grave, appelez le 15, le 18 ou le 112 (114 par SMS si vous ne pouvez pas parler).',
  ORG=['DGCCRF', 'ministère de la Santé', 'préfectures'],
  DO=['Vérifiez l’arrêté de votre préfecture et de votre mairie', 'Lisez l’âge minimum, la catégorie et la distance de sécurité sur l’étiquette', 'Tenez compte du vent et éloignez-vous des herbes sèches', 'Gardez les enfants loin de la zone de tir', 'En cas de blessure à la main ou à l’œil, appelez le 15 ou le 112'],
  NO=['Ne tenez jamais un artifice allumé dans la main', 'Ne visez ni une personne, ni un animal, ni un bâtiment', 'N’achetez pas un produit sans mode d’emploi en français', 'Ne retirez pas un objet planté dans l’œil ou dans la plaie'],
  SEC=[
   ('interdits', 'Est-ce autorisé au Nouvel An ?', P('Cela dépend de votre département. Les préfets et les maires peuvent interdire la vente, le port, le transport et l’usage des artifices à certaines périodes.',
      'Exemple : dans le Bas-Rhin, les artifices F2 et F3 sont interdits du 27 novembre 2026 au 4 janvier 2027 à 8 h. L’interdiction porte sur l’achat, la vente, le transport et l’usage dans l’espace public.',
      '<strong>Comment vérifier ?</strong> Cherchez « arrêté artifices » sur le site de votre préfecture, ou appelez votre mairie.')),
   ('ages', 'À quel âge peut-on acheter un pétard ?', tb('Catégories et âge minimum', ['Catégorie', 'Danger', 'Âge minimum'], [
        ['F1', 'Très faible', '12 ans'], ['F2', 'Faible', '18 ans'], ['F3', 'Moyen', '18 ans'], ['F4', 'Élevé', '18 ans, avec un certificat de qualification']])
      + P('La catégorie est écrite sur l’emballage, qui doit aussi porter le marquage CE. La notice doit être en français. Un arrêté local peut être plus strict que ce tableau.')),
   ('tirer', 'Comment limiter les risques ?', ul(['Lisez la notice avant la nuit : distance de sécurité, usage dehors ou dedans.', 'Surveillez le vent. Il peut pousser des débris enflammés dans les herbes sèches.', 'Sur un terrain privé, prévenez la mairie et les pompiers avant de tirer un feu d’artifice.', 'Expliquez aux enfants qu’on ne ramasse pas un pétard trouvé par terre.', 'Rentrez les animaux avant les premiers tirs.'])
      + P('Un feu se déclare ? Éloignez tout le monde et appelez le 18 ou le 112.')),
   ('gestes', 'Que faire en cas de blessure ?', tb('Le bon geste selon la blessure', ['Blessure', 'Tout de suite', 'Le guide'], [
        ['Brûlure', 'Refroidissez sous l’eau courante tempérée, à faible pression', L('brulure-thermique-que-faire.html', 'Brûlure')],
        ['Doigt ou main arrachés', 'Comprimez la plaie, appelez le 15, gardez le doigt au froid sans contact avec la glace', L('amputation-accidentelle-premiers-secours.html', 'Amputation')],
        ['Œil touché', 'Ne frottez pas, ne retirez rien, appelez le 15', L('blessure-oeil-corps-etranger.html', 'Blessure à l’œil')],
        ['Saignement abondant', 'Appuyez fort sur la plaie sans relâcher', L('hemorragie-compression-garrot.html', 'Hémorragie')]])
      + P('Enlevez vite les bagues et les bracelets, avant que la main ne gonfle.', 'Une oreille siffle ou n’entend plus après une explosion ? Consultez rapidement un médecin.'))],
  FAQ=[('Peut-on tirer un feu d’artifice dans son jardin ?', 'Oui, si aucun arrêté ne l’interdit et si vous respectez la catégorie et la notice. Prévenez avant la mairie et les pompiers. Tenez compte du vent et des voisins.'),
       ('À partir de quel âge peut-on acheter des pétards ?', '12 ans pour la catégorie F1, 18 ans pour les catégories F2 et F3. La catégorie F4 est réservée aux adultes qui ont un certificat de qualification.'),
       ('Que faire si un pétard explose dans la main ?', 'Appelez le 15 ou le 112. Si la plaie saigne beaucoup, appuyez dessus. Si c’est une brûlure, refroidissez-la sous l’eau tempérée. Retirez les bagues. N’appliquez aucun produit.'),
       ('Comment savoir si les pétards sont interdits dans ma ville ?', 'Consultez le site de votre préfecture et celui de votre mairie. Les arrêtés sont souvent pris fin novembre ou en décembre, pour la période du Nouvel An.')],
  SRC=[(DGCCRF, 'DGCCRF, sur Santé.fr : Pétards et feux d’artifice, quels sont les risques ?'), (CLASSES, 'Préfecture de la Haute-Savoie : classification des artifices (PDF)'), (STRAS, 'Ville de Strasbourg : pétards et artifices, attention aux blessures (décembre 2026)'), (FETE, 'Ministère de la Santé : bons réflexes santé pour les fêtes')],
  REL=[('accidents-fetes-fin-annee-que-faire', 'Accidents des fêtes : les bons gestes'), ('brulure-thermique-que-faire', 'Brûlure : les premiers gestes'), ('amputation-accidentelle-premiers-secours', 'Doigt sectionné : que faire ?'), ('blessure-oeil-corps-etranger', 'Blessure à l’œil'), ('emeutes-violences-urbaines-couvre-feu', 'Violences urbaines : se protéger')])

guide('ivresse-coma-ethylique-que-faire', rub='medical', fil=[('tous-les-guides.html', 'Tous les guides'), ('gestes-premiers-secours-urgence.html', 'Premiers secours')], court='Coma éthylique', emoji='🍷', sante=True,
  T='Coma éthylique : signes et gestes qui sauvent', H='Coma éthylique ou ivresse grave : que faire ?',
  D='Coma éthylique : reconnaître les signes, tourner la personne sur le côté, la garder au chaud et appeler le 15 ou le 112. Les erreurs à éviter.',
  KW='coma éthylique que faire, ivresse grave signes, personne ivre inconsciente, position latérale alcool, alcool perte de connaissance, trop bu que faire',
  LEAD='Une personne a bu et ne se réveille pas ? C’est une urgence vitale : appelez le 15, le 18 ou le 112 (114 par SMS si vous ne pouvez pas parler). Si elle respire, tournez-la sur le côté pour éviter qu’elle s’étouffe. Couvrez-la et ne la laissez jamais seule.',
  ORG=['Alcool Info Service (Santé publique France)', 'Haute Autorité de santé', 'Service Public'],
  DO=['Parlez-lui et secouez doucement ses épaules : réagit-elle ?', 'Vérifiez qu’elle respire', 'Appelez le 15, le 18 ou le 112 si elle ne se réveille pas', 'Tournez-la sur le côté si elle respire', 'Couvrez-la et restez avec elle jusqu’aux secours'],
  NO=['Ne la laissez pas « dormir » seule', 'Ne la laissez pas sur le dos : elle peut s’étouffer', 'Ne lui donnez rien à boire ni à manger si elle est somnolente', 'Ne la laissez pas repartir seule ni conduire'],
  SEC=[
   ('signes', 'Quels sont les signes d’un coma éthylique ?', P('Le coma éthylique est une intoxication grave par l’alcool. Boire vite, beaucoup et l’estomac vide augmente le risque.')
      + ul(['La personne perd conscience, ou se réveille très difficilement.', 'Sa respiration est irrégulière.', 'Sa peau est froide et moite.', 'Elle n’arrive plus à bouger.'])
      + P('<strong>Un seul de ces signes suffit pour appeler les secours.</strong> Dites ce qu’elle a bu, quand, et si elle a pris autre chose.')),
   ('gestes', 'Que faire en attendant les secours ?', tb('Selon l’état de la personne', ['Son état', 'Ce que vous faites'], [
        ['Elle ne se réveille pas mais respire', 'Tournez-la sur le côté, tête basculée en arrière, bouche vers le sol. Surveillez sa respiration. Appelez le 15.'],
        ['Elle ne réagit pas et ne respire pas normalement', 'Appelez le 15, commencez le massage cardiaque et demandez un défibrillateur.'],
        ['Elle est somnolente mais répond', 'Allongez-la sur le côté, réchauffez-la, parlez-lui. Au moindre doute, appelez le 15.'],
        ['Elle a la nausée et reste consciente', 'Aérez, desserrez son col, donnez-lui de l’eau par petites gorgées. Ne l’empêchez pas de vomir.']])
      + P('Elle est tombée ou a reçu un coup sur la tête ? Laissez-la sur le dos si elle respire normalement, et suivez les consignes du 15. Si elle vomit, tournez-la sur le côté en gardant la tête, le cou et le dos alignés.',
          'Le détail des gestes : ' + L('personne-inconsciente-position-laterale-securite.html', 'personne inconsciente et position latérale de sécurité') + ', ' + L('arret-cardiaque-massage-defibrillateur.html', 'arrêt cardiaque') + '.')),
   ('froid', 'Pourquoi faut-il la garder au chaud ?', P('Une personne très alcoolisée se refroidit vite, surtout dehors en hiver. Mettez-la à l’abri, isolez-la du sol et couvrez-la. Voir ' + L('hypothermie-rechauffement-secours.html', 'hypothermie : réchauffer sans danger') + '.')),
   ('eviter', 'Comment éviter d’en arriver là ?', ul(['Mangez avant et pendant la soirée.', 'Alternez avec de l’eau et espacez les verres.', 'Ne mélangez pas l’alcool avec des drogues ou des médicaments.', 'Surveillez votre verre et restez en groupe.', 'Désignez avant la soirée un conducteur qui ne boit pas, ou dormez sur place.'])
      + P('Au volant, la limite est de 0,5 g d’alcool par litre de sang. Elle est de 0,2 g en permis probatoire. Le lendemain, faites un éthylotest avant de reprendre la route.'))],
  FAQ=[('Comment savoir si une personne ivre est en danger ?', 'Elle est en danger si elle ne se réveille pas, respire mal, a la peau froide et moite, ou n’arrive plus à bouger. Appelez tout de suite le 15 ou le 112.'),
       ('Faut-il laisser dormir quelqu’un qui a trop bu ?', 'Pas sans surveillance. Vérifiez qu’elle se réveille quand vous lui parlez. Allongez-la sur le côté, couvrez-la et restez avec elle. Si elle ne répond plus, appelez le 15.'),
       ('Faut-il empêcher une personne ivre de vomir ?', 'Non, si elle est consciente. Aidez-la à rester assise ou sur le côté. Si elle est inconsciente, tournez-la sur le côté et appelez le 15.'),
       ('Que risque un adolescent qui boit beaucoup d’un coup ?', 'Le coma éthylique. Le risque augmente s’il boit vite et sans avoir mangé. S’il ne se réveille pas, appelez le 15 sans attendre.'),
       ('Où trouver de l’aide pour un problème d’alcool ?', 'Appelez Alcool Info Service au 0 980 980 930, 7 jours sur 7. Vous pouvez aussi en parler à votre médecin.')],
  SRC=[(AIS, 'Alcool Info Service : alcool et fête, quels sont les risques ?'), (SFR, 'Santé.fr : alcool et fête, quels sont les risques ?'), (HAS, 'Haute Autorité de santé : réduire les risques des alcoolisations importantes (PDF)'), (SPALC, 'Service Public : alcool au volant')],
  REL=[('personne-inconsciente-position-laterale-securite', 'Personne inconsciente : la position latérale'), ('soumission-chimique-que-faire', 'Soumission chimique : que faire ?'), ('hypothermie-rechauffement-secours', 'Hypothermie'), ('accidents-fetes-fin-annee-que-faire', 'Accidents des fêtes'), ('numeros-urgence-france', 'Tous les numéros d’urgence')])

guide('soumission-chimique-que-faire', rub='medical', fil=[('tous-les-guides.html', 'Tous les guides'), ('violences-conjugales-familiales-urgence.html', 'Violences')], court='Soumission chimique', emoji='🥤', sante=True,
  T='Soumission chimique : que faire, délais des analyses', H='Soumission chimique ou piqûre suspecte : que faire ?',
  D='Verre drogué, piqûre, trou de mémoire : se mettre en sécurité, consulter vite, délais des analyses de sang, d’urine et de cheveux, plainte et numéros d’aide.',
  KW='soumission chimique que faire, verre drogué symptômes, GHB délai analyse urine, piqûre en soirée, CRAFS numéro, analyse soumission chimique sans plainte',
  LEAD='Vous pensez avoir été drogué ? Mettez-vous en sécurité avec une personne de confiance et appelez le 15 ou le 17 (114 par SMS si vous ne pouvez pas parler). Consultez aux urgences sans attendre : les produits disparaissent en quelques heures à quelques jours. Gardez votre verre et vos vêtements.',
  ORG=['ministère de la Santé', 'Gouvernement', 'ARS Hauts-de-France', 'ministère de la Justice'],
  DO=['Éloignez-vous de la foule avec une personne de confiance', 'Prévenez l’accueil, la sécurité ou les secours présents', 'Appelez le 15 en cas de malaise, le 17 en cas de danger', 'Notez l’heure, le lieu et ce que vous avez bu ou mangé', 'Consultez aux urgences le plus vite possible'],
  NO=['Ne restez pas seul et ne rentrez pas seul', 'Ne jetez pas le verre et ne lavez pas les vêtements', 'N’attendez pas d’être sûr pour consulter', 'Ne coupez pas et ne colorez pas vos cheveux avant l’avis du médecin'],
  SEC=[
   ('definition', 'Qu’est-ce que la soumission chimique ?', P('C’est le fait de donner à une personne, sans son accord, un produit qui modifie son comportement, sa vigilance ou sa mémoire. Le produit peut être versé dans un verre, mis dans un aliment, ou injecté.', 'Cela peut arriver en soirée, mais aussi à la maison ou au travail, avec quelqu’un que l’on connaît.')),
   ('signes', 'Quels signes doivent alerter ?', ul(['Un trou de mémoire ou un comportement inhabituel.', 'Une somnolence, des vertiges, des troubles de la vue.', 'Des palpitations ou des vomissements.', 'Des vêtements en désordre ou des traces de coups.'])
      + P('<strong>Ces signes sont trop forts pour ce que vous avez bu ?</strong> Consultez. Vous n’êtes pas responsable de ce qui s’est passé.')),
   ('delais', 'Quel délai pour les analyses ?', tb('Délais pour rechercher un produit', ['Analyse', 'Quand ?'], [['Sang et urine', 'Tout de suite, et 5 jours au plus après les faits'], ['Cheveux', 'Entre 1 mois et 6 mois après les faits']])
      + P('Le médecin choisit les analyses. Celle des cheveux n’est pas systématique : elle sert surtout quand il est trop tard pour le sang et l’urine. En attendant, ne coupez pas vos cheveux et évitez coloration, permanente et lissage.')),
   ('plainte', 'Faut-il porter plainte pour être analysé ?', P('Si vous portez plainte, au commissariat ou à la gendarmerie, les analyses sont faites dans l’enquête. Vous ne payez rien.',
      '<strong>Sans plainte</strong>, trois régions remboursent les analyses depuis le 1er janvier 2026, pour trois ans : Hauts-de-France, Île-de-France et Pays de la Loire. La Guadeloupe est annoncée ensuite. Il faut une ordonnance d’un médecin de la région. Ailleurs, le ministère de la Santé conseille de porter plainte.',
      'Vous pouvez déposer plainte plus tard, même si vous ne l’avez pas fait le premier jour.')),
   ('piqure', 'Et si c’est une piqûre ?', P('Suivez les mêmes gestes et consultez aux urgences. Le médecin vérifie aussi le risque d’infection. Un centre de dépistage (CeGIDD) peut vous recevoir dans les 48 heures. Si vous n’êtes pas vacciné contre l’hépatite B, la vaccination est conseillée dans les 7 jours.')),
   ('aide', 'Qui peut vous aider ?', tb('Numéros utiles', ['Numéro', 'Pour quoi ?'], [['15', 'Malaise, urgence médicale'], ['17', 'Danger, agression, plainte'], ['114', 'Par SMS, si vous ne pouvez pas parler'], ['01 40 05 42 70', 'CRAFS, centre spécialisé dans la soumission chimique, en semaine'], ['3919', 'Violences Femmes Info'], ['116 006', 'Aide aux victimes, 7 jours sur 7, de 9 h à 20 h']])),
   ('prevenir', 'Comment se protéger en soirée ?', ul(['Restez en groupe, avec une personne qui ne boit pas.', 'Ne quittez pas votre verre des yeux.', 'N’acceptez pas un verre d’un inconnu.', 'Ne laissez pas partir seule une personne qui va mal.']))],
  FAQ=[('Combien de temps le GHB reste-t-il dans le corps ?', 'Les produits utilisés disparaissent en quelques heures à quelques jours. Faites faire l’analyse d’urine et de sang le plus vite possible, et au plus tard 5 jours après les faits.'),
       ('Peut-on faire une analyse sans porter plainte ?', 'Oui, avec une ordonnance. Elle est remboursée dans les Hauts-de-France, en Île-de-France et dans les Pays de la Loire. Ailleurs, elle n’est pas remboursée sans plainte.'),
       ('Que faut-il garder comme preuve ?', 'Gardez le verre, les vêtements non lavés, les messages et les reçus. Notez l’heure, le lieu et les noms des personnes présentes.'),
       ('Que faire si une amie semble droguée ?', 'Ne la laissez pas seule. Mettez-la à l’abri et prévenez la sécurité. Si elle ne se réveille pas ou respire mal, appelez le 15 et tournez-la sur le côté.'),
       ('Qu’est-ce que le CRAFS ?', 'C’est le Centre de référence sur les agressions facilitées par les substances. Il conseille les victimes et leurs proches par téléphone, en semaine, au 01 40 05 42 70.')],
  SRC=[(PIQ, 'Gouvernement : piqûres suspectes, soumission chimique, que faire ? (juin 2026)'), (EXP, 'Ministère de la Santé : expérimentation de lutte contre la soumission chimique'), (ARS, 'ARS Hauts-de-France : soumission chimique'), (JUS, 'Justice.fr : être écouté au 116 006')],
  REL=[('ivresse-coma-ethylique-que-faire', 'Coma éthylique : que faire ?'), ('violences-conjugales-familiales-urgence', 'Violences : urgence et numéros'), ('personne-inconsciente-position-laterale-securite', 'Personne inconsciente'), ('numeros-urgence-france', 'Tous les numéros d’urgence')])

guide('accidents-fetes-fin-annee-que-faire', rub='maison', fil=[('tous-les-guides.html', 'Tous les guides'), ('sapin-noel-guirlandes-risque-incendie.html', 'Sapin et guirlandes')], court='Accidents des fêtes', emoji='🎄', sante=True,
  T='Accidents de Noël et du Nouvel An : les bons gestes', H='Fêtes de fin d’année : les accidents à éviter et les bons gestes',
  D='Huîtres, bouchon de champagne, pile avalée, bougies, raclette, repas : les accidents des fêtes et le bon geste pour chacun, avec les numéros d’urgence.',
  KW='accident noël que faire, coupure couteau à huîtres, bouchon de champagne œil, pile bouton jouet, étouffement repas de noël, intoxication réveillon',
  LEAD='Couteau à huîtres, bouchon de champagne, pile avalée, bougie oubliée : les fêtes ont leurs accidents. Voici le bon geste pour chacun. Pour une urgence vitale, appelez le 15, le 18 ou le 112 (114 par SMS si vous ne pouvez pas parler).',
  ORG=['ministère de la Santé', 'Gouvernement', 'DGCCRF'],
  DO=['Protégez la main qui tient l’huître avec un gant épais ou un torchon plié', 'Gardez les piles boutons, neuves ou usées, hors de portée des enfants', 'Éloignez le sapin des bougies, des radiateurs et de la cheminée', 'Gardez le frigo à 4 °C au plus', 'Désignez un conducteur qui ne boit pas'],
  NO=['Ne visez personne avec un bouchon de champagne', 'Ne posez pas de bougie allumée sur le sapin ou à côté', 'Ne chauffez pas la pièce avec la cuisinière ou un brasero', 'Ne laissez pas un aliment frais plus de 2 heures à température ambiante'],
  SEC=[
   ('gestes', 'Quel geste pour quel accident ?', tb('Les accidents des fêtes et le premier geste', ['Accident', 'Premier geste', 'Le guide'], [
        ['Main coupée par un couteau à huîtres', 'Lavez à l’eau et au savon. Si le sang coule beaucoup, appuyez.', L('plaie-desinfection-pansement-infection.html', 'Plaie')],
        ['Bouchon dans l’œil', 'Ne frottez pas et n’appuyez pas. Consultez en urgence si la vue baisse ou si la douleur dure.', L('blessure-oeil-corps-etranger.html', 'Œil')],
        ['Pile bouton avalée', 'Appelez tout de suite le 15 ou un centre antipoison. Ni boisson, ni vomissement.', L('ingestion-pile-bouton-aimant-enfant.html', 'Pile bouton')],
        ['Étouffement à table', 'La personne ne peut plus parler ni tousser : cinq claques dans le dos, puis cinq compressions.', L('etouffement-adulte-enfant.html', 'Étouffement')],
        ['Brûlure', 'Refroidissez sous l’eau courante tempérée.', L('brulure-thermique-que-faire.html', 'Brûlure')],
        ['Perte de connaissance après l’alcool', 'Sur le côté si elle respire. Appelez le 15.', L('ivresse-coma-ethylique-que-faire.html', 'Coma éthylique')],
        ['Maux de tête et nausées pour plusieurs convives', 'Pensez au monoxyde de carbone : aérez, sortez, appelez le 18 ou le 112.', L('monoxyde-de-carbone-detecteur.html', 'Monoxyde')]])),
   ('huitres', 'Huîtres : éviter la coupure et l’intoxication', ul(['Utilisez un vrai couteau à huîtres, pas un couteau de cuisine.', 'Achetez des huîtres vivantes et bien fermées. N’achetez jamais une huître qui bâille.', 'Conservez-les à plat, sans les retourner, entre 5 et 15 °C, 4 à 5 jours au plus.', 'Touchez le bord avec la pointe du couteau : si elle ne se rétracte pas, elle est morte. Jetez-la.'])
      + P('Les femmes enceintes, les jeunes enfants et les personnes dont les défenses sont affaiblies évitent les produits crus.')),
   ('enfants', 'Jouets et piles : protéger les enfants', P('Une pile bouton avalée est une urgence, même sans symptôme. Elle peut brûler gravement l’œsophage en peu de temps. Choisissez des jouets dont le compartiment à piles se ferme avec une vis.', 'Ramassez tout de suite les emballages, les petites pièces et les piles usées.')),
   ('repas', 'Repas de fête : éviter l’intoxication', ul(['Transportez les produits frais au froid.', 'Changez de planche entre la viande ou le poisson crus et les légumes.', 'Rangez les restes au froid rapidement.', 'Ne servez pas une conserve maison douteuse : le ' + L('botulisme-conserves-maison-prevention.html', 'botulisme') + ' est rare, mais grave.'])),
   ('feu', 'Bougies, sapin et chauffage', P('Éteignez les bougies et les guirlandes avant de dormir ou de sortir. Voir ' + L('sapin-noel-guirlandes-risque-incendie.html', 'sapin et guirlandes : éviter l’incendie') + '.', 'N’utilisez jamais un barbecue ou un brasero à l’intérieur, même fenêtre ouverte.')),
   ('ouvert', 'Où se soigner un jour férié ?', P('Appelez d’abord votre médecin traitant. S’il n’est pas disponible, appelez le 15 avant d’aller aux urgences. Voir ' + L('medecin-de-garde-soins-non-programmes.html', 'trouver un médecin ou une pharmacie de garde') + '.'))],
  FAQ=[('Que faire si on se coupe avec un couteau à huîtres ?', 'Lavez la plaie à l’eau et au savon, puis couvrez-la. Consultez si elle est profonde, si un doigt bouge mal ou devient insensible, ou si votre vaccin contre le tétanos n’est pas à jour.'),
       ('Que faire si on reçoit un bouchon de champagne dans l’œil ?', 'Ne frottez pas et n’appuyez pas sur l’œil. Si la vue baisse, si l’œil saigne ou si la douleur est forte, appelez le 15 ou allez aux urgences ophtalmologiques.'),
       ('Combien de temps peut-on garder des huîtres ?', '4 à 5 jours, à plat, entre 5 et 15 °C, sans les retourner. Elles doivent être vivantes quand vous les ouvrez.'),
       ('Un enfant a avalé une pile : faut-il le faire vomir ?', 'Non. Ne lui donnez rien à boire ni à manger. Appelez tout de suite le 15 ou un centre antipoison.')],
  SRC=[(FETE, 'Ministère de la Santé : bons réflexes santé pour les fêtes (décembre 2026)'), (FETE2, 'Gouvernement : fêtes de fin d’année, les bons réflexes santé'), (HUITRE, 'DGCCRF : huîtres, bien les choisir et les conserver')],
  REL=[('sapin-noel-guirlandes-risque-incendie', 'Sapin et guirlandes'), ('petards-feux-artifice-accident-que-faire', 'Pétards et feux d’artifice'), ('ivresse-coma-ethylique-que-faire', 'Coma éthylique'), ('ingestion-pile-bouton-aimant-enfant', 'Pile bouton avalée'), ('neige-verglas-deplacements-securite', 'Neige et verglas')])
