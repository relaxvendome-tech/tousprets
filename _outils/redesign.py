# -*- coding: utf-8 -*-
"""Refonte de présentation des pages éditoriales de tousprets.fr (idempotent).
En-tête avec slogan + recherche, menu horizontal par thèmes, pas de barre latérale,
héros éditorial (signature, 2 boutons, encart), cartes illustrées « À lire aussi ».
À relancer après toute régénération (newpages.py, qa.py…)."""
import re, glob, json, html, os, unicodedata

SITE = os.environ.get("TP_SITE") or os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if os.path.basename(os.path.dirname(os.path.abspath(__file__)))=="_outils" else "/home/claude/tousprets"
ICONS = "/home/claude/icons/node_modules/lucide-static/icons"

# slug: (catégorie, icône lucide, couleur1, couleur2, titre court)
CAT = {
 # Les bases du kit
 "kit-de-survie-72h": ("bases", "backpack", "#173F70", "#2F6DB5", "Kit de survie 72 h : la liste"),
 "checklist-kit-urgence-72h": ("bases", "list-checks", "#173F70", "#2F6DB5", "Checklist à imprimer"),
 "que-mettre-dans-un-kit-d-urgence": ("bases", "package", "#173F70", "#2F6DB5", "Que mettre dans un kit d'urgence"),
 "combien-eau-stocker-par-personne": ("bases", "droplets", "#1F5C8A", "#3C86B8", "Combien d'eau stocker"),
 "aliments-sans-cuisson-kit-urgence": ("bases", "utensils", "#8A5A1F", "#B98236", "Aliments sans cuisson"),
 "sac-de-secours": ("bases", "briefcase-medical", "#7A3B2E", "#A85A45", "Le sac de secours"),
 "sac-urgence-croix-rouge-catakit": ("bases", "backpack", "#8A2E2E", "#B84A3F", "Le sac de la Croix-Rouge"),
 "kit-de-survie-72h-pas-cher": ("bases", "piggy-bank", "#5B6B2E", "#7E9142", "Un kit pas cher"),
 "kit-de-survie-tout-pret-comment-choisir": ("bases", "list-checks", "#5B6B2E", "#7E9142", "Choisir un kit tout prêt"),
 # Guide officiel
 "kit-de-survie-gouvernement-pdf": ("guide", "file-text", "#1E3A64", "#3462A3", "Le guide officiel en PDF"),
 "kit-urgence-72h-gouvernement": ("guide", "landmark", "#1E3A64", "#3462A3", "Ce que dit le guide de l'État"),
 "guide-tous-responsables-resume": ("guide", "book-open", "#1E3A64", "#3462A3", "Le guide résumé"),
 "fr-alert-que-faire": ("guide", "bell-ring", "#8A2E2E", "#B84A3F", "Alerte FR-Alert"),
 "questions-reponses-kit-urgence": ("guide", "circle-help", "#3E3A6B", "#5F5A9A", "Questions pratiques"),
 # Selon votre foyer
 "kit-urgence-72h-famille-appartement-voiture": ("foyer", "users", "#8A6420", "#B88A36", "Famille, appartement, voiture"),
 "kit-urgence-bebe": ("foyer", "baby", "#8A4C6B", "#B56E91", "Avec un bébé"),
 "kit-urgence-animaux": ("foyer", "paw-print", "#6B4A2E", "#966A45", "Un chien, un chat"),
 "entraide-voisins-crise": ("foyer", "heart-handshake", "#2E6B5E", "#469383", "Entraide entre voisins"),
 # Selon les risques
 "coupure-electricite-que-faire": ("risques", "zap-off", "#3A3F4A", "#5D6576", "Coupure d'électricité"),
 "inondation-que-faire": ("risques", "waves", "#1F5C8A", "#3C86B8", "Inondation"),
 "tempete-que-faire": ("risques", "wind", "#465A6B", "#6B8496", "Tempête"),
 "canicule-que-faire": ("risques", "sun", "#A8561F", "#D07B35", "Canicule"),
 "vague-de-froid-que-faire": ("risques", "snowflake", "#2E6B8A", "#5A9CBD", "Vague de froid"),
 "se-chauffer-sans-electricite": ("risques", "flame", "#7A3B12", "#A65A24", "Se chauffer sans électricité"),
 "confinement-que-faire": ("risques", "house", "#4E4A6B", "#706A96", "Confinement"),
 "attaque-terroriste-que-faire": ("risques", "shield-alert", "#6B2E2E", "#934545", "Attaque terroriste"),
 "cyberattaque-que-faire": ("risques", "laptop", "#2E3A5B", "#4A5A86", "Cyberattaque"),
 "dangers-cyberattaques-consequences": ("risques", "laptop", "#2E3A5B", "#4A5A86", "Cyberattaque"),
 "panne-numerique-cyberattaque-72h": ("risques", "wifi-off", "#2E3A5B", "#4A5A86", "Panne numérique : tenir 72 h"),
 "tensions-internationales-se-preparer": ("risques", "globe", "#2E5B5B", "#468686", "Tensions internationales"),
 "gerer-stress-crise": ("risques", "brain", "#3E2F5B", "#5E4A8A", "Gérer le stress en crise"),
 "preparation-catastrophe-naturelle": ("risques", "mountain", "#4E5B2E", "#718446", "Catastrophe naturelle"),
 # Matériel et pratique
 "radio-a-piles-kit-urgence": ("materiel", "radio", "#5B3A2E", "#875845", "Radio à piles"),
 "radioamateurs-adrasec-black-out": ("materiel", "radio-tower", "#1F3A5B", "#2F5A8A", "Radioamateurs et ADRASEC"),
 "communiquer-sans-reseau": ("materiel", "antenna", "#1F3A5B", "#2F5A8A", "Communiquer sans réseau"),
 "recharger-telephone-coupure-courant": ("materiel", "battery-charging", "#2E5B3A", "#468657", "Recharger son téléphone"),
 "frigo-congelateur-coupure-electricite": ("materiel", "refrigerator", "#2E4F6B", "#4A7396", "Frigo et congélateur"),
 "feu-casserole-debut-incendie": ("materiel", "fire-extinguisher", "#8A2E2E", "#B84A3F", "Feu de casserole"),
 "toilettes-seches-hygiene-sans-eau": ("materiel", "toilet", "#2E5B5B", "#468686", "Toilettes sans eau"),
 "couper-gaz-eau-electricite": ("risques", "plug-zap", "#5B3A2E", "#875845", "Couper gaz, eau, électricité"),
 "bloque-ascenseur-que-faire": ("risques", "elevator", "#3A3F5B", "#575E87", "Bloqué dans un ascenseur"),
 "coupure-eau-que-faire": ("risques", "droplet-off", "#2E4A6B", "#4A6E96", "Coupure d'eau"),
 "tempete-solaire-que-faire": ("risques", "sun", "#6B4A1E", "#96702E", "Tempête solaire"),
 "black-out-que-faire": ("risques", "zap-off", "#2B3A55", "#4A5E82", "Black-out"),
 "argent-liquide-kit-urgence": ("bases", "banknote", "#2E5B3A", "#468657", "Argent liquide"),
 # À propos
 "pourquoi": ("apropos", "info", "#0F2440", "#2A4A78", "Pourquoi cette appli"),
 "sources": ("apropos", "scale", "#0F2440", "#2A4A78", "Sources et méthode"),
 "licence-visuels": ("apropos", "image", "#0F2440", "#2A4A78", "Droits d'auteur"),
 "diagnostic-suis-je-pret": ("bases", "clipboard-check", "#173F70", "#2F6DB5", "Test : suis-je prêt ?"),
 "charte-editoriale": ("apropos", "badge-check", "#0F2440", "#2A4A78", "Charte éditoriale"),
 "aide-application": ("apropos", "smartphone", "#0F2440", "#2A4A78", "Aide sur l'application"),
 "glossaire-preparation-crise": ("guide", "book-a", "#3E3A6B", "#5F5A9A", "Glossaire"),
 "reagir-en-cas-de-crise": ("apropos", "siren", "#8A2E2E", "#B84A3F", "Réagir en cas de crise"),
 "proteger-son-foyer": ("apropos", "house", "#8A6420", "#B88A36", "Protéger son foyer"),
 "s-equiper-kit-urgence": ("apropos", "flashlight", "#3A3F4A", "#5D6576", "S'équiper"),
 "anticiper-s-entraider": ("apropos", "heart-handshake", "#2E6B5E", "#469383", "Anticiper et s'entraider"),
 "preparation-outre-mer": ("apropos", "tree-palm", "#1F6B6B", "#3A9494", "Préparation outre-mer"),
 "comprendre-s-informer": ("apropos", "book-open", "#1E3A64", "#3462A3", "Comprendre et s'informer"),
 "tous-les-guides": ("apropos", "layout-grid", "#0F2440", "#2A4A78", "Tous les guides"),
 # Ajouts 2026-11-23 (pages rédigées avec les IA, vérifiées)
 "kit-urgence-enfants-ecole": ("foyer", "school", "#8A6420", "#B88A36", "Les enfants et l'école"),
 "kit-urgence-personne-agee": ("foyer", "hand-heart", "#7A4E6B", "#A26E91", "Une personne âgée"),
 "kit-urgence-handicap": ("foyer", "accessibility", "#2E5B7A", "#4A80A3", "Handicap"),
 "kit-urgence-voiture": ("foyer", "car", "#3A4A5B", "#5D7086", "La voiture"),
 "plan-familial-mise-en-surete": ("foyer", "clipboard-list", "#2E6B5E", "#469383", "Plan familial de mise en sûreté"),
 "arnaque-kit-urgence-gratuit": ("guide", "shield-x", "#8A2E2E", "#B84A3F", "Arnaques au « kit gratuit »"),
 "signal-alerte-sirene": ("guide", "siren", "#8A2E2E", "#B84A3F", "Le signal d'alerte (sirène)"),
 "feu-de-foret-que-faire": ("risques", "flame", "#A8461F", "#D0673A", "Feu de forêt"),
 "seisme-que-faire": ("risques", "activity", "#5B4A3A", "#836B56", "Séisme"),
 "accident-nucleaire-iode": ("risques", "radiation", "#6B6B1F", "#949436", "Accident nucléaire et iode"),
 "accident-industriel-nuage-toxique": ("risques", "factory", "#5E4B6B", "#836A94", "Accident industriel et nuage toxique"),
 "cyclone-que-faire": ("risques", "tornado", "#2E4F6B", "#4A7396", "Cyclone"),
 "groupe-electrogene-securite": ("materiel", "plug-zap", "#3A3F4A", "#5D6576", "Groupe électrogène"),
 "generateur-electrique-panneau-solaire": ("equiper", "battery-charging", "#5B4A1E", "#8A7230", "Générateur et panneau solaire"),
 "lampe-frontale-lanterne-kit-urgence": ("materiel", "flashlight", "#5B4A2E", "#866E45", "Lampe frontale et lanterne"),
 "piles-kit-urgence": ("materiel", "battery-full", "#2E5B3A", "#468657", "Les piles"),
 "trousse-de-secours-kit-urgence": ("materiel", "cross", "#8A2E2E", "#B84A3F", "Trousse de secours"),
 "medicaments-traitement-crise": ("materiel", "pill", "#1F5B4A", "#2F8A70", "Médicaments en crise"),
 "batterie-externe-station-electrique": ("materiel", "plug", "#2E4A5B", "#466E86", "Batterie et station électrique"),
 "couverture-de-survie": ("materiel", "thermometer-snowflake", "#6B5A2E", "#968046", "Couverture de survie"),
 "detecteur-de-fumee": ("materiel", "alarm-smoke", "#4A4A4A", "#6E6E6E", "Détecteur de fumée"),
 "monoxyde-de-carbone-detecteur": ("materiel", "alarm-smoke", "#6B2E1F", "#9A4A35", "Monoxyde de carbone"),
 "purifier-eau-pastilles-filtre": ("materiel", "glass-water", "#1F5C8A", "#3C86B8", "Purifier l'eau"),
 "kit-7-jours-strategie-europeenne-72h": ("bases", "calendar-days", "#1E3A64", "#3462A3", "Tenir 7 jours"),
 "kit-urgence-guadeloupe": ("outremer", "tree-palm", "#1F6B6B", "#3A9494", "Guadeloupe"),
 "kit-urgence-martinique": ("outremer", "mountain-snow", "#1F6B5B", "#3A9480", "Martinique"),
 "kit-urgence-la-reunion": ("outremer", "mountain", "#6B3A1F", "#94573A", "La Réunion"),
 "kit-urgence-guyane": ("outremer", "trees", "#2E5B2E", "#468646", "Guyane"),
 "kit-urgence-mayotte": ("outremer", "waves", "#1F5C8A", "#3C86B8", "Mayotte"),
 "kit-urgence-saint-martin-saint-barthelemy": ("outremer", "sun", "#A8561F", "#D07B35", "Saint-Martin et Saint-Barthélemy"),
 "restrictions-eau-secheresse-outre-mer": ("outremer", "droplets", "#1F5C8A", "#3C86B8", "Restrictions d'eau"),
 "dengue-chikungunya-outre-mer": ("outremer", "bug", "#5B2E4A", "#86466E", "Dengue et chikungunya"),
 "eruption-volcanique-que-faire": ("outremer", "mountain", "#8A2E1F", "#B84A35", "Éruption volcanique"),
 "submersion-marine-houle-cyclonique": ("outremer", "waves", "#1F4A6B", "#3A6E94", "Submersion marine"),
 "gestes-premiers-secours-urgence": ("reagir", "heart-pulse", "#8A1F2E", "#B83A4A", "Gestes de premiers secours"),
 "incendie-habitation-evacuation": ("reagir", "flame", "#A8361F", "#D0553A", "Incendie d'habitation"),
 "catastrophe-naturelle-assurance-indemnisation": ("reagir", "file-text", "#2E4A6B", "#466E94", "Assurance catastrophe naturelle"),
 "fuite-gaz-odeur-gaz-que-faire": ("reagir", "triangle-alert", "#8A5A1F", "#B8803A", "Fuite de gaz"),
 "epidemie-pandemie-que-faire": ("reagir", "shield-plus", "#1F5B4A", "#2F8A70", "Épidémie et pandémie"),
 "noyade-prevention-premiers-secours": ("reagir", "life-buoy", "#1F5C8A", "#3C86B8", "Noyade"),
 "intoxication-alimentaire-rappel-produits": ("reagir", "utensils", "#6B3A1F", "#94573A", "Intoxication alimentaire"),
 "orage-violent-foudre-tornade": ("reagir", "cloud-lightning", "#2E3A6B", "#465894", "Orage et tornade"),
 "tsunami-que-faire": ("reagir", "waves", "#1F4A6B", "#3A6E94", "Tsunami"),
 "pollution-air-pic-pollution-que-faire": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Pollution de l'air"),
 "intoxication-produits-menagers-centre-antipoison": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Intoxication domestique"),
 "neige-verglas-deplacements-securite": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Neige et verglas"),
 "penurie-alimentaire-approvisionnement": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Approvisionnement alimentaire"),
 "retour-logement-apres-catastrophe": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Retour au logement"),
 "glissement-terrain-effondrement-eboulement": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Mouvements de terrain"),
 "avalanche-prevention-alerte-secours": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Risque d'avalanche"),
 "transport-matieres-dangereuses-accident": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Transport matières dangereuses"),
 "rupture-barrage-alerte-evacuation": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Rupture de barrage"),
 "emeutes-violences-urbaines-couvre-feu": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Violences urbaines"),
 "soutien-psychologique-apres-catastrophe": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Soutien psychologique"),
 "plan-orsec-ppi-pcs-dicrim-comprendre": ("comprendre", "book-open", "#1E3A64", "#3462A3", "Organisation des secours"),
 "panne-telecommunications-internet": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Panne de télécommunications"),
 "accident-route-que-faire": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Accident de la route"),
 "malaise-cardiaque-avc-reconnaitre": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Infarctus et AVC"),
 "morsures-piqures-que-faire": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Morsures et piqûres"),
 "electrocution-accident-electrique": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Accident électrique"),
 "radon-maison-risque": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Radon dans l’habitat"),
 "personne-disparue-crise": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Rechercher un proche"),
 "fortes-chaleurs-travail": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Chaleur au travail"),
 "arret-cardiaque-massage-defibrillateur": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Arrêt cardiaque"),
 "etouffement-bebe-nourrisson": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Étouffement du bébé"),
 "hemorragie-compression-garrot": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Hémorragie et garrot"),
 "choc-anaphylactique-adrenaline": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Allergie grave"),
 "etouffement-adulte-enfant": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Étouffement adulte enfant"),
 "personne-inconsciente-position-laterale-securite": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Perte de connaissance"),
 "brulure-thermique-que-faire": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Brûlures thermiques"),
 "coup-de-chaleur-insolation": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Coup de chaleur"),
 "hypothermie-rechauffement-secours": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Hypothermie et secours"),
 "crise-epilepsie-convulsions": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Épilepsie et convulsions"),
 "crise-asthme-difficulte-respiratoire": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Crise d'asthme"),
 "hypoglycemie-diabete-urgence": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Hypoglycémie et diabète"),
 "hyperglycemie-acidocetose-diabetique": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Hyperglycémie et acidocétose"),
 "deshydratation-severe-adulte-enfant": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Déshydratation sévère"),
 "urgence-obstetricale-accouchement-imprevu": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Accouchement en urgence"),
 "hemorragie-grossesse-post-partum": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Hémorragies obstétricales"),
 "traumatisme-cranien-chute": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Traumatisme crânien"),
 "traumatisme-colonne-vertebrale": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Traumatisme du rachis"),
 "fracture-ouverte-fermee-immobilisation": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Fractures et immobilisation"),
 "plaie-thoracique-traumatisme-poitrine": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Traumatisme du thorax"),
 "traumatisme-abdominal-hemorragie-interne": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Traumatisme abdominal"),
 "amputation-accidentelle-premiers-secours": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Amputation accidentelle"),
 "brulure-chimique-peau-yeux": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Brûlures chimiques"),
 "inhalation-fumees-incendie": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Inhalation de fumées"),
 "gelures-extremites-premiers-secours": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Gelures des extrémités"),
 "surdose-medicaments-opioides": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Surdose et naloxone"),
 "risque-suicidaire-aider-proche": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Prévention du suicide"),
 "sepsis-infection-grave-signes-alerte": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Sepsis et infection"),
 "meningite-symptomes-urgence": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Méningite et urgence"),
 "fievre-nourrisson-moins-trois-mois": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Fièvre du nourrisson"),
 "bronchiolite-detresse-respiratoire-bebe": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Bronchiolite du nourrisson"),
 "diarrhee-vomissements-rehydratation-orale": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Diarrhée et vomissements"),
 "douleur-abdominale-aigue-signes-graves": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Douleur abdominale aiguë"),
 "interruption-oxygene-medical-respirateur": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Assistance respiratoire"),
 "dialyse-interruption-soins-urgence": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Interruption de dialyse"),
 "insuline-conservation-sans-refrigerateur": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Conservation de l'insuline"),
 "rupture-traitement-maladie-chronique": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Rupture de traitement"),
 "violences-conjugales-familiales-urgence": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Violences et protection"),
 "accident-baignade-electrique-eau-inondee": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Eau et danger électrique"),
 "ingestion-pile-bouton-aimant-enfant": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Piles et aimants"),
 "accident-ecrasement-ensevelissement": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Écrasement et ensevelissement"),
 "evacuation-personne-mobilite-reduite": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Évacuation et handicap"),
 "rechaud-camping-barbecue-risques-interieur": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Réchauds et barbecues"),
 "eau-contamination-chimique-metaux": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Pollution chimique de l'eau"),
 "foule-mouvement-panique-ecrasement": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Mouvements de foule"),
 "enfant-enferme-voiture-chaleur": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Enfant enfermé en voiture"),
 "enfant-pendu-strangulation-accidentelle": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Strangulation accidentelle"),
 "incendie-batterie-lithium-trottinette": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Incendie de batterie"),
 "degagement-urgence-victime-danger-immediat": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Dégagement d'urgence"),
 "plaie-desinfection-pansement-infection": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Soins des plaies"),
 "entorse-luxation-traumatisme-articulaire": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Entorses et luxations"),
 "saignement-nez-epistaxis": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Saignement de nez"),
 "blessure-oeil-corps-etranger": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Blessures de l'œil"),
 "urgence-dentaire-dent-cassee-expulsee": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Urgences dentaires"),
 "fievre-adulte-enfant-mesures-surveillance": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Fièvre et surveillance"),
 "infection-urinaire-pyelonephrite-urgence": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Infections urinaires"),
 "tetanos-plaie-souillee-vaccination": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Tétanos et vaccination"),
 "anticoagulants-blessure-saignement": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Anticoagulants et blessures"),
 "medicaments-automedication-sans-medecin": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Automédication et précautions"),
 "escarres-prevention-personne-alitee": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Prévention des escarres"),
 "personne-agee-confusion-aigue-delirium": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Confusion aiguë"),
 "sevrage-medicaments-alcool-risques": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Risques du sevrage"),
 "pharmacie-fermee-ordonnance-renouvellement": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Pharmacie et ordonnance"),
 "allaitement-lait-infantile-situation-urgence": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Alimentation du nourrisson"),
 "lavage-mains-hygiene-sans-eau-courante": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Hygiène sans eau courante"),
 "eaux-usees-refoulement-egouts": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Refoulement des égouts"),
 "eau-puits-source-potabilite-risques": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Eau de puits et sources"),
 "eau-pluie-recuperation-usages-sanitaires": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Récupération d'eau de pluie"),
 "jerricans-nettoyage-desinfection-eau": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Jerricans d'eau potable"),
 "dechets-menagers-interruption-collecte": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Gestion des déchets"),
 "protections-hygiene-menstruelle-crise": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Hygiène menstruelle"),
 "botulisme-conserves-maison-prevention": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Botulisme et conserves"),
 "cueillette-plantes-champignons-intoxication": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Cueillette et intoxications"),
 "cuisson-economie-eau-combustible": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Cuisson économique"),
 "cheminee-poele-tirage-feu-conduit": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Feux de cheminée"),
 "stockage-carburant-essence-gazole-securite": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Stockage des carburants"),
 "bouteille-gaz-butane-propane-stockage": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Stockage du gaz"),
 "gel-canalisations-degel-fuite-eau": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Gel des canalisations"),
 "fissures-batiment-risque-effondrement": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Fissures et effondrement"),
 "securiser-portes-fenetres-vitres-brisees": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Sécuriser les ouvertures"),
 "premiers-secours-chien-chat-urgence": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Premiers secours animaux"),
 "autisme-troubles-cognitifs-evacuation-crise": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Autisme et évacuation"),
 "orientation-carte-boussole-sans-gps": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Orientation sans GPS"),
 "voiture-immobilisee-route-isolee-panne": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Panne en zone isolée"),
 "signaux-detresse-sifflet-lampe-visuels": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Signaux de détresse"),
 "coordonnees-gps-localiser-victime-hors-ligne": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Localisation hors ligne"),
 "deces-domicile-situation-crise-demarches": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Décès à domicile"),
 "hebergement-urgence-sans-logement-apres-sinistre": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Hébergement d'urgence"),
 "moisissures-logement-humide-decontamination": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Humidité et moisissures"),
 "dates-peremption-dlc-ddm-stock-alimentaire": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Dates de conservation"),
 "alimentation-equilibree-reserves-longue-duree": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Alimentation et réserves"),
 "documents-identite-perdus-detruits-sinistre": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Papiers d'identité perdus"),
 "panne-paiements-bancaires-droits-solutions": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Panne des paiements"),
 "aides-financieres-sociales-apres-catastrophe": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Aides après catastrophe"),
 "archives-urgence-cartes-documents-hors-ligne": ("reagir", "siren", "#8A1F2E", "#B83A4A", "Archives d'urgence"),
}
GROUPS = [
 ("kit", "Le kit d'urgence 72 h", "L'eau, les repas sans cuisson, la liste à cocher, le sac à emporter, le guide officiel et un kit à petit prix."),
 ("reagir", "Réagir en cas de crise", "Les bons réflexes pour chaque situation, dans l'ordre : avant, pendant, après. Pour les risques de votre commune : georisques.gouv.fr."),
 ("foyer", "Protéger son foyer", "Adapter la préparation à votre famille, aux enfants, aux personnes fragiles, aux animaux, au logement et à la voiture."),
 ("equiper", "S'équiper intelligemment", "Radio, lampes, piles, trousse, batteries, eau potable, détecteur de fumée : des critères de choix neutres, sans marques."),
 ("anticiper", "Anticiper et s'entraider", "Faire le point sur sa préparation, s'organiser en famille et avec ses voisins."),
 ("outremer", "Préparation outre-mer", "Cyclones, séismes, volcans : ce qui change dans le kit selon votre territoire."),
 ("comprendre", "Comprendre et s'informer", "Les principaux points du guide officiel, les questions fréquentes, le glossaire, les sources publiques citées et la méthode de rédaction."),
]
# Pages piliers des univers (le kit 72 h a déjà sa page centrale)
PILLARS = {"kit": "kit-de-survie-72h", "reagir": "reagir-en-cas-de-crise", "foyer": "proteger-son-foyer",
           "equiper": "s-equiper-kit-urgence", "anticiper": "anticiper-s-entraider", "outremer": "preparation-outre-mer",
           "comprendre": "comprendre-s-informer"}
UNIV = {
 "kit": ["kit-de-survie-72h","kit-urgence-72h-gouvernement","checklist-kit-urgence-72h","que-mettre-dans-un-kit-d-urgence","combien-eau-stocker-par-personne","aliments-sans-cuisson-kit-urgence","sac-de-secours","sac-urgence-croix-rouge-catakit","kit-de-survie-72h-pas-cher","kit-de-survie-tout-pret-comment-choisir","kit-7-jours-strategie-europeenne-72h","kit-de-survie-gouvernement-pdf","argent-liquide-kit-urgence"],
 "reagir": [  # v6 : situations les plus urgentes d'abord (alerte, mise à l'abri, danger immédiat), puis les autres
  "signal-alerte-sirene","fr-alert-que-faire","confinement-que-faire","accident-industriel-nuage-toxique","attaque-terroriste-que-faire","accident-nucleaire-iode",
  "feu-de-foret-que-faire","inondation-que-faire","seisme-que-faire","cyclone-que-faire","tempete-que-faire",
  "canicule-que-faire","vague-de-froid-que-faire","se-chauffer-sans-electricite","coupure-electricite-que-faire","cyberattaque-que-faire","panne-numerique-cyberattaque-72h",
  "tensions-internationales-se-preparer","gerer-stress-crise","preparation-catastrophe-naturelle","couper-gaz-eau-electricite","bloque-ascenseur-que-faire","coupure-eau-que-faire","tempete-solaire-que-faire","black-out-que-faire","gestes-premiers-secours-urgence","incendie-habitation-evacuation","fuite-gaz-odeur-gaz-que-faire","catastrophe-naturelle-assurance-indemnisation","epidemie-pandemie-que-faire","noyade-prevention-premiers-secours","intoxication-alimentaire-rappel-produits","orage-violent-foudre-tornade"
 ,"pollution-air-pic-pollution-que-faire","intoxication-produits-menagers-centre-antipoison","neige-verglas-deplacements-securite","penurie-alimentaire-approvisionnement","retour-logement-apres-catastrophe","glissement-terrain-effondrement-eboulement","avalanche-prevention-alerte-secours","transport-matieres-dangereuses-accident","rupture-barrage-alerte-evacuation","emeutes-violences-urbaines-couvre-feu","soutien-psychologique-apres-catastrophe","panne-telecommunications-internet","accident-route-que-faire","malaise-cardiaque-avc-reconnaitre","morsures-piqures-que-faire","electrocution-accident-electrique","radon-maison-risque","personne-disparue-crise","fortes-chaleurs-travail","arret-cardiaque-massage-defibrillateur","etouffement-bebe-nourrisson","hemorragie-compression-garrot","choc-anaphylactique-adrenaline","etouffement-adulte-enfant","personne-inconsciente-position-laterale-securite","brulure-thermique-que-faire","coup-de-chaleur-insolation","hypothermie-rechauffement-secours","crise-epilepsie-convulsions","crise-asthme-difficulte-respiratoire","hypoglycemie-diabete-urgence","hyperglycemie-acidocetose-diabetique","deshydratation-severe-adulte-enfant","urgence-obstetricale-accouchement-imprevu","hemorragie-grossesse-post-partum","traumatisme-cranien-chute","traumatisme-colonne-vertebrale","fracture-ouverte-fermee-immobilisation","plaie-thoracique-traumatisme-poitrine","traumatisme-abdominal-hemorragie-interne","amputation-accidentelle-premiers-secours","brulure-chimique-peau-yeux","inhalation-fumees-incendie","gelures-extremites-premiers-secours","surdose-medicaments-opioides","risque-suicidaire-aider-proche","sepsis-infection-grave-signes-alerte","meningite-symptomes-urgence","fievre-nourrisson-moins-trois-mois","bronchiolite-detresse-respiratoire-bebe","diarrhee-vomissements-rehydratation-orale","douleur-abdominale-aigue-signes-graves","interruption-oxygene-medical-respirateur","dialyse-interruption-soins-urgence","insuline-conservation-sans-refrigerateur","rupture-traitement-maladie-chronique","violences-conjugales-familiales-urgence","accident-baignade-electrique-eau-inondee","ingestion-pile-bouton-aimant-enfant","accident-ecrasement-ensevelissement","evacuation-personne-mobilite-reduite","rechaud-camping-barbecue-risques-interieur","eau-contamination-chimique-metaux","foule-mouvement-panique-ecrasement","enfant-enferme-voiture-chaleur","enfant-pendu-strangulation-accidentelle","incendie-batterie-lithium-trottinette","degagement-urgence-victime-danger-immediat","plaie-desinfection-pansement-infection","entorse-luxation-traumatisme-articulaire","saignement-nez-epistaxis","blessure-oeil-corps-etranger","urgence-dentaire-dent-cassee-expulsee","fievre-adulte-enfant-mesures-surveillance","infection-urinaire-pyelonephrite-urgence","tetanos-plaie-souillee-vaccination","anticoagulants-blessure-saignement","medicaments-automedication-sans-medecin","escarres-prevention-personne-alitee","personne-agee-confusion-aigue-delirium","sevrage-medicaments-alcool-risques","pharmacie-fermee-ordonnance-renouvellement","allaitement-lait-infantile-situation-urgence","lavage-mains-hygiene-sans-eau-courante","eaux-usees-refoulement-egouts","eau-puits-source-potabilite-risques","eau-pluie-recuperation-usages-sanitaires","jerricans-nettoyage-desinfection-eau","dechets-menagers-interruption-collecte","protections-hygiene-menstruelle-crise","botulisme-conserves-maison-prevention","cueillette-plantes-champignons-intoxication","cuisson-economie-eau-combustible","cheminee-poele-tirage-feu-conduit","stockage-carburant-essence-gazole-securite","bouteille-gaz-butane-propane-stockage","gel-canalisations-degel-fuite-eau","fissures-batiment-risque-effondrement","securiser-portes-fenetres-vitres-brisees","premiers-secours-chien-chat-urgence","autisme-troubles-cognitifs-evacuation-crise","orientation-carte-boussole-sans-gps","voiture-immobilisee-route-isolee-panne","signaux-detresse-sifflet-lampe-visuels","coordonnees-gps-localiser-victime-hors-ligne","deces-domicile-situation-crise-demarches","hebergement-urgence-sans-logement-apres-sinistre","moisissures-logement-humide-decontamination","dates-peremption-dlc-ddm-stock-alimentaire","alimentation-equilibree-reserves-longue-duree","documents-identite-perdus-detruits-sinistre","panne-paiements-bancaires-droits-solutions","aides-financieres-sociales-apres-catastrophe","archives-urgence-cartes-documents-hors-ligne"],
 "foyer": ["kit-urgence-72h-famille-appartement-voiture","kit-urgence-bebe","kit-urgence-enfants-ecole","kit-urgence-personne-agee","kit-urgence-handicap","kit-urgence-animaux","kit-urgence-voiture","plan-familial-mise-en-surete"],
 "equiper": ["radio-a-piles-kit-urgence","radioamateurs-adrasec-black-out","communiquer-sans-reseau","lampe-frontale-lanterne-kit-urgence","piles-kit-urgence","batterie-externe-station-electrique","recharger-telephone-coupure-courant","couverture-de-survie","detecteur-de-fumee","monoxyde-de-carbone-detecteur","trousse-de-secours-kit-urgence","medicaments-traitement-crise","purifier-eau-pastilles-filtre","groupe-electrogene-securite","generateur-electrique-panneau-solaire","frigo-congelateur-coupure-electricite","feu-casserole-debut-incendie","toilettes-seches-hygiene-sans-eau"],
 "anticiper": ["diagnostic-suis-je-pret","entraide-voisins-crise","arnaque-kit-urgence-gratuit"],
 "outremer": ["kit-urgence-guadeloupe","kit-urgence-martinique","kit-urgence-guyane","kit-urgence-la-reunion","kit-urgence-mayotte","kit-urgence-saint-martin-saint-barthelemy","restrictions-eau-secheresse-outre-mer","dengue-chikungunya-outre-mer","eruption-volcanique-que-faire","submersion-marine-houle-cyclonique"],
 "comprendre": ["guide-tous-responsables-resume","questions-reponses-kit-urgence","glossaire-preparation-crise","sources","charte-editoriale","aide-application","pourquoi","licence-visuels","plan-orsec-ppi-pcs-dicrim-comprendre"],
}
NAV = [("diagnostic-suis-je-pret.html", "Suis-je prêt ?"), ("kit-de-survie-72h.html", "Kit 72 h"), ("reagir-en-cas-de-crise.html", "Réagir aux crises"),
       ("proteger-son-foyer.html", "Protéger mon foyer"), ("s-equiper-kit-urgence.html", "S'équiper"), ("preparation-outre-mer.html", "Outre-mer"),
       ("anticiper-s-entraider.html", "S'entraider"), ("tous-les-guides.html", "Tous les guides")]

def _remap():
    for u, lst in UNIV.items():
        for sl in lst:
            if sl in CAT and not getattr(_remap, "done_" + sl, False):
                v = CAT[sl]; CAT[sl] = (u,) + tuple(v[1:]); setattr(_remap, "done_" + sl, True)
_remap()

def icon_inner(name):
    s = open(f"{ICONS}/{name}.svg").read()
    return re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1).strip()

def thumb(slug):
    cat, ic, c1, c2, _ = CAT[slug]
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 270" width="480" height="270" role="img" aria-hidden="true">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>
<rect width="480" height="270" fill="url(#g)"/>
<circle cx="400" cy="40" r="120" fill="#fff" fill-opacity=".07"/><circle cx="60" cy="250" r="90" fill="#fff" fill-opacity=".06"/>
<circle cx="240" cy="135" r="74" fill="#fff" fill-opacity=".12"/>
<g transform="translate(192 87) scale(4)" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{icon_inner(ic)}</g>
</svg>'''
    os.makedirs(f"{SITE}/img/cards", exist_ok=True)
    open(f"{SITE}/img/cards/{slug}.svg", "w").write(svg)

def desc_of(slug):
    try: s = open(f"{SITE}/{slug}.html", encoding="utf-8").read()
    except FileNotFoundError: return ""
    m = re.search(r'name="description" content="(.*?)"', s)
    return html.unescape(m.group(1)) if m else ""

def preview(d, n=110):
    """Aperçu court tiré de la meta description existante (v6) : 1re phrase, sinon coupe au mot."""
    d = re.sub(r"\s+", " ", d or "").strip()
    m = re.match(r"(.+?[.!?])(?:\s|$)", d)
    if m and 40 <= len(m.group(1)) <= n: return m.group(1)
    if len(d) <= n: return d
    return d[:n].rsplit(" ", 1)[0].rstrip(" ,;:–-") + "…"

def card(slug, short=False, eager=False, attrs=""):
    t = CAT[slug][4]; d0 = desc_of(slug); d = html.escape(preview(d0) if short else d0)
    img = f"img/photos/{slug}.jpg" if os.path.exists(f"{SITE}/img/photos/{slug}.jpg") else f"img/cards/{slug}.svg"
    load = ' loading="eager"' if eager else ' loading="lazy"'
    return (f'<a class="gcard" href="{slug}.html"{attrs}><img src="{img}" alt="" width="480" height="270"{load}>'
            f'<span class="gcard-b"><strong>{html.escape(t)}</strong><span>{d}</span></span></a>')

def cards(slugs, short=False, eager=0):
    return ('<div class="gcards' + (' gcards--short' if short else '') + '">'
            + "".join(card(s, short, i < eager) for i, s in enumerate(slugs)) + "</div>")

SEARCH_SVG = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'

def header(cur):
    AC = ' aria-current="page"'
    nav = "".join(f'<li><a href="{h}"{AC if h == cur else ""}>{t}</a></li>' for h, t in NAV)
    return ('<div class="site-head"><div class="wrap-w head-in">'
            '<a class="brand" href="./"><img src="icon-192.png" alt="" width="40" height="40"><span class="brand-t"><span class="brand-n">Tous prêts</span>'
            '<span class="brand-s">Se préparer chez soi, d\'après le guide officiel</span></span></a>'
            '<form class="search" role="search" action="tous-les-guides.html"><label class="sr" for="q">Rechercher un guide</label>'
            '<input id="q" name="q" type="search" placeholder="Rechercher : eau, radio, coupure…" autocomplete="off">'
            f'<button type="submit" aria-label="Rechercher">{SEARCH_SVG}</button><ul class="search-res" hidden></ul></form>'
            '<a class="head-cta" href="./">Ouvrir l\'appli</a></div></div>'
            f'<nav class="topnav" aria-label="Thèmes"><div class="wrap-w"><ul>{nav}</ul></div></nav>')

EXTRA_REL = {
 "inondation-que-faire": ["cyclone-que-faire", "kit-urgence-voiture"],
 "tempete-que-faire": ["cyclone-que-faire", "groupe-electrogene-securite"],
 "canicule-que-faire": ["feu-de-foret-que-faire", "kit-urgence-personne-agee"],
 "vague-de-froid-que-faire": ["groupe-electrogene-securite", "couverture-de-survie"],
 "coupure-electricite-que-faire": ["groupe-electrogene-securite", "batterie-externe-station-electrique", "lampe-frontale-lanterne-kit-urgence"],
 "confinement-que-faire": ["accident-nucleaire-iode", "signal-alerte-sirene"],
 "preparation-catastrophe-naturelle": ["seisme-que-faire", "feu-de-foret-que-faire", "cyclone-que-faire"],
 "kit-urgence-72h-famille-appartement-voiture": ["kit-urgence-voiture", "kit-urgence-enfants-ecole", "kit-urgence-personne-agee", "kit-urgence-handicap"],
 "radio-a-piles-kit-urgence": ["piles-kit-urgence", "lampe-frontale-lanterne-kit-urgence"],
 "checklist-kit-urgence-72h": ["diagnostic-suis-je-pret", "plan-familial-mise-en-surete"],
 "kit-de-survie-72h": ["diagnostic-suis-je-pret", "kit-7-jours-strategie-europeenne-72h"],
 "fr-alert-que-faire": ["signal-alerte-sirene", "arnaque-kit-urgence-gratuit"],
 "entraide-voisins-crise": ["kit-urgence-personne-agee", "plan-familial-mise-en-surete"],
 "combien-eau-stocker-par-personne": ["purifier-eau-pastilles-filtre"],
 "panne-numerique-cyberattaque-72h": ["cyberattaque-que-faire", "coupure-electricite-que-faire", "radio-a-piles-kit-urgence", "batterie-externe-station-electrique"],
 "cyberattaque-que-faire": ["panne-numerique-cyberattaque-72h"],
 "questions-reponses-kit-urgence": ["glossaire-preparation-crise", "diagnostic-suis-je-pret"],
 "guide-tous-responsables-resume": ["glossaire-preparation-crise", "kit-de-survie-gouvernement-pdf"],
 "kit-urgence-72h-gouvernement": ["arnaque-kit-urgence-gratuit", "kit-de-survie-gouvernement-pdf"],
}

def related_for(slug, have):
    cat = CAT.get(slug, ("bases",))[0]
    pool = [s for s, v in CAT.items() if v[0] == cat and s != slug and s not in have and v[0] not in ("apropos", "comprendre")]
    pool += [s for s in ("kit-de-survie-72h", "checklist-kit-urgence-72h", "questions-reponses-kit-urgence") if s != slug and s not in have and s not in pool]
    return pool

def transform(f):
    slug = f[:-5]
    s = open(f"{SITE}/{f}", encoding="utf-8").read()
    o = s
    # 1. en-tête
    if 'class="topnav"' not in s:
        s = re.sub(r'<div class="site-head">.*?</div></div></header>', lambda m: header(f) + "</header>", s, count=1, flags=re.S)
    else:
        s = re.sub(r'<div class="site-head">.*?</nav>', lambda m: header(f), s, count=1, flags=re.S)
    # 2. barre latérale
    s = re.sub(r'<div class="layout"><nav class="risks".*?</nav>', "", s, count=1, flags=re.S)
    s = s.replace("</main></div>\n<footer", "</main>\n<footer")
    # 3. héros
    s = re.sub(r'<span class="emoji"[^>]*>.*?</span>\n?', "", s, count=1)
    m = re.search(r'<div class="meta"><span>Mis à jour le ([^<]+)</span><span>(.*?)</span></div>', s)
    if m:
        date, src = m.group(1), re.sub(r"^Sources? : ", "", m.group(2))
        cta2 = ('<a class="btn btn-2" href="kit-urgence-72h-gouvernement.html">Comprendre le guide de l\'État</a>'
                if slug == "checklist-kit-urgence-72h" else
                '<a class="btn btn-2" href="checklist-kit-urgence-72h.html">Imprimer la checklist</a>')
        new = (f'<p class="byline">Par la rédaction de <a href="pourquoi.html">Tous prêts</a> · Mis à jour le {date}</p>'
               f'<div class="hero-cta noprint"><a class="btn" href="./">Cocher ma liste dans l\'appli</a>{cta2}</div>'
               '<p class="hero-note noprint">La liste se coche sur votre appareil, même hors ligne. Rien n\'est envoyé.</p>')
        s = s[:m.start()] + new + s[m.end():]
        disc = (f'<p class="disclaimer"><strong>Informations pratiques, sources officielles</strong> ({src}). '
                'Elles ne remplacent pas les consignes des autorités. En cas d\'urgence, appelez le <a href="tel:112">112</a> '
                'et suivez les consignes de la préfecture, de la radio et de FR-Alert.</p>')
        s = s.replace('</div></div>\n<div class="wrap">\n', '</div></div>\n<div class="wrap">\n' + disc, 1)
    # 4. À lire aussi en cartes
    def va(mm):
        hrefs = re.findall(r'href="([a-z0-9-]+)\.html"', mm.group(0))
        sl = [h for h in hrefs if h in CAT and h != slug][:6]
        extra = [x for x in related_for(slug, sl)][: max(0, 3 - len(sl))]
        return ('<section id="voir-aussi" aria-labelledby="voir-aussi-t"><h2 id="voir-aussi-t">À lire aussi</h2>'
                + cards(sl + extra) + "</section>")
    if 'id="voir-aussi"' in s and 'class="gcards"' not in s[s.find('id="voir-aussi"'):s.find('id="voir-aussi"') + 4000]:
        s = re.sub(r'<section id="voir-aussi".*?</section>', va, s, count=1, flags=re.S)
    elif 'id="voir-aussi"' not in s and slug in CAT and CAT[slug][0] not in ("apropos",) and '<div class="cta-box' in s:
        rel = related_for(slug, [])[:3]
        sec = ('<section id="voir-aussi" aria-labelledby="voir-aussi-t"><h2 id="voir-aussi-t">À lire aussi</h2>'
               + cards(rel) + "</section>\n")
        s = s.replace('<div class="cta-box', sec + '<div class="cta-box', 1)
    # 3 bis. image du héros (photo de la page, sinon illustration)
    if 'class="hero-img"' not in s and '<p class="hero-note' in s:
        src = f"img/photos/{slug}.jpg" if slug in CAT and os.path.exists(f"{SITE}/img/photos/{slug}.jpg") else (f"img/cards/{slug}.svg" if slug in CAT else None)
        if src:
            s = s.replace('<div class="hero"><div class="wrap">', '<div class="hero hero--img"><div class="wrap">', 1)
            s = re.sub(r'(<p class="hero-note[^>]*>.*?</p>)', lambda m: m.group(1) + f'<figure class="hero-img"><img src="{src}" alt="{html.escape(CAT[slug][4])} : illustration" width="960" height="540" fetchpriority="high"></figure>', s, count=1)
    # 4 ter. fil d'Ariane : Tous prêts › Tous les guides › Rubrique › page
    s = re.sub(r'(<div class="crumbs"><a href="\./">Tous prêts</a> › )<a href="tous-les-guides\.html">Tous les guides</a> › <a href="[^"]*">[^<]*</a> › ', r'\1', s, count=1)
    cat = CAT.get(slug, (None,))[0]
    gname = dict((g[0], g[1]) for g in GROUPS).get(cat)
    if gname and 'class="crumbs"' in s and 'tous-les-guides.html' not in s[s.find('class="crumbs"'):s.find('class="crumbs"')+400]:
        s = s.replace('<div class="crumbs"><a href="./">Tous prêts</a> › ',
                      f'<div class="crumbs"><a href="./">Tous prêts</a> › <a href="tous-les-guides.html">Tous les guides</a> › <a href="{PILLARS.get(cat, "tous-les-guides")}.html">{gname}</a> › ', 1)
        def bc(mm):
            j = json.loads(mm.group(1))
            for node in j.get("@graph", [j]):
                if node.get("@type") == "BreadcrumbList":
                    it = node["itemListElement"]
                    if len(it) == 2:
                        node["itemListElement"] = [it[0], {"@type": "ListItem", "position": 2, "name": "Tous les guides", "item": "https://tousprets.fr/tous-les-guides.html"}, dict(it[1], position=3)]
            return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>'
        s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', bc, s, flags=re.S)
    # 4 bis. image de partage = photo de la page si elle existe
    if os.path.exists(f"{SITE}/img/photos/{slug}.jpg"):
        url = f"https://tousprets.fr/img/photos/{slug}.jpg"
        s = re.sub(r'(property="og:image" content=")[^"]*"', lambda m: m.group(1) + url + '"', s, count=1)
        s = re.sub(r'(name="twitter:image" content=")[^"]*"', lambda m: m.group(1) + url + '"', s, count=1)
        s = re.sub(r'<meta property="og:image:(?:width|height|type)"[^>]*>\n?', "", s)
        try:
            cred = {c["slug"]: c for c in json.load(open(f"{SITE}/img/photos/credits.json"))}.get(slug, {})
        except Exception:
            cred = {}
        auteur = (cred.get("auteur") or "").strip()
        imgobj = {"@type": "ImageObject", "url": url, "contentUrl": url, "width": 960, "height": 540,
                  "caption": CAT.get(slug, (0, 0, 0, 0, slug))[4] + " : illustration",
                  "license": "https://creativecommons.org/publicdomain/zero/1.0/deed.fr",
                  "acquireLicensePage": "https://tousprets.fr/licence-visuels.html#photos-credits",
                  "creditText": (auteur + " (CC0)") if auteur else "Domaine public (CC0)"}
        if auteur: imgobj["creator"] = {"@type": "Person", "name": auteur}
        def setimg(mm):
            j = json.loads(mm.group(1))
            for node in j.get("@graph", [j]):
                if node.get("@type") in ("Article", "WebPage"):
                    node["image"] = imgobj
            return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>'
        s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', setimg, s, flags=re.S)
    # 4 quinquies. liens connexes supplémentaires (maillage vers les nouvelles pages)
    if slug in EXTRA_REL and 'id="voir-aussi"' in s:
        i = s.find('id="voir-aussi"'); j = s.find('</section>', i)
        block = s[i:j]
        add = "".join(card(x) for x in EXTRA_REL[slug] if f'href="{x}.html"' not in block and os.path.exists(f"{SITE}/{x}.html"))
        if add and '<div class="gcards">' in block:
            k = s.rfind('</div>', i, j)
            s = s[:k] + add + s[k:]
    # 4 quater. lien « Signaler une erreur »
    if 'class="report' not in s and '<div class="cta-box' in s:
        import urllib.parse
        t = re.search(r"<title>(.*?)</title>", s)
        subj = urllib.parse.quote("Erreur sur " + slug + ".html")
        rep = (f'<p class="report noprint">Une information vous semble fausse ou dépassée ? '
               f'<a href="mailto:relaxvendome@gmail.com?subject={subj}">Signaler une erreur</a> · '
               f'<a href="charte-editoriale.html">Notre charte éditoriale</a></p>\n')
        s = s.replace('<div class="cta-box', rep + '<div class="cta-box', 1)
    # 5. scripts
    if "search.js" not in s:
        s = s.replace("</body>", '<script src="search.js" defer></script>\n</body>', 1)
    if s != o:
        open(f"{SITE}/{f}", "w", encoding="utf-8").write(s)
        return True
    return False

def search_index():
    out = []
    for f in sorted(glob.glob(f"{SITE}/*.html")):
        slug = os.path.basename(f)[:-5]
        if slug not in CAT or slug == "tous-les-guides": continue
        s = open(f, encoding="utf-8").read()
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        qs = re.findall(r'"@type": "Question", "name": "(.*?)"', s)
        cat = CAT[slug][0]; gname = dict((g[0], g[1]) for g in GROUPS).get(cat, "Outils et repères")
        out.append({"u": slug + ".html", "c": gname, "t": re.sub("<[^>]+>", "", h1.group(1)) if h1 else CAT[slug][4],
                    "d": desc_of(slug), "k": " ".join(qs)[:1500]})
    json.dump(out, open(f"{SITE}/search-index.json", "w"), ensure_ascii=False, separators=(",", ":"))
    # v75 : CAT ne connaît que les anciens guides ; on complète depuis tous-les-guides.html
    import importlib.util
    sp = importlib.util.spec_from_file_location("index_v75", os.path.join(os.path.dirname(os.path.abspath(__file__)), "index_v75.py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m.rebuild(SITE)[0]

if __name__ == "__main__":
    # v53 (déc. 2026) : les pages ont été retouchées à la main depuis les générateurs ;
    # la chaîne historique les ramènerait à d'anciennes versions (accueil, FAQ, dates).
    # Par défaut on protège toutes les pages HTML existantes et le sitemap : instantané
    # avant, restauration après. Seuls search-index.json et les NOUVELLES pages passent.
    # TP_FULL=1 pour laisser la chaîne tout réécrire (à vérifier ensuite avec git diff).
    _protect = {}
    if os.environ.get("TP_FULL") != "1":
        for _f in os.listdir(SITE):
            if _f.endswith(".html") or _f in ("sitemap.xml", "app-v19.json"):
                _protect[_f] = open(os.path.join(SITE, _f), "rb").read()
    # v19 : remettre l'accueil sous sa forme d'origine avant toute transformation (réappliqué en fin de chaîne)
    import subprocess as _sp0, sys as _s0
    _v19 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app_v19.py")
    if os.path.exists(_v19):
        _sp0.run([_s0.executable, _v19, SITE, "--undo"], check=True)
    for slug in CAT:
        if os.path.isdir(ICONS) or not os.path.exists(f"{SITE}/img/cards/{slug}.svg"):
            thumb(slug)
    n = 0
    for f in sorted(os.listdir(SITE)):
        if f.endswith(".html") and f != "index.html" and '<div class="site-head">' in open(f"{SITE}/{f}").read():
            n += transform(f)
    print("pages transformées", n, "index recherche", search_index())

    # PIPELINE v4 : enchaîne automatiquement les étapes suivantes (voir _outils/PIPELINE_V4.md)
    import subprocess, sys as _s
    _o = os.path.join(SITE, "_outils")
    # v5 : pages légales (legal_v5), précédent/suivant (prevnext_v5), accueil (apply_landing)
    # v6 : v6_structure (outils des pages test, guides, questions, glossaire, checklist, privacy)
    # v9 : lisibilite_v9 (bloc CSS v9 de style.css, FAQ de sécurité ouvertes, sources avant la FAQ, appli : CSS, progression, confirmation)
    # v13 : v13 (accueil sans animation au chargement pour le LCP, GoatCounter coupé dans l'appli Android, journal des corrections de la charte)
    # v16 : images_v16 (alt descriptifs, JSON-LD et métadonnées XMP/IPTC des images)
    # v18 : pilier_v18 (liens contextuels vers les pages piliers) ; v19 : app_v19 (appli chargée à la demande, accueil = vitrine SEO) ; v21 : landing_v21 (accueil sans doublons, avant v19) ; v22 : landing_v22 (simulateur de foyer, indispensables cochables)
    # v17 : images_v17 (alt avec mot-clé, ImageObject name/caption/keywords, toutes les images dans sitemap.xml)
    # v8 : seo_v8 (titles, descriptions, JSON-LD, Guides complémentaires, sitemap ; données dans seo_v8.json)
    for _cmd in (["legal_v5.py"], ["nav_v4.py"], ["template_v4.py"], ["essentiels.py"], ["merge_now.py"], ["template_v4.py"],
                 ["prevnext_v5.py"], ["v6_structure.py"], ["apply_landing.py", "@index"], ["webp.py", "--lazy"], ["typo_fr.py"], ["brand_v7.py"], ["seo_v8.py"], ["us_v10.py"], ["lisibilite_v9.py"], ["goatcounter.py"], ["droits_v11.py"], ["v13.py"], ["v14.py"], ["photos_v14.py"], ["photos_v36.py"], ["seo15.py"], ["images_v16.py"], ["images_v17.py"], ["pilier_v18.py"], ["landing_v21.py"], ["landing_v22.py"], ["landing_v23.py"], ["landing_v24.py"], ["landing_v25.py"], ["app_v19.py"], ["accueil_v30.py"], ["eau_v35.py"], ["accueil_v31.py"], ["seveso_v32.py"], ["org_v28.py"], ["ctr_v38.py"], ["newpages_v39.py", "--app", "--liens"], ["newpages_v40.py", "--liens"], ["newpages_v41.py"], ["newpages_v44.py"], ["hub_v44.py"], ["cyber_v45.py"], ["liens_v46.py"], ["accueil_v42.py"], ["faq_v43.py"]):
        _f = os.path.join(_o, _cmd[0])
        if os.path.exists(_f):
            _args = [os.path.join(SITE, "index.html")] if _cmd[1:] == ["@index"] else [SITE] + _cmd[1:]
            # v30 : l'accueil opérationnel (accueil_v30.py) a retiré les anciens blocs de la vitrine ;
            # les scripts historiques de la vitrine peuvent ne plus trouver leurs repères : on poursuit.
            _home = os.path.join(SITE, "index.html")
            _v30 = os.path.exists(_home) and '<div id="v30-home">' in open(_home, encoding="utf-8").read()
            _vit = _cmd[0] in ("apply_landing.py", "seo15.py", "v14.py", "landing_v21.py", "landing_v22.py",
                               "landing_v23.py", "landing_v24.py", "landing_v25.py")
            _r = subprocess.run([_s.executable, _f] + _args, check=not (_v30 and _vit))
            if _r.returncode:
                print(f"  ({_cmd[0]} : repères de l'ancienne vitrine absents, ignoré — accueil_v30)")
    for _f, _c in _protect.items():
        open(os.path.join(SITE, _f), "wb").write(_c)
    if _protect:
        print(f"v53 : {len(_protect)} fichiers existants restaurés tels quels (TP_FULL=1 pour tout régénérer)")
