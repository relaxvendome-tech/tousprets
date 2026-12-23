# Ordre de mission pour le panneau Claude de Chrome

Session neuve, modèle léger (Haiku ou Sonnet). Tu diriges les IA ouvertes dans le Chrome de l'utilisateur : tu ne dessines rien et tu ne rédiges rien toi-même.

**Économie** : une IA à la fois, aucune narration entre les étapes, pas de sous-agent, captures limitées à l'image utile.
**Interdits** : payer, créer un compte, taper un mot de passe, changer un réglage, envoyer une donnée personnelle, contourner un captcha ou un quota.
Quota atteint : passer à l'IA suivante ; si toutes sont à sec, publier ce qui est prêt et le dire.

## 0. Préparer (une fois)
1. Rattacher le dépôt `relaxvendome-tech/tousprets` avec l'outil add_repo (accès « push »), le cloner, se placer à la racine.
2. `git fetch --unshallow 2>/dev/null; pip install --break-system-packages -q pillow; . _outils/installer_exiftool.sh; mkdir -p ../lot`

## A. Quatorze photos
Pour chaque entrée de `_outils/photos_ia.json` dont `img/photos/SLUG-guide.jpg` n'existe pas encore :
1. Ouvrir, dans cet ordre de préférence : https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo (modèle chinois d'Alibaba ; format 16:9, 1280×720), puis ChatGPT, puis Qwen.
2. Coller le champ `demande` tel quel et attendre l'image.
3. La regarder : mains, flamme et objets crédibles, aucun texte, aucune marque, aucun visage reconnaissable, geste sûr (réchaud dehors, bombe lacrymogène que personne ne tient).
   Un défaut : refaire une fois. Deuxième échec : noter le guide et passer au suivant.
4. L'afficher en grand, capturer l'image seule (1 000 pixels de large au minimum) et copier la capture dans `../lot/SLUG.jpg`.
5. Si la photo montre autre chose que prévu, corriger `alt` dans `photos_ia.json`.

Toutes les cinq photos : `python3 _outils/photos_lot.py ../lot`, étape C, puis vider `../lot`.

## B. Relecture des quatorze guides par une autre IA
Dans DeepSeek, puis Qwen ou Kimi, ChatGPT en dernier :
« Lis https://tousprets.fr/SLUG.html. Donne au plus 8 lignes : phrase exacte à corriger | pourquoi | phrase proposée | source officielle française ou européenne avec son adresse.
Cherche les erreurs de fait, les phrases trop longues et les mots compliqués. N'invente aucune source. »
Copier la réponse dans `_outils/relectures/SLUG.md`, avec le nom de l'IA et la date. **Ne modifier aucun guide** : le chef de projet vérifie d'abord chaque correction sur la source officielle.
Ordre : gaz-lacrymogene-yeux-que-faire, bombe-lacrymogene-loi-legitime-defense, ballon-eau-chaude-reserve-coupure-eau, puis les autres.

## C. Publier
1. `python3 _outils/controle.py` doit finir par « 0 erreur(s) ». Sinon, ne pas publier et donner le message d'erreur.
2. `git add -A && git commit -m "Photos des guides : SLUG, SLUG…" && git pull --no-rebase --no-edit origin main && git push origin HEAD:main`
3. Attendre une minute, ouvrir une page modifiée sur tousprets.fr et vérifier que la photo s'affiche.

## Compte rendu final, cinq lignes au plus
Photos posées, guides sautés, relectures enregistrées, IA utilisées, quotas atteints.
