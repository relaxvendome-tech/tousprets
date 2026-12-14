#!/usr/bin/env python3
"""Génère flux.xml (RSS 2.0) : les 30 guides les plus récemment mis à jour, d'après sitemap.xml."""
import re,html,os,sys
from email.utils import format_datetime
from datetime import datetime,timezone
R=sys.argv[1] if len(sys.argv)>1 else '.'
sm=open(os.path.join(R,'sitemap.xml'),encoding='utf-8').read()
items=re.findall(r'<loc>https://tousprets\.fr/([^<]*\.html)</loc>\s*<lastmod>([^<]+)</lastmod>',sm)
skip={'mentions-legales.html','confidentialite.html','licence-visuels.html','cgu.html'}
items=sorted([i for i in items if i[0] not in skip],key=lambda x:x[1],reverse=True)[:30]
out=[]
for f,d in items:
    p=os.path.join(R,f)
    if not os.path.exists(p): continue
    s=open(p,encoding='utf-8').read()
    t=re.search(r'<title>(.*?)</title>',s,re.S); m=re.search(r'name="description" content="(.*?)"',s)
    dt=datetime.fromisoformat(d[:10]).replace(tzinfo=timezone.utc)
    u='https://tousprets.fr/'+f
    out.append(f'<item><title>{html.escape(html.unescape(t.group(1).strip()))}</title><link>{u}</link><guid>{u}#{d[:10]}</guid><pubDate>{format_datetime(dt)}</pubDate><description>{html.escape(html.unescape(m.group(1))) if m else ""}</description></item>')
now=format_datetime(datetime.now(timezone.utc))
x=f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Tous prêts – nouveaux guides et mises à jour</title><link>https://tousprets.fr/</link><atom:link href="https://tousprets.fr/flux.xml" rel="self" type="application/rss+xml"/><description>Guides citoyens de préparation aux crises, ajoutés ou mis à jour. Site indépendant, non officiel. Sans inscription ni collecte de données.</description><language>fr-FR</language><copyright>Tous droits réservés – Tous prêts</copyright><lastBuildDate>{now}</lastBuildDate>
{chr(10).join(out)}
</channel></rss>
'''
open(os.path.join(R,'flux.xml'),'w',encoding='utf-8').write(x); print(len(out),'articles')
