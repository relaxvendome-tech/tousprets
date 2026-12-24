#!/usr/bin/env python3
"""audit_axe.py AXE_MIN_JS [NOMBRE] : audit d'accessibilité (WCAG 2.2 AA et bonnes pratiques) avec axe-core, sur l'accueil, l'appli et un tirage de guides.
Préparer : npm i axe-core (dans un dossier à part) ; pip install playwright. Exemple : python3 _outils/audit_axe.py ../axe/node_modules/axe-core/axe.min.js 25
Le 24 décembre 2026 : aucun défaut sur 33 pages, en 390 et 1 280 pixels, mode clair et mode sombre."""
import subprocess,time,collections,os,sys,re,glob,random
from playwright.sync_api import sync_playwright

ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..')); G=[f.split('/')[-1] for f in glob.glob(ROOT+'/*.html')]
srv=subprocess.Popen(['python3','-m','http.server','8126','-d',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
P=["index.html","index.html#screen-prep","urgence.html"]+random.sample(G,int(sys.argv[2]) if len(sys.argv)>2 else 14)
V=collections.defaultdict(lambda:[0,set(),'',''])
try:
    with sync_playwright() as p:
        b=p.chromium.launch(); src=open(sys.argv[1]).read()
        for w in (390,1280):
            c=b.new_context(viewport={'width':w,'height':900},service_workers='block',color_scheme='light' if w==390 else 'dark'); g=c.new_page()
            g.route(re.compile(r'^https?://(?!localhost)'),lambda r:r.abort())
            for u in P:
                g.goto('http://localhost:8126/'+u,wait_until='load'); g.wait_for_timeout(350); g.evaluate(src)
                r=g.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice'],resultTypes:['violations']}).then(r=>r.violations.map(v=>({id:v.id,i:v.impact,h:v.help,n:v.nodes.length,t:v.nodes.slice(0,2).map(n=>n.html.slice(0,150)+' || '+(n.failureSummary||'').replace(/\\s+/g,' ').slice(0,170))})))")
                for v in r: x=V[(v['id'],v['i'])]; x[0]+=v['n']; x[1].add('%s@%d'%(u,w)); x[2]=x[2] or v['h']; x[3]=x[3] or v['t'][0]
        b.close()
finally: srv.kill()
for (k,i),x in sorted(V.items(),key=lambda z:-len(z[1][1])): print(i,k,'|',x[2],'|',x[0],'éléments,',len(x[1]),'pages |',sorted(x[1])[:3],'\n    ',x[3][:330])
print(len(P),'pages testées en deux largeurs')
