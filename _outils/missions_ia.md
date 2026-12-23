# Missions pour les autres IA (ChatGPT, DeepSeek, Qwen, Gemini, Hugging Face)

But : une photo par guide et une relecture par une autre IA, sans dépenser les jetons de Claude. Claude pilote, vérifie et publie.
Ouvrir le site de l'IA dans le Chrome de l'utilisateur. Ne rien payer, ne créer aucun compte, n'envoyer aucune donnée personnelle.

## A. Photos (une par guide)
Début de chaque demande : « Photo réaliste au format 16:9, lumière naturelle, logement français d'aujourd'hui, aucun texte, aucun logo, aucun visage reconnaissable. Sujet : … »

| Guide | Sujet |
|---|---|
| regle-des-trois-survie | table d'entrée avec bouteilles d'eau, couverture pliée, conserves et lampe, porte ouverte sur la neige |
| filtre-eau-gravite-efficacite-limites | filtre à eau en inox à deux étages sur un plan de travail, une main remplit un verre au robinet du bas |
| ballon-eau-chaude-reserve-coupure-eau | chauffe-eau blanc vertical dans un cellier, seau bleu sous la vidange, une main sur la vanne |
| reserve-nourriture-courses-habituelles | placard bien rangé : conserves sans étiquette lisible, pâtes, riz, bocaux, une main pose une boîte au fond |
| cuisiner-sans-electricite-solutions | réchaud à gaz bas et large sur une table de jardin, casserole fumante, maison derrière |
| duree-batterie-station-electrique | station électrique portable au salon, le soir, lampe allumée et box Internet branchées |
| cambriolage-coupure-courant-proteger-logement | main qui ferme le verrou d'une porte d'entrée la nuit, lampe torche posée sur le meuble |
| bombe-lacrymogene-loi-legitime-defense | petite bombe aérosol noire sans marque rangée en hauteur dans un placard ; personne ne la tient, elle ne vise personne |
| gaz-lacrymogene-yeux-que-faire | personne de dos, penchée au-dessus d'un lavabo, qui se rince les yeux |
| usurpation-identite-que-faire | bureau avec courriers, ordinateur portable et carte d'identité floutée, une personne prend des notes |
| cryptomonnaies-vol-arnaques-protection | petit coffre ouvert, feuille pliée et clé USB, téléphone posé écran éteint |
| hameconnage-sms-mail-que-faire | main qui hésite au-dessus d'un téléphone affichant un message flou |
| faux-conseiller-bancaire-que-faire | personne de dos qui raccroche, carte bancaire retournée sur la table |
| fuite-donnees-personnelles-que-faire | ordinateur portable au salon, carnet et téléphone, mains qui changent un mot de passe, écran flou |

Demandes prêtes à coller, en anglais : `_outils/photos_ia.json`.
Installer en une fois : ranger les images sous le nom `SLUG.png` dans un dossier, corriger les textes alternatifs après avoir regardé chaque photo,
puis `python3 _outils/photos_lot.py DOSSIER` et la fin de la procédure de `LISEZMOI.md`.
Modèles ouverts : garder ceux sous licence Apache 2.0 (Qwen-Image, Z-Image-Turbo, FLUX.1-schnell), après avoir relu la licence sur la fiche du modèle.
Écarter FLUX.1-dev (usage non commercial) et tout modèle dont la licence exclut l'Union européenne.

## B. Relecture (DeepSeek ou Qwen, puis ChatGPT)
« Lis https://tousprets.fr/SLUG.html. Donne au plus 8 lignes : phrase exacte à corriger | pourquoi | phrase proposée | source officielle française ou européenne avec son adresse.
Cherche les erreurs de fait, les phrases trop longues et les mots compliqués. N'invente aucune source. »
Claude n'applique une correction de fait que si la source officielle la confirme.
Ordre : gaz-lacrymogene-yeux-que-faire, bombe-lacrymogene-loi-legitime-defense, ballon-eau-chaude-reserve-coupure-eau, puis les autres.
