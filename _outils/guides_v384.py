#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v384 : applications utiles en cas de crise. Chaque application est vérifiée sur la page de son éditeur (23 décembre 2026)."""
import json, os
from gabarit_guide import ROOT, guide, images, tb, ul, L, P
SO = json.load(open(os.path.join(ROOT, '_outils/sources_officielles.json'), encoding='utf-8'))
FRA = SO['s-informer-rumeurs-sans-internet'][0]['url']; IGN = SO['telephone-hors-ligne-applis-cartes-documents'][0]['url']; S114 = SO['urgence-114-sms-sans-parler'][0]['url']; CYB = SO['se-proteger-cyberattaques-avant-crise'][0]['url']
MET = 'https://meteofrance.com/applications-mobiles'; VIG = 'https://www.georisques.gouv.fr/me-preparer-me-proteger/vigicrues-le-service-pour-sinformer-sur-les-crues'
SEC = 'https://www.interieur.gouv.fr/actualites/actualites-du-ministere/lapplication-ma-securite-pour-faciliter-echanges-avec'
RTE = 'https://www.rte-france.com/actualites/application-mobile-ecowatt'; CSEM = 'https://www.emsc-csem.org/lastquake/information_channels/lastquake_app/'; SA = 'https://www.stayingalive.org/'
PLAY = 'https://play.google.com/store/apps/details?id=app.thesurvivaliste.prep'
S = 'applications-utiles-crise-urgence'
guide(S, rub='kit', fil=[('tous-les-guides.html', 'Tous les guides'), ('s-equiper-kit-urgence.html', 'S’équiper')], court='Applications utiles', emoji='📱',
  figure=images('Quatre besoins, quatre réponses', [('antenne', 'Être alerté', 'FR-Alert : rien à installer', 'ok'), ('vent', 'Suivre la météo', 'Météo-France, Vigicrues', ''), ('police', 'Joindre la police', 'Ma Sécurité', ''), ('conserve', 'Préparer son kit', 'Tous prêts, hors ligne', '')]),
  T='Applications utiles en cas de crise : lesquelles installer ?', H='Quelles applications installer avant une crise ?',
  D='FR-Alert marche sans application. Météo, crues, police, cartes hors ligne, kit d’urgence : les applis gratuites utiles et ce que chacune fait vraiment.',
  KW='application urgence gratuite, application kit d’urgence android, application crise hors ligne, application alerte météo, Ma Sécurité, Vigicrues, FR-Alert application',
  LEAD='L’alerte officielle arrive sans rien installer. Pour le reste, quelques applications gratuites suffisent, à installer avant la panne.',
  ORG=['ministère de l’Intérieur', 'Géorisques', 'Météo-France', 'IGN', 'RTE'],
  DO=['Installez-les maintenant, pendant que le réseau marche', 'Activez les alertes de Météo-France pour votre département', 'Téléchargez la carte de votre secteur dans Cartes IGN', 'Ouvrez une fois votre application de kit pour l’avoir hors ligne', 'Notez les numéros importants sur papier'],
  NO=['N’installez pas une « application FR-Alert » : elle n’existe pas', 'Ne comptez pas sur une application pour appeler les secours : faites le 112', 'Ne payez pas une application d’alerte', 'N’attendez pas la coupure pour télécharger'],
  SEC=[
   ('liste', 'Les applications utiles, besoin par besoin', tb('Une application par besoin', ['Besoin', 'Application', 'Ce qu’elle fait'], [
        ['Danger immédiat', L(FRA, 'FR-Alert') + ' (État)', 'Message reçu sans application, dans la zone touchée'],
        ['Météo dangereuse', L(MET, 'Météo-France'), 'Prévisions et alertes de vigilance'],
        ['Crues', L(VIG, 'Vigicrues') + ' (État)', 'Avertissements sur les cours d’eau choisis'],
        ['Police, gendarmerie', L(SEC, 'Ma Sécurité') + ' (État)', 'Tchat 24 h/24, démarches et conseils ; en danger, faites le 17'],
        ['Alerter sans entendre ni parler', L(S114, 'Urgence 114') + ' (service public)', 'Visio, tchat ou SMS pour les personnes sourdes, malentendantes ou aphasiques'],
        ['S’orienter sans réseau', L(IGN, 'Cartes IGN'), 'Cartes à télécharger avant de partir'],
        ['Tension électrique', L(RTE, 'EcoWatt') + ' (RTE)', 'Jours où le réseau risque de manquer d’électricité'],
        ['Défibrillateur', L(SA, 'Staying Alive') + ' (association)', 'Défibrillateurs proches et citoyens sauveteurs'],
        ['Séisme', L(CSEM, 'LastQuake') + ' (centre sismologique européen)', 'Séismes ressentis et témoignages'],
        ['Kit et consignes', L(PLAY, 'Tous prêts') + ' (notre application)', 'Liste du kit 72 h, dates de péremption et guides hors ligne']])
      + P('Toutes ne sont pas utiles à tout le monde. Trois suffisent pour commencer : la météo, une carte hors ligne et votre liste de kit.')),
   ('horsligne', 'Lesquelles marchent sans Internet ?', P('La plupart ont besoin du réseau : elles cherchent des informations du moment. Deux restent utiles pendant une coupure, si vous les avez préparées :')
      + ul(['<strong>Cartes IGN</strong> : les zones du Plan IGN que vous avez téléchargées ;', '<strong>Tous prêts</strong> : la liste du kit, votre stock et les guides.'])
      + P('Pour les autres informations, gardez une <a href="radio-a-piles-kit-urgence.html">radio à piles</a> : elle marche sans Internet et sans téléphone.')),
   ('preparer', 'Préparer son téléphone en dix minutes', ul(['<strong>Installez</strong> les applications choisies, en Wi-Fi.', '<strong>Autorisez</strong> les notifications de vigilance, et la position si l’application en a besoin.', '<strong>Téléchargez</strong> la carte de votre commune et du trajet vers vos proches.', '<strong>Passez en mode avion</strong> et ouvrez chaque application : vous verrez ce qui reste disponible.',
        '<strong>Enregistrez</strong> les numéros de vos proches et recopiez-les sur papier.', '<strong>Chargez</strong> votre <a href="recharger-telephone-coupure-courant.html">batterie externe</a>.'], 'ol')),
   ('fiable', 'Reconnaître une application fiable', ul(['L’éditeur est connu : un ministère, un établissement public, une association identifiée.', 'Le lien vient du site officiel, pas d’un SMS ou d’une publicité.', 'Elle ne demande ni carte bancaire, ni mot de passe d’un autre service.', 'Elle ne promet pas de remplacer le 112.'])
      + P('Téléchargez-la seulement depuis la boutique officielle de votre téléphone et gardez-la à jour : c’est l’un des ' + L(CYB, 'réflexes de cybersécurité') + ' recommandés par Cybermalveillance.gouv.fr.'))],
  FAQ=[('Faut-il une application pour recevoir FR-Alert ?', 'Non. Le message arrive directement sur les téléphones présents dans la zone de danger. Une application qui se présente comme « FR-Alert » n’est pas officielle.'),
       ('Quelle application gratuite pour préparer un kit d’urgence de 72 heures ?', 'Tous prêts, notre application, le fait gratuitement et sans compte. Elle calcule l’eau et la nourriture pour votre foyer, suit les dates de péremption et fonctionne sans Internet. Elle est sur Google Play. Sur iPhone, le site s’ajoute à l’écran d’accueil.'),
       ('Peut-on appeler les secours avec une application ?', 'Appelez le 112, le 15, le 17 ou le 18. L’application Urgence 114 est prévue pour les personnes qui entendent mal ou ne peuvent pas parler.'),
       ('Ces applications vident-elles la batterie ?', 'Un peu, surtout si elles suivent votre position. Pendant une coupure, passez en économie d’énergie et coupez la position quand vous ne vous en servez pas.')],
  SRC=[(SEC, 'Ministère de l’Intérieur – L’application Ma Sécurité'), (FRA, 'Ministère de l’Intérieur – FR-Alert'), (VIG, 'Géorisques – Vigicrues, le service pour s’informer sur les crues'), (MET, 'Météo-France – Applications mobiles'), (IGN, 'IGN – L’application Cartes IGN'), (S114, 'Ministère de l’Intérieur – Le 114'), (RTE, 'RTE – L’application EcoWatt'), (CYB, 'Cybermalveillance.gouv.fr – Les 10 mesures essentielles')],
  REL=[('fr-alert-que-faire', 'FR-Alert : que faire quand le téléphone sonne ?'), ('telephone-hors-ligne-applis-cartes-documents', 'Préparer son téléphone hors ligne'), ('recharger-telephone-coupure-courant', 'Recharger son téléphone sans courant'), ('aide-application', 'Aide de l’application Tous prêts'), ('kit-de-survie-72h', 'Kit de survie 72 h : la liste')])
