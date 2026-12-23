#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v376 (1/2) : eau, nourriture, énergie. Contenu original, vérifié sur les sources citées en bas de chaque guide.
Gabarit : gabarit_guide.py ; schémas : schema_guide.py. Suite : guides_v376b.py."""
from gabarit_guide import guide, images, tb, ul, L, P, H3
TOUS = ('tous-les-guides.html', 'Tous les guides'); KIT = ('kit-de-survie-72h.html', "Le kit d'urgence 72 h")
EQ = ('s-equiper-kit-urgence.html', "S'équiper intelligemment"); RE = ('reagir-en-cas-de-crise.html', 'Réagir en cas de crise')
TR = 'https://www.sgdsn.gouv.fr/publications/guide-tous-responsables'
ANS1 = 'https://www.anses.fr/fr/actualite/carafes-filtrantes-lanses-rappelle-regles-bon-usage'
ANS2 = 'https://www.anses.fr/fr/article/eau-bouteille-eau-du-robinet-bonnes-pratiques-consommation'
ANS3 = 'https://www.anses.fr/fr/content/biberon-comment-le-preparer-et-le-conserver'
ANS4 = 'https://www.anses.fr/fr/system/files/EAUX2015SA0083.pdf?download=1'
PFAS = 'https://www.iledefrance.ars.sante.fr/media/142490/download'
SPF1 = 'https://www.sante.fr/node/1871123'
PLOMB = 'https://www.occitanie.ars.sante.fr/system/files/2026-05/FAQ%20-%20Pr%C3%A9sence%20de%20plomb%20dans%20l%E2%80%99eau__FV-13052026_vuDD31.pdf'
GEST = 'https://www.sante.fr/node/1904335'
LEGIO = 'https://www.nouvelle-aquitaine.ars.sante.fr/communique-de-presse-cas-de-legionellose-coutras-33-informations-sur-les-resultats-des-analyses-et'
OFAE = 'https://so.ch/fileadmin/internet/vwd/vwd-amb-kav/BWL_Prospekt_Notvorrat_FR_Web.pdf'
GENEVE = 'https://www.ge.ch/node/28138'
DDM = 'https://www.economie.gouv.fr/particuliers/date-limite-consommation-dlc-ddm'
SPDDM = 'https://www.service-public.gouv.fr/particuliers/vosdroits/F10990'
CO = 'https://www.santepubliquefrance.fr/presse/2020/les-intoxications-au-monoxyde-de-carbone-peuvent-concerner-chacun-de-nous.-adoptez-les-bons-gestes-pour-reduire-les-risques'
ADEME = 'https://agirpourlatransition.ademe.fr/particuliers/economiser/energie/consommation-appareils-menagers'
ADEME2 = 'https://agirpourlatransition.ademe.fr/particuliers/maison/economies-denergie-deau/electricite-appareils-consomment-plus-maison'

# 1. ------------------------------------------------------------------ filtre par gravité
S = 'filtre-eau-gravite-efficacite-limites'
guide(S, rub='eau', fil=[TOUS, EQ], court='Filtre à eau par gravité', emoji='💧',
  figure=images('Quelle eau verser dedans ?', [('robinet', 'Robinet', 'oui', 'ok'), ('riviere', 'Source, puits', 'à désinfecter en plus', 'att'), ('pluie', 'Pluie', 'pas pour boire', 'non'), ('eprouvette', 'Eau polluée', 'jamais', 'non')]),
  T='Filtre à eau par gravité : ce qu’il fait et ne fait pas', H='Filtre à eau par gravité : que vaut-il pendant une coupure d’eau ?',
  D='Sans électricité, le filtre par gravité améliore une eau déjà potable. Pluie, source, PFAS, biberon : ses limites et la bonne façon de s’en servir.',
  KW='filtre à eau par gravité, filtre gravitaire avis, filtre eau sans électricité, filtre PFAS, eau potable coupure d’eau',
  LEAD='Ce filtre marche sans électricité, l’eau descend toute seule. Mais il ne rend pas potable n’importe quelle eau.',
  ORG=['Anses', 'Santé publique France', 'ARS Île-de-France', 'SGDSN'],
  DO=['Versez dedans l’eau froide du robinet, quand elle est potable', 'Désinfectez en plus toute eau d’origine douteuse', 'Changez les cartouches au volume prévu par la notice', 'Gardez l’eau filtrée au frais et buvez-la dans les 24 heures'],
  NO=['Ne comptez pas sur lui pour boire l’eau de pluie', 'Ne l’utilisez pas pour préparer un biberon', 'Ne vous fiez pas à la seule publicité : demandez les essais', 'Ne supprimez pas votre réserve de bouteilles'],
  SEC=[
   ('fonctionnement', 'Comment ça marche ?', P('Deux réservoirs sont posés l’un sur l’autre, avec une ou plusieurs cartouches entre les deux. L’eau versée en haut descend lentement, par son propre poids. Elle se récupère au robinet du bas. Il n’y a rien à brancher : c’est le vrai avantage de cet appareil pendant une coupure de courant.',
     'Son défaut : il est lent, et il prend de la place.') + H3('Et les pailles ou gourdes filtrantes ?') + ul(['Elles servent dehors : randonnée, évacuation, sac de secours.', 'Elles filtrent pour une personne, pas pour une famille.', 'Mêmes limites : ni eau de mer, ni eau polluée par des produits chimiques.', 'Ne laissez pas geler un filtre humide : il peut se fissurer sans que cela se voie.'])),
   ('potable', 'Rend-il l’eau potable ?', P('Pas à lui seul. L’' + L(ANS1, 'Anses') + ' rappelle que les carafes filtrantes ne sont pas faites pour rendre potable une eau qui ne l’est pas. Son ' + L(ANS4, 'avis') + ' ne porte pas sur les filtres vendus pour les situations d’urgence, et nous n’avons pas trouvé d’avis public français propre aux filtres par gravité. Dans le doute, appliquez la même prudence.')
     + tb('Quelle eau peut-on verser dedans ?', ['Origine de l’eau', 'Le filtre suffit ?', 'Que faire'], [
        ['Robinet, sans alerte', 'Oui', 'Eau froide uniquement'],
        ['Robinet déclaré non potable', 'Non', 'Suivre la <a href="eau-robinet-non-potable-alerte-ars.html">consigne officielle</a>'],
        ['Ballon d’eau chaude', 'Non', '<a href="ballon-eau-chaude-reserve-coupure-eau.html">Toilette et ménage d’abord</a>'],
        ['Pluie', 'Non', '<a href="eau-pluie-recuperation-usages-sanitaires.html">Chasse d’eau, sols, arrosage</a>'],
        ['Source, puits, rivière', 'Non', 'Tissu, filtre, puis <a href="purifier-eau-pastilles-filtre.html">désinfection</a>'],
        ['Inondation, odeur d’essence ou de produit', 'Non', 'Ne pas boire, même bouillie']])),
   ('polluants', 'PFAS, pesticides, microbes : que croire ?', P('Les vendeurs annoncent souvent la suppression des PFAS, des pesticides, des métaux ou des microplastiques. Avant d’acheter, demandez :')
     + ul(['le rapport d’un laboratoire indépendant, polluant par polluant ;', 'le volume d’eau pour lequel ce résultat reste vrai ;', 'les résultats sur les bactéries, les virus et les parasites, si vous comptez l’utiliser pendant une crise ;', 'le prix et la disponibilité des cartouches de rechange.'])
     + P('Une certification ne vaut que pour les polluants écrits sur le certificat. Regardez aussi les <a href="verifier-qualite-eau-robinet-commune.html">analyses officielles de votre commune</a> : les PFAS y sont contrôlés depuis le 1er janvier 2026, comme l’explique l’' + L(PFAS, 'ARS Île-de-France') + '. Le filtre est peut-être inutile chez vous.')),
   ('crise', 'S’en servir pendant une coupure d’eau', ul(['Laissez reposer l’eau, puis versez-la à travers un tissu propre. Une eau claire use moins les cartouches.', 'Versez cette eau dans le réservoir du haut.', 'Si son origine est douteuse, désinfectez l’eau recueillie : un gros bouillon pendant 1 minute, ou une pastille selon sa notice.',
        'Gardez deux récipients distincts, un pour l’eau brute, un pour l’eau propre.', 'Buvez l’eau dans les 24 heures.'], 'ol')
     + P('Le filtre complète la réserve, il ne la remplace pas : gardez <a href="combien-eau-stocker-par-personne.html">6 litres d’eau en bouteille par personne</a> pour 72 heures.')),
   ('entretien', 'Bien l’entretenir', ul(['Nettoyez les deux réservoirs et le robinet selon la notice, avec des mains propres.', 'Changez la cartouche au volume prévu, même si l’eau a encore bon goût.', 'Après une absence, jetez l’eau restée dans l’appareil et suivez la notice de remise en service.', 'Gardez une cartouche neuve d’avance.'])
     + P('L’Anses conseille aussi de garder l’eau filtrée au réfrigérateur : des microbes peuvent se développer dans une eau qui stagne.'))],
  FAQ=[('Un filtre par gravité enlève-t-il les virus ?', 'Pas forcément. La plupart des filtres retiennent les particules et des bactéries, rarement les virus. Sans essai précis du fabricant, ajoutez une désinfection par ébullition ou par pastille.'),
       ('Peut-on boire l’eau de pluie après filtration ?', 'Non. L’eau de pluie récupérée ne doit servir ni à boire, ni à cuisiner, ni à laver la vaisselle. Un filtre domestique ne change pas cette règle.'),
       ('Peut-on préparer un biberon avec de l’eau filtrée ?', 'Non. L’Anses déconseille l’eau filtrée à domicile pour les biberons, car la filtration peut favoriser la multiplication des microbes. Utilisez l’eau froide du robinet si elle est potable, ou une eau en bouteille adaptée aux nourrissons.'),
       ('Faut-il un filtre quand l’eau du robinet est bonne ?', 'Non. Si seul le goût de chlore vous gêne, laissez l’eau reposer 30 minutes dans une carafe ouverte.'),
       ('Combien de litres filtre une cartouche ?', 'Cela dépend du modèle. Fiez-vous au volume garanti sur la notice. Une eau trouble bouche la cartouche bien avant.')],
  SRC=[(ANS1, 'Anses – Carafes filtrantes : les règles de bon usage'), (ANS4, 'Anses – Avis sur les carafes filtrantes (saisine 2015-SA-0083)'), (ANS2, 'Anses – Eau en bouteille ou eau du robinet : bonnes pratiques'), (ANS3, 'Anses – Biberon : comment le préparer et le conserver'),
       (PFAS, 'ARS Île-de-France – PFAS dans l’eau potable : questions et réponses'), (TR, 'SGDSN – Guide « Tous responsables »')],
  REL=[('purifier-eau-pastilles-filtre', 'Purifier l’eau : ébullition, pastilles, filtres'), ('eau-puits-source-potabilite-risques', 'Eau de puits et de source : les risques'), ('coupure-eau-que-faire', 'Coupure d’eau : que faire ?'), ('ballon-eau-chaude-reserve-coupure-eau', 'Utiliser l’eau du ballon d’eau chaude'), ('eau-contamination-chimique-metaux', 'Eau polluée par des produits chimiques')])

# 2. ------------------------------------------------------------------ ballon d'eau chaude
S = 'ballon-eau-chaude-reserve-coupure-eau'
guide(S, rub='eau', fil=[TOUS, RE], court='Eau du ballon d’eau chaude', emoji='🚿',
  figure=images('En quatre gestes', [('prise', '1. Couper', 'le courant ou le gaz', ''), ('cadenas', '2. Fermer', 'l’arrivée d’eau froide', ''), ('thermometre', '3. Attendre', 'que l’eau refroidisse', 'att'), ('seau', '4. Vidanger', 'dans un seau', '')]),
  T='Ballon d’eau chaude : une réserve en cas de coupure d’eau', H='Comment utiliser l’eau du ballon d’eau chaude pendant une coupure d’eau ?',
  D='Votre chauffe-eau garde des dizaines de litres quand le robinet est à sec. Comment le vidanger sans se brûler, et à quoi sert vraiment cette eau.',
  KW='ballon d’eau chaude réserve d’eau, vidanger chauffe-eau coupure d’eau, cumulus eau potable, récupérer eau chauffe-eau',
  LEAD='Votre ballon garde des dizaines de litres quand le robinet est à sec. Cette eau sert pour les toilettes, le ménage et la toilette. À boire en dernier recours.',
  ORG=['Santé publique France', 'ARS Occitanie', 'ARS Grand Est', 'ARS Nouvelle-Aquitaine', 'Anses'],
  DO=['Coupez le chauffe-eau au tableau électrique, ou le gaz', 'Fermez l’arrivée d’eau froide du ballon', 'Laissez refroidir l’eau plusieurs heures', 'Ouvrez un robinet d’eau chaude pour faire entrer l’air', 'Recueillez l’eau dans un récipient propre'],
  NO=['Ne rallumez jamais un ballon vide ou à moitié plein', 'Ne vidangez pas une eau encore brûlante', 'N’utilisez pas cette eau pour un biberon', 'Ne démontez pas le groupe de sécurité'],
  SEC=[
   ('combien', 'Combien d’eau y a-t-il dedans ?', P('La capacité est écrite sur l’étiquette de l’appareil : souvent entre 50 et 300 litres. Un ballon de 200 litres représente une vingtaine de chasses d’eau de 9 litres.',
      'Vous n’avez pas cette réserve si l’eau chaude est produite à la demande, par une chaudière ou un chauffe-eau instantané, ou si elle est commune à tout l’immeuble.')),
   ('vidanger', 'Récupérer l’eau, étape par étape', ul(['<strong>Coupez l’alimentation.</strong> Abaissez le disjoncteur du chauffe-eau, ou fermez le gaz. Un appareil qui chauffe sans eau s’abîme.',
        '<strong>Fermez l’arrivée d’eau froide.</strong> Le robinet se trouve sur le tuyau froid, près du ballon. L’eau propre du ballon ne se mélange plus à celle du réseau, souvent trouble à son retour.',
        '<strong>Attendez.</strong> L’eau est chauffée à ' + L(LEGIO, '55 ou 60 °C') + ' : elle peut brûler gravement. Laissez refroidir plusieurs heures.',
        '<strong>Ouvrez un robinet d’eau chaude</strong>, si possible à l’étage. L’air entre par là et l’eau peut descendre.',
        '<strong>Ouvrez doucement la vidange</strong> au-dessus d’un seau. Sur beaucoup d’appareils, elle se trouve sur le groupe de sécurité, sous le ballon.', '<strong>Refermez</strong> dès que le seau est plein.'], 'ol')
      + '<figure><picture><source srcset="img/qr/chauffe-eau-reserve-eau.webp" type="image/webp"><img src="img/qr/chauffe-eau-reserve-eau.png" alt="Schéma d’un chauffe-eau : couper le courant, fermer l’eau froide, ouvrir l’eau chaude, vidanger dans un récipient" width="1080" height="1350" loading="lazy" decoding="async" style="max-width:min(100%,460px);height:auto;border-radius:12px"></picture></figure>'),
   ('usage', 'À quoi sert cette eau ?', tb('Les bons usages de l’eau du ballon', ['Usage', 'Possible ?', 'À savoir'], [
        ['Chasse d’eau, sols', 'Oui', 'Son meilleur usage : gardez les bouteilles pour boire'], ['Toilette', 'Oui', 'Au gant, avec du savon'], ['Vaisselle', 'Oui', 'Laissez bien sécher'],
        ['Boire, cuisiner', 'Dernier recours', 'Bouteilles d’abord'], ['Biberon', 'Non', 'Eau en bouteille adaptée aux nourrissons']])
      + P('Les autorités sanitaires demandent de ne prendre que l’eau froide du robinet pour boire et cuisiner. ' + L(SPF1, 'Santé publique France') + ' l’explique : l’eau chaude se charge davantage en métaux des canalisations, et les bactéries s’y développent plus facilement. L’' + L(PLOMB, 'ARS Occitanie') + ' donne la même consigne.',
          'Vous n’avez vraiment aucune autre eau ? Prenez-la claire, faites-la bouillir à gros bouillons pendant 1 minute et laissez-la refroidir à couvert. L’ébullition détruit les microbes, pas les métaux ni les produits chimiques.')),
   ('pollution', 'Si l’eau du réseau est déclarée non potable', P('Fermez tout de suite l’arrivée d’eau du ballon. L’eau stockée avant la pollution ne sera pas remplacée par de l’eau sale. Suivez ensuite la consigne de la mairie ou de l’agence régionale de santé : voir <a href="eau-robinet-non-potable-alerte-ars.html">eau du robinet non potable</a>.')),
   ('remise', 'Remettre le ballon en marche', ul(['Fermez la vidange.', 'Rouvrez l’arrivée d’eau froide, en gardant un robinet d’eau chaude ouvert.', 'Attendez que l’eau coule sans air ni à-coups : le ballon est plein.', 'Fermez le robinet et vérifiez qu’il n’y a pas de fuite.', 'Rallumez au tableau, puis laissez chauffer complètement avant la première douche.'], 'ol')),
   ('preparer', 'À repérer dès aujourd’hui', ul(['le disjoncteur du chauffe-eau : mettez une étiquette ;', 'le robinet d’arrivée d’eau froide ;', 'la vidange, et un seau qui passe dessous ;', 'la notice, rangée à côté.']) + P('Demandez au professionnel de vous montrer ces gestes lors du prochain entretien.'))],
  FAQ=[('Peut-on boire l’eau du chauffe-eau ?', 'Seulement en dernier recours. Elle vient du réseau, mais elle a chauffé et stagné : elle peut contenir des dépôts et des métaux. Buvez d’abord votre eau en bouteille.'),
       ('Peut-on récupérer cette eau sans électricité ?', 'Oui. L’eau descend par son poids. Il faut seulement qu’un robinet d’eau chaude ouvert laisse entrer l’air.'),
       ('Rien ne coule à la vidange : que faire ?', 'Vérifiez qu’un robinet d’eau chaude est ouvert. Si l’eau ne vient toujours pas, ne forcez pas : la vidange est peut-être entartrée. Appelez un plombier.'),
       ('Et la baignoire remplie d’avance ?', 'Elle est utile avant une coupure annoncée, pour la chasse d’eau et le ménage. Il existe aussi des poches souples à poser dans la baignoire, qui gardent l’eau à l’abri des saletés : vérifiez la mention « contact alimentaire ». Ne laissez jamais un jeune enfant seul près d’une baignoire pleine.')],
  SRC=[(SPF1, 'Santé publique France, Santé.fr – L’eau, à consommer à volonté'), (PLOMB, 'ARS Occitanie – Plomb dans l’eau : questions et réponses'), (GEST, 'ARS Grand Est, Santé.fr – Eau du robinet'), (LEGIO, 'ARS Nouvelle-Aquitaine – Température de l’eau chaude et légionelles'), (ANS3, 'Anses – Biberon : comment le préparer et le conserver')],
  REL=[('coupure-eau-que-faire', 'Coupure d’eau : que faire ?'), ('toilettes-seches-hygiene-sans-eau', 'Toilettes sans eau'), ('hygiene-corporelle-sans-douche', 'Se laver sans eau courante'), ('legionelles-eau-chaude-apres-absence', 'Légionelles : l’eau chaude après une absence'), ('filtre-eau-gravite-efficacite-limites', 'Filtre à eau par gravité : que vaut-il ?')])

# 3. ------------------------------------------------------------------ réserve de nourriture
S = 'reserve-nourriture-courses-habituelles'
guide(S, rub='alimentation', fil=[TOUS, KIT], court='Réserve de nourriture', emoji='🥫',
  figure=images('La méthode', [('boulier', '1. Compter', 'les repas au placard', ''), ('pates', '2. Choisir', '7 repas que l’on aime', ''), ('caddie', '3. Ajouter', 'un produit par course', ''), ('tourner', '4. Tourner', 'l’ancien d’abord', '')]),
  T='Réserve de nourriture : la faire avec ses courses', H='Comment faire une réserve de nourriture avec ses courses habituelles ?',
  D='Pas besoin de rations de survie : achetez un peu plus de ce que vous mangez déjà et faites tourner. La méthode pour tenir 3 jours, puis une semaine.',
  KW='réserve de nourriture, stock alimentaire, rations de survie utiles, réserve une semaine, faire des provisions',
  LEAD='Achetez un peu plus de ce que vous mangez déjà, et mangez le plus ancien d’abord. Visez 3 jours, puis une semaine.',
  ORG=['SGDSN', 'Office fédéral suisse pour l’approvisionnement économique du pays', 'République et canton de Genève', 'ministère de l’Économie', 'Service Public'],
  DO=['Commencez par 3 jours, puis visez une semaine', 'Achetez ce que votre foyer mange déjà', 'Ajoutez un ou deux produits à chaque course', 'Placez les dates les plus proches devant', 'Gardez des repas sans cuisson et un ouvre-boîte manuel'],
  NO=['N’achetez pas tout en une fois', 'Ne misez pas tout sur les pâtes et le riz : il faut de l’eau et du feu', 'N’oubliez pas les bébés, les allergies et les animaux', 'Ne gardez pas une boîte bombée ou qui fuit'],
  SEC=[
   ('rations', 'Faut-il acheter des rations de survie ?', P('Non, ce n’est pas nécessaire. Le guide officiel ' + L(TR, '« Tous responsables »') + ' demande des aliments qui se conservent et se mangent sans cuisson, pas un produit spécial.',
      'Les rations de type militaire et les plats lyophilisés sont pratiques en randonnée. Mais ils coûtent plus cher par repas que des conserves ordinaires, et les plats lyophilisés demandent de l’eau. Surtout, on n’en mange pas au quotidien : ils vieillissent au fond d’un placard.')),
   ('objectif', 'Combien de jours viser ?', tb('Trois objectifs, du plus simple au plus ambitieux', ['Objectif', 'Qui le recommande', 'Pour une personne'], [
        ['3 jours', 'La France', '9 repas et 6 litres d’eau'], ['1 semaine', L(OFAE, 'La Suisse'), '21 repas ; 9 litres d’eau, assez pour 3 jours'], ['2 à 3 semaines', 'Un choix personnel', '42 à 63 repas, à faire vraiment tourner']])
      + P('Nous comptons trois repas par jour. Trois jours bien préparés valent mieux que trois semaines oubliées à la cave.')),
   ('methode', 'La méthode en quatre étapes', ul(['<strong>Comptez.</strong> Combien de repas complets pouvez-vous faire ce soir avec vos placards ? Divisez par 3, puis par le nombre de personnes. Exemple : 36 repas pour 4 personnes, cela fait 3 jours.',
        '<strong>Choisissez sept repas</strong> que votre foyer aime et que l’on peut faire avec des produits de placard.', '<strong>Ajoutez.</strong> À chaque course, prenez une boîte ou un paquet de plus. Le reste de vos habitudes ne change pas.',
        '<strong>Faites tourner.</strong> Le plus ancien devant, le nouveau derrière. Ce que vous mangez, vous le remplacez.'], 'ol')),
   ('liste', 'Que mettre dans la réserve ?', tb('Les cinq familles utiles', ['Famille', 'Exemples', 'Cuisson'], [
        ['Prêt à manger', 'Sardines, thon, pois chiches, haricots, plats cuisinés en conserve', 'Non'], ['Fruits et légumes', 'Compotes, fruits au sirop, légumes en conserve, fruits secs', 'Non'],
        ['Féculents', 'Biscottes et muesli, ou pâtes, riz, semoule et lentilles', 'Non pour les premiers, oui pour les seconds'], ['Énergie et goût', 'Huile, chocolat, beurre de cacahuète, miel, sel, café', 'Non'],
        ['Besoins particuliers', 'Lait infantile, petits pots, produits sans gluten, nourriture des animaux', 'Selon le produit']])
      + P('Un paquet de pâtes ne nourrit personne sans eau ni feu. Gardez toujours trois jours de <a href="aliments-sans-cuisson-kit-urgence.html">repas sans cuisson</a>.')),
   ('dates', 'Ce qui se garde, ce qui se jette', P('La mention « à consommer de préférence avant » (DDM) n’est pas une limite de sécurité : un produit intact reste mangeable après. La date limite de consommation (DLC) doit, elle, être respectée. Le ' + L(DDM, 'ministère de l’Économie') + ' détaille la différence.',
      'Jetez sans goûter une boîte bombée, qui fuit ou qui gicle à l’ouverture. Voir <a href="dates-peremption-dlc-ddm-stock-alimentaire.html">DLC et DDM</a>.')),
   ('ranger', 'Où la ranger ?', P('Au sec, au frais, à l’abri de la lumière et des <a href="mites-alimentaires-charancons-proteger-stock.html">insectes</a>. Évitez une cave inondable. Dans un petit logement, répartissez : bas d’armoire, dessous de lit, haut de placard. Notez le mois et l’année au feutre sur chaque emballage.'))],
  FAQ=[('Combien coûte une semaine de réserve ?', 'À la longue, presque rien de plus : vous achetez d’avance des produits que vous mangerez de toute façon. En ajoutant un ou deux articles par course, l’effort s’étale sur quelques semaines.'),
       ('Combien de temps se gardent les pâtes, le riz et les conserves ?', 'Souvent plusieurs années tant que l’emballage est intact. La date est écrite dessus. Après la DDM, vérifiez l’aspect, l’odeur et l’absence d’insectes.'),
       ('Faire des réserves crée-t-il une pénurie ?', 'Pas si vous achetez peu à la fois, en temps normal. Ce sont les achats massifs en pleine crise qui vident les rayons.'),
       ('Combien d’eau prévoir avec cette réserve ?', '6 litres par personne pour 3 jours selon le guide officiel français. Prévoyez davantage si vous comptez cuire du riz ou des pâtes.')],
  SRC=[(TR, 'SGDSN – Guide « Tous responsables »'), (OFAE, 'Office fédéral pour l’approvisionnement économique du pays (Suisse) – Provisions de secours'), (GENEVE, 'République et canton de Genève – Provisions de secours'), (DDM, 'Ministère de l’Économie – DLC et DDM'), (SPDDM, 'Service Public – Dates de péremption')],
  REL=[('renouveler-stock-kit-urgence-rotation', 'Faire tourner son stock sans gaspiller'), ('aliments-sans-cuisson-kit-urgence', 'Aliments sans cuisson : la liste'), ('kit-7-jours-strategie-europeenne-72h', 'Tenir 7 jours sans surstocker'), ('alimentation-equilibree-reserves-longue-duree', 'Garder une alimentation équilibrée'), ('penurie-alimentaire-approvisionnement', 'Pénurie alimentaire : que faire ?')])

# 4. ------------------------------------------------------------------ cuisiner sans électricité
S = 'cuisiner-sans-electricite-solutions'
GAZ = '<a href="tel:0800473333">0 800 47 33 33</a>'
guide(S, rub='energie', fil=[TOUS, RE], court='Cuisiner sans électricité', emoji='🍲',
  figure=images('Quatre solutions', [('conserve', 'Repas froids', 'partout', 'ok'), ('poele', 'Cuisinière à gaz', 'fenêtre ouverte', 'ok'), ('batterie', 'Plaque sur batterie', '1 h avec 2 000 Wh', 'ok'), ('camping', 'Réchaud, barbecue', 'dehors seulement', 'non')]),
  T='Cuisiner sans électricité : les solutions sûres', H='Comment cuisiner pendant une coupure de courant ?',
  D='Repas froids, cuisinière à gaz, réchaud dehors, plaque sur batterie : comparez les solutions pour cuisiner sans électricité et sans monoxyde de carbone.',
  KW='cuisiner sans électricité, coupure de courant repas, réchaud à gaz intérieur danger, cuisiner pendant une panne',
  LEAD='Le plus sûr : trois jours de repas froids. Un réchaud ou un barbecue ne s’utilise que dehors, car le monoxyde de carbone tue.',
  ORG=['Santé publique France', 'SGDSN'],
  DO=['Prévoyez d’abord des repas sans cuisson', 'Posez le réchaud dehors, sur un sol plat et dur', 'Choisissez un réchaud bas et large, à cartouche courante', 'Installez un détecteur de monoxyde de carbone', 'Ouvrez une fenêtre si vous cuisinez au gaz'],
  NO=['Jamais de barbecue, de brasero ni de réchaud de camping à l’intérieur', 'Ne changez pas une cartouche près d’une flamme', 'Ne chauffez pas le logement avec la cuisinière', 'Ne laissez pas un enfant près du feu, même un instant'],
  SEC=[
   ('comparer', 'Quelle solution choisir ?', tb('Cinq façons de manger sans courant', ['Solution', 'Où ?', 'À savoir'], [
        ['Repas froids', 'Partout', 'Aucun risque, aucun matériel'], ['Cuisinière à gaz', 'Cuisine, fenêtre ouverte', 'La hotte et la ventilation sont arrêtées'],
        ['Plaque sur batterie', 'À l’intérieur', 'Pas de flamme, mais une réserve vite vidée'], ['Réchaud à gaz', 'Dehors seulement', 'Peu encombrant ; attention au vent'], ['Barbecue', 'Dehors seulement', 'Les braises dégagent du monoxyde de carbone longtemps après']])),
   ('gaz', 'Avec une cuisinière à gaz', ul(['Lisez la notice : certaines tables bloquent le gaz quand il n’y a plus de courant.', 'Si l’allumage à la main est permis, approchez la flamme de l’allumette, puis ouvrez le bouton.', 'Ouvrez une fenêtre : sans électricité, la hotte et la VMC ne tournent plus.',
        'Odeur de gaz ? N’allumez rien, ouvrez les fenêtres, sortez et appelez Urgence Sécurité Gaz au ' + GAZ + ' (gratuit, 24 h/24).'])),
   ('rechaud', 'Choisir et utiliser un réchaud', ul(['<strong>Stable :</strong> prenez un modèle bas et large. Les petits brûleurs de randonnée, posés sur la cartouche, se renversent facilement.', '<strong>Cartouches courantes :</strong> choisissez un format vendu partout et compatible avec l’appareil.',
        '<strong>Dehors pour de vrai :</strong> un garage ouvert, une véranda, une tente ou un balcon fermé ne comptent pas.', '<strong>Petit stock :</strong> quelques cartouches au frais, loin de toute flamme. Voir <a href="bouteille-gaz-butane-propane-stockage.html">stocker le gaz</a>.'])
      + P('Le détail des dangers est dans le guide <a href="rechaud-camping-barbecue-risques-interieur.html">réchaud et barbecue à l’intérieur</a>.')),
   ('batterie', 'Avec une station électrique portable', P('C’est la seule cuisson sans flamme ni gaz. Vérifiez deux chiffres : la puissance de la station doit dépasser celle de la plaque, et sa capacité fixe la durée. Une station de 2 000 Wh fait fonctionner une plaque de 1 500 W un peu plus d’une heure. Le calcul est expliqué dans <a href="duree-batterie-station-electrique.html">combien de temps tient une batterie</a>.')),
   ('economiser', 'Cuire avec moins d’énergie', ul(['Couvrez la casserole et n’y mettez que l’eau nécessaire.', 'Coupez le feu avant la fin et laissez gonfler à couvert la semoule ou le riz.', 'Faites tremper les lentilles et les haricots secs.', 'Chauffez l’eau une seule fois et gardez-la dans un thermos.'])
      + P('D’autres idées dans <a href="cuisson-economie-eau-combustible.html">cuisiner avec peu d’eau et de combustible</a>.')),
   ('co', 'Reconnaître une intoxication au monoxyde de carbone', P('Maux de tête, nausées, vertiges ou somnolence, surtout si plusieurs personnes ont les mêmes signes : ouvrez tout, arrêtez les appareils, sortez et appelez le 15, le 18 ou le 112. Ce gaz ne se voit pas et ne se sent pas, rappelle ' + L(CO, 'Santé publique France') + '. Un <a href="monoxyde-de-carbone-detecteur.html">détecteur</a> donne l’alerte.'))],
  FAQ=[('Peut-on utiliser un réchaud à l’intérieur en ouvrant la fenêtre ?', 'Non, sauf si la notice prévoit clairement un usage intérieur. Une fenêtre entrouverte n’évacue pas le monoxyde de carbone assez vite.'),
       ('Une plaque à induction marche-t-elle pendant une coupure ?', 'Non. Seule une plaque posable branchée sur une station assez puissante peut fonctionner. Une table encastrée demande en général trop de puissance.'),
       ('Peut-on cuisiner sur une bougie ?', 'Non. La chaleur est insuffisante pour cuire sans risque et le danger d’incendie est réel.'),
       ('Quels repas prévoir pour ne pas cuisiner ?', 'Conserves de poisson et de légumes, plats cuisinés mangés froids, biscottes, compotes, fruits secs. Une liste et trois jours de menus sont dans le guide des aliments sans cuisson.')],
  SRC=[(CO, 'Santé publique France – Monoxyde de carbone : les bons gestes'), (TR, 'SGDSN – Guide « Tous responsables »')],
  REL=[('aliments-sans-cuisson-kit-urgence', 'Aliments sans cuisson : la liste'), ('rechaud-camping-barbecue-risques-interieur', 'Réchaud et barbecue : les dangers à l’intérieur'), ('duree-batterie-station-electrique', 'Combien de temps tient une batterie ?'), ('cuisson-economie-eau-combustible', 'Cuisiner avec peu d’eau et de combustible'), ('coupure-electricite-que-faire', 'Coupure d’électricité : que faire ?')])

# 5. ------------------------------------------------------------------ durée d'une batterie
S = 'duree-batterie-station-electrique'
CAP = (300, 1000, 2000); R = .85
def dur(h):
    if h < 1: return '%d min' % round(h * 60)
    if h < 48: return '%d h' % round(h) if h >= 2 else '%d h %02d' % (int(h), round((h % 1) * 60))
    j = h / 24; return ('%.1f j' % j).replace('.', ',').replace(',0 ', ' ') if j < 6.5 else '%d j' % round(j)
F, A = 300000 / 365, 110000 / 365   # Wh par jour : 300 kWh/an (classe F, 300 l) et 110 kWh/an (classe A, 350 l), ADEME
LIG = [['Lampe LED, 5 W'] + [dur(c * R / 5) for c in CAP], ['Box Internet, 15 W'] + [dur(c * R / 15) for c in CAP], ['Appareil d’apnée, 40 W'] + [dur(c * R / 40) for c in CAP],
       ['Frigo récent, classe A'] + [dur(c * R / A * 24) for c in CAP], ['Frigo de 300 litres, classe F'] + [dur(c * R / F * 24) for c in CAP],
       ['Recharges de téléphone'] + ['%d' % (c * R // 20) for c in CAP], ['Plaque ou bouilloire, 1 500 W', 'Non'] + [dur(c * R / 1500) for c in CAP[1:]]]
OPT = ''.join('<option value="%s">%s</option>' % x for x in [('5', 'Lampe LED (5 W)'), ('15', 'Box Internet (15 W)'), ('40', 'Appareil d’apnée (40 W)'), ('%.0f' % (F / 24), 'Réfrigérateur de 300 litres, classe F (34 W en moyenne)'), ('1500', 'Plaque ou bouilloire (1 500 W)'), ('', 'Autre appareil')])
FORM = ('<form class="calc noprint" id="calc-batt" hidden><p class="calc-t">Calculez avec vos chiffres</p><div class="calc-g"><label for="cb-c">Capacité de la batterie (Wh)<input id="cb-c" type="number" inputmode="numeric" min="1" max="50000" value="1000"></label>'
        '<label for="cb-a">Appareil<select id="cb-a">' + OPT + '</select></label><label for="cb-w">Puissance de l’appareil (W)<input id="cb-w" type="number" inputmode="numeric" min="1" max="10000" value="5"></label></div><p class="calc-r" role="status" id="cb-r"></p></form>')
JS = ("<script>(function(){var f=document.getElementById('calc-batt');if(!f)return;var c=document.getElementById('cb-c'),a=document.getElementById('cb-a'),w=document.getElementById('cb-w'),r=document.getElementById('cb-r');"
      "function n(x,d){return x.toLocaleString('fr-FR',{maximumFractionDigits:d})}"
      "function m(){var C=parseFloat(c.value),W=parseFloat(w.value);if(!(C>0)||!(W>0)){r.textContent='Entrez une capacité et une puissance.';return}var h=C*.85/W,t;"
      "if(h<1)t=n(Math.round(h*60),0)+' minutes';else if(h<48){var e=Math.floor(h),q=Math.round((h-e)*60);if(q===60){e++;q=0}t=e+' h'+(q&&h<10?' '+(q<10?'0':'')+q:'')}else t=n(h/24,1)+' jours';"
      "r.innerHTML='Durée estimée : <strong>environ '+t+'</strong>, en comptant 15 % de pertes.'}"
      "a.addEventListener('change',function(){if(a.value){w.value=a.value}else{w.value='';w.focus()}m()});c.addEventListener('input',m);w.addEventListener('input',function(){a.value='';m()});f.addEventListener('submit',function(e){e.preventDefault()});f.hidden=false;m()})();</script>\n")
guide(S, rub='energie', fil=[TOUS, EQ], court='Durée d’une batterie', emoji='🔋', script=JS,
  figure=images('Avec une batterie de 1 000 Wh', [('ampoule', '7 jours', 'lampe LED de 5 W', 'ok'), ('antenne', '57 heures', 'box de 15 W', 'ok'), ('glacon', '1 jour', 'frigo de 300 litres', ''), ('poele', '34 minutes', 'plaque de 1 500 W', 'att')]),
  T='Station électrique portable : combien de temps tient-elle ?', H='Combien de temps tient une batterie ou une station électrique portable ?',
  D='Watts ou wattheures ? Le calcul simple et un tableau pour savoir combien de temps votre batterie alimente un frigo, une box, une lampe ou une plaque.',
  KW='station électrique portable autonomie, watts wattheures différence, batterie frigo combien de temps, calcul autonomie batterie Wh',
  LEAD='Regardez les wattheures (Wh) : c’est la réserve. Le calcul : Wh × 0,85, divisé par les watts de l’appareil.',
  ORG=['ADEME', 'SGDSN'],
  DO=['Lisez la capacité en Wh sur l’étiquette', 'Vérifiez que la puissance de sortie dépasse celle de l’appareil', 'Comptez environ 15 % de pertes', 'Rechargez la station dès qu’une tempête est annoncée', 'Gardez l’énergie pour le médical, le téléphone et la lumière'],
  NO=['Ne confondez pas watts (W) et wattheures (Wh)', 'N’alimentez jamais la maison en branchant la station sur une prise murale', 'Ne comptez pas chauffer un logement avec une batterie', 'Ne chargez pas une batterie gonflée ou abîmée'],
  SEC=[
   ('w-wh', 'Watts et wattheures : quelle différence ?', P('Imaginez un réservoir d’eau. Les wattheures sont la quantité d’eau dans le réservoir. Les watts sont le débit du robinet.', 'Une publicité qui annonce « 2 400 W » parle donc du débit. Elle ne dit pas combien de temps la batterie tient : cherchez le chiffre en Wh.')),
   ('calcul', 'Le calcul en une ligne', P('<strong>Durée en heures = capacité (Wh) × 0,85 ÷ puissance de l’appareil (W)</strong>', 'Le 0,85 correspond à 15 % de pertes dans la station. C’est une hypothèse moyenne : la notice peut donner un autre chiffre.') + FORM),
   ('tableau', 'Combien de temps pour chaque appareil ?', tb('Durées estimées selon la capacité (j = jours)', ['Appareil', '300 Wh', '1 000 Wh', '2 000 Wh'], LIG, serre=True)
      + P('Les deux réfrigérateurs sont calculés avec les consommations annuelles données par l’' + L(ADEME, 'ADEME') + ' : 300 kWh pour un modèle de 300 litres de classe F, ' + L(ADEME2, '110 kWh') + ' pour un modèle de 350 litres de classe A. Une recharge de téléphone est comptée à 20 Wh. Pour les autres appareils, lisez la puissance sur l’étiquette.')),
   ('priorites', 'Que brancher en premier ?', ul(['Le matériel médical, après avis du prestataire. Voir <a href="appareil-apnee-sommeil-ppc-coupure-courant.html">appareil d’apnée et coupure de courant</a>.', 'Le téléphone et la radio.', 'Une lampe LED.', 'Le réfrigérateur, si la capacité suffit. Fermé, il <a href="frigo-congelateur-coupure-electricite.html">garde le froid plusieurs heures</a> sans rien.', 'La cuisson, en dernier.'], 'ol')),
   ('recharger', 'La recharger sans réseau', P('Un panneau solaire portable compatible la recharge le jour. Estimation : puissance du panneau × heures de plein soleil × 0,7. Un panneau de 200 W donne ainsi 700 à 840 Wh par belle journée d’été, et 140 à 280 Wh en hiver. Les précautions de branchement sont dans <a href="batterie-externe-station-electrique.html">batterie externe et station électrique</a>.')),
   ('securite', 'Les règles de sécurité', ul(['Chargez-la sous surveillance, sur une surface dure, loin des rideaux et du lit.', 'Gardez-la au sec, à l’abri du soleil et du gel.', 'Boîtier gonflé, odeur ou chaleur anormale : arrêtez tout et éloignez-la.', 'Rechargez-la tous les trois mois environ, même sans l’utiliser.', 'Ne la reliez jamais au tableau électrique sans un électricien.']))],
  FAQ=[('Combien coûte une recharge complète ?', 'Moins d’un euro pour la plupart des modèles. Multipliez la capacité en kWh par le prix du kWh écrit sur votre facture. Exemple : 2 kWh à 0,20 €, cela fait 0,40 €. Comptez un peu plus, car une partie de l’électricité se perd pendant la charge.'),
       ('Une station de 2 000 Wh peut-elle alimenter un réfrigérateur ?', 'Oui : environ deux jours pour un modèle de 300 litres de classe F, et plus de cinq jours pour un modèle récent de classe A.'),
       ('Combien de recharges de téléphone avec 300 Wh ?', 'Une douzaine de recharges complètes, en comptant 20 Wh par recharge et 15 % de pertes.'),
       ('Peut-on brancher un radiateur ?', 'En pratique, non. Un radiateur de 1 500 W vide une station de 1 000 Wh en un peu plus d’une demi-heure.'),
       ('Mes panneaux solaires de toit marchent-ils pendant une coupure ?', 'La plupart des installations s’arrêtent par sécurité quand le réseau est coupé, sauf si elles ont été prévues pour le secours, avec une batterie.')],
  SRC=[(ADEME, 'ADEME – Consommation des appareils ménagers'), (ADEME2, 'ADEME – Quels appareils consomment le plus dans votre maison ?'), (TR, 'SGDSN – Guide « Tous responsables »')],
  REL=[('batterie-externe-station-electrique', 'Batterie externe et station électrique : bien choisir'), ('generateur-electrique-panneau-solaire', 'Générateur électrique et panneau solaire'), ('panneaux-solaires-coupure-reseau', 'Panneaux solaires pendant une coupure'), ('recharger-telephone-coupure-courant', 'Recharger son téléphone sans courant'), ('cuisiner-sans-electricite-solutions', 'Cuisiner sans électricité')])
if __name__ == '__main__': print(LIG)
