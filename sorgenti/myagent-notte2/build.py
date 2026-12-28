# My Agent «Sempre attivo», giro 2 (Fabio, 2026-12-14): stesso layout della prova 7 (orario grande che cambia
# sopra, contatore, compiti svolti) con in più una conversazione prima e/o dopo.
import os,json,re
OUT=os.path.dirname(os.path.abspath(__file__))
MA=os.path.join(OUT,'..','myagent-dieci','build.py')
g={'__file__':MA,'__name__':'lib'}
exec(open(MA).read(),g)
css=g['css'];page=g['page']
def r(cls,t,d): return f'<div class="{cls}" style="--d:{d}">{t}</div>'
SH='<div class="sh"><i></i>My Agent · sempre attivo</div>'
def clock(): return '<div class="clk">'+''.join(f'<span style="--k:{j}">{h}</span>' for j,h in enumerate(['19:00','23:00','03:00','07:00']))+'</div><div class="cnt"><b class="nn"></b><span>attività completate fuori orario</span></div>'
ME1="Per domattina mi servono gli ordini in ritardo e le bozze dei solleciti."
AG1="Ci lavoro stanotte."
AG2="Buongiorno. 6 ordini in ritardo, i solleciti sono pronti da approvare."
ME2="Perfetto, inviali."
def tasks(d0,step=1.4): return ''.join(r('stp',f'<b>✓</b> {t}',d0+j*step) for j,t in enumerate(["212 ordini verificati nell'ERP","6 ritardi individuati","6 solleciti preparati"]))
def V1(): return SH+r('msg',ME1,.2)+r('agm',AG1,1)+clock()+tasks(3.4)
def V2(): return SH+clock()+tasks(1.6)+r('agm',AG2,9.2)+r('msg',ME2,10.2)
def V3(): return SH+r('msg',ME1,.2)+clock()+tasks(3.4)+r('agm',AG2,9.2)
def V4(): return SH+clock()+'<div class="swap">'+r('msg',ME1,.2)+'<div class="sw2">'+tasks(3.2,1.2)+'</div>'+r('agm',AG2,9.2)+'</div>'
V=[("Conversazione prima","La sera la persona chiede, l'agente conferma; poi l'orario corre e i compiti si spuntano.",V1),
("Conversazione dopo","L'orario corre e i compiti si spuntano; alle 07:00 l'agente riferisce e la persona conferma.",V2),
("Prima e dopo","La richiesta in alto, l'orario e i compiti al centro, la risposta del mattino in basso.",V3),
("Sotto l'orario, a turno","L'orario resta fisso in alto; sotto si alternano la richiesta delle 19, i compiti della notte e la risposta delle 7.",V4)]
EXTRA=r'''
.agm{align-self:flex-start;background:#1A3022;color:#EEF2EA;padding:10px 14px;border-radius:14px 14px 14px 4px;max-width:85%;font-weight:500;border:1px solid #2F4D37}
.ma .cd .clk{height:76px}.ma .cd .clk span{font-size:64px}
.swap{position:relative;flex:1;min-height:200px}
.swap>.msg,.swap>.agm,.swap>.sw2{position:absolute;left:0;right:0;top:0}.swap>.msg{left:auto}
.sw2{display:flex;flex-direction:column;gap:10px}
.scr .swap>[style*="--d:0.2"]{animation:w1 12s var(--ease) infinite both!important;animation-delay:0s!important}
@keyframes w1{0%{opacity:0;transform:translateY(10px)}3%,22%{opacity:1;transform:none}25%,100%{opacity:0}}
.scr .sw2 .stp{animation:w2 12s var(--ease) infinite both!important;animation-delay:calc(var(--d)*1s)!important}
@keyframes w2{0%{opacity:0;transform:translateY(10px)}4%{opacity:1;transform:none}}
.scr .sw2 .stp{animation-name:w2b!important}
@keyframes w2b{0%{opacity:0;transform:translateY(10px)}4%,40%{opacity:1;transform:none}100%{opacity:0}}
.scr .swap>.agm{animation:w3 12s var(--ease) infinite both!important;animation-delay:0s!important}
@keyframes w3{0%,74%{opacity:0;transform:translateY(10px)}78%,96%{opacity:1;transform:none}100%{opacity:0}}
'''
css+=EXTRA
VARS=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{page(f)}</div>' for i,(_,_,f) in enumerate(V))
META=json.dumps([[n,d] for n,d,_ in V],ensure_ascii=False)
js=g['js'].replace('myagent-v1/','myagent-notte2-v1/').replace(g['META'],META)
html=open(os.path.join(OUT,'..','myagent-dieci','index.html')).read()
html=re.sub(r'<style>.*?</style>',lambda m:'<style>'+css+'</style>',html,count=1,flags=re.S)
html=re.sub(r'<main>.*?</main>',lambda m:f'<main><div>{g["TOP"]}</div><div class="tgt"></div>{VARS}<div>{g["REST"]}</div></main>',html,count=1,flags=re.S)
html=re.sub(r'<script>.*?</script>',lambda m:'<script>'+js+'</script>',html,count=1,flags=re.S)
html=html.replace('Dmood · My Agent, 10 animazioni','Dmood · My Agent sempre attivo, giro 2')
html=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Quattro varianti della schermata animata di My Agent nella homepage Dmood: orario grande che cambia dalla sera al mattino, contatore e compiti svolti, con una conversazione tra persona e agente prima, dopo o in entrambi i momenti. Si votano dalla barra in basso.">',html,count=1)
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html),html.count('class="vr'))
