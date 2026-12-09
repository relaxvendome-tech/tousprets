import os,re,json,glob,html
from PIL import Image
R='/home/claude/tousprets';INC=R+'/_incoming'
alts=json.load(open('/home/claude/tousprets/_outils/alts_images_ia.json'))
cred=json.load(open(R+'/img/photos/credits.json'))
pages={p:open(p).read() for p in glob.glob(R+'/*.html')}

def fixld(u,slug,alt):
    def rep(m):
        return ('{"@type": "ImageObject", "url": "https://tousprets.fr/img/photos/%s.jpg", "contentUrl": "https://tousprets.fr/img/photos/%s.jpg", "width": 960, "height": 540, "caption": "%s", "creditText": "Tous prêts (illustration générée par IA)", "copyrightNotice": "© Tous prêts"}' % (slug,slug,alt.replace('"','\\"')))
    return re.sub(r'\{"@type": "ImageObject", "url": "https://tousprets\.fr/img/photos/'+re.escape(slug)+r'\.jpg"[^{}]*(?:\{[^{}]*\}[^{}]*)*\}',rep,u)
done=[]
for f in sorted(glob.glob(INC+'/*.jpg')):
    slug=os.path.basename(f)[:-4]
    if slug not in alts: print('skip',slug);continue
    im=Image.open(f).convert('RGB');w,h=im.size;th=int(w*9/16)
    if th<h: im=im.crop((0,(h-th)//2,w,(h-th)//2+th))
    im=im.resize((960,540),Image.LANCZOS)
    im.save(f'{R}/img/photos/{slug}.jpg',quality=82,optimize=True,progressive=True)
    im.save(f'{R}/img/photos/{slug}.webp',quality=78,method=6)
    alt=html.escape(alts[slug],quote=True)
    t=pages[R+'/'+slug+'.html']
    m=re.search(r'<figure class="hero-img guide-photo"><img src="(https://upload\.wikimedia\.org/[^"]+)".*?</figure>',t,re.S)
    if not m: print('nofig',slug);continue
    old=m.group(1);key=re.sub(r'/\d+px-','/',old).rsplit('/',1)[0]
    fig=f'<figure class="hero-img guide-photo"><picture><source srcset="img/photos/{slug}.webp" type="image/webp"><img src="img/photos/{slug}.jpg" alt="{alt}" width="960" height="540" fetchpriority="high" decoding="async"></picture></figure>'
    t=t.replace(m.group(0),fig)
    pages[R+'/'+slug+'.html']=t
    for p,tt in pages.items():
        u=re.sub(re.escape(key)+r'/\d+px-[^"\s)]+',f'https://tousprets.fr/img/photos/{slug}.jpg',tt)
        u=u.replace(old,f'https://tousprets.fr/img/photos/{slug}.jpg')
        if p==R+'/'+slug+'.html':
            u=fixld(u,slug,alts[slug])
            u=re.sub(r'(<meta (?:property="og|name="twitter):image:alt" content=")[^"]*(">)',lambda x:x.group(1)+alt+x.group(2),u)
        pages[p]=u
    cred=[c for c in cred if c['slug']!=slug]+[{"slug":slug,"titre":alts[slug],"auteur":"Tous prêts","licence":"Illustration générée par IA (ChatGPT), tous droits réservés","source":"ia","page":"https://tousprets.fr/licence-visuels.html"}]
    os.remove(f);done.append(slug)
for p,t in pages.items():
    if open(p).read()!=t: open(p,'w').write(t)
json.dump(cred,open(R+'/img/photos/credits.json','w'),ensure_ascii=False,indent=1)
print(done)
