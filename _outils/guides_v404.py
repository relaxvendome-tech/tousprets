#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v404 : abri antiatomique en France. Faits lus sur les pages officielles citées en SRC (Sénat, Assemblée nationale, ASNR, France Diplomatie, Confédération suisse)."""
from gabarit_guide import guide, tb, ul, L, P

SENAT = 'https://www.senat.fr/questions/base/2023/qSEQ230205279.html'
AN = 'https://questions.assemblee-nationale.fr/q17/17-16859QE.htm'
ASNR = 'https://reglementation-controle.asnr.fr/content/download/200656/file/Affiche%20pour%20les%20entreprises%20-%20Que%20faire%20en%20cas%20d%27accident%20-%20Juillet%202026.pdf'
DIPLO = 'https://www.diplomatie.gouv.fr/fr/conseils-aux-voyageurs/fiches-pratiques/risques/que-faire-en-cas-d-alerte-nucleaire'
OFPP = 'https://www.babs.admin.ch/dam/fr/sd-web/t54CpH42YDeQ/UmsetzungKonzeptSchutzbauten-20250315-fr.pdf'
GE = 'https://www.geneve.ch/themes/securite-prevention/protection-civile/abris-constructions'

guide('abri-antiatomique-france-ou-s-abriter', rub='technologiques', fil=[('tous-les-guides.html', 'Tous les guides'), ('accident-nucleaire-iode.html', 'Accident nucléaire')], court='Abri antiatomique', emoji='🏚️',
  T='Abri antiatomique en France : où s’abriter ?', H='Abri antiatomique en France : y en a-t-il un près de chez vous ?',
  D='La France n’a pas de réseau d’abris antiatomiques ouverts au public. Où se mettre à l’abri en cas d’alerte, quelle pièce préparer et les erreurs à éviter.',
  KW='abri antiatomique France, abri antiatomique près de chez moi, bunker France, carte abris antiatomiques, abri nucléaire public, se protéger alerte nucléaire',
  LEAD='Probablement pas : la France n’a pas de réseau d’abris antiatomiques ouverts au public. La consigne officielle est de se mettre à l’abri dans le bâtiment en dur le plus proche. Fermez portes, fenêtres et aérations, puis écoutez la radio. Vous pouvez préparer une pièce chez vous dès aujourd’hui.',
  ORG=['Sénat', 'Assemblée nationale', 'ASNR', 'France Diplomatie', 'Confédération suisse'],
  DO=['Repérez dès maintenant la pièce la plus protégée de votre logement', 'En cas d’alerte, rejoignez vite un bâtiment en dur', 'Fermez portes, fenêtres et aérations, coupez la ventilation', 'Écoutez la radio et suivez les consignes du préfet', 'Gardez trois jours d’eau et de repas, et une radio à piles'],
  NO=['Ne restez pas dans votre voiture : elle protège mal', 'N’allez pas chercher vos enfants à l’école : ils y sont mis à l’abri', 'Ne prenez pas d’iode sans consigne du préfet', 'N’achetez pas un « bunker » dans l’urgence'],
  SEC=[
   ('existe', 'Y a-t-il des abris antiatomiques en France ?', P('Très peu, et ils ne sont pas prévus pour le public. En 2017, le pays en comptait environ un millier : 600 militaires et 400 privés. Ces chiffres sont cités dans des questions posées au Sénat et à l’Assemblée nationale.',
      'En mai 2023, le Gouvernement a répondu au Sénat que la France s’appuie sur la dissuasion nucléaire pour empêcher la guerre. En cas d’accident, trois mesures protègent la population : la mise à l’abri, l’évacuation et la prise d’iode.',
      'En juillet 2026, une députée a demandé un état des lieux des abris. La question n’avait pas encore de réponse publiée en décembre 2026.')),
   ('ou', 'Où s’abriter en cas d’alerte ?', tb('Que faire selon l’endroit où vous êtes', ['Vous êtes', 'Le bon réflexe'], [
        ['Chez vous', 'Restez-y. Fermez tout, coupez la ventilation et la climatisation. Allez dans une pièce avec peu d’ouvertures.'],
        ['Dans la rue', 'Entrez dans le bâtiment en dur le plus proche : commerce, école, mairie, immeuble.'],
        ['En voiture', 'Garez-vous et entrez dans un bâtiment. Une voiture ne protège pas bien.'],
        ['Au travail', 'Suivez les consignes de l’entreprise. Accueillez les passants.'],
        ['Vos enfants sont à l’école', 'Laissez-les : les enseignants les mettent à l’abri.']])
      + P('L’alerte est donnée par la sirène, trois fois 1 minute 41 secondes, et par ' + L('fr-alert-que-faire.html', 'FR-Alert') + ' sur les téléphones.')),
   ('piece', 'Comment préparer une pièce chez soi ?', ul(['Choisissez une pièce avec peu de fenêtres, assez grande pour tout le monde, si possible avec un point d’eau.', 'Rangez-y du ruban adhésif large et des linges pour boucher les fentes et les aérations.', 'Gardez une radio à piles, une lampe et des piles.', 'Prévoyez 6 litres d’eau par personne et des repas sans cuisson pour trois jours.', 'Ajoutez vos médicaments, un seau avec couvercle et des couvertures.'])
      + P('Ne bouchez jamais une aération si un appareil à gaz, à bois ou à pétrole fonctionne dans la pièce : le ' + L('monoxyde-de-carbone-detecteur.html', 'monoxyde de carbone') + ' tue. Tous les gestes sont dans le guide ' + L('confinement-que-faire.html', 'se confiner chez soi') + '.')),
   ('entrer', 'Vous étiez dehors : que faire en entrant ?', P('Si vous craignez des poussières radioactives, enlevez vos vêtements de dessus avant d’entrer. Lavez-vous à l’eau et au savon, puis changez-vous. Laissez dehors ce qui a pu être mouillé par la pluie.', 'Préférez l’eau en bouteille et les aliments emballés gardés à l’intérieur.')),
   ('cave', 'Une cave ou un parking protègent-ils bien ?', P('Cela dépend du danger. Un sous-sol protège mieux des éclats et du souffle. Mais certains gaz toxiques sont plus lourds que l’air et s’y accumulent. Suivez la consigne reçue : elle précise le danger.')),
   ('construire', 'Faut-il construire un abri chez soi ?', P('Aucune loi ne l’impose, et l’État ne le demande pas. Un abri enterré coûte cher. Il exige une ventilation filtrée, une seconde sortie et un entretien régulier. Demandez à votre mairie quelle autorisation d’urbanisme il faut avant de creuser.', '<strong>Pour la plupart des foyers, une pièce bien préparée et un ' + L('kit-de-survie-72h.html', 'kit de 72 heures') + ' sont plus utiles.</strong>')),
   ('suisse', 'Pourquoi la Suisse a-t-elle des abris pour tous ?', P('La Suisse construit des abris depuis les années 1960. Son principe : une place protégée pour chaque habitant, près de chez lui. Selon la Ville de Genève, le pays compte plus de 300 000 abris et plus de 7,5 millions de places. La France a fait un autre choix.'))],
  FAQ=[('Existe-t-il une carte des abris antiatomiques en France ?', 'Non, aucune carte officielle n’est publiée. Les cartes qui circulent sur internet ne viennent pas de l’État. Repérez plutôt les bâtiments en dur près de chez vous et de votre travail.'),
       ('Combien de temps faut-il rester à l’abri ?', 'Jusqu’à la fin de l’alerte. Elle est annoncée par la radio, par FR-Alert ou par la sirène, avec un son continu de 30 secondes. Ne sortez pas avant.'),
       ('Le métro peut-il servir d’abri ?', 'Aucun lieu n’est désigné à l’avance comme abri pour le public. Entrez dans le bâtiment en dur le plus proche et suivez les consignes données à la radio.'),
       ('Les comprimés d’iode protègent-ils de toute la radioactivité ?', 'Non. Ils protègent seulement la thyroïde contre l’iode radioactif. Prenez-les uniquement si le préfet le demande.'),
       ('Que doit contenir un abri ?', 'De l’eau, des repas sans cuisson, une radio à piles, une lampe, vos médicaments, du ruban adhésif et de quoi faire ses besoins. Comptez au moins trois jours.')],
  SRC=[(SENAT, 'Sénat : réponse du Gouvernement sur les abris antiatomiques (25 mai 2023)'), (AN, 'Assemblée nationale : état du parc d’abris, question du 14 juillet 2026'), (ASNR, 'ASNR et CODIRPA : que faire en cas d’accident nucléaire ? (PDF, juillet 2026)'), (DIPLO, 'France Diplomatie : que faire en cas d’alerte nucléaire ?'), (OFPP, 'Confédération suisse : ouvrages de protection (PDF)'), (GE, 'Ville de Genève : abris et constructions protégées')],
  REL=[('accident-nucleaire-iode', 'Accident nucléaire et iode'), ('confinement-que-faire', 'Se confiner chez soi : les gestes'), ('tensions-internationales-se-preparer', 'Tensions internationales : se préparer'), ('signal-alerte-sirene', 'Reconnaître la sirène d’alerte'), ('kit-de-survie-72h', 'Kit de survie 72 h : la liste')])
