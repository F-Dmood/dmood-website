# AI Governance, nuove alternative (Fabio, 2026-12-24): grafico che si anima con la linea dei costi,
# poi una seconda linea che mostra l'adozione dell'AI, sotto il registro di utilizzo.
# Esegue aigov-dieci come libreria (motore .agx, contatori data-cnt) e sostituisce AGV con [Attuale = Registro] + nuove.
exec(open('/mnt/project-files/sito-ai-first/aigov-dieci/build.py').read())
_ATT=dict([a for a in AGV if a['n']=='Registro'][0]);_ATT['n']='Attuale · Registro'
COST=[0.84,1.04,1.36,1.56,1.84,1.96,2.0,1.92,1.88,1.84,1.8,1.76]
ADOP=[8,12,18,26,35,44,52,60,66,71,75,78]
CPA=[0.42,0.40,0.37,0.33,0.30,0.27,0.24,0.22,0.20,0.19,0.18,0.17]  # costo per attività
def pts(v,mx,mn=0,h=120,t=10):
    n=len(v);return [(round(i*400/(n-1),1),round(t+(h-t)*(1-(x-mn)/(mx-mn)),1)) for i,x in enumerate(v)]
def line(p):return 'M'+' L'.join(f'{x},{y}' for x,y in p)
def area(p,h=130):return line(p)+f' L400,{h} L0,{h} Z'
GR='<line x1="0" x2="400" y1="10" y2="10"/><line x1="0" x2="400" y1="50" y2="50"/><line x1="0" x2="400" y1="90" y2="90"/><line x1="0" x2="400" y1="130" y2="130"/>'
MES='<div class="g2-ax"><span>Gen</span><span>Mar</span><span>Mag</span><span>Lug</span><span>Set</span><span>Dic</span></div>'
def chart(k1,k2,a,b,ka=None,extra=''):
    pa,pb=a,b
    return ('<div class="g2-ch"><svg viewBox="0 0 400 130" preserveAspectRatio="none"><g class="g2-gr">'+GR+'</g>'+extra
     +f'<path data-k="{k1}" class="g2-ac" d="{area(pa)}"/><path data-k="{k1}" class="g2-lc" d="{line(pa)}"/>'
     +f'<path data-k="{k2}" class="g2-aa" d="{area(pb)}"/><path data-k="{k2}" class="g2-la" d="{line(pb)}"/>'
     +'</svg></div>'+MES)
def lg(k,cls,lab,val):return K(k,f'<i class="{cls}"></i><span>{lab}</span><b>{val}</b>','g2-lg')
LOG=[('09:02','Commerciale','Offerta Gamma','Claude','0,04 €'),('09:05','Legale','Revisione NDA','Interno','0,01 €'),('09:11','HR','Annuncio posizione','ChatGPT','0,03 €'),('09:14','Operations','Piano consegne','Gemini','0,02 €')]
def logr(k,r):t,d,w,m,c=r;return K(k,f'<span class="g-tt">{t}</span>{P(d)}<b>{w}</b><span class="g-md">{m}</span><span class="g2-co">{c}</span>','a-row g-lr')
V2=[]
# 1 costi e adozione
pc=pts(COST,6);pa=pts(ADOP,100)
V2.append(('Costi e adozione','La spesa per l’AI si stabilizza mentre l’adozione cresce. Sotto, ogni utilizzo registrato.',[300,600,2600,4800,5400,6000,6600,7200],
 K(1,'<span>Utilizzo dell’AI · 2026</span><span class="g-lv"><i></i>live</span>','g-hd')
 +'<div class="g2-lgs">'+lg(2,'g2c','Costo mensile',C(1760,' €').replace('data-cnt','data-at="2" data-cnt'))+lg(3,'g2a','Adozione',C(78,'%').replace('data-cnt','data-at="3" data-cnt'))+'</div>'
 +chart(2,3,pc,pa)
 +K(4,'<span>Registro di utilizzo</span><span>oggi</span>','g-hd g2-sep')
 +''.join(logr(i+5,r) for i,r in enumerate(LOG))))
# 2 costo per attività
pc2=pts(CPA,.45,.1);
V2.append(('Il costo scende, l’uso sale','Il costo di ogni attività cala mentre cresce il numero di persone che usano l’AI.',[300,700,1100,3100,5100,5700,6300,6900],
 '<div class="g-kg g2-kg">'+K(1,f'<div>{C(38,"%")}</div><span>costo per attività rispetto a gennaio</span>','g-kp g2-dn')+K(1,f'<div>{C(214)}</div><span>persone attive ogni giorno</span>','g-kp')+'</div>'
 +K(2,'<span><i class="g2c"></i>Costo per attività</span><span><i class="g2a"></i>Persone attive</span>','g2-key')
 +chart(3,4,pc2,pts([12,20,34,52,78,104,128,150,170,186,201,214],230))
 +K(5,'<span>Ultime attività</span><span>costo</span>','g-hd g2-sep')
 +''.join(logr(i+6,r) for i,r in enumerate(LOG[:3]))))
# 3 per provider
def bars():
    s='';mx=3;w=22
    for i,c in enumerate(COST):
        x=i*400/11-w/2 if 0<i<11 else (0 if i==0 else 400-w)
        parts=[.46,.38,.16];y=130
        for j,f in enumerate(parts):
            hh=round((c*f)/mx*120,1);y-=hh
            s+=f'<rect class="g2-b g2-b{j}" x="{x:.1f}" y="{y:.1f}" width="{w}" height="{hh}" style="--d:{i*60}ms"/>'
    return s
V2.append(('Costi per provider','La spesa mese per mese, divisa per modello. Poi la linea dell’adozione.',[300,700,2900,4900,5500,6100,6700],
 K(1,'<span>Spesa per provider · 2026</span><span>1.760 € a dicembre</span>','g-hd')
 +'<div class="g2-ch g2-bars" data-k="2"><svg viewBox="0 0 400 130" preserveAspectRatio="none"><g class="g2-gr">'+GR+'</g>'+bars()
 +f'<path data-k="3" class="g2-la" d="{line(pts(ADOP,100))}"/></svg></div>'+MES
 +K(3,'<span><i class="q0"></i>ChatGPT</span><span><i class="q1"></i>Claude</span><span><i class="q2"></i>Gemini</span><span><i class="g2a"></i>Adozione</span>','g2-key g2-sq')
 +K(4,'<span>Registro di utilizzo</span><span>oggi</span>','g-hd g2-sep')
 +''.join(logr(i+5,r) for i,r in enumerate(LOG[:3]))))
# 4 budget sotto controllo
pc4=pts(COST,6)
_by=round(10+110*(1-2.5/6),1);bud=f'<line class="g2-bd" x1="0" x2="400" y1="{_by}" y2="{_by}"/>'
V2.append(('Budget sotto controllo','La spesa resta entro il budget, l’adozione cresce, il registro segnala le soglie.',[300,700,2700,4700,5300,5900,6500,7500],
 K(1,'<span>Spesa e adozione · 2026</span><span class="g2-bt">Budget 2.500 € / mese</span>','g-hd')
 +chart(2,3,pc4,pts(ADOP,100),extra=bud)
 +K(3,'<span><i class="g2c"></i>Costo mensile</span><span><i class="g2a"></i>Adozione</span><span><i class="bud"></i>Budget</span>','g2-key')
 +K(4,'<span>Registro</span><span>oggi</span>','g-hd g2-sep')
 +logr(5,LOG[0])+logr(6,LOG[1])
 +K(7,'<span class="a-wn">!</span><div><b>Commerciale all’80% del budget mensile</b><span>Responsabile avvisato · 09:20</span></div>','a-al')
 +K(8,'Ogni utilizzo dentro le regole aziendali','a-ok')))
AGV=[_ATT]+[{'n':n,'d':d,'ts':','.join(map(str,ts)),'h':h} for n,d,ts,h in V2]
CSS+='''
.agx .g2-lgs{display:flex;gap:18px}
.agx .g2-lg{display:flex;align-items:baseline;gap:8px;white-space:nowrap;font-size:12px;color:#93A396}
.agx .g2-lg i.g2c,.agx .g2-lg i.g2a{flex:none;display:inline-block;align-self:center;width:14px;height:3px;border-radius:2px;background:#C8D2C9}.agx .g2-lg i.g2a{background:#8EFF01!important}
.agx .g2-lg b{display:flex;align-items:baseline;font-size:22px;font-weight:600;color:#EEF2EA;letter-spacing:-.03em}.agx .g2-lg b i{all:unset;font-size:13px;font-weight:600;margin-left:2px}
.agx .g2-lg .g-c{font-size:22px}
.agx .g2-ch{position:relative;height:120px;flex:none}
.agx .g2-ch svg{width:100%;height:100%;display:block;overflow:visible}
.agx .g2-gr line{stroke:#22402B;stroke-width:1;vector-effect:non-scaling-stroke}
.agx .g2-ch path[data-k]{transform:none!important}
.agx .g2-lc,.agx .g2-la{fill:none;stroke-width:2.2;vector-effect:non-scaling-stroke;stroke-linejoin:round;stroke-linecap:round}
.agx .g2-lc{stroke:#C8D2C9}.agx .g2-la{stroke:#8EFF01}
.agx .g2-ac{fill:rgba(200,210,201,.07)}.agx .g2-aa{fill:rgba(142,255,1,.1)}
.agx .g2-ch [data-k]{opacity:1!important;transform:none!important;clip-path:inset(0 100% 0 0);transition:clip-path 2s cubic-bezier(.45,0,.2,1)!important}
.agx .g2-ch [data-k].in{clip-path:inset(0 0 0 0)}
.agx .g2-ch.g2-bars{clip-path:none}
.agx .g2-ax{display:flex;justify-content:space-between;font-size:10.5px;color:#93A396;margin-top:-2px}
.agx .g2-sep{margin-top:4px;padding-top:10px;border-top:1px solid #22402B}
.agx .g2-co{font-size:12px;font-weight:600;color:#C8D2C9;font-variant-numeric:tabular-nums;min-width:44px;text-align:right}
.agx .g2-key{display:flex;flex-wrap:wrap;align-items:center;gap:6px 16px;font-size:12px;color:#93A396}
.agx .g2-key span{display:inline-flex;align-items:center;gap:7px}
.agx .g2-key i{display:inline-block;width:12px;height:3px;border-radius:2px;background:#C8D2C9}
.agx .g2-key i.g2a{background:#8EFF01!important}.agx .g2-key i.bud{height:0;background:none;border-top:2px dashed #C9F59A}
.agx .g2-sq i.q0,.agx .g2-sq i.q1,.agx .g2-sq i.q2{width:9px;height:9px;border-radius:2px}
.agx .g2-key i.q0{background:#D4D7D3}.agx .g2-key i.q1{background:#8C918D}.agx .g2-key i.q2{background:#555A56}
.agx .g2-b{transform-box:fill-box;transform-origin:bottom;transform:scaleY(0);transition:transform .7s cubic-bezier(.2,.7,.2,1) var(--d)}
.agx .g2-bars.in .g2-b{transform:none}
.agx .g2-b0{fill:#D4D7D3}.agx .g2-b1{fill:#8C918D}.agx .g2-b2{fill:#555A56}
.agx .g2-bd{stroke:#C9F59A;stroke-width:1.2;stroke-dasharray:5 4;vector-effect:non-scaling-stroke}
.agx .g2-bt{color:#C9F59A}
.agx .g2-kg{grid-template-columns:1fr 1fr}
.agx .g2-dn .g-c::before{content:"−"}
@media(max-width:700px){.agx .g2-co{display:none}.agx .g2-ch{height:100px}.agx .g2-lgs{flex-wrap:wrap;gap:4px 16px}.agx .g2-lg b,.agx .g2-lg .g-c{font-size:18px}}
'''

DEFV=2  # scelta di Fabio 24/12: Costi e adozione
