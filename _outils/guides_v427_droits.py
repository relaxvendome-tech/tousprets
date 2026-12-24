#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v427_droits : harcèlement scolaire, violences sexuelles, agression dans la rue, papiers perdus ou volés,
voiture volée, animal perdu, punaises de lit.
Brouillons de Qwen (atelier r3) réécrits ; chaque fait vient des pages officielles citées en SRC ou d'un guide du site.
À NE PAS RELANCER : les pages ont été corrigées depuis."""
from gabarit_guide import guide, tb, ul, L, P

MS = 'https://www.masecurite.interieur.gouv.fr/fr/'
SP = 'https://www.service-public.gouv.fr/particuliers/vosdroits/'
CY = 'https://www.cybermalveillance.gouv.fr/tous-nos-contenus/fiches-reflexes/'
TOUS = ('tous-les-guides.html', 'Tous les guides')
MASEC = 'Ma Sécurité (ministère de l’Intérieur)'
EN_LIGNE = MS + 'demarches-en-ligne/plainte-en-ligne'
TCHAT = 'https://www.service-public.gouv.fr/cmi'
G = lambda s, x: L(s + '.html', x)
PLAINTE = G('porter-plainte-comment-faire', 'porter plainte')
N = lambda n: L('tel:' + n.replace(' ', ''), n.replace(' ', '\u00a0'))
S114 = L('sms:114', '114')
H3 = lambda x: '<h3>%s</h3>' % x
NOTE = lambda x: '<div class="note">%s</div>' % x

# ---------------------------------------------------------------- 1. harcèlement
guide('harcelement-scolaire-cyberharcelement-que-faire', rub='enfants', fil=[TOUS, ('enfant-danger-maltraitance-119.html', 'Enfant en danger')], court='Harcèlement scolaire', emoji='🫂',
  T='Harcèlement scolaire ou en ligne : que faire ?', H='Harcèlement à l’école ou en ligne : que faire pour votre enfant ?',
  D='Votre enfant est harcelé à l’école ou sur internet : les mots à lui dire, le 3018, les preuves à garder, ce que doit faire l’établissement, la plainte.',
  KW='harcèlement scolaire que faire, mon enfant est harcelé, cyberharcèlement, 3018, porter plainte harcèlement scolaire, preuves cyberharcèlement, protocole harcèlement collège',
  LEAD='Écoutez votre enfant sans le gronder et dites-lui que ce n’est pas sa faute. Appelez le 3018, gratuit et anonyme, puis prévenez la direction de son établissement scolaire. Gardez les messages et les captures d’écran avant de bloquer. Ne contactez pas vous-même l’auteur ni ses parents.',
  ORG=['Service Public', 'Cybermalveillance.gouv.fr', MASEC],
  DO=['Écoutez votre enfant et dites-lui qu’il n’y est pour rien', 'Appelez le 3018 pour être conseillé', 'Gardez les preuves, avec leur date', 'Prévenez la direction de l’établissement', 'Verrouillez ses comptes et signalez les contenus'],
  NO=['Ne contactez pas vous-même l’auteur des faits', 'Ne le laissez pas répondre aux messages', 'N’effacez rien avant d’avoir fait des captures', 'Ne lui retirez pas son téléphone pour le punir d’en avoir parlé'],
  SEC=[
   ('signes', 'Quels signes doivent vous alerter ?', P('Un enfant harcelé ne le dit pas toujours. Il peut avoir honte, craindre des représailles ou penser que rien ne changera. Regardez ces changements :')
      + ul(['il a peur d’aller à l’école ;', 'ses résultats chutent d’un coup ;', 'il s’éloigne de ses amis ;', 'il a des accès de colère ou refuse de parler ;', 'il dort mal, a mal au ventre ou vomit.'])
      + P('Un seul signe ne prouve rien. Plusieurs signes, ou un changement brutal, méritent une vraie conversation, au calme.', '<strong>Il parle de mourir ou se fait du mal ?</strong> Appelez le ' + N('15') + ' ou le ' + N('3114') + ', le numéro de prévention du suicide. Voyez comment ' + G('risque-suicidaire-aider-proche', 'aider un proche en détresse') + '.')),
   ('enfant', 'Vous êtes l’enfant ou l’ado : que faire ?', NOTE(P('<strong>Ce message est pour vous.</strong> Ce qui vous arrive n’est pas votre faute. Vous n’avez pas à régler ça sans aide.')
      + ul(['Parlez à un adulte : un parent, un professeur, un surveillant, l’infirmière, le directeur.', 'Dans votre établissement, un élève ambassadeur contre le harcèlement peut aussi vous écouter.', 'Appelez le ' + N('3018') + '. C’est gratuit, sans donner votre nom, tous les jours de 9 h à 23 h.', 'Ne répondez pas aux messages. Gardez-les et montrez-les à un adulte.', 'En danger tout de suite ? Appelez le ' + N('17') + ' ou le ' + N('112') + '.'])
      + P('Vous avez vu un camarade harcelé ? Prévenez un adulte. Ne partagez pas, ne « likez » pas : vous pourriez être tenu responsable.'))),
   ('gestes', 'Que faire, selon la situation ?', tb('Le bon geste', ['La situation', 'Que faire'], [
        ['Votre enfant est en danger maintenant', 'Appelez le ' + N('17') + ' ou le ' + N('112') + '. Sans pouvoir parler : SMS au ' + S114 + '.'],
        ['Les faits se passent au collège ou au lycée', 'Demandez un rendez-vous à la direction. Racontez les faits, avec dates, lieux et noms.'],
        ['Les faits se passent à l’école primaire', 'Parlez à son enseignant et au directeur ou à la directrice.'],
        ['Des messages ou des photos circulent en ligne', 'Faites des captures, signalez à la plateforme, appelez le ' + N('3018') + '.'],
        ['Votre enfant veut parler à la police sans se déplacer', 'Il existe un ' + L(TCHAT, 'tchat avec un policier ou un gendarme') + ', à toute heure.'],
        ['Vous ne savez pas par où commencer', 'Le ' + N('3018') + ' vous écoute et vous guide.']])),
   ('ecole', 'Que doit faire le collège ou le lycée ?', P('L’établissement doit suivre un protocole, c’est-à-dire des étapes fixées à l’avance. Dès qu’il est informé, le chef d’établissement :')
      + ul(['consulte le coordonnateur harcèlement, la personne chargée de ce sujet dans l’établissement ;', 'reçoit votre enfant pour qu’il raconte et nomme les auteurs ;', 'le protège tout de suite, par exemple avec un adulte référent ;', 'vous informe des mesures prises et de vos droits ;', 'reçoit séparément les auteurs, les témoins et leurs parents ;', 'ouvre une procédure disciplinaire contre l’auteur.'])
      + P('Il prend ensuite des nouvelles de votre enfant chaque jour. En cas de harcèlement grave et persistant, il doit prévenir le procureur de la République. Des référents harcèlement, au département et à l’académie, peuvent accompagner les familles.')),
   ('en-ligne', 'Comment agir contre le cyberharcèlement ?', ul(['Faites des captures d’écran avec la date. Notez les pseudos et les adresses des pages.', 'Rendez ses comptes privés, bloquez les auteurs, masquez sa liste d’amis.', 'Signalez chaque contenu à la plateforme où il se trouve.', 'Appelez le ' + N('3018') + ' : ses équipes peuvent demander au réseau social de supprimer les contenus.', 'Un contenu sort dans un moteur de recherche ? Demandez qu’il n’y apparaisse plus, avec son formulaire en ligne.'])
      + P('Gardez aussi les courriels, les enregistrements et les témoignages écrits, avec l’identité des témoins. Un certificat médical aide à montrer l’effet sur sa santé. Un commissaire de justice (l’ancien huissier) peut constater les faits, mais c’est payant.')),
   ('plainte', 'Faut-il porter plainte, et quels sont les risques ?', P('Le harcèlement scolaire est un délit. Vous pouvez ' + PLAINTE + ' au commissariat, à la gendarmerie ou par courrier au procureur. La victime a 6 ans après les faits.', 'Un mineur peut déposer plainte lui-même. Pour participer au procès et demander une indemnisation, un adulte doit le représenter.')
      + P('L’ITT, ou incapacité totale de travail, mesure la durée de gêne dans la vie courante. Un médecin l’évalue.')
      + tb('Peines maximales pour l’auteur', ['Cas', 'Peine'], [
        ['Auteur de moins de 13 ans', 'Ni prison ni amende, mais des mesures adaptées à son âge sont possibles.'],
        ['Auteur mineur de plus de 13 ans, ITT de 8 jours au plus', '1 an et demi de prison et 7 500 € d’amende.'],
        ['Auteur majeur, dans le même cas', '3 ans de prison et 45 000 € d’amende.'],
        ['Auteur majeur, victime qui se suicide ou tente de le faire', '10 ans de prison et 150 000 € d’amende.']])
      )],
  FAQ=[('Et si mon enfant me supplie de ne rien dire ?', 'Dites-lui que vous comprenez sa peur, et que vous ne ferez rien sans le prévenir. Ne promettez pas le silence. Le 3018 peut vous aider à trouver les mots et la bonne façon d’agir.'),
       ('L’auteur est dans un autre établissement : qui prévenir ?', 'Prévenez quand même celui de votre enfant : il doit savoir pour le protéger. Appelez aussi le 3018. La plainte reste possible, où que soient les faits.'),
       ('Faut-il connaître le vrai nom du harceleur ?', 'Non. Gardez le pseudo, l’adresse du profil et les captures. La plainte peut être déposée contre X, c’est-à-dire contre une personne inconnue.'),
       ('Et si mon enfant est l’auteur ?', 'Faites cesser les messages et supprimer ce qu’il a publié, après avoir écouté sa version. Parlez à l’établissement. Le 3018 répond aussi aux questions sur ces situations.')],
  SRC=[(SP + 'F31985', 'Service Public : harcèlement scolaire au collège et au lycée (vérifié le 4 novembre 2025)'), (SP + 'F32239', 'Service Public : cyberharcèlement (vérifié le 10 novembre 2026)'), (CY + 'que-faire-en-cas-de-cyberharcelement-ou-harcelement-en-ligne', 'Cybermalveillance.gouv.fr : cyberharcèlement, que faire ?'), (MS + 'fiches-pratiques/famille-et-aides-aux-victimes/harcelement-proteger-mineurs', 'Ma Sécurité : harcèlement, protéger les mineurs (10 novembre 2026)')],
  REL=[('enfant-danger-maltraitance-119', 'Enfant en danger : le 119'), ('porter-plainte-comment-faire', 'Comment porter plainte ?'), ('risque-suicidaire-aider-proche', 'Aider un proche qui pense au suicide'), ('usurpation-identite-que-faire', 'Usurpation d’identité'), ('gerer-stress-crise', 'Gérer le stress en situation de crise')])

# ---------------------------------------------------------------- 2. violences sexuelles
QUITTER = ('<a class="btn quitter noprint" href="https://meteofrance.com/" rel="noreferrer" data-quitter>Quitter vite cette page</a>\n'
           '<p class="quitter-p noprint">Le bouton rouge ouvre un site de météo à la place de cette page. Pensez à effacer l’historique de l’appareil après votre lecture.</p>\n')
guide('agression-sexuelle-viol-que-faire', rub='alerte', fil=[TOUS, ('numeros-urgence-france.html', 'Numéros d’urgence')], court='Viol, agression sexuelle', emoji='🤝', figure=QUITTER,
  T='Viol ou agression sexuelle : que faire, qui appeler ?', H='Viol ou agression sexuelle : que faire et qui peut vous aider ?',
  D='Se mettre à l’abri, voir un médecin, garder des preuves si vous le pouvez, porter plainte quand vous serez prêt : les repères et les numéros qui aident.',
  KW='viol que faire, agression sexuelle que faire, porter plainte pour viol, preuves après un viol, délai plainte viol, aider une victime, 3919, 114',
  LEAD='Ce qui s’est passé n’est pas votre faute. D’abord, mettez-vous à l’abri. En danger ou blessé, appelez le 17, le 15 ou le 112, ou SMS au 114. Voyez ensuite un médecin, à l’hôpital de votre choix. La plainte peut attendre.',
  ORG=['Service Public', MASEC],
  DO=['Mettez-vous à l’abri et prévenez une personne de confiance', 'Appelez le 17, le 15 ou le 112, ou SMS au 114', 'Voyez un médecin dès que possible', 'Si vous le pouvez, gardez vêtements et messages', 'Faites-vous accompagner, maintenant ou plus tard'],
  NO=['Ne vous reprochez rien : le responsable est l’auteur', 'Si possible, ne vous lavez pas avant d’avoir vu un médecin', 'Ne jetez pas les vêtements et ne les lavez pas', 'Ne renoncez pas aux soins ni à la plainte parce que du temps a passé'],
  SEC=[
   ('maintenant', 'De quoi avez-vous besoin maintenant ?', tb('Qui appeler', ['Votre situation', 'Que faire'], [
        ['Danger, auteur proche, blessure', 'Appelez le ' + N('17') + ', le ' + N('15') + ' ou le ' + N('112') + '.'],
        ['Vous ne pouvez pas parler, ou l’auteur est à côté', 'SMS au ' + S114 + '. Donnez votre nom, votre adresse exacte et ce qui arrive.'],
        ['Dans un train, un métro ou un bus SNCF ou RATP', 'Appelez le ' + N('3117') + ' ou envoyez un SMS au ' + L('sms:31177', '31177') + '.'],
        ['Vous voulez écrire à un policier ou un gendarme formé', L(TCHAT, 'Tchat officiel') + ', anonyme, jour et nuit. Vous pouvez effacer l’historique.'],
        ['Vous voulez être écouté et guidé', 'Le ' + N('3919') + ' (Violences Femmes Info), gratuit, jour et nuit. Ce n’est pas un numéro d’urgence.'],
        ['Vous voulez connaître vos droits', 'Le ' + N('116 006') + ', aide aux victimes, gratuit, tous les jours de 9 h à 20 h.'],
        ['La victime est un enfant', 'Danger : ' + N('17') + '. Conseil et signalement : ' + G('enfant-danger-maltraitance-119', 'le 119') + '.']])),
   ('soins', 'Pourquoi voir un médecin vite ?', P('D’abord pour vous. Vous pouvez aller à l’hôpital de votre choix, même sans blessure visible et même sans avoir porté plainte.', 'Dites ce qui s’est passé, avec vos mots, sans tout raconter si c’est trop dur. Demandez les traitements d’urgence contre les infections et contre une grossesse. Certains n’agissent que dans les premiers jours.', 'Vous pensez avoir été drogué ? Demandez au médecin des analyses : les traces disparaissent vite. Voyez le guide ' + G('soumission-chimique-que-faire', 'soumission chimique') + '.', 'Demandez un certificat médical et gardez tous vos papiers de soins.')),
   ('preuves', 'Comment garder des preuves, sans obligation ?', P('Vous n’avez pas à décider aujourd’hui. Ces gestes gardent la porte ouverte :')
      + ul(['gardez les vêtements portés au moment des faits, sans les laver ;', 'placez-les dans un sac propre, de préférence en papier ;', 'ne nettoyez pas les draps ou les objets concernés ;', 'gardez les SMS, courriels, photos et journaux d’appels ;', 'notez ce dont vous vous souvenez, avec l’heure et le lieu ;', 'notez les noms des personnes à qui vous en avez parlé.'])
      + P('Vous vous êtes déjà douché ou changé ? Voyez quand même un médecin. Les soins restent utiles, et une plainte reste possible.')),
   ('plainte', 'Comment se passe la plainte, maintenant ou plus tard ?', P('Vous pouvez aller dans le commissariat ou la gendarmerie de votre choix. Vous pouvez aussi écrire au procureur de la République. Aucun certificat médical n’est obligatoire.')
      + ul(['Venez avec qui vous voulez : un proche, une association, un avocat.', 'Vous pouvez demander une personne du même sexe, si c’est possible.', 'Des questions intimes vous seront posées : elles servent à qualifier les faits.', 'Apportez vos preuves, dont les vêtements en cas de viol.', 'Relisez le procès-verbal avant de le signer. Une copie vous est remise.', 'Vous pouvez donner l’adresse d’un tiers, avec son accord, à la place de la vôtre.'])
      + P('La police peut vous orienter vers une unité médico-judiciaire (UMJ), un service de l’hôpital qui examine les victimes. Les prélèvements d’un médecin légiste sont conservés 3 ans.', 'Un signalement par tchat n’est pas une plainte : il n’entraîne pas de poursuites.')),
   ('delais', 'Quels délais, et quelle aide pour payer ?', P('Pour un viol sur une personne majeure, vous avez <strong>20 ans</strong> après les faits pour porter plainte. Le viol est un crime, y compris au sein d’un couple.', 'Le silence ou l’absence de réaction ne valent pas consentement. Pour les autres violences sexuelles, et pour les mineurs, les règles sont différentes. Demandez-les à une association ou à un avocat.', 'Un avocat peut vous suivre tout au long de la procédure. Avec de faibles revenus, demandez l’aide juridictionnelle, qui prend en charge ses frais en tout ou partie.')),
   ('proche', 'Comment accompagner une victime ?', ul(['Croyez-la et dites-le-lui : « Ce n’est pas ta faute. »', 'Écoutez sans interroger sur les détails.', 'Évitez les « pourquoi » : ils sonnent comme un reproche.', 'Proposez une aide précise : l’accompagner à l’hôpital, garder les enfants, rester la nuit.', 'Laissez-la décider pour la plainte, à son rythme.', 'En cas de danger immédiat, appelez le ' + N('17') + '.'])
      + P('Vous pouvez aussi appeler le ' + N('116 006') + ' pour savoir comment l’aider. Prenez soin de vous : écouter un tel récit secoue.'))],
  FAQ=[('Et si l’auteur est mon conjoint ou un proche ?', 'C’est un viol ou une agression au même titre. La loi ne fait pas d’exception pour le couple. Si vous voulez partir, voyez comment préparer votre départ en sécurité, avec une association.'),
       ('Et si je ne me souviens pas de tout ?', 'Consultez et dites-le. Des trous de mémoire peuvent venir du choc ou d’un produit donné à votre insu. Racontez ce que vous savez, sans chercher à combler les vides.'),
       ('Je ne veux pas porter plainte : puis-je quand même être aidé ?', 'Oui. Les soins, l’écoute au 3919 et l’aide au 116 006 ne demandent aucune plainte. Gardez vos preuves si vous le pouvez, au cas où vous changeriez d’avis.'),
       ('Les faits sont anciens : est-ce trop tard ?', 'Pas pour être aidé : un médecin, un psychologue ou une association peuvent vous recevoir à tout moment. Pour la plainte, faites vérifier le délai, qui dépend des faits et de votre âge.')],
  SRC=[(SP + 'F1526', 'Service Public : viol commis sur une personne majeure (vérifié le 20 août 2026)'), (MS + 'fiches-pratiques/famille-et-aides-aux-victimes/comment-se-passe-depot-plainte-victime-violences-sexuelles-sexistes', 'Ma Sécurité : le dépôt de plainte pour violences sexuelles et sexistes (10 novembre 2026)'), (MS + 'orientation-police/victime-temoin-violence-sexuelle-sexiste', 'Ma Sécurité : victime ou témoin de violence sexuelle ou sexiste')],
  note='Informations pratiques, à jour à la date indiquée. Un médecin, une association d’aide aux victimes ou un avocat peut vous accompagner à chaque étape.',
  script='<script>document.querySelectorAll("[data-quitter]").forEach(function(a){a.addEventListener("click",function(e){e.preventDefault();location.replace(a.href)})})</script>\n',
  REL=[('soumission-chimique-que-faire', 'Soumission chimique : que faire ?'), ('porter-plainte-comment-faire', 'Comment porter plainte ?'), ('violences-conjugales-preparer-depart', 'Violences conjugales : préparer son départ'), ('enfant-danger-maltraitance-119', 'Enfant en danger : le 119'), ('gerer-stress-crise', 'Gérer le stress en situation de crise')])

# ---------------------------------------------------------------- 3. agression dans la rue
guide('agression-rue-victime-temoin-que-faire', rub='alerte', fil=[TOUS, ('numeros-urgence-france.html', 'Numéros d’urgence')], court='Agression', emoji='🆘',
  T='Agression dans la rue : que faire, victime ou témoin ?', H='Agression dans la rue ou les transports : que faire, victime ou témoin ?',
  D='Vous êtes agressé ou témoin : se mettre à l’abri, alerter au 17 ou au 3117, faire constater les blessures, garder les preuves et porter plainte.',
  KW='agression dans la rue que faire, témoin d’une agression, agression métro bus train, porter plainte coups, certificat médical agression, 3117, ITT',
  LEAD='Éloignez-vous vers un lieu éclairé et fréquenté, puis appelez le 17 ou le 112. Dans un train, un métro ou un bus, le 3117 ou le SMS au 31177 alerte aussi. Témoin, ne vous jetez pas dans la bagarre : alertez, restez à distance et aidez la victime.',
  ORG=['Service Public', MASEC],
  DO=['Mettez-vous à l’abri avant tout', 'Alertez au 17 ou au 112', 'Faites constater vos blessures par un médecin', 'Notez les faits et les noms des témoins', 'Portez plainte, avec vos preuves'],
  NO=['Ne poursuivez pas l’agresseur', 'Témoin, ne vous interposez pas si vous risquez d’être blessé', 'N’effacez ni les messages ni les images', 'N’attendez pas pour consulter : les marques s’effacent'],
  SEC=[
   ('alerter', 'Qui alerter, et comment ?', tb('Le bon contact', ['La situation', 'Que faire'], [
        ['Agression en cours', 'Appelez le ' + N('17') + ' ou le ' + N('112') + '.'],
        ['Personne blessée', 'Appelez le ' + N('15') + ' ou le ' + N('112') + '.'],
        ['Impossible de parler ou d’entendre', 'SMS au ' + S114 + '.'],
        ['Train, métro, RER, bus, gare (SNCF ou RATP)', 'Appelez le ' + N('3117') + ' ou SMS au ' + L('sms:31177', '31177') + '.'],
        ['Violence sexuelle ou sexiste', L(TCHAT, 'Tchat avec un policier ou un gendarme') + '. Voyez aussi ' + G('agression-sexuelle-viol-que-faire', 'viol ou agression sexuelle') + '.']])
      + P('Dites où vous êtes, combien de personnes sont en cause et si quelqu’un est blessé. Décrivez l’auteur : taille, vêtements, direction prise.', 'Le 0 800 112 112 s’affiche ensuite ? Décrochez : les secours vous rappellent avec ce numéro gratuit.')),
   ('abri', 'Comment vous protéger sur le moment ?', ul(['Cédez l’objet exigé plutôt que de risquer un coup.', 'Criez et demandez de l’aide à une personne précise.', 'Entrez dans un commerce, un café, un hall ouvert.', 'Dans les transports, rapprochez-vous du conducteur ou d’un agent.', 'La nuit, en bus, demandez la « descente à la demande » là où elle existe.'])),
   ('temoin', 'Vous êtes témoin : comment aider ?', P('Votre premier geste utile est d’alerter. N’attendez pas qu’un autre le fasse.')
      + ul(['Appelez le ' + N('17') + ', ou demandez à quelqu’un précis de le faire.', 'Allez vers la victime et parlez-lui, si c’est sans danger.', 'Mobilisez les personnes autour de vous.', 'Retenez le visage, les vêtements et la direction de l’agresseur.', 'Restez jusqu’à l’arrivée des secours et laissez votre nom à la victime.'])
      + P('Une personne saigne beaucoup ? ' + G('hemorragie-compression-garrot', 'Appuyez fort sur la plaie') + '. Elle ne répond plus mais respire ? Placez-la en ' + G('personne-inconsciente-position-laterale-securite', 'position latérale de sécurité') + '.')),
   ('preuves', 'Quelles preuves rassembler ?', ul(['Un certificat d’un médecin décrivant blessures et choc psychologique.', 'Des photos datées des marques et des objets abîmés.', 'Les noms et téléphones des témoins.', 'Les messages reçus de l’auteur, et vos enregistrements.', 'Les factures de ce qui a été cassé ou volé.'])
      + P('Demandez au médecin l’ITT, l’incapacité totale de travail. C’est la durée de gêne dans la vie courante, même sans emploi. Elle compte pour la peine.', 'Signalez les caméras proches : les images de la rue sont gardées un mois au maximum.')),
   ('plainte', 'Comment porter plainte ?', P('Allez au commissariat ou à la gendarmerie de votre choix, ou écrivez au procureur de la République. La police doit enregistrer votre plainte. Le courrier contient votre identité, le récit, les témoins, le préjudice et les preuves.', 'Auteur inconnu ? La plainte vise « X ». Un avocat n’est pas obligatoire. Un mineur peut déposer plainte, seul ou accompagné. Tout est détaillé dans le guide ' + G('porter-plainte-comment-faire', 'porter plainte') + '.')),
   ('peines', 'Que risque l’agresseur, et pour vous ?', P('La peine dépend surtout des conséquences pour la victime, mesurées par l’ITT, et des circonstances. Elle n’est pas la même si la victime est majeure ou mineure.', 'Vous pouvez vous constituer partie civile, c’est-à-dire demander une indemnisation au procès. La justice peut alors ordonner à l’auteur de vous indemniser.', 'Le harcèlement de rue est aussi puni : c’est l’outrage sexiste, passible d’une amende pouvant aller jusqu’à 3 750 €.'))],
  FAQ=[('Puis-je porter plainte pour des coups sans blessure ?', 'Oui. Des violences peuvent être punies même sans trace. Donnez les noms des témoins. Pour les faits les moins graves, le délai peut n’être que d’un an.'),
       ('Ai-je le droit de filmer une agression ?', 'Appelez d’abord les secours. Si vous filmez sans vous mettre en danger, remettez les images à la police. Ne les diffusez pas sur les réseaux sociaux.'),
       ('Je dors mal depuis les faits : est-ce normal ?', 'La peur, les images qui reviennent et le sommeil troublé sont fréquents après un choc. Parlez-en à un médecin. S’ils durent, demandez à voir un psychologue.'),
       ('Qui peut m’accompagner gratuitement ?', 'Le 116 006, numéro d’aide aux victimes, vous écoute et vous oriente. L’appel est gratuit, tous les jours de 9 h à 20 h.')],
  SRC=[(SP + 'F1524', 'Service Public : violences physiques ou psychologiques (vérifié le 7 août 2026)'), (MS + 'orientation-police/victime-temoin-violence-physique-verbale-psychologique', 'Ma Sécurité : victime ou témoin de violence'), (MS + 'fiches-pratiques/securite-routiere-et-transport/prevention-violences-sexuelles-sexistes-transports-en-commun', 'Ma Sécurité : violences dans les transports en commun (10 novembre 2026)'), ('https://www.cnil.fr/fr/la-videosurveillance-videoprotection-sur-la-voie-publique', 'Cnil : la vidéoprotection sur la voie publique'), ('https://www.justice.fr/je-suis-victime/116006', 'Justice.fr : le 116 006, numéro d’aide aux victimes')],
  REL=[('porter-plainte-comment-faire', 'Comment porter plainte ?'), ('agression-sexuelle-viol-que-faire', 'Viol ou agression sexuelle'), ('hemorragie-compression-garrot', 'Arrêter un saignement abondant'), ('telephone-vole-perdu-que-faire', 'Téléphone volé ou perdu'), ('gaz-lacrymogene-yeux-que-faire', 'Gaz lacrymogène dans les yeux')])

# ---------------------------------------------------------------- 4. papiers
ANTS_PERMIS = 'https://permisdeconduire.ants.gouv.fr/demarches-en-ligne/perte-ou-vol-de-permis'
ANTS_CG = 'https://immatriculation.ants.gouv.fr/demarches-en-ligne/refaire-votre-certificat-dimmatriculation'
guide('papiers-identite-perdus-voles-que-faire', rub='maison', fil=[TOUS, ('documents-identite-perdus-detruits-sinistre.html', 'Papiers après un sinistre')], court='Papiers perdus ou volés', emoji='🪪',
  T='Papiers perdus ou volés : que faire, dans quel ordre ?', H='Papiers d’identité perdus ou volés : que faire, dans quel ordre ?',
  D='Carte d’identité, passeport, permis, carte grise, carte Vitale : plainte en cas de vol, démarche pour chaque document et parade contre l’usurpation.',
  KW='carte d’identité perdue, papiers volés que faire, passeport perdu, permis de conduire volé, carte grise perdue, carte vitale perdue, portefeuille volé',
  LEAD='En cas de vol, portez plainte avant de demander un nouveau document. En cas de perte, vous la déclarerez en déposant votre demande de renouvellement. Une carte bancaire a disparu aussi ? Faites opposition tout de suite. Puis notez la date et le lieu de la disparition.',
  ORG=[MASEC, 'Service Public'],
  DO=['Faites opposition sur vos cartes bancaires', 'En cas de vol, portez plainte', 'Notez la date, le lieu et la liste des papiers', 'Refaites d’abord votre carte d’identité ou votre passeport', 'Surveillez comptes, courriers et messages'],
  NO=['Ne demandez pas de remplacement après un vol sans avoir porté plainte', 'N’utilisez plus un titre déclaré puis retrouvé', 'N’envoyez pas de copie de vos papiers sans raison sérieuse', 'Ne payez pas un site privé qui imite l’administration'],
  SEC=[
   ('document', 'Quelle démarche pour chaque document ?', tb('Document par document', ['Document', 'Que faire'], [
        ['Carte d’identité ou passeport', L('https://passeport.ants.gouv.fr/demarches-en-ligne', 'Pré-demande sur France Titres') + ', puis dépôt en mairie.'],
        ['Permis de conduire', L(ANTS_PERMIS, 'Déclaration et demande en ligne') + ' sur France Titres.'],
        ['Carte grise', L(ANTS_CG, 'Demande de duplicata') + ' sur France Titres, par le titulaire.'],
        ['Titre de séjour', 'Demande en ligne sur le site ' + L('https://administration-etrangers-en-france.interieur.gouv.fr/particuliers/#/', 'des étrangers en France (ANEF)') + '.'],
        ['Carte Vitale', 'Prévenez votre caisse et commandez une carte sur votre compte Ameli.'],
        ['Livret de famille', 'Demandez un second livret à la mairie.'],
        ['Carte électorale', 'Vous pouvez voter avec une pièce d’identité.']])),
   ('identite', 'Comment refaire sa carte d’identité ou son passeport ?', ul(['Après un vol, portez plainte et gardez le récépissé.', 'Faites la pré-demande en ligne sur France Titres.', 'Prenez rendez-vous dans une mairie qui délivre ces titres : beaucoup n’acceptent que sur rendez-vous.', 'Apportez les pièces demandées. Après une perte, déclarez-la à ce moment.'], 'ol')
      + P('Un voyage approche ? Vérifiez les délais avant de réserver et prenez rendez-vous sans tarder. Une carte d’identité refaite après perte ou vol se paie par un timbre fiscal de 25 € en métropole.')),
   ('vehicule', 'Permis et carte grise : que garder sur vous ?', P('Permis volé : le récépissé de plainte permet de conduire en France pendant 2 mois. Demandez vite le nouveau permis, qui prouve votre situation pendant le traitement du dossier.', 'Carte grise : gardez le document provisoire reçu lors de la demande. Sans carte grise en règle, un contrôle ou une vente du véhicule se complique. La voiture a disparu avec ? Voyez ' + G('voiture-volee-que-faire', 'voiture volée') + '.', 'Vos clés étaient avec vos papiers, et votre adresse aussi ? Envisagez de changer la serrure.')),
   ('usurpation', 'Comment éviter qu’on se serve de votre identité ?', P('Un papier volé peut servir à ouvrir un compte ou à signer un crédit à votre nom. Gardez la preuve de votre plainte ou de votre déclaration.')
      + ul(['Méfiez-vous des appels et messages inhabituels, même s’ils citent vos informations.', 'Ouvrez les courriers d’organismes que vous ne connaissez pas.', 'Détruisez les photocopies devenues inutiles.'])
      + P('À l’avenir, pour un dossier de location ou une inscription, utilisez le justificatif à usage unique de France Identité. Ce PDF prouve qui vous êtes sans montrer votre carte. Des démarches vous arrivent à votre nom ? Suivez le guide ' + G('usurpation-identite-que-faire', 'usurpation d’identité') + '.')),
   ('autres', 'Sinistre, enfant : quelles différences ?', P('Vos papiers ont brûlé ou pris l’eau, ou sont restés dans un logement évacué ? Voyez le guide ' + G('documents-identite-perdus-detruits-sinistre', 'papiers perdus après un sinistre') + ', avec les justificatifs acceptés sans domicile.', 'Pour un mineur, un parent ou le représentant légal fait les démarches.'))],
  FAQ=[('J’ai retrouvé ma carte après la déclaration : puis-je la garder ?', 'Non. Une fois la plainte pour vol déposée et le renouvellement demandé, l’ancien titre n’est plus valable. Remettez-le à l’administration, par exemple à la préfecture.'),
       ('Quelqu’un m’appelle en disant avoir mon portefeuille : que faire ?', 'Fixez un rendez-vous dans un lieu public, ou au commissariat. Ne payez rien et ne donnez aucun code. Une banque ou un policier ne demandent jamais votre code secret.'),
       ('Où chercher avant de déclarer la perte ?', 'Refaites votre trajet, appelez les lieux visités et le service des objets trouvés de la mairie. Dans les transports, contactez la compagnie.'),
       ('Que préparer pour la prochaine fois ?', 'Gardez une copie de chaque document dans un endroit protégé, loin des originaux. Elle aide à remplir la plainte, mais ne remplace pas le titre.')],
  SRC=[(MS + 'fiches-pratiques/famille-et-aides-aux-victimes/perte-ou-vol-documents-officiels-identite', 'Ma Sécurité : perte ou vol de documents d’identité (10 novembre 2026)'), (MS + 'orientation-police/perte-vol-carte-identite-passeport-permis-de-conduire-carte-grise', 'Ma Sécurité : remplacer un document perdu ou volé'), (SP + 'F21138', 'Service Public : que faire en cas de vol d’un véhicule ? (vérifié le 14 septembre 2026)')],
  REL=[('documents-identite-perdus-detruits-sinistre', 'Papiers perdus après un sinistre'), ('usurpation-identite-que-faire', 'Usurpation d’identité'), ('porter-plainte-comment-faire', 'Comment porter plainte ?'), ('fraude-carte-bancaire-que-faire', 'Fraude à la carte bancaire'), ('telephone-vole-perdu-que-faire', 'Téléphone volé ou perdu')])

# ---------------------------------------------------------------- 5. voiture volée
guide('voiture-volee-que-faire', rub='maison', fil=[TOUS, ('cambriolage-que-faire-demarches.html', 'Cambriolage')], court='Voiture volée', emoji='🚙',
  T='Voiture volée : que faire, et dans quel délai ?', H='Voiture, moto ou scooter volé : que faire, et dans quel délai ?',
  D='Fourrière à vérifier, appel au 17, plainte, déclaration à l’assurance sous 2 jours ouvrés au moins, indemnisation, véhicule retrouvé : la marche à suivre.',
  KW='voiture volée que faire, vol de voiture assurance délai, porter plainte vol véhicule, moto volée, scooter volé, voiture retrouvée après indemnisation, fourrière',
  LEAD='Vérifiez d’abord que le véhicule n’a pas été mis en fourrière. S’il a été volé, appelez le 17 pour le signaler, puis portez plainte sans attendre. Jusque-là, on peut vous demander des comptes. Prévenez ensuite votre assureur, dans le délai de votre contrat.',
  ORG=['Service Public', MASEC],
  DO=['Vérifiez la fourrière', 'Appelez le 17 pour signaler le vol', 'Portez plainte rapidement', 'Déclarez le vol à votre assureur', 'Rassemblez clés, carte grise et preuves'],
  NO=['Ne poursuivez pas le voleur', 'Ne touchez à rien dans un garage forcé', 'N’attendez pas pour porter plainte', 'Ne laissez pas passer le délai de votre assurance'],
  SEC=[
   ('situation', 'Que faire selon la situation ?', tb('Le premier geste', ['La situation', 'Que faire'], [
        ['Le vol est en cours ou vient de se produire', 'Appelez le ' + N('17') + '.'],
        ['La voiture n’est plus là', 'Vérifiez la fourrière auprès de la police ou de la mairie, puis portez plainte.'],
        ['Le vol a eu lieu dans un garage ou un local fermé', 'Ne touchez à rien avant les policiers ou les gendarmes, sauf urgence vitale.'],
        ['Le véhicule a un traceur GPS', 'Signalez-le à la police. N’allez pas le chercher vous-même.'],
        ['Un ami à qui vous l’avez prêté se le fait voler', 'Il peut signaler les faits, mais c’est à vous de porter plainte.'],
        ['Un enfant, un parent ou votre conjoint l’a pris sans accord', 'Pas de plainte possible pour vol entre ces proches, sauf conjoint séparé.']])),
   ('plainte', 'Pourquoi porter plainte vite, et comment ?', P('Avant l’enregistrement de la plainte, vous pouvez être mis en cause. Cela vaut pour les dégâts et infractions commis avec votre véhicule.', 'Allez au commissariat ou à la gendarmerie de votre choix. Si vous ne connaissez pas l’auteur, la ' + L(EN_LIGNE, 'plainte en ligne') + ' est possible. Demandez le récépissé et une copie.', 'La plainte inscrit le véhicule au fichier des véhicules volés. Elle bloque aussi toute nouvelle immatriculation.', 'Papiers volés en même temps ? Signalez la carte grise et le permis dans votre déclaration. Pour les documents d’assurance, demandez un récépissé. Voyez ' + G('papiers-identite-perdus-voles-que-faire', 'papiers perdus ou volés') + '.')),
   ('assurance', 'Comment déclarer le vol à l’assurance ?', P('Le délai figure dans votre contrat. Il ne peut pas être inférieur à <strong>2 jours ouvrés</strong> après le moment où vous apprenez le vol. Un jour ouvré est un jour habituellement travaillé.')
      + ul(['Envoyez la copie de la plainte et de la carte grise.', 'Joignez photos, témoignages et factures utiles.', 'Voiture volée chez vous ? Votre assurance habitation peut couvrir une porte de garage abîmée.'])
      + P('La garantie vol n’est pas obligatoire. Sans elle, l’assureur ne rembourse pas le véhicule. Déclarez quand même : cela vous protège si le voleur cause un accident.')),
   ('jamais', 'Que se passe-t-il si le véhicule n’est pas retrouvé ?', P('La perte est en général tenue pour définitive 30 jours après le vol ; vérifiez ce délai dans votre contrat. Vous pouvez alors demander l’indemnisation, contre remise des clés et de la carte grise.', 'La somme correspond à la valeur du véhicule sur le marché de l’occasion, sauf autre valeur prévue au contrat. Les objets laissés à bord ne sont pas couverts, sauf garantie spéciale.')),
   ('retrouve', 'Et si le véhicule est retrouvé ?', P('Retrouvé abîmé, avant indemnisation : l’assureur paie les frais de récupération justifiés ou acceptés d’avance. Il paie aussi les réparations, dans la limite de la valeur du contrat, moins la franchise.', 'Retrouvé après indemnisation : vous choisissez. Gardez l’argent et abandonnez le véhicule, ou reprenez-le et remboursez.', 'Sans serrure ou antivol forcé, l’assureur peut refuser, faute de preuve du vol. Montrer que vous avez toutes les clés aide si le véhicule n’est pas retrouvé. Témoignages et expertise comptent aussi.')),
   ('refus', 'L’assurance ne paie pas : quels recours ?', P('L’assureur peut refuser si vous avez laissé les clés sur le véhicule ou les portes ouvertes. Il peut aussi le faire si le contrat exclut le vol sans effraction. Demandez une réponse écrite et relisez vos garanties.', 'Sans indemnisation possible, la Commission d’indemnisation des victimes d’infractions (Civi) peut aider. Il faut que le vol ait des conséquences graves sur votre vie, avec des revenus sous un certain plafond.'))],
  FAQ=[('Et si on a volé seulement les roues ou la batterie ?', 'Ces vols de pièces sont souvent exclus. Les options ne sont souvent couvertes qu’après un vol dans un garage, avec effraction, escalade ou violence. Vérifiez votre contrat.'),
       ('On ne m’a volé que la plaque : est-ce grave ?', 'Oui, car un autre véhicule peut circuler avec votre numéro et vous valoir des amendes. Signalez le vol à la police ou à la gendarmerie et gardez le récépissé.'),
       ('Mon vélo a été volé : la démarche est-elle la même ?', 'Portez plainte aussi. Un vélo marqué d’un numéro unique figure dans un fichier que police et gendarmerie consultent. Cela aide à le rendre.'),
       ('Dois-je prévenir l’assureur si le voleur est jugé ?', 'C’est recommandé, au moins 10 jours avant l’audience. Envoyez une lettre recommandée avec accusé de réception, ou passez par un commissaire de justice.')],
  SRC=[(SP + 'F21138', 'Service Public : que faire en cas de vol d’un véhicule ? (vérifié le 14 septembre 2026)'), (SP + 'F2692', 'Service Public : assurance, indemnisation du vol d’un véhicule (vérifié le 25 février 2025)'), (MS + 'orientation-police/victime-vol-voiture-moto-scooter', 'Ma Sécurité : vol d’un véhicule immatriculé')],
  REL=[('porter-plainte-comment-faire', 'Comment porter plainte ?'), ('papiers-identite-perdus-voles-que-faire', 'Papiers perdus ou volés'), ('delit-de-fuite-que-faire', 'Délit de fuite'), ('porte-claquee-cle-perdue-que-faire', 'Porte claquée ou clé perdue'), ('cambriolage-que-faire-demarches', 'Que faire après un cambriolage ?')])

# ---------------------------------------------------------------- 6. animal perdu
ICAD = 'https://www.i-cad.fr/articles/'
MAIL = L('mailto:contact@i-cad.fr', 'contact@i-cad.fr')
guide('chien-chat-perdu-que-faire', rub='maison', fil=[TOUS, ('premiers-secours-chien-chat-urgence.html', 'Chien et chat en urgence')], court='Animal perdu', emoji='🐾',
  T='Chien ou chat perdu, trouvé ou volé : que faire ?', H='Chien ou chat perdu, trouvé ou volé : que faire ?',
  D='Déclarer la perte à I-CAD, prévenir fourrière et vétérinaires, diffuser une annonce, agir si vous trouvez un animal, porter plainte s’il est volé.',
  KW='chien perdu que faire, chat perdu, animal trouvé que faire, chien volé plainte, i-cad déclarer perdu, fourrière délai 8 jours, puce électronique',
  LEAD='Déclarez la perte sur le site d’I-CAD, le fichier national des chiens, chats et furets. Munissez-vous du numéro de puce ou de tatouage. Prévenez ensuite la fourrière, les vétérinaires et les refuges du secteur. Diffusez aussi une photo. S’il a été volé, portez d’abord plainte.',
  ORG=['I-CAD', 'Ministère de l’Agriculture'],
  DO=['Déclarez la perte à I-CAD', 'Appelez la mairie, la fourrière, les refuges et les vétérinaires', 'Diffusez une annonce avec photo', 'En cas de vol, portez plainte', 'Déclarez l’animal retrouvé'],
  NO=['Ne gardez pas chez vous un animal errant', 'Ne payez pas d’avance un inconnu qui dit l’avoir', 'N’attendez pas la fin du délai de fourrière pour appeler', 'Ne vous contentez pas d’une main courante après un vol'],
  SEC=[
   ('situation', 'Perdu, trouvé, volé : par où commencer ?', tb('Le premier geste', ['La situation', 'Que faire'], [
        ['Votre animal a disparu', 'Déclaration de perte à I-CAD, puis recherches autour de chez vous.'],
        ['Vous pensez qu’on l’a volé', 'Plainte, puis déclaration de vol à I-CAD.'],
        ['Vous avez trouvé un animal', 'Fourrière ou mairie, puis déclaration à I-CAD.'],
        ['Animal blessé', 'Appelez un vétérinaire. Voyez les ' + G('premiers-secours-chien-chat-urgence', 'premiers secours du chien et du chat') + '.'],
        ['Animal agressif ou sur la route', 'N’approchez pas. Prévenez la mairie, ou le ' + N('17') + ' s’il crée un danger.']])),
   ('perdu', 'Votre animal a disparu : que faire ?', ul(['Trouvez son numéro sur sa carte d’identification. Sinon, demandez-le à votre vétérinaire.', 'Sur ' + L('https://www.i-cad.fr', 'i-cad.fr') + ', ouvrez l’espace « Détenteur » et déclarez la perte. À la première connexion, utilisez le courriel donné au vétérinaire.', 'Prévenez voisins, commerçants, fourrière, refuges et vétérinaires.', 'Publiez une photo sur les réseaux sociaux et les groupes d’animaux perdus, comme Filalapat.', 'Consultez souvent les annonces d’animaux trouvés.'], 'ol')
      + P('Vous n’êtes pas enregistré comme détenteur ? Écrivez à ' + MAIL + ' avec vos nom, prénom, adresse et le numéro de l’animal. Cet enregistrement provisoire vaut 2 mois.')),
   ('trouve', 'Vous avez trouvé un animal : que faire ?', P('Il est interdit de garder un animal errant. Confiez-le à la fourrière, qui contacte le propriétaire s’il est identifié. La mairie vous indique laquelle.')
      + ul(['Cherchez un tatouage dans l’oreille ou à l’intérieur de la cuisse.', 'Sans tatouage, un vétérinaire, un refuge ou la fourrière peut lire la puce.', 'Avec le numéro, déclarez sur I-CAD que vous l’avez trouvé : vos coordonnées seront transmises au propriétaire.'])
      + P('I-CAD ne vous donnera pas le nom ni l’adresse du propriétaire. Pour une puce étrangère, le site Europetnet indique le pays d’enregistrement.')),
   ('fourriere', 'Combien de temps reste-t-il en fourrière ?', P('Le propriétaire a <strong>8 jours ouvrés et francs</strong> pour récupérer son animal : des jours travaillés, comptés en entier. Passé ce délai, l’animal est considéré comme abandonné et proposé à l’adoption.', 'Un animal non identifié amené en fourrière peut être euthanasié, ou stérilisé à la demande du maire. Appelez donc la fourrière dès le premier jour, puis rappelez.')),
   ('vole', 'Votre animal a été volé : que faire ?', ul(['Portez plainte au commissariat ou à la gendarmerie, et faites écrire « vol de l’animal ».', 'Écrivez à ' + MAIL + ' avec « Déclaration de vol » en objet.', 'Joignez le numéro de l’animal, sa race, vos coordonnées complètes et la copie de la plainte.'], 'ol')
      + P('La déclaration n’est enregistrée qu’avec un dossier complet. Elle sert à empêcher qu’on le cède et alerte les professionnels. Seul le détenteur inscrit, ou le propriétaire avec un justificatif, peut la faire.', 'Le vol d’un animal de compagnie est passible de 3 ans de prison et 45 000 € d’amende.')),
   ('avant', 'Comment augmenter les chances de le retrouver ?', P('L’identification est obligatoire : avant 4 mois pour un chien, avant 7 mois pour un chat né depuis 2012. Elle se fait par puce, les tatouages anciens restant valables. Un animal identifié a plus de chances d’être rendu.', 'Changez vos coordonnées sur I-CAD à chaque déménagement ou nouveau numéro, même pour des vacances. Et dès qu’il rentre, déclarez-le « retrouvé ».'))],
  FAQ=[('Combien de temps attendre avant de signaler un chat ?', 'N’attendez pas. La déclaration de perte est simple et vous pourrez signaler son retour. Vérifiez aussi les caves, garages et abris du voisinage, avec l’accord des voisins.'),
       ('Le numéro suffit-il à localiser mon animal ?', 'Non. La puce ne donne pas sa position. Elle permet de savoir à qui il est quand un professionnel la lit.'),
       ('Une personne réclame de l’argent pour me le rendre : que faire ?', 'Demandez une photo récente et un détail que l’annonce ne montre pas. N’envoyez rien d’avance. En cas de menace ou de doute, prévenez la police.'),
       ('L’animal trouvé n’est pas identifié : puis-je l’adopter ?', 'Pas directement. Il doit d’abord passer par la fourrière. Demandez-lui ensuite comment l’adoption peut se faire si personne ne le réclame.')],
  SRC=[(ICAD + 'animal_perdu', 'I-CAD : déclarer mon animal perdu'), (ICAD + 'animal_trouve', 'I-CAD : déclarer un animal trouvé'), (ICAD + 'animal-vole-demarches-vol', 'I-CAD : déclarer mon animal volé'), ('https://agriculture.gouv.fr/lidentification-des-animaux-de-compagnie-une-obligation-legale-qui-les-protege', 'Ministère de l’Agriculture : l’identification des animaux de compagnie (17 juin 2025)')],
  REL=[('premiers-secours-chien-chat-urgence', 'Premiers secours au chien et au chat'), ('porter-plainte-comment-faire', 'Comment porter plainte ?'), ('kit-urgence-animaux', 'Kit d’urgence pour animaux'), ('morsures-piqures-que-faire', 'Morsures et piqûres'), ('canicule-animaux-elevage-compagnie-protection', 'Canicule : protéger les animaux')])

# ---------------------------------------------------------------- 7. punaises de lit
ECOLO = 'https://www.ecologie.gouv.fr/politiques-publiques/punaises-lit-letat-vous-accompagne'
guide('punaises-de-lit-que-faire', rub='maison', fil=[TOUS, ('moisissures-logement-humide-decontamination.html', 'Logement sain')], court='Punaises de lit', emoji='🛏️',
  T='Punaises de lit : comment s’en débarrasser ?', H='Punaises de lit : comment s’en débarrasser sans se mettre en danger ?',
  D='Les reconnaître, les éliminer par la chaleur, le froid et l’aspirateur, choisir un professionnel, savoir qui prévenir entre locataire et propriétaire.',
  KW='punaises de lit que faire, se débarrasser des punaises de lit, traitement vapeur, piqûres punaises de lit, punaises locataire propriétaire, retour de voyage punaises',
  LEAD='Commencez sans insecticide. Aspirez le lit et ses abords, lavez le linge à plus de 60 °C, passez la vapeur à 120 °C au moins. Transportez le linge dans des sacs fermés. Locataire, prévenez vite le propriétaire. Si elles persistent, appelez un professionnel.',
  ORG=['Ministère de la Santé', 'Ministère de la Transition écologique'],
  DO=['Aspirez, puis jetez le sac bien emballé dehors', 'Lavez à plus de 60 °C ou passez au sèche-linge', 'Traitez recoins et tissus à la vapeur', 'Prévenez votre propriétaire ou votre syndic par écrit', 'Appelez un professionnel si elles persistent'],
  NO=['N’appliquez pas vous-même d’insecticide', 'N’utilisez pas de fumigène à dégoupiller', 'N’utilisez ni essence, ni alcool à brûler, ni flamme', 'Ne déposez pas matelas ou meubles infestés dans la rue', 'Ne déplacez pas le linge en vrac dans le logement'],
  SEC=[
   ('reconnaitre', 'Comment les reconnaître ?', P('Une punaise de lit adulte est brune, ovale, de la taille d’un pépin de pomme. Elle ne vole pas et ne saute pas. Elle pique surtout la nuit, puis se cache.')
      + ul(['des piqûres en ligne ou groupées, sur les bras, les jambes ou le dos ;', 'de petites taches noires sur le matelas, le sommier, les draps ou les murs ;', 'de longues traces de sang sur les draps.'])
      + P('Inspectez les coutures et fermetures du matelas, et derrière la tête de lit. Regardez aussi le canapé. Des piqûres seules ne suffisent pas à conclure.', 'Elles ne transmettent aucune maladie connue. Les piqûres partent en une dizaine de jours. Évitez de gratter et voyez un médecin si les démangeaisons durent. Une réaction avec gêne pour respirer ou gonflement du visage est une urgence : ' + N('15') + '.')),
   ('traiter', 'Comment les éliminer sans insecticide ?', ul(['Rangez et aspirez la pièce, avec l’embout fin dans les recoins.', 'Fermez le sac, mettez-le dans un sac plastique et jetez-le dans une poubelle dehors.', 'Brossez à sec coutures et recoins pour décoller les œufs.', 'Passez lentement un appareil à vapeur sur le lit, le canapé et leurs abords.', 'Bouchez les fissures, vissez les prises et recollez plinthes et papiers peints.'], 'ol')
      + P('Coupez le courant avant de toucher aux prises. N’envoyez pas de vapeur dans une prise ou un appareil électrique. La vapeur brûle : tenez les enfants à l’écart.')),
   ('linge', 'Que faire du linge et des objets ?', tb('Selon l’objet', ['Objet', 'Traitement'], [
        ['Linge et vêtements lavables', 'Machine à plus de 60 °C.'],
        ['Tissus non lavables', 'Sèche-linge au plus chaud, au moins 30 minutes.'],
        ['Linge fragile, petits objets', 'Congélateur à -20 °C, au moins 48 heures.'],
        ['Matelas, canapé, recoins', 'Vapeur à au moins 120 °C.'],
        ['Meuble ou matelas à jeter', 'Rendez-le inutilisable et portez-le en déchèterie, sans le vendre ni le donner.']])
      + P('Gardez le linge propre dans des sacs fermés jusqu’à la fin. Ne jetez pas tout par réflexe : déplacer des meubles peut propager les punaises.')),
   ('pro', 'Quand appeler un professionnel ?', P('Faites-le si les punaises reviennent malgré vos efforts. Les insecticides ne viennent qu’après, et sont réservés aux professionnels : mal utilisés, ils présentent des risques importants.')
      + ul(['Demandez un devis écrit et son protocole, c’est-à-dire les étapes prévues.', 'Vérifiez qu’il commence bien par les moyens sans insecticide.', 'S’il traite avec un insecticide, demandez son certificat Certibiocide en cours de validité.', 'Restez attentif 1 à 2 mois après son passage.'])
      + P('Méfiez-vous du démarchage et des prix annoncés sans visite. Un mélange de produits ou un produit acheté hors du circuit normal peut vous intoxiquer. En cas de malaise après un traitement, aérez, sortez et appelez un ' + G('intoxication-produits-menagers-centre-antipoison', 'centre antipoison') + ' ou le ' + N('15') + '.')),
   ('qui', 'Locataire ou propriétaire : qui doit agir ?', P('Le propriétaire qui loue doit remettre un logement décent, sans infestation de nuisibles. Pendant le bail, il doit faire les travaux nécessaires au maintien en état, hors réparations à la charge du locataire.', 'La répartition des frais d’un traitement peut donc se discuter. Prévenez-le par écrit dès la découverte, avec des photos. En cas de désaccord, demandez conseil à l’ADIL de votre département, qui informe gratuitement sur le logement.', 'En immeuble, alertez aussi le syndic : les logements voisins peuvent être touchés.')),
   ('voyage', 'Comment ne pas en ramener chez vous ?', ul(['À l’hôtel, posez la valise sur un porte-bagages inspecté, jamais sur le lit.', 'Vérifiez le matelas et la tête de lit avant de défaire vos affaires.', 'Au retour, lavez le linge à chaud, si possible à 60 °C, porté ou non.', 'Aspirez la valise et jetez aussitôt le sac, bien fermé.', 'Lavez ou congelez les vêtements d’occasion, et passez à la vapeur les meubles de récupération.']))],
  FAQ=[('Est-ce un manque de propreté ?', 'Non. Tout le monde peut en avoir. Elles voyagent dans les bagages et les vêtements. Un logement peu encombré permet seulement de les repérer et de les traiter plus vite.'),
       ('Peut-on les affamer en quittant la chambre ?', 'Non. Elles survivent plusieurs mois sans repas. Changer de chambre risque en plus de les emmener avec vous. Restez, et traitez le lit et ses abords.'),
       ('Faut-il prévenir les voisins ?', 'Oui, c’est conseillé. Les punaises peuvent se déplacer sur plusieurs mètres. Un traitement isolé échoue plus facilement si le logement voisin reste infesté.'),
       ('Que faire à l’hôtel ou en location de vacances ?', 'Prévenez l’accueil ou le loueur et photographiez les traces. Demandez un autre logement, puis traitez vos affaires avant de les rentrer chez vous.')],
  SRC=[('https://sante.gouv.fr/punaises-de-lit', 'Ministère de la Santé : punaises de lit (mis à jour le 24 novembre 2025)'), (ECOLO, 'Ministère de la Transition écologique : punaises de lit, l’État vous accompagne (mis à jour le 31 octobre 2025)')],
  REL=[('intoxication-produits-menagers-centre-antipoison', 'Intoxication : le centre antipoison'), ('produits-menagers-ne-jamais-melanger', 'Produits à ne jamais mélanger'), ('mites-alimentaires-charancons-proteger-stock', 'Mites et charançons'), ('arnaques-depannage-apres-sinistre', 'Arnaques au dépannage'), ('demarchage-domicile-arnaques-que-faire', 'Démarchage à domicile')])

# le gabarit recopie aussi la liste « Sources officielles » de la page qui lui sert de modèle : on l’ôte de nos sept pages
import os, re
from gabarit_guide import ROOT
for s in ('harcelement-scolaire-cyberharcelement-que-faire', 'agression-sexuelle-viol-que-faire', 'agression-rue-victime-temoin-que-faire', 'papiers-identite-perdus-voles-que-faire', 'voiture-volee-que-faire', 'chien-chat-perdu-que-faire', 'punaises-de-lit-que-faire'):
    f = os.path.join(ROOT, s + '.html'); t = open(f, encoding='utf-8').read()
    open(f, 'w', encoding='utf-8').write(re.sub(r'<section id="sources" class="src-off".*?</section>\n?', '', t, flags=re.S))
