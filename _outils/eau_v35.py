#!/usr/bin/env python3
"""eau_v35.py — filtre à eau portable (toujours avec de l'eau claire) et filtres à gravitation. Idempotent.

Usage : python3 eau_v35.py /chemin/du/site   (lancé en fin de chaîne par redesign.py)
1. purifier-eau-pastilles-filtre.html : deux sections après « Les filtres », entrées de sommaire et 2 FAQ (HTML + JSON-LD).
2. s-equiper-kit-urgence.html : texte de la carte « Purifier l'eau » mentionne filtres portables et à gravitation.
3. Appli (app-v19.json) : « Filtre à eau (eau claire uniquement) » dans Équipement ; recalcule l'empreinte du chargeur.
"""
import hashlib, json, os, re, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "."
PAGE = os.path.join(SITE, "purifier-eau-pastilles-filtre.html")
HUB = os.path.join(SITE, "s-equiper-kit-urgence.html")
APP = os.path.join(SITE, "app-v19.json")
IDX = os.path.join(SITE, "index.html")
NB = " "

SECTIONS = f"""<!--v35-eau--><section id="tissu" aria-labelledby="tissu-t"><h2 id="tissu-t">Avant tout : passer l’eau dans un simple tissu</h2>
<p>Avant de faire bouillir l’eau, d’y mettre une pastille ou de la passer dans un filtre, <strong>commencez toujours par la verser à travers un simple tissu propre</strong>. C’est gratuit, ça prend une minute, et ça change tout.</p>
<ul class="check">
<li><strong>Ce que le tissu enlève</strong>{NB}: le sable, la terre, les feuilles, les brindilles, les insectes et une bonne partie des particules qui rendent l’eau trouble et sale.</li>
<li><strong>Quel tissu</strong>{NB}: un torchon, un tee-shirt en coton, un mouchoir en tissu ou un filtre à café, plié en deux ou quatre épaisseurs. Plus il y a d’épaisseurs, mieux il retient.</li>
<li><strong>Comment faire</strong>{NB}: laissez d’abord l’eau reposer quelques minutes pour que la terre tombe au fond, puis versez doucement le dessus à travers le tissu tendu sur un récipient propre, avec un élastique ou une ficelle.</li>
<li><strong>Pourquoi c’est utile</strong>{NB}: une eau plus claire se désinfecte mieux (les pastilles et l’ébullition agissent moins bien dans une eau trouble) et elle ne bouche pas les filtres.</li>
<li><strong>Après usage</strong>{NB}: rincez le tissu, faites-le sécher et gardez-le uniquement pour cet usage.</li>
</ul>
<p class="warn"><strong>Attention</strong>{NB}: le tissu nettoie l’eau, il ne la rend <strong>pas potable</strong>. Il ne retient ni les microbes, ni les virus, ni les produits chimiques. Il faut toujours la faire bouillir, la traiter avec une pastille ou la passer dans un filtre ensuite.</p>
</section>
<section id="filtre-portable" aria-labelledby="filtre-portable-t"><h2 id="filtre-portable-t">Le filtre à eau portable : toujours avec de l’eau claire</h2>
<p>Paille, gourde ou petite pompe filtrante : ces filtres de randonnée contiennent une membrane très fine (environ 0,1 à 0,2{NB}micron) qui retient les bactéries et les parasites. Ils sont légers et ne demandent ni électricité ni produit. Mais ils ont une règle absolue{NB}: <strong>ils ne s’utilisent qu’avec de l’eau claire</strong>.</p>
<ul class="check">
<li><strong>Eau claire uniquement</strong>{NB}: une eau trouble ou boueuse bouche le filtre en quelques litres. Laissez-la d’abord reposer pour que la terre tombe au fond, puis versez le dessus à travers un filtre à café, un essuie-tout ou un linge propre, et seulement ensuite passez-la dans le filtre.</li>
<li><strong>Jamais d’eau stagnante ou polluée</strong>{NB}: ni mare, ni flaque, ni eau de crue après une inondation, ni eau proche d’une usine ou de champs traités. Le filtre ne retient pas les polluants chimiques ni les toxines produites par les bactéries.</li>
<li><strong>Il ne retient pas les virus</strong>{NB}: si l’eau peut être souillée par des eaux usées, faites-la aussi bouillir ou ajoutez une pastille après filtration.</li>
<li><strong>Séchez-le et entretenez-le</strong>{NB}: rincez-le à contre-courant comme l’indique la notice, puis laissez-le sécher. Un filtre rangé humide devient un nid à bactéries.</li>
<li><strong>Ne le laissez jamais geler</strong>{NB}: le gel abîme la membrane sans que cela se voie, et le filtre ne protège plus. Un filtre qui a gelé se remplace.</li>
<li><strong>Ne mélangez jamais les côtés</strong>{NB}: l’eau brute ne doit pas toucher l’embout ou le récipient d’eau filtrée.</li>
<li>Notez sa durée de vie (en litres) et remplacez-le à temps.</li>
</ul>
<p>Attention{NB}: une carafe ou une gourde «{NB}filtrante{NB}» vendue contre le calcaire ou le chlore <strong>ne rend pas l’eau potable</strong>. Elle améliore seulement le goût d’une eau déjà potable.</p>
</section>
<section id="gravitation" aria-labelledby="gravitation-t"><h2 id="gravitation-t">Les filtres à gravitation : filtrer de grandes quantités sans effort</h2>
<p>Un filtre à gravitation ne demande ni pompe ni électricité{NB}: on verse l’eau dans un réservoir placé en hauteur et elle traverse le filtre toute seule, par son propre poids, jusqu’à un récipient placé en dessous. C’est la solution pour filtrer l’eau de toute la famille pendant une coupure.</p>
<table class="tbl"><thead><tr><th>Type</th><th>Comment il fonctionne</th><th>Pour qui</th></tr></thead><tbody>
<tr><td><strong>Poche à suspendre</strong></td><td>un sac souple de quelques litres, accroché à une branche ou une poignée de porte, relié par un tuyau à un filtre à membrane</td><td>sac d’évacuation, petit groupe : léger et rapide</td></tr>
<tr><td><strong>Fontaine à bougies</strong></td><td>deux réservoirs empilés{NB}; l’eau du haut traverse des bougies en céramique, souvent garnies de charbon actif, et s’écoule dans celui du bas, muni d’un robinet</td><td>la maison : plusieurs litres filtrés par heure, sans y penser</td></tr>
</tbody></table>
<ul class="check">
<li><strong>Toujours de l’eau claire</strong>, comme pour tous les filtres{NB}: une eau trouble colmate les bougies et la membrane. Laissez reposer et préfiltrez au linge.</li>
<li><strong>La céramique retient les bactéries et les parasites</strong>, et le charbon actif améliore le goût et réduit le chlore et certains produits chimiques. Ni l’une ni l’autre n’arrête sûrement les virus{NB}: en cas de doute, faites bouillir ou ajoutez une pastille après le filtre.</li>
<li><strong>C’est lent</strong>{NB}: souvent quelques litres par heure. Remplissez le réservoir du haut dès que vous en avez l’occasion.</li>
<li><strong>Entretien</strong>{NB}: nettoyez les bougies céramique à la brosse quand le débit baisse, gardez le réservoir du bas propre et fermé, et remplacez les bougies selon la durée indiquée.</li>
<li>Choisissez un modèle dont l’efficacité est prouvée par des essais en laboratoire indépendant, indiqués clairement par le fabricant.</li>
</ul>
<p><strong>Le bon ordre</strong>{NB}: laisser reposer, préfiltrer au linge, filtrer, puis désinfecter (ébullition ou pastille) si l’eau peut contenir des virus.</p>
</section><!--/v35-eau-->"""

CHLORE = f"""<!--v35-chlore--><section id="javel-chlore" aria-labelledby="javel-chlore-t"><h2 id="javel-chlore-t">Eau de Javel et chlore de piscine : les doses pour l’eau de boisson</h2>
<p>Sans pastilles, l’eau de Javel ordinaire ou certains produits de piscine permettent de désinfecter l’eau. C’est la méthode qu’utilisent l’Organisation mondiale de la santé (agence de l’ONU) et les organisations humanitaires dans les camps et les zones de catastrophe{NB}: on vise une petite quantité de chlore qui reste dans l’eau après 30{NB}minutes, preuve que les microbes ont été détruits.</p>
<h3>Trois conditions avant de doser</h3>
<ul class="check">
<li><strong>Une eau claire</strong>{NB}: laissez reposer et passez-la au tissu. Dans une eau trouble, le chlore est «{NB}consommé{NB}» par les saletés et agit mal. Si elle reste un peu trouble, doublez la dose.</li>
<li><strong>Un produit sans parfum, sans détergent, sans additif</strong>, et pas périmé (la Javel perd de sa force avec le temps et la chaleur).</li>
<li><strong>30{NB}minutes d’attente</strong> avant de boire, à l’abri, récipient fermé (60{NB}minutes si l’eau est très froide).</li>
</ul>
<h3>Les doses</h3>
<div class="cards"><div class="card"><h4><strong>Eau de Javel à 2,6{NB}%</strong> (bouteille «{NB}prête à l’emploi{NB}»)</h4><ul><li><strong>Préparation{NB}:</strong> directement</li><li><strong>Dose{NB}:</strong> <strong>2 gouttes par litre</strong>, soit 1{NB}ml pour 10{NB}litres (2{NB}ml pour un jerrican de 20{NB}litres)</li></ul></div><div class="card"><h4><strong>Berlingot de Javel concentrée à 9,6{NB}%</strong></h4><ul><li><strong>Préparation{NB}:</strong> <strong>jamais directement</strong>{NB}: versez le berlingot de 250{NB}ml dans une bouteille d’1{NB}litre et complétez avec 750{NB}ml d’eau{NB}: vous obtenez de la Javel à 2,6{NB}%</li><li><strong>Dose{NB}:</strong> ensuite comme la Javel à 2,6{NB}%</li></ul></div><div class="card"><h4><strong>Méthode des préfectures d’outre-mer</strong></h4><ul><li><strong>Préparation{NB}:</strong> un verre de 250{NB}ml de Javel à 2,6{NB}% dans 1{NB}litre d’eau (mélange à utiliser dans les 24{NB}h)</li><li><strong>Dose{NB}:</strong> <strong>6 gouttes de ce mélange par litre</strong></li></ul></div><div class="card"><h4><strong>Chlore de piscine «{NB}choc{NB}» en granulés : hypochlorite de calcium 65 à 70{NB}%</strong>, non stabilisé</h4><ul><li><strong>Préparation{NB}:</strong> solution-mère à 1{NB}%{NB}: 15{NB}g (une cuillère-doseuse de 20{NB}ml rase) dans 1{NB}litre d’eau{NB}; laissez reposer et ne prenez que le liquide clair du dessus</li><li><strong>Dose{NB}:</strong> <strong>2{NB}ml de solution-mère pour 10{NB}litres</strong> (une seringue sans aiguille aide à doser)</li></ul></div><div class="card"><h4><strong>Granulés de dichloroisocyanurate de sodium (NaDCC) à 55{NB}%</strong>, seulement si c’est le seul composant</h4><ul><li><strong>Préparation{NB}:</strong> solution-mère à 1{NB}%{NB}: 18{NB}g (une cuillère-doseuse de 20{NB}ml rase) dans 1{NB}litre d’eau</li><li><strong>Dose{NB}:</strong> <strong>2{NB}ml de solution-mère pour 10{NB}litres</strong></li></ul></div></div>
<p>Ces doses apportent environ 1,5 à 2,5{NB}mg de chlore par litre. Les solutions-mères se préparent dans un récipient en plastique (le métal neutralise le chlore), à l’extérieur ou dans une pièce aérée, en versant le produit dans l’eau et jamais l’inverse{NB}; refaites-les chaque jour, étiquetez-les et rangez-les hors de portée des enfants. <strong>Une solution-mère ne se boit jamais.</strong></p>
<h3>Vérifier que c’est bon</h3>
<ul class="check">
<li><strong>Après 30{NB}minutes, l’eau doit sentir légèrement le chlore.</strong> Si elle ne sent rien, remettez la même dose et attendez encore 15{NB}minutes.</li>
<li><strong>Les bandelettes de test de piscine</strong> mesurent le «{NB}chlore libre{NB}»{NB}: les organisations humanitaires visent 0,5{NB}mg par litre après 30{NB}minutes (1{NB}mg si l’eau est calcaire, au pH supérieur à 8), et au moins 0,2{NB}mg.</li>
<li>Si le goût est trop fort, laissez la bouteille ouverte quelques heures ou transvasez l’eau d’un récipient à l’autre.</li>
<li>Le chlore disparaît en un jour environ{NB}: consommez l’eau traitée dans les 24{NB}heures ou retraitez-la.</li>
</ul>
<h3>Les produits de piscine à ne jamais utiliser pour boire</h3>
<ul class="check">
<li><strong>Les galets ou pastilles de chlore «{NB}lent{NB}»</strong> (acide trichloroisocyanurique){NB}: ils ne sont pas faits pour l’eau de boisson.</li>
<li><strong>Les produits «{NB}multi-actions{NB}», anti-algues, floculants, au brome, à l’oxygène actif ou les correcteurs de pH</strong>{NB}: ils contiennent d’autres substances.</li>
<li>Tout produit dont l’étiquette indique plusieurs substances actives ou un parfum.</li>
</ul>
<p class="warn"><strong>Danger{NB}:</strong> ne mélangez jamais deux produits chlorés entre eux (hypochlorite de calcium et dichloroisocyanurate, par exemple), ni du chlore avec du vinaigre, un acide, un détartrant ou de l’ammoniaque{NB}: risque de gaz toxique ou d’explosion. Stockez le chlore de piscine au sec, fermé, loin de la chaleur, des carburants et des produits ménagers.</p>
<p><strong>Ce que le chlore ne fait pas</strong>{NB}: il ne retire ni les produits chimiques ni les métaux, et certains parasites (comme Cryptosporidium) lui résistent. Pour une eau de surface (rivière, citerne), le plus sûr est de la filtrer puis de la chlorer, ou de la faire bouillir. Si les autorités déclarent l’eau du robinet non consommable à cause d’une pollution chimique, ni le chlore ni l’ébullition ne la rendent potable{NB}: suivez leurs consignes.</p>
</section><!--/v35-chlore-->"""

FAQ = [
    ("Combien de gouttes d’eau de Javel par litre d’eau pour la rendre potable ?",
     "Avec de l’eau de Javel à 2,6 % sans parfum ni détergent : 2 gouttes par litre, soit 1 ml pour 10 litres, dans une eau claire. Mélangez, fermez et attendez 30 minutes : l’eau doit sentir légèrement le chlore. Un berlingot concentré à 9,6 % se dilue d’abord (250 ml dans 750 ml d’eau)."),
    ("Peut-on utiliser du chlore de piscine pour l’eau de boisson ?",
     "Seulement l’hypochlorite de calcium en granulés (65 à 70 %, non stabilisé) ou le dichloroisocyanurate de sodium pur, comme le font les organisations humanitaires : on prépare une solution-mère à 1 % (15 g d’hypochlorite de calcium par litre), puis on en met 2 ml pour 10 litres d’eau claire et on attend 30 minutes. Jamais de galets de chlore lent, de produits multi-actions ou anti-algues."),
    ("Un simple tissu suffit-il à rendre l’eau potable ?",
     "Non. Passer l’eau dans un tissu propre plié en plusieurs épaisseurs enlève le sable, la terre, les feuilles et les plus grosses saletés, ce qui aide à la désinfecter et protège les filtres. Mais il ne retient ni les microbes, ni les virus, ni les produits chimiques : il faut ensuite faire bouillir l’eau, utiliser une pastille ou un filtre."),
    ("Peut-on utiliser un filtre à eau avec de l’eau trouble ?",
     "Non. Un filtre à eau s’utilise toujours avec de l’eau claire : une eau trouble le bouche en quelques litres. Laissez-la reposer, préfiltrez-la à travers un filtre à café ou un linge propre, puis passez-la dans le filtre."),
    ("Qu’est-ce qu’un filtre à eau à gravitation ?",
     "C’est un filtre qui fonctionne sans pompe ni électricité : l’eau versée dans un réservoir en hauteur traverse le filtre par son propre poids et s’écoule dans un récipient en dessous. Il existe des poches à suspendre, légères, et des fontaines à bougies en céramique pour la maison."),
]


def patch_page():
    s = open(PAGE, encoding="utf-8").read()
    o = s
    s = re.sub(r"<!--v35-eau-->.*?<!--/v35-eau-->", "", s, flags=re.S)
    s = re.sub(r"<!--v35-tissu-->.*?<!--/v35-tissu-->", "", s, flags=re.S)
    k = SECTIONS.index('<section id="filtre-portable"')
    tissu = "<!--v35-tissu-->" + SECTIONS[len("<!--v35-eau-->"):k].rstrip() + "<!--/v35-tissu-->"
    rest = "<!--v35-eau-->" + SECTIONS[k:]
    j = s.index('<section id="ebullition"')
    s = s[:j] + tissu + s[j:]
    s = re.sub(r"<!--v35-chlore-->.*?<!--/v35-chlore-->", "", s, flags=re.S)
    i2 = s.index("</section>", s.index('<section id="pastilles"')) + len("</section>")
    s = s[:i2] + CHLORE + s[i2:]
    i = s.index("</section>", s.index('<section id="filtres"')) + len("</section>")
    s = s[:i] + rest + s[i:]
    # sommaire
    s = re.sub(r'<li><a href="#javel-chlore">[^<]*</a></li>|<li><a href="#tissu">[^<]*</a></li>|<li><a href="#filtre-portable">[^<]*</a></li>|<li><a href="#gravitation">[^<]*</a></li>', '', s)
    if 'href="#filtre-portable"' not in s:
        s = re.sub(r'(<li><a href="#filtres">[^<]*</a></li>)',
                   r'\1<li><a href="#filtre-portable">Le filtre à eau portable</a></li><li><a href="#gravitation">Les filtres à gravitation</a></li>', s, count=1)
        s = re.sub(r'(<li><a href="#pastilles">[^<]*</a></li>)', r'\1<li><a href="#javel-chlore">Eau de Javel et chlore de piscine : les doses</a></li>', s, count=1)
        s = s.replace('<li><a href="#ebullition">', '<li><a href="#tissu">Avant tout : passer l’eau dans un tissu</a></li><li><a href="#ebullition">', 1)
    # FAQ visible
    fq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    fq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ if q not in s)
    if fq:
        k = s.index('<h2 id="faq-t">')
        k = s.index("</h2>", k) + 5
        s = s[:k] + fq + s[k:]
    # FAQ JSON-LD
    todo = [(q, a) for q, a in FAQ if '"name": "' + q not in s and '"name":"' + q not in s]
    if todo:
        m = re.search(r'"@type": ?"FAQPage", ?"mainEntity": ?\[', s)
        if m:
            add = "".join(json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}, ensure_ascii=False) + ", " for q, a in todo)
            s = s[:m.end()] + add + s[m.end():]
    if s != o:
        open(PAGE, "w", encoding="utf-8").write(s)
        print("eau_v35 : filtre portable + filtres à gravitation ajoutés")


def patch_hub():
    s = open(HUB, encoding="utf-8").read()
    n = re.sub(r'(<a class="gcard" href="purifier-eau-pastilles-filtre\.html">.*?<strong>[^<]*</strong><span>)[^<]*(</span>)',
               r"\1Ébullition, pastilles, filtre portable ou à gravitation (toujours avec de l'eau claire) : ce qui marche vraiment.\2", s, count=1, flags=re.S)
    if n != s:
        open(HUB, "w", encoding="utf-8").write(n)


def patch_app():
    raw = open(APP, encoding="utf-8").read()
    d = json.loads(raw)
    t = d["js"][0]["t"]
    if "Filtre à eau (eau claire uniquement)" not in t:
        a = t.index("const GEAR_ITEMS = [")
        b = t.index("];", a)
        t = t[:a] + t[a:b].rstrip() + ",\n  {name:'Filtre à eau (eau claire uniquement)', unit:'unités', target:1}\n" + t[b:]
        d["js"][0]["t"] = t
    if "Eau de Javel 2,6 % sans parfum" not in t:
        a = t.index("const HEALTH_ITEMS = [")
        b = t.index("];", a)
        t = t[:a] + t[a:b].rstrip() + ",\n  {name:'Eau de Javel 2,6 % sans parfum (désinfecter l’eau : 2 gouttes/litre)', unit:'bouteilles', target:1}\n" + t[b:]
        d["js"][0]["t"] = t
    payload = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
    if payload != raw:
        open(APP, "w", encoding="utf-8").write(payload)
    h = hashlib.md5(payload.encode("utf-8")).hexdigest()[:10]
    s = open(IDX, encoding="utf-8").read()
    s2 = re.sub(r"app-v19\.json\?v=[0-9a-f]{10}", "app-v19.json?v=" + h, s)
    if s2 != s:
        open(IDX, "w", encoding="utf-8").write(s2)


if __name__ == "__main__":
    patch_page()
    patch_hub()
    patch_app()
