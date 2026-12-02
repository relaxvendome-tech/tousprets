# -*- coding: utf-8 -*-
"""newpages_v37 : guide « Accident industriel, nuage toxique : que faire ? » (2 décembre 2026).
Rubrique Réagir en cas de crise › Alerte et danger immédiat.
Faits : Géorisques (fiche « Accident industriel » : effets, 1 301 établissements Seveso, signal d'alerte, consignes),
préfecture de Lot-et-Garonne (conseils de comportement), DREAL Auvergne-Rhône-Alpes (fiche PPRT « Se protéger contre
l'effet toxique » : pièce de mise à l'abri, surfaces, matériel, après l'alerte). Aucune source américaine.
Écrit la page seulement si elle n'existe pas (redesign.py la transforme ensuite).
Usage : python3 newpages_v37.py /chemin/du/site [--force]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newpages_v20 as base

base.DATE, base.DATE_FR = "2026-12-02", "2 décembre 2026"
GEO = "https://www.georisques.gouv.fr/minformer-sur-un-risque/accident-industriel"
DREAL = "https://www.auvergne-rhone-alpes.developpement-durable.gouv.fr/IMG/pdf/fiche_1_se_proteger_contre_l_effet_toxique.pdf"
PREF = "https://www.lot-et-garonne.gouv.fr/Actions-de-l-Etat/Securite-et-protection-de-la-population/Securite-civile/Prevention/Conseils-de-comportements-face-a-un-risque-majeur"

base.PAGES.clear()
P = dict(
 slug="accident-industriel-nuage-toxique", emoji="🏭",
 title="Accident industriel, nuage toxique : que faire ?",
 desc="Nuage toxique ou accident industriel : reconnaître l'alerte, se mettre à l'abri, calfeutrer, ne pas chercher les enfants, et que faire après l'alerte.",
 h1="Accident industriel, nuage toxique : que faire ?",
 lead="En cas d'accident industriel avec nuage toxique, mettez-vous à l'abri dans le bâtiment en dur le plus proche, fermez portes et fenêtres, calfeutrez les aérations et arrêtez la ventilation. N'allez pas chercher vos enfants, évitez de téléphoner, ne fumez pas et écoutez la radio. Ne sortez qu'à la fin de l'alerte ou sur ordre des autorités.",
 source="Géorisques (fiche « Accident industriel »), préfecture de Lot-et-Garonne (conseils de comportement face à un risque majeur), DREAL Auvergne-Rhône-Alpes (fiche « Se protéger contre l'effet toxique »), guide « Tous responsables » (SGDSN)",
 nav_label="Accident industriel",
 sections=[
  ("definition", "Accident industriel et nuage toxique : de quoi parle-t-on ?", f"""
<p>Un <strong>accident industriel</strong> est un événement grave sur un site industriel : incendie, explosion, fuite de liquide polluant ou dispersion d'un gaz toxique dans l'air. Il menace le personnel, les riverains et l'environnement. Les sites les plus concernés sont les industries chimiques et pétrochimiques, les dépôts de matières dangereuses et les silos à grains.</p>
<table class="tbl"><thead><tr><th>Effet</th><th>Ce qui se passe</th><th>Danger</th></tr></thead><tbody>
<tr><td><strong>Thermique</strong></td><td>incendie ou explosion</td><td>brûlures</td></tr>
<tr><td><strong>Surpression</strong></td><td>onde de choc d'une explosion</td><td>lésions des tympans et des poumons, éclats de verre</td></tr>
<tr><td><strong>Toxique</strong></td><td>nuage de gaz ou de fumées</td><td>par inhalation, contact avec la peau ou les yeux, ou ingestion</td></tr>
</tbody></table>
<p>Selon Géorisques, les effets peuvent porter jusqu'à plusieurs dizaines de kilomètres. La France compte <strong>1 301 établissements Seveso</strong>, dont 692 « seuil haut » et 609 « seuil bas », classés selon les quantités de substances dangereuses qu'ils stockent. Deux repères : l'explosion de l'usine AZF à Toulouse en 2001 (31 morts) et les incendies de Lubrizol et Normandie Logistique à Rouen en 2019. <a href="{GEO}">Source : Géorisques</a>.</p>"""),
  ("alerte", "Comment êtes-vous alerté ?", """
<ul class="check">
<li><strong>La sirène</strong> : un son montant et descendant, répété trois fois pendant 1 minute 41 secondes, séparées de 5 secondes. <a href="signal-alerte-sirene.html">Reconnaître le signal national d'alerte</a>.</li>
<li><strong>La fin d'alerte</strong> : un son continu de 30 secondes. Tant que vous ne l'avez pas entendu, restez à l'abri.</li>
<li><strong>Votre téléphone</strong> : un message FR-Alert peut s'afficher avec un son strident, même en mode silencieux. <a href="fr-alert-que-faire.html">Que faire quand FR-Alert sonne</a>.</li>
<li><strong>La radio</strong> : les consignes sont diffusées par les radios locales, dont ICI (ex-France Bleu). Une <a href="radio-a-piles-kit-urgence.html">radio à piles</a> fonctionne même si le téléphone et Internet ne passent plus.</li>
</ul>
<p>Une odeur chimique forte, des picotements dans les yeux ou la gorge, ou un panache de fumée près d'un site industriel sont des signes d'alerte : mettez-vous à l'abri sans attendre la sirène.</p>"""),
  ("reflexes", "Que faire pendant l'alerte : les réflexes dans l'ordre", f"""
<ol class="steps">
<li><strong>Mettez-vous à l'abri</strong> dans le bâtiment en dur le plus proche. Ne restez pas dehors ni dans une voiture.</li>
<li><strong>Fermez portes et fenêtres</strong>, puis <strong>calfeutrez</strong> les aérations, bouches de ventilation et bas de porte avec du ruban adhésif large et des linges.</li>
<li><strong>Arrêtez la ventilation, la climatisation et, si possible, le chauffage</strong>, pour ne pas faire entrer l'air extérieur.</li>
<li><strong>Éloignez-vous des fenêtres</strong> : une explosion peut les briser. Ne les ouvrez pas pour regarder dehors.</li>
<li><strong>N'allez pas chercher vos enfants</strong> à l'école ou à la crèche : les équipes les mettent à l'abri et connaissent les consignes.</li>
<li><strong>Ne fumez pas</strong> et n'allumez aucune flamme : le nuage peut être inflammable.</li>
<li><strong>Écoutez la radio</strong> et suivez les consignes des autorités.</li>
<li><strong>Évitez de téléphoner</strong>, pour laisser les lignes aux secours. N'appelez ni la mairie ni l'usine. En cas d'urgence vitale : 112, ou le 114 par SMS.</li>
<li><strong>En cas de gêne respiratoire ou de picotements</strong>, respirez à travers un linge humide.</li>
<li><strong>N'évacuez que sur ordre des autorités</strong>, et tenez-vous prêt à partir vite si elles le demandent.</li>
</ol>
<p><a href="{GEO}">Source : Géorisques</a> ; <a href="{PREF}">préfecture de Lot-et-Garonne</a>.</p>"""),
  ("dehors", "Vous êtes dehors ou en voiture", """
<ul class="check">
<li>Entrez dans le bâtiment le plus proche : commerce, immeuble, administration.</li>
<li>En voiture, garez-vous, sortez et rejoignez un bâtiment. Une voiture donne une fausse impression de sécurité et peut bloquer les secours.</li>
<li>Ne revenez pas sur vos pas pour rentrer chez vous, et ne prenez pas l'ascenseur.</li>
</ul>"""),
  ("piece", "Choisir et préparer la pièce de mise à l'abri", f"""
<p>Si vous habitez près d'un site industriel, choisissez à l'avance la pièce où vous vous abriterez :</p>
<ul class="check">
<li>une pièce de vie (chambre, salon, bureau), du côté opposé au site, et au rez-de-chaussée en maison individuelle ;</li>
<li>avec le moins de murs et de fenêtres donnant sur l'extérieur, et une seule porte ;</li>
<li>sans chaudière, appareil à combustion, tableau électrique ni conduit de cheminée ;</li>
<li>assez grande : de préférence 1,5 m² et 3,6 m³ par personne (au minimum 1 m² et 2,5 m³).</li>
</ul>
<p>Gardez-y un <strong>rouleau de ruban adhésif large</strong> (40 à 50 mm), une radio à piles, une lampe, une trousse de secours, des linges, quelques bouteilles d'eau et un seau s'il n'y a pas de toilettes. <a href="{DREAL}">Source : DREAL Auvergne-Rhône-Alpes</a>.</p>"""),
  ("apres", "Après la fin de l'alerte", f"""
<ul class="check">
<li>Attendez le <strong>son continu de 30 secondes</strong> ou l'annonce des autorités avant de sortir.</li>
<li>Retirez le ruban adhésif, ouvrez portes et fenêtres en grand pour aérer, puis remettez en marche la ventilation et le chauffage.</li>
<li>Suivez les consignes des autorités : elles peuvent concerner l'eau du robinet, les produits du jardin ou le nettoyage des surfaces.</li>
<li>En cas de symptômes (toux, gêne respiratoire, irritation), appelez votre médecin ou le 15.</li>
<li>Remplacez le ruban adhésif et l'eau utilisés. <a href="{DREAL}">Source : DREAL Auvergne-Rhône-Alpes</a>.</li>
</ul>"""),
  ("avance", "Se préparer à l'avance", """
<ul class="check">
<li>Vérifiez s'il y a un site industriel à risque près de chez vous en saisissant votre adresse sur <a href="https://www.georisques.gouv.fr/">georisques.gouv.fr</a>.</li>
<li>Demandez à votre mairie la brochure d'information des riverains et le document sur les risques de la commune (DICRIM).</li>
<li>Apprenez à reconnaître le <a href="signal-alerte-sirene.html">signal d'alerte</a>.</li>
<li>Préparez votre <a href="kit-de-survie-72h.html">kit d'urgence 72 h</a>, avec du ruban adhésif large, et votre <a href="plan-familial-mise-en-surete.html">plan familial de mise en sûreté</a>.</li>
</ul>"""),
 ],
 faq=[
  ("Que faire en cas de nuage toxique ?", "Mettez-vous à l'abri dans un bâtiment en dur, fermez et calfeutrez portes, fenêtres et aérations, arrêtez la ventilation, éloignez-vous des fenêtres et écoutez la radio. Ne sortez qu'à la fin de l'alerte."),
  ("Faut-il aller chercher ses enfants à l'école ?", "Non. Les équipes de l'école ou de la crèche les mettent à l'abri et connaissent les consignes. En vous déplaçant, vous vous exposeriez au nuage."),
  ("Combien de temps rester à l'abri ?", "Jusqu'à la fin de l'alerte, signalée par un son continu de sirène de 30 secondes, ou jusqu'à l'annonce des autorités à la radio."),
  ("Faut-il évacuer en cas d'accident industriel ?", "Seulement si les autorités le demandent. Sinon, la mise à l'abri dans un bâtiment protège mieux qu'un départ en voiture à travers le nuage."),
  ("Un linge mouillé protège-t-il d'un gaz toxique ?", "C'est un geste d'appoint : en cas de picotements ou de gêne respiratoire, respirez à travers un linge humide en restant à l'abri."),
  ("Comment savoir s'il y a un site Seveso près de chez moi ?", "Saisissez votre adresse sur georisques.gouv.fr. Votre mairie peut aussi vous remettre la brochure d'information des riverains et le DICRIM."),
 ],
 related=["confinement-que-faire", "signal-alerte-sirene", "fr-alert-que-faire", "accident-nucleaire-iode", "plan-familial-mise-en-surete", "radio-a-piles-kit-urgence"],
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
