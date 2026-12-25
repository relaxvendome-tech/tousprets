# Outils de génération du site (tousprets.fr)

## Après toute modification ou nouveau guide (procédure unique, déc. 2026)
```
python3 _outils/metadonnees.py                  # auteur, illustration et crédit, limite éditoriale (Pillow requis)
python3 _outils/balises_images.py               # métadonnées IPTC/XMP dans les fichiers image (exiftool requis)
python3 _outils/dates_editoriales.py --ecrire   # dates = dernière modification réelle du texte (historique git complet requis)
python3 _outils/catalogue.py                    # cartes, compteurs, recherche, sitemap, llms.txt, llms-full.txt, flux.xml
# ici : incrémenter CACHE_VERSION dans sw.js, puis
python3 _outils/hors_ligne.py                   # toujours en dernier : empreintes et lots des guides hors ligne
python3 _outils/controle.py                     # doit finir par « 0 erreur(s) »
python3 _outils/test_site.py                    # navigateur : 4 largeurs, clavier, hors ligne (Playwright requis)
```
Un second passage ne doit rien changer.

- **Hors ligne (v431)** : `cache-manifest.json` donne l'empreinte de chaque page et de chaque fichier installé. Le téléphone ne télécharge que ce qui a changé. GitHub Pages redate tous les fichiers à chaque publication : sans ce manifeste, tout repart. Oublié ou d'une autre version, il est ignoré : rien ne casse, mais le téléphone retélécharge 1,5 Mo par version. `controle.py` le signale.
- `offline-guides/lot-XX.json.gz` : les guides groupés pour la première installation (1,8 Mo au lieu de 3,8). Refaits seulement quand plus de 25 % des guides ont changé ; entre-temps, les pages modifiées se téléchargent une par une.
- `sw.js` : ne jamais rien attendre dans « activate » (toutes les pages se bloquent). Les guides sont compressés sur le téléphone (cache `tous-prets-guides-gzip-v1`), les photos vues ont leur propre cache, plafonné à 20 Mo.

- **Nouveau guide** : créer `page.html`, lancer la procédure. La rubrique vient de `catalogue.json`, d'une balise `<meta name="tp:rubrique" content="eau">`, ou à défaut de ses liens (signalé, à confirmer).
- **Écrire vite un guide** : `gabarit_guide.py` fabrique la page complète à partir du contenu (exemples : `guides_v375.py`, `guides_v376.py`, `guides_v376b.py`) ; `schema_guide.py` fait le visuel d'en-tête et de partage, à déclarer par `"visuel": "graphique"` dans `catalogue.json`. Relancer un fichier de contenu réécrit ses pages : toute retouche se fait dans ce fichier.
- **Nouvelle illustration** : l'ajouter à `img/photos/credits.json`, sinon `metadonnees.py` le signale.
- **Ne plus modifier à la main** : `sitemap.xml`, `flux.xml`, `search-index.json`, `llms-full.txt`, les listes de `llms.txt`, le compteur de `tous-les-guides.html`.
- `sitemap_v61.py` et `flux_rss.py` lancent désormais `catalogue.py`.
- « Vérifié le » n'est jamais changé par un script : cette date atteste une vérification humaine des sources.
- PDF hors ligne : `python3 _outils/pdf_bible_v63.py` (WeasyPrint) quand un guide qu'il contient change.
- `RELECTURE_PROFESSIONNELLE.md` : guides à faire relire par un professionnel. `familles.json` : maillage des six familles prioritaires.

## Procédure historique

Scripts Python utilisés pour produire les pages éditoriales. Ils supposent :
- le dépôt cloné dans `/home/claude/tousprets` ;
- ces scripts copiés dans `/home/claude/seo` (`cp _outils/* /home/claude/seo/`) ;
- les icônes Lucide (licence ISC) : `mkdir -p /home/claude/icons && cd /home/claude/icons && npm i lucide-static`.

Ordre :
1. `python3 qa.py` (régénère aussi les pages de `newpages.py`), `python3 pdfpage.py`, `python3 fralert.py`, `python3 hub.py` selon les pages modifiées ;
2. **toujours ensuite** `python3 redesign.py` : applique la présentation (en-tête, menu, héros, cartes) et refait `search-index.json` ;
3. ajouter la page au sitemap, à `CAT` dans `redesign.py` (catégorie + icône), incrémenter `CACHE_VERSION` dans `sw.js`.

## Images IA des guides (Gemini) — méthode la plus économe
1. Prompt Gemini : « Nouvelle image photoréaliste 16:9 illustrant le guide « TITRE » : scène concrète et réaliste en France, sans aucun texte ni écriture. »
2. Attendre ~60 s, JS : superposer en plein écran (position:fixed, object-fit:cover) la plus grande <img> du dernier `model-response`.
3. Une seule capture à l'échelle 1 (1150x639) → `bash _outils/inst_image_gemini.sh SLUG` (recadre, installe, retire de images_ia_a_faire.json, commit, push).
Pas de longues boucles JS dans browser_batch (l'extension plante) : utiliser des `wait`.

## Outils ajoutés le 23 décembre 2026
- `sources_liens.py` + `sources_officielles.json` : section « Sources officielles » cliquable et champ `citation` du JSON-LD. À lancer avant `metadonnees.py`.
- `atelier_gemini.py` + `commande_atelier.json` : Gemini (clé gratuite, secret GEMINI_API_KEY) compare les guides à leurs pages officielles dans GitHub Actions, sans jeton Claude. Modifier la commande (nouvel `id`) et pousser suffit à le lancer ; résultats dans la branche `atelier`, fichier resultats/ID.json. Rien n'est publié : relire chaque remarque. Quota gratuit : environ 20 demandes par jour avec le modèle rapide, puis le modèle léger. Le 24 décembre 2026 : 239 guides comparés à leur propre source et 57 à une autre page officielle ; il reste ceux dont la source est fermée aux robots (ameli.fr, info.gouv.fr, interieur.gouv.fr).
- `balises.py` : balises HTML mal fermées (appelé par `controle.py`). `audit_axe.py` : audit d'accessibilité avec axe-core.
- `grandes_images.py [DOSSIER]` : images de partage 1280 × 720 dans img/large (Google Discover), appelé par `photos_lot.py`.
- `faq_verifiees.json`, `faq_ajout.py` : questions proposées par les IA (atelier_ia.html), réponses vérifiées sur une page officielle, posées dans la FAQ et le JSON-LD.
- Photos : HiDream-O1-Image-Dev (licence MIT) fonctionne gratuitement dans sa page https://hidream-ai-hidream-o1-image-dev.hf.space (16:9, « Prompt Refine » décoché, une demande à la fois, environ une minute). Contrôler mains, faux textes et logos, puis `photos_lot.py`.
- `photos_ia.json`, `photos_lot.py`, `recadrer_capture.py`, `pose_image_guide.py` : photos des guides (`photos_provisoires.json` : photo prêtée en attendant).
- `atelier_photos.html` : crée les photos par une IA ouverte, sans jetons. `indexnow.html?depuis=AAAA-MM-JJ` : signale les pages modifiées à Bing et aux autres moteurs IndexNow.
  Ces deux pages s'ouvrent par https://raw.githack.com/relaxvendome-tech/tousprets/NUMERO_DE_COMMIT/_outils/NOM.html
- `missions_ia.md` : travail à confier aux autres IA dans Chrome (photos, relecture, sources, mesure GEO).
- `affiche_relais.py` : affiche A4 (PDF et image). `encart-kit-72h.html` : encart que d'autres sites intègrent ; ne pas changer son adresse. Page de relais : `guides_v385.py`.
- Ajout de sources sans déranger l'utilisateur : n'ouvrir avec WebFetch que des adresses rendues par une recherche ; les autres affichent une demande d'autorisation.

## Outils ajoutés le 24 décembre 2026
- Recherche du site : `search.js` sert au site et à l'appli (`TPSearch.cherche`). `recherche_phares.json` = mots courants dont un guide est LA réponse (il passe en premier) ; `alias_recherche*.json` = façons de parler ; `recherche_attendus.json` = recherches qui doivent réussir. `node _outils/test_recherche.mjs --detail` mesure tout, et `controle.py` l'appelle à chaque publication.
- Nouveau guide : `guides_vNNN.py` (gabarit `gabarit_guide.py`), photo prêtée dans `photos_provisoires.json`, liens entrants avec `lier.py CIBLE "Texte" PAGE…`, mots dans `alias_recherche2.json` et `recherche_phares.json`.
- `espaces.py` : mots collés (appelé par `metadonnees.py`). `textes_abimes.py` : phrases cassées, passages répétés, listes en double, questions absentes de la page (appelé par `controle.py`).
- `phrases_longues.py --poser RESULTATS.json` : pose les phrases coupées par une autre IA ; `valider()` refuse toute version qui perd un chiffre, une négation, une condition ou une nuance.
- `atelier_gemini.py` (GitHub Actions, commande dans `commande_atelier.json`, résultats dans la branche `atelier`) : missions « comparer » (par défaut), « langue », « phrases », « liens ». Une seule à la fois, une seule en attente.
- Second atelier : `atelier-2.yml`, commande `commande_atelier2.json` avec `"moteur":"qwen"` (Qwen 3.5 Omni, démonstration officielle, sans compte). Il tourne en parallèle du premier et sait faire toutes les missions. `"guides":"tous","pdf":600` compare chaque guide à ses propres sources (274 guides en 20 minutes) ; `"reference":[PDF]` compare à un long document officiel, avec `"domaine":"crise"` pour les guides qui ne parlent pas de secourisme. Une contradiction porte `confirmee` : lire celles-là d'abord, puis vérifier chaque point dans le passage officiel fourni avant de corriger.
- `liens_externes.py` : lancé par `liens.yml` (commande dans `commande_liens.json`, sans IA, tourne à part de l'atelier). `{"id":…,"tout":true}` vérifie tous les liens ; `{"id":…,"tester":[adresses],"chercher":[{"site","mots"}],"lire":[{"url","mots","limite","large","pages"}]}` teste des adresses, cherche dans les plans de site publics et rend les passages utiles d'une page ou d'un PDF officiel. C'est la façon la plus économe de vérifier un fait. Fermés à ce robot : info.gouv.fr, ameli.fr, economie.gouv.fr, interieur.gouv.fr ; lisibles : service-public.gouv.fr, sante.fr, georisques.gouv.fr, inrs.fr, ars.sante.fr, les PDF de securite-civile.interieur.gouv.fr. Dans `lire`, `"liens":"mots"` rend les adresses d'une page de liste (utile pour suivre les actualités de service-public.gouv.fr, sante.gouv.fr ou ecologie.gouv.fr).
- Une adresse officielle change : corriger la page ET `sources_officielles.json`, sinon `sources_liens.py` remet l'ancienne. `"reconnue": true` dans ce fichier : organisme étranger ou privé cité à la main.
- `sources_affichees.py` : la ligne « Sources : … » en haut d'un guide reprend le nom des organismes réellement liés dans la page. À lancer après `sources_liens.py`.
- `mailler.py [--poser] [MIN]` + `liens_manuels.json` : guides peu reliés, et liens à leur donner depuis d'autres guides.
- Atelier, clé `"reference": [PDF officiels]` : Step compare chaque guide aux extraits les plus proches de ces documents. Premiers secours : références nationales PSC et PSE de juillet 2026, page https://www.securite-civile.interieur.gouv.fr/documentation/secourisme-et-associations/secourisme-references-techniques-nationales.html (nouvelle édition chaque été).
- `controle.py` refuse les notes de travail d'une IA oubliées dans le texte (« à contrôler avant publication »…).
- Une autre session peut publier en même temps : toujours `git fetch` puis `git rebase origin/main` ; en cas de conflit sur `search-index.json`, garder n'importe quelle version puis relancer `catalogue.py`.
