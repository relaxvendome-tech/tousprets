"""ux_v70 : (1) page urgence.html « Que se passe-t-il ? » légère, sans JS ; (2) dans chaque guide, la photo passe APRÈS la 1re section (gestes d'abord) ; (3) lien « Urgence maintenant » dans le bandeau."""
import re, glob, json, html
R=[('Danger vital',[('arret-cardiaque-massage-defibrillateur','Une personne ne respire plus normalement'),('etouffement-adulte-enfant','Quelqu’un s’étouffe'),('hemorragie-compression-garrot','Quelqu’un saigne beaucoup'),('personne-inconsciente-position-laterale-securite','Personne inconsciente qui respire'),('malaise-cardiaque-avc-reconnaitre','Douleur thoracique, visage paralysé, AVC'),('choc-anaphylactique-adrenaline','Réaction allergique grave'),('brulure-thermique-que-faire','Brûlure'),('traumatisme-cranien-chute','Chute, choc à la tête')]),
('Feu, gaz, fumées',[('incendie-habitation-evacuation','Incendie ou fumée dans le logement'),('feu-casserole-debut-incendie','Feu de casserole, début de feu'),('fuite-gaz-odeur-gaz-que-faire','Odeur de gaz'),('monoxyde-de-carbone-detecteur','Maux de tête à plusieurs, détecteur de CO'),('feu-de-foret-que-faire','Feu de forêt proche'),('accident-industriel-nuage-toxique','Nuage toxique, accident industriel')]),
('Eau, vent, sol',[('inondation-que-faire','Inondation, montée des eaux'),('rupture-barrage-alerte-evacuation','Alerte rupture de barrage'),('tempete-que-faire','Tempête'),('orage-violent-foudre-tornade','Orage violent, foudre, tornade'),('seisme-que-faire','Séisme'),('tsunami-que-faire','Alerte tsunami'),('canicule-que-faire','Forte chaleur')]),
('Alerte et sécurité',[('fr-alert-que-faire','J’ai reçu une alerte FR-Alert / sirène'),('confinement-que-faire','On me demande de me confiner'),('evacuation-domicile-ordre-prefecture','On me demande d’évacuer'),('attaque-terroriste-que-faire','Attaque, tirs, attentat'),('accident-nucleaire-iode','Accident nucléaire, iode'),('personne-disparue-crise','Un proche est introuvable'),('accident-route-que-faire','Accident de la route')]),
('Réseaux coupés',[('black-out-que-faire','Plus d’électricité (black-out)'),('coupure-eau-que-faire','Plus d’eau potable'),('frigo-congelateur-coupure-electricite','Frigo et congélateur sans courant'),('telephone-hors-ligne-applis-cartes-documents','Plus de réseau mobile ni d’internet'),('cyberattaque-particulier-premiers-reflexes','Piratage, cyberattaque')])]
def page():
    t=open('sources.html',encoding='utf-8').read()
    for _,L in R:
        for s,_ in L: assert open(s+'.html') , s
    blocks=''
    for titre,L in R:
        blocks+=f'<h2>{titre}</h2>\n<ul class="tp-urgent-grid">'+''.join(f'<li><a href="/{s}.html">{l}</a></li>' for s,l in L)+'</ul>\n'
    main=('<main id="contenu" class="pg-urgence"><div class="wrap">\n<h1>Que se passe-t-il ?</h1>\n'
      '<p class="tp-urg-lead">Danger immédiat : <strong>appelez les secours</strong>, puis choisissez votre situation. Les consignes des autorités et des secours priment toujours.</p>\n'
      '<p class="tp-calls"><a class="tp-call" href="tel:112">112 · urgence (Europe)</a><a class="tp-call" href="tel:15">15 · SAMU</a><a class="tp-call" href="tel:18">18 · pompiers</a><a class="tp-call" href="tel:17">17 · police</a><a class="tp-call tp-call-s" href="sms:114">114 · SMS (sourds, ou si parler est dangereux)</a></p>\n'
      + blocks +
      '<p>Situation absente ? <a href="/tous-les-guides.html">Tous les guides</a> · <a href="/#recherche">rechercher</a>. Cette page fonctionne hors ligne une fois le site visité.</p>\n'
      '<p class="meta">Tous prêts est un outil d’information citoyenne : il ne remplace ni les secours ni la régulation médicale.</p>\n</div></main>')
    t=re.sub(r'<main.*?</main>',lambda m:main,t,flags=re.S)
    t=re.sub(r'<title>.*?</title>','<title>Urgence : que faire maintenant ? Les bons gestes par situation – Tous prêts</title>',t)
    t=re.sub(r'(<meta name="description" content=")[^"]*','\\1Urgence en cours ? Appelez le 112, 15, 18 ou 17, puis trouvez en 10 secondes la fiche réflexe : arrêt cardiaque, incendie, gaz, inondation, alerte, black-out.',t)
    t=t.replace('sources.html','urgence.html')
    t=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"Urgence : que faire maintenant ?","url":"https://tousprets.fr/urgence.html","inLanguage":"fr-FR","significantLink":[f"https://tousprets.fr/{s}.html" for _,L in R for s,_ in L]},ensure_ascii=False)+'</script>',t,count=1,flags=re.S)
    open('urgence.html','w',encoding='utf-8').write(t)
def photos():
    n=0
    for f in glob.glob('*.html'):
        t=open(f,encoding='utf-8').read()
        m=re.search(r'<figure class="hero-img guide-photo".*?</figure>\s*',t,re.S)
        if not m: continue
        e=t.find('</section>',m.end())
        if e<0 or t.find('<section',m.end())>e: continue
        fig=m.group(0); t2=t[:m.start()]+t[m.end():]; e=t2.find('</section>',m.start())+10
        t2=t2[:e]+'\n'+fig+t2[e:]; open(f,'w',encoding='utf-8').write(t2); n+=1
    print('photos déplacées :',n)
page(); photos()
