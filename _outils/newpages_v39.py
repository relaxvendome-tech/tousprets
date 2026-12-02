# -*- coding: utf-8 -*-
"""newpages_v39 : guide « Monoxyde de carbone : symptômes, dangers et détecteur CO » (2 décembre 2026).
Rubrique S'équiper intelligemment › Sécurité incendie et monoxyde de carbone. Page pilier CO : complète
groupe-electrogene-securite (CO et groupe) et detecteur-de-fumee (#monoxyde).
Faits relus par Gemini et DeepSeek (fichiers tp_2026-12-02_co_*.json) : Santé publique France, ministère de la Santé,
service-public.fr, INRS (fiche toxicologique 47), norme NF EN 50291. Neutre : aucune marque, aucune source américaine.
Ajoute aussi « Détecteur de fumée » et « Détecteur de monoxyde de carbone » à la liste Équipement de l'appli.
Usage : python3 newpages_v39.py /chemin/du/site [--force]"""
import os, sys, re, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newpages_v20 as base

base.DATE, base.DATE_FR = "2026-12-02", "2 décembre 2026"
base.PAGES.clear()
P = dict(
 slug="monoxyde-de-carbone-detecteur", emoji="⚠️",
 title="Monoxyde de carbone : symptômes, dangers et détecteur CO",
 desc="Gaz invisible et inodore, le monoxyde de carbone tue une centaine de personnes par an en France. Symptômes, bons gestes et où placer un détecteur CO.",
 h1="Monoxyde de carbone : reconnaître le danger et s’équiper d’un détecteur",
 lead="Le monoxyde de carbone (CO) ne se voit pas, ne se sent pas et n’irrite pas : on peut s’intoxiquer en dormant sans jamais s’en rendre compte. Chaque hiver, et à chaque grande coupure d’électricité, les intoxications augmentent. Un détecteur de monoxyde de carbone coûte 20 à 40 € : c’est le moyen le plus sûr d’être alerté à temps.",
 source="Santé publique France, ministère de la Santé, service-public.fr, INRS (fiche toxicologique n° 47), norme NF EN 50291, guide « Tous responsables » (SGDSN)",
 nav_label="Monoxyde de carbone",
 sections=[
  ("danger", "Un gaz invisible qui tue chaque année", """
<ul class="check">
<li><strong>Plus de 1 000 épisodes d’intoxication accidentelle</strong> sont signalés chaque année en France, touchant environ 3 000 personnes, et le CO cause <strong>une centaine de décès</strong> par an (Santé publique France).</li>
<li>Les intoxications sont les plus nombreuses <strong>d’octobre à mars</strong>, pendant la saison de chauffage, et lors des <a href="coupure-electricite-que-faire.html">coupures d’électricité</a> : groupe électrogène mal placé, chauffage d’appoint, barbecue rentré à l’intérieur.</li>
<li>Le CO vient de toute <strong>combustion incomplète</strong> : gaz, bois, charbon, fioul, essence, pétrole, éthanol.</li>
<li>Respiré, il prend la place de l’oxygène dans le sang : il se fixe sur l’hémoglobine <strong>200 à 250 fois plus</strong> que l’oxygène (INRS). Les organes, cerveau et cœur en premier, manquent alors d’oxygène.</li>
<li>Sa densité est proche de celle de l’air : il ne monte pas et ne descend pas, il <strong>se répand dans toute la pièce</strong>, puis dans le logement.</li>
</ul>"""),
  ("detecteur", "Pourquoi un détecteur de monoxyde de carbone est indispensable", """
<p class="warn"><strong>Vos sens ne vous préviendront pas.</strong> Le CO n’a ni odeur, ni couleur, ni goût. Les premiers symptômes ressemblent à une grippe ou à une indigestion, et le CO endort : la nuit, on ne se réveille pas. Seul un détecteur sonne avant qu’il ne soit trop tard.</p>
<ul class="check">
<li><strong>Pas obligatoire, mais fortement recommandé</strong> : en France, seul le détecteur de fumée est obligatoire dans les logements (depuis 2015). Le détecteur de CO reste volontaire, mais il est vivement conseillé dès que le logement compte un appareil à combustion : chaudière gaz ou fioul, chauffe-eau gaz, poêle, cheminée, insert, cuisinière à gaz, chauffage d’appoint, garage attenant.</li>
<li><strong>Un détecteur de fumée ne détecte pas le CO.</strong> Il faut un détecteur de CO distinct, ou un détecteur combiné fumée et CO conforme aux deux normes (NF EN 14604 pour la fumée, NF EN 50291 pour le CO). Voir aussi notre guide <a href="detecteur-de-fumee.html">détecteur de fumée</a>.</li>
<li><strong>Il alerte avant les symptômes graves</strong> : la norme NF EN 50291 impose une alarme à 50 ppm de CO en 60 à 90 minutes, à 100 ppm en 10 à 40 minutes et à 300 ppm en moins de 3 minutes.</li>
<li><strong>Il est utile même avec une chaudière entretenue</strong> : un conduit peut se boucher (nid, gravats, vent), une aération peut être obstruée, un appareil tomber en panne entre deux visites.</li>
<li><strong>Il devient vital pendant une crise</strong> : lors d’une longue coupure de courant ou d’une vague de froid, on se chauffe et on s’éclaire autrement. C’est précisément là que les intoxications se multiplient.</li>
</ul>"""),
  ("choisir", "Choisir et installer son détecteur CO", """
<ul class="check">
<li><strong>Norme NF EN 50291 et marquage CE</strong> obligatoires sur l’appareil ; la marque NF est un gage de qualité supplémentaire, facultatif. Préférez un modèle avec <strong>pile scellée longue durée</strong> (7 à 10 ans), qu’on ne peut pas retirer par erreur.</li>
<li><strong>Où le placer</strong> : dans chaque pièce où se trouve un appareil à combustion, <strong>entre 1 et 3 mètres de l’appareil</strong>, et un autre près des chambres. Fixez-le à hauteur de respiration (environ 1,5 m) ou au plafond, selon la notice du fabricant.</li>
<li><strong>Où ne pas le placer</strong> : juste au-dessus d’une plaque de cuisson ou d’un évier, près d’une fenêtre, d’une bouche de VMC ou d’une hotte (courants d’air), dans une salle de bains (humidité), derrière un meuble ou un rideau.</li>
<li><strong>L’entretenir</strong> : appuyez sur le bouton de test <strong>une fois par mois</strong>, dépoussiérez-le, remplacez la pile si besoin. Changez l’appareil à la date indiquée dessus, en général <strong>tous les 7 à 10 ans</strong> : le capteur s’use.</li>
<li><strong>Prix indicatif</strong> : 20 à 40 € pour un détecteur autonome, un peu plus pour un modèle combiné fumée et CO ou avec affichage du taux.</li>
</ul>
<p>Un détecteur ne remplace ni l’entretien des appareils, ni l’aération du logement : c’est le dernier filet de sécurité.</p>"""),
  ("alarme", "Le détecteur sonne ou vous avez des symptômes : que faire ?", """
<ol class="steps">
<li><strong>Aérez immédiatement</strong> : ouvrez portes et fenêtres en grand.</li>
<li><strong>Arrêtez les appareils à combustion</strong> si vous le pouvez (chaudière, poêle, chauffage d’appoint, groupe électrogène).</li>
<li><strong>Sortez du logement</strong> avec tout le monde, animaux compris.</li>
<li><strong>Appelez les secours</strong> une fois dehors : <strong>15</strong> (Samu), <strong>18</strong> (pompiers) ou <strong>112</strong>. Le <strong>114</strong>, par SMS, est réservé aux personnes sourdes, malentendantes ou ne pouvant pas parler.</li>
<li><strong>Ne rentrez pas</strong> avant l’avis des secours ou d’un professionnel qualifié, et pas avant que l’appareil en cause ait été vérifié et réparé.</li>
</ol>
<p class="warn">Appelez même si personne ne se sent mal, et même si les symptômes disparaissent dehors. L’intoxication se traite par oxygène, parfois en caisson hyperbare, et des séquelles (mémoire, attention, maux de tête) peuvent apparaître des semaines après une intoxication qui semblait légère : un avis médical est indispensable. Le centre antipoison de votre région peut aussi vous conseiller.</p>"""),
  ("symptomes", "Reconnaître une intoxication au monoxyde de carbone", """
<ul class="check">
<li><strong>Premiers signes</strong> : maux de tête, fatigue inhabituelle, nausées, vomissements, vertiges.</li>
<li><strong>Indices qui doivent alerter</strong> : <strong>plusieurs personnes</strong> (ou l’animal de compagnie) ont les mêmes symptômes dans le même logement ; les symptômes <strong>s’améliorent quand on sort</strong> et reviennent à la maison ; ils apparaissent quand le chauffage fonctionne.</li>
<li><strong>Intoxication grave</strong> : confusion, troubles de la vue, faiblesse des jambes, perte de connaissance, coma, puis décès.</li>
<li><strong>Personnes plus vulnérables</strong> : femmes enceintes (le CO atteint le fœtus), nourrissons et jeunes enfants, personnes âgées, personnes souffrant de maladies du cœur ou des poumons.</li>
</ul>"""),
  ("sources", "D’où vient le monoxyde de carbone dans un logement ?", """
<table class="tbl"><thead><tr><th>Source</th><th>Le risque</th><th>Le bon réflexe</th></tr></thead><tbody>
<tr><td>Chaudière, chauffe-eau</td><td>mauvais réglage, conduit bouché</td><td>entretien chaque année par un professionnel</td></tr>
<tr><td>Poêle, cheminée, insert</td><td>conduit encrassé, tirage insuffisant</td><td>ramonage 1 à 2 fois par an selon le règlement de votre département</td></tr>
<tr><td>Chauffage d’appoint (pétrole, gaz)</td><td>utilisé en continu dans une pièce fermée</td><td>quelques heures au maximum, pièce aérée, jamais la nuit</td></tr>
<tr><td>Groupe électrogène</td><td>gaz d’échappement dans le logement</td><td>uniquement dehors, loin des ouvertures : <a href="groupe-electrogene-securite.html">règles de sécurité</a></td></tr>
<tr><td>Barbecue, brasero, réchaud de camping</td><td>beaucoup de CO, même dans une pièce aérée</td><td>jamais à l’intérieur, ni dans un garage, une véranda ou une tente</td></tr>
<tr><td>Four ou cuisinière à gaz</td><td>utilisé pour se chauffer</td><td>ne jamais s’en servir comme chauffage</td></tr>
<tr><td>Voiture dans un garage</td><td>moteur qui tourne</td><td>ne jamais laisser tourner le moteur dans un garage, même porte ouverte</td></tr>
</tbody></table>"""),
  ("prevention", "Prévenir l’intoxication : les gestes qui protègent", """
<ul class="check">
<li><strong>Faites entretenir chaque année</strong> votre chaudière (gaz, fioul, bois, de 4 à 400 kW) par un professionnel qualifié : c’est obligatoire, et la visite comprend une mesure du CO. Gardez l’attestation.</li>
<li><strong>Faites ramoner</strong> les conduits de fumée selon le règlement sanitaire de votre département, souvent une à deux fois par an.</li>
<li><strong>Aérez votre logement au moins 10 minutes par jour</strong>, même en hiver.</li>
<li><strong>Ne bouchez jamais</strong> les grilles d’aération, les entrées d’air des fenêtres ni les bouches de ventilation, même par grand froid.</li>
<li>Ne faites jamais fonctionner un chauffage d’appoint à combustion en continu, ni dans une chambre la nuit.</li>
<li>En location, l’entretien de la chaudière individuelle revient en principe au locataire, sauf clause contraire du bail ; les chaudières collectives relèvent du propriétaire ou de la copropriété.</li>
</ul>"""),
  ("crise", "Pendant une coupure de courant ou une vague de froid", """
<ul class="check">
<li><strong>Vérifiez votre détecteur CO</strong> dès qu’une tempête, une vigilance froid ou une coupure est annoncée, comme on vérifie sa <a href="lampe-frontale-lanterne-kit-urgence.html">lampe</a> et sa <a href="radio-a-piles-kit-urgence.html">radio</a>.</li>
<li><strong>Groupe électrogène uniquement dehors</strong>, loin des portes, fenêtres et bouches d’aération, jamais dans un garage ou une cave.</li>
<li>Pour avoir chaud, préférez les couches de vêtements, les <a href="couverture-de-survie.html">couvertures</a> et une seule pièce fermée et habitée, plutôt qu’un appareil à combustion de fortune.</li>
<li>Pour cuisiner, choisissez des <a href="aliments-sans-cuisson-kit-urgence.html">aliments sans cuisson</a> ; un réchaud ne s’utilise que dehors.</li>
<li>Après une <a href="inondation-que-faire.html">inondation</a>, faites vérifier la chaudière avant de la remettre en marche.</li>
</ul>"""),
  ("vehicules", "En camping-car, caravane, bateau ou voiture", """
<ul class="check">
<li>Les espaces sont petits et les chauffages souvent à gaz : un <strong>détecteur CO adapté aux véhicules de loisirs</strong> est fortement recommandé.</li>
<li>Ne dormez jamais avec un chauffage d’appoint à combustion ou un réchaud allumé dans une tente, une caravane ou une cabine.</li>
<li>Voiture bloquée dans la neige : si le moteur tourne pour chauffer, <strong>dégagez le pot d’échappement</strong> et entrouvrez une vitre. Voir notre <a href="kit-urgence-voiture.html">kit urgence voiture</a>.</li>
</ul>"""),
 ],
 faq=[
  ("Le détecteur de monoxyde de carbone est-il obligatoire en France ?", "Non. Dans les logements, seul le détecteur de fumée est obligatoire depuis 2015. Le détecteur de monoxyde de carbone est volontaire, mais fortement recommandé dès qu’il y a une chaudière, un chauffe-eau gaz, un poêle, une cheminée, un chauffage d’appoint ou un garage attenant."),
  ("Un détecteur de fumée détecte-t-il le monoxyde de carbone ?", "Non. Le détecteur de fumée (norme NF EN 14604) réagit aux fumées d’incendie, pas au CO. Il faut un détecteur de CO conforme à la norme NF EN 50291, ou un détecteur combiné qui respecte les deux normes."),
  ("Où placer un détecteur de monoxyde de carbone ?", "Dans chaque pièce où fonctionne un appareil à combustion, entre 1 et 3 mètres de l’appareil, à hauteur de respiration (environ 1,5 m) ou au plafond selon la notice, et un autre près des chambres. Évitez les courants d’air (fenêtre, VMC, hotte), l’humidité et le dessus des plaques de cuisson."),
  ("Que faire si le détecteur de monoxyde de carbone sonne ?", "Ouvrez portes et fenêtres, arrêtez les appareils à combustion si possible, sortez du logement avec tout le monde, puis appelez le 15, le 18 ou le 112 (le 114 par SMS pour les personnes sourdes ou malentendantes). Ne rentrez qu’après l’avis des secours ou d’un professionnel."),
  ("Quels sont les symptômes d’une intoxication au monoxyde de carbone ?", "Maux de tête, fatigue, nausées et vertiges, souvent chez plusieurs personnes du même logement et qui s’améliorent quand on sort. Dans les cas graves : confusion, perte de connaissance, coma et décès."),
  ("Quelle est la durée de vie d’un détecteur de monoxyde de carbone ?", "En général 7 à 10 ans : le capteur s’use. La date de remplacement est indiquée sur l’appareil. Testez-le chaque mois avec le bouton de test."),
  ("Le monoxyde de carbone est-il plus lourd ou plus léger que l’air ?", "Sa densité est très proche de celle de l’air : il se mélange à l’air de la pièce et se répand dans tout le logement. C’est pourquoi le détecteur se place à hauteur de respiration ou au plafond, selon la notice."),
  ("Peut-on utiliser un chauffage d’appoint au pétrole toute la nuit ?", "Non. Un chauffage d’appoint à combustion ne doit fonctionner que quelques heures, dans une pièce aérée, jamais en continu ni dans une chambre pendant le sommeil."),
 ],
 related=["detecteur-de-fumee", "groupe-electrogene-securite", "coupure-electricite-que-faire", "vague-de-froid-que-faire", "couverture-de-survie", "kit-urgence-voiture"],
)
base.PAGES.append(P)

NEW_GEAR = [
    "  {name:'Détecteur de fumée (obligatoire, pile vérifiée)', unit:'unités', target:1},",
    "  {name:'Détecteur de monoxyde de carbone (si chaudière, poêle ou chauffage d’appoint)', unit:'unités', target:1}",
]


def patch_app(site):
    app, idx = os.path.join(site, "app-v19.json"), os.path.join(site, "index.html")
    raw = open(app, encoding="utf-8").read()
    d = json.loads(raw)
    t = d["js"][0]["t"]
    if "Détecteur de monoxyde de carbone (si" not in t:
        a = t.index("const GEAR_ITEMS = [")
        b = t.index("];", a)
        t = t[:a] + t[a:b].rstrip() + ",\n" + "\n".join(NEW_GEAR) + "\n" + t[b:]
        d["js"][0]["t"] = t
    payload = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
    if payload != raw:
        open(app, "w", encoding="utf-8").write(payload)
    h = hashlib.md5(payload.encode("utf-8")).hexdigest()[:10]
    s = open(idx, encoding="utf-8").read()
    s2 = re.sub(r"app-v19\.json\?v=[0-9a-f]{10}", "app-v19.json?v=" + h, s)
    if s2 != s:
        open(idx, "w", encoding="utf-8").write(s2)


LIEN = ('<p class="warn" data-v39="co"><strong>Pensez au détecteur de monoxyde de carbone</strong> : 20 à 40 €, il sonne avant les symptômes graves. '
        '<a href="monoxyde-de-carbone-detecteur.html">Symptômes, bons gestes et où placer un détecteur CO</a>.</p>')


def liens(site):
    """Encadré de renvoi vers la page CO, dans la section #monoxyde des pages qui en ont une (idempotent)."""
    n = 0
    for fn, sid in (("detecteur-de-fumee.html", "monoxyde"), ("groupe-electrogene-securite.html", "symptomes-co"),
                    ("coupure-electricite-que-faire.html", "dangers")):
        p = os.path.join(site, fn)
        h = open(p, encoding="utf-8").read()
        if 'data-v39="co"' in h:
            continue
        i = h.find('id="%s"' % sid)
        j = h.find("</section>", i)
        if i < 0 or j < 0:
            continue
        h = h[:j] + LIEN + h[j:]
        open(p, "w", encoding="utf-8").write(h)
        n += 1
    return n


if __name__ == "__main__":
    SITE = base.SITE
    print(P["slug"], "title", len(P["title"]), "desc", len(P["desc"]))
    f = os.path.join(SITE, P["slug"] + ".html")
    if os.path.exists(f) and "--force" not in sys.argv:
        print("  existe déjà, non réécrite")
    else:
        open(f, "w", encoding="utf-8").write(base.build(P))
        print("  écrite")
    if "--app" in sys.argv:
        patch_app(SITE)
        print("  appli : détecteurs ajoutés")
    if "--liens" in sys.argv:
        print("  liens CO :", liens(SITE))
