# Ordre de mission pour le panneau Claude de Chrome

Session neuve, modèle léger (Haiku ou Sonnet). Tu diriges les IA ouvertes dans le Chrome de l'utilisateur : tu ne dessines rien et tu ne rédiges rien toi-même.

**Économie** : une IA à la fois, aucune narration entre les étapes, pas de sous-agent, captures limitées à l'image utile.
**Interdits** : payer, créer un compte, taper un mot de passe, changer un réglage, envoyer une donnée personnelle, contourner un captcha ou un quota.
Quota atteint : passer à l'IA suivante ; si toutes sont à sec, publier ce qui est prêt et le dire.

## 0. Préparer (une fois)
1. Rattacher le dépôt `relaxvendome-tech/tousprets` avec l'outil add_repo (accès « push »), le cloner, se placer à la racine.
2. `git fetch --unshallow 2>/dev/null; pip install --break-system-packages -q pillow; . _outils/installer_exiftool.sh; mkdir -p ../lot`

## A. Quatorze photos
Pour chaque entrée de `_outils/photos_ia.json` dont `img/photos/SLUG-guide.jpg` n'existe pas encore (si certaines existent déjà, une autre session a commencé : partir de la fin de la liste) :
1. Ouvrir, dans cet ordre de préférence : https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo (modèle chinois d'Alibaba ; format 16:9, 1280×720), puis ChatGPT, puis Qwen.
2. Coller le champ `demande` tel quel et attendre l'image.
3. La regarder : mains, flamme et objets crédibles, aucun texte, aucune marque, aucun visage reconnaissable, geste sûr (réchaud dehors, bombe lacrymogène que personne ne tient).
   Un défaut : refaire une fois. Deuxième échec : noter le guide et passer au suivant.
4. Ouvrir l'adresse de l'image seule dans un onglet pour qu'elle remplisse la fenêtre, faire une capture d'écran de cet onglet,
   puis `python3 _outils/recadrer_capture.py SLUG` : la dernière capture est recadrée et rangée dans `../lot/SLUG.jpg`.
5. Si la photo montre autre chose que prévu, corriger `alt` dans `photos_ia.json`.

Toutes les cinq photos : `python3 _outils/photos_lot.py ../lot`, étape C, puis vider `../lot`.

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

## C. Publier
1. `python3 _outils/controle.py` doit finir par « 0 erreur(s) ». Sinon, ne pas publier et donner le message d'erreur.
2. `git add -A && git commit -m "Photos des guides : SLUG, SLUG…" && git pull --no-rebase --no-edit origin main && git push origin HEAD:main`
3. Attendre une minute, ouvrir une page modifiée sur tousprets.fr et vérifier que la photo s'affiche.

## Compte rendu final, cinq lignes au plus
Photos posées, guides sautés, relectures enregistrées, IA utilisées, quotas atteints.

## Guides sans source officielle (D1)
accident-baignade-electrique-eau-inondee, accident-ecrasement-ensevelissement, alimentation-equilibree-reserves-longue-duree, allaitement-lait-infantile-situation-urgence, amiante-debris-toiture-sinistre-que-faire, amputation-accidentelle-premiers-secours, appareil-apnee-sommeil-ppc-coupure-courant, apres-tempete-arbres-toiture-deblaiement, archives-urgence-cartes-documents-hors-ligne, arnaque-kit-urgence-gratuit, autisme-troubles-cognitifs-evacuation-crise, baine-courant-arrachement-que-faire, batterie-externe-station-electrique, black-out-besoins-heure-par-heure-jour-par-jour, black-out-circulation-feux-carburant-deplacements, black-out-espagne-portugal-28-avril-2025, black-out-immeuble-appartement-que-faire, black-out-tempetes-retour-experience-etats-unis, black-out-total-premieres-24-heures, bloque-ascenseur-que-faire, bouteille-gaz-butane-propane-stockage, checklist-kit-urgence-72h, cheminee-poele-tirage-feu-conduit, communiquer-sans-reseau, coordonnees-gps-localiser-victime-hors-ligne, coupure-approvisionnement-gaz, coupure-electricite-prolongee-hiver-survivre, couverture-de-survie, crise-humanitaire-alimentation-abri-protection, cuisson-economie-eau-combustible, dechets-menagers-interruption-collecte, degagement-urgence-victime-danger-immediat, demarches-administratives-argent-sans-internet, diagnostic-suis-je-pret, dialyse-interruption-soins-urgence, eau-contamination-chimique-metaux, eaux-usees-refoulement-egouts, emeutes-violences-urbaines-couvre-feu, enfant-pendu-strangulation-accidentelle, entraide-voisins-crise, epidemie-pandemie-que-faire, eruption-volcanique-que-faire, evacuation-personne-mobilite-reduite, feu-casserole-debut-incendie, feu-de-foret-que-faire, fissures-batiment-risque-effondrement, foule-mouvement-panique-ecrasement, fuite-eau-importante-logement, garde-enfants-parents-separes-crise, gel-canalisations-degel-fuite-eau, generateur-electrique-panneau-solaire, georisques-risques-adresse-maison, gerer-stress-crise, grossesse-preparation-kit-urgence, guide-tous-responsables-resume, hebergement-urgence-sans-logement-apres-sinistre, hyperglycemie-acidocetose-diabetique, inhalation-fumees-incendie, insuline-conservation-sans-refrigerateur, interruption-oxygene-medical-respirateur, isole-plusieurs-jours-apres-tempete, jerricans-nettoyage-desinfection-eau, kit-de-survie-72h-pas-cher, kit-de-survie-tout-pret-comment-choisir, kit-urgence-72h-famille-appartement-voiture, kit-urgence-guadeloupe, kit-urgence-guyane, kit-urgence-handicap, kit-urgence-la-reunion, kit-urgence-martinique, kit-urgence-mayotte, kit-urgence-saint-martin-saint-barthelemy, kit-urgence-travail-bureau, lampe-frontale-lanterne-kit-urgence, laver-linge-sans-electricite, medicaments-traitement-crise, mites-alimentaires-charancons-proteger-stock, monoxyde-de-carbone-detecteur, objet-suspect-munition-decouverte, orientation-carte-boussole-sans-gps, panne-numerique-cyberattaque-72h, panne-paiements-bancaires-droits-solutions, panne-telecommunications-internet, passage-niveau-voiture-bloquee-urgence, penurie-alimentaire-approvisionnement, penurie-carburant-essence-gazole-que-faire, personne-disparue-crise, piles-kit-urgence, plaie-thoracique-traumatisme-poitrine, plan-familial-mise-en-surete, plan-orsec-ppi-pcs-dicrim-comprendre, purifier-eau-pastilles-filtre, radioamateurs-adrasec-black-out, recharger-telephone-coupure-courant, rechaud-camping-barbecue-risques-interieur, reserves-alimentaires-allergies-regimes-specifiques, restrictions-eau-secheresse-outre-mer, retour-courant-apres-black-out-surtension, retour-logement-apres-catastrophe, rupture-barrage-alerte-evacuation, rupture-traitement-maladie-chronique, s-informer-rumeurs-sans-internet, sac-urgence-croix-rouge-catakit, sante-sans-internet-ordonnances-ameli, se-chauffer-sans-electricite, securiser-portes-fenetres-vitres-brisees, seisme-que-faire, signaux-detresse-sifflet-lampe-visuels, stockage-carburant-essence-gazole-securite, stomie-materiel-soins-situation-crise, submersion-marine-houle-cyclonique, telephone-hors-ligne-applis-cartes-documents, tempete-solaire-que-faire, tensions-internationales-se-preparer, toilettes-seches-hygiene-sans-eau, traumatisme-abdominal-hemorragie-interne, traumatisme-cranien-chute, tri-dechets-crise-stockage-exterieur, urgence-obstetricale-accouchement-imprevu, voiture-immobilisee-route-isolee-panne
