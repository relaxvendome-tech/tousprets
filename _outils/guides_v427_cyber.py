#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v427_cyber : compte piraté, sextorsion, faux support technique, faux RIB, arnaque à la location, arnaque sentimentale.
Brouillons d'une autre IA (Qwen), réécrits ici ; les faits viennent des pages officielles citées en SRC (et, pour 17Cyber, de nos guides).
À NE PAS RELANCER : les pages ont été corrigées depuis."""
from gabarit_guide import guide, tb, ul, L, P

CM = 'https://www.cybermalveillance.gouv.fr/tous-nos-contenus/'
FR = CM + 'fiches-reflexes/'
SEC_ = 'https://www.masecurite.interieur.gouv.fr/fr/'
TOUS = ('tous-les-guides.html', 'Tous les guides')
CYBER = 'Cybermalveillance.gouv.fr'
MASEC = 'Ma Sécurité (ministère de l’Intérieur)'
THESEE = L(SEC_ + 'demarches-en-ligne/thesee-arnaques-internet-plainte-en-ligne', 'THESEE')
CYBER17 = L('https://17cyber.gouv.fr/', '17Cyber')
SRC17 = ('https://17cyber.gouv.fr/', '17Cyber : assistance en ligne aux victimes')
PLAINTE = L('porter-plainte-comment-faire.html', 'porter plainte')
T116 = L('tel:116006', '116 006')
T3018 = L('tel:3018', '3018')
INFO = L('tel:0805805817', '0 805 805 817')
AIDE_VICTIMES = 'France Victimes vous accompagne gratuitement au ' + T116 + ', 7 jours sur 7, de 9 h à 19 h.'
AIDE_INFO = 'Info Escroqueries conseille gratuitement au ' + INFO + '. La ligne ouvre du lundi au vendredi, de 9 h à 18 h 30.'
ECRIT = 'Vous pouvez aussi écrire au procureur de la République, au tribunal judiciaire.'

# ---------------------------------------------------------------- 1. compte piraté
guide('compte-pirate-mail-reseaux-sociaux-que-faire', rub='technologiques', fil=[TOUS, ('hameconnage-sms-mail-que-faire.html', 'Hameçonnage')], court='Compte piraté', emoji='🔓',
  T='Compte mail ou réseau social piraté : que faire ?', H='Compte mail ou réseau social piraté : comment reprendre la main ?',
  D='Mot de passe refusé, messages envoyés à votre place ? Récupérez votre compte, chassez l’intrus, prévenez vos proches et portez plainte si besoin.',
  KW='compte piraté que faire, boîte mail piratée, compte facebook piraté, instagram piraté, whatsapp piraté, récupérer un compte volé',
  LEAD='Vous pouvez encore vous connecter ? Changez tout de suite le mot de passe, puis fermez les sessions inconnues. Mot de passe refusé ? Demandez sa réinitialisation au service concerné et signalez le piratage. Changez aussi ce mot de passe partout où vous l’utilisiez. Prévenez vos proches : l’intrus peut leur écrire en votre nom.',
  ORG=[CYBER, MASEC],
  DO=['Changez le mot de passe, ou demandez sa réinitialisation', 'Fermez les appareils et sessions que vous ne connaissez pas', 'Vérifiez le numéro et l’adresse de secours du compte', 'Activez la double authentification', 'Prévenez vos contacts, et votre banque si nécessaire'],
  NO=['Ne gardez pas l’ancien mot de passe sur d’autres sites', 'N’effacez pas les traces avant d’avoir fait des captures d’écran', 'Ne donnez à personne un mot de passe ou un code reçu', 'Ne supposez pas que changer le mot de passe suffit'],
  SEC=[
   ('signes', 'Comment savoir si votre compte est piraté ?', P('Le piratage passe souvent inaperçu. Un seul de ces signes justifie de vérifier :')
      + ul(['votre mot de passe est refusé ;', 'des messages partent de chez vous sans que vous les ayez écrits ;', 'des proches reçoivent des demandes étranges en votre nom ;', 'une alerte signale une connexion depuis un appareil ou un lieu inconnu ;', 'vos informations ou vos réglages ont changé ;', 'des publications apparaissent ou disparaissent sans vous.'])),
   ('cas', 'Que faire selon votre situation ?', tb('Le bon geste selon le cas', ['Votre situation', 'Que faire'], [
        ['Vous pouvez encore vous connecter', 'Nouveau mot de passe, sessions inconnues fermées, double authentification.'],
        ['Votre mot de passe est refusé', 'Contactez le service pour signaler le piratage et réinitialiser le mot de passe.'],
        ['Un numéro ou une adresse de secours inconnus apparaissent', 'Faites une capture d’écran, puis supprimez-les.'],
        ['Des achats ou des publications ont été faits', 'Gardez des preuves, puis faites-les supprimer ou annuler.'],
        ['Vos données bancaires étaient sur le compte', 'Prévenez votre banque et surveillez vos comptes. Faites opposition au besoin.']])
      + P('Le service peut vous demander plusieurs justificatifs. La récupération prend parfois plusieurs jours, voire plusieurs semaines. Les réseaux sociaux n’ont aucune obligation contractuelle de répondre vite.')),
   ('nettoyer', 'Comment chasser l’intrus pour de bon ?', ul(['Choisissez un mot de passe solide, d’au moins 12 caractères, utilisé nulle part ailleurs.', 'Ouvrez l’historique des connexions. Déconnectez chaque appareil inconnu.', 'Activez la double authentification : un second code sera demandé à chaque nouvel appareil.', 'Contrôlez le numéro de téléphone et l’adresse mail de récupération.', 'Vérifiez la liste de vos contacts et vos publications récentes.'], 'ol')
      + P('Sans la déconnexion des sessions, l’intrus peut rester sur le compte, même après le nouveau mot de passe.')),
   ('mail', 'Boîte mail piratée : que vérifier en plus ?', P('Regardez les règles de filtrage et de redirection dans les réglages. L’intrus peut s’y envoyer une copie de vos messages. Supprimez les règles inconnues après une capture d’écran.', 'Votre boîte mail ouvre la porte aux autres comptes, grâce aux liens « mot de passe oublié ». Changez leurs mots de passe si vous les réutilisiez ou les gardiez dans vos messages.', 'Des copies de vos papiers d’identité s’y trouvaient ? Surveillez tout signe d’' + L('usurpation-identite-que-faire.html', 'usurpation d’identité') + ', comme un crédit ouvert à votre nom.')),
   ('plainte', 'Faut-il porter plainte, et où ?', P('Selon le préjudice subi, vous pouvez ' + PLAINTE + ' au commissariat ou à la gendarmerie. ' + ECRIT, 'Le pirate vous réclame de l’argent, ou essaie d’escroquer vos contacts en votre nom ? Le service en ligne ' + THESEE + ' reçoit aussi votre plainte.', CYBER17 + ' propose en ligne un diagnostic et une assistance gratuits. ' + AIDE_INFO, AIDE_VICTIMES)),
   ('eviter', 'Comment éviter un nouveau piratage ?', ul(['Un mot de passe différent pour chaque site.', 'La double authentification partout où elle existe.', 'Les mises à jour de vos appareils, sans attendre.', 'Aucun code ni mot de passe donné par message ou au téléphone.', 'Pas de connexion à vos comptes sur un ordinateur ou un Wi-Fi public.'])
      + P('Méfiez-vous des messages qui réclament vos identifiants : c’est l’' + L('hameconnage-sms-mail-que-faire.html', 'hameçonnage') + ', un faux message qui imite un service connu.'))],
  FAQ=[('Changer le mot de passe suffit-il ?', 'Non. L’intrus peut rester connecté, ou avoir ajouté son propre numéro de secours. Fermez les sessions et contrôlez les réglages.'),
       ('Un ami me demande de l’argent par message : que faire ?', 'Ne payez rien. Appelez-le à son numéro habituel. Son compte est peut-être entre les mains d’un pirate.'),
       ('Comment l’intrus a-t-il eu mon mot de passe ?', 'Il a pu exploiter un mot de passe trop simple ou déjà volé ailleurs. Un faux message ou un virus sont d’autres pistes.'),
       ('Puis-je vérifier mes connexions avant tout problème ?', 'Oui, si le service le permet. Regardez de temps en temps la date et l’heure de la dernière connexion.')],
  SRC=[(FR + 'piratage-de-compte', 'Cybermalveillance.gouv.fr : le piratage de compte'), (CM + 'actualites/que-faire-en-cas-de-piratage-de-boite-mail', 'Cybermalveillance.gouv.fr : boîte mail piratée'), (CM + 'actualites/que-faire-en-cas-de-piratage-de-compte-sur-les-reseaux-sociaux', 'Cybermalveillance.gouv.fr : compte de réseau social piraté'), (SEC_ + 'fiches-pratiques/numerique/comment-bien-securiser-ses-comptes-reseaux-sociaux', 'Ma Sécurité : sécuriser ses comptes sur les réseaux sociaux (10 novembre 2026)'), SRC17],
  REL=[('hameconnage-sms-mail-que-faire', 'Hameçonnage par SMS ou mail'), ('usurpation-identite-que-faire', 'Usurpation d’identité'), ('fuite-donnees-personnelles-que-faire', 'Fuite de données personnelles'), ('sextorsion-chantage-intime-que-faire', 'Chantage aux images intimes'), ('porter-plainte-comment-faire', 'Comment porter plainte ?')])

# ---------------------------------------------------------------- 2. sextorsion
guide('sextorsion-chantage-intime-que-faire', rub='technologiques', fil=[TOUS, ('hameconnage-sms-mail-que-faire.html', 'Hameçonnage')], court='Chantage intime', emoji='🛡️',
  T='Sextorsion : menace de diffuser vos images, que faire ?', H='Sextorsion : on menace de diffuser des images intimes, que faire ?',
  D='Quelqu’un menace de montrer des photos ou vidéos intimes ? Ne payez pas, coupez le contact, gardez les preuves. Aide au 3018 et plainte en ligne.',
  KW='sextorsion que faire, chantage à la webcam, chantage photo intime, mail piratage webcam bitcoin, 3018, adolescent victime de chantage',
  LEAD='Ne payez pas et n’envoyez aucune autre image. Faites des captures d’écran des menaces, puis bloquez la personne et cessez de répondre. Vous n’avez pas à rester seul : le 3018 écoute et peut aider à faire retirer des contenus. En danger immédiat, appelez le 17. Vous pouvez porter plainte.',
  ORG=[CYBER, MASEC],
  DO=['Faites des captures d’écran des messages et du profil', 'Bloquez la personne et ne répondez plus', 'Limitez qui voit vos comptes et vos listes d’amis', 'Parlez-en à quelqu’un de confiance, ou appelez le 3018', 'Portez plainte'],
  NO=['Ne payez pas, même une petite somme', 'N’envoyez aucune autre photo ou vidéo', 'Ne négociez pas, ne discutez pas', 'N’effacez pas les échanges avant d’avoir gardé des preuves'],
  SEC=[
   ('gestes', 'Que faire tout de suite ?', P('La sextorsion est un chantage avec des images intimes, vraies ou truquées. La personne qui menace est la seule fautive.')
      + ul(['Faites des captures d’écran : menaces, nom d’utilisateur, profil, demande d’argent.', 'Bloquez la personne sur les messageries et les réseaux sociaux.', 'Ne répondez plus, même si les menaces montent. Chaque réponse l’encourage à insister.', 'Réglez vos comptes pour que seuls vos contacts voient vos informations.', 'Prévenez discrètement les proches qu’elle pourrait contacter. Demandez-leur de ne rien ouvrir ni partager.'], 'ol')
      + P('Appelez le ' + L('tel:17', '17') + ' ou le ' + L('tel:112', '112') + ' si quelqu’un est en danger immédiat. Des idées noires ? Le ' + L('tel:3114', '3114') + ' répond jour et nuit : voyez aussi ' + L('risque-suicidaire-aider-proche.html', 'aider une personne en détresse') + '.')),
   ('payer', 'Pourquoi ne faut-il pas payer ?', P('Un premier paiement ne suffit généralement pas. La personne en réclame d’autres, et rien ne garantit que le chantage s’arrête. Des images envoyées sous la contrainte servent ensuite à exiger davantage.', 'Vous avez déjà payé ? Contactez vite votre banque pour tenter d’annuler l’opération. Gardez la trace du paiement et arrêtez là.')),
   ('cas', 'Que faire selon la menace ?', tb('Votre situation et le bon geste', ['Votre situation', 'Que faire'], [
        ['Une rencontre en ligne a tourné au chantage', 'Captures d’écran, blocage, comptes verrouillés, plainte.'],
        ['Un mail affirme avoir piraté votre webcam', 'Ne répondez pas, ne payez pas. Gardez le message.'],
        ['Le mail cite un de vos vrais mots de passe', 'Changez-le partout où vous l’utilisez.'],
        ['Un de vos comptes a été piraté', 'Reprenez la main : voyez ' + L('compte-pirate-mail-reseaux-sociaux-que-faire.html', 'compte piraté') + '.'],
        ['Des images sont déjà en ligne', 'Demandez leur suppression au site et appelez le ' + T3018 + '.']])),
   ('webcam', 'Un mail dit vous avoir filmé : est-ce vrai ?', P('Le message qui annonce un piratage de votre webcam est une escroquerie pour faire peur. L’auteur prétend avoir pris le contrôle de votre ordinateur. Il réclame souvent une rançon en cryptomonnaie.', 'Il peut afficher votre propre adresse comme expéditeur, ou un mot de passe sorti d’une ' + L('fuite-donnees-personnelles-que-faire.html', 'fuite de données') + '. Selon Cybermalveillance.gouv.fr, aucune mise à exécution de ces menaces n’a été démontrée.', 'Vous pouvez porter plainte. Masquez votre webcam quand vous ne l’utilisez pas, et gardez vos appareils à jour.')),
   ('mineur', 'Comment aider un enfant ou un adolescent ?', P('Dites-lui d’abord qu’il reste une victime et qu’il n’a rien à se reprocher. Restez calme : la peur d’être grondé pousse au silence.')
      + ul(['Faites cesser tout échange avec la personne.', 'Désactivez les comptes utilisés pour ces échanges, sans les supprimer.', 'Gardez les messages, le nom du profil et les captures d’écran.', 'Si de l’argent est parti, essayez d’annuler le paiement avant son encaissement.', 'Déposez plainte au commissariat ou à la gendarmerie.'])
      + P('Appelez le ' + T3018 + ' : ce service écoute de façon anonyme les victimes de violences en ligne. Un policier ou un gendarme peut aussi conseiller par tchat, 24 heures sur 24. L’accès figure sur la ' + L(SEC_ + 'fiches-pratiques/mineurs/dis-non-sextorsion', 'page Ma Sécurité') + '.')),
   ('retrait', 'Comment faire retirer des images ?', ul(['Signalez le contenu au site ou au réseau social qui le publie.', 'Appelez le ' + T3018 + ' : il peut intervenir auprès des réseaux sociaux.', 'Demandez aux moteurs de recherche de ne plus afficher la page. C’est le déréférencement.', 'Le site ne répond pas sous un mois ? Saisissez la Cnil, l’autorité qui protège les données personnelles.'])
      + P('Le 3018 est gratuit, anonyme et confidentiel, 7 jours sur 7, de 9 h à 23 h. Il répond aussi par tchat sur ' + L('https://3018.fr/', '3018.fr') + '.')),
   ('plainte', 'Où porter plainte et qui peut vous aider ?', P('Vous pouvez ' + PLAINTE + ' au commissariat, à la gendarmerie ou par écrit au procureur de la République. La plainte en ligne ' + THESEE + ' convient aussi à la sextorsion.', AIDE_VICTIMES, AIDE_INFO + ' ' + CYBER17 + ' propose aussi un diagnostic et une assistance en ligne.', 'La loi punit le chantage. Pour la sextorsion, la peine citée va jusqu’à 7 ans de prison et 100 000 € d’amende.'))],
  FAQ=[('Peut-on me faire chanter sans que j’aie envoyé d’image ?', 'Oui. La menace peut reposer sur des images volées dans un compte piraté, ou sur un montage avec votre visage. Elle peut aussi être un pur mensonge.'),
       ('Dois-je supprimer mes réseaux sociaux ?', 'Non, ce n’est pas nécessaire. Restreignez leur visibilité. Supprimer un compte peut effacer des preuves utiles.'),
       ('Faut-il porter plainte si les menaces ont cessé ?', 'Vous pouvez le faire. Gardez dans tous les cas les preuves : la menace peut revenir.'),
       ('Comment prévenir ce chantage ?', 'Méfiez-vous d’un inconnu qui veut vite passer sur une autre application. Sur une image intime, rien ne devrait permettre de vous reconnaître.')],
  SRC=[(FR + 'sextorsion', 'Cybermalveillance.gouv.fr : la sextorsion'), (FR + 'chantage-a-lordinateur-ou-a-la-webcam-pretendus-pirates', 'Cybermalveillance.gouv.fr : chantage à la webcam prétendue piratée'), (SEC_ + 'fiches-pratiques/mineurs/dis-non-sextorsion', 'Ma Sécurité : dis non à la sextorsion (10 novembre 2026)'), SRC17],
  REL=[('harcelement-scolaire-cyberharcelement-que-faire', 'Harcèlement scolaire et cyberharcèlement'), ('compte-pirate-mail-reseaux-sociaux-que-faire', 'Compte mail ou réseau social piraté'), ('arnaque-sentimentale-que-faire', 'Arnaque sentimentale'), ('porter-plainte-comment-faire', 'Comment porter plainte ?'), ('enfant-danger-maltraitance-119', 'Enfant en danger : le 119')])

# ---------------------------------------------------------------- 3. faux support technique
guide('faux-support-technique-ecran-bloque', rub='technologiques', fil=[TOUS, ('hameconnage-sms-mail-que-faire.html', 'Hameçonnage')], court='Faux support technique', emoji='🖥️',
  T='Écran bloqué avec un numéro à appeler : que faire ?', H='Faux support technique : votre écran est bloqué, que faire ?',
  D='Une alerte affole votre écran et donne un numéro ? N’appelez pas. Fermez la page, redémarrez, et réagissez vite si vous avez déjà payé.',
  KW='écran bloqué numéro à appeler, faux support technique microsoft, alerte virus ordinateur bloqué, arnaque support informatique, anydesk arnaque',
  LEAD='N’appelez pas le numéro affiché. Ce message n’est pas une alerte de votre ordinateur : c’est une page internet piégée. Essayez la touche Échap ou F11 pour quitter le plein écran, puis fermez la fenêtre. Si elle résiste, redémarrez l’ordinateur. Vous avez déjà payé ? Appelez votre banque sans attendre.',
  ORG=[CYBER],
  DO=['Photographiez l’écran et le numéro affiché', 'Quittez le plein écran avec Échap ou F11', 'Fermez la fenêtre, ou redémarrez l’ordinateur', 'Retirez le logiciel de prise en main à distance installé', 'Prévenez votre banque si vous avez payé'],
  NO=['N’appelez pas le numéro affiché', 'Ne laissez pas un inconnu prendre la main sur votre ordinateur', 'Ne payez ni dépannage, ni logiciel, ni abonnement', 'Ne montrez pas vos comptes bancaires à un « technicien »'],
  SEC=[
   ('fermer', 'Comment débloquer l’écran ?', ul(['Prenez une photo de l’écran : elle servira de preuve.', 'Appuyez sur la touche Échap (Esc) ou sur F11.', 'Fermez la fenêtre de fausse alerte.', 'Si rien ne répond, redémarrez l’ordinateur.'], 'ol')
      + P('L’alerte revient ? Videz le cache du navigateur et supprimez les cookies, ces petits fichiers laissés par les sites. Remettez ensuite les réglages par défaut. Vous n’y arrivez pas ? Faites-vous aider par un professionnel.', 'Au travail, prévenez tout de suite le service informatique.')),
   ('reconnaitre', 'Comment reconnaître l’arnaque ?', ul(['Des couleurs criardes, parfois une sirène, et un message angoissant.', 'On annonce un virus ou la perte prochaine de vos fichiers.', 'Un numéro est à appeler d’urgence, au nom de Microsoft, Apple ou Google.', 'Un « technicien » vous téléphone sans que vous ayez rien demandé.'])
      + P('<strong>Aucun support officiel ne vous demande d’appeler à la suite d’une alerte de ce type.</strong> La page piégée apparaît souvent après un clic sur une publicité, un lien sponsorisé ou un mail.')),
   ('cas', 'Vous avez appelé : que faire selon le cas ?', tb('Votre situation et le bon geste', ['Votre situation', 'Que faire'], [
        ['Vous avez seulement appelé', 'Raccrochez, ne répondez plus à ses relances.'],
        ['Il a pris la main sur l’ordinateur', 'Désinstallez le logiciel utilisé, puis changez tous vos mots de passe.'],
        ['Vous avez donné votre numéro de carte', 'Faites ' + L('fraude-carte-bancaire-que-faire.html', 'opposition') + ' sans délai.'],
        ['Un paiement apparaît sur votre compte', 'Demandez le remboursement à votre banque en expliquant l’arnaque.'],
        ['Vous avez payé par virement', 'Appelez votre banque pour demander son annulation.'],
        ['On vous dit que vos comptes bancaires sont piratés', 'Raccrochez et appelez vous-même votre banque.']])),
   ('nettoyer', 'Comment nettoyer un ordinateur contrôlé à distance ?', P('Coupez la connexion internet. Désinstallez le programme de prise en main à distance, par exemple AnyDesk, TeamViewer ou ConnectWise. Retirez aussi les logiciels que la personne a fait installer.', 'Lancez une analyse complète avec votre antivirus. Changez vos mots de passe, de préférence depuis un autre appareil. Notre guide ' + L('compte-pirate-mail-reseaux-sociaux-que-faire.html', 'compte piraté') + ' détaille la suite.')),
   ('plainte', 'Comment porter plainte et signaler ?', P('Allez ' + PLAINTE + ' au commissariat ou à la gendarmerie. ' + ECRIT, 'Rassemblez la photo de l’écran, le numéro appelé, les factures, les messages et vos relevés bancaires. Notez l’heure des faits et le nom du logiciel utilisé. La banque pourra réclamer la copie de votre plainte.', 'Signalez aussi les faits à l’entreprise dont le nom a été copié. ' + CYBER17 + ' propose un diagnostic et une assistance en ligne. ' + AIDE_INFO, AIDE_VICTIMES)),
   ('eviter', 'Comment ne plus tomber dessus ?', ul(['Mettez à jour le système et le navigateur.', 'Gardez un antivirus à jour.', 'Méfiez-vous des publicités et des premiers résultats sponsorisés.', 'Évitez les sites de films ou de logiciels piratés.', 'Sauvegardez régulièrement vos fichiers.']))],
  FAQ=[('Mon ordinateur est-il vraiment infecté ?', 'L’alerte elle-même n’est qu’une page internet. Après l’avoir fermée, une analyse antivirus vous permet de vérifier.'),
       ('La société m’a envoyé une facture : est-elle valable ?', 'Une facture d’apparence officielle fait partie de l’arnaque. Gardez-la comme preuve et montrez-la à votre banque.'),
       ('On m’a fait signer un abonnement : que faire ?', 'Gardez le contrat. Certains portent sur un ou deux ans, parfois bien plus. Prévenez votre banque et portez plainte.'),
       ('Et si l’escroc menace d’effacer mes fichiers ?', 'Ne payez pas. Coupez le contact et la connexion internet, gardez les preuves, puis portez plainte.')],
  SRC=[(FR + 'arnaques-au-faux-support-technique', 'Cybermalveillance.gouv.fr : l’arnaque au faux support technique'), (CM + 'actualites/comment-reagir-en-cas-darnaque-au-faux-support-technique', 'Cybermalveillance.gouv.fr : comment réagir au faux support technique'), SRC17],
  REL=[('faux-conseiller-bancaire-que-faire', 'Faux conseiller bancaire'), ('fraude-carte-bancaire-que-faire', 'Fraude à la carte bancaire'), ('compte-pirate-mail-reseaux-sociaux-que-faire', 'Compte mail ou réseau social piraté'), ('hameconnage-sms-mail-que-faire', 'Hameçonnage par SMS ou mail'), ('porter-plainte-comment-faire', 'Comment porter plainte ?')])

# ---------------------------------------------------------------- 4. faux RIB
guide('faux-rib-virement-frauduleux-que-faire', rub='technologiques', fil=[TOUS, ('hameconnage-sms-mail-que-faire.html', 'Hameçonnage')], court='Faux RIB', emoji='🏦',
  T='Faux RIB : vous avez viré l’argent, que faire ?', H='Faux RIB ou virement frauduleux : que faire, et dans quel ordre ?',
  D='Vous avez payé sur un faux RIB reçu par mail ? Appelez la banque pour demander le retour des fonds, prévenez le créancier et portez plainte.',
  KW='faux rib que faire, virement frauduleux, arnaque au faux rib, récupérer un virement, changement de rib par mail, piratage mail virement',
  LEAD='Appelez votre banque immédiatement. Si le virement n’est pas parti, demandez à le bloquer. S’il est parti, demandez le retour des fonds. Prévenez ensuite la personne ou l’entreprise que vous pensiez payer, à son numéro habituel. Gardez le message et la facture, puis portez plainte sans attendre.',
  ORG=[CYBER],
  DO=['Appelez votre banque et demandez le blocage ou le retour', 'Prévenez le vrai créancier à son numéro habituel', 'Gardez mails, factures et relevés', 'Changez le mot de passe de votre messagerie', 'Portez plainte au plus vite'],
  NO=['N’attendez pas le lendemain pour appeler la banque', 'N’utilisez pas le numéro écrit dans le message suspect', 'N’effacez pas le mail ni la fausse facture', 'Ne payez pas un nouveau RIB sans l’avoir vérifié de vive voix'],
  SEC=[
   ('gestes', 'Que faire dans la première heure ?', ul(['Appelez votre banque. Demandez de bloquer le virement ou le retour des fonds.', 'Appelez le vrai créancier : artisan, notaire, avocat ou bailleur.', 'Gardez les messages, la facture, le faux RIB et vos relevés.', 'Changez le mot de passe de votre boîte mail.', 'Préparez votre plainte : la banque peut en demander une copie.'], 'ol')
      + P('Le « créancier » est celui à qui vous deviez l’argent. Sa boîte mail a peut-être été piratée. Prévenu, il peut agir et alerter ses autres clients.')),
   ('cas', 'Que faire selon votre situation ?', tb('Votre situation et le bon geste', ['Votre situation', 'Que faire'], [
        ['Le virement n’est pas encore exécuté', 'Demandez à la banque de le suspendre.'],
        ['L’argent est déjà parti', 'Demandez le retour des fonds et déposez plainte.'],
        ['Vous n’avez encore rien payé', 'Vérifiez le RIB par téléphone avant tout.'],
        ['Des règles de redirection inconnues apparaissent', 'Photographiez-les, supprimez-les, changez le mot de passe.'],
        ['Vous avez payé par carte', 'Suivez le guide ' + L('fraude-carte-bancaire-que-faire.html', 'fraude à la carte bancaire') + '.']])),
   ('verifier', 'Comment reconnaître et vérifier un faux RIB ?', P('L’escroc repère un paiement à venir ou habituel. Il écrit alors en se faisant passer pour votre créancier. En général, il joint une facture avec ses propres coordonnées bancaires.', 'Devant tout nouveau RIB reçu par message, appelez votre créancier. Prenez son numéro habituel, pas celui du mail. Faites-lui confirmer le message et les coordonnées.')),
   ('messagerie', 'Boîte mail piratée : que vérifier ?', P('Cette arnaque suit souvent le piratage d’une messagerie, la vôtre ou celle du créancier.')
      + ul(['Cherchez des redirections ou des règles de filtrage inconnues.', 'Photographiez-les avant de les supprimer.', 'Choisissez un mot de passe solide et unique.', 'Activez la double authentification.', 'Mettez à jour vos appareils et utilisez un antivirus.'])
      + P('La suite est détaillée dans ' + L('compte-pirate-mail-reseaux-sociaux-que-faire.html', 'compte piraté') + '.')),
   ('plainte', 'Où porter plainte ?', P('Allez ' + PLAINTE + ' au commissariat ou à la gendarmerie, avec toutes vos preuves. ' + ECRIT, 'Des indices montrent qu’une boîte mail a été piratée ? La plainte en ligne ' + THESEE + ' est possible.', AIDE_VICTIMES, AIDE_INFO + ' ' + CYBER17 + ' peut aussi vous orienter.')),
   ('loi', 'Que risque l’escroc ?', P('L’escroquerie est punie de 5 ans de prison et de 375 000 € d’amende. S’introduire frauduleusement dans une messagerie est puni de 3 ans de prison et de 100 000 € d’amende.'))],
  FAQ=[('La banque me demande la plainte : est-ce normal ?', 'Oui. Elle peut exiger une copie du dépôt de plainte pour traiter votre demande de retour des fonds.'),
       ('Le mail venait de la vraie adresse de mon artisan : comment est-ce possible ?', 'Sa boîte mail a pu être piratée. L’escroc écrit alors depuis son compte. Prévenez-le par téléphone.'),
       ('Ma boîte a été piratée : dois-je prévenir mes contacts ?', 'Oui. L’intrus peut leur écrire en votre nom. Prévenez-les pour qu’ils ne paient rien.'),
       ('Le RIB porte le nom de mon artisan : est-ce une garantie ?', 'Non. L’escroc se fait justement passer pour lui. Seul un appel à son numéro habituel permet de vérifier.')],
  SRC=[(FR + 'que-faire-en-cas-de-fraude-au-virement-ou-au-faux-rib', 'Cybermalveillance.gouv.fr : la fraude au virement ou faux RIB'), (FR + 'piratage-de-compte', 'Cybermalveillance.gouv.fr : le piratage de compte'), SRC17],
  REL=[('faux-conseiller-bancaire-que-faire', 'Faux conseiller bancaire'), ('fraude-carte-bancaire-que-faire', 'Fraude à la carte bancaire'), ('compte-pirate-mail-reseaux-sociaux-que-faire', 'Compte mail ou réseau social piraté'), ('hameconnage-sms-mail-que-faire', 'Hameçonnage par SMS ou mail'), ('porter-plainte-comment-faire', 'Comment porter plainte ?')])

# ---------------------------------------------------------------- 5. arnaque à la location
guide('arnaque-location-logement-vacances', rub='maison', fil=[TOUS, ('logement-squatte-que-faire.html', 'Logement')], court='Arnaque à la location', emoji='🔑',
  T='Arnaque à la location : comment la repérer et réagir ?', H='Fausse location de logement ou de vacances : comment réagir ?',
  D='Loyer trop beau, propriétaire absent, argent demandé avant la visite ? Les vérifications à faire, et les gestes si vous avez déjà payé.',
  KW='arnaque location, fausse annonce location, arnaque location vacances, caution avant visite, faux propriétaire, dossier de location volé',
  LEAD='Ne versez rien tant que vous n’avez pas vérifié l’annonce. Pour un logement à l’année, visitez avant de payer quoi que ce soit. Vous avez déjà envoyé de l’argent ? Appelez votre banque pour tenter de bloquer l’opération. Gardez l’annonce et les messages, signalez-la au site, puis portez plainte.',
  ORG=[CYBER, MASEC],
  DO=['Comparez le prix avec des annonces semblables', 'Cherchez les photos sur un moteur de recherche', 'Visitez avant de payer pour un logement à l’année', 'Restez sur le paiement de la plateforme pour les vacances', 'Marquez chaque copie de vos papiers avant envoi'],
  NO=['Ne payez ni en espèces, ni par coupon ou mandat', 'Ne virez rien sur un compte à l’étranger', 'N’envoyez pas vos papiers à un inconnu non vérifié', 'Ne cliquez pas sur un lien de paiement reçu par message'],
  SEC=[
   ('signes', 'Quels signes doivent vous arrêter ?', ul(['Le prix est très inférieur à celui du marché.', 'Le propriétaire dit ne pas pouvoir se déplacer et veut tout faire à distance.', 'Il est très distant, ou au contraire très pressant.', 'Il réclame de l’argent pour « réserver » avant toute visite ou signature.', 'Il veut être payé par coupon PCS, Transcash, Neosurf, mandat ou Western Union.'])
      + P('Une visite ne prouve pas tout. Certains escrocs louent le logement une journée pour le faire visiter. Ils réclament alors caution et loyer en espèces.')),
   ('verifier', 'Comment vérifier une annonce ?', ul(['Cherchez le texte et les photos ailleurs, avec d’autres coordonnées.', 'Une agence est citée ? Vérifiez qu’elle existe et qu’elle a publié l’annonce.', 'Au moindre doute, demandez une copie de la taxe foncière au propriétaire.', 'Demandez à voir le logement et à rencontrer le propriétaire ou l’agence.'])),
   ('payer', 'Comment payer sans risque ?', tb('La règle selon le type de location', ['Type de location', 'Comment faire'], [
        ['Logement à l’année', 'Payez caution et premier loyer à la remise des clés, par virement ou chèque.'],
        ['Vacances via une plateforme', 'Payez avec le moyen proposé, depuis votre espace personnel.'],
        ['On vous pousse à quitter la plateforme', 'Refusez : son service client vous sert en cas de litige.'],
        ['Un lien ou un QR code de paiement arrive par message', 'Ne cliquez pas. Retournez vous-même sur le site.']])),
   ('dossier', 'Comment protéger votre dossier de location ?', P('Pièce d’identité, bulletins de salaire et avis d’imposition intéressent les fraudeurs. Avec eux, on peut ouvrir un compte, demander un crédit ou prendre un abonnement à votre nom.', 'Écrivez sur chaque copie le motif, la date et le destinataire. Remettez-les en main propre si possible.', 'DossierFacile, le service public et gratuit, vérifie vos pièces. Il les protège par un filigrane, une marque imprimée dessus. Le site Filigrane Facile marque aussi vos copies.')),
   ('victime', 'Que faire si vous êtes victime ?', tb('Votre situation et le bon geste', ['Votre situation', 'Que faire'], [
        ['Vous avez payé par virement, chèque ou carte', 'Faites opposition vite auprès de votre banque, pour tenter de bloquer les fonds.'],
        ['Vous avez envoyé une pièce d’identité', 'Déposez une main courante au commissariat ou à la gendarmerie, pour laisser une trace écrite.'],
        ['L’annonce est encore en ligne', 'Signalez-la au site qui la publie.'],
        ['Des démarches sont faites à votre nom', 'Voyez ' + L('usurpation-identite-que-faire.html', 'usurpation d’identité') + '.']])
      + P('Informez votre banque et surveillez vos comptes. Gardez captures de l’annonce, mails, SMS et relevés.')),
   ('plainte', 'Où porter plainte ?', P('Vous pouvez ' + PLAINTE + ' en ligne avec ' + THESEE + ', au commissariat ou à la gendarmerie. ' + ECRIT, AIDE_VICTIMES, AIDE_INFO, 'L’escroquerie est punie de 5 ans de prison et de 375 000 € d’amende.'))],
  FAQ=[('Peut-on me demander de l’argent pour visiter ou réserver ?', 'Méfiez-vous d’une somme réclamée avant la visite et la signature. C’est un signe fréquent de fausse annonce.'),
       ('Je découvre l’arnaque en arrivant en vacances : que faire ?', 'Gardez l’annonce, les messages et la preuve de paiement. Appelez la plateforme et votre banque, puis portez plainte.'),
       ('Une annonce sur un site connu est-elle sûre ?', 'Non, pas toujours. De fausses annonces paraissent aussi sur des sites très connus.'),
       ('La main courante remplace-t-elle la plainte ?', 'Non. Elle garde la trace de l’envoi de vos papiers, utile plus tard. Pour l’escroquerie, portez plainte.')],
  SRC=[(FR + 'arnaques-location-immobiliere', 'Cybermalveillance.gouv.fr : les arnaques à la location immobilière'), (SEC_ + 'fiches-pratiques/habitation/dossier-facile-proteger-documents-location', 'Ma Sécurité : DossierFacile, protéger vos documents (10 novembre 2026)')],
  REL=[('usurpation-identite-que-faire', 'Usurpation d’identité'), ('faux-rib-virement-frauduleux-que-faire', 'Faux RIB'), ('fraude-carte-bancaire-que-faire', 'Fraude à la carte bancaire'), ('porter-plainte-comment-faire', 'Comment porter plainte ?'), ('logement-squatte-que-faire', 'Logement squatté')])

# ---------------------------------------------------------------- 6. arnaque sentimentale
guide('arnaque-sentimentale-que-faire', rub='technologiques', fil=[TOUS, ('hameconnage-sms-mail-que-faire.html', 'Hameçonnage')], court='Arnaque sentimentale', emoji='💔',
  T='Arnaque sentimentale : comment s’en sortir ?', H='Arnaque sentimentale : un amour en ligne vous demande de l’argent ?',
  D='Une personne jamais rencontrée dit vous aimer et réclame de l’argent ? Arrêtez de payer, coupez le contact, gardez les preuves et portez plainte.',
  KW='arnaque sentimentale, arnaque aux sentiments, brouteur, faux profil site de rencontre, faux amoureux demande argent, arnaque à la romance',
  LEAD='N’envoyez plus rien : ni argent, ni photos, ni papiers. Arrêtez la relation, même si la personne supplie ou menace. Gardez les messages et les numéros. Si vous avez payé ou donné vos coordonnées bancaires, prévenez votre banque, puis portez plainte. Vous n’avez pas à avoir honte : ces escrocs savent manipuler.',
  ORG=[CYBER, MASEC],
  DO=['Arrêtez tout paiement', 'Coupez le contact avec la personne', 'Gardez messages, numéros, profils et preuves de paiement', 'Parlez-en à un proche', 'Prévenez votre banque et portez plainte'],
  NO=['N’envoyez pas d’argent à quelqu’un connu seulement à distance', 'N’envoyez pas de photos ou vidéos intimes', 'N’investissez pas sur les conseils de cette personne', 'Ne cédez pas à une menace de diffusion'],
  SEC=[
   ('signes', 'Comment reconnaître l’arnaque ?', P('Tout commence souvent sur un site de rencontre ou un réseau social. Les sentiments, amoureux ou amicaux, deviennent forts au fil des messages. Puis viennent les demandes d’argent, pour une urgence médicale, administrative ou financière.')
      + ul(['La rencontre promise est toujours repoussée.', 'La personne cherche à vous éloigner de vos proches.', 'Les sommes réclamées grossissent.', 'On vous pousse vers un placement financier.'])
      + P('Ce faux placement porte parfois un nom anglais, « pig butchering ». L’escroc met d’abord en confiance, puis fait investir dans un produit frauduleux.')),
   ('verifier', 'Comment vérifier à qui vous parlez ?', ul(['Posez beaucoup de questions et relevez les contradictions.', 'Faites une recherche inversée des photos : un moteur montre où l’image apparaît déjà.', 'Demandez l’avis d’un proche.', 'N’envoyez rien à quelqu’un que vous n’avez jamais rencontré.'])),
   ('cas', 'Que faire selon votre situation ?', tb('Votre situation et le bon geste', ['Votre situation', 'Que faire'], [
        ['Vous avez un doute, sans avoir payé', 'N’envoyez rien et vérifiez les photos.'],
        ['Vous avez envoyé de l’argent', 'Arrêtez, gardez les preuves, portez plainte.'],
        ['Vous avez donné des informations bancaires', 'Prévenez votre banque et surveillez vos opérations.'],
        ['La personne menace de diffuser des images', 'Ne payez pas : voyez ' + L('sextorsion-chantage-intime-que-faire.html', 'chantage aux images intimes') + '.'],
        ['Le profil est toujours en ligne', 'Signalez-le au site où vous l’avez rencontré.']])),
   ('plainte', 'Comment porter plainte et vous faire aider ?', P('La plainte en ligne ' + THESEE + ' convient à ce type d’escroquerie. Vous pouvez aussi ' + PLAINTE + ' au commissariat ou à la gendarmerie. ' + ECRIT, 'Apportez les messages, les numéros, les profils et les preuves de paiement.', AIDE_VICTIMES, AIDE_INFO + ' ' + CYBER17 + ' propose aussi un diagnostic et une assistance en ligne.')),
   ('proche', 'Un proche est pris au piège : comment l’aider ?', P('Parlez-lui sans moquerie ni reproche. Une personne sous emprise affective peut défendre celui qui la trompe.', 'Proposez de vérifier ensemble les photos et les demandes d’argent. Gardez le lien : l’escroc cherche justement à l’isoler.', 'En tant que témoin, vous pouvez aussi demander conseil à France Victimes ou à Info Escroqueries.')),
   ('loi', 'Que dit la loi ?', tb('Peines maximales selon les faits', ['Infraction', 'Peine maximale'], [
        ['Escroquerie', '5 ans de prison et 375 000 € d’amende'],
        ['Abus de faiblesse d’une personne vulnérable ou sous emprise', '3 ans de prison et 375 000 € d’amende']])
      + P('Le chantage, par exemple avec des images intimes, est lui aussi puni.'))],
  FAQ=[('Nous nous parlons en vidéo : est-ce une preuve de sincérité ?', 'Non. L’escroquerie peut passer par la messagerie, le téléphone et la vidéo. Une demande d’argent reste un signal d’alerte.'),
       ('Pourquoi cette personne a-t-elle su me toucher ?', 'Les informations publiées sur vos profils peuvent servir à vous cibler. Limitez ce que les inconnus peuvent voir.'),
       ('Puis-je récupérer mon argent ?', 'Rien ne le garantit. Prévenez vite la banque et portez plainte. Méfiez-vous de qui promet un remboursement contre paiement.'),
       ('Faut-il affronter l’escroc pour obtenir des aveux ?', 'Non. Cessez tout échange. Toute réponse lui donne une nouvelle prise sur vous.')],
  SRC=[(FR + 'comment-reagir-en-cas-descroquerie-sentimentale', 'Cybermalveillance.gouv.fr : l’escroquerie sentimentale'), (SEC_ + 'fiches-pratiques/numerique/comment-bien-securiser-ses-comptes-reseaux-sociaux', 'Ma Sécurité : sécuriser ses comptes sur les réseaux sociaux (10 novembre 2026)'), SRC17],
  REL=[('sextorsion-chantage-intime-que-faire', 'Chantage aux images intimes'), ('arnaque-voix-clonee-ia-que-faire', 'Voix clonée par une IA'), ('faux-rib-virement-frauduleux-que-faire', 'Faux RIB'), ('usurpation-identite-que-faire', 'Usurpation d’identité'), ('porter-plainte-comment-faire', 'Comment porter plainte ?')])

# ---------------------------------------------------------------- nettoyage
# La page modèle du gabarit porte sa propre section « Sources officielles » (eau de pluie), recopiée avec le bloc de partage : on l’ôte.
import os, re
from gabarit_guide import ROOT
for s in ('compte-pirate-mail-reseaux-sociaux-que-faire', 'sextorsion-chantage-intime-que-faire', 'faux-support-technique-ecran-bloque',
          'faux-rib-virement-frauduleux-que-faire', 'arnaque-location-logement-vacances', 'arnaque-sentimentale-que-faire'):
    f = os.path.join(ROOT, s + '.html')
    t = open(f, encoding='utf-8').read()
    open(f, 'w', encoding='utf-8').write(re.sub(r'<section id="sources" class="src-off".*?</section>\n?', '', t, flags=re.S))
