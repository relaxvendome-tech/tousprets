# Ordre de mission pour le panneau Claude de Chrome

Session neuve, modèle léger (Haiku ou Sonnet). Tu diriges les IA ouvertes dans le Chrome de l'utilisateur : tu ne dessines rien et tu ne rédiges rien toi-même.

**Économie** : une IA à la fois, aucune narration entre les étapes, pas de sous-agent, captures limitées à l'image utile.
**Interdits** : payer, créer un compte, taper un mot de passe, changer un réglage, envoyer une donnée personnelle, contourner un captcha ou un quota.
Quota atteint : passer à l'IA suivante ; si toutes sont à sec, publier ce qui est prêt et le dire.

## 0. Préparer (une fois)
1. Rattacher le dépôt `relaxvendome-tech/tousprets` avec l'outil add_repo (accès « push »), le cloner, se placer à la racine.
2. `git fetch --unshallow 2>/dev/null; pip install --break-system-packages -q pillow; . _outils/installer_exiftool.sh; mkdir -p ../lot`

## A. Photos : FAIT le 24 décembre 2026
Les photos des guides sont posées (HiDream-O1-Image-Dev, licence MIT). Ne pas les refaire. Pour une nouvelle photo : voir LISEZMOI.md, ligne « Photos ».

## B. Relecture par une autre IA
Guides, dans l'ordre : ceux de la première colonne de `_outils/RELECTURE_PROFESSIONNELLE.md` (santé, secours, droit), sauf `risque-suicidaire-aider-proche`, réservé à un professionnel, puis les quatorze guides de la partie A (déjà vérifiés une fois le 23 décembre 2026).
Utiliser DeepSeek, puis Qwen ou Kimi, ChatGPT en dernier. Passer de l'une à l'autre quand un quota gratuit est atteint, et continuer tant qu'il reste des guides et des quotas.
« Lis https://tousprets.fr/SLUG.html. Donne au plus 6 lignes : phrase exacte à corriger | pourquoi | phrase proposée | source officielle française ou européenne avec son adresse exacte et le passage utile.
Seulement des erreurs de fait ou des consignes dangereuses. Si tout est juste, réponds « rien à corriger ». N'invente aucune source. »
Copier la réponse dans `_outils/relectures/SLUG.md`, avec le nom de l'IA et la date. **Ne modifier aucun guide** : le chef de projet vérifie d'abord chaque correction sur la source officielle.
Un seul commit à la fin de chaque série de dix guides.

## D. SEO et GEO : faire travailler ChatGPT, Gemini, Perplexity, DeepSeek et Mistral
**D1. Trouver la source officielle des guides qui n'en ont pas encore** (liste à la fin de ce fichier). Par lots de quinze, dans ChatGPT avec la recherche web :
« Pour chaque sujet, donne l'adresse exacte d'UNE page officielle française ou européenne qui confirme la consigne principale (ameli.fr, service-public.gouv.fr, info.gouv.fr, georisques.gouv.fr, anses.fr, santepubliquefrance.fr, croix-rouge.fr, pompiers.fr…).
Format : sujet | organisme | titre de la page | adresse | passage exact de 15 mots au plus. Pas de page d'accueil, pas de source américaine. Si tu n'es pas sûr, écris RIEN. »
Ouvrir chaque adresse avec WebFetch avant de la garder, puis l'ajouter à `_outils/sources_officielles.json` et lancer `python3 _outils/sources_liens.py`.

**D2. Mesurer ce que les IA citent.** Poser ces questions, une fois chacune, dans ChatGPT, Gemini, Perplexity, Mistral et DeepSeek (recherche web activée) :
règle des trois en survie · que mettre dans un kit d'urgence 72 h · combien d'eau stocker par personne · combien d'argent liquide garder chez soi · que faire en cas de black-out · boire l'eau du ballon d'eau chaude · cuisiner sans électricité · que faire après un gaz lacrymogène dans les yeux · application gratuite pour préparer un kit d'urgence.
Noter dans `_outils/relectures/geo-AAAA-MM-JJ.md` : question | IA | tousprets.fr cité (oui/non) | sites cités | ce que leur réponse contient et que notre guide n'a pas.

**D3. Un brief par question où tousprets.fr n'est pas cité** : demander à l'IA « Quels faits, chiffres, tableaux ou questions manquent à https://tousprets.fr/SLUG.html pour que tu le cites ? Cinq points au plus, avec une source officielle pour chacun. »
Vérifier chaque fait sur la source avant de l'écrire.

**D4. Fiche publique du dépôt GitHub** (page du dépôt, roue dentée à côté de « About »), si la session GitHub est ouverte :
description « Tous prêts : kit d'urgence 72 h, checklist et guides de préparation aux crises, gratuits et hors ligne. Site citoyen indépendant, non officiel. » ;
site web https://tousprets.fr ; sujets kit-urgence, preparation-aux-crises, securite-civile, emergency-preparedness, checklist, pwa, france.

## C. Publier
1. `python3 _outils/controle.py` doit finir par « 0 erreur(s) ». Sinon, ne pas publier et donner le message d'erreur.
2. `git add -A && git commit -m "Photos des guides : SLUG, SLUG…" && git pull --no-rebase --no-edit origin main && git push origin HEAD:main`
3. Attendre une minute, ouvrir une page modifiée sur tousprets.fr et vérifier que la photo s'affiche.

## Compte rendu final, cinq lignes au plus
Photos posées, guides sautés, relectures enregistrées, IA utilisées, quotas atteints.

## Guides sans source officielle (D1)
accident-ecrasement-ensevelissement, archives-urgence-cartes-documents-hors-ligne, autisme-troubles-cognitifs-evacuation-crise, black-out-besoins-heure-par-heure-jour-par-jour, black-out-circulation-feux-carburant-deplacements, coordonnees-gps-localiser-victime-hors-ligne, coupure-approvisionnement-gaz, crise-humanitaire-alimentation-abri-protection, dechets-menagers-interruption-collecte, dialyse-interruption-soins-urgence, emeutes-violences-urbaines-couvre-feu, enfant-pendu-strangulation-accidentelle, evacuation-personne-mobilite-reduite, foule-mouvement-panique-ecrasement, garde-enfants-parents-separes-crise, hebergement-urgence-sans-logement-apres-sinistre, kit-urgence-saint-martin-saint-barthelemy, kit-urgence-travail-bureau, laver-linge-sans-electricite, mites-alimentaires-charancons-proteger-stock, plaie-thoracique-traumatisme-poitrine, recharger-telephone-coupure-courant, rupture-barrage-alerte-evacuation, securiser-portes-fenetres-vitres-brisees, signaux-detresse-sifflet-lampe-visuels, stomie-materiel-soins-situation-crise, toilettes-seches-hygiene-sans-eau, urgence-obstetricale-accouchement-imprevu
