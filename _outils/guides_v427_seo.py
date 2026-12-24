#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v427_seo : page d'aiguillage « arnaque, vol, agression : quelle démarche ».
Faits repris des guides du site et des pages officielles citées en SRC. À NE PAS RELANCER si la page a été corrigée depuis."""
from gabarit_guide import guide, tb, ul, L, P

SP = 'https://www.service-public.gouv.fr/particuliers/vosdroits/'
CYB = 'https://www.cybermalveillance.gouv.fr/tous-nos-contenus/fiches-reflexes/'
TOUS = ('tous-les-guides.html', 'Tous les guides')
def G(slug, texte): return L(slug + '.html', texte)
def N(n, lien=None): return L('tel:' + (lien or n.replace(' ', '')), n)
T_TETE = ['Ce qui vous arrive', 'Premier geste', 'Guide complet']
def T(titre, lignes): return tb(titre, T_TETE, lignes)

guide('arnaque-vol-agression-quelle-demarche', rub='alerte', fil=[TOUS, ('numeros-urgence-france.html', 'Numéros d’urgence')], court='Quelle démarche ?', emoji='🧭',
  T='Arnaque, vol, agression : quelle démarche faire ?', H='Arnaque, vol, agression : quelle démarche faire d’abord ?',
  D='Argent volé, compte piraté, cambriolage, violences : trouvez votre cas, le premier geste, le numéro à appeler et le guide à suivre.',
  KW='que faire arnaque, victime de vol que faire, agression que faire, quelle démarche, qui appeler victime, porter plainte quand',
  LEAD='En danger maintenant, appelez le 17 ou le 112, ou envoyez un SMS au 114 si vous ne pouvez pas parler. Argent en jeu : appelez votre banque tout de suite. Ensuite, trouvez votre cas dans le tableau : il donne le premier geste et le guide à suivre. Gardez toutes les preuves.',
  ORG=['Service Public', 'Cybermalveillance.gouv.fr'],
  DO=['Mettez-vous en sécurité avant toute démarche', 'Argent ou carte en jeu : appelez votre banque', 'Gardez messages, captures d’écran, factures et photos', 'Portez plainte et gardez le récépissé', 'Prévenez votre assurance sans attendre'],
  NO=['Ne payez pas un maître chanteur ni une rançon', 'Ne rappelez pas un numéro reçu par message ou affiché à l’écran', 'N’effacez pas les échanges qui prouvent les faits', 'Ne poursuivez pas seul un voleur ou un agresseur'],
  SEC=[
   ('tableau', 'Quel est votre cas ?', T('Argent, téléphone et internet', [
        ['Paiement par carte que vous n’avez pas fait', 'Faites opposition', G('fraude-carte-bancaire-que-faire', 'Fraude à la carte')],
        ['Faux conseiller de votre banque', 'Raccrochez, rappelez votre banque', G('faux-conseiller-bancaire-que-faire', 'Faux conseiller')],
        ['Virement vers un faux RIB', 'Appelez votre banque', G('faux-rib-virement-frauduleux-que-faire', 'Faux RIB')],
        ['Proche qui réclame de l’argent, voix étrange', 'Rappelez-le à son numéro habituel', G('arnaque-voix-clonee-ia-que-faire', 'Voix clonée')],
        ['Amour en ligne qui demande de l’argent', 'N’envoyez plus rien', G('arnaque-sentimentale-que-faire', 'Arnaque sentimentale')],
        ['SMS ou mail piégé, vous avez cliqué', 'Changez le mot de passe donné', G('hameconnage-sms-mail-que-faire', 'Hameçonnage')],
        ['Compte mail ou réseau social piraté', 'Changez le mot de passe depuis un appareil sain', G('compte-pirate-mail-reseaux-sociaux-que-faire', 'Compte piraté')],
        ['Écran bloqué avec un numéro à appeler', 'N’appelez pas ce numéro', G('faux-support-technique-ecran-bloque', 'Faux support')],
        ['Chantage avec des images intimes', 'Ne payez pas, coupez le contact', G('sextorsion-chantage-intime-que-faire', 'Sextorsion')],
        ['Harcèlement à l’école ou en ligne', 'Parlez à un adulte ou appelez le 3018', G('harcelement-scolaire-cyberharcelement-que-faire', 'Harcèlement')],
        ['Téléphone volé ou perdu', 'Verrouillez-le à distance', G('telephone-vole-perdu-que-faire', 'Téléphone volé')]])
      + T('Logement, voiture, personnes, papiers', [
        ['Cambriolage', 'N’entrez pas si un intrus est possible, appelez le 17', G('cambriolage-que-faire-demarches', 'Cambriolage')],
        ['Logement squatté', 'Prévenez la police, n’intervenez pas seul', G('logement-squatte-que-faire', 'Squat')],
        ['Location de vacances qui n’existe pas', 'Stoppez les paiements, appelez la banque', G('arnaque-location-logement-vacances', 'Fausse location')],
        ['Punaises de lit', 'Locataire : prévenez le propriétaire', G('punaises-de-lit-que-faire', 'Punaises de lit')],
        ['Voiture volée', 'Vérifiez la fourrière, puis portez plainte', G('voiture-volee-que-faire', 'Voiture volée')],
        ['Voiture heurtée par un conducteur qui fuit', 'Notez la plaque et cherchez des témoins', G('delit-de-fuite-que-faire', 'Délit de fuite')],
        ['Agression dans la rue', 'Mettez-vous à l’abri, appelez le 17', G('agression-rue-victime-temoin-que-faire', 'Agression')],
        ['Viol ou agression sexuelle', 'Appelez le 17 ou le 15, évitez de vous doucher', G('agression-sexuelle-viol-que-faire', 'Violences sexuelles')],
        ['Violences dans le couple', 'En danger, appelez le 17', G('violences-conjugales-familiales-urgence', 'Violences conjugales')],
        ['Papiers d’identité perdus ou volés', 'Volés : plainte avant de les refaire', G('papiers-identite-perdus-voles-que-faire', 'Papiers perdus')],
        ['Chien ou chat perdu', 'Identifié : déclarez la perte à l’I-CAD', G('chien-chat-perdu-que-faire', 'Animal perdu')]])),
   ('argent', 'Argent et banque : dans quel ordre agir ?', P('Appelez d’abord votre banque au numéro inscrit au dos de votre carte. Elle peut bloquer la carte et, pour un virement, tenter le retour des fonds.', 'Pour la carte, l’opposition se fait aussi au ' + N('0 892 705 705') + ', jour et nuit. Des achats en ligne faits avec votre carte se signalent sur le service ' + L(SP + 'R46526', 'Perceval') + '.', 'Quelqu’un se sert de votre nom pour un crédit ou un compte ? Lisez ' + G('usurpation-identite-que-faire', 'que faire en cas d’usurpation d’identité') + '.')),
   ('internet', 'Téléphone et internet : qui peut vous aider ?', P('Le site ' + L('https://17cyber.gouv.fr/', '17cyber.gouv.fr') + ' vous oriente et vous met en relation avec une aide. Pour une arnaque sur internet, la plainte peut se faire en ligne avec le service THESEE, ou sur place.', 'Une rançon s’affiche sur votre ordinateur ? Suivez les ' + G('cyberattaque-particulier-premiers-reflexes', 'réflexes face à un rançongiciel') + '. Vos données ont fuité ? Voyez ' + G('fuite-donnees-personnelles-que-faire', 'que faire après une fuite de données') + '.')),
   ('logement', 'Logement : que faire avant de toucher à quoi que ce soit ?', P('Après un cambriolage, laissez les lieux en l’état pour les constatations. Déclarez ensuite le sinistre à votre assurance habitation.', 'Pour des punaises de lit, évitez les insecticides courants : ils sont inefficaces et peuvent nuire à la santé. Le ' + N('0806 706 806') + ' informe sur la marche à suivre, au prix d’un appel local.')),
   ('voiture', 'Voiture : quels délais pour l’assurance ?', P('Voiture volée : le délai de déclaration figure dans votre contrat. Il est d’au moins 2 jours ouvrés. Le vol est en cours ou vient de se produire ? Appelez le ' + N('17') + '.', 'Après un accident avec blessé, protégez les lieux et appelez le ' + N('112') + '. Voyez ' + G('accident-route-que-faire', 'que faire en cas d’accident de la route') + '.')),
   ('violences', 'Violences : vers qui se tourner ?', P('En danger, appelez le ' + N('17') + ' ou le ' + N('112') + '. Après un viol, gardez vos vêtements et évitez de vous doucher. Ils peuvent garder des traces utiles.', 'Le ' + N('3919') + ' écoute les femmes victimes de violences et les témoins, à toute heure. Ce n’est pas un numéro d’urgence. Pour un enfant en danger, appelez le ' + N('119') + '.', 'Vous pensez avoir été drogué ? Voyez ' + G('soumission-chimique-que-faire', 'que faire en cas de soumission chimique') + '.')),
   ('papiers', 'Papiers et animaux : par où commencer ?', P('Papiers volés : portez plainte, puis demandez les nouveaux en mairie. Gardez le récépissé.', 'Animal identifié par puce ou tatouage : déclarez la perte à l’I-CAD, le fichier national. Prévenez aussi la mairie, qui indique la fourrière du secteur, et les vétérinaires voisins.')),
   ('numeros', 'Quels numéros appeler ?', tb('Les numéros utiles', ['Numéro', 'Pour quoi'], [
        [N('17'), 'Police ou gendarmerie, en urgence'], [N('112'), 'Urgence, partout en Europe'], [N('15'), 'Urgence médicale'],
        [L('sms:114', '114'), 'Urgence par SMS, si vous ne pouvez pas parler ou entendre'], [N('116 006'), 'Aide aux victimes, gratuit, tous les jours de 9 h à 20 h'],
        [N('3018'), 'Jeunes victimes de harcèlement et de violences numériques, tous les jours de 9 h à 23 h'], [N('3919'), 'Violences faites aux femmes, écoute'],
        [N('119'), 'Enfant en danger'], [L('https://17cyber.gouv.fr/', '17Cyber'), 'Aide en ligne après une cyberattaque ou une arnaque']])
      + P('Gardez aussi la liste des ' + G('numeros-urgence-france', 'numéros d’urgence en France') + '.')),
   ('plainte', 'Quand faut-il porter plainte ?', P('Portez plainte dès que vous êtes victime d’une infraction : vol, escroquerie, violences, menaces. N’attendez pas, les preuves disparaissent vite. La police et la gendarmerie doivent enregistrer votre plainte.', 'En ligne, c’est possible pour une atteinte à vos biens quand vous ne connaissez pas l’auteur. Le détail est dans ' + G('porter-plainte-comment-faire', 'comment porter plainte') + '.'))],
  FAQ=[('Victime d’une arnaque, qui appeler en premier ?', 'Votre banque, tout de suite, si vous avez payé ou donné vos codes, au numéro inscrit au dos de votre carte. Portez ensuite plainte et gardez les preuves.'),
       ('Quel numéro appeler quand on est victime ?', 'En danger : le 17 ou le 112, ou un SMS au 114. Pour être écouté et guidé après les faits : le 116 006, gratuit, tous les jours de 9 h à 20 h.'),
       ('Faut-il porter plainte même pour une petite somme ?', 'Vous pouvez porter plainte quel que soit le montant. Votre assurance ou votre banque peut vous demander le récépissé.')],
  SRC=[(SP + 'F1435', 'Service Public : porter plainte'), (SP + 'F34300', 'Service Public : vol d’un véhicule'), (SP + 'F1526', 'Service Public : viol sur une personne majeure'),
       (SP + 'F34124', 'Service Public : arnaque aux sentiments et chantage'), (SP + 'F24029', 'Service Public : perte d’un animal'),
       ('https://lannuaire.service-public.gouv.fr/centres-contact/R2948', 'Service Public : le 3018'), (CYB + 'arnaques-au-faux-support-technique', 'Cybermalveillance.gouv.fr : faux support technique'),
       ('https://stop-punaises.gouv.fr/information', 'Stop punaises (service public) : informations')],
  REL=[('porter-plainte-comment-faire', 'Porter plainte : sur place, en ligne, par courrier'), ('numeros-urgence-france', 'Numéros d’urgence en France'), ('fraude-carte-bancaire-que-faire', 'Fraude à la carte bancaire'), ('cambriolage-que-faire-demarches', 'Que faire après un cambriolage ?'), ('cyberattaque-particulier-premiers-reflexes', 'Rançongiciel : les premiers réflexes')])
