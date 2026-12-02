# -*- coding: utf-8 -*-
"""newpages_v33 : guide « Sac d'urgence de la Croix-Rouge (Catakit) : contenu, avis et ce qu'il faut ajouter » (2 décembre 2026).
Faits : liste du contenu publiée par la Croix-Rouge française (reprise par Journal du Geek, 27/07/2026), lancement du
16/04/2026, prix 79,90 € / 149,90 € ; observations d'un test vidéo public du sac (déballage complet) ; conseils pratiques
sur l'eau et le sac d'évacuation vérifiés contre le guide « Tous responsables » et nos pages Eau / Trousse.
Neutre : aucune marque hors Croix-Rouge, aucun lien d'affiliation, aucune source américaine.
Écrit la page seulement si elle n'existe pas (redesign.py la transforme ensuite).
Usage : python3 newpages_v33.py /chemin/du/site [--force]"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newpages_v20 as base

base.DATE, base.DATE_FR = "2026-12-02", "2 décembre 2026"
base.PAGES.clear()
P = dict(
 slug="sac-urgence-croix-rouge-catakit", emoji="🎒",
 title="Sac d'urgence Croix-Rouge (Catakit) : contenu et avis",
 desc="Le Catakit de la Croix-Rouge en détail : contenu complet, prix, points forts, ce qui manque (eau, nourriture, papiers) et comment le compléter pour tenir 72 h.",
 h1="Sac d'urgence de la Croix-Rouge (Catakit) : contenu, avis et ce qu'il faut ajouter",
 lead="Le Catakit est le sac d'urgence prêt à l'emploi vendu par la Croix-Rouge française depuis avril 2026. Il couvre bien les secours, la signalisation et la protection, mais il ne contient ni eau à boire ni nourriture, ni vos papiers : voici son contenu complet et la liste de ce qu'il faut ajouter pour tenir 72 heures.",
 source="Croix-Rouge française (liste du contenu du Catakit), test public du sac, guide « Tous responsables » (SGDSN)",
 nav_label="Sac Croix-Rouge",
 sections=[
  ("catakit", "Qu'est-ce que le Catakit de la Croix-Rouge ?", """
<p>Le <strong>Catakit</strong> est un sac à dos d'urgence lancé par la Croix-Rouge française le 16 avril 2026. Il répond aux <strong>cinq besoins vitaux</strong> qu'elle a définis : s'hydrater, se nourrir, se soigner, se protéger et se signaler.</p>
<table class="tbl"><thead><tr><th>Version</th><th>Prix</th><th>Différence</th></tr></thead><tbody>
<tr><td><strong>Solo</strong></td><td>79,90 €</td><td>un sac de 26 litres pour une personne</td></tr>
<tr><td><strong>Famille</strong></td><td>149,90 €</td><td>le même principe, avec les accessoires doublés</td></tr>
</tbody></table>
<p>C'est un <strong>sac d'évacuation</strong> : il sert à partir vite de chez soi. Il ne remplace pas la <a href="kit-de-survie-72h.html">réserve du kit 72 h à la maison</a> (eau, nourriture, éclairage), qui reste la priorité du guide officiel « Tous responsables ».</p>"""),
  ("contenu", "Le contenu complet du sac", """
<h3>Se protéger et s'abriter</h3>
<ul class="check">
<li>1 sac de survie de 26 litres, réfléchissant, avec plusieurs poches et un filet intérieur.</li>
<li>1 sac de couchage de survie en Mylar (plus épais et plus chaud qu'une couverture de survie classique).</li>
<li>1 masque de protection FFP2, qui filtre les particules (fumées, poussières) mais <strong>pas les gaz</strong> : face à un nuage toxique, on se met à l'abri et on calfeutre.</li>
<li>1 rouleau de ruban adhésif (48 mm × 6 m), pour calfeutrer portes et fenêtres pendant une <a href="confinement-que-faire.html">mise à l'abri</a>.</li>
<li>2 paires de gants de protection (nitrile, dessus en nylon).</li>
<li>1 corde de 5 mètres et 2 mousquetons, pour tendre une bâche ou attacher du matériel.</li>
<li>1 couteau multifonction (lame, ciseaux, tournevis, pince à épiler).</li>
<li>20 allumettes dans une boîte étanche et 1 bougie qui dure environ 40 heures.</li>
</ul>
<h3>S'hydrater</h3>
<ul class="check">
<li>1 récipient à eau pliable de 3 litres.</li>
<li>10 pastilles de purification de l'eau (une pastille traite en général 1 litre : lisez la notice).</li>
</ul>
<h3>Se signaler et s'informer</h3>
<ul class="check">
<li>1 lampe torche multifonction : radio, alarme sonore, recharge par USB.</li>
<li>2 bâtons lumineux de 15 cm : visibles de très loin la nuit pendant plusieurs heures, mais ils n'éclairent presque pas.</li>
<li>1 sifflet en métal, qui porte bien plus loin que la voix.</li>
<li>1 panneau « SOS » à montrer aux secours.</li>
</ul>
<h3>Se soigner : la trousse de secours</h3>
<ul class="check">
<li>20 pansements en tissu dans un distributeur (8 grands, 12 moyens).</li>
<li>2 compresses de gaze stériles (5 × 5 cm) et 1 pansement compressif (12,7 × 22,8 cm) pour une plaie qui saigne beaucoup.</li>
<li>1 bande auto-adhésive (2,5 cm × 4,5 m).</li>
<li>1 garrot tourniquet : il ne s'improvise pas, entraînez-vous avec la notice ou une formation aux premiers secours.</li>
<li>1 paire de ciseaux coupe-vêtements, 1 paire de gants en nitrile, 5 lingettes stériles sans alcool.</li>
<li>5 unidoses de sérum physiologique (15 ml) pour rincer un œil ou une plaie.</li>
<li>1 sac jaune pour les déchets de soins.</li>
</ul>
<p>Un petit guide papier rappelle les numéros d'urgence et les gestes à connaître, dont la conduite à tenir face à un nuage toxique.</p>"""),
  ("avis", "Points forts et limites", """
<table class="tbl"><thead><tr><th>Points forts</th><th>Limites</th></tr></thead><tbody>
<tr><td>Léger, prêt à partir, accessoires de bonne qualité</td><td><strong>Aucune eau à boire ni nourriture</strong> : à ajouter vous-même</td></tr>
<tr><td>Trousse de secours sérieuse (pansement compressif, garrot, sérum)</td><td>Seulement 2 petites compresses : prévoyez-en davantage</td></tr>
<tr><td>Signalisation efficace : sifflet, bâtons lumineux, panneau SOS</td><td>Pas de lampe frontale, pas de batterie pour le téléphone</td></tr>
<tr><td>Lampe avec radio pour suivre les consignes sans réseau</td><td>Ni papiers, ni argent liquide, ni vêtements chauds, ni hygiène</td></tr>
<tr><td>Sac de couchage de survie plus chaud qu'une couverture</td><td>Le garrot demande une formation pour servir</td></tr>
</tbody></table>
<p>À composer soi-même, un sac équivalent coûte à peu près le même prix : l'intérêt du Catakit est surtout d'avoir tout, tout de suite, dans un seul sac. Dans les deux cas, ce qui compte est ce que vous ajoutez.</p>"""),
  ("ajouter", "Ce qu'il faut ajouter pour tenir 72 heures", """
<ul class="check">
<li><strong>De l'eau</strong> : 1,5 à 2 litres par personne dans le sac, en bouteilles (elles servent de gourde), plus quelques pastilles de réserve.</li>
<li><strong>De quoi manger sans cuisson</strong> : barres ou biscuits énergétiques à longue conservation, fruits secs, compotes en gourde (<a href="aliments-sans-cuisson-kit-urgence.html">la liste</a>).</li>
<li><strong>Vos médicaments</strong> et la copie des ordonnances, des lunettes de rechange.</li>
<li><strong>Les copies de vos papiers</strong> dans une pochette étanche, et un peu d'<a href="argent-liquide-kit-urgence.html">argent liquide</a> en petites coupures.</li>
<li><strong>Une batterie externe chargée</strong> et son câble, une <a href="lampe-frontale-lanterne-kit-urgence.html">lampe frontale</a> et des <a href="piles-kit-urgence.html">piles</a>.</li>
<li><strong>Des vêtements chauds</strong> : bonnet, chaussettes, gants, un poncho de pluie.</li>
<li><strong>L'hygiène</strong> : papier toilette ou mouchoirs, lingettes, savon, brosse à dents, protections périodiques, sacs poubelle.</li>
<li><strong>Un briquet</strong>, plus simple que les allumettes par temps humide.</li>
<li><strong>Des chaussures fermées et confortables</strong>, une paire de chaussettes de rechange.</li>
<li><strong>Une bâche légère</strong> : la corde et les mousquetons du sac servent surtout à la tendre pour s'abriter.</li>
<li>Un ouvre-boîtes si vous emportez des conserves, un chapeau et de la crème solaire l'été, un anti-moustiques.</li>
<li>Pour la trousse : un antiseptique, du paracétamol, des compresses et des pansements en plus.</li>
<li>Le double des clés de la voiture, une carte papier de la région.</li>
<li>Les besoins propres à votre foyer : <a href="kit-urgence-bebe.html">bébé</a>, <a href="kit-urgence-animaux.html">animal</a>, <a href="kit-urgence-handicap.html">handicap ou appareil médical</a>.</li>
<li>Un carnet, un stylo, la liste des numéros importants sur papier, un jeu de cartes pour les enfants.</li>
</ul>"""),
  ("leger", "Un sac d'évacuation doit rester léger", """
<p>Un sac d'évacuation sert à partir vite et parfois à marcher longtemps. Le sac de 26 litres du Catakit suffit pour son contenu ; avec l'eau, la nourriture et les vêtements ajoutés, un sac de 30 à 40 litres est plus confortable. Dans tous les cas, ne dépassez pas une dizaine de kilos et testez le sac en le portant une heure.</p>
<ul class="check">
<li><strong>Ne confondez pas les deux réserves.</strong> Les 6 litres d'eau par personne du guide officiel sont pour la réserve à la maison ; dans le sac, on emporte 1,5 à 2 litres et de quoi rendre l'eau potable.</li>
<li><strong>Pensez à deux.</strong> À plusieurs, on partage la lampe, le couteau et la trousse, et chacun porte moins.</li>
<li><strong>Privilégiez ce qui pèse peu</strong> : pastilles, couverture de survie, sifflet, bâtons lumineux.</li>
</ul>"""),
  ("eau", "L'eau : les erreurs à éviter", """
<ul class="check">
<li><strong>Eau trouble</strong> : filtrez-la d'abord à travers un filtre à café ou un tissu propre, puis ajoutez la pastille et respectez le temps d'attente de la notice (<a href="purifier-eau-pastilles-filtre.html">rendre l'eau potable</a>).</li>
<li><strong>Jamais d'eau stagnante</strong> (flaque, mare) sauf en tout dernier recours : un filtre retient les bactéries, pas forcément les toxines qu'elles ont produites.</li>
<li><strong>Un filtre portable (paille, gourde filtrante de randonnée) est fait pour de l'eau claire</strong>, et il doit être séché et entretenu après usage, sinon il devient un nid à bactéries.</li>
<li><strong>Une carafe ou une gourde « filtrante » anticalcaire ne rend pas l'eau potable.</strong></li>
<li><strong>Ne laissez pas une gourde d'eau non traitée au soleil</strong> : la chaleur fait proliférer les bactéries.</li>
<li><strong>Rationnez calmement</strong> : quand l'eau manque, la panique fait boire davantage. Une personne peut gérer la réserve du groupe.</li>
</ul>"""),
  ("chaleur", "Se signaler et garder la chaleur", """
<ul class="check">
<li><strong>Emportez deux ou trois couvertures de survie</strong> : une pour vous couvrir, une pour isoler du sol, une comme bâche ou pour réfléchir la lumière vers les secours (<a href="couverture-de-survie.html">mode d'emploi</a>).</li>
<li>Les mains, les pieds et la tête se refroidissent vite : un bonnet, des gants et des chaussettes sèches comptent autant qu'un manteau.</li>
<li>En hiver, rangez l'eau et les piles à l'abri du gel : une bouteille gelée peut éclater et une pile froide se décharge vite.</li>
<li>Les sachets chauffants se glissent dans les poches ou les gants, <strong>jamais directement contre la peau</strong> (risque de brûlure).</li>
<li>La nuit, un bâton lumineux agité fait repérer un groupe de très loin ; le jour, un miroir ou la couverture de survie renvoie un éclat visible d'un hélicoptère.</li>
<li>Une bougie ne chauffe pas une pièce et ne sert jamais à se chauffer dans un espace fermé avec un réchaud : risque d'incendie et de monoxyde de carbone.</li>
</ul>"""),
  ("acheter", "Faut-il l'acheter ou le faire soi-même ?", """
<p>Les deux se valent si le contenu est bon. Le Catakit convient à ceux qui veulent un sac complet en une fois ; le faire soi-même permet d'étaler la dépense et d'adapter chaque objet à votre foyer (<a href="kit-de-survie-72h-pas-cher.html">un kit pas cher, étape par étape</a>).</p>
<p>Le Catakit se commande sur le site de la Croix-Rouge française. Dans tous les cas : vérifiez le contenu deux fois par an (dates des pastilles, des médicaments et du matériel stérile, piles), notez la date du prochain contrôle sur une étiquette, rangez le sac près de la sortie, convenez avec vos proches d'un <a href="plan-familial-mise-en-surete.html">point de rendez-vous</a>, et apprenez les gestes qui sauvent. La Croix-Rouge propose une initiation gratuite de 2 heures, « Gestes qui sauvent ».</p>"""),
 ],
 faq=[
  ("Que contient le sac d'urgence de la Croix-Rouge ?", "Le Catakit contient un sac de 26 litres, un sac de couchage de survie, une lampe multifonction avec radio, une bougie de 40 heures, un couteau multifonction, un récipient à eau de 3 litres, 10 pastilles de purification, un sifflet, deux bâtons lumineux, un panneau SOS, un masque FFP2, du ruban adhésif, une corde, des allumettes et une trousse de secours avec pansement compressif, garrot et sérum physiologique."),
  ("Combien coûte le Catakit de la Croix-Rouge ?", "79,90 € pour la version solo et 149,90 € pour la version famille, vendues sur le site de la Croix-Rouge française depuis avril 2026."),
  ("Que manque-t-il dans le Catakit ?", "L'eau à boire, la nourriture, vos médicaments, la copie de vos papiers, de l'argent liquide, une batterie pour le téléphone, une lampe frontale, des vêtements chauds et de quoi faire sa toilette. Il faut les ajouter pour tenir 72 heures."),
  ("Le masque FFP2 du Catakit protège-t-il d'un nuage toxique ?", "Non. Un masque FFP2 filtre les particules, comme les fumées ou les poussières, mais pas les gaz. Face à un nuage toxique, la consigne est de se mettre à l'abri dans un bâtiment, de fermer portes et fenêtres, de couper la ventilation et de calfeutrer les ouvertures avec du ruban adhésif."),
  ("Le Catakit suffit-il pour 72 heures ?", "Non, pas tel quel : c'est un sac d'évacuation sans eau ni nourriture. Il faut le compléter, et garder à la maison la réserve du kit 72 h recommandée par le guide « Tous responsables » (6 litres d'eau par personne, aliments sans cuisson, lampe, radio)."),
  ("Combien d'eau mettre dans un sac d'évacuation ?", "1,5 à 2 litres par personne en bouteilles, plus des pastilles de purification. Les 6 litres par personne du guide officiel concernent la réserve à la maison : un sac contenant toute cette eau serait trop lourd pour évacuer à pied."),
  ("Combien doit peser un sac d'évacuation ?", "Le moins possible : une dizaine de kilos au maximum pour un adulte, dans un sac de 30 à 40 litres. Testez-le en le portant une heure."),
 ],
 related=["sac-de-secours", "kit-de-survie-72h", "kit-de-survie-72h-pas-cher", "trousse-de-secours-kit-urgence", "purifier-eau-pastilles-filtre", "couverture-de-survie"],
)
base.PAGES.append(P)

if __name__ == "__main__":
    SITE = base.SITE
    lw = len(re.sub(r"<[^>]+>", "", P["lead"]).split())
    print(P["slug"], "title", len(P["title"]), "desc", len(P["desc"]), "lead", lw, "mots")
    f = os.path.join(SITE, P["slug"] + ".html")
    if os.path.exists(f) and "--force" not in sys.argv:
        print("  existe déjà, non réécrite")
    else:
        open(f, "w", encoding="utf-8").write(base.build(P))
        print("  écrite")
