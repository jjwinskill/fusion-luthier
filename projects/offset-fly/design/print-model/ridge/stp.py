import re,sys
import os; p=os.environ['M09_STEP']  # the M09 body STEP: shop/outbox/2026-12-16/offset-fly_body.step
t=open(p).read(); body=t[t.index('DATA;')+5:]
ents={}
for m in re.finditer(r'#(\d+)=(.*?);\s*(?=#\d+=|ENDSEC)',body,re.S): ents[int(m[1])]=re.sub(r'\s+',' ',m[2]).replace(' ','') if not "'" in m[2] else re.sub(r'\n','',m[2])
def refs(s): return [int(x) for x in re.findall(r'#(\d+)',s)]
if __name__=='__main__':
    print(len(ents))
    from collections import Counter
    print(Counter(re.match(r"\(?([A-Z_0-9]*)",e)[1] for e in ents.values()).most_common(40))
    for i,e in ents.items():
        if e.startswith('ADVANCED_FACE'):
            r=refs(e); s=ents[r[-1]]
            if 'B_SPLINE_SURFACE' in s:
                h=s; net=re.search(r'\(\((.*?)\)\)',h)[0]; rows=net.count('(')-1; n=len(refs(net))
                print(i,'surf',r[-1],h[:40],'rows',rows,'cols',n//rows,'bounds',len(r)-1, h[h.index('))')+2:][:300])
