import re,json,html,os
os.chdir('/home/claude/tousprets')
S='cyberattaque-banque-que-faire-se-preparer'
SRC='panne-paiements-bancaires-droits-solutions'
t=open(SRC+'.html').read()
T='Cyberattaque de banque : que faire et comment se préparer'
H='Cyberattaque de votre banque : que faire et comment s’y préparer ?'
D='Application bancaire bloquée, virements retardés, carte refusée : ce qui arrive à votre argent, les gestes heure par heure et un plan simple pour se préparer.'
LEAD='Une cyberattaque contre une banque bloque le plus souvent l’accès à vos comptes pendant quelques heures ou quelques jours ; elle ne fait pas disparaître votre argent. Vérifiez l’information par un canal officiel, essayez votre carte physique, payez en espèces si besoin et ne validez rien à la demande d’un appelant. Pour vous préparer : un peu de liquide, un second moyen de paiement et vos numéros utiles sur papier.'
DO=['Vérifier la panne sur le site de votre banque ou au numéro inscrit au dos de votre carte','Essayer la carte physique : elle peut fonctionner même si l’application est coupée','Payer en espèces ou avec la carte d’une autre banque','Noter vos paiements et garder les tickets','Contrôler vos comptes dès le retour du service']
DONT=['Ne donnez jamais un code et ne validez aucune opération à la demande d’un appelant','Ne virez pas votre argent vers un « compte sécurisé »','Ne répétez pas un paiement ou un virement sans avoir vérifié s’il est passé','Ne vous précipitez pas au distributeur pour vider votre compte']
def tb(cap,head,rows):
    return '<div class="tscroll" role="region" tabindex="0" aria-label="Tableau (défilable)"><table class="tbl" style="min-width:0;width:100%"><caption>'+cap+'</caption><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def ul(x,k='ul'): return f'<{k}>'+''.join(f'<li>{i}</li>' for i in x)+f'</{k}>'
L=lambda u,x:f'<a href="{u}" rel="noopener">{x}</a>'
BCE='https://www.bankingsupervision.europa.eu/press/interviews/date/2026/html/ssm.in261221~7ac61f793e.en.html'
SEC=[
('argent','Votre argent est-il en danger ?',
 '<p>Dans la plupart des cas, non. Il faut distinguer trois situations très différentes.</p>'
 +tb('Panne, vol ou faillite : ce que cela change pour vous',['Situation','Ce qui se passe','Votre protection'],[
 ['La banque est inaccessible','L’argent est toujours sur le compte, mais vous ne pouvez pas le consulter ou l’utiliser pendant un moment.','Attendre le rétablissement et utiliser un autre moyen de paiement.'],
 ['Une opération que vous n’avez pas autorisée apparaît','Un fraudeur a utilisé votre carte ou votre compte.','En principe, la banque rembourse immédiatement, au plus tard à la fin du premier jour ouvrable suivant votre signalement. Elle peut attendre si elle a de bonnes raisons de soupçonner une fraude de votre part et les communique par écrit à la Banque de France. Une négligence grave, qu’elle doit prouver, peut laisser la perte à votre charge. Signalez dès la découverte : au plus tard 13 mois après le débit, et parfois seulement 70 jours si l’argent est parti hors de l’Espace économique européen.'],
 ['La banque fait faillite','Cas exceptionnel, sans rapport avec une simple panne.','Le Fonds de garantie des dépôts et de résolution (FGDR) indemnise jusqu’à 100 000 € par client et par établissement, en 7 jours ouvrables.']])
 +f'<p>Une responsable de la surveillance bancaire de la BCE le dit dans un {L(BCE,"entretien publié le 21 décembre 2026")} : il n’y a pas de raison de craindre que l’argent des clients disparaisse, mais il faut s’attendre à davantage de retards et de perturbations.</p>'
 +'<p><strong>Point de vigilance :</strong> si vous avez validé vous-même un virement sous l’influence d’un escroc, le remboursement est beaucoup moins certain. C’est pour cela que le faux conseiller est le premier danger pendant une panne.</p>'),
('types','Les attaques possibles et ce que vous verrez',
 tb('Cinq scénarios de cyberattaque bancaire',['Attaque','Ce que vous constatez','Ce que vous faites'],[
 ['Saturation des serveurs (déni de service)','Site et application inaccessibles. La carte et les retraits peuvent continuer à fonctionner.','Utilisez la carte physique. N’essayez pas de vous reconnecter par un lien reçu.'],
 ['Rançongiciel ou intrusion dans la banque','Services coupés par précaution, virements en attente, agences ralenties.','Payez autrement, prévenez les créanciers urgents, suivez les annonces officielles.'],
 ['Vol de fonds de la banque','Virements retardés le temps des vérifications.','Ne refaites pas un virement en attente : contrôlez d’abord son statut.'],
 ['Fuite de données (nom, adresse, IBAN)','Rien sur le compte, mais des messages et appels très crédibles les semaines suivantes.','Contrôlez votre compte chaque semaine et contestez tout prélèvement inconnu.'],
 ['Panne d’un prestataire ou du réseau de cartes','Plusieurs banques ou commerces touchés en même temps.','Passez aux espèces et limitez-vous aux achats essentiels.']])
 +'<p>Toutes les coupures ne viennent pas d’une attaque. Une banque peut arrêter un service pour installer une correction de sécurité, et environ 40 % des incidents opérationnels signalés à la BCE sont liés à des prestataires extérieurs.</p>'),
('reel','Ce qui s’est réellement passé en France',
 ul(['<strong>La Banque Postale, 22 décembre 2025.</strong> Une attaque par saturation bloque la banque en ligne et l’application. Les paiements par carte en magasin, les retraits et les opérations en bureau de poste restent possibles, ainsi que les paiements en ligne validés par SMS. Les services reviennent progressivement les 23 et 24 décembre. La Poste indique qu’aucune donnée de client n’a été touchée. '+L('https://www.lapostegroupe.com/en/news/cyberattack-on-22-december','Communiqué de La Poste')+'.',
 '<strong>Fichier des comptes bancaires (FICOBA), janvier-février 2026.</strong> Un accès frauduleux expose les coordonnées d’environ 1,2 million de comptes : IBAN, identité, adresse. Ni les soldes ni les mots de passe n’y figurent. Le risque principal est l’hameçonnage. '+L('https://www.impots.gouv.fr/sites/default/files/media/2_actu/home/2026/faq_ficoba.pdf','Questions-réponses de la DGFiP')+'.',
 '<strong>Crédit Mutuel Arkéa, novembre 2026.</strong> Une cyberattaque permet des opérations frauduleuses. Le groupe annonce que les avoirs des clients ne sont pas touchés et que certains virements ont été exécutés en différé. '+L('https://www.actusnews.com/news/101241-04112026-communique-le-credit-mutuel-arkea-confirme-avoir-ete-victime-dune-cyberattaque.pdf','Communiqué du 4 novembre 2026')+'.'])
 +'<p><strong>La leçon :</strong> dans ces trois cas, l’argent des clients n’a pas disparu. Une carte physique, un peu d’espèces et la méfiance face aux appels suffisent à passer la plupart de ces incidents.</p>'),
('heures','Que faire, heure par heure',
 '<h3>Les 10 premières minutes</h3>'+ul(['Vérifiez votre connexion avec un autre site : la panne vient peut-être de votre réseau.','Ouvrez le site de votre banque en tapant vous-même son adresse, ou appelez le numéro au dos de votre carte.','N’utilisez aucun lien reçu par SMS, courriel ou messagerie.','Comptez vos espèces et repérez votre seconde carte.'],'ol')
 +'<h3>La première journée</h3>'+ul(['Limitez-vous aux achats utiles : nourriture, médicaments, transport.','Notez chaque paiement (date, montant, commerçant) et gardez les tickets.','Si un paiement affiche une erreur, demandez au commerçant de vérifier avant de recommencer.','Un loyer, une facture ou un salaire attendu ? Prévenez par écrit la personne concernée et gardez une capture de l’erreur.','Carte perdue, volée ou paiement par carte inconnu : faites opposition tout de suite, même si l’application est coupée. Serveur interbancaire : <a href="tel:0892705705">0 892 705 705</a> (24 h/24, numéro surtaxé).','Virement ou prélèvement inconnu : l’opposition à la carte ne suffit pas. Appelez la banque pour contester l’opération, bloquer cet émetteur et sécuriser votre accès.'],'ol')
 +'<h3>Deux ou trois jours</h3>'+ul(['Répartissez les espèces du foyer : une enveloppe par jour.','Allez en agence si elle est ouverte, avec une pièce d’identité et un RIB papier.','Demandez au pharmacien, au commerçant ou au bailleur s’il accepte un règlement différé : il n’y est pas obligé.','Aidez un voisin âgé ou isolé : il est la cible préférée des faux conseillers.'])
 +'<h3>Au retour du service</h3>'+ul(['Comparez vos tickets avec votre relevé : doublons, montants faux, opérations inconnues.','Vérifiez que loyer, salaire et prélèvements sont bien passés.','Signalez toute anomalie à la banque par écrit et notez la date.','Demandez l’annulation des frais d’incident causés par la panne. La banque examinera votre demande, sans garantie.','Contrôlez votre compte chaque semaine pendant au moins deux mois.'])),
('faux-conseiller','Le vrai danger : le faux conseiller qui profite de la panne',
 '<p>Dès qu’une attaque est annoncée, des escrocs appellent en se faisant passer pour la banque. Ils peuvent connaître votre nom, votre adresse et votre IBAN, et afficher le vrai numéro de votre agence.</p>'
 +tb('Reconnaître l’escroc',['Ce qu’il dit','Ce qu’il faut comprendre'],[
 ['« Votre compte est piraté, validez pour bloquer »','Valider peut déclencher un paiement. Pour bloquer une fraude, on ne vous demande pas de confirmer un achat.'],
 ['« Virez votre argent sur un compte de sécurité »','Ce compte n’existe pas. C’est celui de l’escroc.'],
 ['« Lisez-moi le code reçu par SMS »','Aucune banque ne le demande.'],
 ['« Un coursier vient chercher votre carte »','Une banque ne récupère jamais une carte à domicile.'],
 ['« Restez en ligne, ne parlez à personne »','C’est une technique d’isolement. Raccrochez.']])
 +'<p><strong>La règle qui marche :</strong> raccrochez, puis appelez aussitôt vous-même le numéro inscrit au dos de votre carte, si possible depuis un autre téléphone.</p>'
 +'<h3>Vous avez validé, donné un code ou vos identifiants ?</h3>'+ul(['Appelez la banque immédiatement. Pour un virement, demandez sa suspension ou, s’il est parti, le <strong>retour des fonds</strong> (« recall ») pour fraude. Chaque heure compte, mais le résultat n’est pas garanti.','Changez votre mot de passe bancaire depuis un appareil sûr. Si vous n’y arrivez pas, demandez à la banque de bloquer l’accès.','Vérifiez les bénéficiaires ajoutés et les virements programmés.','Gardez les preuves (numéro, messages, captures), demandez de l’aide sur '+L('https://17cyber.gouv.fr/','17cyber.gouv.fr')+' et déposez plainte.','Contestez par écrit les opérations que vous n’avez pas voulues, même si la banque répond que vous les avez validées.'],'ol')
 +'<p>Source : '+L('https://www.banque-france.fr/fr/foire-aux-questions-les-incidents-et-litiges-relatifs-aux-virements-sepa','Banque de France, incidents et litiges sur les virements')+'.</p>'
 +'<p>Depuis octobre 2025, votre banque compare le nom et l’IBAN du bénéficiaire avant chaque virement en euros. Si la correspondance est partielle, absente ou impossible à vérifier, arrêtez-vous et appelez le bénéficiaire à un numéro que vous connaissiez déjà. Une correspondance exacte ne prouve pas que la demande est honnête.</p>'),
('preparer','Se préparer en trois étapes','<h3>Ce soir, 30 minutes</h3>'
 +ul(['Écrivez sur papier : numéro de votre banque, numéro d’opposition, numéros de compte de vos proches utiles, adresse de l’agence.','Imprimez un RIB et votre dernier relevé.','Vérifiez que vous connaissez le code de votre carte physique : beaucoup ne paient plus qu’avec le téléphone.','Activez les alertes de votre banque pour chaque paiement et chaque virement.'])
 +'<h3>Ce mois-ci</h3>'+ul(['Mettez de côté un peu d’espèces en petites coupures, petit à petit. Repères étrangers pour environ 72 heures : 70 € par adulte et 30 € par enfant aux Pays-Bas, environ 100 € par personne en Autriche. <a href="argent-liquide-kit-urgence.html#bce">Le détail des conseils et le calcul par foyer</a>.','Ayez un second moyen de paiement dans une autre banque : deux cartes de la même banque tombent en panne ensemble.','Gardez une petite somme sur ce second compte, de quoi vivre une semaine.','Fixez avec vos proches un mot de passe familial contre les appels frauduleux.'])
 +'<h3>Deux fois par an</h3>'+ul(['Payez une journée entière sans téléphone, avec la carte physique puis en espèces.','Recomptez les espèces et mettez à jour la fiche papier.','Vérifiez la date de validité de la seconde carte.','Supprimez les bénéficiaires que vous n’utilisez plus et relisez la liste des organismes autorisés à prélever. Avant d’en retirer un, vérifiez que le contrat est bien terminé.'])
 +'<p>Cas particuliers : si vous percevez une aide ou une pension sur un seul compte, si vous gérez l’argent d’un parent ou si vous êtes en découvert, demandez à l’avance à votre banque quelle solution de secours elle propose.</p>'),
('fiche','La fiche à recopier et à garder avec vos papiers',
 ul(['☐ Ma banque : … Téléphone : …','☐ Opposition de ma banque : … Serveur interbancaire : 0 892 705 705','☐ Seconde banque : … Téléphone : …','☐ Espèces du foyer : … € Vérifiées le : …','☐ Loyer ou crédit : montant …, date …, contact …','☐ Personne de confiance à appeler : …','☐ Rappel : je ne donne aucun code, je raccroche et je rappelle.'])
 +'<p>N’écrivez jamais sur cette fiche un code secret, un mot de passe ou le numéro complet de votre carte.</p>'),
('banques','Ce que font les banques et les autorités',
 '<p>Les banques européennes doivent respecter un règlement sur la résistance informatique, appelé DORA et applicable depuis janvier 2025 : tests de sécurité, contrôle des prestataires et déclaration rapide des incidents majeurs.</p>'
 +ul(['En 2024, la BCE a soumis 109 banques à un exercice de cyberattaque. Bilan : des plans existent, mais des progrès restent nécessaires. '+L('https://www.bankingsupervision.europa.eu/press/pr/date/2024/html/ssm.pr240726~06d5776a02.fr.html','Résultats')+'.',
 'Le 19 novembre 2026, plus de 1 600 participants de la place financière française ont simulé l’arrêt simultané d’outils essentiels dans plusieurs grands établissements. '+L('https://www.banque-france.fr/fr/communiques-de-presse/le-groupe-de-place-robustesse-organise-avec-succes-un-exercice-de-gestion-de-crise-lie-aux-modeles','Banque de France')+'.',
 f'En 2026, les banques ont signalé 90 cyberincidents à la BCE, contre 45 l’année précédente. {L(BCE,"Entretien de la BCE")}.'])
 +'<p>Une banque attaquée doit garder un service de secours pour les paiements les plus critiques. Cela ne garantit pas que votre application fonctionnera.</p>'),
]
FAQ=[
('Puis-je perdre mon argent si ma banque est piratée ?','Une panne ou une attaque ne vide pas les comptes : l’argent reste dû par la banque. Une opération que vous n’avez pas autorisée doit en principe être remboursée si vous la signalez sans tarder, au plus tard 13 mois après le débit (délai plus court hors d’Europe). En cas de faillite, le FGDR couvre jusqu’à 100 000 € par client et par établissement.'),
('Ma carte fonctionne-t-elle si l’application de la banque est en panne ?','Souvent, mais pas toujours. Lors de l’attaque de décembre 2025, les clients de La Banque Postale pouvaient encore payer par carte en magasin et retirer des billets. Une panne du réseau de cartes ou du courant peut en revanche tout bloquer.'),
('Faut-il retirer tout son argent en cas de cyberattaque ?','Non. Des retraits massifs vident les distributeurs et une grosse somme à la maison expose au vol. Constituez à l’avance une petite réserve, sans urgence.'),
('Combien d’espèces garder chez soi ?','Aucun montant officiel n’existe en France. Une étude de la BCE cite les autorités néerlandaises, autrichiennes et finlandaises, qui suggèrent environ 70 à 100 € par personne ou de quoi couvrir 72 heures de besoins essentiels.'),
('Mon virement est bloqué, dois-je le refaire ?','Pas tout de suite. Attendez le rétablissement et vérifiez son statut : sinon, il risque de partir deux fois. Prévenez le destinataire par écrit et gardez une preuve.'),
('Mon IBAN a fuité, dois-je changer de banque ?','Non, selon la DGFiP. Un IBAN seul ne permet pas de consulter le compte. Contrôlez vos opérations au moins une fois par semaine et contestez tout prélèvement que vous n’avez pas autorisé.'),
]
i=t.index('<main id="contenu">');j=t.index('</div></main>')
head,foot=t[:i],t[j:]
tail=re.search(r'<div class="cta-box noprint">.*?</div>',t[:j],re.S).group(0)
pre=t[t.index('<section id="faq"'):t.index('<section id="voir-aussi"')];pre=pre[pre.index('</section>')+10:]
hi=re.search(r'<title>.*?</title>',head).group(0)
oldT=html.unescape(hi[7:-8]);oldD=re.search(r'<meta name="description" content="([^"]*)"',head).group(1);oldH=re.sub('<[^>]+>','',re.search(r'<h1>(.*?)</h1>',t).group(1))
head=head.replace(oldT,T).replace(oldD,D).replace(SRC+'.html',S+'.html')
head=re.sub(r'(name="keywords" content=")[^"]*','\\1cyberattaque banque, banque piratée que faire, application bancaire en panne, argent liquide cyberattaque, faux conseiller bancaire',head)
IMG=f'https://tousprets.fr/img/photos/{SRC}-guide.jpg';ALT='Client payant en espèces à la boulangerie, terminal de paiement éteint'
ld={"@context":"https://schema.org","@graph":[{"@type":"Article","headline":H,"description":D,"inLanguage":"fr-FR","author":{"@type":"Organization","name":"Tous prêts","url":"https://tousprets.fr/"},"publisher":{"@type":"Organization","name":"Tous prêts","logo":{"@type":"ImageObject","url":"https://tousprets.fr/icon-512.png"}},"datePublished":"2026-12-23","dateModified":"2026-12-23","mainEntityOfPage":f"https://tousprets.fr/{S}.html","image":{"@type":"ImageObject","url":IMG,"contentUrl":IMG,"width":960,"height":540,"caption":ALT,"creditText":"Tous prêts (illustration générée par IA)"},"speakable":{"@type":"SpeakableSpecification","cssSelector":["h1",".lead"]},"isAccessibleForFree":True},
{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Tous prêts","item":"https://tousprets.fr/"},{"@type":"ListItem","position":2,"name":H,"item":f"https://tousprets.fr/{S}.html"}]},
{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]}
head=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>',head,count=1,flags=re.S)
fig=re.search(r'<figure class="hero-img.*?</figure>',t,re.S).group(0)
m='<main id="contenu"><div class="hero"><div class="wrap">\n<div class="crumbs"><a href="./">Tous prêts</a> › <a href="cyberattaque-que-faire.html">Cyberattaque</a> › Cyberattaque d’une banque</div>\n<span class="emoji" aria-hidden="true">🏦</span>\n<h1>'+H+'</h1>\n<p class="lead">'+LEAD+'</p>\n<div class="meta"><span>Mis à jour le 23 décembre 2026</span><span>Sources : Banque centrale européenne ; Banque de France ; ministère de l’Économie (garantie des dépôts, opposition, vérification du bénéficiaire) ; DGFiP ; Service Public ; Code monétaire et financier (articles L133-18 à L133-24) ; communiqués de La Poste et du Crédit Mutuel Arkéa</span></div>\n</div></div>\n<div class="wrap"><section class="essentiel" aria-labelledby="ess-t"><h2 id="ess-t">L\'essentiel</h2><div class="v14-ess-g"><div class="v14-do"><h3>Ce qu’il faut faire</h3>'+ul(DO,'ol')+'</div><div class="v14-no"><h3>Ce qu’il ne faut pas faire</h3>'+ul(DONT)+'</div></div><p class="v14-src">Résumé de cette fiche ; en danger immédiat, appelez le <a href="tel:112">112</a>. <a href="sources.html">Notre méthode</a></p></section>'
m+='<nav class="toc" aria-label="Sommaire"><strong>Sommaire</strong><ol><li><a href="#ess-t">L\'essentiel</a></li>'+''.join(f'<li><a href="#{a}">{b}</a></li>' for a,b,_ in SEC)+'<li><a href="#faq">Questions fréquentes</a></li></ol></nav>\n'
for n,(a,b,c) in enumerate(SEC):
    m+=f'<section id="{a}" aria-labelledby="{a}-t"><h2 id="{a}-t">{b}</h2>{c}</section>\n'
    if n==0: m+=fig+'\n'
m+='<section id="faq" class="faq" aria-labelledby="faq-t"><h2 id="faq-t">Questions fréquentes</h2>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)+'</section>'
m+='<p class="v14-src">Informations pratiques, sans valeur de conseil juridique ou financier. Suivez en priorité les consignes de votre banque et des autorités.</p>'+pre
REL=[('panne-paiements-bancaires-droits-solutions','Cartes et paiements en panne : droits et solutions'),('argent-liquide-kit-urgence','Argent liquide : combien garder et où le ranger'),('dangers-cyberattaques-consequences','Cyberattaque massive : dangers et conséquences, heure par heure'),('cyberattaque-particulier-premiers-reflexes','Victime d’une cyberattaque : les 10 premiers réflexes'),('se-proteger-cyberattaques-avant-crise','Se protéger des cyberattaques avant une crise'),('demarches-administratives-argent-sans-internet','Démarches et argent sans internet')]
m+='<section id="voir-aussi" aria-labelledby="voir-aussi-t"><h2 id="voir-aussi-t">À lire aussi</h2><ul>'+''.join(f'<li><a href="{a}.html">{b}</a></li>' for a,b in REL)+'</ul></section>\n'+tail+'\n'
f2=foot
open(S+'.html','w').write(head+m+f2)
for bad in (oldH,): print('reste ancien titre:',(head+m).count(bad))
# index, sitemap, catalogue
ix=json.load(open('search-index.json'));ref=[x for x in ix if x['u']==SRC+'.html'][0]
e=dict(ref);e.update(u=S+'.html',t=H,d=D,k=' '.join(q for q,_ in FAQ))
ix=[x for x in ix if x['u']!=S+'.html'];ix.insert(ix.index(ref),e);json.dump(ix,open('search-index.json','w'),ensure_ascii=False,separators=(',',':'))
x=open('sitemap.xml').read()
if S not in x: x=x.replace('</urlset>',f'  <url><loc>https://tousprets.fr/{S}.html</loc><lastmod>2026-12-23</lastmod><image:image><image:loc>{IMG}</image:loc></image:image></url>\n</urlset>');open('sitemap.xml','w').write(x)
g=open('tous-les-guides.html').read()
if S not in g:
    c=re.search(r'<a class="gcard" href="'+SRC+r'\.html".*?</a>',g,re.S).group(0)
    n=re.sub(r'<strong>.*?</strong>','<strong>Cyberattaque de votre banque</strong>',c.replace(SRC,S));g=g.replace(c,n+c,1);open('tous-les-guides.html','w').write(g);print(n)
