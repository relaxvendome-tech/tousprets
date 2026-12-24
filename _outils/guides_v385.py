#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v385 : page de relais pour les mairies, écoles, associations et entreprises (affiche, encart à intégrer, textes)."""
import html
from gabarit_guide import guide, images, ul, L, P, H3
SGD = 'https://www.info.gouv.fr/actualite/tous-responsables-un-guide-pour-mieux-faire-face-aux-risques'
S = 'relayer-kit-urgence-mairie-ecole-association'
CODE = '<iframe src="https://tousprets.fr/encart-kit-72h.html" title="Calculer son kit d’urgence 72 h" style="width:100%;max-width:420px;height:500px;border:0" loading="lazy"></iframe>'
COURT = 'Coupure d’électricité, tempête, inondation : votre foyer peut-il tenir trois jours sans aide ? Prévoyez de l’eau, des repas sans cuisson, une radio à piles, une lampe et vos papiers. La liste complète est gratuite sur tousprets.fr. En cas d’urgence, appelez le 112.'
LONG = ('Une coupure d’électricité, une tempête ou une inondation peut nous priver d’eau et de courant pendant plusieurs jours. Les secours aident d’abord les personnes en danger. Chaque foyer gagne donc à préparer un kit d’urgence pour 72 heures.\n\n'
        'L’essentiel : 6 litres d’eau par personne, trois jours de repas sans cuisson, une radio à piles, une lampe, une batterie externe chargée, une trousse de secours, vos médicaments, des copies de vos papiers et un peu d’argent liquide.\n\n'
        'La liste à cocher et des guides pratiques sont disponibles gratuitement, sans inscription, sur tousprets.fr, un site citoyen indépendant. Pensez aussi à vos voisins âgés ou isolés.')
zone = lambda i, t, n: '<p><label for="%s"><strong>%s</strong></label></p><textarea id="%s" class="copie" readonly rows="%d">%s</textarea><p><button type="button" class="btn" data-copie="%s">Copier</button> <span role="status" aria-live="polite"></span></p>' % (i, t, i, n, html.escape(n and {'code': CODE, 'court': COURT, 'long': LONG}[i]), i)
guide(S, rub='kit', fil=[('tous-les-guides.html', 'Tous les guides'), ('entraide-voisins-crise.html', 'S’entraider')], court='Relayer le kit', emoji='📣',
  figure=images('Quatre façons de relayer, gratuitement', [('affiche', 'Afficher', 'une page A4 à imprimer', ''), ('mairie', 'Intégrer', 'un encart sur votre site', ''), ('note', 'Publier', 'des textes prêts à copier', ''), ('accord', 'Entraider', 'penser aux voisins isolés', 'ok')]),
  T='Mairies, écoles, associations : relayer le kit d’urgence 72 h', H='Relayer le kit d’urgence dans votre commune, votre école ou votre association',
  D='Affiche A4, encart à intégrer et textes prêts à publier pour informer sur le kit d’urgence 72 h : gratuit, sans inscription, sans données collectées.',
  KW='affiche kit d’urgence 72h, affiche kit de survie mairie, bulletin municipal kit d’urgence, sensibilisation risques majeurs commune, widget kit d’urgence',
  LEAD='Une affiche, un encart pour votre site et des textes prêts à publier. Tout est gratuit, sans inscription.',
  ORG=['guide « Tous responsables » (SGDSN)'],
  DO=['Affichez la liste là où les gens attendent : hall, accueil, école, commerce', 'Ajoutez les risques propres à votre commune et le lien vers votre DICRIM', 'Citez aussi les consignes officielles de votre préfecture', 'Pensez aux personnes âgées, isolées ou sans Internet'],
  NO=['Ne présentez pas ces documents comme officiels', 'Ne modifiez pas l’affiche et ne la vendez pas', 'Ne collectez pas de données personnelles pour la distribuer'],
  SEC=[
   ('affiche', 'L’affiche à imprimer', '<p><a href="affiche-kit-urgence-72h.pdf"><picture><source srcset="img/affiche-kit-urgence-72h.webp" type="image/webp"><img src="img/affiche-kit-urgence-72h.jpg" alt="Affiche « Mon kit d’urgence 72 h » : dix objets à réunir, numéro 112 et adresse tousprets.fr" width="1240" height="1754" loading="lazy" decoding="async" style="width:100%;max-width:340px;height:auto;border:1px solid #d5dbe6;border-radius:8px"></picture></a></p>'
      + '<p><a class="btn" href="affiche-kit-urgence-72h.pdf" download>Télécharger l’affiche (PDF, A4)</a></p>'
      + P('Dix objets à réunir, les numéros d’urgence et un code à scanner vers la liste complète. L’affiche reste lisible en noir et blanc.')),
   ('encart', 'L’encart pour votre site', P('Il calcule l’eau et les repas selon le nombre de personnes. Il ne dépose aucun cookie et n’envoie aucune donnée. Copiez ce code dans une page de votre site :') + zone('code', 'Code à copier', 6)
      + '<div class="essai"><iframe src="encart-kit-72h.html" title="Aperçu : calculer son kit d’urgence 72 h" style="width:100%;max-width:420px;height:500px;border:0" loading="lazy"></iframe></div>'),
   ('textes', 'Les textes prêts à publier', P('Pour un panneau d’information, une page Facebook ou une lettre municipale. Adaptez-les à votre commune.') + zone('court', 'Texte court', 8) + zone('long', 'Article pour un bulletin', 20)),
   ('conditions', 'Ce que vous pouvez faire', ul(['Imprimer, afficher et partager l’affiche, gratuitement et sans demander d’autorisation.', 'Intégrer l’encart sur le site d’une commune, d’une école, d’une association ou d’une entreprise.', 'Reprendre et adapter les textes ci-dessus.'])
      + P('L’affiche et l’encart ne doivent être ni modifiés ni vendus. Tous prêts est une initiative citoyenne : ne la présentez pas comme un service de l’État ou de votre commune. Le reste du site est protégé, voir les <a href="licence-visuels.html">crédits et droits</a>.'))],
  FAQ=[('Faut-il demander une autorisation pour afficher la liste ?', 'Non. L’affiche peut être imprimée et affichée librement, sans la modifier ni la vendre. Pour un lieu privé, demandez l’accord du propriétaire ou du gestionnaire.'),
       ('L’encart collecte-t-il des données ?', 'Non. Le calcul se fait dans le navigateur du visiteur. Aucun cookie n’est déposé et rien n’est envoyé.'),
       ('Existe-t-il un document officiel ?', 'Oui. Le guide « Tous responsables » du gouvernement présente les risques et le kit d’urgence. Citez-le à côté de notre affiche.'),
       ('Peut-on ajouter le logo de la commune ?', 'Pas sur l’affiche elle-même, pour éviter toute confusion. Placez-le à côté, avec votre message et vos numéros locaux.')],
  SRC=[(SGD, 'Gouvernement – Tous responsables : un guide pour mieux faire face aux risques')],
  REL=[('kit-de-survie-72h', 'Kit de survie 72 h : la liste'), ('entraide-voisins-crise', 'S’organiser entre voisins'), ('lire-dicrim-commune', 'Lire le DICRIM de sa commune'), ('affichage-hall-residence-securite', 'Quelles informations afficher dans un hall ?'), ('kit-urgence-enfants-ecole', 'Kit d’urgence et école')],
  script="<script>document.querySelectorAll('[data-copie]').forEach(function(b){b.onclick=function(){var t=document.getElementById(b.dataset.copie),s=b.nextElementSibling;function ok(){s.textContent='Copié'}t.focus();t.select();if(navigator.clipboard)navigator.clipboard.writeText(t.value).then(ok,function(){document.execCommand('copy');ok()});else{document.execCommand('copy');ok()}}});</script>\n")
