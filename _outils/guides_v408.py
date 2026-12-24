#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v408 : voiture dans l'eau, porte claquée, téléphone volé, mobilisation générale.
Faits lus sur les pages officielles citées en SRC de chaque guide."""
from gabarit_guide import guide, tb, ul, L, P

# ---------------------------------------------------------------- 1. voiture dans l'eau
BEATT = 'https://www.bea-tt.developpement-durable.gouv.fr/IMG/pdf/beatt_etude-immersion_rapport_final.pdf'
DREAL = 'https://www.dre.paca.developpement-durable.gouv.fr/IMG/pdf/flyer_inondation_voiture.pdf'
TCS = 'https://www.tcs.ch/assets/docs/presse/2025/20250708-communiqu-de-presse-voiture-dans-l-eau.pdf'

guide('voiture-dans-eau-comment-sortir', rub='naturels', fil=[('tous-les-guides.html', 'Tous les guides'), ('inondation-que-faire.html', 'Inondation')], court='Voiture dans l’eau', emoji='🚙',
  T='Voiture dans l’eau : comment en sortir ?', H='Voiture tombée dans l’eau : comment en sortir ?',
  D='Ceinture, vitre, enfants, sortie : il reste environ une minute pour agir. Les gestes, dans l’ordre, pour sortir d’une voiture tombée dans l’eau.',
  KW='voiture dans l’eau comment sortir, voiture immergée, voiture emportée par l’eau, casser vitre voiture sous l’eau, voiture inondation que faire',
  LEAD='Sortez par une vitre, pas par la portière, et faites vite : vous avez environ une minute. Détachez votre ceinture et ouvrez une vitre latérale. Si elle est bloquée, cassez-la dans un angle. Faites sortir les enfants d’abord, puis sortez. Une fois à l’abri, appelez le 112.',
  ORG=['Bureau d’enquêtes sur les accidents de transport terrestre', 'Ministère de la Transition écologique', 'Touring Club Suisse'],
  DO=['Détachez les ceintures tout de suite', 'Ouvrez une vitre latérale avant que l’eau l’atteigne', 'Si elle est bloquée, cassez-la en frappant dans un angle', 'Faites sortir les enfants en premier', 'Mettez-vous à l’abri, puis appelez le 112'],
  NO=['N’ouvrez pas la portière si la voiture flotte : elle coulerait aussitôt', 'N’attendez pas que l’habitacle soit rempli d’eau', 'N’essayez pas de casser le pare-brise : il est trop solide', 'Ne retournez pas chercher vos affaires', 'Ne roulez jamais sur une route inondée'],
  SEC=[
   ('gestes', 'Dans quel ordre agir ?', ul(['Déverrouillez les portières et allumez les feux de détresse : on vous verra mieux.', 'Détachez votre ceinture. Si elle est bloquée, coupez-la.', 'Ouvrez le toit ouvrant ou une vitre latérale.', 'Détachez les enfants.', 'Faites-les sortir en premier. Puis passez la tête, asseyez-vous sur le bord de la portière et hissez-vous dehors.'], 'ol')
      + P('Cet ordre est celui conseillé par le bureau d’enquêtes sur les accidents de transport terrestre, dans son étude d’octobre 2025.')),
   ('vitre', 'La vitre ne s’ouvre pas : que faire ?', P('Frappez fort dans un coin de la vitre, jamais au milieu. Le mieux est un marteau brise-vitre ou un poinçon à ressort. À défaut, prenez un tournevis ou un objet dur et pointu. Les clés et la boucle de la ceinture ne suffisent pas.', 'S’il y a du courant, choisissez la vitre du côté opposé à celui où l’eau pousse. Protégez votre visage : l’eau entre d’un coup avec les morceaux de verre.')),
   ('porte', 'Pourquoi ne pas ouvrir la portière ?', P('Tant que la voiture flotte, une portière ouverte laisse entrer l’eau d’un coup, et la voiture coule. Ensuite, la pression de l’eau la bloque. Dans un essai du Touring Club Suisse, elle ne s’est ouverte qu’après quatre minutes et demie. La tête du passager était sous l’eau depuis plus d’une minute et demie.')),
   ('situations', 'Que faire selon la situation ?', tb('Le bon geste, cas par cas', ['Situation', 'Le bon réflexe'], [
        ['L’eau monte autour de la voiture arrêtée', 'Si la voiture est stable, sortez tout de suite et allez vers un endroit haut.'],
        ['La portière est déjà bloquée', 'Passez par la vitre et montez sur le toit. Restez-y et appelez le 112.'],
        ['La voiture flotte ou tombe à l’eau', 'Ceinture, vitre, enfants, sortie. N’ouvrez pas la portière.'],
        ['La voiture est à l’envers', 'Protégez votre tête, poussez avec les pieds sur le tableau de bord, puis détachez-vous.'],
        ['La voiture est sous l’eau', 'Cassez une vitre latérale. La portière ne s’ouvre que lorsque l’habitacle est plein.'],
        ['Le courant vous emporte', 'Mettez-vous sur le dos, les pieds en avant, puis gagnez la berge avec les bras.']])),
   ('temps', 'Combien de temps a-t-on ?', P('Très peu. Dans des essais cités par l’étude française, l’eau a atteint le bas des vitres en 63 secondes. La voiture était sous l’eau 87 secondes plus tard. Si elle tombe sur le toit avec une vitre ouverte, tout peut se jouer en moins de 30 secondes.', '<strong>N’appelez pas les secours avant de sortir : ils ne peuvent pas arriver à temps.</strong>')),
   ('avant', 'Comment éviter le piège ?', ul(['Ne traversez jamais une route, un gué ou un passage souterrain inondé. Moins de 30 centimètres d’eau suffisent pour emporter une voiture.', 'N’allez pas chercher votre voiture dans un ' + L('parking-souterrain-inondation.html', 'parking souterrain') + ' quand l’eau monte.', 'Gardez un marteau brise-vitre avec coupe-ceinture à portée de main du conducteur, pas dans le coffre.', 'Avant de partir, regardez la ' + L('vigilance-meteo-orange-rouge.html', 'vigilance météo') + ' et la carte Vigicrues.'])),
   ('apres', 'Vous êtes sorti : et maintenant ?', P('Éloignez-vous de l’eau et comptez-vous. Appelez le 112 et dites s’il reste quelqu’un dans la voiture. N’y retournez pas. Enlevez les vêtements mouillés et couvrez-vous : l’eau froide provoque vite une ' + L('hypothermie-rechauffement-secours.html', 'hypothermie') + '. Si quelqu’un a avalé de l’eau ou tousse, il doit voir un médecin, même s’il se sent mieux.'))],
  FAQ=[('Les vitres électriques marchent-elles dans l’eau ?', 'Souvent encore au début. Appuyez tout de suite sur le bouton, sans attendre. Si rien ne bouge, cassez la vitre.'),
       ('Faut-il attendre que la voiture soit pleine pour ouvrir la portière ?', 'Non, surtout pas. C’est une idée fausse et dangereuse. Attendre ne facilite rien et vous fait perdre le temps qui permet de sortir par la vitre.'),
       ('Avec quoi casser une vitre de voiture ?', 'Avec un marteau de secours ou un poinçon à ressort, en frappant dans un angle. Ces outils coûtent peu. Fixez-les près du siège du conducteur.'),
       ('Combien de personnes meurent ainsi chaque année ?', 'Environ 43 par an en France entre 2018 et 2021, selon le bureau d’enquêtes. Plus de quatre accidents de ce type sur dix sont mortels.')],
  SRC=[(BEATT, 'Bureau d’enquêtes sur les accidents de transport terrestre : véhicules immergés, étude (PDF, octobre 2025)'), (DREAL, 'Ministère de la Transition écologique : inondations, dans l’eau la voiture est un piège (PDF)'), (TCS, 'Touring Club Suisse : que faire si la voiture finit dans l’eau ? (PDF, juillet 2025)')],
  REL=[('inondation-que-faire', 'Inondation : que faire'), ('parking-souterrain-inondation', 'Parking souterrain et inondation'), ('kit-urgence-voiture', 'Kit d’urgence en voiture'), ('noyade-prevention-premiers-secours', 'Noyade : les premiers secours'), ('hypothermie-rechauffement-secours', 'Hypothermie : réchauffer une personne')], sante=True)

# ---------------------------------------------------------------- 2. porte claquée
INCDEP = 'https://www.inc-conso.fr/content/depannage-domicile-faites-vous-depanner-pas-arnaquer'
DGCCRF = 'https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/depannage-domicile'
DREETS = 'https://paca.dreets.gouv.fr/Depannage-a-domicile-evitez-les-arnaques'

guide('porte-claquee-cle-perdue-que-faire', rub='maison', fil=[('tous-les-guides.html', 'Tous les guides'), ('arnaques-depannage-apres-sinistre.html', 'Arnaques au dépannage')], court='Porte claquée', emoji='🔑',
  T='Porte claquée : que faire sans se faire arnaquer ?', H='Porte claquée ou clé perdue : que faire sans se faire arnaquer ?',
  D='Porte claquée ? Cherchez un double, évitez les prospectus, exigez un devis écrit. Les conseils de la Répression des fraudes contre l’arnaque au serrurier.',
  KW='porte claquée que faire, serrurier arnaque, clé perdue, porte claquée la nuit, serrurier prix devis, clé cassée dans la serrure',
  LEAD='Ne vous précipitez pas : cherchez d’abord un double chez un proche, le gardien ou le propriétaire. N’appelez pas les numéros des prospectus. Exigez un devis écrit avant tout travail. La nuit, une chambre d’hôtel coûte parfois moins cher qu’un dépannage. En cas de danger à l’intérieur, appelez le 18 ou le 112.',
  ORG=['Répression des fraudes (DGCCRF)', 'Institut national de la consommation', 'DREETS Provence-Alpes-Côte d’Azur'],
  DO=['Cherchez un double des clés avant tout', 'Demandez à votre assurance si elle envoie un serrurier', 'Demandez le prix au téléphone, puis un devis écrit', 'Limitez les travaux à l’ouverture de la porte', 'Gardez les pièces remplacées et la facture'],
  NO=['N’appelez pas un numéro trouvé sur un prospectus dans l’immeuble', 'Ne laissez pas commencer les travaux sans devis signé', 'Ne croyez pas celui qui dit « votre assurance paiera »', 'N’escaladez pas la façade ou un balcon'],
  SEC=[
   ('danger', 'Y a-t-il un danger à l’intérieur ?', P('Un enfant seul, une personne malade, une casserole sur le feu ou un fer allumé ? Appelez tout de suite le 18 ou le 112. Les pompiers viennent alors ouvrir. Sans danger, ce n’est pas leur mission : ils peuvent refuser ou faire payer le déplacement.')),
   ('avant', 'Que faire avant d’appeler un serrurier ?', ul(['Demandez le double à un proche, au gardien, à un voisin, au propriétaire ou à l’agence.', 'Vérifiez votre contrat d’assurance habitation ou d’assistance : le serrurier est parfois prévu. Appelez le numéro du contrat.', 'S’il est tard et sans danger, dormez chez un proche ou à l’hôtel. Le tarif de nuit est bien plus élevé.', 'Restez sur place avec vos papiers : le serrurier peut vous demander de prouver que vous habitez là.'])),
   ('choisir', 'Comment choisir un serrurier ?', P('Prenez un professionnel conseillé par un proche, un voisin ou une fédération du métier. Méfiez-vous des affichettes au format « numéros utiles », qui imitent des documents officiels. Méfiez-vous aussi des publicités qui promettent d’arriver en quelques minutes.', 'Au téléphone, demandez le prix du déplacement, de l’ouverture et la majoration de nuit. Pas de réponse claire ? Appelez quelqu’un d’autre.')),
   ('devis', 'Que doit contenir le devis ?', P('Un écrit est obligatoire avant tout dépannage à domicile, dès le premier euro et même en urgence.')
      + tb('Lire le devis avant de signer', ['Regardez', 'Pourquoi'], [
        ['Le détail de chaque travail', 'Pour refuser ce qui n’est pas urgent'],
        ['Le tarif horaire et le temps prévu', 'Pour comparer'],
        ['Les frais de déplacement', 'Ils s’ajoutent souvent à la fin'],
        ['Le total, taxes comprises', 'Vous ne devez rien de plus']])
      + P('Le prix vous paraît énorme ? Vous avez le droit de dire non et d’appeler un autre professionnel.')),
   ('pendant', 'Que surveiller pendant les travaux ?', P('Une porte simplement claquée n’oblige pas toujours à changer la serrure. Si l’artisan veut la percer, demandez pourquoi et combien cela coûtera. Faites-le écrire sur le devis. Gardez les pièces remplacées : elles servent de preuve en cas de litige.', 'Au-delà de 25 euros, une facture détaillée est obligatoire. Lisez-la avant de payer.')),
   ('arnaque', 'Vous pensez avoir été arnaqué ?', ul(['Gardez le devis, la facture, les pièces et des photos.', 'Écrivez à l’entreprise pour contester, en recommandé.', 'Signalez-la sur SignalConso, le site de la Répression des fraudes.', 'Si l’on vous menace ou si l’on refuse de partir, appelez le 17.', 'Pour connaître tous les recours, lisez le guide ' + L('arnaques-depannage-apres-sinistre.html', 'arnaques au dépannage') + '.'])),
   ('prevenir', 'Comment ne plus être pris au dépourvu ?', ul(['Confiez un double à une personne de confiance qui habite près de chez vous.', 'Notez à l’avance le numéro d’un serrurier, d’un plombier et d’un électricien sûrs.', 'Ne mettez jamais votre adresse sur le trousseau.', 'Clés volées avec vos papiers ? Faites changer le cylindre et déclarez le vol à l’assurance dans les deux jours ouvrés.']))],
  FAQ=[('Combien coûte un serrurier pour une porte claquée ?', 'Il n’existe pas de prix officiel. Le tarif dépend de l’heure, du déplacement et de la serrure. Demandez deux prix par téléphone et refusez tout travail sans devis écrit.'),
       ('Les pompiers ouvrent-ils une porte claquée ?', 'Oui s’il y a un danger, par exemple un enfant seul ou un début d’incendie. Sinon, ce n’est pas leur mission. Ils peuvent refuser ou facturer l’intervention.'),
       ('Locataire : qui paie le serrurier ?', 'Le locataire paie s’il a perdu ou cassé ses clés. Si la serrure est usée, prévenez le propriétaire par écrit : c’est en général à lui de la remplacer.'),
       ('Peut-on annuler un devis signé dans l’urgence ?', 'Pas pour la réparation urgente que vous avez demandée. Pour les travaux ajoutés en plus, vous avez en principe 14 jours pour changer d’avis.')],
  SRC=[(INCDEP, 'Institut national de la consommation : les 10 conseils de la DGCCRF pour un dépannage'), (DGCCRF, 'Répression des fraudes (DGCCRF) : le dépannage à domicile'), (DREETS, 'DREETS Provence-Alpes-Côte d’Azur : dépannage à domicile, évitez les arnaques (octobre 2025)')],
  REL=[('arnaques-depannage-apres-sinistre', 'Arnaques au dépannage : vos recours'), ('cambriolage-que-faire-demarches', 'Cambriolage : les démarches'), ('bloque-ascenseur-que-faire', 'Bloqué dans un ascenseur'), ('fuite-eau-importante-logement', 'Grosse fuite d’eau : que faire'), ('disjoncteur-saute-panne-electrique', 'Le disjoncteur saute')])

# ---------------------------------------------------------------- 3. téléphone volé ou perdu
SPVOL = 'https://www.service-public.gouv.fr/particuliers/vosdroits/F34123'
SPPERTE = 'https://www.service-public.gouv.fr/particuliers/vosdroits/F19066'
ARCEP = 'https://www.arcep.fr/mes-demarches-et-services/consommateurs/fiches-pratiques/que-faire-en-cas-de-vol-de-mon-telephone-mobile.html'
JUSTICE = 'https://www.justice.fr/fiche/perte-telephone-portable'

guide('telephone-vole-perdu-que-faire', rub='technologiques', fil=[('tous-les-guides.html', 'Tous les guides'), ('cyberattaque-particulier-premiers-reflexes.html', 'Cybersécurité')], court='Téléphone volé ou perdu', emoji='📵',
  T='Téléphone volé ou perdu : que faire ?', H='Téléphone volé ou perdu : que faire tout de suite ?',
  D='Verrouillez le téléphone à distance, bloquez la ligne, prévenez la banque, portez plainte avec le numéro IMEI : les gestes dans l’ordre et les délais.',
  KW='téléphone volé que faire, téléphone perdu, bloquer ligne téléphone volé, numéro IMEI, porter plainte vol téléphone, localiser téléphone volé',
  LEAD='Verrouillez d’abord le téléphone à distance, puis faites bloquer la ligne par votre opérateur. Prévenez votre banque et changez vos mots de passe, en commençant par la messagerie. En cas de vol, portez plainte avec le numéro IMEI : l’appareil sera bloqué. N’allez jamais récupérer seul un téléphone volé.',
  ORG=['Service Public', 'Arcep', 'Justice.fr'],
  DO=['Verrouillez l’appareil à distance depuis un autre écran', 'Faites suspendre la ligne par l’opérateur', 'Demandez à la banque de bloquer le paiement par téléphone', 'Changez les mots de passe : messagerie, banque, réseaux sociaux', 'En cas de vol, portez plainte avec le numéro IMEI'],
  NO=['N’allez pas à l’adresse affichée par la localisation', 'Ne donnez jamais votre code à quelqu’un qui dit l’avoir retrouvé', 'N’attendez pas le lendemain pour appeler l’opérateur', 'N’appelez pas un numéro de banque trouvé au hasard sur internet'],
  SEC=[
   ('gestes', 'Que faire dans la première heure ?', ul(['Appelez votre numéro : quelqu’un l’a peut-être trouvé.', 'Localisez et verrouillez l’appareil depuis un ordinateur ou le téléphone d’un proche.', 'Faites suspendre la ligne : la carte SIM ne marchera plus.', 'Appelez la banque pour bloquer le paiement par téléphone.', 'Changez vos mots de passe, en commençant par la messagerie : elle ouvre tous les autres comptes.', 'Si c’est un vol, portez plainte.'], 'ol')),
   ('localiser', 'Comment le localiser et le verrouiller ?', P('Utilisez « Localiser mon iPhone » ou « Localiser mon appareil » sur Android, avec votre compte habituel. Vous pouvez faire sonner l’appareil, le verrouiller, afficher un message ou tout effacer. Cela ne marche que si la localisation était activée avant.', '<strong>Vous voyez où il se trouve ? N’y allez pas.</strong> Donnez l’information à la police ou à la gendarmerie.')),
   ('operateur', 'Comment bloquer la ligne et l’appareil ?', tb('Deux blocages différents', ['Blocage', 'Qui le demande', 'Effet'], [
        ['La ligne (carte SIM)', 'Vous, auprès de l’opérateur, en ligne ou par téléphone', 'Plus d’appels ni de SMS à vos frais'],
        ['L’appareil (numéro IMEI)', 'La police ou la gendarmerie, après votre plainte', 'Le téléphone ne marche plus, même avec une autre carte SIM, sous quatre jours']])
      + P('Les appels passés par le voleur avant votre déclaration vous sont facturés. Appelez donc l’opérateur sans attendre.')),
   ('imei', 'Où trouver le numéro IMEI ?', P('C’est un numéro de 15 chiffres, propre à chaque téléphone. Il est sur la boîte d’origine et dans votre espace client. Votre opérateur doit aussi vous le donner quand vous suspendez la ligne.', 'Pour le connaître à l’avance, tapez *#06# sur le clavier d’appel. Notez-le sur papier, avec vos documents importants.')),
   ('plainte', 'Comment porter plainte ?', P('Allez au commissariat ou à la gendarmerie. Vous pouvez aussi porter plainte en ligne, avec le service Ma Sécurité, si vous ne connaissez pas le voleur. Donnez le numéro IMEI, la marque, le numéro de téléphone, le lieu et l’heure. Gardez le reçu pour l’assurance.', 'Si vous avez seulement perdu votre téléphone, la plainte est inutile. Faites suspendre la ligne et contactez les objets trouvés ou la compagnie de transport.')),
   ('comptes', 'Comment protéger vos comptes ?', P('Beaucoup de codes de sécurité arrivent par SMS. Demandez vite une nouvelle carte SIM avec le même numéro. Déconnectez l’ancien téléphone depuis les réglages de votre messagerie et de vos réseaux sociaux.', 'Vous recevez un message disant que votre téléphone est retrouvé, avec un lien ou une demande de code ? C’est un piège. Le guide ' + L('hameconnage-sms-mail-que-faire.html', 'hameçonnage') + ' explique comment le reconnaître. De l’argent est parti ? Lisez ' + L('faux-conseiller-bancaire-que-faire.html', 'fraude bancaire : que faire') + '.')),
   ('avant', 'Que préparer avant ?', ul(['Un code d’écran solide et le verrouillage automatique.', 'La localisation à distance activée.', 'Une sauvegarde régulière des photos et des contacts.', 'Le numéro IMEI et le numéro de votre banque, notés sur papier.', 'Les numéros de vos proches, sur une carte dans votre portefeuille.']))],
  FAQ=[('Peut-on porter plainte sans le numéro IMEI ?', 'Oui, mais l’appareil ne pourra pas être bloqué sans lui. Demandez-le à votre opérateur ou cherchez-le sur la boîte et dans votre espace client.'),
       ('Faut-il continuer à payer son forfait ?', 'Oui. Le vol n’est pas un motif pour résilier sans frais si votre engagement n’est pas terminé. Demandez une nouvelle carte SIM.'),
       ('L’assurance rembourse-t-elle un téléphone volé ?', 'Cela dépend du contrat. Certains ne couvrent que le vol avec violence. Déclarez le vol très vite, souvent sous 48 heures, avec le reçu de la plainte.'),
       ('Comment appeler les secours sans téléphone ?', 'Demandez à un passant ou entrez dans un commerce. Le 15, le 17, le 18 et le 112 sont gratuits depuis n’importe quel téléphone.')],
  SRC=[(SPVOL, 'Service Public : vol d’un téléphone portable (vérifié le 27 novembre 2026)'), (SPPERTE, 'Service Public : perte d’un téléphone portable'), (ARCEP, 'Arcep : que faire en cas de vol de mon téléphone mobile ?'), (JUSTICE, 'Justice.fr : perte d’un téléphone portable')],
  REL=[('hameconnage-sms-mail-que-faire', 'Faux SMS et faux mails'), ('faux-conseiller-bancaire-que-faire', 'Faux conseiller bancaire'), ('usurpation-identite-que-faire', 'Usurpation d’identité'), ('telephone-hors-ligne-applis-cartes-documents', 'Préparer son téléphone hors ligne'), ('documents-identite-perdus-detruits-sinistre', 'Papiers perdus : les refaire')])

# ---------------------------------------------------------------- 4. mobilisation générale
VPDEV = 'https://www.vie-publique.fr/fiches/23908-quen-est-il-du-devoir-de-defense'
VPLOI = 'https://www.vie-publique.fr/loi/302742-actualisation-lpm-2024-2030-etat-dalerte-de-securite-nationale'
SPSN = 'https://www.service-public.gouv.fr/particuliers/vosdroits/F39529'
SPRES = 'https://www.service-public.gouv.fr/particuliers/vosdroits/F1294'
CODE = 'https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006071307/'
BML = 'https://www.guichetdusavoir.org/question/voir/140202'

guide('mobilisation-generale-france-qui-concerne', rub='technologiques', fil=[('tous-les-guides.html', 'Tous les guides'), ('tensions-internationales-se-preparer.html', 'Tensions internationales')], court='Mobilisation générale', emoji='📜',
  T='Mobilisation générale en France : qui est concerné ?', H='Mobilisation générale en France : qui serait concerné ?',
  D='Militaires, réservistes, civils : qui serait appelé en cas de mobilisation générale ? Ce que dit la loi, et le service national volontaire de 2026.',
  KW='mobilisation générale France, qui est mobilisable en cas de guerre, service militaire obligatoire 2026, service national volontaire, journée de mobilisation, réserviste guerre',
  LEAD='Les militaires et les réservistes seraient appelés les premiers. Il n’y a plus de service militaire obligatoire en France : le rétablir pour toute la population demanderait une loi. La mobilisation générale se décide en Conseil des ministres. Le service national créé en 2026 est volontaire.',
  ORG=['Vie publique', 'Service Public', 'Code de la défense', 'Bibliothèque municipale de Lyon'],
  DO=['Vérifiez toute annonce sur un site officiel ou à la radio', 'Faites le recensement citoyen dès 16 ans', 'Participez à la journée de mobilisation si vous êtes convoqué', 'Préparez votre foyer à tenir trois jours, comme pour toute crise', 'Gardez vos papiers et votre adresse à jour'],
  NO=['Ne partagez pas un « ordre de mobilisation » reçu par message', 'Ne donnez pas vos papiers à un recruteur que vous ne connaissez pas', 'Ne confondez pas journée de mobilisation et mobilisation générale'],
  SEC=[
   ('definition', 'Qu’est-ce que la mobilisation générale ?', P('Selon le code de la défense, elle met en œuvre toutes les mesures de défense déjà préparées. Elle est décidée par un décret pris en Conseil des ministres. Une étape plus légère existe : la « mise en garde ».', 'La dernière mobilisation générale en France date de 1939.')),
   ('qui', 'Qui serait appelé ?', tb('Qui est concerné, et comment', ['Personnes', 'Ce que prévoient les textes'], [
        ['Militaires en activité', 'Les premiers concernés'],
        ['Réservistes sous contrat', 'Peuvent être convoqués vite, selon leur contrat'],
        ['Anciens militaires et anciens volontaires', 'Restent disponibles pendant cinq ans après leur départ'],
        ['Autres citoyens', 'Pas d’appel automatique : il faudrait une nouvelle loi'],
        ['Entreprises, hôpitaux, transports', 'L’État peut réquisitionner des personnes, des biens ou des services']])
      + P('Les salariés indispensables à la santé, à l’énergie ou aux transports resteraient surtout à leur poste.')),
   ('militaire', 'Le service militaire peut-il revenir ?', P('L’appel sous les drapeaux est suspendu depuis la loi du 28 octobre 1997, pour toutes les personnes nées après le 31 décembre 1978. Il est suspendu, pas supprimé. Une loi pourrait le rétablir si la défense du pays l’exigeait. Aucune loi ne le fait en décembre 2026.')),
   ('service', 'Le service national de 2026 est-il obligatoire ?', P('Non. Il est volontaire, réservé aux 18-25 ans, et dure dix mois sur le sol français. L’armée choisit les candidats. Environ 3 000 places étaient prévues en 2026, et 10 000 en 2030. Les volontaires rejoignent ensuite la réserve pendant cinq ans.')
      + tb('Obligatoire ou volontaire ?', ['Démarche', 'Âge', 'Obligatoire ?'], [
        ['Recensement citoyen', 'Dès 16 ans', 'Oui'],
        ['Journée de mobilisation (ancienne JDC)', '16 à 25 ans', 'Oui'],
        ['Service national de dix mois', '18 à 25 ans', 'Non'],
        ['Réserve opérationnelle', 'Dès 17 ans', 'Non']])),
   ('alerte', 'Qu’est-ce que l’état d’alerte de sécurité nationale ?', P('C’est un régime créé par la loi du 16 août 2026. Il se décide en Conseil des ministres, en cas de menace grave et actuelle. Il permet surtout d’alléger des règles administratives pour protéger la population ou déplacer des troupes. Il n’appelle pas les citoyens sous les drapeaux.')),
   ('rumeur', 'Comment vérifier une annonce ?', P('Une vraie mobilisation serait annoncée partout : à la radio, à la télévision, au Journal officiel et par les préfectures. Aucun ordre ne vous demandera vos coordonnées bancaires ou une photo de vos papiers par SMS. Dans le doute, lisez le guide ' + L('s-informer-rumeurs-sans-internet.html', 's’informer sans se faire piéger') + '.')),
   ('foyer', 'Que peut faire chaque foyer ?', P('La même chose que pour une tempête ou une panne : de l’eau, des repas, une radio à piles, des médicaments et un peu d’argent liquide pour tenir trois jours. Le guide ' + L('tensions-internationales-se-preparer.html', 'tensions internationales') + ' explique quoi préparer, sans céder à la peur.'))],
  FAQ=[('Jusqu’à quel âge peut-on être mobilisé ?', 'Les articles sur la mobilisation générale ne fixent pas d’âge. Dans la réserve, la limite va jusqu’à 72 ans, mais chaque armée choisit souvent des âges plus bas selon les postes.'),
       ('Les femmes sont-elles concernées ?', 'Oui, de la même façon. Le recensement, la journée de mobilisation, le service national volontaire et la réserve concernent les femmes et les hommes.'),
       ('La journée de mobilisation annonce-t-elle une guerre ?', 'Non. C’est le nouveau nom de la journée défense et citoyenneté, la JDC. Elle informe les jeunes sur les armées et sur les moyens de s’engager.'),
       ('Peut-on m’obliger à faire le service national de 2026 ?', 'Non. Il repose sur le volontariat et sur une sélection. Personne n’est appelé d’office.')],
  SRC=[(VPDEV, 'Vie publique : le devoir de défense (23 janvier 2026)'), (VPLOI, 'Vie publique : loi du 16 août 2026, état d’alerte et service national'), (SPSN, 'Service Public : le service national (vérifié le 15 septembre 2026)'), (SPRES, 'Service Public : la réserve opérationnelle (vérifié le 5 novembre 2026)'), (CODE, 'Légifrance : code de la défense, articles L2141-1 à L2142-1'), (BML, 'Bibliothèque municipale de Lyon : jusqu’à quel âge un civil peut-il être mobilisé ? (25 mars 2026)')],
  REL=[('tensions-internationales-se-preparer', 'Tensions internationales : se préparer'), ('abri-antiatomique-france-ou-s-abriter', 'Abri antiatomique : où s’abriter ?'), ('reserve-communale-securite-civile', 'Aider : la réserve communale'), ('s-informer-rumeurs-sans-internet', 'S’informer sans rumeurs'), ('kit-de-survie-72h', 'Kit de survie 72 h : la liste')])
