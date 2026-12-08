directeur UX + expert GEO/SEO + ancien cadre de la sécurité civile. Navigue réellement sur https://tousprets.fr (accueil, /tous-les-guides.html, 4-5 guides au hasard, l'appli /app ou équivalent, la page PDF hors ligne, mobile ET desktop). Objectif : que ce soit LE site de référence en France en cas de crise, digne d'être repris par l'État. Livre un audit sans complaisance, classé par impact, des 25 améliorations les plus utiles pour une expérience enrichissante : navigation (trouver la bonne fiche en 10 s en panique), parcours 'urgence maintenant' vs 'je me prépare', outils interactifs manquants (calculateurs de stock d'eau/nourriture, kit selon foyer, plan familial imprimable, quiz, checklists cochables hors ligne, minuteurs), accessibilité RGAA, lisibilité, confiance (sources, date de mise à jour, auteurs), maillage, hors-ligne, partage, contenu manquant. Pour chacune : problème constaté (avec URL), solution précise, et si c'est du code front, le snippet HTML/CSS/JS vanilla prêt à intégrer (site statique, pas de framework). Réponds dans un seul bloc de code markdown.

Afficher plus
Réfléchi pendant 58s
ChatGPT a dit :
Markdown
# AUDIT STRATÉGIQUE DE TOUSPRETS.FR
## UX, sécurité civile, accessibilité, résilience numérique, SEO et GEO
### 8 décembre 2026 — 25 améliorations classées par impact

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DIAGNOSTIC GÉNÉRAL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PAGES RÉELLEMENT CONSULTÉES :

- https://tousprets.fr/
- https://tousprets.fr/tous-les-guides.html
- https://tousprets.fr/black-out-que-faire.html
- https://tousprets.fr/arret-cardiaque-massage-defibrillateur.html
- https://tousprets.fr/inondation-que-faire.html
- https://tousprets.fr/frigo-congelateur-coupure-electricite.html
- https://tousprets.fr/fr-alert-que-faire.html
- https://tousprets.fr/aide-application.html
- https://tousprets.fr/accessibilite.html
- https://tousprets.fr/sources.html
- https://tousprets.fr/plan-familial-mise-en-surete.html
- https://tousprets.fr/checklist-kit-urgence-72h.html
- https://tousprets.fr/diagnostic-suis-je-pret.html
- https://tousprets.fr/kit-de-survie-gouvernement-pdf.html

LIMITES DE L'AUDIT :

Les pages publiques ont été réellement ouvertes et leur contenu
textuel et leur structure de navigation examinés.

Le navigateur connecté est disponible en lecture, mais ne permet
pas dans cette session de naviguer librement, de modifier la taille
de la fenêtre ou de simuler un téléphone.

Je n'ai donc pas pu réaliser de nouveaux tests visuels desktop
et mobile, ni mesurer les performances réelles, ni tester
physiquement l'application en mode avion.

L'URL /app n'a pas répondu à mon outil. L'accueil contient cependant
l'interface du calculateur et les accès à l'application.

La page consacrée au PDF gouvernemental et la checklist imprimable
ont été ouvertes. Les fichiers PDF eux-mêmes n'ont pas été audités.

Les snippets ci-dessous sont des composants vanilla autonomes ou
des modèles d'intégration. Ils n'ont pas été exécutés dans le site.
Les nouveaux chemins et identifiants sont explicitement proposés
et doivent être intégrés au générateur existant.

ÉVALUATION INDICATIVE SUR 10
(non issue d'un audit instrumenté) :

Richesse documentaire             9/10
Utilité pour la préparation       9/10
Organisation de l'information    7/10
Accès aux consignes vitales        6/10
Outils de préparation             8/10
Confiance éditoriale              6/10
Potentiel SEO/GEO                 8/10
Accessibilité effective           Non mesurée
Résilience hors ligne effective   Non mesurée
Maturité institutionnelle         6/10

VERDICT :

Tous prêts possède désormais suffisamment de contenu pour devenir
une véritable plateforme citoyenne de préparation aux crises.

L'index consulté annonce 263 guides. Le calculateur couvre déjà
plusieurs durées, la composition du foyer et les stocks.
Le diagnostic, les checklists, le plan familial, les contacts,
le mode urgence et les fonctions hors ligne existent déjà.

Il serait contre-productif de recréer ces fonctionnalités.

Le principal chantier n'est plus la quantité de contenu.
C'est la transformation de cette richesse documentaire en un
outil immédiatement exploitable sous stress.

Un citoyen paniqué ne veut pas parcourir une encyclopédie.
Il veut savoir quoi faire maintenant, dans le bon ordre,
sans devoir interpréter une information ambiguë.

Tous prêts doit devenir simultanément :

1. Un outil de réaction immédiate.
2. Un assistant personnel de préparation.
3. Une bibliothèque de référence vérifiable.
4. Un outil autonome lorsque les réseaux disparaissent.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
P0 — PRIORITÉ VITALE ET INSTITUTIONNELLE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 01 — RECONSTRUIRE L'ENTRÉE DU SITE AUTOUR DE DEUX PARCOURS

Impact : 10/10
Effort : faible

URL : https://tousprets.fr/

PROBLÈME CONSTATÉ :

L'accueil privilégie la constitution du kit 72 h et son calculateur.
Le mode urgence existe, mais il n'est pas le sujet principal du
titre d'accueil.

Le visiteur confronté à une crise et celui qui souhaite préparer
son foyer arrivent sur une interface principalement orientée stock.

SOLUTION :

Placer deux entrées majeures immédiatement après le titre :

- Une urgence est en cours.
- Je prépare mon foyer.

Conserver intégralement le calculateur existant.
Créer une page statique /urgence.html dédiée à la réaction immédiate.

CODE HTML :

<section class="tp-entry" aria-label="Choisir votre situation">
  <a class="tp-entry-urgent" href="/urgence.html">
    <strong>Une urgence est en cours</strong>
    <span>Trouver les bons réflexes immédiatement</span>
  </a>
  <a class="tp-entry-prepare" href="#preparation">
    <strong>Je prépare mon foyer</strong>
    <span>Calculer mes réserves et organiser mon kit</span>
  </a>
</section>

CODE CSS :

.tp-entry {
  display:grid;
  grid-template-columns:repeat(2,minmax(0,1fr));
  gap:12px;
  margin-block:20px;
}
.tp-entry a {
  display:flex;
  flex-direction:column;
  justify-content:center;
  gap:6px;
  padding:20px;
  min-height:104px;
  border-radius:12px;
  text-decoration:none;
  line-height:1.4;
}
.tp-entry strong {font-size:1.2rem;}
.tp-entry-urgent {background:#a71926;color:#fff;}
.tp-entry-prepare {background:#173d63;color:#fff;}
@media(max-width:600px) {
  .tp-entry {grid-template-columns:1fr;}
}

INTÉGRATION :

Ajouter id="preparation" à la section du calculateur existant.
Ne pas créer un deuxième calculateur.

CRITÈRE DE RÉUSSITE :

Chaque parcours doit être accessible immédiatement, sans
ouverture de menu ni défilement important sur mobile.


## 02 — CRÉER UN CENTRE DE RÉACTION IMMÉDIATE

Impact : 10/10
Effort : moyen

URL concernée : https://tousprets.fr/tous-les-guides.html
Nouvelle URL proposée : https://tousprets.fr/urgence.html

PROBLÈME CONSTATÉ :

Le répertoire général comporte 263 guides, organisés dans
16 rubriques et plusieurs filtres de public.

Cette richesse convient à l'exploration documentaire, mais
pas nécessairement à une recherche sous stress.

SOLUTION :

Créer une page extrêmement légère, distincte du répertoire.

Aucune grande photographie.
Aucun texte introductif long.
Aucun accordéon obligatoire.
Aucun questionnaire avant les consignes.

HTML :

<main id="contenu">
  <h1>Que se passe-t-il ?</h1>
  <p>En cas de danger immédiat, contactez les secours.</p>

  <p><a class="tp-call" href="tel:112">Appeler le 112</a></p>

  <nav class="tp-urgent-grid" aria-label="Situations d'urgence">
    <a href="/arret-cardiaque-massage-defibrillateur.html">
      Une personne ne respire plus normalement
    </a>
    <a href="/incendie-habitation-evacuation.html">
      Incendie ou fumée
    </a>
    <a href="/inondation-que-faire.html">Inondation</a>
    <a href="/fuite-gaz-odeur-gaz-que-faire.html">Odeur de gaz</a>
    <a href="/black-out-que-faire.html">Coupure électrique générale</a>
    <a href="/coupure-eau-que-faire.html">Plus d'eau potable</a>
    <a href="/fr-alert-que-faire.html">J'ai reçu une alerte</a>
    <a href="/accident-route-que-faire.html">Accident de la route</a>
    <a href="/canicule-que-faire.html">Forte chaleur</a>
    <a href="/tous-les-guides.html">Autres situations</a>
  </nav>

  <p>Les consignes des autorités et des secours priment toujours.</p>
</main>

CSS :

.tp-urgent-grid {
  display:grid;
  grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));
  gap:10px;
}
.tp-urgent-grid a {
  display:flex;
  align-items:center;
  min-height:56px;
  padding:14px;
  border:1px solid currentColor;
  border-radius:8px;
  font-weight:650;
}

IMPORTANT :

Cette page doit fonctionner sans JavaScript et être incluse
dans le premier téléchargement hors ligne.

Ne jamais présenter le site comme un service de régulation
médicale ou de dispatch des secours.


## 03 — METTRE LES GESTES VITAUX AVANT LES PHOTOGRAPHIES

Impact : 10/10
Effort : moyen

URL :
https://tousprets.fr/arret-cardiaque-massage-defibrillateur.html
https://tousprets.fr/inondation-que-faire.html
https://tousprets.fr/black-out-que-faire.html

PROBLÈME CONSTATÉ :

Sur les fiches consultées, les illustrations précèdent souvent
les instructions détaillées.

La fiche arrêt cardiaque donne une réponse initiale pertinente,
mais les gestes numérotés arrivent après les métadonnées,
l'image et le sommaire.

La fiche inondation possède déjà un bloc essentiel structuré.
C'est ce modèle qu'il faut généraliser et déplacer plus haut.

SOLUTION :

Ordre obligatoire des fiches d'urgence :

1. Titre.
2. Gestes immédiats.
3. Actions interdites.
4. Numéro d'urgence pertinent.
5. Sources et date de vérification.
6. Explications complémentaires.
7. Illustrations non indispensables et sommaire.

EXEMPLE POUR UNE INONDATION :

<section class="tp-action-box" id="agir-maintenant"
         aria-labelledby="agir-titre">
  <h2 id="agir-titre">À faire immédiatement</h2>
  <ol>
    <li>Gagnez un étage ou un point haut accessible sans danger.</li>
    <li>Ne vous engagez pas dans une zone inondée.</li>
    <li>Suivez les consignes des autorités.</li>
    <li>Si vous êtes en danger, appelez le 112.</li>
  </ol>
</section>

CSS :

.tp-action-box {
  border:2px solid #a71926;
  border-inline-start-width:6px;
  border-radius:8px;
  padding:16px;
  margin-block:16px;
}
.tp-action-box li {
  margin-block:10px;
  line-height:1.55;
}
.tp-action-box h2 {margin-top:0;}

SOURCE :

https://www.georisques.gouv.fr/
https://www.vigicrues.gouv.fr/

Cette restructuration doit être réalisée à partir des consignes
validées de chaque fiche, jamais par génération automatique
non contrôlée de nouveaux conseils médicaux.


## 04 — UNIFIER TOUS LES GABARITS DE GUIDES

Impact : 10/10
Effort : moyen

URL :
https://tousprets.fr/arret-cardiaque-massage-defibrillateur.html
https://tousprets.fr/fr-alert-que-faire.html

PROBLÈME CONSTATÉ :

La fiche arrêt cardiaque présente une structure de navigation
différente de celle de FR-Alert et des guides historiques.

Elle expose notamment une longue liste de liens généraux avant
son titre, alors que les autres fiches possèdent un autre menu
et une recherche transversale.

L'existence de plusieurs gabarits augmente également le risque
de divergence lors des corrections de sécurité et d'accessibilité.

SOLUTION :

Un seul générateur de pages et un seul modèle de navigation.

Créer des champs éditoriaux structurés :

- title
- summary
- emergency
- immediateActions
- prohibitedActions
- emergencyNumbers
- sources
- datePublished
- dateModified
- dateReviewed
- author
- reviewer
- relatedGuides

Structure HTML commune :

<body>
  <a class="tp-skip" href="#contenu">Aller au contenu</a>
  <header><!-- En-tête commun --></header>
  <main id="contenu">
    <article>
      <h1><!-- Titre --></h1>
      <!-- Résumé -->
      <!-- Gestes immédiats -->
      <!-- Interdictions -->
      <!-- Sources et dates -->
      <!-- Corps du guide -->
      <!-- Guides associés -->
    </article>
  </main>
  <footer><!-- Pied de page commun --></footer>
</body>

Les différents types de guides doivent partager ce socle tout
en conservant des blocs conditionnels adaptés à leur sujet.

Ne pas afficher les numéros d'urgence comme des appels à
l'action identiques sur les guides purement documentaires.


## 05 — RECHERCHE INTELLIGENTE PAR SITUATION ET SYMPTÔME

Impact : 10/10
Effort : moyen

URL : https://tousprets.fr/tous-les-guides.html

PROBLÈME CONSTATÉ :

La recherche et les filtres existent déjà.

En revanche, la capacité à reconnaître les fautes de frappe,
les synonymes et les formulations spontanées n'a pas pu
être vérifiée.

Un utilisateur ne connaît pas forcément les termes médicaux
ou techniques employés dans les titres.

SOLUTION :

Enrichir l'index existant avec des synonymes validés.

EXEMPLES :

"bébé s'étouffe" → étouffement du nourrisson
"ne respire plus" → arrêt cardiaque
"plus de courant" → coupure d'électricité
"eau marron" → eau potentiellement non potable
"odeur de gaz" → fuite de gaz
"téléphone hurle" → FR-Alert
"personne inconsciente" → perte de connaissance

Ne pas établir de diagnostic médical automatique.
Proposer plusieurs fiches lorsque la requête est ambiguë.

JS À INTÉGRER AU MOTEUR EXISTANT :

const tpNormalize = value => String(value)
  .normalize("NFD")
  .replace(/[\u0300-\u036f]/g, "")
  .toLowerCase()
  .replace(/[^a-z0-9\s]/g, " ")
  .replace(/\s+/g, " ")
  .trim();

const tpAliases = {
  "arret-cardiaque-massage-defibrillateur": [
    "ne respire plus",
    "respire bizarrement",
    "massage cardiaque"
  ],
  "black-out-que-faire": [
    "panne generale",
    "plus de courant partout",
    "blackout"
  ],
  "fuite-gaz-odeur-gaz-que-faire": [
    "odeur de gaz",
    "ca sent le gaz"
  ]
};

function tpSearchScore(guide, query) {
  const q = tpNormalize(query);
  if (!q) return 0;

  const title = tpNormalize(guide.title);
  const aliases = (tpAliases[guide.slug] || []).map(tpNormalize);
  const body = tpNormalize(guide.description || "");
  const words = q.split(" ").filter(Boolean);
  const haystack = [title, body, ...aliases].join(" ");

  let score = 0;
  if (title.includes(q)) score += 100;
  if (aliases.some(a => a === q)) score += 120;
  if (aliases.some(a => a.includes(q))) score += 70;
  if (words.every(w => haystack.includes(w))) score += 40;
  score += words.filter(w => haystack.includes(w)).length * 5;

  return score;
}

function tpRankGuides(guides, query) {
  return guides
    .map(guide => ({guide, score:tpSearchScore(guide, query)}))
    .filter(result => result.score > 0)
    .sort((a,b) => b.score - a.score)
    .map(result => result.guide);
}

Le dictionnaire de synonymes doit être fourni localement
et disponible sans Internet.

OBJECTIF :

90 % des recherches prioritaires doivent conduire à une fiche
pertinente parmi les trois premiers résultats.

Cet objectif doit être mesuré, pas simplement annoncé.


## 06 — TÉLÉCHARGER UN VÉRITABLE PACK D'URGENCE HORS LIGNE

Impact : 10/10
Effort : moyen à important

URL : https://tousprets.fr/aide-application.html

PROBLÈME CONSTATÉ :

L'aide indique qu'une page jamais consultée peut être inaccessible
hors ligne.

C'est une faiblesse majeure pour un outil qui a vocation à servir
pendant une interruption des réseaux.

L'accueil affiche par ailleurs une promesse de fonctionnement
hors ligne intégral, plus large que les limites décrites dans l'aide.

SOLUTION :

Proposer deux téléchargements explicites :

- Pack essentiel : fiches vitales et principaux scénarios.
- Bibliothèque complète : tous les guides disponibles.

Générer un manifeste versionné à chaque publication, contenant
les pages et leurs dépendances locales.

Afficher :

- Nombre de pages effectivement enregistrées.
- Taille estimée.
- Date de la version.
- Échec ou réussite du téléchargement.
- Instructions de vérification en mode avion.

EXTRAIT JS POUR LE SERVICE WORKER EXISTANT :

async function tpDownloadPack(manifest, cacheName, progress) {
  const urls = [...new Set(manifest.urls)].map(path => {
    const url = new URL(path, self.location.origin);
    if (url.origin !== self.location.origin) {
      throw new Error("Ressource externe interdite");
    }
    return url.href;
  });

  const cache = await caches.open(cacheName);
  let completed = 0;

  for (const url of urls) {
    const response = await fetch(url, {cache:"reload"});

    if (!response.ok || response.redirected) {
      throw new Error("Téléchargement impossible : " + url);
    }

    await cache.put(url, response);
    completed++;

    if (progress) progress(completed, urls.length);
  }

  return {completed, total:urls.length};
}

INTÉGRATION IMPÉRATIVE :

- Utiliser un cache temporaire propre à la version.
- Ne rendre cette version active qu'après réussite complète.
- Conserver l'ancienne version jusqu'à validation.
- Nettoyer le cache temporaire en cas d'échec.
- Adapter le gestionnaire fetch existant pour servir le pack actif.
- Prévoir les erreurs de quota et les suppressions par le navigateur.
- Ne jamais écraser ou supprimer les données personnelles du stock.

Ce snippet constitue la fonction de téléchargement, pas un
service worker complet à substituer à celui du site.

L'utilisateur doit pouvoir télécharger le pack sans ouvrir
manuellement 263 pages.


## 07 — AFFICHER UN ÉTAT HORS LIGNE RÉELLEMENT FIABLE

Impact : 10/10
Effort : faible à moyen

URL :
https://tousprets.fr/
https://tousprets.fr/aide-application.html

PROBLÈME CONSTATÉ :

L'aide recommande d'ouvrir l'application en mode avion pour
vérifier son fonctionnement.

Cette vérification ne suffit pas à démontrer que l'ensemble
des fiches et outils indispensables sont disponibles.

SOLUTION :

Distinguer trois états :

- Connexion réseau disponible ou indisponible.
- Pack d'urgence enregistré ou incomplet.
- Date de la dernière vérification de son contenu.

HTML :

<p id="tp-network" role="status"></p>
<p id="tp-pack-state"></p>
<button type="button" id="tp-check-cache">
  Vérifier mes fiches hors ligne
</button>

JS :

const networkOutput = document.getElementById("tp-network");

function tpNetworkState() {
  networkOutput.textContent = navigator.onLine
    ? "Connexion réseau détectée"
    : "Mode hors ligne : les données en direct sont indisponibles";
}

window.addEventListener("online", tpNetworkState);
window.addEventListener("offline", tpNetworkState);
tpNetworkState();

async function tpVerifyPack(urls, cacheName) {
  const cache = await caches.open(cacheName);
  let available = 0;

  for (const url of urls) {
    const response = await cache.match(url);
    if (response && response.ok) available++;
  }

  return {available, total:urls.length};
}

Brancher le bouton sur le manifeste du pack actif et afficher
le résultat dans tp-pack-state.

ATTENTION :

navigator.onLine est seulement un indicateur réseau.
Il ne garantit pas l'accès à Internet.

Un cache enregistré aujourd'hui peut être supprimé ultérieurement
par le système. Le papier reste indispensable.


## 08 — CORRIGER LA DÉCLARATION RGAA ET RÉALISER UN AUDIT COMPLET

Impact : 10/10
Effort : important

URL : https://tousprets.fr/accessibilite.html

PROBLÈME CONSTATÉ :

La déclaration indique une conformité partielle au RGAA tout
en précisant qu'aucun taux de conformité aux 106 critères
n'a été établi.

Les tests axe-core et clavier constituent un excellent premier
travail, mais ne démontrent pas à eux seuls une conformité RGAA.

Dans le cadre du RGAA, le statut partiellement conforme nécessite
des résultats d'audit établissant au moins 50 % de conformité.

SOLUTION :

En attendant un audit valide, employer une formulation transparente :

« Accessibilité : conformité RGAA non établie.
Des tests automatisés et des vérifications clavier ont été réalisés.
Un audit complet reste nécessaire. »

Si l'éditeur choisit de suivre strictement le modèle réglementaire,
le statut correspondant est non conforme en l'absence de résultats
d'audit valides.

L'assujettissement juridique exact de ce site citoyen indépendant
doit être distingué de son engagement volontaire à respecter le RGAA.

AUDIT À RÉALISER :

- Navigation exclusivement au clavier.
- NVDA sous Windows.
- VoiceOver sous iOS.
- TalkBack sous Android.
- Zoom à 200 % et redistribution à 320 pixels CSS.
- Contrastes de tous les états interactifs.
- Ordre de lecture.
- Libellés des formulaires.
- Gestion du focus.
- Messages d'erreur.
- Alternatives aux illustrations.
- Accessibilité des documents PDF.

SOURCE OFFICIELLE :

https://accessibilite.numerique.gouv.fr/
https://accessibilite.numerique.gouv.fr/obligations/declaration-accessibilite/

Un audit complet peut être réalisé en interne s'il suit la méthode
requise. L'absence de prestataire externe n'est pas en elle-même
le problème.


## 09 — CRÉER UNE BARRE D'ACTION D'URGENCE COHÉRENTE

Impact : 9,8/10
Effort : faible

URL : toutes les fiches et l'accueil.

PROBLÈME CONSTATÉ :

Les mentions d'urgence existent déjà, mais leur présentation
diffère selon les modèles de pages.

Certaines fiches décrivent encore trop restrictivement le 114.

SOLUTION :

Créer un bloc transversal, avec des appels directs appropriés
et une explication claire des services.

HTML :

<nav class="tp-emergency-actions" aria-label="Accès aux secours">
  <a href="tel:112">112 — Urgence</a>
  <a href="/urgence.html">Bons réflexes</a>
</nav>

Sur la page urgence :

<ul class="tp-numbers">
  <li><a href="tel:15">15 — Urgence médicale</a></li>
  <li><a href="tel:17">17 — Police et gendarmerie</a></li>
  <li><a href="tel:18">18 — Sapeurs-pompiers</a></li>
  <li><a href="tel:112">112 — Numéro européen d'urgence</a></li>
  <li><a href="sms:114">114 — Urgence par SMS</a></li>
</ul>

<p>
  Le 114 est destiné aux personnes sourdes, sourdaveugles,
  malentendantes et aphasiques. Il est également accessible
  par SMS aux personnes en danger qui ne peuvent pas parler.
</p>

CSS :

.tp-emergency-actions {
  display:flex;
  flex-wrap:wrap;
  gap:8px;
  background:#fff;
  border:1px solid #a71926;
  padding:8px;
}
.tp-emergency-actions a {
  display:flex;
  justify-content:center;
  align-items:center;
  flex:1 1 130px;
  min-height:48px;
  color:#a71926;
  font-weight:700;
}

Si la barre devient fixe sur mobile, réserver sa hauteur
dans la page et vérifier qu'elle ne masque jamais le focus.

SOURCE :

https://www.service-public.gouv.fr/particuliers/vosdroits/F33954
https://www.urgence114.fr/


## 10 — RENDRE LA RESPONSABILITÉ ÉDITORIALE VÉRIFIABLE

Impact : 9,8/10
Effort : organisationnel

URL :
https://tousprets.fr/sources.html
https://tousprets.fr/arret-cardiaque-massage-defibrillateur.html

PROBLÈME CONSTATÉ :

Les guides comportent des sources, des dates et une signature
éditoriale, ce qui est positif.

Cependant, une signature collective et une liste de références
ne démontrent pas une validation médicale ou opérationnelle
par une personne qualifiée.

SOLUTION :

Créer une page publique présentant :

- Le responsable éditorial réel.
- Son expérience professionnelle vérifiable.
- La méthode de rédaction.
- L'utilisation éventuelle d'outils d'IA.
- Les limites de cette utilisation.
- Les relecteurs externes effectivement impliqués.
- Les règles de validation des fiches sensibles.
- Les conflits d'intérêts éventuels.

Créer trois statuts éditoriaux :

1. Rédigé à partir de sources officielles.
2. Vérifié documentairement contre les sources primaires.
3. Relu par un professionnel qualifié identifié.

Ne jamais confondre ces trois niveaux.

EXEMPLE HTML :

<aside class="tp-editorial" aria-label="Informations éditoriales">
  <p>Responsable éditorial :
    <a href="/pourquoi.html">Présentation de l'éditeur</a>
  </p>
  <p>Validation : vérification documentaire des sources.</p>
  <p>Relecture professionnelle : non renseignée.</p>
  <p><a href="/sources.html">Méthode et signalement d'erreurs</a></p>
</aside>

PRIORITÉ INSTITUTIONNELLE :

Faire relire en premier les guides d'arrêt cardiaque,
d'étouffement, d'hémorragie, de brûlure, d'intoxication,
de détresse respiratoire et de risques électriques.

Une collaboration réelle avec des professionnels serait
beaucoup plus valorisante que l'ajout de centaines de fiches
supplémentaires.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
P1 — EXPÉRIENCE UTILISATEUR ET UTILITÉ QUOTIDIENNE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 11 — REMPLACER LE SCORE GLOBAL PAR DES INDICATEURS CRITIQUES

Impact : 9,5/10
Effort : moyen

URL : https://tousprets.fr/

PROBLÈME CONSTATÉ :

L'interface affiche une progression globale du stock et
un inventaire comprenant plusieurs dizaines de références.

Un taux global élevé peut être trompeur si des besoins
essentiels ne sont pas satisfaits.

La préparation à une crise ne peut pas être assimilée
à un simple pourcentage d'objets possédés.

SOLUTION :

Conserver le score actuel, mais le rendre secondaire.

Afficher en premier :

- Eau potable : quantité manquante.
- Repas sans cuisson : autonomie estimée.
- Traitements indispensables : vérification à effectuer.
- Éclairage autonome : disponible ou non.
- Information hors ligne : disponible ou non.
- Plan familial : renseigné ou non.

JS À CONNECTER AUX DONNÉES EXISTANTES :

function tpWaterSummary(people, days, stockLitres) {
  const n = Math.max(0, Number(people) || 0);
  const d = Math.max(0, Number(days) || 0);
  const stock = Math.max(0, Number(stockLitres) || 0);

  const target = n * d * 2;

  return {
    target,
    missing: Math.max(0, target - stock),
    estimatedDays: n > 0 ? stock / (n * 2) : null
  };
}

Afficher clairement que le calcul applique un repère de
planification et ne représente pas les besoins physiologiques
exacts d'une personne.

Ne pas employer de badge « Vous êtes en sécurité » lorsque
le stock atteint 100 %.


## 12 — ENRICHIR LE CALCULATEUR D'EAU EXISTANT

Impact : 9,5/10
Effort : faible

URL :
https://tousprets.fr/
https://tousprets.fr/combien-eau-stocker-par-personne.html

PROBLÈME CONSTATÉ SUR L'ACCUEIL :

Le calculateur utilise déjà 2 litres par personne et par jour,
soit 6 litres pour 72 heures.

Ce repère correspond à la réserve de référence du kit officiel.
Il ne couvre pas nécessairement les autres usages domestiques.

SOLUTION :

Ajouter des lignes séparées pour :

- Réserve potable du foyer.
- Besoins particuliers des nourrissons.
- Eau potable destinée aux animaux.
- Eau supplémentaire pour la cuisine.
- Eau destinée à l'hygiène et aux sanitaires.

Les besoins particuliers doivent être saisis ou confirmés,
et non déduits d'un coefficient universel.

HTML :

<div>
  <label for="tp-water-days">Durée en jours</label>
  <input id="tp-water-days" type="number" min="1" max="90" value="3">

  <label for="tp-water-people">Nombre de personnes</label>
  <input id="tp-water-people" type="number" min="1" max="100" value="1">

  <label for="tp-water-extra">Eau supplémentaire par jour (L)</label>
  <input id="tp-water-extra" type="number" min="0"
         max="1000" step="0.5" value="0">

  <output id="tp-water-result" aria-live="polite"></output>
</div>

JS :

function tpCalculateWater() {
  const ids = ["tp-water-people","tp-water-days","tp-water-extra"];
  const fields = ids.map(id => document.getElementById(id));
  const result = document.getElementById("tp-water-result");

  if (!fields.every(field => field.checkValidity() && field.value !== "")) {
    result.textContent = "Vérifiez les quantités saisies.";
    return;
  }

  const [people,days,extra] = fields.map(field => Number(field.value));
  const baseline = people * days * 2;

  result.textContent =
    `Réserve potable de référence : ${baseline} L. ` +
    `Réserve supplémentaire choisie : ${extra * days} L. ` +
    `Total à prévoir : ${baseline + extra * days} L.`;
}

["tp-water-people","tp-water-days","tp-water-extra"].forEach(id => {
  document.getElementById(id).addEventListener("input",tpCalculateWater);
});
tpCalculateWater();

Dans le site réel, réutiliser les champs existants plutôt que
créer un deuxième formulaire de composition du foyer.

SOURCE :

https://www.info.gouv.fr/risques/se-preparer-a-une-situation-durgence


## 13 — AJOUTER UN MODE ALIMENTATION « SANS CUISSON »

Impact : 9,3/10
Effort : moyen

URL : https://tousprets.fr/

PROBLÈME CONSTATÉ :

L'inventaire alimentaire contient notamment des pâtes, du riz,
de la farine et des aliments nécessitant potentiellement
une préparation ou une conservation particulière.

Ces aliments sont utiles dans un stock de longue durée,
mais ne doivent pas être comptés indistinctement dans
l'autonomie immédiate sans cuisson.

SOLUTION :

Ajouter des caractéristiques aux données produits :

- edibleWithoutCooking
- needsWater
- needsRefrigerationAfterOpening
- portionsPerUnit
- unsuitableForSpecificDiets

Créer un filtre spécifique :

« Je n'ai ni électricité, ni gaz, ni réfrigérateur. »

JS :

function tpNoCookingStock(items) {
  return items.filter(item =>
    item.edibleWithoutCooking === true &&
    item.needsCooking !== true
  );
}

function tpAvailablePortions(items) {
  return tpNoCookingStock(items).reduce((total,item) => {
    const quantity = Math.max(0, Number(item.quantity) || 0);
    const portions = Math.max(0, Number(item.portionsPerUnit) || 0);
    return total + quantity * portions;
  },0);
}

Les portions doivent provenir des conditionnements réels.
Ce calcul ne démontre ni l'équilibre nutritionnel ni la
couverture des besoins énergétiques.

Afficher également une recommandation pour les petits
conditionnements lorsque le réfrigérateur est indisponible.


## 14 — AJOUTER UN MODE DE PRÉPARATION PAR PETIT BUDGET

Impact : 9/10
Effort : moyen

URL : https://tousprets.fr/

PROBLÈME CONSTATÉ :

L'utilisateur peut régler les quantités et enregistrer son stock.
Un guide consacré à la préparation économique existe.

Le parcours gagnerait à rapprocher directement les ressources
financières disponibles des articles manquants.

SOLUTION :

Ajouter une option :

« Je dispose de 10 €, 20 €, 50 € ou d'un budget personnalisé. »

L'utilisateur renseigne les prix constatés localement.
L'application classe ensuite les besoins non satisfaits
selon leur importance.

Ne pas inventer de prix nationaux ni de panier prétendument
garanti à un montant donné.

JS :

function tpBudgetPriorities(items, budget) {
  let remaining = Math.max(0, Math.round(Number(budget) * 100) || 0);

  return [...items]
    .sort((a,b) => a.priority - b.priority)
    .map(item => {
      const price = Math.round(Number(item.price) * 100);
      const missing = Math.max(0, Math.ceil(Number(item.missing) || 0));

      if (!Number.isFinite(price) || price <= 0) {
        return {...item, planned:0, needsPrice:true};
      }

      const quantity = Math.min(missing, Math.floor(remaining / price));
      remaining -= quantity * price;

      return {...item, planned:quantity, remainingBudget:remaining / 100};
    });
}

La priorité des produits doit être fixée éditorialement.

L'outil doit commencer par les biens que le foyer possède déjà
et éviter toute incitation aux achats excessifs.


## 15 — TRANSFORMER LE PLAN FAMILIAL EN DOCUMENT PERSONNALISABLE

Impact : 9/10
Effort : moyen

URL : https://tousprets.fr/plan-familial-mise-en-surete.html

PROBLÈME CONSTATÉ :

La page explique déjà la préparation du plan familial.
L'application possède également un espace de contacts.

Il faut rapprocher ces fonctions pour produire un véritable
document familial exploitable sur papier.

SOLUTION :

Ajouter un formulaire imprimable comprenant :

- Point de rendez-vous proche.
- Point de rendez-vous hors quartier.
- Contact de confiance extérieur à la zone.
- Organisation de la prise en charge des enfants.
- Personnes nécessitant une aide.
- Localisation des équipements et coupures.
- Fréquences de radio utiles.
- Date du dernier exercice familial.

HTML :

<form id="tp-family-plan" autocomplete="off">
  <label for="tp-meeting-near">Point de rendez-vous proche</label>
  <input id="tp-meeting-near" name="meetingNear" maxlength="160">

  <label for="tp-meeting-far">Point de rendez-vous hors quartier</label>
  <input id="tp-meeting-far" name="meetingFar" maxlength="160">

  <label for="tp-family-contact">Contact extérieur</label>
  <input id="tp-family-contact" name="contact" maxlength="160">

  <label for="tp-family-help">Personnes à aider et organisation</label>
  <textarea id="tp-family-help" name="help" rows="4"></textarea>

  <label for="tp-family-radio">Radios et fréquences locales</label>
  <input id="tp-family-radio" name="radio" maxlength="160">

  <button type="button" id="tp-print-plan">Imprimer mon plan</button>
</form>

JS :

document.getElementById("tp-print-plan").addEventListener("click", () => {
  window.print();
});

CSS :

#tp-family-plan label {display:block;margin-top:12px;}
#tp-family-plan input,
#tp-family-plan textarea {
  width:100%;
  box-sizing:border-box;
  font:inherit;
}

@media print {
  #tp-print-plan {display:none;}
  #tp-family-plan {break-inside:avoid;}
}

Le bouton peut utiliser le système d'impression existant.

Prévoir des champs imprimés sous forme de texte lisible,
notamment pour les longues valeurs des textarea.

Les coordonnées privées ne doivent jamais être placées
dans une URL de partage ou envoyées à un serveur.


## 16 — AJOUTER UN COMPTEUR D'AUTONOMIE PENDANT UNE PANNE

Impact : 9/10
Effort : moyen

URL :
https://tousprets.fr/black-out-que-faire.html
https://tousprets.fr/frigo-congelateur-coupure-electricite.html

PROBLÈME CONSTATÉ :

Les guides fournissent des repères temporels.
Un compteur de temps écoulé n'est pas apparu dans les pages
textuelles consultées.

SOLUTION :

Ajouter un outil de suivi des interruptions électriques.

Il indique depuis combien de temps une panne dure, sans
prétendre déterminer la sécurité sanitaire des aliments.

HTML :

<label for="tp-outage-start">Début de la coupure</label>
<input id="tp-outage-start" type="datetime-local">
<button id="tp-outage-now" type="button">La coupure vient de commencer</button>
<p id="tp-outage-clock" role="timer"></p>
<p>
  Le temps écoulé ne suffit pas pour déterminer si un aliment
  est consommable. Vérifiez les températures et les consignes
  sanitaires.
</p>

JS :

const tpStart = document.getElementById("tp-outage-start");
const tpClock = document.getElementById("tp-outage-clock");

function tpRenderOutage() {
  const start = new Date(tpStart.value).getTime();

  if (!Number.isFinite(start) || start > Date.now()) {
    tpClock.textContent = "Renseignez le début de la coupure.";
    return;
  }

  const minutes = Math.floor((Date.now() - start) / 60000);

  tpClock.textContent =
    `${Math.floor(minutes / 60)} h ${minutes % 60} min écoulées`;
}

document.getElementById("tp-outage-now").addEventListener("click", () => {
  const now = new Date();
  now.setMinutes(now.getMinutes() - now.getTimezoneOffset());
  tpStart.value = now.toISOString().slice(0,16);
  tpStart.dispatchEvent(new Event("change"));
});

try {
  tpStart.value = localStorage.getItem("tp_outage_start_v1") || "";
} catch {}

tpStart.addEventListener("change", () => {
  try {
    localStorage.setItem("tp_outage_start_v1",tpStart.value);
  } catch {}
  tpRenderOutage();
});

tpRenderOutage();
setInterval(tpRenderOutage,15000);

Contrairement à un simple compte à rebours, le calcul sur
l'heure de début reste pertinent après fermeture de la page.

Ne pas promettre de notification lorsque l'application
est fermée.

Ne jamais proposer de minuteur encourageant à attendre avant
d'appeler les secours en cas d'urgence médicale.


## 17 — PROPOSER DES LISTES D'ACTIONS PAR SCÉNARIO

Impact : 8,8/10
Effort : moyen

URL : https://tousprets.fr/black-out-que-faire.html

PROBLÈME CONSTATÉ :

La checklist générale du stock est développée, mais les
guides de crise sont essentiellement des documents de lecture.

SOLUTION :

Créer des checklists spécifiques pour les actions qui
peuvent être réalisées sans risque de retarder une urgence.

Exemple : organisation du foyer pendant une panne prolongée.

HTML :

<fieldset id="tp-blackout-check">
  <legend>Organisation de mon foyer</legend>
  <label><input type="checkbox" data-key="lamp"> Lampes préparées</label>
  <label><input type="checkbox" data-key="radio"> Radio disponible</label>
  <label><input type="checkbox" data-key="water"> Réserve d'eau vérifiée</label>
  <label><input type="checkbox" data-key="contact"> Contacts papier accessibles</label>
</fieldset>

<p id="tp-check-status" role="status"></p>

JS :

const tpList = document.getElementById("tp-blackout-check");
const tpChecks = [...tpList.querySelectorAll("input[type=checkbox]")];
const tpStorageKey = "tp_scenario_blackout_v1";

let tpSaved = {};

try {
  tpSaved = JSON.parse(localStorage.getItem(tpStorageKey) || "{}") || {};
} catch {}

tpChecks.forEach(input => {
  input.checked = tpSaved[input.dataset.key] === true;
});

tpList.addEventListener("change", () => {
  const state = Object.fromEntries(
    tpChecks.map(input => [input.dataset.key,input.checked])
  );

  const status = document.getElementById("tp-check-status");

  try {
    localStorage.setItem(tpStorageKey,JSON.stringify(state));
    status.textContent = "Liste enregistrée sur cet appareil.";
  } catch {
    status.textContent = "Enregistrement impossible sur cet appareil.";
  }
});

Ne pas transformer les gestes de réanimation, la fuite
d'un incendie ou une autre détresse vitale en formulaire
à compléter.


## 18 — CRÉER UNE SÉLECTION PERSONNELLE DE GUIDES

Impact : 8,8/10
Effort : faible

URL : https://tousprets.fr/tous-les-guides.html

PROBLÈME CONSTATÉ :

La bibliothèque comporte plusieurs centaines de guides.
Les filtres facilitent la découverte, mais une sélection
personnelle permanente permettrait un accès encore plus rapide.

La présence éventuelle d'une fonction équivalente dans les
écrans interactifs n'a pas pu être testée.

SOLUTION :

Ajouter ou enrichir un bouton :

« Enregistrer dans mes fiches essentielles ».

Associer cette liste au téléchargement hors ligne.

HTML :

<button type="button" id="tp-favorite" aria-pressed="false">
  Ajouter à mes fiches essentielles
</button>

JS :

(() => {
  const button = document.getElementById("tp-favorite");
  const key = "tp_favorite_guides_v1";
  const path = location.pathname;
  let saved = [];

  try {
    const value = JSON.parse(localStorage.getItem(key) || "[]");
    saved = Array.isArray(value) ? value : [];
  } catch {}

  function render() {
    const selected = saved.includes(path);
    button.setAttribute("aria-pressed",String(selected));
    button.textContent = selected
      ? "Retirer de mes fiches essentielles"
      : "Ajouter à mes fiches essentielles";
  }

  button.addEventListener("click", () => {
    const next = saved.includes(path)
      ? saved.filter(url => url !== path)
      : [...saved,path];

    try {
      localStorage.setItem(key,JSON.stringify(next));
      saved = next;
      render();
    } catch {
      alert("Impossible d'enregistrer cette fiche sur cet appareil.");
    }
  });

  render();
})();

IMPORTANT :

Enregistrer un favori ne signifie pas que son contenu a été
téléchargé. Afficher ces deux états séparément.


## 19 — AJOUTER UNE VERSION EN FRANÇAIS SIMPLE DES FICHES VITALES

Impact : 8,7/10
Effort : éditorial important

URL :
https://tousprets.fr/arret-cardiaque-massage-defibrillateur.html
https://tousprets.fr/fr-alert-que-faire.html

PROBLÈME CONSTATÉ :

Les guides médicaux et techniques emploient nécessairement
certains termes spécialisés.

En situation de stress, la capacité de lecture et
d'interprétation peut diminuer.

SOLUTION :

Créer des versions courtes en français simple pour les
30 à 40 situations les plus importantes.

Exemple FR-Alert :

<section aria-labelledby="tp-simple-title">
  <h2 id="tp-simple-title">Les consignes en français simple</h2>
  <ol>
    <li>Lisez tout le message reçu sur votre téléphone.</li>
    <li>Faites ce que le message demande.</li>
    <li>Prévenez les personnes qui ont besoin d'aide.</li>
    <li>Écoutez les informations officielles.</li>
  </ol>
</section>

RÈGLES :

- Une idée principale par phrase.
- Verbes d'action.
- Vocabulaire courant.
- Aucun acronyme inexpliqué.
- Aucun pictogramme sans texte.
- Pas de réduction dangereuse des nuances médicales.

Une véritable version FALC implique une méthode spécifique
et une participation des personnes concernées.

Ne pas appeler automatiquement toute version simplifiée
« FALC validé ».

Le gouvernement propose déjà son guide Tous responsables
dans une version FALC qu'il serait utile de mieux signaler.

SOURCE :

https://www.info.gouv.fr/risques/se-preparer-a-une-situation-durgence


## 20 — RENDRE CHAQUE FICHE IMPRIMABLE ET PARTAGEABLE

Impact : 8,7/10
Effort : faible

URL :
https://tousprets.fr/kit-de-survie-gouvernement-pdf.html
https://tousprets.fr/checklist-kit-urgence-72h.html

PROBLÈME CONSTATÉ :

Le site possède déjà une checklist imprimable et des accès
aux ressources PDF.

Il faut étendre cette logique à un véritable classeur
de fiches réflexes personnelles.

SOLUTION :

Sur chaque guide, proposer :

- Imprimer la fiche.
- Enregistrer en PDF.
- Partager le lien.
- Copier le lien.
- Ajouter au pack hors ligne.

HTML :

<div class="tp-guide-tools">
  <button type="button" id="tp-print-guide">Imprimer / PDF</button>
  <button type="button" id="tp-share-guide">Partager la fiche</button>
</div>

<p id="tp-share-status" role="status"></p>

JS :

document.getElementById("tp-print-guide")
  .addEventListener("click",() => window.print());

document.getElementById("tp-share-guide")
  .addEventListener("click",async () => {
    const url = location.origin + location.pathname;
    const status = document.getElementById("tp-share-status");

    if (navigator.share) {
      try {
        await navigator.share({title:document.title,url});
        return;
      } catch (error) {
        if (error.name === "AbortError") return;
      }
    }

    try {
      await navigator.clipboard.writeText(url);
      status.textContent = "Lien copié.";
    } catch {
      status.textContent = "Lien à copier : " + url;
    }
  });

CSS À ADAPTER AUX SÉLECTEURS DU GABARIT :

@media print {
  header, footer, .tp-guide-tools, .tp-emergency-actions,
  .tp-site-nav, .tp-decorative-image {
    display:none !important;
  }
  body {
    background:white !important;
    color:black !important;
    font:11pt/1.5 Arial,sans-serif;
  }
  main, article {
    width:auto !important;
    max-width:none !important;
  }
  h2,h3 {break-after:avoid;}
  .tp-action-box {break-inside:avoid;}
  img {max-width:100%;}
  @page {margin:15mm;}
}

Créer également un pack PDF éditorial léger et daté,
avec une sélection des fiches prioritaires.

Le QR code peut compléter le document papier,
mais ne doit jamais être indispensable à sa compréhension.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
P2 — QUALITÉ ÉDITORIALE, GEO, SEO ET DIFFUSION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 21 — CRÉER UN PARCOURS DE PRÉPARATION DE 30 MINUTES

Impact : 8,5/10
Effort : faible

URL :
https://tousprets.fr/
https://tousprets.fr/diagnostic-suis-je-pret.html

PROBLÈME CONSTATÉ :

Le diagnostic existe déjà et comporte dix questions.
L'accueil possède également une progression du stock.

Il manque surtout une liaison plus directe entre l'évaluation,
les besoins détectés et les prochaines actions concrètes.

SOLUTION :

Ne pas ajouter un nouveau quiz généraliste.
Transformer les résultats du diagnostic en plan d'action.

Parcours proposé :

- 5 minutes : identifier les risques de son logement.
- 10 minutes : vérifier l'eau et les repas sans cuisson.
- 5 minutes : préparer les contacts et les documents.
- 5 minutes : vérifier l'éclairage et la radio.
- 5 minutes : préparer le plan familial et les fiches hors ligne.

HTML :

<section aria-labelledby="tp-start-title">
  <h2 id="tp-start-title">Se préparer en 30 minutes</h2>
  <ol>
    <li><a href="https://www.georisques.gouv.fr/">Identifier mes risques</a></li>
    <li><a href="/#preparation">Vérifier mes réserves</a></li>
    <li><a href="/plan-familial-mise-en-surete.html">Organiser mon foyer</a></li>
    <li><a href="/checklist-kit-urgence-72h.html">Vérifier mon équipement</a></li>
    <li><a href="/aide-application.html">Préparer l'accès hors ligne</a></li>
  </ol>
</section>

Les durées sont des estimations d'organisation, pas des
garanties que le foyer sera correctement préparé en 30 minutes.


## 22 — CRÉER UN TABLEAU DES ALERTES OFFICIELLES

Impact : 8,5/10
Effort : faible

URL :
https://tousprets.fr/fr-alert-que-faire.html
https://tousprets.fr/

PROBLÈME CONSTATÉ :

Le fonctionnement de FR-Alert est expliqué.
Les autres services institutionnels figurent dans les guides.

Leur accès pourrait être centralisé dans une interface
facilement identifiable.

SOLUTION :

Créer un espace « Informations officielles en direct ».

HTML :

<section aria-labelledby="tp-official-title">
  <h2 id="tp-official-title">Informations officielles en direct</h2>
  <ul>
    <li><a href="https://vigilance.meteofrance.fr/">
      Météo-France — Vigilance météorologique</a></li>
    <li><a href="https://www.vigicrues.gouv.fr/">
      Vigicrues — Surveillance des crues</a></li>
    <li><a href="https://www.georisques.gouv.fr/">
      Géorisques — Risques autour de mon logement</a></li>
    <li><a href="https://www.fr-alert.gouv.fr/">
      FR-Alert — Informations sur le dispositif d'alerte</a></li>
    <li><a href="https://lannuaire.service-public.gouv.fr/">
      Trouver ma mairie ou ma préfecture</a></li>
    <li><a href="https://www.monecowatt.fr/">
      EcoWatt — Situation du système électrique</a></li>
  </ul>
  <p>
    Tous prêts ne diffuse pas d'alertes officielles et
    ne remplace pas les autorités locales.
  </p>
</section>

ÉVOLUTION POSSIBLE :

Permettre à l'utilisateur de sélectionner sa commune et de
mémoriser ses liens institutionnels locaux sur son appareil.

Ne pas afficher de voyant vert « Aucun danger » lorsque les
données officielles sont indisponibles ou périmées.


## 23 — RELIER LES GUIDES SELON LE DÉROULÉ RÉEL D'UNE CRISE

Impact : 8,5/10
Effort : moyen

URL :
https://tousprets.fr/black-out-que-faire.html
https://tousprets.fr/tous-les-guides.html

PROBLÈME CONSTATÉ :

Le maillage interne existe déjà et de nombreux guides
contiennent des liens contextuels.

Cependant, le développement massif de la bibliothèque
justifie une organisation complémentaire par étapes
opérationnelles.

SOLUTION :

Passer d'un maillage uniquement documentaire à un maillage
fondé sur les besoins successifs de l'utilisateur.

EXEMPLE BLACK-OUT :

Phase 1 : immédiate
- Protéger le foyer.
- Éviter les risques électriques et incendies.
- Identifier les personnes dépendantes d'appareils médicaux.

Phase 2 : premières heures
- Préserver les aliments.
- Organiser l'eau.
- Économiser les batteries.
- S'informer sans Internet.

Phase 3 : interruption durable
- Organiser les déplacements.
- Adapter la consommation.
- Prévoir les besoins des personnes vulnérables.

Phase 4 : retour à la normale
- Rebrancher les équipements en sécurité.
- Vérifier les denrées.
- Reconstituer les stocks.

HTML :

<nav aria-labelledby="tp-next-title">
  <h2 id="tp-next-title">Les prochaines actions utiles</h2>
  <ul>
    <li><a href="/black-out-total-premieres-24-heures.html">
      Organiser les premières 24 heures</a></li>
    <li><a href="/frigo-congelateur-coupure-electricite.html">
      Préserver les aliments</a></li>
    <li><a href="/panne-telecommunications-internet.html">
      Communiquer sans réseau</a></li>
    <li><a href="/retour-courant-apres-black-out-surtension.html">
      Gérer le retour de l'électricité</a></li>
  </ul>
</nav>

BÉNÉFICE SEO/GEO :

Ces parcours clarifient les relations entre les sujets,
tout en permettant aux internautes de résoudre leur
problème sans multiplier les recherches.

Limiter chaque bloc à trois à six liens réellement utiles.
Ne pas ajouter des dizaines de liens artificiels.


## 24 — INDUSTRIALISER LA FIABILITÉ DES GUIDES ET LEUR SEO/GEO

Impact : 8,5/10
Effort : moyen à important

URL :
https://tousprets.fr/sources.html
https://tousprets.fr/arret-cardiaque-massage-defibrillateur.html
https://tousprets.fr/tous-les-guides.html

PROBLÈME CONSTATÉ :

La bibliothèque grandit rapidement.

Sur la fiche arrêt cardiaque consultée, le passage relatif
aux mouvements ressemblant à des convulsions au début d'un
arrêt cardiaque contient une répétition.

C'est un exemple concret de défaut susceptible d'être
introduit par des corrections éditoriales successives.

Le volume de publications exige désormais un contrôle
automatisé associé à une validation humaine.

SOLUTION :

Mettre en place des vérifications avant chaque publication :

- Titres et descriptions dupliqués.
- Paragraphes et phrases répétées.
- Liens internes cassés.
- Liens institutionnels indisponibles.
- Sources manquantes.
- Dates incohérentes.
- Guides vitaux sans bloc de réaction immédiate.
- Balises canoniques.
- Cohérence du sitemap et de l'index des guides.
- Validité du JSON-LD.
- Validité du manifeste hors ligne.

AJOUTER UNE HISTORIQUE DES CORRECTIONS :

<section aria-labelledby="tp-review-title">
  <h2 id="tp-review-title">Vérification et corrections</h2>
  <p>Sources primaires : voir les références détaillées.</p>
  <p>Les corrections importantes sont documentées.</p>
  <p><a href="/sources.html">Signaler une erreur</a></p>
</section>

Pour chaque source médicale ou juridique, conserver :

- L'organisme.
- Le titre exact du document.
- Son URL.
- Sa version ou sa date.
- La section ou la page concernée.
- La date de consultation réelle.

EXEMPLE DE JSON-LD POUR UN GUIDE EXISTANT :

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Inondation : que faire ?",
  "mainEntityOfPage": "https://tousprets.fr/inondation-que-faire.html",
  "dateModified": "2026-11-30",
  "inLanguage": "fr-FR",
  "author": {
    "@type": "Organization",
    "name": "La rédaction de Tous prêts",
    "url": "https://tousprets.fr/pourquoi.html"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Tous prêts",
    "url": "https://tousprets.fr/"
  }
}
</script>

Ce bloc est un exemple de données cohérentes avec la fiche
consultée. Vérifier le balisage déjà présent avant intégration.
Ne pas dupliquer un objet Article existant.

Ne jamais déclarer de médecin relecteur fictif ou de validation
institutionnelle non obtenue.

GEO/AEO EN DÉCEMBRE 2026 :

Google confirme dans sa documentation actualisée le
2 décembre 2026 que les pratiques SEO fondamentales
restent applicables aux recherches génératives.

Il n'existe pas de balisage spécial garantissant une citation
dans les réponses IA.

Un fichier llms.txt peut être maintenu pour les services
susceptibles de l'utiliser, mais Google indique ne pas
l'utiliser pour son référencement.

La priorité est donc :

- Informations fiables.
- Réponses directes.
- Sources primaires précises.
- Valeur originale apportée au lecteur.
- Navigation explicite.
- Contenu accessible.
- Expertise vérifiable.
- Actualisation réellement effectuée.

SOURCE :

https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
https://developers.google.com/search/docs/appearance/structured-data/article

Ne pas actualiser artificiellement les dates de vérification
pour donner une impression de fraîcheur.


## 25 — CRÉER UN ESPACE POUR LES MAIRIES, ASSOCIATIONS ET FORMATEURS

Impact : 8,5/10
Effort : moyen

Nouvelle URL proposée :
https://tousprets.fr/collectivites.html

URL de référence :
https://tousprets.fr/pourquoi.html
https://tousprets.fr/sources.html

PROBLÈME :

Les pages consultées démontrent une forte orientation
vers le citoyen et son foyer.

Un espace institutionnel dédié constituerait une nouvelle
porte d'entrée pour les organismes susceptibles de relayer
l'initiative.

Son absence sur l'ensemble du site n'a pas été vérifiée
exhaustivement.

SOLUTION :

Créer un espace de diffusion comprenant :

1. Présentation du projet et de son indépendance.
2. Guide de prise en main en une page.
3. Affiche A4 avec QR code.
4. Checklist citoyenne imprimable.
5. Pack de fiches réflexes.
6. Atelier de sensibilisation de 30 minutes.
7. Plan familial vierge.
8. Kit d'animation pour associations.
9. Conditions de réutilisation des contenus.
10. Contact professionnel.
11. Méthode de vérification et historique des corrections.
12. Résultats des tests d'accessibilité et de résilience.

PUBLICS :

- Mairies.
- CCAS.
- Médiathèques.
- France Services.
- Associations agréées de sécurité civile.
- Établissements médico-sociaux.
- Bailleurs sociaux.
- Associations de quartier.

Créer aussi des fiches opérationnelles originales, après
vérification de leur absence dans la bibliothèque actuelle :

- Organiser un atelier citoyen en mairie.
- Préparer une résidence collective à une panne prolongée.
- Organiser l'entraide dans un immeuble.
- Préparer un foyer sans voiture.
- Organiser la préparation des personnes sans smartphone.
- Constituer un point familial de regroupement.
- Expliquer les risques et les dispositifs aux nouveaux habitants.

L'objectif n'est pas de multiplier mécaniquement les pages.
Ces ressources doivent résoudre des problèmes concrets
et pouvoir être utilisées par un organisme sur le terrain.

CONDITION ESSENTIELLE :

Ne pas utiliser les logos de l'État, des préfectures,
des pompiers ou d'autres institutions de manière à suggérer
un partenariat, une labellisation ou une validation inexistante.

Vérifier les droits de réutilisation des textes, images
et documents avant leur intégration aux packs distribuables.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SOCLE CSS TRANSVERSAL RECOMMANDÉ
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

À intégrer progressivement au CSS commun après vérification
de sa compatibilité avec les thèmes et réglages existants.

:root {
  --tp-content-width: 72ch;
  --tp-focus-color: #2164c4;
}

html {
  -webkit-text-size-adjust:100%;
  scroll-padding-top:80px;
}

body {
  line-height:1.65;
}

article {
  max-width:var(--tp-content-width);
  margin-inline:auto;
  overflow-wrap:anywhere;
}

article p, article li {
  line-height:1.65;
}

button, input, select, textarea {
  font:inherit;
}

button, select, input:not([type=checkbox]):not([type=radio]) {
  min-height:44px;
}

:focus-visible {
  outline:3px solid var(--tp-focus-color);
  outline-offset:4px;
}

.tp-skip {
  position:absolute;
  inset-inline-start:12px;
  top:12px;
  padding:12px;
  background:#fff;
  color:#111;
  transform:translateY(-200%);
  z-index:9999;
}

.tp-skip:focus {
  transform:none;
}

img, video {
  max-width:100%;
  height:auto;
}

@media(prefers-reduced-motion:reduce) {
  *, *::before, *::after {
    animation-duration:0.01ms !important;
    transition-duration:0.01ms !important;
    scroll-behavior:auto !important;
  }
}

@media(max-width:600px) {
  article {
    font-size:1.0625rem;
    padding-inline:12px;
  }
  article h1 {
    font-size:1.65rem;
    line-height:1.25;
  }
}

Les contrastes, la taille des cibles et le focus doivent être
contrôlés dans les modes clair, sombre et nuit existants.

Ces règles ne constituent pas une certification RGAA.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OBJECTIFS TECHNIQUES MESURABLES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Les seuils suivants sont des objectifs recommandés,
et non les résultats mesurés du site.

NAVIGATION :

- Trouver une fiche vitale en moins de 10 secondes.
- Accéder aux situations prioritaires en deux interactions maximum.
- Afficher les gestes essentiels avant les éléments décoratifs.
- Fonctionner avec JavaScript désactivé pour les contenus vitaux.

PERFORMANCES :

- LCP inférieur ou égal à 2,5 secondes au 75e percentile.
- INP inférieur ou égal à 200 ms au 75e percentile.
- CLS inférieur ou égal à 0,1 au 75e percentile.
- Page urgence aussi légère que possible.
- Aucune police distante indispensable.
- Aucune dépendance externe nécessaire aux gestes vitaux.
- Images décoratives chargées après le contenu essentiel.

HORS LIGNE :

- 100 % des fiches du pack essentiel effectivement disponibles
  après un téléchargement déclaré réussi.
- 100 % des tests critiques réussis en mode avion.
- Version du contenu enregistrée et consultable.
- Aucun effacement de stock lors d'une mise à jour.
- Possibilité d'imprimer les ressources indispensables.

ACCESSIBILITÉ :

- Audit RGAA complet sur un échantillon représentatif.
- Utilisation au clavier et avec lecteur d'écran.
- Aucune information essentielle transmise uniquement par couleur.
- Aucun bouton vital masqué par un élément fixe.
- Aucun parcours critique dépendant exclusivement d'un emoji.

FIABILITÉ :

- Chaque conseil médical sensible rattaché à une source primaire.
- Relecture humaine qualifiée progressive des guides vitaux.
- Aucune référence officielle inventée.
- Aucun taux de conformité non démontré.
- Aucune promesse de fonctionnement hors ligne non vérifiée.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PROTOCOLE DE TEST UTILISATEUR AVANT PRÉSENTATION À L'ÉTAT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Recruter idéalement 12 à 20 personnes aux profils divers,
sans leur expliquer préalablement comment fonctionne le site.

Inclure des personnes peu familiarisées avec le numérique,
des seniors et des utilisateurs de technologies d'assistance.

TEST 1 :
« Votre proche ne répond plus et respire anormalement.
Trouvez la fiche correspondante. »

TEST 2 :
« L'électricité vient de se couper dans toute votre commune.
Trouvez les trois premières actions utiles. »

TEST 3 :
« Vous avez reçu une alerte sur votre téléphone.
Trouvez les consignes. »

TEST 4 :
« Préparez un stock d'eau pour quatre personnes pendant trois jours. »

TEST 5 :
« Vous n'avez que 20 euros pour commencer votre préparation. »

TEST 6 :
« Téléchargez les fiches, activez le mode avion, fermez
l'application, puis retrouvez la fiche inondation. »

TEST 7 :
« Imprimez votre plan familial personnalisé. »

TEST 8 :
« Trouvez l'organisme qui justifie un conseil médical. »

Pour chaque tâche, relever :

- Temps nécessaire.
- Réussite sans assistance.
- Nombre d'interactions.
- Erreurs de compréhension.
- Difficultés techniques.
- Risque éventuel lié à l'information présentée.

Tester au minimum sur :

- Android avec Chrome.
- iPhone avec Safari.
- Windows avec Edge ou Chrome.
- Écran de 320 pixels CSS.
- Connexion lente.
- Mode avion.
- Navigation clavier.
- Lecteur d'écran.

Les tests doivent être réalisés en simulation, jamais en
retardant une véritable intervention d'urgence.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
FEUILLE DE ROUTE PROPOSÉE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PHASE 1 — 7 PREMIERS JOURS

- Deux parcours sur l'accueil.
- Page urgence.
- Remontée des gestes vitaux.
- Harmonisation des gabarits.
- Correction de la déclaration d'accessibilité.
- Harmonisation du 114.
- Correction des répétitions et incohérences.
- Mise à jour des informations de disponibilité de l'application.

PHASE 2 — JOURS 8 À 15

- Recherche enrichie par synonymes.
- Pack essentiel hors ligne.
- Vérification du cache.
- Indicateurs critiques du stock.
- Mode alimentation sans cuisson.
- Amélioration du calculateur d'eau.
- Impression et partage des guides.

PHASE 3 — JOURS 16 À 30

- Plan familial personnalisable.
- Compteur de durée de panne.
- Checklists par scénario.
- Fiches essentielles personnelles.
- Parcours de préparation en 30 minutes.
- Tableau des services officiels.
- Contrôles automatisés avant publication.

PHASE 4 — JOURS 31 À 90

- Relecture professionnelle des fiches vitales.
- Audit RGAA complet.
- Tests utilisateurs documentés.
- Développement des ressources destinées aux collectivités.
- Versions en français simple.
- Pack PDF accessible.
- Documentation publique des corrections.
- Présentation institutionnelle fondée sur des résultats mesurés.

Ces délais sont une proposition de planification, à adapter
aux ressources humaines et techniques disponibles.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
LES ERREURS STRATÉGIQUES À ÉVITER ABSOLUMENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Continuer à produire des centaines de guides avant de
   consolider les fiches vitales existantes.

2. Recréer des outils déjà présents au lieu de les améliorer.

3. Transformer les urgences médicales en parcours interactifs
   qui retardent l'appel aux secours.

4. Utiliser des scores donnant une fausse impression de sécurité.

5. Confondre vérification documentaire par IA et validation
   par un professionnel qualifié.

6. Afficher une conformité RGAA non démontrée.

7. Promettre une disponibilité intégrale hors ligne sans
   téléchargement préalable et vérification effective.

8. Ajouter des animations, effets visuels et scripts lourds
   sur les pages vitales.

9. Chercher à imiter un site gouvernemental au risque de créer
   une confusion sur l'identité de l'éditeur.

10. Privilégier les techniques de référencement au détriment
    de l'exactitude, de la sécurité et de l'utilité.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CONCLUSION DU DIRECTEUR UX
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

La prochaine version de Tous prêts ne devrait pas être
simplement une version contenant davantage de guides.

Elle devrait être une version dans laquelle :

- Un enfant peut retrouver les bons réflexes.
- Une personne âgée peut lire les consignes.
- Un citoyen paniqué trouve la bonne fiche en dix secondes.
- Une personne sans Internet accède aux ressources préparées.
- Un foyer modeste organise ses réserves progressivement.
- Un professionnel peut vérifier l'origine des recommandations.
- Une mairie peut diffuser un document immédiatement utilisable.
- Un moteur de recherche ou une IA peut identifier des informations
  structurées, fiables et correctement attribuées.

La différence entre un bon site documentaire et un véritable
outil de résilience civile réside dans sa capacité à rester
utile lorsque les conditions normales disparaissent.

Le meilleur argument pour convaincre l'État ne sera pas
d'avoir 500 guides.

Ce sera de démontrer, par des tests reproductibles, que les
guides existants sont accessibles, exacts, rapides à retrouver,
utilisables hors ligne et adaptés aux citoyens les plus vulnérables.

POSITIONNEMENT PROPOSÉ :

TOUS PRÊTS

Se préparer avant la crise.
Trouver les bons réflexes pendant.
S'organiser après.

Un outil citoyen indépendant, gratuit, accessible,
sans publicité et conçu pour fonctionner sans réseau
après préparation préalable.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ChatGPT peut faire des erreurs. Vérifiez les informations importantes.
Dernière réponse




Élevé
