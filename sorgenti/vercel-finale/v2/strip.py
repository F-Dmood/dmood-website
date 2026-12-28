import re,sys
h=open('../../sito-finale/index.html').read()
CH={'hero':10,'modello':10,'intelligence':3,'adozione':3,'operativo':3}
def blk(h,start):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[start:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0: return start+t.end()
starts=[m for m in re.finditer(r'<div class="slot[^"]*" data-s="(\w+)"',h)]
for m in starts[::-1]:
    k=m.group(1);a=m.start();b=blk(h,a);nx=h.find('<div class="slot',a+10);nx=nx if nx>0 else len(h);b=min(b or nx,nx);n=CH.get(k,1)
    alts=[(a+x.start(),blk(h,a+x.start()),int(x.group(1))) for x in re.finditer(r'<div class="alt[^"]*" data-a="(\d+)"',h[a:b])]
    ch=[x for x in alts if x[2]==n][0]
    alts=[x for x in alts if x[1]<=nx+50000]
    top=[];end=0
    for s,e,i in alts:
        if s>=end: top.append((s,e,i));end=e
    chosen=re.sub(r'class="alt[^"]*"','class="alt on"',h[ch[0]:ch[1]],count=1)
    lvl=[];nxt=1
    for x in alts:
        if x[2]==nxt: lvl.append(x);nxt+=1
    ch=[x for x in lvl if x[2]==n][0]
    chosen=re.sub(r'class="alt[^"]*"','class="alt on"',h[ch[0]:ch[1]],count=1)
    s0=lvl[0][0];e0=lvl[-1][1]
    h=h[:s0]+chosen+h[e0:]
    print(k,n,len(top),len(alts))
open('stripped.html','w').write(h);print(len(h.encode()))
