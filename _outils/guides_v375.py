#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v375 : contenu du guide « La règle des trois » (gabarit : gabarit_guide.py)."""
from gabarit_guide import guide, images, tb, ul, L, P, H3
AD = 'https://www.allodocteurs.fr/se-soigner/urgences/combien-de-temps-peut-on-vivre-sans-boire-ou-manger_1663.html'
FFC = 'https://www.fedecardio.org/wp-content/uploads/2021/09/1335_FFC_Brochure_GQS_v19-web.pdf'
CO = 'https://www.santepubliquefrance.fr/presse/2020/les-intoxications-au-monoxyde-de-carbone-peuvent-concerner-chacun-de-nous.-adoptez-les-bons-gestes-pour-reduire-les-risques'
FROID = 'https://sante.gouv.fr/grand-froid-information-du-public'
LEMAN = 'https://ha2.hisse-et-oh.com/store/medias/sailing/5dd/205/3b3/original/5dd2053b39819f3668df6215.pdf'
OMS = 'https://wedc-knowledge.lboro.ac.uk/resources/who_notes/WHO_TNEF_09.pdf'
TR = 'https://www.sgdsn.gouv.fr/publications/guide-tous-responsables'
NEIGE = 'https://www.sante.fr/node/16265581'
JEUNE = 'https://www.sante.fr/node/2024771'
GASTRO = 'https://www.allodocteurs.fr/grossesse-enfant/enfant/gastro-de-l-enfant/gastro-enterite-des-complications-graves-chez-le-nourrisson_277.html'
S = 'regle-des-trois-survie'
FIG = ('<figure class="hero-img guide-photo schema"><picture><source srcset="img/og/%s.webp" type="image/webp"><img src="img/og/%s.jpg" '
       'alt="Schéma de la règle des trois : 3 minutes sans air, 3 heures sans abri par grand froid, 3 jours sans eau, 3 semaines sans nourriture" '
       'width="1200" height="630" fetchpriority="high" decoding="async"></picture></figure>\n') % (S, S)
guide(S, rub='kit', fil=[('tous-les-guides.html', 'Tous les guides'), ('kit-de-survie-72h.html', "Le kit d'urgence 72 h")], court='La règle des trois', emoji='3️⃣', sante=True, figure=images('Combien de temps tient-on ?', [('poumons', '3 minutes', 'sans air', 'non'), ('froid', '3 heures', 'sans abri, par grand froid', 'att'), ('goutte', '3 jours', 'sans eau', ''), ('assiette', '3 semaines', 'sans manger', '')]),
  T='Règle des trois en survie : 3 min, 3 h, 3 jours, 3 semaines',
  H='La règle des trois en survie : par quoi commencer ?',
  D='3 minutes sans air, 3 heures sans abri, 3 jours sans eau, 3 semaines sans nourriture : ce que vaut la règle des trois et dans quel ordre agir.',
  KW='règle des trois survie, règle des 3, 3 minutes sans air, 3 jours sans eau, 3 semaines sans manger, priorités survie',
  LEAD='La règle des trois aide à agir dans le bon ordre : respirer, s’abriter, boire, manger. Ce n’est pas un délai pour attendre : en cas d’urgence, appelez tout de suite.',
  ORG=['Fédération française de cardiologie', 'ministère de la Santé', 'Santé publique France', 'Organisation mondiale de la santé', 'SGDSN', 'Allô Docteurs'],
  DO=['Éloignez-vous du danger et appelez le 15, le 18 ou le 112', 'Air : quittez la fumée, aidez la personne qui s’étouffe ou ne respire plus', 'Abri : protégez-vous du froid, du vent, de la pluie ou de la chaleur',
      'Eau : buvez sans attendre la soif, prévoyez 6 litres par personne pour 72 h', 'Nourriture : elle vient en dernier'],
  NO=['N’attendez jamais la fin d’un délai pour demander de l’aide', 'N’essayez pas ces limites, ni sur vous ni sur un proche', 'Ne vous y fiez pas pour un bébé, une personne âgée ou malade', 'N’oubliez pas le saignement abondant : il se traite tout de suite'],
  SEC=[
   ('regle', 'Que dit la règle des trois ?',
    P('Elle classe les besoins vitaux, du plus urgent au moins urgent. Le chiffre 3 revient à chaque ligne : c’est ce qui la rend facile à retenir.')
    + tb('Les quatre repères de la règle des trois', ['Besoin', 'Repère', 'Situations concernées'], [
        ['1. Air', 'Environ 3 minutes', 'Étouffement, noyade, fumée, monoxyde de carbone, arrêt cardiaque'],
        ['2. Abri', 'Environ 3 heures', 'Grand froid, vent, pluie, vêtements mouillés, eau froide, forte chaleur'],
        ['3. Eau', 'Environ 3 jours', 'Coupure d’eau, eau non potable, chaleur, diarrhée'],
        ['4. Nourriture', 'Environ 3 semaines', 'Isolement, longue coupure, magasins fermés']])
    + P('Pour la retenir en quatre mots : <strong>respirer, s’abriter, boire, manger</strong>.')),
   ('fiable', 'Ces chiffres sont-ils fiables ?',
    P('Ce sont des ordres de grandeur, pas des délais garantis. Le site médical ' + L(AD, 'Allô Docteurs') + ' cite une version à trois lignes (3 minutes sans respirer, 3 jours sans boire, 30 jours sans manger) et la présente comme théorique : beaucoup de facteurs font varier ces durées. La ligne « 3 heures sans abri » s’ajoute dans les versions pensées pour le plein air.',
      'Le guide officiel ' + L(TR, '« Tous responsables »') + ' ne parle pas de règle des trois. Il demande de pouvoir tenir 72 heures chez soi.')
    + H3('Air : agir dans la minute')
    + P('Après 5 minutes d’arrêt cardiaque sans aucun geste, les lésions du cerveau deviennent irréversibles, rappelle la ' + L(FFC, 'Fédération française de cardiologie') + ' : chaque minute gagnée apporte environ 10 % de chances de survie en plus. Le monoxyde de carbone, invisible et sans odeur, peut tuer en quelques minutes dans les cas graves, selon ' + L(CO, 'Santé publique France') + '.')
    + H3('Abri : garder sa chaleur')
    + P('Une personne mouillée ou exposée au vent se refroidit vite. Sous 35 °C de température corporelle, c’est l’' + L(FROID, 'hypothermie') + ' : les fonctions vitales ne sont plus assurées correctement. Dans une eau à 10 °C, la ' + L(LEMAN, 'Société internationale de sauvetage du Léman') + ' donne des durées de survie allant de moins de 1 h 30 à environ 4 heures, selon le gilet et la position. Par temps doux et sec, ce repère de 3 heures ne s’applique pas.')
    + H3('Eau : trois jours, souvent moins')
    + P('Pour survivre, l’' + L(OMS, 'Organisation mondiale de la santé') + ' compte 2,5 à 3 litres d’eau par personne et par jour, boisson et aliments compris. La chaleur, l’effort, la fièvre, les vomissements et la diarrhée raccourcissent nettement le délai. Un nourrisson qui a une ' + L(GASTRO, 'gastro-entérite') + ' peut se déshydrater en quelques heures.')
    + H3('Nourriture : la moins pressée des quatre')
    + P('Un adulte en bonne santé qui continue à boire s’affaiblit bien avant trois semaines : son corps tourne au ralenti, son cœur bat moins vite, sa tension baisse. Ce repère sert seulement à ne pas chercher à manger avant d’avoir réglé l’air, l’abri et l’eau. Ce n’est pas un encouragement à jeûner : sans suivi médical, le ' + L(JEUNE, 'jeûne expose à des risques graves') + '.')),
   ('ordre', 'Dans quel ordre agir ?',
    ul(['<strong>Le danger d’abord.</strong> Éloignez-vous du feu, de l’eau qui monte, du gaz ou de la circulation. Appelez le 15, le 18 ou le 112 (114 par SMS).',
        '<strong>Un saignement abondant ?</strong> Appuyez tout de suite sur la plaie. La règle l’oublie, mais chaque minute compte : voir <a href="hemorragie-compression-garrot.html">arrêter une hémorragie</a>.',
        '<strong>Air.</strong> Sortez de la <a href="incendie-habitation-evacuation.html">fumée</a>. En cas de doute sur le <a href="monoxyde-de-carbone-detecteur.html">monoxyde de carbone</a>, aérez, arrêtez les appareils à combustion et sortez. Agissez aussitôt face à un <a href="etouffement-adulte-enfant.html">étouffement</a>, une <a href="noyade-prevention-premiers-secours.html">noyade</a> ou un <a href="arret-cardiaque-massage-defibrillateur.html">arrêt cardiaque</a>.',
        '<strong>Abri.</strong> Quittez le vent et la pluie, remplacez les vêtements mouillés, isolez-vous du sol, couvrez la tête. Chez vous, regroupez tout le monde dans une seule pièce. Par forte chaleur, cherchez l’ombre et la fraîcheur.',
        '<strong>Eau.</strong> Buvez régulièrement, par petites quantités. Ne buvez pas une eau douteuse sans l’avoir <a href="purifier-eau-pastilles-filtre.html">traitée</a>.',
        '<strong>Nourriture.</strong> Mangez ce qui ne demande <a href="aliments-sans-cuisson-kit-urgence.html">ni cuisson</a> ni beaucoup d’eau.'], 'ol')),
   ('exemples', 'Trois exemples concrets',
    H3('Coupure de courant en plein hiver')
    + ul(['<strong>Air :</strong> aucun barbecue, brasero, réchaud de camping ni groupe électrogène à l’intérieur.', '<strong>Abri :</strong> une seule pièce à vivre, portes fermées, plusieurs couches de vêtements. Si le logement devient trop froid, <a href="coupure-electricite-prolongee-hiver-survivre.html">rejoignez un lieu chauffé</a>.',
          '<strong>Eau :</strong> 6 litres en bouteille par personne pour 72 heures.', '<strong>Nourriture :</strong> conserves et aliments prêts à manger.'])
    + H3('Voiture bloquée dans la neige')
    + ul(['<strong>Air :</strong> vérifiez que la neige ne bouche pas le pot d’échappement avant de faire tourner le moteur.', '<strong>Abri :</strong> restez dans le véhicule tant que les sauveteurs ne vous demandent pas d’en sortir : c’est la ' + L(NEIGE, 'consigne en vigilance neige-verglas') + '. Enfilez tout ce qui tient chaud.',
          '<strong>Eau et nourriture :</strong> la bouteille et les biscuits gardés dans le <a href="kit-urgence-voiture.html">kit de la voiture</a>.'])
    + H3('Inondation à la maison')
    + ul(['<strong>Air :</strong> ne descendez ni à la cave ni au parking, on s’y noie très vite. <a href="inondation-que-faire.html">Montez à l’étage</a>.', '<strong>Abri :</strong> restez au sec, avec des couvertures et des vêtements de rechange.',
          '<strong>Eau :</strong> ne buvez pas l’eau du robinet tant que les autorités ne l’ont pas déclarée potable.', '<strong>Nourriture :</strong> jetez ce que l’eau de l’inondation a touché.'])),
   ('limites', 'Quand ne pas s’y fier ?',
    ul(['<strong>Bébés et jeunes enfants :</strong> ils se refroidissent et se déshydratent plus vite que les adultes.', '<strong>Personnes âgées :</strong> la sensation de soif diminue avec l’âge.',
        '<strong>Personnes malades :</strong> l’<a href="interruption-oxygene-medical-respirateur.html">oxygène</a>, la <a href="dialyse-interruption-soins-urgence.html">dialyse</a> ou l’<a href="insuline-conservation-sans-refrigerateur.html">insuline</a> ont leurs propres délais, à voir à l’avance avec le médecin.',
        '<strong>Forte chaleur ou effort :</strong> le manque d’eau devient dangereux bien avant trois jours.'])
    + P('Une personne confuse, somnolente, très froide, brûlante ou qui respire mal a besoin du 15 ou du 112, quelle que soit la durée écoulée.')),
   ('kit', 'S’en servir pour préparer son kit',
    tb('Une ligne de la règle, un coin du placard', ['Priorité', 'À avoir chez soi', 'Pour aller plus loin'], [
        ['Air', 'Détecteur de fumée, détecteur de monoxyde de carbone, gestes de secours appris', '<a href="gestes-premiers-secours-urgence.html">Les gestes de premiers secours</a>'],
        ['Abri', 'Couvertures, vêtements chauds et secs, couverture de survie', '<a href="se-chauffer-sans-electricite.html">Se chauffer sans électricité</a>'],
        ['Eau', '6 litres en bouteille par personne, de quoi désinfecter l’eau', '<a href="combien-eau-stocker-par-personne.html">Combien d’eau stocker</a>'],
        ['Nourriture', 'Aliments sans cuisson, ouvre-boîte manuel', '<a href="aliments-sans-cuisson-kit-urgence.html">Aliments sans cuisson</a>']])
    + P('Ajoutez ce que la règle ne dit pas : une radio à piles, une lampe, vos médicaments, vos papiers et un peu d’argent liquide. La liste complète est dans le <a href="kit-de-survie-72h.html">kit d’urgence 72 h</a>.'))],
  FAQ=[('Quelle est la règle des 3 en survie ?', 'Environ 3 minutes sans air, 3 heures sans abri par grand froid, 3 jours sans eau et 3 semaines sans nourriture. Elle indique par quoi commencer, pas combien de temps attendre.'),
       ('Combien de temps peut-on rester sans boire ?', 'Environ trois jours pour un adulte au repos, par température modérée. C’est une moyenne théorique : la chaleur, l’effort, la fièvre ou la diarrhée réduisent beaucoup ce délai, et un nourrisson malade peut se déshydrater en quelques heures.'),
       ('Pourquoi l’abri passe-t-il avant l’eau ?', 'Parce qu’une personne mouillée ou exposée au grand froid peut tomber en hypothermie en quelques heures, alors que le manque d’eau agit en général sur plusieurs jours. Par forte chaleur, l’ombre et l’eau comptent autant l’une que l’autre.'),
       ('Existe-t-il d’autres versions de la règle ?', 'Oui. Certaines ajoutent « 3 minutes dans une eau glacée » ou « 3 mois sans contact humain ». Faute de source médicale vérifiée, nous ne les reprenons pas.'),
       ('Comment l’expliquer aux enfants ?', 'Avec quatre mots, dans l’ordre : respirer, s’abriter, boire, manger. Inutile de parler de durées. Apprenez-leur surtout à prévenir un adulte et à appeler le 112.'),
       ('Est-ce la même chose que la règle de trois en mathématiques ?', 'Non, la règle de trois est un calcul de proportion. Elle aide pourtant à préparer son stock : s’il faut 6 litres d’eau pour une personne, il en faut 4 × 6 = 24 pour quatre personnes.')],
  SRC=[(AD, 'Allô Docteurs – Combien de temps peut-on vivre sans boire ou manger ?'), (FFC, 'Fédération française de cardiologie – Les gestes qui sauvent (brochure)'), (CO, 'Santé publique France – Monoxyde de carbone : les bons gestes'),
       (FROID, 'Ministère de la Santé – Grand froid : information du public'), (LEMAN, 'Société internationale de sauvetage du Léman – Survie en eau froide'), (OMS, 'Organisation mondiale de la santé, WEDC – Quantité d’eau nécessaire en situation d’urgence'),
       (TR, 'SGDSN – Guide « Tous responsables »'), (NEIGE, 'Santé.fr – Vigilance neige et verglas : que faire ?'), (JEUNE, 'Santé.fr – Les risques du jeûne'), (GASTRO, 'Allô Docteurs – Gastro-entérite : les complications chez le nourrisson')],
  REL=[('kit-de-survie-72h', 'Kit de survie 72 h : la liste complète'), ('combien-eau-stocker-par-personne', 'Combien d’eau stocker par personne ?'), ('hypothermie-rechauffement-secours', 'Hypothermie : réchauffer sans danger'),
       ('gestes-premiers-secours-urgence', 'Les gestes de premiers secours'), ('monoxyde-de-carbone-detecteur', 'Monoxyde de carbone : le détecteur'), ('aliments-sans-cuisson-kit-urgence', 'Aliments sans cuisson pour le kit')])
