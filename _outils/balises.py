#!/usr/bin/env python3
"""balises.py : repère les balises HTML mal fermées dans les pages (utilisé par controle.py). Usage direct : python3 _outils/balises.py"""
import glob, os, re
from html.parser import HTMLParser
S=('h2','h3','div','span','section','ul','ol','li','p','table','a','strong','main','article')
class V(HTMLParser):
    def __init__(s,t): super().__init__(convert_charrefs=True); s.p=[]; s.e=[]; s.l=[0]; [s.l.append(s.l[-1]+len(x)+1) for x in t.split('\n')]
    def pos(s): l,c=s.getpos(); return s.l[l-1]+c
    def handle_starttag(s,t,a):
        if t in S:
            if t in ('div','ul','ol','h2','h3','section','table','p') and s.p and s.p[-1][0]=='p': s.p.pop()
            if t=='li' and s.p and s.p[-1][0]=='li': s.p.pop()
            s.p.append((t,s.pos()))
    def handle_endtag(s,t):
        if t not in S: return
        n=[x[0] for x in s.p]
        if t in n:
            while s.p and s.p[-1][0]!=t:
                x=s.p.pop()
                if x[0] not in ('p','li'): s.e.append(('non fermé <%s>'%x[0],x[1]))
            s.p.pop()
        else: s.e.append(('fermeture seule </%s>'%t,s.pos()))
def verifier(t):
    u=re.sub(r'<(script|style|svg)\b.*?</\1>',lambda m:re.sub(r'[^\n]',' ',m.group(0)),t,flags=re.S); v=V(u); v.feed(u); return v.e
if __name__=='__main__':
    n=0
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '*.html'))):
        t=open(f,encoding='utf-8').read(); e=verifier(t)
        if e:
            n+=1; print(f.split('/')[-1])
            for k,p in e[:4]: print('   ',k,repr(t[max(0,p-170):p+130]))
    print(n,'page(s) à réparer')
