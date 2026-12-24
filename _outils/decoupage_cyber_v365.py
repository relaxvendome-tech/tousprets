#!/usr/bin/env python3
"""Découpe dangers-cyberattaques-consequences en 1 pilier + 3 guides (v365). À lancer une seule fois."""
import re,json,html
M='dangers-cyberattaques-consequences'; U='https://tousprets.fr/'; DATE='2026-12-23'
h=open(M+'.html').read(); assert 'id="projection"' in h and 'scenario-heure-par-heure' not in h
def rd(f): return open(f+'.html').read()
def wr(f,t): open(f+'.html','w').write(t)
sec={m.group(1):m.group(0) for m in re.finditer(r'<section id="([^"]+)".*?</section>',h,re.S)}
def inner(i): return re.sub(r'^<section[^>]*>\s*<h2.*?</h2>|</section>$','',sec[i],flags=re.S).strip()
def S(i,t,c,cl=''): return f'<section id="{i}"{cl} aria-labelledby="{i}-t"><h2 id="{i}-t">{t}</h2>{c}</section>\n'
def wrap(c):
    def r(m):
        cap=re.search(r'<caption>(.*?)</caption>',m.group(0),re.S); a=html.escape(re.sub('<[^>]+>','',cap.group(1)) if cap else 'Tableau',quote=True)
        return f'<div class="tscroll" role="region" aria-label="{a}" tabindex="0">{m.group(0)}</div>'
    return re.sub(r'<table.*?</table>',r,c,flags=re.S)
def tbl(cap,head,rows):
    return f'<table class="tbl pile" role="table"><caption>{cap}</caption><thead role="rowgroup"><tr role="row">'+''.join(f'<th scope="col" role="columnheader">{x}</th>' for x in head)+'</tr></thead><tbody role="rowgroup">'+''.join('<tr role="row">'+f'<th scope="row" role="rowheader">{r[0]}</th>'+''.join(f'<td role="cell" data-l="{l}">{x}</td>' for l,x in zip(head[1:],r[1:]))+'</tr>' for r in rows)+'</tbody></table>'
def ul(l,t='ul'): return f'<{t}>'+''.join(f'<li>{x}</li>' for x in l)+f'</{t}>'
def faq(F): return S('faq','Questions fréquentes',''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in F),' class="faq"')
def ess(do,no): return '<section class="essentiel" aria-labelledby="ess-t"><h2 id="ess-t">L\'essentiel</h2><div class="v14-ess-g"><div class="v14-do"><h3>Ce qu’il faut faire</h3>'+ul(do,'ol')+'</div><div class="v14-no"><h3>Ce qu’il ne faut pas faire</h3>'+ul(no)+'</div></div><p class="v14-src">Résumé de cette fiche ; en danger immédiat, appelez le <a href="tel:112">112</a>. <a href="sources.html">Notre méthode</a></p></section>'
def toc(body):
    it=re.findall(r'<section id="([^"]+)"[^>]*>\s*<h2[^>]*>(.*?)</h2>',body,re.S)
    return '<nav id="sommaire" class="toc" aria-label="Sommaire"><strong>Sommaire</strong><ol><li><a href="#ess-t">L\'essentiel</a></li>'+''.join(f'<li><a href="#{a}">{b}</a></li>' for a,b in it if a!='voir-aussi')+'</ol></nav>\n'
def aussi(L): return S('voir-aussi','À lire aussi',ul(f'<a href="{a}.html">{b}</a>' for a,b in L))
def ld(T,D,slug,F,img,alt,pub,about,crumbs):
    a={"@type":"Article","headline":T,"description":D,"inLanguage":"fr-FR","author":{"@type":"Organization","name":"Tous prêts","url":U},"publisher":{"@type":"Organization","name":"Tous prêts","logo":{"@type":"ImageObject","url":U+"icon-512.png"}},"datePublished":pub,"dateModified":DATE,"mainEntityOfPage":U+slug+'.html',"image":{"@type":"ImageObject","url":U+img,"contentUrl":U+img,"width":960,"height":540,"caption":alt,"creditText":"Tous prêts (illustration générée par IA)"},"about":[{"@type":"Thing","name":x} for x in about],"speakable":{"@type":"SpeakableSpecification","cssSelector":["h1",".lead"]},"isAccessibleForFree":True}
    b={"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":n+1,"name":x,"item":U+y} for n,(x,y) in enumerate(crumbs)]}
    f={"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',r)}} for q,r in F]}
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":[a,b,f]},ensure_ascii=False)+'</script>'
OLDF=[(q.strip(),a.strip()) for q,a in re.findall(r'<summary>(.*?)</summary>\s*<p>(.*?)</p>',sec['faq'],re.S)]
def of(k): return next(x for x in OLDF if k in x[0])
G1,G2,G3='cyberattaque-massive-scenario-heure-par-heure','cyberattaque-distributeurs-supermarches-essence','cyberattaque-dangers-vie-sante'
SRC=lambda *l:'<p class="v14-src">Sources : '+' ; '.join(l)+'.</p>'
co='<a href="https://sante.gouv.fr/sante-et-environnement/batiments/article/intoxications-au-monoxyde-de-carbone" rel="noopener">ministère de la Santé, monoxyde de carbone</a>'
tr='<a href="https://www.sgdsn.gouv.fr/publications/guide-tous-responsables" rel="noopener">SGDSN, guide « Tous responsables »</a>'
bce='<a href="https://www.ecb.europa.eu/press/economic-bulletin/articles/2025/html/ecb.ebart202506_02~1a773e2ca3.en.html" rel="noopener">Banque centrale européenne, étude sur les espèces en temps de crise</a>'
bdf='<a href="https://www.banque-france.fr/fr/communiques-de-presse/le-groupe-de-place-robustesse-organise-avec-succes-un-exercice-de-gestion-de-crise-lie-aux-modeles" rel="noopener">Banque de France, exercice de crise de la place financière</a>'
fra='<a href="https://www.interieur.gouv.fr/actualites/actualites-du-ministere/tout-savoir-sur-dispositif-national-fr-alert" rel="noopener">ministère de l’Intérieur, FR-Alert</a>'
# ---------- G1 scénario ----------
pr=inner('projection'); i=pr.index('<h3'); p0,p1=pr[:i],pr[i:]
k=p0.index('<table'); hyp,mat=p0[:k],p0[k:]
ids=iter(['h0','h1','h3','h6','h12','j1','j2','j3','j5','j7','j14','j30']); p1=re.sub('<h3>',lambda m:f'<h3 id="{next(ids)}">',p1); assert next(ids,None) is None
p1,nc=re.subn(r'\s*<strong>(Décision clé|Dangers dominants|Dangers)( ?:)</strong>',lambda m:f'</p><p class="{"cle" if m.group(1)=="Décision clé" else "risq"}"><strong>{m.group(1)}{m.group(2)}</strong>',p1); p1=p1.replace('<p></p>',''); print('repères mis en valeur',nc)
nav='<nav class="tl" aria-label="Aller à un moment du scénario">'+''.join(f'<a href="#{a}">{b}</a>' for a,b in [('h0','H0'),('h1','H+1'),('h3','H+3'),('h6','H+6'),('h12','H+12'),('j1','J+1'),('j2','J+2'),('j3','J+3'),('j5','J+5'),('j7','J+7'),('j14','J+14'),('j30','J+30')])+'</nav>'
syn=tbl('Le scénario en bref : ce qui change et la décision à prendre',['Moment','Ce qui change','Décision à prendre'],[
('Heure 0','Courant, box, chauffage et feux tricolores s’arrêtent dans plusieurs régions','Vérifier les personnes dépendantes, sortir lampes et radio, ne plus prendre l’ascenseur'),
('Heure 1 à 3','Réseau mobile difficile, cartes refusées, files devant les distributeurs','Un SMS court aux proches, puis l’inventaire des réserves avant d’acheter'),
('Heure 6 à 12','Repas froids, magasins fermés tôt, logements qui se refroidissent','Décider avant la nuit si le logement reste sûr'),
('Jours 1 et 2','Retour partiel du courant, eau perturbée, carburant rare par endroits','Prévoir les cinq jours suivants'),
('Jour 3','Les réserves de 72 heures s’épuisent','Chercher un accueil si l’eau, la chaleur ou un traitement manque'),
('Jours 5 à 7','Hygiène difficile, fatigue, magasins réapprovisionnés de façon inégale','Installer une routine et visiter les personnes fragiles'),
('Jours 14 à 30','Retards de soins et de dossiers, dépenses imprévues','Contrôler ses comptes et suivre ses démarches')])
F1=[('Ce scénario est-il une prévision ?','Non. C’est un exercice de préparation fondé sur des documents publics et sur des crises réelles distinctes. L’ordre, la durée et l’intensité des événements ne peuvent pas être prédits, et certaines régions fonctionneraient normalement.'),
of('couper l'),
('Combien de temps les réserves d’un foyer doivent-elles tenir ?','Le guide public « Tous responsables » recommande de pouvoir tenir 72 heures, avec 6 litres d’eau par personne. Dans ce scénario, ces réserves s’épuisent au troisième jour : c’est le moment de passer à une organisation durable ou de chercher un accueil.'),
('Une cyberattaque a-t-elle déjà coupé le courant ?','Oui. En décembre 2015, une attaque contre des distributeurs d’électricité d’Europe de l’Est a privé environ 225 000 clients de courant pendant une à six heures, puis le réseau a fonctionné en mode dégradé pendant des semaines.')]
B1=S('en-bref','Que se passe-t-il, et que faut-il décider ?','<p>Dans cette hypothèse, le plus dur se joue entre la première nuit et le troisième jour : le logement se refroidit, l’eau et les paiements manquent, puis les réserves de 72 heures s’épuisent.</p>'+syn)+'@@IMG@@'+S('hypotheses','Sur quoi repose ce scénario ?',hyp)+S('projection','Le scénario heure par heure, de H0 à J+30',nav+p1)+S('services','Quels services tiennent, et combien de temps ?',mat)+sec['ruptures']+'\n'+sec['3-ou-14-jours']+'\n'+sec['precedents']+'\n'+SRC(tr,co,'autorités et exploitants cités dans chaque exemple')
# ---------- G2 services ----------
F2=[of('distributeurs de billets'),of('supermarchés'),
('Peut-on faire le plein pendant une cyberattaque ?','Pas toujours. Une station peut avoir du carburant en cuve sans pouvoir le distribuer, car les pompes et l’encaissement ont besoin d’électricité et de réseau. Évitez de rouler sur la réserve et ne stockez jamais de carburant dans un logement.'),
('Comment obtenir ses médicaments si la carte Vitale ne passe pas ?','Le professionnel établit une feuille de soins papier et le remboursement arrive plus tard. Gardez vos ordonnances papier, la liste de vos traitements et votre attestation de droits imprimée.')]
s2=tbl('Service par service : de quoi il dépend et comment s’en passer',['Service','Dépend de','Ce qui peut arriver','Votre solution de secours'],[
('Distributeur de billets','Électricité, télécoms, banque, transport de fonds','Retrait refusé, appareil vidé plus vite','Petites coupures gardées à l’avance'),
('Supermarché','Caisses, paiement, entrepôts, chaîne du froid','Vente ralentie, magasin fermé, rayon frais retiré','Réserves qui se mangent sans cuisson'),
('Station-service','Pompes électriques, encaissement, livraisons','Carburant en cuve mais non distribué','Ne pas rouler sur la réserve'),
('Pharmacie','Carte Vitale, ordonnances numériques, livraisons','Feuille de soins papier, délivrance plus lente','Ordonnances papier et renouvellements anticipés'),
('Téléphone','Antennes, batteries de secours, box','Appels difficiles, réseau saturé','SMS courts, numéros utiles sur papier')])
cas=inner('cascade'); 
for a,b in [('Stations-service','stations'),('Pharmacies et carte Vitale','pharmacies'),("Téléphone et numéros d'urgence",'telephone')]:
    assert f'<h3>{a}</h3>' in cas,a; cas=cas.replace(f'<h3>{a}</h3>',f'<h3 id="{b}">{a}</h3>')
B2=S('en-bref','Quels services peuvent s’arrêter ?','<p>Ce n’est pas le stock qui manque en premier, mais le moyen de payer, de vendre ou de distribuer : électricité, réseau et logiciels.</p>'+s2)+'@@IMG@@'+sec['dab']+'\n'+sec['supermarches']+'\n'+sec['cascade'].replace(inner('cascade'),cas)+'\n'+sec['infrastructures']+'\n'+SRC(bdf,bce,tr)
# ---------- G3 dangers ----------
dr=inner('dangers-reels'); n=iter(['co','medical','froid','incendies','eau','aliments','route','secours']); dr=re.sub('<h3>',lambda m:f'<h3 id="{next(n)}">',dr); assert next(n,None) is None
F3=[of('groupe électrogène'),of('respirateur'),of('feux tricolores'),
('Quel est le premier danger d’une panne causée par une cyberattaque ?','Le monoxyde de carbone est l’un des dangers majeurs : ce gaz invisible et sans odeur vient des groupes électrogènes, barbecues et braseros utilisés à l’intérieur ou trop près du logement. Maux de tête, nausées ou vertiges chez plusieurs personnes : aérez, sortez et appelez le 15, le 18 ou le 112.')]
s3=tbl('Reconnaître le danger et agir',['Danger','Signe d’alerte','Premier geste'],[
('Monoxyde de carbone','Maux de tête, nausées, vertiges chez plusieurs personnes','Aérer, sortir, appeler le 15, le 18 ou le 112'),
('Appareil médical à l’arrêt','Batterie faible, gêne pour respirer','Appeler le 15 ou le 112 sans attendre la fin de la batterie'),
('Hypothermie','Confusion, somnolence, frissons qui disparaissent','Appeler le 15 ou le 112, couvrir, manipuler doucement'),
('Incendie','Fumée, flamme, odeur de brûlé','S’éloigner, fermer les portes, appeler le 18 ou le 112'),
('Eau ou aliment douteux','Consigne de ne pas boire, chaîne du froid rompue','Eau en bouteille ; jeter le produit sans le goûter')])
B3=S('en-bref','Quels sont les signes qui doivent alerter ?',s3+'<p>Numéros à noter sur papier : <a href="tel:15">15</a> (Samu), <a href="tel:18">18</a> (pompiers), <a href="tel:112">112</a> (urgences), <a href="sms:114">114</a> par SMS si vous ne pouvez pas parler ou entendre.</p>')+'@@IMG@@'+S('dangers-reels','Les 8 vrais dangers pour la vie et la santé',dr)+sec['quitter'].replace('</section>','<p>Pour organiser le départ : <a href="quitter-domicile-coupure-prolongee-ou-aller.html">quand quitter son domicile et où aller</a>.</p></section>')+'\n'+sec['erreurs'].replace('Les 10 erreurs qui tuent ou aggravent la crise','Les 10 erreurs qui aggravent la crise')+'\n'+sec['vulnerables']+'\n'+sec['logement']+'\n'+SRC(co,'agences régionales de santé (patients à haut risque vital)',tr)+'<p class="v14-src">Ces informations ne remplacent pas un avis médical. En cas de doute sur l’état d’une personne, appelez le 15.</p>'
PAGES=[
(G1,'Cyberattaque en France : le scénario heure par heure','Que se passerait-il en France si une cyberattaque massive frappait en plein hiver ?','Courant, eau, paiements, hôpitaux : un scénario réaliste de H0 à J+30, les points de rupture et la décision à prendre à chaque étape pour protéger son foyer.','Une cyberattaque massive en hiver couperait d’abord l’électricité, le chauffage, les télécoms et les paiements par carte dans certaines régions, pas dans tout le pays à la fois. La première nuit et le troisième jour seraient les moments les plus difficiles. Ce scénario est une hypothèse de travail, pas une prévision : il aide à décider quoi faire, heure par heure.','SGDSN (guide « Tous responsables ») ; retours d’expérience des pannes et cyberattaques de 2015 à 2026 cités dans la page',
 ['Vérifier d’abord les personnes malades, âgées ou dépendantes d’un appareil','Faire l’inventaire de vos réserves avant d’acheter','Garder le téléphone pour des SMS courts','Décider avant la nuit si le logement reste assez chaud et sûr','Prévoir la suite dès le deuxième jour, sans attendre la fin des réserves'],['Ne prenez pas l’ascenseur','Ne vous déplacez pas « pour voir »','Ne chauffez jamais avec un barbecue, un brasero ou un réchaud','Ne relayez pas une information non vérifiée'],B1,F1,'Voisins équipés de lampes de poche devant un immeuble sans lumière, un matin d’hiver',['Cyberattaque','Infrastructure critique','Préparation aux crises'],
 [(G2,'Distributeurs, supermarchés et essence pendant une cyberattaque'),(G3,'Les dangers pour la vie et la santé'),(M,'Cyberattaques : dangers, conséquences et consignes'),('black-out-besoins-heure-par-heure-jour-par-jour','Black-out : les besoins heure par heure'),('combien-eau-stocker-par-personne','Combien d’eau stocker par personne'),('coupure-electricite-prolongee-hiver-survivre','Coupure électrique prolongée en hiver')],'Scénario heure par heure'),
(G2,'Cyberattaque : distributeurs, supermarchés et essence','Distributeurs, supermarchés, essence : que se passe-t-il pendant une cyberattaque ?','Billets, courses, carburant, médicaments : ce qui peut s’arrêter pendant une cyberattaque, ce qui s’est déjà produit en France et comment s’en passer.','Pendant une cyberattaque, un distributeur, un magasin ou une station-service peut s’arrêter même s’il est approvisionné, parce que l’électricité, le réseau ou le logiciel manque. Aucune durée ne peut être annoncée à l’avance. Trois réserves couvrent l’essentiel : des petites coupures, des aliments sans cuisson et vos ordonnances sur papier.','Banque de France ; Banque centrale européenne ; ministère de l’Agriculture ; SGDSN (activités d’importance vitale)',
 ['Garder un peu de liquide en petites coupures','Vérifier qu’un magasin est ouvert avant de vous déplacer','Utiliser d’abord vos réserves','Regrouper vos trajets pour économiser le carburant','Présenter vos ordonnances papier à la pharmacie'],['Ne retirez pas massivement au premier signe de panne','Ne faites pas d’achats de panique','Ne stockez jamais de carburant dans un logement','Ne modifiez jamais un traitement de vous-même'],B2,F2,'Cliente payant en billets dans un supermarché dont les caisses sont éteintes',['Cyberattaque','Distributeur automatique de billets','Approvisionnement alimentaire'],
 [('argent-liquide-kit-urgence','Argent liquide : combien garder et où le ranger'),('panne-paiements-bancaires-droits-solutions','Cartes et paiements en panne : droits et solutions'),('penurie-alimentaire-approvisionnement','Pénurie alimentaire : anticiper sans surstocker'),('penurie-carburant-essence-gazole-que-faire','Pénurie de carburant : que faire ?'),('sante-sans-internet-ordonnances-ameli','Santé sans internet : ordonnances et soins'),(G1,'Le scénario d’une cyberattaque heure par heure'),(M,'Cyberattaques : dangers, conséquences et consignes')],'Distributeurs, supermarchés, essence'),
(G3,'Cyberattaque : quels dangers pour la vie et la santé ?','Quels sont les vrais dangers d’une cyberattaque pour la vie et la santé ?','Monoxyde de carbone, froid, appareils médicaux : les 8 dangers d’une panne causée par une cyberattaque, les signes d’alerte et quand quitter son logement.','Une cyberattaque massive tue rarement par elle-même : ce sont la panne, le froid et les gestes improvisés qui mettent en danger. Les trois urgences à reconnaître sont l’intoxication au monoxyde de carbone, l’arrêt d’un appareil médical et l’hypothermie. Dans ces trois cas, appelez le 15 ou le 112 sans attendre.','Ministère de la Santé et ARS (monoxyde de carbone, patients à haut risque vital) ; SGDSN ; Service-public.fr',
 ['Éloigner toute personne d’une intoxication au monoxyde de carbone : aérer, sortir, appeler','Demander de l’aide avant que la batterie d’un appareil médical soit vide','Regrouper le foyer dans une pièce et surveiller la température','S’éclairer avec des lampes à piles','Prendre des nouvelles des voisins fragiles'],['Aucun groupe électrogène, barbecue ou brasero dans le logement, le garage ou la cave','Ne goûtez pas un aliment pour vérifier s’il est bon','N’arrêtez pas un traitement sans avis médical','Ne vous engagez pas dans un escalier enfumé'],B3,F3,'Femme posant une couverture sur les épaules de son père âgé pendant une panne en hiver',['Cyberattaque','Intoxication au monoxyde de carbone','Hypothermie'],
 [('monoxyde-de-carbone-detecteur','Monoxyde de carbone : symptômes et détecteur'),('appareil-apnee-sommeil-ppc-coupure-courant','Apnée du sommeil et PPC sans électricité'),('frigo-congelateur-coupure-electricite','Combien de temps tient un frigo sans électricité ?'),('retour-courant-apres-black-out-surtension','Retour du courant : les bons gestes'),('registre-communal-personnes-vulnerables','Registre communal des personnes vulnérables'),(G1,'Le scénario d’une cyberattaque heure par heure'),(M,'Cyberattaques : dangers, conséquences et consignes')],'Dangers pour la vie et la santé')]
t=rd('cyberattaque-banque-que-faire-se-preparer'); a=t.index('<main id="contenu">'); b=t.index('</div></main>'); H0,FOOT=t[:a],t[b:]
share=re.search(r'<div class="share noprint">.*?</div>',t,re.S).group(0); cta=re.search(r'<div class="cta-box noprint">.*?</div>',t,re.S).group(0)
ix=json.load(open('search-index.json')); sm=open('sitemap.xml').read(); tg=rd('tous-les-guides'); ll=open('llms.txt').read(); llnew=''
for slug,T,H,D,LEAD,SR,do,no,B,F,ALT,ab,REL,court in PAGES:
    assert len(T)<=60 and len(D)<=160,(T,len(T),len(D))
    img=f'img/photos/{slug}-guide.jpg'; url=U+slug+'.html'; e=lambda s:html.escape(s,quote=True)
    x=H0
    x=re.sub(r'<title>.*?</title>',f'<title>{T}</title>',x); x=re.sub(r'(name="description" content=")[^"]*',lambda m:m.group(1)+e(D),x)
    x=re.sub(r'<meta name="keywords"[^>]*>\n?','',x); x=x.replace(U+'cyberattaque-banque-que-faire-se-preparer.html',url)
    for p,v in (('og:title',T),('og:description',D),('og:image',U+img),('og:image:alt',ALT)): x=re.sub(rf'(property="{p}" content=")[^"]*',lambda m:m.group(1)+e(v),x)
    cr=[('Tous prêts',''),('Cyberattaques : dangers et conséquences',M+'.html'),(court,slug+'.html')]
    x=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:ld(H,D,slug,F,img,ALT,DATE,ab,cr),x,count=1,flags=re.S)
    fig=f'<figure class="hero-img guide-photo"><picture><source srcset="img/photos/{slug}-guide.webp" type="image/webp"><img src="{img}" alt="{e(ALT)}" width="960" height="540" decoding="async" loading="lazy"></picture><figcaption class="photo-credit">Illustration générée par IA. Tous droits réservés.</figcaption></figure>\n'
    body=wrap(B.replace('@@IMG@@',fig)+faq(F))
    m=f'<main id="contenu"><div class="hero"><div class="wrap">\n<div class="crumbs"><a href="./">Tous prêts</a> › <a href="{M}.html">Cyberattaques</a> › {court}</div>\n<h1>{H}</h1>\n<p class="lead">{LEAD}</p>\n<div class="meta"><span>Mis à jour le 23 décembre 2026</span><span>Sources : {SR}</span></div>\n</div></div>\n<div class="wrap">'+ess(do,no)+toc(body)+body+share+'\n'+aussi(REL)+cta+'\n'
    assert 'cyberattaque-banque-que-faire-se-preparer.html"' not in x
    wr(slug,x+m+FOOT)
    ref=next(z for z in ix if z['u']=='cyberattaque-banque-que-faire-se-preparer.html'); n=dict(ref); n.update(u=slug+'.html',t=H,d=D,k=' '.join(q for q,_ in F)); ix.insert(ix.index(ref)+1,n)
    sm=sm.replace('</urlset>',f'  <url><loc>{url}</loc><lastmod>{DATE}</lastmod><image:image><image:loc>{U+img}</image:loc></image:image></url>\n</urlset>')
    c=re.search(r'<a class="gcard" href="cyberattaque-banque-que-faire-se-preparer\.html".*?</a>',tg,re.S).group(0); tg=tg.replace(c,c+re.sub(r'<strong>.*?</strong>',f'<strong>{T}</strong>',c.replace('cyberattaque-banque-que-faire-se-preparer',slug)),1)
    llnew+=f'- [{H}]({url}): {D}\n'
# ---------- Pilier ----------
FM=[x for x in OLDF if not any(k in x[0] for k in('distributeurs de billets','supermarchés','feux tricolores','groupe électrogène','respirateur'))]
choix='<nav class="aig" aria-label="Choisir votre situation"><a href="#victime"><strong>Mon compte ou mon appareil est piraté</strong><span>Les 7 gestes, dans l’ordre</span></a><a href="#maintenant"><strong>Les services sont coupés autour de moi</strong><span>Que faire maintenant et avant la nuit</span></a><a href="#niveaux"><strong>Je veux me préparer</strong><span>4 niveaux, sans tout acheter</span></a></nav>'
def h3(i,t,c): return f'<h3 id="{i}">{t}</h3>{c}'
vital=S('dangers-reels','Les 3 urgences à reconnaître pendant une panne',ul(['<strong>Monoxyde de carbone :</strong> maux de tête, nausées ou vertiges chez plusieurs personnes. Aérez, sortez et appelez le 15, le 18 ou le 112. Aucun groupe électrogène, barbecue ou brasero à l’intérieur.','<strong>Appareil médical à l’arrêt :</strong> appelez le 15 ou le 112 sans attendre que la batterie soit vide.','<strong>Hypothermie :</strong> confusion, somnolence, frissons qui disparaissent. Appelez le 15 ou le 112 et couvrez la personne.'])+f'<p>Les 8 dangers en détail, les personnes exposées et <a href="{G3}.html#quitter"><span id="quitter">quand quitter son logement</span></a> : <a href="{G3}.html">cyberattaque, quels dangers pour la vie et la santé</a>.</p>')
suite=S('approfondir','Cyberattaque massive : ce qui peut s’arrêter autour de vous',
 h3('projection','Comment évoluerait la crise, heure par heure ?',f'<p>Dans une hypothèse sévère, la première nuit et le troisième jour sont les plus difficiles : le logement se refroidit, puis les réserves de 72 heures s’épuisent. <a href="{G1}.html">Le scénario heure par heure, de H0 à J+30</a>, avec <a href="{G1}.html#ruptures"><span id="ruptures">les points de rupture</span></a>, <a href="{G1}.html#3-ou-14-jours"><span id="3-ou-14-jours">la différence entre 3 et 14 jours</span></a> et <a href="{G1}.html#precedents"><span id="precedents">les crises réelles</span></a>.</p>')
 +h3('dab','Les distributeurs, magasins et stations fonctionnent-ils ?',f'<p>Pas forcément : ils peuvent s’arrêter même approvisionnés, faute d’électricité, de réseau ou de caisse. <a href="{G2}.html">Distributeurs, supermarchés et essence pendant une cyberattaque</a>, avec <a href="{G2}.html#supermarches"><span id="supermarches">les courses</span></a>, <a href="{G2}.html#cascade"><span id="cascade">les pharmacies et le téléphone</span></a> et <a href="{G2}.html#infrastructures"><span id="infrastructures">la protection des infrastructures</span></a>.</p>')
 +h3('banque-attaquee','Et si la cible est votre banque ?','<p>L’accès est coupé, mais l’argent des comptes ne disparaît pas. Essayez la carte physique et raccrochez si un « conseiller » vous demande un code : <a href="cyberattaque-banque-que-faire-se-preparer.html">cyberattaque de votre banque, que faire</a>.</p>')
 +h3('logement','Qu’est-ce qui s’arrête dans le logement ?',f'<p>Ascenseur, portail, alarme, téléassistance, chauffage et box dépendent du courant. <a href="{G3}.html#logement">Les équipements touchés et comment s’y préparer</a>, <a href="{G3}.html#erreurs"><span id="erreurs">les 10 erreurs à éviter</span></a> et <a href="{G3}.html#vulnerables"><span id="vulnerables">les personnes les plus exposées</span></a>.</p>')
 +h3('eau-reserve','Combien d’eau garder ?','<p>6 litres par personne pour 72 heures, soit 2 litres par jour pour boire. Pour 7 ou 14 jours : <a href="combien-eau-stocker-par-personne.html">combien d’eau stocker par personne</a>.</p>')
 +h3('hybride','Comment repérer une fausse information ?','<p>Vérifiez la date, le lieu et la source, puis comparez avec la radio locale, la mairie ou la préfecture. Une vraie alerte FR-Alert ne demande jamais de payer ni d’installer une application : <a href="s-informer-rumeurs-sans-internet.html"><span id="alerte">s’informer et vérifier les rumeurs sans internet</span></a>.</p>')
 +h3('retour-courant','Que vérifier quand le courant revient ?','<p>D’abord les plaques, le four et les appareils chauffants, puis les équipements médicaux. Ne touchez pas un appareil mouillé et rebranchez peu à peu : <a href="retour-courant-apres-black-out-surtension.html">les bons gestes au retour du courant</a>.</p>'))
prev=S('prevenir','Les réflexes de base au quotidien','<p>Un mot de passe différent par compte, la double authentification et des mises à jour automatiques bloquent la plupart des attaques simples. Gardez une sauvegarde débranchée et ne donnez jamais un code par téléphone : <a href="se-proteger-cyberattaques-avant-crise.html#quotidien">tous les gestes pour se protéger des cyberattaques</a>.</p><p id="crise">Ajoutez aussi à votre kit une radio à piles, une batterie externe, du liquide et vos documents sur papier : <a href="panne-numerique-cyberattaque-72h.html#kit-cyber">le kit spécial cyberattaque</a>.</p>')
srcs='<p class="v14-src" id="sources-t">Autres sources : ANSSI et CERT-FR, Panorama de la cybermenace 2025 ; SGDSN (activités d’importance vitale, VIGINUM) ; DGSI ; Banque de France ; ministère de l’Agriculture ; ARS (patients à haut risque vital) ; Service-public.fr.</p>'+SRC('<a href="https://17cyber.gouv.fr/" rel="noopener">17Cyber</a>','<a href="https://www.cybermalveillance.gouv.fr/" rel="noopener">Cybermalveillance.gouv.fr</a>',tr,co)
apres=sec['apres'].replace(' id="apres"',' id="apres"')
fig=re.search(r'<div class="wrap"><figure.*?</figure></div>',h,re.S).group(0); FIG=re.search(r'<figure.*?</figure>',fig,re.S).group(0)
body=wrap(sec['victime']+'\n'+sec['contacts']+'\n'+sec['maintenant']+'\n'+vital+sec['consequences']+'\n'+sec['types']+'\n'+suite+sec['niveaux']+'\n'+sec['exercice']+'\n'+prev+sec['pourquoi']+'\n'+apres+'\n'+faq(FM)+srcs)
body=body.replace('Consignes si vous êtes victime','Que faire si vous êtes victime ?').replace("Panne massive : que dois-je faire maintenant ?","Services coupés : que faire maintenant ?")
e0=re.search(r'<section class="essentiel".*?</section>',h,re.S).group(0)
va=[(G1,'Cyberattaque massive : le scénario heure par heure'),(G2,'Distributeurs, supermarchés et essence pendant une cyberattaque'),(G3,'Cyberattaque : dangers pour la vie et la santé')]
i=h.index('<div class="wrap"><figure'); j=h.index('<div class="share noprint">')
n=h[:i]+'<div class="wrap">'+choix+e0+toc(body)+FIG+'\n'+body+h[j:]
n=re.sub(r'<span>Sources : Cybermalveillance.*?</span>','<span>Sources : 17Cyber, ANSSI, SGDSN, ministère de la Santé (<a href="#sources-t">liste complète</a>)</span>',n,count=1)
n=n.replace('À lire aussi</h2><ul>','À lire aussi</h2><ul>'+''.join(f'<li><a href="{a}.html">{b}</a></li>' for a,b in va),1)
def fl(m):
    d=json.loads(m.group(1))
    for q in (d.get('@graph',[d])):
        if q['@type']=='FAQPage': q['mainEntity']=[{"@type":"Question","name":x,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',y)}} for x,y in FM]
        if q['@type']=='Article': q['dateModified']=DATE; q['hasPart']=[{"@type":"Article","headline":p[2],"url":U+p[0]+'.html'} for p in PAGES]; q.setdefault('speakable',{"@type":"SpeakableSpecification","cssSelector":["h1",".lead"]})
    return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
n=re.sub(r'<script type="application/ld\+json">(.*?)</script>',fl,n,flags=re.S); wr(M,n)
# ---------- Consignes transférées dans les guides existants ----------
def add(f,i,t,c,before='faq'):
    x=rd(f); k=re.search(rf'<section[^>]*id="{before}"',x).start(); x=x[:k]+S(i,t,wrap(c))+x[k:]
    li=re.search(r'<li><a href="#faq">',x)
    if li: x=x[:li.start()]+f'<li><a href="#{i}">{t}</a></li>'+x[li.start():]
    else: print('sommaire sans FAQ :',f)
    x=x.replace(f'<section id="{i}"',f'<section id="{i}"'); wr(f,re.sub(r'"dateModified": ?"[^"]*"',f'"dateModified": "{DATE}"',x))
add('se-proteger-cyberattaques-avant-crise','quotidien','Les réflexes à garder au quotidien',inner('prevenir'))
add('panne-numerique-cyberattaque-72h','kit-cyber','Le kit spécial cyberattaque',inner('crise'))
add('s-informer-rumeurs-sans-internet','fausse-information','Reconnaître une fausse information ou une vidéo truquée',inner('hybride')+inner('alerte'))
eau=inner('eau-reserve'); q=eau.index("<h3>Si les toilettes"); p=eau.index("<h3>Si l'eau du robinet")
add('combien-eau-stocker-par-personne','trois-sept-quatorze-jours','Combien d’eau pour 3, 7 ou 14 jours ?',eau[:p]+eau[p:q].replace('</p>',' <a href="eau-robinet-non-potable-alerte-ars.html">Que faire après une alerte sur l’eau du robinet</a>.</p>',1))
add('toilettes-seches-hygiene-sans-eau','eaux-usees','Si les eaux usées remontent ou s’évacuent mal',re.sub(r'^<h3>.*?</h3>','',eau[q:]))
x=rd('retour-courant-apres-black-out-surtension'); print('retour courant : reprise déjà couverte', 'successives' in x)
# liens entrants utiles
for f,l in {'cyberattaque-que-faire':va,'cyberattaque-banque-que-faire-se-preparer':[va[1]],'panne-paiements-bancaires-droits-solutions':[va[1]],'penurie-alimentaire-approvisionnement':[va[1]],'penurie-carburant-essence-gazole-que-faire':[va[1]],'black-out-besoins-heure-par-heure-jour-par-jour':[va[0]],'monoxyde-de-carbone-detecteur':[va[2]],'panne-numerique-cyberattaque-72h':[va[0]]}.items():
    x=rd(f); m=re.search(r'id="voir-aussi".*?<ul[^>]*>',x,re.S)
    if m: wr(f,x[:m.end()]+''.join(f'<li><a href="{a}.html">{b}</a></li>' for a,b in l)+x[m.end():])
    else: print('pas de « À lire aussi » :',f)
wr('tous-les-guides',tg); json.dump(ix,open('search-index.json','w'),ensure_ascii=False,separators=(',',':'))
for f in ['se-proteger-cyberattaques-avant-crise','panne-numerique-cyberattaque-72h','s-informer-rumeurs-sans-internet','combien-eau-stocker-par-personne','toilettes-seches-hygiene-sans-eau',M]: sm=re.sub(rf'(<loc>{U}{f}\.html</loc><lastmod>)[^<]*',rf'\g<1>{DATE}',sm)
open('sitemap.xml','w').write(sm)
k=ll.index('- [Panne numérique'); k=ll.index('\n',k)+1; mg=''
for f in (M,'cyberattaque-banque-que-faire-se-preparer'):
    if f+'.html' not in ll: z=next(q for q in ix if q['u']==f+'.html'); mg+=f"- [{z['t']}]({U}{f}.html): {z['d']}\n"
open('llms.txt','w').write(ll[:k]+mg+llnew+ll[k:])
c=open('style.css').read()
c+='''
/* Guides cyber (v365) : choix de situation, frise du scénario, décisions mises en valeur */
.aig{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s3);margin:0 0 var(--s5)}
.aig a{display:flex;flex-direction:column;gap:4px;min-height:44px;padding:var(--s3) var(--s4);background:var(--surface);border:1px solid var(--border);border-left:4px solid var(--primary);border-radius:var(--r-sm);text-decoration:none;color:var(--text);line-height:1.35}
.aig a span{font-size:var(--fs-small);color:var(--muted)}
.aig a:hover{border-color:var(--primary)}
.aig a:hover strong{text-decoration:underline}
.tl{display:flex;flex-wrap:wrap;gap:var(--s2);margin:0 0 var(--s5)}
.tl a{display:inline-flex;align-items:center;justify-content:center;min-width:52px;min-height:44px;padding:0 var(--s3);border:1px solid var(--border);border-radius:var(--r-pill);background:var(--surface);color:var(--primary);font-weight:600;text-decoration:none}
.tl a:hover{border-color:var(--primary);text-decoration:underline}
.cle{padding:var(--s3) var(--s4);background:var(--primary-s);border-left:4px solid var(--primary);border-radius:var(--r-xs)}
.risq{padding:var(--s3) var(--s4);background:var(--warn-s);border-left:4px solid var(--warn);border-radius:var(--r-xs)}
@media (max-width:719px){.aig{grid-template-columns:1fr;gap:var(--s2)}}
@media screen and (max-width:719px){
 .pile thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
 #contenu .tscroll>.pile{min-width:0!important;width:100%}
 #contenu .tscroll>table:not(:has(tr>:nth-child(3))){min-width:0!important;width:100%}
 .pile,.pile caption,.pile tbody,.pile tr,.pile :is(th,td){display:block}
 #contenu .pile tr{padding:var(--s3) 0;border-bottom:1px solid var(--border)}
 #contenu .pile tr:last-child{border-bottom:0}
 #contenu .pile tbody :is(th,td){padding:2px var(--s4);border:0;background:none}
 #contenu .pile tbody th{font-size:1.0625rem}
 .pile td::before{content:attr(data-l) " : ";font-weight:600;color:var(--muted)}
}
@media print{.aig,.tl{display:none}}
'''
open('style.css','w').write(c)
w=open('sw.js').read(); open('sw.js','w').write(re.sub(r"tous-prets-v(\d+)",lambda m:f"tous-prets-v{int(m.group(1))+1}",w,count=1))
