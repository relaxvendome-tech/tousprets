# -*- coding: utf-8 -*-
"""newpages_v34 : guide « Générateur électrique et panneau solaire : que choisir pour une coupure de courant ? » (2 décembre 2026).
Rubrique S'équiper intelligemment › Lumière et énergie. Complète groupe-electrogene-securite (sécurité CO) et
batterie-externe-station-electrique (mAh/Wh, recharge solaire) par le choix et le dimensionnement.
Faits : Santé publique France / service-public (monoxyde de carbone), ARS (dispositif patients à haut risque vital),
formule de production solaire déjà publiée sur le site. Neutre : aucune marque, aucun lien d'affiliation, aucune source américaine.
Usage : python3 newpages_v34.py /chemin/du/site [--force]"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newpages_v20 as base

base.DATE, base.DATE_FR = "2026-12-02", "2 décembre 2026"
base.PAGES.clear()
P = dict(
 slug="generateur-electrique-panneau-solaire", emoji="🔋",
 title="Générateur électrique ou panneau solaire : que choisir ?",
 desc="Groupe électrogène, station électrique, panneau solaire : lequel choisir en cas de coupure de courant, quelle puissance et les règles de sécurité.",
 h1="Générateur électrique et panneau solaire : que choisir pour une coupure de courant ?",
 lead="Pour la plupart des foyers, une batterie externe, une lampe et une radio suffisent pour 72 heures. Un générateur ne devient utile que pour un congélateur, une pompe ou un appareil médical. Deux solutions existent : le groupe électrogène à carburant, puissant mais toujours dehors, et la station électrique rechargée par un panneau solaire, silencieuse et utilisable à l'intérieur.",
 source="Santé publique France et service-public.gouv.fr (monoxyde de carbone), Agences régionales de santé (patients à haut risque vital), guide « Tous responsables » (SGDSN)",
 nav_label="Générateur et panneau solaire",
 sections=[
  ("besoin", "En avez-vous vraiment besoin ?", """
<p>Avant d'acheter, listez ce qui doit <strong>absolument</strong> fonctionner pendant une coupure :</p>
<ul class="check">
<li><strong>Recharger les téléphones, s'éclairer, écouter la radio</strong> : une <a href="batterie-externe-station-electrique.html">batterie externe</a>, des <a href="lampe-frontale-lanterne-kit-urgence.html">lampes</a> et une <a href="radio-a-piles-kit-urgence.html">radio à piles</a> suffisent. Pas besoin de générateur.</li>
<li><strong>Garder un congélateur ou un réfrigérateur au froid plusieurs jours</strong> : une station électrique de grande capacité ou un groupe électrogène.</li>
<li><strong>Un appareil médical</strong> (concentrateur d'oxygène, ventilation, appareil contre l'apnée du sommeil) : une solution de secours est indispensable, à choisir avec votre médecin ou votre prestataire de santé.</li>
<li><strong>Une pompe</strong> (puits, relevage) ou une chaudière : un groupe électrogène, raccordé par un électricien.</li>
</ul>"""),
  ("comparer", "Groupe électrogène ou station électrique : le comparatif", """
<table class="tbl"><thead><tr><th></th><th>Groupe électrogène (essence)</th><th>Station électrique + panneau solaire</th></tr></thead><tbody>
<tr><td><strong>Puissance</strong></td><td>élevée : 1 000 à 3 000 W et plus</td><td>limitée : 300 à 2 000 W selon le modèle</td></tr>
<tr><td><strong>Autonomie</strong></td><td>tant qu'il y a du carburant</td><td>la capacité de la batterie, plus ce que le panneau produit le jour</td></tr>
<tr><td><strong>Où l'utiliser</strong></td><td><strong>uniquement dehors</strong>, loin des ouvertures (monoxyde de carbone)</td><td>à l'intérieur, sans fumée ni gaz</td></tr>
<tr><td><strong>Bruit</strong></td><td>bruyant, gêne pour les voisins</td><td>silencieux</td></tr>
<tr><td><strong>Entretien</strong></td><td>carburant à renouveler, démarrage à tester tous les mois</td><td>batterie à recharger tous les 3 mois environ</td></tr>
<tr><td><strong>Prix indicatif</strong></td><td>300 à 1 500 €</td><td>300 à 1 500 € pour la station, 100 à 400 € pour le panneau</td></tr>
</tbody></table>
<p><strong>Notre repère :</strong> en appartement, ou si vous voulez seulement recharger et éclairer, choisissez une station électrique et un panneau solaire. En maison avec un congélateur plein, une pompe ou une chaudière à garder en marche, un groupe électrogène est plus adapté, à condition de pouvoir l'installer dehors en sécurité.</p>"""),
  ("consommation", "Combien consomment vos appareils ?", """
<p>Additionnez la puissance des appareils à faire tourner <strong>en même temps</strong> (en watts, W), puis l'énergie nécessaire sur une journée (en wattheures, Wh). Ordres de grandeur :</p>
<table class="tbl"><thead><tr><th>Appareil</th><th>Puissance</th><th>Par jour, environ</th></tr></thead><tbody>
<tr><td>Recharge d'un téléphone</td><td>10 à 20 W</td><td>15 Wh par recharge</td></tr>
<tr><td>Lampe LED</td><td>5 à 10 W</td><td>30 à 50 Wh (5 h)</td></tr>
<tr><td>Box internet</td><td>10 à 20 W</td><td>250 à 500 Wh (si le réseau fonctionne)</td></tr>
<tr><td>Ordinateur portable</td><td>30 à 60 W</td><td>100 à 200 Wh</td></tr>
<tr><td>Appareil contre l'apnée du sommeil (sans humidificateur)</td><td>30 à 60 W</td><td>250 à 500 Wh par nuit</td></tr>
<tr><td>Réfrigérateur récent</td><td>100 à 150 W en marche</td><td>500 à 1 000 Wh</td></tr>
<tr><td>Congélateur</td><td>100 à 200 W en marche</td><td>500 à 1 000 Wh</td></tr>
<tr><td>Radiateur électrique</td><td>1 000 à 2 000 W</td><td>trop gourmand : à oublier en secours</td></tr>
</tbody></table>
<p>La consommation réelle figure sur l'étiquette de l'appareil ou sa notice. Un réfrigérateur ou un congélateur demande au démarrage du moteur 3 à 5 fois sa puissance normale pendant quelques secondes : la station ou le groupe doit supporter ce pic.</p>"""),
  ("groupe", "Choisir un groupe électrogène", """
<ul class="check">
<li><strong>La puissance</strong> : ajoutez la puissance des appareils utilisés ensemble et gardez une marge de 20 à 30 %. Pour un congélateur, un réfrigérateur et quelques lampes, 2 000 à 3 000 W suffisent.</li>
<li><strong>Technologie « inverter »</strong> : elle délivre un courant stable, adapté aux appareils électroniques (box, ordinateur, chargeurs, appareils médicaux). Elle est aussi plus silencieuse et consomme moins.</li>
<li><strong>Le carburant</strong> : un groupe de 2 à 3 kW consomme environ 0,5 à 1 litre d'essence par heure à mi-charge. Stockez l'essence dans des jerricans homologués, hors du logement, loin de toute source de chaleur, et renouvelez-la tous les quelques mois (elle se dégrade). Faites le plein moteur arrêté et froid.</li>
<li><strong>Le raccordement</strong> : branchez les appareils directement sur le groupe avec des rallonges adaptées à l'extérieur. <strong>Ne le branchez jamais sur une prise du logement</strong> : pour alimenter l'installation de la maison, un électricien doit poser un inverseur de source. Sans lui, le courant peut repartir sur le réseau et électrocuter les techniciens qui le réparent.</li>
<li><strong>Testez-le</strong> une fois par mois quelques minutes, dehors.</li>
</ul>
<p class="warn"><strong>Danger mortel :</strong> un groupe électrogène rejette du monoxyde de carbone. Jamais à l'intérieur, ni dans un garage, une cave ou un abri, même porte ouverte. <a href="groupe-electrogene-securite.html">Toutes les règles de sécurité</a>.</p>"""),
  ("station", "Choisir une station électrique portable", """
<p>On l'appelle aussi « générateur solaire » : c'est une grosse batterie avec des prises 230 V, des ports USB et une entrée pour un panneau solaire.</p>
<ul class="check">
<li><strong>La capacité (Wh)</strong> : 300 à 500 Wh pour recharger, éclairer et faire tourner un petit appareil médical une nuit ; 1 000 à 2 000 Wh pour un réfrigérateur pendant une journée.</li>
<li><strong>La puissance de sortie (W)</strong> : elle doit dépasser la puissance de vos appareils, pic de démarrage compris pour un réfrigérateur.</li>
<li><strong>Une sortie « sinus pur »</strong>, indispensable pour les appareils électroniques et médicaux.</li>
<li><strong>Les batteries LiFePO4</strong> (lithium fer phosphate) sont plus lourdes, mais durent bien plus longtemps (plusieurs milliers de cycles) et chauffent moins que les autres batteries lithium.</li>
<li><strong>Le stockage</strong> : gardez-la chargée entre 50 et 80 %, au frais et au sec, et rechargez-la tous les 3 mois environ. Ne la laissez pas en charge sans surveillance.</li>
</ul>"""),
  ("solaire", "Choisir un panneau solaire portable", """
<ul class="check">
<li><strong>La puissance</strong> : un panneau pliable de 100 à 200 W est le bon compromis entre production, poids et prix.</li>
<li><strong>Ce qu'il produit vraiment</strong> : puissance du panneau × heures de plein soleil × 0,7. En été en France, comptez environ 5 à 6 heures de plein soleil par jour ; en hiver, 1 à 2 heures. Un panneau de 100 W produit donc environ 350 à 400 Wh par jour en été, mais seulement 70 à 140 Wh en hiver.</li>
<li><strong>La compatibilité</strong> : vérifiez que la tension et la puissance du panneau entrent dans la plage acceptée par la station, et que le connecteur est le bon (un adaptateur est souvent nécessaire).</li>
<li><strong>Bien l'installer</strong> : orienté plein sud, incliné vers le soleil, sans ombre, même partielle, et propre. Réorientez-le dans la journée.</li>
<li>Un petit panneau de 10 à 20 W avec un port USB suffit à recharger un téléphone ou une batterie externe.</li>
</ul>
<p>En hiver, le panneau seul ne suffit pas à recharger une grosse station : prévoyez de la recharger complètement dès qu'une coupure est annoncée (tempête, vigilance orange). <a href="batterie-externe-station-electrique.html#solaire">Les temps de recharge détaillés</a>.</p>"""),
  ("medical", "Vous dépendez d'un appareil médical électrique", """
<ul class="check">
<li>Parlez-en à votre médecin et à votre prestataire de santé : ils peuvent prévoir une batterie de secours pour l'appareil ou une bouteille d'oxygène.</li>
<li>Si vous êtes sous respirateur ou ventilation avec une autonomie très courte, vous pouvez demander le statut de <strong>patient à haut risque vital</strong> auprès de l'Agence régionale de santé (ARS) de votre département, avec un certificat médical, à renouveler chaque année. Le gestionnaire du réseau électrique vous prévient alors en priorité des coupures, mais <strong>le courant n'est pas garanti</strong> : une solution d'alimentation autonome reste nécessaire.</li>
<li>Testez votre solution de secours avec l'appareil avant d'en avoir besoin.</li>
</ul>"""),
 ],
 faq=[
  ("Faut-il un groupe électrogène pour une coupure de courant ?", "Pas forcément. Pour 72 heures, une batterie externe, des lampes, une radio à piles et des aliments sans cuisson suffisent à la plupart des foyers. Un groupe électrogène est utile pour un congélateur, une pompe, une chaudière ou un appareil médical, et il doit toujours fonctionner dehors."),
  ("Peut-on utiliser un groupe électrogène à l'intérieur ?", "Non, jamais : il rejette du monoxyde de carbone, un gaz invisible, inodore et mortel. Ni dans le logement, ni dans un garage, une cave ou un abri, même porte ouverte. Une station électrique sur batterie, elle, peut s'utiliser à l'intérieur."),
  ("Quelle puissance de groupe électrogène pour une maison ?", "Pour un congélateur, un réfrigérateur et quelques lampes, 2 000 à 3 000 W suffisent. Additionnez la puissance des appareils utilisés en même temps, tenez compte du pic de démarrage des moteurs et gardez 20 à 30 % de marge."),
  ("Combien produit un panneau solaire de 100 W ?", "En France, environ 350 à 400 Wh par jour en été et seulement 70 à 140 Wh en hiver, selon l'ensoleillement, l'orientation et l'ombre. La formule : puissance × heures de plein soleil × 0,7."),
  ("Une station électrique peut-elle faire tourner un réfrigérateur ?", "Oui si elle a une sortie sinus pur, une puissance supérieure au pic de démarrage du réfrigérateur et une capacité d'au moins 1 000 Wh pour une journée. Gardez la porte fermée le plus possible."),
  ("Peut-on brancher un groupe électrogène sur une prise de la maison ?", "Non. Pour alimenter l'installation du logement, un électricien doit installer un inverseur de source. Sinon, le courant peut repartir sur le réseau et électrocuter les techniciens qui le réparent."),
 ],
 related=["groupe-electrogene-securite", "batterie-externe-station-electrique", "coupure-electricite-que-faire", "black-out-que-faire", "frigo-congelateur-coupure-electricite", "recharger-telephone-coupure-courant"],
)
base.PAGES.append(P)

if __name__ == "__main__":
    SITE = base.SITE
    print(P["slug"], "title", len(P["title"]), "desc", len(P["desc"]))
    f = os.path.join(SITE, P["slug"] + ".html")
    if os.path.exists(f) and "--force" not in sys.argv:
        print("  existe déjà, non réécrite")
    else:
        open(f, "w", encoding="utf-8").write(base.build(P))
        print("  écrite")
