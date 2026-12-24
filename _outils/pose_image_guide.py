#!/usr/bin/env python3
"""pose.py slug capture "texte alternatif" : installe une illustration dans un guide (local, sans envoi)."""
import sys,re,os,json,html,datetime
from PIL import Image
R='/home/claude/tousprets/';s,cap,alt=sys.argv[1:4];os.chdir(R)
im=Image.open(cap).convert('RGB');w,h=im.size;assert w>1000,im.size
im=im.crop((8,6,w-8,h-6));w,h=im.size;th=int(w*9/16)
if th<h: im=im.crop((0,(h-th)//2,w,(h-th)//2+th))
else:
    tw=int(h*16/9);im=im.crop(((w-tw)//2,0,(w-tw)//2+tw,h))
im=im.resize((960,540),Image.LANCZOS)
n=f'img/photos/{s}-guide'
im.save(n+'.jpg',quality=82,optimize=True,progressive=True);im.save(n+'.webp',quality=78,method=6)
a=html.escape(alt,quote=True);U=f'https://tousprets.fr/{n}.jpg'
fig=f'<figure class="hero-img guide-photo"><picture><source srcset="{n}.webp" type="image/webp"><img src="{n}.jpg" alt="{a}" width="960" height="540" decoding="async" loading="lazy"></picture><figcaption class="photo-credit">Illustration générée par IA. Tous droits réservés.</figcaption></figure>'
t=open(s+'.html').read();m=re.search(r'<figure class="hero-img[^>]*>.*?</figure>',t,re.S)
if m:
    old=re.search(r'<img[^>]*src="([^"]+)"',m.group(0)).group(1).replace('https://tousprets.fr/','')
    t=t.replace(m.group(0),fig).replace('https://tousprets.fr/'+old,U)
    t=re.sub(r'(<meta (?:property="og|name="twitter):image:alt" content=")[^"]*',lambda k:k.group(1)+a,t)
else:
    e=t.index('<section class="essentiel"');i=t.index('</section>',e)+len('</section>')
    t=t[:i]+'\n'+fig+'\n'+t[i:]
open(s+'.html','w').write(t)
x=open('sitemap.xml').read()
def rep(k):
    b=k.group(0)
    b=re.sub(r'<image:image>.*?</image:image>','',b,count=1,flags=re.S) if m and '-illustration.jpg' in b or m and f'/{s}.jpg' in b else b
    b=re.sub(r'<lastmod>[^<]*',f'<lastmod>{datetime.date.today()}',b)
    return re.sub(r'(</lastmod>)',rf'\1<image:image><image:loc>{U}</image:loc></image:image>',b,count=1) if U not in b else b
x2=re.sub(rf'<url><loc>https://tousprets\.fr/{re.escape(s)}\.html</loc>.*?</url>',rep,x,flags=re.S)
assert x2!=x or U in x,'sitemap';open('sitemap.xml','w').write(x2)  # même photo reposée : le plan du site ne change pas
c=json.load(open('img/photos/credits.json'));c=[k for k in c if k['slug']!=s+'-guide']+[{"slug":s+'-guide',"titre":alt,"auteur":"Tous prêts","licence":"Illustration générée par IA, tous droits réservés","source":"ia","page":"https://tousprets.fr/licence-visuels.html"}]
json.dump(c,open('img/photos/credits.json','w'),ensure_ascii=False,indent=1);print('ok',s,os.path.getsize(n+'.webp'))
import subprocess;subprocess.run([sys.executable,'_outils/balises_images.py'])  # balises IPTC/XMP de la nouvelle image (exiftool requis)
