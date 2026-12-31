# Versione pulita del sito finale per lo zip (Fabio 28/12 15:11): solo le alternative scelte, niente configuratori.
import re,os,json
D=os.path.dirname(os.path.abspath(__file__))
SC={'hero':31,'chisiamo':29,'modello':10,'intelligence':3,'perche':1,'adozione':19,'operativo':25,'clienti':1,'chiusura':17,'footer':2}
h=open(os.path.join(D,'index.html')).read()
def block_end(s,j):
    d=0
    for m in re.finditer(r'<div\b|</div>',s[j:]):
        d+=1 if m.group()!='</div>' else -1
        if d==0: return j+m.end()
for k,a in SC.items():
    i=h.index('<div class="slot" data-s="%s"'%k); e=block_end(h,i)
    slot=h[i:e]; o=slot.index('>')+1; inner=slot[o:-6]; out=[]; p=0; found=0
    while True:
        m=re.compile(r'<div class="alt(?: on)?" data-a="(\d+)"').search(inner,p)
        if not m: out.append(inner[p:]);break
        out.append(inner[p:m.start()]); q=block_end(inner,m.start())
        if int(m.group(1))==a and not found:
            blk=inner[m.start():q]; blk=re.sub(r'^<div class="alt(?: on)?"','<div class="alt on"',blk); out.append(blk); found=1
        p=q
    assert found,(k,a)
    h=h[:i]+slot[:o]+''.join(out)+'</div>'+h[e:]
h=re.sub(r'var D=\{"hero": 31[^}]*\}','var D='+json.dumps(SC),h)
h=re.sub(r'<meta name="claude:search"[^>]*>\n?','',h)
HIDE='<style>#mb,.mqs-tab,.mqs-menu,.mqs-m,[class^="mqs-"],#sb,#fxsw,#bxsw,.st-btn,.pz-btn{display:none!important}</style>'
h=h.replace('</head>',HIDE+'</head>',1)
# tema e interventi premium salvati nel db: qui non c'è il db, li fissiamo
PZ='pz2 pz3 pz4 pz5 pz6 pz8 pz9 pz11 pz17 pz19'
h=h.replace('<html lang="it">','<html lang="it" class="nr tw3 '+PZ+'">',1)
h=h.replace('<head><meta charset="utf-8">','<head><meta charset="utf-8"><script>try{localStorage.setItem("sf-tema",JSON.stringify({c:"nr",d:0,t:3,i:11}))}catch(e){}</script>',1)
h=h.replace('</body>','<script>(function(){var c="nr tw3 '+PZ+'".split(" ");function f(){c.forEach(function(x){document.documentElement.classList.add(x)})}f();addEventListener("load",f);setTimeout(f,800);setTimeout(f,2500)})();</script></body>',1)
# nome della pagina e anteprima di condivisione (Fabio 28/12 18:21: descrizione «Dmood AI Business Engineering»)
import re as _re
TIT='Dmood · Il modello AI First';DES='Dmood AI Business Engineering'
h=_re.sub(r'<title>[^<]*</title>','<title>'+TIT+'</title><meta name="description" content="'+DES+'"><meta property="og:type" content="website"><meta property="og:title" content="'+TIT+'"><meta property="og:description" content="'+DES+'"><meta property="og:site_name" content="Dmood"><meta name="twitter:card" content="summary">',h,count=1)
# Fabio 31/12/2026: «Cos'è il modello AI First?» con quattro blocchi e modali chiare, tolta «Come operiamo» (tre-livelli/build6.py)
import sys as _s;_s.path.insert(0,'/mnt/project-files/sito-ai-first/tre-livelli');import build6 as _b6;h=_b6.applica(h)
open(os.path.join(D,'..','sito-pulito','index.html'),'w').write(h)
print('pulito',len(h.encode()))
