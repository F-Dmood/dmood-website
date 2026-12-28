# Alternative animate di AI Governance (Fabio, 2026-12-14): tra cui la AI Map, la mappa di dove è l'AI in azienda.
# Stesso motore di aiconnect-dieci (data-k / data-on / data-ts) ma su .agx, con window.AGV e agSet(v).
import os,re
_AC={'__name__':'ac'};exec(open('/mnt/project-files/sito-ai-first/aiconnect-dieci/build.py').read(),_AC)
def K(k,html,cls='',on=None,tag='div',extra=''):
    a=f' data-k="{k}"'+(f' data-on="{on}"' if on else '')
    return f'<{tag} class="{cls}"{a}{extra}>{html}</{tag}>'
P=lambda d:f'<span class="a-p">{d}</span>'
H=lambda k,t:K(k,t,'a-h',tag='p')
C=lambda n,suf='':f'<b class="g-c" data-cnt="{n}">0</b>'+(f'<i>{suf}</i>' if suf else '')
V=[]
# 1 attuale
V.append(('Attuale','Adozione per reparto e quota dei provider.',[100],
 '<div class="br"><span>Commerciale</span><div><s style="--w:82%"></s></div><b>82%</b></div><div class="br"><span>Operations</span><div><s style="--w:64%"></s></div><b>64%</b></div><div class="br"><span>Amministrazione</span><div><s style="--w:57%"></s></div><b>57%</b></div><div class="br"><span>Risorse umane</span><div><s style="--w:41%"></s></div><b>41%</b></div><div class="pv">ChatGPT 46% · Claude 38% · Gemini 16%</div>'))
# 2 AI Map reparti
dep=[('Commerciale',.9,'24 agenti'),('Marketing',.75,'11 agenti'),('Legale',.35,'4 agenti'),('Amministrazione',.7,'9 Flow'),('Operations',.8,'14 Flow'),('Risorse umane',.45,'5 agenti'),('IT',.95,'18 moduli'),('Acquisti',.55,'6 Flow'),('Direzione',.6,'7 agenti')]
order=[7,1,5,2,4,9,8,6,3]
tiles=''.join(f'<div class="g-t" style="--a:{a}" data-on="{order[i]+1}"><b>{n}</b><span>{s}</span><i></i></div>' for i,(n,a,s) in enumerate(dep))
V.append(('AI Map · reparti',"La mappa dell'organizzazione si accende dove l'AI è al lavoro.",[400,700,950,1200,1450,1700,1950,2200,2450,2700,3800],
 K(1,'<span>AI Map</span><span class="g-lv"><i></i>in tempo reale</span>','g-hd')+K(1,tiles,'g-map')
 +K(11,'<span>Intensità di utilizzo</span><span class="g-sc"><i></i><i></i><i></i><i></i></span>','g-lg')))
# 3 AI Map spazi
V.append(('AI Map · dove lavora',"Lo spazio di ogni reparto è proporzionale al lavoro svolto con l'AI.",[400,900,1300,1700,2100,2500,3600,4800],
 K(1,'<span>AI Map · ore di lavoro con l\'AI</span><span>questo mese</span>','g-hd')
 +'<div class="g-tm">'+K(2,'<b>Commerciale</b><span>31%</span>','g-z z1')+K(3,'<b>Operations</b><span>22%</span>','g-z z2')+K(4,'<b>IT</b><span>17%</span>','g-z z3')+K(5,'<b>Amministrazione</b><span>14%</span>','g-z z4',on=7)+K(6,'<b>Legale</b><span>9%</span>','g-z z5')+K(6,'<b>HR</b><span>7%</span>','g-z z6')+'</div>'
 +K(8,'<b>Amministrazione</b> +40% rispetto al mese scorso','a-ok')))
# 4 AI Map persone
dots=''.join(f'<i data-on="{2+(j*7)%9}"></i>' if (j*37)%100<68 else '<i></i>' for j in range(96))
V.append(('AI Map · persone',"Ogni punto è una persona: si accende quando inizia a lavorare con l'AI.",[400,900,1300,1700,2100,2500,2900,3300,3700,4100,5000],
 K(1,'<span>AI Map · 96 persone</span><span>Gamma Spa</span>','g-hd')+K(1,dots,'g-dots')
 +K(1,'<div><b class="g-c" data-cnt="68" data-at="11">0</b><i>%</i></div><span>delle persone usa l\'AI ogni settimana</span>','g-big')))
# 5 tra provider
def pb(k,n,a,b,c,d):return K(k,f'<span>{n}</span><div class="g-st"><s style="--w:{a}%"></s><s style="--w:{b}%"></s><s style="--w:{c}%"></s><s style="--w:{d}%"></s></div>','g-pb')
V.append(('Tra provider','Un unico quadro per tutti i modelli usati in azienda.',[400,900,1300,1700,2100,3200],
 H(1,'Utilizzo per provider')+pb(2,'Commerciale',44,30,16,10)+pb(3,'Legale',12,48,10,30)+pb(4,'Operations',36,24,28,12)+pb(5,'IT',20,40,15,25)
 +K(6,'<span><i class="p1"></i>ChatGPT</span><span><i class="p2"></i>Claude</span><span><i class="p3"></i>Gemini</span><span><i class="p4"></i>Modello interno</span>','g-lgd')))
# 6 policy
def st(k,t,on):return K(k,f'<b>{t}</b><em class="a-st"><span class="w">In corso</span><span class="d">✓</span></em>','a-row',on=on)
V.append(('Regole in azione','Una richiesta con dati sensibili segue le regole aziendali in automatico.',[500,1600,2400,3200,4000,5100],
 K(1,P('Legale')+'<b>Analisi contratto cliente.pdf</b>','a-row a-ev')
 +H(2,'Regole applicate')+st(2,'Dati personali rilevati',3)+st(3,'Dati anonimizzati',4)+st(4,'Instradata sul modello interno',5)
 +K(6,'Conforme a GDPR e AI Act','a-ok')))
# 7 registro
lg=[('09:02','Commerciale','Offerta Gamma','Claude'),('09:05','Legale','Revisione NDA','Interno'),('09:11','HR','Annuncio posizione','ChatGPT'),('09:14','Operations','Piano consegne','Gemini'),('09:20','Amministrazione','Riconciliazione','Interno')]
V.append(('Registro','Ogni utilizzo dell\'AI tracciato: chi, per cosa, con quale modello.',[400,900,1500,2100,2700,3300,4400],
 K(1,'<span>Registro di utilizzo</span><span class="g-lv"><i></i>live</span>','g-hd')
 +''.join(K(i+2,f'<span class="g-tt">{t}</span>{P(d)}<b>{w}</b><span class="g-md">{m}</span>','a-row g-lr') for i,(t,d,w,m) in enumerate(lg))
 +K(7,'1.284 attività oggi, tutte tracciate','a-ok')))
# 8 report direzione
def kp(k,n,suf,lab):return K(k,f'<div>{C(n,suf)}</div><span>{lab}</span>','g-kp')
V.append(('Report alla direzione','I numeri dell\'adozione, aggiornati ogni mese.',[400,800,1200,1600,2000,3200],
 K(1,'<span>Report di dicembre</span><span>Direzione</span>','g-hd')
 +'<div class="g-kg">'+kp(2,214,'','persone attive')+kp(3,1240,'h','ore restituite')+kp(4,38,'','Flow attivi')+kp(5,9,'/9','reparti coinvolti')+'</div>'
 +K(6,'Adozione +12% sul mese precedente','a-ok')))

# 9-10 AI Map a diagramma (Fabio, 2026-12-15): come la AI Map disegnata su Claude Design (Design "SR Intelligence · AI Governance", project/AIMap.dc.html):
# reparti -> AI Modules -> motore di governance -> dati aziendali e modelli AI, con richieste che scorrono sulle linee.
def _dg(focus=False):
    W=340
    rep=[('Commerciale',44),('Finanza',128),('HR',212),('Legale',296)]
    mod=[('Smart Inbox',90),('Smart Report',250)]
    bot=[('Email',29,'d'),('ERP',85,'d'),('CRM',141,'d'),('ChatGPT',199,'m'),('Claude',255,'m'),('Gemini',311,'m')]
    # archi reparto->modulo: (rep idx, mod idx)
    rm=[(0,1),(1,0),(1,1),(2,0),(3,0)]
    # archi modulo->basso
    mb={0:[0,1,3,4],1:[1,2,4,5]}
    cur=lambda x1,y1,x2,y2:f'M{x1} {y1} C{x1} {(y1+y2)/2} {x2} {(y1+y2)/2} {x2} {y2}'
    o=[f'<svg class="dg" viewBox="0 0 {W} 282" role="img" aria-label="AI Map: reparti, AI Modules, governance, dati e modelli">']
    # linee
    E=[]
    for r,m in rm:E.append(('e1',cur(rep[r][1],30,mod[m][1],64),f'r{r} m{m}'))
    for m,(n,x) in enumerate(mod):E.append(('e2',cur(x,94,170 if m==0 else 170,124),f'm{m} r'+' r'.join(str(r) for r,mm in rm if mm==m)))
    for i,(n,x,k) in enumerate(bot):
        ms=[m for m in mb if i in mb[m]]
        E.append(('e3',cur(170,190,x,232),'b%d '%i+' '.join('m%d'%m for m in ms)+' '+' '.join('r%d'%r for r,mm in rm if mm in ms)))
    for k,d,c in E:o.append(f'<path class="dg-e {k} {c}" d="{d}"/>')
    # pacchetti
    import itertools
    for j,(k,d,c) in enumerate(E):
        dur=1.6+(j*0.37)%1.4
        o.append(f'<circle class="dg-p {k} {c}" r="2.4"><animateMotion dur="{dur:.2f}s" repeatCount="indefinite" path="{d}"/></circle>')
    # nodi
        for i,(n,x) in enumerate(rep):o.append(f'<g class="dg-n n1 r{i}"><rect x="{x-40}" y="6" width="80" height="24" rx="12"/><text x="{x}" y="22" text-anchor="middle">{n}</text></g>')
    for i,(n,x) in enumerate(mod):o.append(f'<g class="dg-n n2 m{i} '+' '.join('r%d'%r for r,mm in rm if mm==i)+f'"><rect x="{x-56}" y="64" width="112" height="30" rx="10"/><circle class="dg-ok" cx="{x-44}" cy="79" r="3"/><text x="{x-36}" y="83">{n}</text></g>')
    o.append('<g class="dg-n n3 eng"><rect x="22" y="124" width="296" height="66" rx="14"/><text class="dg-t" x="36" y="147">Governance</text><text class="dg-s" x="112" y="147">regole, dati, supervisione</text>')
    cx=36
    for c in ['Regole d’uso','Dati protetti','Log e audit','Costi']:
        w=len(c)*4.7+14;o.append(f'<rect class="dg-c" x="{cx}" y="160" width="{w:.0f}" height="18" rx="9"/><text class="dg-ct" x="{cx+w/2:.0f}" y="172.5" text-anchor="middle">{c}</text>');cx+=w+5
    o.append('</g>')
    o.append('<text class="dg-g n4" x="85" y="276" text-anchor="middle">DATI AZIENDALI</text><text class="dg-g n4" x="255" y="276" text-anchor="middle">MODELLI AI</text>')
    for i,(n,x,k) in enumerate(bot):o.append(f'<g class="dg-n n4 b{i} {k} '+' '.join('r%d'%r for r,mm in rm if i in mb[mm])+f'"><rect x="{x-26}" y="232" width="52" height="28" rx="8"/><text x="{x}" y="250" text-anchor="middle">{n}</text></g>')
    o.append('</svg>')
    import re as _re
    return _re.sub(r'class="([^"]*)"',lambda m:'class="'+' '.join(('q'+t if _re.fullmatch(r'[rmb]\d|d|m',t) else t) for t in m.group(1).split())+'"',''.join(o))
DG=_dg()
V.append(('AI Map · diagramma',"Dove lavora l'AI in azienda: reparti, moduli, governance, dati e modelli in un'unica mappa.",[300,900,1500,2100,2700,6500],
 K(1,'<span>AI Map</span><span class="g-lv"><i></i>flussi in tempo reale</span>','g-hd')
 +f'<div class="dg-w">{DG}</div>'
 +K(5,'<b>1.384</b> richieste oggi, tutte sotto controllo','a-ok')))
V.append(('AI Map · segui un flusso',"La mappa isola il percorso di un reparto: moduli usati, dati letti, modelli coinvolti.",[300,900,1500,2100,2700,4200,7200,10200],
 K(1,'<span>AI Map</span><span class="g-lv"><i></i>flussi in tempo reale</span>','g-hd')
 +f'<div class="dg-w dg-f">{DG}</div>'
 +'<div class="dg-cap">'+K(6,'<b>Legale</b> · Smart Inbox · Email, ERP · ChatGPT, Claude','dg-l f1')+K(7,'<b>Commerciale</b> · Smart Report · ERP, CRM · Claude, Gemini','dg-l f2')+K(8,'<b>Tutti i reparti</b> · 1.384 richieste oggi, tutte sotto controllo','dg-l f3')+'</div>'))
CSS=_AC['CSS'].replace('.acx','.agx').replace('@keyframes apz','@keyframes agpz').replace('animation:apz','animation:agpz')+'''
.agx .br{display:grid}
.agx .g-hd{display:flex;justify-content:space-between;align-items:center;font-size:12px;font-weight:600;color:#93A396}
.agx .g-lv{display:inline-flex;align-items:center;gap:6px}.agx .g-lv i{width:7px;height:7px;border-radius:50%;background:#8EFF01;animation:agpz 1.6s ease-in-out infinite}
.agx .g-map{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.agx .g-t{position:relative;overflow:hidden;border-radius:12px;background:#0F1F14;border:1px solid #1C3524;padding:10px 10px 12px;min-height:64px;display:flex;flex-direction:column;justify-content:flex-end;gap:2px;transition:border-color .8s}
.agx .g-t::before{content:"";position:absolute;inset:0;background:#8EFF01;opacity:0;transition:opacity 1.2s cubic-bezier(.2,.7,.2,1)}
.agx .g-t.on::before{opacity:calc(var(--a)*var(--a)*.6)}.agx .g-t.on{border-color:rgba(142,255,1,calc(var(--a)*.6))}
.agx .g-t b,.agx .g-t span{position:relative;font-size:12px;line-height:1.2}.agx .g-t span{font-size:11px;color:#93A396;opacity:0;transition:opacity .6s .4s}.agx .g-t.on span{opacity:1;color:#C8D2C9}
.agx .g-t i{position:absolute;top:9px;right:9px;width:6px;height:6px;border-radius:50%;background:#8EFF01;opacity:0}.agx .g-t.on i{opacity:1;animation:agpz 1.8s ease-in-out infinite}
.agx .g-lg{display:flex;justify-content:space-between;align-items:center;font-size:11px;color:#93A396}
.agx .g-sc{display:flex;gap:3px}.agx .g-sc i{width:16px;height:6px;border-radius:3px;background:#8EFF01}.agx .g-sc i:nth-child(1){opacity:.12}.agx .g-sc i:nth-child(2){opacity:.3}.agx .g-sc i:nth-child(3){opacity:.55}
.agx .g-tm{display:grid;grid-template-columns:1.4fr 1fr 1fr;grid-template-rows:76px 58px 46px;gap:6px}
.agx .g-z{border-radius:12px;background:#18301F;border:1px solid #22402B;padding:9px 10px;display:flex;flex-direction:column;justify-content:space-between;transform:scale(.9)!important;transition:opacity .7s,transform .9s cubic-bezier(.2,.7,.2,1),background .8s,border-color .8s}
.agx .g-z.in{transform:none!important}.agx .g-z b{font-size:12px;line-height:1.15}.agx .g-z span{font-size:18px;font-weight:600;letter-spacing:-.03em}
.agx .z1{grid-row:1/span 3;background:rgba(142,255,1,.22);border-color:rgba(142,255,1,.5)}.agx .z1 span{font-size:30px;color:#8EFF01}
.agx .z2{grid-column:2/span 2;background:rgba(142,255,1,.14)}.agx .z3{grid-row:2/span 2;background:rgba(142,255,1,.1)}.agx .z4{background:rgba(142,255,1,.07)}.agx .z5{grid-column:3}.agx .z6{display:none}
.agx .z4.on{border-color:#8EFF01;box-shadow:0 0 0 3px rgba(142,255,1,.15)}
.agx .g-dots{display:grid;grid-template-columns:repeat(16,minmax(0,14px));justify-content:space-between;row-gap:9px;padding:8px 2px}
.agx .g-dots i{aspect-ratio:1;border-radius:50%;background:#22402B;transition:background .6s,transform .6s}.agx .g-dots i.on{background:#8EFF01;transform:scale(1.15)}
.agx .g-big{display:flex;align-items:center;gap:14px}.agx .g-big div{display:flex;align-items:baseline}.agx .g-big .g-c{font-size:44px;font-weight:600;letter-spacing:-.05em;line-height:1}.agx .g-big i{font-style:normal;font-size:22px;font-weight:600}.agx .g-big span{font-size:13px;color:#C8D2C9;max-width:180px}
.agx .g-pb{display:grid;grid-template-columns:96px 1fr;gap:10px;align-items:center;font-size:13px}
.agx .g-st{display:flex;gap:2px;height:12px}.agx .g-st s{display:block;width:0;border-radius:3px;transition:width 1.1s cubic-bezier(.2,.7,.2,1)}
.agx .g-pb.in .g-st s{width:var(--w)}.agx .g-st s:nth-child(1),.agx .g-lgd .p1{background:#8EFF01}.agx .g-st s:nth-child(2),.agx .g-lgd .p2{background:#5FAE3A}.agx .g-st s:nth-child(3),.agx .g-lgd .p3{background:#3C6E46}.agx .g-st s:nth-child(4),.agx .g-lgd .p4{background:#C8D2C9}
.agx .g-lgd{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:11px;color:#93A396}.agx .g-lgd span{display:inline-flex;align-items:center;gap:6px}.agx .g-lgd i{width:8px;height:8px;border-radius:2px}
.agx .g-lr{font-size:13px;padding:8px 12px}.agx .g-tt{color:#93A396;font-variant-numeric:tabular-nums;font-size:12px}.agx .g-lr b{font-weight:500;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}.agx .g-md{margin-left:auto;font-size:11px;color:#93A396;border:1px solid #2C4A34;border-radius:20px;padding:2px 8px;white-space:nowrap}
.agx .g-kg{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.agx .g-kp{background:#18301F;border:1px solid #22402B;border-radius:12px;padding:12px}.agx .g-kp div{display:flex;align-items:baseline;gap:2px}.agx .g-kp .g-c{font-size:30px;font-weight:600;letter-spacing:-.04em;line-height:1.05}.agx .g-kp i{font-style:normal;font-size:15px;font-weight:600;color:#93A396}.agx .g-kp span{font-size:12px;color:#93A396}
.agx .dg-w{position:relative;margin:4px auto 2px;width:100%;max-width:440px}.agx .dg{display:block;width:100%;height:auto;overflow:visible;font-family:inherit}
.agx .dg text{font-size:10.5px;fill:#EEF2EA;font-weight:500}
.agx .dg .dg-g{font-size:8px;fill:#93A396;font-weight:600;letter-spacing:.08em}
.agx .dg-n rect{fill:#0F1F14;stroke:#22402B;stroke-width:1}
.agx .dg-n.qm rect{fill:#18301F}
.agx .dg .eng>rect:first-child{stroke:rgba(142,255,1,.55);stroke-width:1.2}
.agx .dg .dg-t{font-size:12px;font-weight:600}.agx .dg .dg-s{font-size:8.5px;fill:#93A396}
.agx .dg .dg-c{fill:rgba(142,255,1,.1);stroke:rgba(142,255,1,.3)}.agx .dg .dg-ct{font-size:7.5px;fill:#C8F58A;font-weight:600}
.agx .dg .dg-ok{fill:#8EFF01}
.agx .dg-e{fill:none;stroke:#2C4A34;stroke-width:1.2;stroke-dasharray:3 4;animation:dgd 1.2s linear infinite}
@keyframes dgd{to{stroke-dashoffset:-14}}
.agx .dg-p{fill:#8EFF01}
.agx .dg-n,.agx .dg-g,.agx .dg-e,.agx .dg-p{opacity:0;transition:opacity .7s cubic-bezier(.2,.7,.2,1)}
.agx.s1 .n1,.agx.s1 .dg-g:not(.n4){opacity:1}.agx.s2 .n2,.agx.s2 .e1{opacity:1}.agx.s3 .n3,.agx.s3 .e2{opacity:1}.agx.s4 .n4,.agx.s4 .e3{opacity:1}
.agx.s5 .dg-p{opacity:1}
.agx .dg-cap{position:relative;min-height:34px}.agx .dg-l{position:absolute;inset:0 auto auto 0;font-size:12px;color:#C8D2C9;line-height:1.35}.agx .dg-l b{color:#EEF2EA}
.agx.s7 .dg-l.f1,.agx.s8 .dg-l.f2{opacity:0!important;transform:translateY(-6px)!important}
.agx.s6:not(.s7) .dg-f :is(.dg-n,.dg-e,.dg-p):not(.qr3):not(.eng){opacity:.12}
.agx.s6:not(.s7) .dg-f .dg-n.qr3 rect,.agx.s6:not(.s7) .dg-f .dg-n.qm0 rect{stroke:#8EFF01}
.agx.s7:not(.s8) .dg-f :is(.dg-n,.dg-e,.dg-p):not(.qr0):not(.eng){opacity:.12}
.agx.s7:not(.s8) .dg-f .dg-n.qr0 rect,.agx.s7:not(.s8) .dg-f .dg-n.qm1 rect{stroke:#8EFF01}
@media(max-width:700px){.agx .dg-w{margin-inline:-10px;width:calc(100% + 20px);max-width:none}.agx .dg text{font-size:12px}.agx .dg .dg-s{display:none}.agx .dg .dg-t{font-size:14px}.agx .dg .dg-ct{font-size:8px}.agx .dg .dg-g{font-size:9px}}
@media(max-width:700px){.agx .g-t{min-height:54px;padding:8px}.agx .g-t b{font-size:10.5px}.agx .g-t span{font-size:10px}.agx .g-dots{row-gap:6px}.agx .g-t b{overflow-wrap:anywhere}.agx .g-pb{grid-template-columns:78px 1fr;font-size:12px}.agx .g-md{display:none}.agx .g-big .g-c{font-size:36px}}
'''
JS='''(function(){var mo=!matchMedia('(prefers-reduced-motion: reduce)').matches,AG=window.AGV;
function fm(n){return String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.')}
function cnt(e){var to=+e.getAttribute('data-cnt'),t0=performance.now(),f=function(t){var p=Math.min(1,(t-t0)/1400);p=1-Math.pow(1-p,3);e.textContent=fm(Math.round(to*p));if(p<1)e._a=requestAnimationFrame(f)};cancelAnimationFrame(e._a);if(!mo){e.textContent=fm(to);return}e._a=requestAnimationFrame(f)}
function run(el){(el._T||[]).forEach(clearTimeout);el._T=[];var ts=el.getAttribute('data-ts').split(',').map(Number);
 el.className=el.className.replace(/\\s*\\b(out|s\\d+)\\b/g,'');el.querySelectorAll('.in,.on').forEach(function(x){x.classList.remove('in','on')});
 el.querySelectorAll('[data-cnt]').forEach(function(x){cancelAnimationFrame(x._a);x.textContent='0'});
 function step(n){el.classList.add('s'+n);el.querySelectorAll('[data-k="'+n+'"]').forEach(function(x){x.classList.add('in');x.querySelectorAll('[data-cnt]:not([data-at])').forEach(cnt)});
  el.querySelectorAll('[data-on="'+n+'"]').forEach(function(x){x.classList.add('on')});el.querySelectorAll('[data-at="'+n+'"]').forEach(cnt)}
 if(!mo){ts.forEach(function(_,i){step(i+1)});return}
 ts.forEach(function(t,i){el._T.push(setTimeout(function(){step(i+1)},t))});var end=ts[ts.length-1];
 if(ts.length<2)return;
 el._T.push(setTimeout(function(){el.classList.add('out')},end+4500));el._T.push(setTimeout(function(){run(el)},end+5200))}
window.agSet=function(v){var d=AG[v-1];if(!d)return;document.querySelectorAll('.scr.agx').forEach(function(el){el.setAttribute('data-v',v);el.setAttribute('data-ts',d.ts);el.innerHTML=d.h;el._r=function(){run(el)};run(el)})};
agSet(+(document.querySelector('.scr.agx')||{getAttribute:function(){return 1}}).getAttribute('data-v')||1)})();
'''
AGV=[{'n':n,'d':d,'ts':','.join(map(str,ts)),'h':h} for n,d,ts,h in V]
