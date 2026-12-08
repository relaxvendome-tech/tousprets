"""Insère l'encadré « L'essentiel » (faire / éviter) généré par DeepSeek à partir du texte de chaque page, avant le sommaire."""
import json,re,html,os,sys
E=json.load(open(sys.argv[1]))
n=0
for s,v in E.items():
    f=s+'.html'
    if not os.path.exists(f): continue
    t=open(f,encoding='utf-8').read()
    if 'class="essentiel"' in t or not v.get('faire'): continue
    e=lambda x:html.escape(x.strip(),quote=False)
    no=''.join(f'<li>{e(x)}</li>' for x in v.get('eviter',[])[:4])
    blk=('<section class="essentiel" aria-labelledby="ess-t"><h2 id="ess-t">L\'essentiel</h2><div class="v14-ess-g"><div class="v14-do"><h3>Ce qu’il faut faire</h3><ol>'
        +''.join(f'<li>{e(x)}</li>' for x in v['faire'][:5])+'</ol></div>'
        +(f'<div class="v14-no"><h3>Ce qu’il ne faut pas faire</h3><ul>{no}</ul></div>' if no else '')
        +'</div><p class="v14-src">Résumé de cette fiche ; en danger immédiat, appelez le <a href="tel:112">112</a>. <a href="sources.html">Notre méthode</a></p></section>')
    k=t.find('<nav class="toc"')
    if k<0: k=t.find('<section id=')
    if k<0: continue
    t=t[:k]+blk+t[k:]
    t=t.replace('<nav class="toc" aria-label="Sommaire"><strong>Sommaire</strong><ol>','<nav class="toc" aria-label="Sommaire"><strong>Sommaire</strong><ol><li><a href="#ess-t">L\'essentiel</a></li>',1)
    open(f,'w',encoding='utf-8').write(t);n+=1
print('essentiels ajoutés',n)
