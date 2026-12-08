"""dedup_v72 : supprime les phrases répétées (>50 car.) dans un même paragraphe ou élément de liste, quel que soit l'encodage de l'apostrophe. Lancé automatiquement à la fin de revue_v65."""
import glob,re,html
def nz(x): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',x)).replace('’',"'")).strip()
def main():
    rm=0
    rx0=re.compile(r'([A-ZÀ-Ý][^<>]{60,600}?[.!?])(\s+\1)+')
    for f in glob.glob('*.html'):
        t=open(f,encoding='utf-8').read();o=t;t=rx0.sub(r'\1',t)
        def fix(m):
            nonlocal rm
            parts=re.split(r'(?<=[.!?])(\s+)',m.group(2));out=[];seen=set();skip=False
            for p in parts:
                if p=='' or p.isspace():
                    if not skip: out.append(p)
                    skip=False;continue
                k=nz(p)
                if len(k)>50 and k in seen and '<' not in p: rm+=1;skip=True;continue
                seen.add(k);out.append(p)
            return m.group(1)+''.join(out).rstrip()+m.group(3)
        t=re.sub(r'(<(?:p|li)(?=[\s>])[^>]*>)(.*?)(</(?:p|li)>)',fix,t,flags=re.S)
        if t!=o: open(f,'w',encoding='utf-8').write(t)
    print('doublons retirés :',rm)
if __name__=='__main__': main()
