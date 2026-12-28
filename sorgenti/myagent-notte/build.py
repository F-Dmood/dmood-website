# My Agent «Sempre attivo» (scelto da Fabio, 2026-12-14): varianti con racconto in tre momenti:
# la sera la persona parla con l'agente, di notte l'agente lavora, al mattino l'agente le riparla.
import os,json,re
OUT=os.path.dirname(os.path.abspath(__file__))
MA=os.path.join(OUT,'..','myagent-dieci','build.py')
g={'__file__':MA,'__name__':'lib'}
exec(open(MA).read(),g)
css=g['css'];page=g['page']
def a(cls,t,d,k=None): return f'<div class="{cls}" style="--d:{d}{"" if k is None else f";--k:{k}"}">{t}</div>'
ME1="Per domattina mi servono gli ordini in ritardo e le bozze dei solleciti."
AG1="Ci lavoro stanotte. Sarà tutto pronto per le 8:00."
AG2="Buongiorno. Ho trovato 6 ordini in ritardo e preparato i solleciti."
ME2="Perfetto, inviali pure."
TASKS=["212 ordini verificati nell'ERP","6 ritardi individuati","6 solleciti preparati"]
def SH(t='attivo'): return f'<div class="sh"><i></i>My Agent · {t}</div>'
def clock(): return '<div class="clk2">'+''.join(f'<span style="--j:{j}">{h}</span>' for j,h in enumerate(['22:00','01:00','04:00','06:30']))+'</div>'
def sera(k=0): return f'<div class="ph" style="--k:{k}"><p class="tm">Sera · 18:40</p>'+a('msg',ME1,.3,k)+a('agm',AG1,1.4,k)+'</div>'
def notte(k=1): return f'<div class="ph nt2" style="--k:{k}"><p class="tm">Notte</p>{clock()}<div class="cnt"><b class="nn2"></b><span>attività completate</span></div>'+''.join(a('stp',f'<b>✓</b> {t}',.8+j*1,k) for j,t in enumerate(TASKS))+'</div>'
def matt(k=2): return f'<div class="ph" style="--k:{k}"><p class="tm">Mattina · 07:55</p>'+a('agm',AG2,.3,k)+a('acts2','<u>Rivedi i solleciti</u><u class="on">Invia tutti</u>',1.3,k)+a('msg',ME2,2.6,k)+'</div>'
def scenes(): return '<div class="phs">'+sera()+notte()+matt()+'</div>'
def V1(): return SH()+scenes()
def V2():
    return SH()+'<div class="cc">'+a('tm2','18:40',0)+a('msg',ME1,.3)+a('agm',AG1,1)+a('nband','<span>☾ Notte</span><b>14 attività svolte</b><i></i>',2)+a('tm2','07:55',3.6)+a('agm',AG2,3.8)+a('msg',ME2,5)+'</div>'
def V3():
    rows=[('18:40','<div class="msg">'+ME1+'</div><div class="agm">'+AG1+'</div>'),('23:00','<div class="stp"><b>✓</b> '+TASKS[0]+'</div>'),('03:00','<div class="stp"><b>✓</b> '+TASKS[1]+' · '+TASKS[2]+'</div>'),('07:55','<div class="agm">'+AG2+'</div><div class="msg">'+ME2+'</div>')]
    return SH()+'<div class="tl2"><span class="rail"></span>'+''.join(f'<div class="tr2" style="--d:{j*1.6}"><b>{t}</b><div>{c}</div></div>' for j,(t,c) in enumerate(rows))+'</div>'
def V4(): return SH()+'<div class="sky"><span class="sun"></span><span class="moon"></span><span class="stars"></span></div>'+scenes()
def V5(): return SH()+'<div class="dial"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44"/><g class="hand"><line x1="50" y1="50" x2="50" y2="14"/></g><circle cx="50" cy="50" r="3"/></svg><div class="dl">'+''.join(f'<span style="--k:{k}">{t}</span>' for k,t in enumerate(['Sera · conversazione','Notte · al lavoro','Mattina · aggiornamento']))+'</div></div>'+scenes()
def V6(): return SH()+'<div class="day"><div class="bar"><i></i></div><div class="dlb"><span>18:00</span><span>Sera</span><span>Notte</span><span>Mattina</span><span>08:00</span></div></div>'+scenes()
V=[("Tre scene","Sera: la persona scrive all'agente. Notte: orologio, contatore e compiti. Mattina: l'agente riferisce e propone l'invio.",V1),
("Chat continua","Un'unica conversazione: in mezzo una fascia «Notte» con le attività svolte, poi la risposta del mattino.",V2),
("Linea del tempo","Linea verticale con gli orari: conversazione alle 18:40, lavoro notturno, aggiornamento alle 07:55.",V3),
("Cielo che cambia","Le tre scene con il fondo che passa dalla sera alla notte stellata al mattino.",V4),
("Quadrante","Un quadrante con la lancetta che gira e il nome del momento; sotto, le tre scene.",V5),
("Barra della giornata","Una barra dalle 18 alle 8 con il cursore che avanza; sotto, le tre scene.",V6)]
EXTRA=r'''
/* Sempre attivo: tre momenti in 15 s */
.ma .cd .scr{position:relative;overflow:hidden}
.phs{position:relative;flex:1;min-height:330px}
.ph{position:absolute;inset:0;display:flex;flex-direction:column;gap:12px;opacity:0;animation:ph 15s infinite;animation-delay:calc(var(--k)*5s)}
@keyframes ph{0%{opacity:0}2%,31%{opacity:1}33.3%,100%{opacity:0}}
.scr .ph [style*="--d"]{animation:pa 15s var(--ease) infinite both!important;animation-delay:calc(var(--k)*5s + var(--d)*1s)!important}
@keyframes pa{0%,1%{opacity:0;transform:translateY(10px)}5%,31%{opacity:1;transform:none}33.3%,100%{opacity:0}}
.tm{margin:0;font-size:12px;font-weight:600;color:#93A396;letter-spacing:.02em}
.agm{align-self:flex-start;background:#1A3022;color:#EEF2EA;padding:10px 14px;border-radius:14px 14px 14px 4px;max-width:85%;font-weight:500;border:1px solid #2F4D37}
.lt .agm{background:#1A3022}
.acts2{display:flex;gap:8px}.acts2 u{text-decoration:none;font-size:13px;font-weight:600;padding:8px 14px;border-radius:99px;border:1px solid #2F4D37}.acts2 u.on{background:#8EFF01;color:#0E1A12;border-color:#8EFF01}
.clk2{position:relative;height:72px}.clk2 span{position:absolute;left:0;top:0;font-size:64px;font-weight:600;letter-spacing:-.05em;line-height:1;opacity:0;animation:c2 15s infinite;animation-delay:calc(5s + var(--j)*1.25s)}
@keyframes c2{0%{opacity:0;transform:translateY(20px)}1%,7%{opacity:1;transform:none}8.3%,100%{opacity:0;transform:translateY(-20px)}}
.nn2{--n:0;counter-reset:n var(--n);font-size:40px;font-weight:600;color:#8EFF01;letter-spacing:-.04em;animation:c3 15s linear infinite}.nn2::after{content:counter(n)}
@keyframes c3{0%,33.3%{--n:0}62%,66%{--n:14}66.1%,100%{--n:0}}
.cc{display:flex;flex-direction:column;gap:10px;flex:1}
.scr .cc [style*="--d"]{animation:pc 15s var(--ease) infinite both!important;animation-delay:calc(var(--d)*1s)!important}
@keyframes pc{0%{opacity:0;transform:translateY(10px)}3%,92%{opacity:1;transform:none}97%,100%{opacity:0}}
.tm2{align-self:center;font-size:12px;font-weight:600;color:#93A396}
.nband{display:grid;grid-template-columns:auto 1fr;gap:6px 12px;align-items:center;background:#050B07;border-radius:14px;padding:14px 16px;margin:6px 0}.nband span{font-size:13px;color:#93A396;font-weight:600}.nband b{justify-self:end;color:#8EFF01}
.nband i{grid-column:1/-1;height:4px;border-radius:4px;background:#1F3526;position:relative;overflow:hidden}.nband i::after{content:"";position:absolute;inset:0;background:#8EFF01;transform-origin:left;animation:nb 15s linear infinite}
@keyframes nb{0%,14%{transform:scaleX(0)}24%,92%{transform:scaleX(1)}100%{transform:scaleX(0)}}
.tl2{position:relative;padding-left:70px;display:flex;flex-direction:column;gap:14px;flex:1}
.rail{position:absolute;left:52px;top:6px;bottom:6px;width:2px;background:#27402E}.rail::after{content:"";position:absolute;left:0;top:0;width:100%;background:#8EFF01;animation:tb2 15s linear infinite}
@keyframes tb2{0%{height:0}45%,92%{height:100%}100%{height:0}}
.tr2{position:relative;display:flex;flex-direction:column;gap:8px}.tr2>b{position:absolute;left:-70px;top:8px;font-size:12px;color:#93A396}.tr2::before{content:"";position:absolute;left:-23px;top:10px;width:10px;height:10px;border-radius:50%;background:#8EFF01}
.tr2>div{display:flex;flex-direction:column;gap:8px}
.scr .tl2 [style*="--d"]{animation:pc 15s var(--ease) infinite both!important;animation-delay:calc(var(--d)*1s)!important}
.sky{position:absolute;inset:0;z-index:0;animation:sk 15s infinite;pointer-events:none}
@keyframes sk{0%,28%{background:#16301F}38%,61%{background:#03070A}72%,95%{background:#2C5236}100%{background:#16301F}}
.sky~*,.sky+.phs{position:relative;z-index:1}
.ma .cd .scr:has(.sky){background:#0E1A12}.scr:has(.sky)>.sh{position:relative;z-index:1}
.sun,.moon{position:absolute;right:28px;top:22px;width:34px;height:34px;border-radius:50%}
.sun{background:radial-gradient(#FFD27A,#FF9F45);box-shadow:0 0 40px #FFB35A;animation:su 15s infinite}
@keyframes su{0%,26%{opacity:.9;transform:translateY(0)}33%,66%{opacity:0;transform:translateY(40px)}72%,100%{opacity:.9;transform:none}}
.moon{background:#EEF2EA;box-shadow:inset -10px -4px 0 #9DB0A0;opacity:0;animation:mo 15s infinite}
@keyframes mo{0%,30%{opacity:0;transform:translateY(40px)}38%,61%{opacity:1;transform:none}68%,100%{opacity:0}}
.stars{position:absolute;inset:0;background-image:radial-gradient(#fff 1px,transparent 1.5px),radial-gradient(#fff 1px,transparent 1.5px);background-size:60px 60px,90px 90px;background-position:0 0,30px 40px;opacity:0;animation:mo 15s infinite}
.dial{display:flex;align-items:center;gap:18px}.dial svg{width:64px;height:64px;flex:none}.dial circle{fill:none;stroke:#2F4D37;stroke-width:4}.dial circle+g+circle{fill:#8EFF01;stroke:none}
.dial line{stroke:#8EFF01;stroke-width:4;stroke-linecap:round}.hand{transform-origin:50px 50px;animation:hd 15s linear infinite}@keyframes hd{to{transform:rotate(360deg)}}
.dl{position:relative;height:28px;flex:1}.dl span{position:absolute;left:0;top:0;font-size:20px;font-weight:600;letter-spacing:-.02em;opacity:0;animation:ph 15s infinite;animation-delay:calc(var(--k)*5s)}
.day{display:flex;flex-direction:column;gap:8px}.bar{height:6px;border-radius:6px;background:linear-gradient(90deg,#2C5236,#03070A 30%,#03070A 70%,#4C7A3A);position:relative}
.bar i{position:absolute;top:50%;width:16px;height:16px;margin:-8px 0 0 -8px;border-radius:50%;background:#8EFF01;box-shadow:0 0 0 5px rgba(142,255,1,.2);animation:cu 15s linear infinite}@keyframes cu{from{left:0}to{left:100%}}
.dlb{display:flex;justify-content:space-between;font-size:12px;font-weight:600;color:#93A396}
@media(prefers-reduced-motion:reduce){.ph:not([style*="--k:0"]){display:none}.ph{opacity:1}.clk2 span[style*="--j:0"]{opacity:1}}
'''
css+=EXTRA
VARS=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{page(f)}</div>' for i,(_,_,f) in enumerate(V))
META=json.dumps([[n,d] for n,d,_ in V],ensure_ascii=False)
js=g['js'].replace('myagent-v1/','myagent-notte-v1/').replace(g['META'],META)
html=open(os.path.join(OUT,'..','myagent-dieci','index.html')).read()
html=re.sub(r'<style>.*?</style>',lambda m:'<style>'+css+'</style>',html,count=1,flags=re.S)
html=re.sub(r'<main>.*?</main>',lambda m:f'<main><div>{g["TOP"]}</div><div class="tgt"></div>{VARS}<div>{g["REST"]}</div></main>',html,count=1,flags=re.S)
html=re.sub(r'<script>.*?</script>',lambda m:'<script>'+js+'</script>',html,count=1,flags=re.S)
html=html.replace('Dmood · My Agent, 10 animazioni','Dmood · My Agent sempre attivo, 6 varianti')
html=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Sei varianti dell\'animazione di My Agent nella homepage Dmood: la sera una persona scrive all\'agente, di notte l\'agente lavora, al mattino riferisce. Cambia il modo di raccontare il tempo: scene, chat, linea del tempo, cielo, quadrante, barra. Si votano dalla barra in basso.">',html,count=1)
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html),html.count('class="vr'),'myagent-notte-v1' in html)
