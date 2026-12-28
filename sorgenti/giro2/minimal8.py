# Fabio 28/12 09:43: le schermate dei 4 componenti sono troppo complesse. 8 prove minimali e dirette per ciascuno.
# AI Governance: griglia a 2 colonne di widget KPI. Alt 5 dello slot intelligence (copia della 3, schermate sostituite),
# in ogni card un selettore 1-8 sopra la schermata. Ogni prova: un solo concetto, si forma in ~1 s e resta ferma. Classi mn-*.
import re,json
def end(h,i):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[i:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0:return i+t.end()
OK='<b class="mn-ok">✓</b>'
def N(n,f=''):return f'<b data-mn="{n}" data-f="{f}">0</b>'
def lab(t):return f'<p class="mn-l">{t}</p>'
def spark(pts,w=200,hh=48):
    m=max(pts);n=len(pts)-1;d='M'+' L'.join(f'{k*w/n:.0f},{hh-4-(v/m)*(hh-10):.0f}' for k,v in enumerate(pts))
    return f'<svg class="mn-sp" viewBox="0 0 {w} {hh}" preserveAspectRatio="none"><path d="{d}"/></svg>'
def ring(p,sz=''):return f'<svg class="mn-rg {sz}" viewBox="0 0 120 120"><circle cx="60" cy="60" r="50" class="mn-rb"/><circle cx="60" cy="60" r="50" class="mn-rf" pathLength="100" style="--p:{p}"/></svg>'
def bars(v,cls=''):
    m=max(v);return f'<div class="mn-bars {cls}">'+''.join(f'<i style="--h:{x/m*100:.0f}%;--d:{k*.05:.2f}s"></i>' for k,x in enumerate(v))+'</div>'
def tg(on=True):return f'<i class="mn-tg{" on" if on else ""}"></i>'
def doc(t,c='#C8402F'):return f'<i class="mn-doc" style="--c:{c}">{t}</i>'
def st(k):return f' style="--d:{.15+k*.12:.2f}s"'
# ---------- My Agent
MA=[
 ('Orario e contatore','<div class="mn-c mn-cen"><b class="mn-xl" data-clock="1140-1860">19:00</b><p class="mn-s"><span class="mn-dot"></span>'+N(23)+' attività completate stanotte</p></div>'),
 ('Un messaggio',f'<div class="mn-c mn-end"><p class="mn-t">07:00</p><div class="mn-bub mn-in"{st(1)}>Buongiorno. Stanotte ho verificato 212 ordini: 6 sono in ritardo e i solleciti sono pronti.</div><div class="mn-att mn-in"{st(3)}>{doc("PDF")}<span>Report ordini in ritardo</span></div></div>'),
 ('Tre attività',f'<div class="mn-c mn-cen">{lab("Stanotte")}'+''.join(f'<div class="mn-chk mn-in"{st(k)}>{OK}<span>{t}</span></div>' for k,t in enumerate(['212 ordini verificati','6 ritardi individuati','6 solleciti preparati']))+'</div>'),
 ('Anello completato',f'<div class="mn-c mn-row">{ring(100)}<div><b class="mn-l2">{N(23)}</b><p class="mn-s">attività completate<br>durante la notte</p></div></div>'),
 ('Linea della notte','<div class="mn-c mn-cen">'+lab('Stanotte')+'<div class="mn-tl"><i class="mn-tlb"></i>'+''.join(f'<div class="mn-tp" style="--x:{x}%;--d:{.2+k*.25:.2f}s"><i></i><b>{t}</b><span>{d}</span></div>' for k,(x,t,d) in enumerate([(0,'19:00','Inizio'),(33,'23:00','Ordini'),(66,'03:00','Ritardi'),(100,'07:00','Report')]))+'</div></div>'),
 ('Sta lavorando',f'<div class="mn-c mn-cen"><p class="mn-pill"><span class="mn-dot"></span>Attivo</p><p class="mn-s">In corso</p><b class="mn-m">Verifica degli ordini nell’ERP</b><div class="mn-pb"><i style="--w:72%"></i></div><p class="mn-s">{N(152)} di 212</p></div>'),
 ('Due numeri','<div class="mn-c mn-two">'+''.join(f'<div class="mn-in"{st(k)}><b class="mn-l2">{N(n)}</b><p class="mn-s">{t}</p></div>' for k,(n,t) in enumerate([(212,'ordini verificati'),(6,'solleciti pronti')]))+'</div>'),
 ('Il report',f'<div class="mn-c mn-row"><div class="mn-pg mn-in"{st(0)}><i class="h"></i><i></i><i></i><i class="s"></i><i></i><i class="s"></i></div><div class="mn-in"{st(2)}>{lab("07:00 · pronto")}<b class="mn-m">Report ordini<br>in ritardo</b><p class="mn-s">Preparato da My Agent</p></div></div>'),
]
# ---------- AI Flow
FL=[
 ('Una regola',f'<div class="mn-c mn-cen"><p class="mn-big mn-in"{st(0)}><span class="mn-g">Quando</span> una fattura scade da 15 giorni, <span class="mn-g">avvisa</span> Amministrazione.</p><div class="mn-tgr mn-in"{st(2)}>{tg()}<b>Attivo</b></div></div>'),
 ('Quando e allora',f'<div class="mn-c mn-cen"><div class="mn-box mn-in"{st(0)}>{lab("Quando")}<b class="mn-m">Ordine in ritardo</b></div><i class="mn-arr mn-in"{st(1)}>↓</i><div class="mn-box mn-lime mn-in"{st(2)}>{lab("Allora")}<b class="mn-m">Prepara il sollecito</b></div></div>'),
 ('Una notifica',f'<div class="mn-c mn-cen"><div class="mn-not mn-in"{st(1)}><span class="mn-bell">●</span><div>{lab("Notifica · 08:00")}<b class="mn-m">3 fatture scadute da 15 giorni</b><p class="mn-s">Inviata ad Amministrazione</p></div></div></div>'),
 ('Elenco con interruttori','<div class="mn-c mn-cen">'+''.join(f'<div class="mn-li mn-in"{st(k)}><span>{t}</span>{tg(o)}</div>' for k,(t,o) in enumerate([('Fatture scadute',1),('Ordini in ritardo',1),('Contratti in scadenza',1),('Nuovi fornitori',0)]))+'</div>'),
 ('Numero e settimana',f'<div class="mn-c"><b class="mn-xl">{N(14)}</b><p class="mn-s">flow attivi</p>{bars([42,51,47,63,58,71,66])}</div>'),
 ('Tre passaggi','<div class="mn-c mn-cen"><div class="mn-steps">'+''.join(f'<div class="mn-in"{st(k)}><i>{k+1}</i><b>{a}</b><span>{b}</span></div>' for k,(a,b) in enumerate([('Evento','Fattura scaduta'),('Controllo','Ogni mattina'),('Azione','Avviso via Teams')]))+'</div></div>'),
 ('Oggi','<div class="mn-c mn-cen">'+lab('Oggi')+''.join(f'<div class="mn-li mn-in"{st(k)}><span class="mn-tm">{a}</span><span>{b}</span><b class="mn-g">{c}</b></div>' for k,(a,b,c) in enumerate([('08:00','Fatture scadute','3'),('09:30','Ordini in ritardo','6'),('11:00','Contratti in scadenza','2')]))+'</div>'),
 ('Un risultato',f'<div class="mn-c mn-cen"><b class="mn-xl">{N(3)}</b><p class="mn-m2">fatture scadute trovate stamattina</p><p class="mn-s">Flow «Fatture scadute» · Amministrazione avvisata</p></div>'),
]
# ---------- AI Connect
def nodes(a,b):return f'<div class="mn-pair"><span class="mn-n mn-in"{st(0)}>{a}</span><i class="mn-wire"><i class="mn-pk">{doc("XLS","#1D6F42")}</i></i><span class="mn-n mn-in"{st(1)}>{b}</span></div>'
DEP=[('HR',50,10),('Finanza',80,50),('Legale',50,90),('Acquisti',20,50)]
CN=[
 ('Due dipartimenti',f'<div class="mn-c mn-cen">{nodes("HR","Sicurezza")}<p class="mn-s mn-tc">Elenco neoassunti · ogni lunedì</p></div>'),
 ('Rete','<div class="mn-c mn-cen"><div class="mn-net"><svg viewBox="0 0 100 100" preserveAspectRatio="none">'+''.join(f'<path d="M50,50 L{x},{y}"/>' for _,x,y in DEP)+'</svg><span class="mn-hub">AI</span>'+''.join(f'<span class="mn-dn" style="left:{x}%;top:{y}%;--d:{.3+k*.1:.1f}s">{n}</span>' for k,(n,x,y) in enumerate(DEP))+'</div></div>'),
 ('Elenco degli scambi','<div class="mn-c mn-cen">'+''.join(f'<div class="mn-li mn-in"{st(k)}><span>{a}</span><b class="mn-g">→</b><span>{b}</span><span class="mn-s mn-r">{c}</span></div>' for k,(a,b,c) in enumerate([('HR','Sicurezza','lunedì'),('HR','Amministrazione','mensile'),('Commerciale','Legale','al bisogno')]))+'</div>'),
 ('Numero e dipartimenti',f'<div class="mn-c"><b class="mn-xl">{N(38)}</b><p class="mn-s">scambi questa settimana</p><div class="mn-hb">'+''.join(f'<div style="--w:{w}%;--d:{.3+k*.1:.1f}s"><span>{n}</span><i></i></div>' for k,(n,w) in enumerate([('HR',100),('Amministrazione',79),('Legale',50)]))+'</div></div>'),
 ('Matrice','<div class="mn-c mn-cen"><div class="mn-mx"><span></span>'+''.join(f'<span class="mn-mh">{x}</span>' for x in ['HR','AMM','LEG','ACQ'])+''.join(f'<span class="mn-mh">{r}</span>'+''.join(f'<i class="{"on" if (i,j) in [(0,1),(0,2),(1,3),(2,0),(3,1)] else ("x" if i==j else "")}" style="--d:{.2+(i*4+j)*.04:.2f}s"></i>' for j in range(4)) for i,r in enumerate(['HR','AMM','LEG','ACQ']))+'</div></div>'),
 ('Una frase',f'<div class="mn-c mn-cen"><p class="mn-big mn-in"{st(0)}><span class="mn-chip">HR</span> ha condiviso l’elenco dei neoassunti con <span class="mn-chip">Sicurezza</span></p><p class="mn-s mn-in"{st(2)}>Oggi · 08:12 · automatico</p></div>'),
 ('Passaggio verticale',f'<div class="mn-c mn-cen mn-vc"><span class="mn-n mn-in"{st(0)}>Commerciale</span><i class="mn-vw"></i><div class="mn-att mn-in"{st(2)}>{doc("DOC","#2B5797")}<span>Contratto Gamma</span></div><i class="mn-vw"></i><span class="mn-n mn-in"{st(4)}>Legale</span></div>'),
 ('Dipartimenti connessi',f'<div class="mn-c mn-cen">{lab("Dipartimenti connessi")}<div class="mn-chips">'+''.join(f'<span class="{"on" if o else ""} mn-in"{st(k)}>{n}</span>' for k,(n,o) in enumerate([('HR',1),('Amministrazione',1),('Legale',1),('Acquisti',1),('Commerciale',1),('Sicurezza',1),('Marketing',0),('IT',1)]))+f'</div><p class="mn-s">{N(7)} su 8 collegati</p></div>'),
]
# ---------- AI Governance: griglia a 2 colonne di widget KPI
def W(l,body,cls=''):return f'<div class="mn-w {cls}">{lab(l)}{body}</div>'
def K(n,suf='',f=''):return f'<b class="mn-k">{N(n,f)}{suf}</b>'
def dl(t,up=True):return f'<span class="mn-dl{"" if up else " dn"}">{t}</span>'
GV=[
 ('Quattro KPI','<div class="mn-g2">'+W('Costo mensile',K(1760,' €','k'))+W('Adozione',K(78,'%'))+W('Richieste',K(12480,'','k'))+W('Dati protetti',K(100,'%'))+'</div>'),
 ('KPI con andamento','<div class="mn-g2">'+W('Costo mensile',K(1760,' €','k')+spark([9,8,10,12,11,13,14]))+W('Adozione',K(78,'%')+spark([20,32,41,50,61,70,78]))+W('Richieste',K(12480,'','k')+spark([5,7,6,9,10,12,13]))+W('Tempo risparmiato',K(320,' h')+spark([3,5,8,9,12,14,16]))+'</div>'),
 ('KPI con grafici','<div class="mn-g2">'+W('Adozione',f'<div class="mn-wr">{ring(78,"sm")}{K(78,"%")}</div>')+W('Costo per mese',K(1760,' €','k')+bars([12,14,13,16,15,18],'sm'))+W('Modelli usati','<div class="mn-stk"><i style="--w:46%"></i><i style="--w:31%"></i><i style="--w:23%"></i></div><p class="mn-s">Interno · Claude · GPT</p>')+W('Dati protetti',K(100,'%'))+'</div>'),
 ('Sei widget piccoli','<div class="mn-g2 mn-g6">'+''.join(W(l,K(n,s,f)) for l,n,s,f in [('Costo',1760,' €','k'),('Adozione',78,'%',''),('Utenti',214,'',''),('Richieste',12480,'','k'),('Agenti attivi',36,'',''),('Flow attivi',14,'','')])+'</div>'),
 ('Uno grande e due piccoli','<div class="mn-g2">'+W('Adozione dell’AI',K(78,'%')+spark([20,32,41,50,61,70,78],w=400,hh=60),'mn-span')+W('Costo mensile',K(1760,' €','k'))+W('Persone attive',K(214))+'</div>'),
 ('KPI con variazione','<div class="mn-g2">'+W('Costo mensile',K(1760,' €','k')+dl('−8% sul mese',False))+W('Adozione',K(78,'%')+dl('+12 punti'))+W('Richieste',K(12480,'','k')+dl('+18%'))+W('Tempo risparmiato',K(320,' h')+dl('+40 h'))+'</div>'),
 ('KPI con soglie','<div class="mn-g2">'+W('Budget usato',K(64,'%')+'<div class="mn-pb"><i style="--w:64%"></i></div>')+W('Adozione',K(78,'%')+'<div class="mn-pb"><i style="--w:78%"></i></div>')+W('Formazione completata',K(91,'%')+'<div class="mn-pb"><i style="--w:91%"></i></div>')+W('Dati protetti',K(100,'%')+'<div class="mn-pb"><i style="--w:100%"></i></div>')+'</div>'),
 ('Classifiche','<div class="mn-g2">'+W('Per dipartimento','<div class="mn-hb sm">'+''.join(f'<div style="--w:{w}%;--d:{.3+k*.1:.1f}s"><span>{n}</span><i></i></div>' for k,(n,w) in enumerate([('Commerciale',100),('HR',72),('Legale',54)]))+'</div>')+W('Per modello','<div class="mn-hb sm">'+''.join(f'<div style="--w:{w}%;--d:{.3+k*.1:.1f}s"><span>{n}</span><i></i></div>' for k,(n,w) in enumerate([('Interno',100),('Claude',67),('GPT',50)]))+'</div>')+W('Costo mensile',K(1760,' €','k'))+W('Adozione',K(78,'%'))+'</div>'),
]
ALL=[MA,FL,CN,GV]
def apply_mn(h):
    s=h.index('<div class="slot" data-s="intelligence"');a=h.index('<div class="alt on" data-a="3"',s);b=end(h,a);x=h[a:b]
    x=x.replace('<div class="alt on" data-a="3"','<div class="alt" data-a="5"',1)
    for j in range(4):
        i=x.index(f'<article class="cd rv k{j}"');m=x.index('<div class="scr',i);e=end(x,m)
        V=ALL[j]
        pk='<div class="mn-pick" role="group" aria-label="Prove">'+''.join(f'<button type="button" data-v="{k}" title="{n}"{" class=on" if k==0 else ""}>{k+1}</button>' for k,(n,_) in enumerate(V))+f'<span class="mn-nm">{V[0][0]}</span></div>'
        body=''.join(f'<div class="mn-v{" on" if k==0 else ""}" data-k="{k}" data-n="{n}">{c}</div>' for k,(n,c) in enumerate(V))
        x=x[:m]+pk+f'<div class="scr mn mn{j}">{body}</div>'+x[e:]
    h=h[:b]+x+h[b:]
    i=h.index('META=')+5;d,kk=json.JSONDecoder().raw_decode(h[i:])
    nm=d['intelligence']['a'];nm+=['']*(4-len(nm));del nm[4:];nm.append('Prove minimali, 8 per componente')
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+kk:]
    return h.replace('</body>','<style>'+CSS+'</style><script>'+JS+'</script></body>',1)
JS=r'''(function(){function fmt(v,f){var r=String(Math.round(v));return f==='k'?r.replace(/\B(?=(\d{3})+(?!\d))/g,'.'):r}
function go(v){v.classList.remove('mngo');void v.offsetWidth;v.classList.add('mngo');
v.querySelectorAll('[data-mn]').forEach(function(e){var n=+e.dataset.mn,f=e.dataset.f,t0=performance.now();(function s(t){var p=Math.min(1,(t-t0)/1000);p=1-Math.pow(1-p,3);e.textContent=fmt(n*p,f);if(p<1)requestAnimationFrame(s)})(t0)});
v.querySelectorAll('[data-clock]').forEach(function(e){var a=e.dataset.clock.split('-'),A=+a[0],B=+a[1],t0=performance.now();(function s(t){var p=Math.min(1,(t-t0)/1100);p=1-Math.pow(1-p,3);var m=Math.round((A+(B-A)*p)/5)*5%1440;e.textContent=String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');if(p<1)requestAnimationFrame(s)})(t0)})}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.mn-pick button');if(!b)return;e.preventDefault();var p=b.parentNode,s=p.nextElementSibling,k=b.dataset.v;
p.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b)});p.querySelector('.mn-nm').textContent=b.title;
s.querySelectorAll('.mn-v').forEach(function(v){var on=v.dataset.k===k;v.classList.toggle('on',on);if(on)go(v)})});
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var v=e.target.querySelector('.mn-v.on');if(v&&!v.classList.contains('mngo'))go(v)}})},{threshold:.3});
function scan(){document.querySelectorAll('.scr.mn').forEach(function(s){if(!s._o){s._o=1;io.observe(s)}})}scan();setInterval(scan,1000)})();'''
CSS=r'''
.mn-pick{display:flex;align-items:center;gap:4px;margin:18px 0 10px;flex-wrap:wrap;align-self:stretch;width:100%}
.mn-pick button{all:unset;cursor:pointer;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;font-family:inherit;font-size:12px;font-weight:600;line-height:1;color:#9AA096;border:1px solid rgba(238,242,234,.14)}
.mn-pick button.on{background:#8EFF01;color:#0D0E0F;border-color:#8EFF01}
.mn-pick .mn-nm{margin-left:8px;font-size:12px;color:#9AA096}
.scr.mn{display:block!important;position:relative;color:#EEF2EA;font-size:13px;min-height:300px!important;padding:24px!important}
.mn-v{display:none;height:100%}.mn-v.on{display:block}
.mn .mn-c{display:flex;flex-direction:column;gap:12px;min-height:252px}
.mn .mn-cen{justify-content:center}.mn .mn-end{justify-content:flex-end}
.mn .mn-row{flex-direction:row;align-items:center;gap:28px}
.mn .mn-two{flex-direction:row;align-items:center;justify-content:space-around;text-align:left}
.mn p{margin:0}
.mn .mn-l{font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:#8A9086}
.mn .mn-s{font-size:13px;color:#9AA096;line-height:1.45}
.mn .mn-m{display:block;font-size:17px;font-weight:600;color:#F2F4F0;line-height:1.3;letter-spacing:-.01em}
.mn .mn-m2{font-size:17px;color:#F2F4F0}
.mn .mn-xl{font-size:72px;line-height:1;font-weight:640;letter-spacing:-.045em;color:#F2F4F0;font-variant-numeric:tabular-nums}
.mn .mn-l2{display:block;font-size:56px;line-height:1;font-weight:640;letter-spacing:-.04em;color:#F2F4F0;font-variant-numeric:tabular-nums}
.mn .mn-big{font-size:22px;line-height:1.35;font-weight:560;letter-spacing:-.015em;color:#F2F4F0}
.mn .mn-g{color:#8EFF01}
.mn .mn-tc{text-align:center}
.mn .mn-dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:#8EFF01;margin-right:8px;vertical-align:middle}
.mn .mn-ok{color:#8EFF01;font-weight:700}
.mn .mn-in{opacity:0;transform:translateY(8px);transition:opacity .45s var(--d,.1s),transform .45s var(--d,.1s)}
.mn .mngo .mn-in{opacity:1;transform:none}
.mn .mn-t{font-size:12px;color:#6E746C;text-align:center}
.mn .mn-bub{padding:14px 16px;border-radius:16px 16px 16px 4px;background:#202225;color:#EEF2EA;line-height:1.45;font-size:14px;max-width:92%}
.mn .mn-att{display:flex;align-items:center;gap:10px;padding:10px 14px;border-radius:12px;border:1px solid rgba(238,242,234,.12);align-self:flex-start}
.mn .mn-doc{font-style:normal;font-size:9.5px;font-weight:700;color:#fff;background:var(--c);border-radius:4px;padding:5px 4px;min-width:26px;text-align:center}
.mn .mn-chk{display:flex;gap:12px;align-items:center;font-size:16px;padding:12px 0;border-bottom:1px solid rgba(238,242,234,.08)}
.mn .mn-rg{width:140px;height:140px;flex:none;transform:rotate(-90deg)}.mn .mn-rg.sm{width:56px;height:56px}
.mn .mn-rb{fill:none;stroke:#222426;stroke-width:9}.mn .mn-rf{fill:none;stroke:#8EFF01;stroke-width:9;stroke-linecap:round;stroke-dasharray:100;stroke-dashoffset:100;transition:stroke-dashoffset 1.1s cubic-bezier(.3,.7,.2,1)}
.mn .mngo .mn-rf{stroke-dashoffset:calc(100 - var(--p))}
.mn .mn-tl{position:relative;height:96px;margin:18px 12px 0}
.mn .mn-tlb{position:absolute;left:0;right:0;top:6px;height:2px;background:#2A2D2F}
.mn .mn-tlb::after{content:"";position:absolute;inset:0;background:#8EFF01;transform:scaleX(0);transform-origin:left;transition:transform 1s .2s cubic-bezier(.3,.7,.2,1)}
.mn .mngo .mn-tlb::after{transform:scaleX(1)}
.mn .mn-tp{position:absolute;left:var(--x);top:0;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:4px;opacity:.25;transition:opacity .4s var(--d)}
.mn .mn-tl .mn-tp:nth-child(2){transform:none;align-items:flex-start}.mn .mn-tl .mn-tp:last-child{transform:translateX(-100%)!important;align-items:flex-end}
.mn .mngo .mn-tp{opacity:1}
.mn .mn-tp i{width:14px;height:14px;border-radius:50%;background:#8EFF01;margin-bottom:8px}.mn .mn-tp b{font-weight:600;color:#F2F4F0;font-variant-numeric:tabular-nums}.mn .mn-tp span{font-size:12px;color:#9AA096}
.mn .mn-pill{align-self:flex-start;padding:6px 12px;border-radius:99px;border:1px solid rgba(142,255,1,.35);color:#8EFF01;font-size:12.5px;margin-bottom:8px}
.mn .mn-pb{height:8px;border-radius:4px;background:#2A2D2F;overflow:hidden;margin:6px 0 2px}
.mn .mn-pb i{display:block;height:100%;width:var(--w);background:#8EFF01;border-radius:4px;transform:scaleX(0);transform-origin:left;transition:transform 1s .2s cubic-bezier(.3,.7,.2,1)}
.mn .mngo .mn-pb i{transform:scaleX(1)}
.mn .mn-pg{width:110px;height:146px;flex:none;border-radius:8px;background:#EEF2EA;padding:16px 14px;display:flex;flex-direction:column;gap:7px}
.mn .mn-pg i{height:5px;border-radius:3px;background:#C9CDC6}.mn .mn-pg i.h{height:9px;width:70%;background:#0D0E0F}.mn .mn-pg i.s{width:60%}
.mn .mn-tgr{display:flex;align-items:center;gap:10px;margin-top:8px}
.mn .mn-tg{width:34px;height:20px;border-radius:99px;background:#2A2D2F;position:relative;flex:none;font-style:normal}
.mn .mn-tg::after{content:"";position:absolute;top:3px;left:3px;width:14px;height:14px;border-radius:50%;background:#6E746C;transition:transform .3s .6s,background .3s .6s}
.mn .mn-tg.on{transition:background .3s .6s}.mn .mngo .mn-tg.on{background:#8EFF01}.mn .mngo .mn-tg.on::after{transform:translateX(14px);background:#0D0E0F}
.mn .mn-box{padding:16px 18px;border-radius:14px;border:1px solid rgba(238,242,234,.12);display:flex;flex-direction:column;gap:6px}
.mn .mn-box.mn-lime{border-color:rgba(142,255,1,.45)}
.mn .mn-arr{font-style:normal;text-align:center;color:#8EFF01;font-size:18px}
.mn .mn-not{display:flex;gap:14px;padding:18px;border-radius:16px;background:#202225;border:1px solid rgba(142,255,1,.25)}
.mn .mn-not div{display:flex;flex-direction:column;gap:4px}
.mn .mn-bell{width:36px;height:36px;border-radius:10px;background:#8EFF01;color:#0D0E0F;display:grid;place-items:center;flex:none;font-size:10px}
.mn .mn-li{display:flex;align-items:center;gap:12px;padding:13px 0;border-bottom:1px solid rgba(238,242,234,.08);font-size:14px}
.mn .mn-li>.mn-tg,.mn .mn-li>b:last-child,.mn .mn-li .mn-r{margin-left:auto}
.mn .mn-tm{color:#6E746C;font-variant-numeric:tabular-nums;min-width:44px}
.mn .mn-bars{display:flex;align-items:flex-end;gap:8px;height:110px;margin-top:auto}.mn .mn-bars.sm{height:48px;gap:5px;margin-top:10px}
.mn .mn-bars i{flex:1;height:var(--h);border-radius:5px 5px 2px 2px;background:#2A2D2F;transform:scaleY(0);transform-origin:bottom;transition:transform .7s cubic-bezier(.2,.8,.2,1) var(--d)}
.mn .mn-bars i:last-child{background:#8EFF01}.mn .mngo .mn-bars i{transform:scaleY(1)}
.mn .mn-steps{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.mn .mn-steps>div{display:flex;flex-direction:column;gap:6px;padding:16px 14px;border-radius:14px;border:1px solid rgba(238,242,234,.12)}
.mn .mn-steps i{font-style:normal;width:22px;height:22px;border-radius:50%;background:#8EFF01;color:#0D0E0F;display:grid;place-items:center;font-size:11px;font-weight:700;margin-bottom:6px}
.mn .mn-steps b{color:#F2F4F0;font-weight:600}.mn .mn-steps span{font-size:12px;color:#9AA096}
.mn .mn-pair{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:0}
.mn .mn-n{padding:12px 16px;border-radius:99px;background:#202225;border:1px solid rgba(238,242,234,.12);font-weight:600;color:#F2F4F0;white-space:nowrap}
.mn .mn-wire{position:relative;height:2px;background:#2A2D2F;display:block}
.mn .mn-wire::before{content:"";position:absolute;inset:0;background:#8EFF01;transform:scaleX(0);transform-origin:left;transition:transform .8s .3s}
.mn .mngo .mn-wire::before{transform:scaleX(1)}
.mn .mn-pk{position:absolute;top:50%;left:0;transform:translate(-50%,-50%);opacity:0;transition:left 1s .6s cubic-bezier(.4,0,.2,1),opacity .3s .5s}
.mn .mngo .mn-pk{left:50%;opacity:1}
.mn .mn-net{position:relative;height:230px;margin:0 30px}
.mn .mn-net svg{position:absolute;inset:0;width:100%;height:100%}.mn .mn-net path{fill:none;stroke:#8EFF01;stroke-width:1.4;vector-effect:non-scaling-stroke;opacity:0;transition:opacity .6s .2s}
.mn .mngo .mn-net path{opacity:.7}
.mn .mn-hub{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:54px;height:54px;border-radius:50%;background:#8EFF01;color:#0D0E0F;display:grid;place-items:center;font-weight:700}
.mn .mn-dn{position:absolute;transform:translate(-50%,-50%);padding:8px 12px;border-radius:99px;background:#202225;border:1px solid rgba(238,242,234,.12);font-size:12.5px;white-space:nowrap;opacity:0;transition:opacity .4s var(--d)}
.mn .mngo .mn-dn{opacity:1}
.mn .mn-hb{display:flex;flex-direction:column;gap:12px;margin-top:auto}.mn .mn-hb.sm{gap:8px;margin-top:6px}
.mn .mn-hb>div{display:grid;grid-template-columns:120px 1fr;align-items:center;gap:12px;color:#C9CDC6}.mn .mn-hb.sm>div{grid-template-columns:80px 1fr;font-size:12px}
.mn .mn-hb i{height:8px;border-radius:4px;background:#2A2D2F;position:relative;overflow:hidden}
.mn .mn-hb i::after{content:"";position:absolute;inset:0;width:var(--w);background:#8EFF01;border-radius:4px;transform:scaleX(0);transform-origin:left;transition:transform .8s var(--d)}
.mn .mngo .mn-hb i::after{transform:scaleX(1)}
.mn .mn-mx{display:grid;grid-template-columns:44px repeat(4,1fr);gap:8px;align-items:center;justify-items:center}
.mn .mn-mh{font-size:11px;color:#8A9086;letter-spacing:.04em}
.mn .mn-mx i{width:100%;aspect-ratio:1.6;border-radius:8px;background:#18191B;transition:background .4s var(--d)}
.mn .mn-mx i.x{background:transparent}.mn .mngo .mn-mx i.on{background:#8EFF01}
.mn .mn-chip{display:inline-block;padding:2px 10px;border-radius:99px;border:1px solid rgba(142,255,1,.45);color:#8EFF01;font-size:.8em;vertical-align:.12em}
.mn .mn-vc{align-items:center;gap:0}
.mn .mn-vw{display:block;width:2px;height:26px;background:#8EFF01;opacity:.6}
.mn .mn-chips{display:flex;flex-wrap:wrap;gap:8px}
.mn .mn-chips span{padding:8px 14px;border-radius:99px;border:1px solid rgba(238,242,234,.12);color:#6E746C;font-size:13px}
.mn .mn-chips span.on{border-color:rgba(142,255,1,.45);color:#EEF2EA}
.mn .mn-g2{display:grid;grid-template-columns:1fr 1fr;gap:10px;min-height:252px}
.mn .mn-w{display:flex;flex-direction:column;gap:8px;padding:16px;border-radius:14px;background:#18191B;border:1px solid rgba(238,242,234,.06);min-width:0}
.mn .mn-w.mn-span{grid-column:1/-1}
.mn .mn-k{font-size:32px;line-height:1;font-weight:640;letter-spacing:-.03em;color:#F2F4F0;font-variant-numeric:tabular-nums;margin-top:auto}
.mn .mn-g6 .mn-k{font-size:26px}.mn .mn-g6 .mn-w{padding:13px 14px}
.mn .mn-sp{width:100%;height:36px;overflow:visible}.mn .mn-span .mn-sp{height:56px}
.mn .mn-sp{clip-path:inset(-10% 100% -10% 0);transition:clip-path 1.1s .2s cubic-bezier(.3,.7,.2,1)}.mn .mn-sp path{fill:none;stroke:#8EFF01;stroke-width:2;vector-effect:non-scaling-stroke}
.mn .mngo .mn-sp{clip-path:inset(-10% 0 -10% 0)}
.mn .mn-wr{display:flex;align-items:center;gap:14px;margin-top:auto}.mn .mn-wr .mn-k{margin:0}
.mn .mn-stk{display:flex;height:10px;border-radius:5px;overflow:hidden;gap:2px;margin-top:auto}
.mn .mn-stk i{width:var(--w);background:#8EFF01;transform:scaleX(0);transform-origin:left;transition:transform .8s .2s}.mn .mn-stk i:nth-child(2){background:#9AA096}.mn .mn-stk i:nth-child(3){background:#4A4D4F}
.mn .mngo .mn-stk i{transform:scaleX(1)}
.mn .mn-dl{font-size:12px;color:#8EFF01}.mn .mn-dl.dn{color:#8EFF01}
@media(max-width:900px){.scr.mn{padding:18px!important}.mn .mn-xl{font-size:56px}.mn .mn-l2{font-size:44px}.mn .mn-big{font-size:19px}.mn .mn-rg{width:110px;height:110px}.mn .mn-rg.sm{width:44px;height:44px}.mn .mn-hb.sm>div{grid-template-columns:1fr;gap:4px}.mn .mn-k{font-size:26px}.mn .mn-g6 .mn-k{font-size:22px}.mn .mn-hb>div{grid-template-columns:96px 1fr}.mn .mn-steps{grid-template-columns:1fr}.mn .mn-net{margin:0}.mn .mn-row{gap:18px}.mn .mn-pg{width:84px;height:112px}}
'''
# Fabio 28/12 09:59: Governance = 3 «KPI con grafici», Connect = 5 «Matrice». My Agent e AI Flow troppo minimali, non si capiscono;
# My Agent NON è il lavoro notturno: è un assistente personale sempre connesso a cui si danno compiti, istruzioni, con cui si lavora insieme.
def hdr(t,r=''):return f'<div class="mn-hd"><span>{t}</span>{r}</div>'
LIVE='<span class="mn-live"><span class="mn-dot"></span>Connesso</span>'
def me(t,k):return f'<div class="mn-q mn-in"{st(k)}>{t}</div>'
def ag(t,k):return f'<div class="mn-a mn-in"{st(k)}><span class="mn-av">A</span><div>{t}</div></div>'
def sta(t,c=''):return f'<span class="mn-st {c}">{t}</span>'
MA=[
 ('Un compito in chat','<div class="mn-c">'+hdr('My Agent',LIVE)+me('Prepara l’offerta per Gamma partendo da quella dell’anno scorso.',0)+ag('Fatto. Ho aggiornato prezzi e condizioni dal CRM.',2)+f'<div class="mn-att mn-in"{st(4)}>{doc("DOC","#2B5797")}<span>Offerta Gamma 2027</span><b class="mn-g mn-r">Apri</b></div></div>'),
 ('Compiti assegnati','<div class="mn-c">'+hdr('I miei compiti',LIVE)+''.join(f'<div class="mn-li mn-in"{st(k)}><span>{t}</span>{sta(s,c)}</div>' for k,(t,s,c) in enumerate([('Riepilogo vendite della settimana','Fatto','sok'),('Bozza risposta al fornitore Delta','Fatto','sok'),('Analisi contratti in scadenza','In corso','srun'),('Agenda riunione di lunedì','Da approvare','swait')]))+f'<div class="mn-inp mn-in"{st(5)}>Assegna un compito…<i>↑</i></div></div>'),
 ('Le istruzioni','<div class="mn-c">'+hdr('Come lavoro con te')+''.join(f'<div class="mn-ins mn-in"{st(k)}><b>{a}</b><span>{b}</span></div>' for k,(a,b) in enumerate([('Tono','Formale con clienti e fornitori'),('Ogni venerdì','Riepilogo vendite alle 17:00'),('Prima di inviare','Chiedimi sempre conferma'),('Fonti','CRM, email, cartella Offerte')]))+f'<div class="mn-inp mn-in"{st(5)}>Aggiungi un’istruzione…<i>+</i></div></div>'),
 ('Lavoriamo insieme','<div class="mn-c">'+hdr('Relazione trimestrale · bozza')+'<div class="mn-dc"><i class="h"></i><i></i><i class="s"></i>'+f'<div class="mn-sug mn-in"{st(2)}><p class="mn-l">Proposta di My Agent</p><p>Ho reso più chiaro il paragrafo sui ricavi e aggiunto il confronto con il 2025.</p><div class="mn-bt"><span class="on">Accetta</span><span>Modifica</span></div></div><i></i><i class="s"></i></div></div>'),
 ('La giornata insieme','<div class="mn-c">'+hdr('Oggi',LIVE)+''.join(f'<div class="mn-dy mn-in"{st(k)}><span class="mn-tm">{t}</span><span class="mn-who {w}">{"Tu" if w=="u" else "Agent"}</span><span>{x}</span></div>' for k,(t,w,x) in enumerate([('09:00','u','Chiedi il riepilogo delle email urgenti'),('09:01','a','Invia 4 email in evidenza con le risposte pronte'),('11:30','a','Ricorda la call con Gamma e prepara i punti'),('15:10','u','Chiedi di aggiornare il budget marketing'),('15:14','a','Aggiorna il file e segnala 2 scostamenti')]))+'</div>'),
 ('Sta lavorando','<div class="mn-c">'+hdr('My Agent',LIVE)+me('Confronta le tre offerte dei fornitori e dimmi quale conviene.',0)+f'<div class="mn-run mn-in"{st(2)}>'+''.join(f'<div class="mn-rs" style="--d:{.6+k*.35:.2f}s"><b class="mn-ok">✓</b><span>{t}</span></div>' for k,t in enumerate(['Letti 3 PDF dalla tua email','Confrontati prezzi e tempi di consegna','Verificato lo storico nel gestionale']))+'</div>'+ag('Conviene Delta: −8% e consegna in 10 giorni.',6)+'</div>'),
 ('Sempre connesso','<div class="mn-c mn-row mn-agent"><div class="mn-ac mn-in"'+st(0)+'><span class="mn-av lg">A</span><b class="mn-m">My Agent</b><p class="mn-s"><span class="mn-dot"></span>Sempre connesso</p><p class="mn-s">3 compiti in corso</p></div><div class="mn-srcs">'+''.join(f'<div class="mn-src mn-in"{st(k+1)}><span>{t}</span><b class="mn-ok">●</b></div>' for k,t in enumerate(['Email','Calendario','CRM','Gestionale','Teams','Documenti']))+'</div></div>'),
 ('Ti chiede conferma','<div class="mn-c">'+hdr('My Agent',LIVE)+me('Rispondi a Delta che accettiamo la proposta.',0)+ag('Ecco la bozza. La invio a nome tuo?',2)+f'<div class="mn-bub2 mn-in"{st(3)}>Gentile Marco, confermiamo l’accettazione della vostra proposta del 12 dicembre…</div><div class="mn-bt mn-in"{st(5)}><span class="on">Invia</span><span>Modifica</span></div></div>'),
]
FL=[
 ('Scheda del flow','<div class="mn-c">'+hdr('Flow · Fatture scadute',f'<span class="mn-tgr">{tg()}<b>Attivo</b></span>')+''.join(f'<div class="mn-fd mn-in"{st(k)}><span>{a}</span><b>{b}</b></div>' for k,(a,b) in enumerate([('Quando','Una fattura passiva scade da 15 giorni'),('Controlla','Ogni mattina alle 08:00 nel gestionale'),('Allora','Avvisa Amministrazione su Teams')]))+f'<p class="mn-s mn-in"{st(4)}>Ultimo controllo oggi 08:00 · <b class="mn-g">3 fatture trovate</b></p></div>'),
 ('Scritto a parole','<div class="mn-c">'+hdr('Nuovo flow')+f'<div class="mn-inp big mn-in"{st(0)}>Avvisami quando un ordine è in ritardo di oltre 5 giorni</div><p class="mn-l mn-in"{st(2)}>Il flow creato</p>'+''.join(f'<div class="mn-fd mn-in"{st(k+3)}><span>{a}</span><b>{b}</b></div>' for k,(a,b) in enumerate([('Quando','Ordine in ritardo &gt; 5 giorni'),('Allora','Notifica a te e ad Acquisti')]))+'</div>'),
 ('I miei flow','<div class="mn-c">'+hdr('I miei flow','<span class="mn-s">4 attivi</span>')+''.join(f'<div class="mn-li mn-in"{st(k)}><span><b class="mn-w6">{a}</b><br><span class="mn-s">{b}</span></span>{tg(o)}</div>' for k,(a,b,o) in enumerate([('Fatture scadute','Avvisa Amministrazione',1),('Ordini in ritardo','Prepara il sollecito',1),('Contratti in scadenza','Avvisa Legale 30 giorni prima',1),('Nuovo dipendente','Avvisa Sicurezza e IT',1)]))+'</div>'),
 ('Dalla regola alla notifica','<div class="mn-c mn-cen">'+f'<div class="mn-box mn-in"{st(0)}>{lab("Flow")}<b class="mn-m">Contratto in scadenza entro 30 giorni → avvisa Legale</b></div><i class="mn-arr mn-in"{st(1)}>↓</i><div class="mn-not mn-in"{st(2)}><span class="mn-bell">●</span><div>{lab("Teams · Legale · 09:00")}<b class="mn-m">2 contratti scadono entro 30 giorni</b><p class="mn-s">Fornitore Delta · Cliente Gamma</p></div></div></div>'),
 ('Schema del flow','<div class="mn-c mn-cen">'+''.join(f'<div class="mn-fs mn-in"{st(k*2)}><i>{a}</i><div><p class="mn-l">{b}</p><b>{c}</b></div></div>'+('<i class="mn-vw2"></i>' if k<2 else '') for k,(a,b,c) in enumerate([('1','Evento','Nuovo ordine nel gestionale'),('2','Condizione','Importo oltre 50.000 €'),('3','Azione','Chiedi approvazione alla Direzione')]))+'</div>'),
 ('Attività di oggi','<div class="mn-c">'+hdr('Flow eseguiti oggi','<span class="mn-s">12</span>')+''.join(f'<div class="mn-dy mn-in"{st(k)}><span class="mn-tm">{t}</span><span><b class="mn-w6">{a}</b><br><span class="mn-s">{b}</span></span></div>' for k,(t,a,b) in enumerate([('08:00','Fatture scadute','3 trovate · Amministrazione avvisata'),('09:30','Ordini in ritardo','6 trovati · solleciti pronti'),('11:00','Contratti in scadenza','2 trovati · Legale avvisato')]))+'</div>'),
 ('Cosa ha trovato','<div class="mn-c">'+hdr('Flow · Ordini in ritardo','<span class="mn-s">oggi 09:30</span>')+''.join(f'<div class="mn-li mn-in"{st(k)}><span>{a}</span><span class="mn-s">{b}</span><b class="mn-g">{c}</b></div>' for k,(a,b,c) in enumerate([('Ordine 4521','Delta','+7 giorni'),('Ordine 4533','Omega','+6 giorni'),('Ordine 4540','Sigma','+9 giorni')]))+f'<div class="mn-bt mn-in"{st(4)}><span class="on">Invia i solleciti</span><span>Vedi tutti</span></div></div>'),
 ('Modelli pronti','<div class="mn-c">'+hdr('Modelli di flow')+'<div class="mn-g2 mn-tpl">'+''.join(f'<div class="mn-w mn-in"{st(k)}><b class="mn-w6">{a}</b><span class="mn-s">{b}</span><span class="mn-add">{"Attivo" if k<2 else "+ Attiva"}</span></div>' for k,(a,b) in enumerate([('Fatture scadute','Avvisa Amministrazione'),('Ordini in ritardo','Prepara i solleciti'),('Contratti in scadenza','Avvisa Legale'),('Nuovo dipendente','Avvisa Sicurezza e IT')]))+'</div></div>'),
]
ALL=[MA,FL,[CN[4]],[GV[2]]]
_mn=apply_mn
def apply_mn(h):
    h=_mn(h)
    # card a prova unica: niente selettore
    h=re.sub(r'<div class="mn-pick" role="group" aria-label="Prove"><button type="button" data-v="0" title="[^"]*" class=on>1</button><span class="mn-nm">[^<]*</span></div>','',h)
    return h.replace('</body>','<style>'+CSS2+'</style></body>',1)
CSS2=r'''
.mn .mn-hd{display:flex;justify-content:space-between;align-items:center;font-size:12.5px;color:#9AA096;padding-bottom:4px}
.mn .mn-hd>span:first-child{color:#C9CDC6;font-weight:600}
.mn .mn-live{display:flex;align-items:center;font-size:12px;color:#9AA096}
.mn .mn-q{align-self:flex-end;max-width:85%;padding:12px 14px;border-radius:16px 16px 4px 16px;background:#EEF2EA;color:#0D0E0F;font-size:14px;line-height:1.4}
.mn .mn-a{display:flex;gap:10px;align-items:flex-start;max-width:90%}
.mn .mn-a>div{padding:12px 14px;border-radius:16px 16px 16px 4px;background:#202225;font-size:14px;line-height:1.4}
.mn .mn-av{width:28px;height:28px;border-radius:50%;background:#8EFF01;color:#0D0E0F;display:grid;place-items:center;font-weight:700;font-size:12px;flex:none}
.mn .mn-av.lg{width:56px;height:56px;font-size:20px;margin-bottom:8px}
.mn .mn-att .mn-r{margin-left:18px;font-size:12.5px}
.mn .mn-st{font-size:11.5px;padding:4px 10px;border-radius:99px;border:1px solid rgba(238,242,234,.14);color:#9AA096;margin-left:auto;white-space:nowrap}
.mn .mn-st.sok{color:#8EFF01;border-color:rgba(142,255,1,.4)}.mn .mn-st.srun{color:#EEF2EA}.mn .mn-st.swait{color:#0D0E0F;background:#8EFF01;border-color:#8EFF01}
.mn .mn-inp{display:flex;justify-content:space-between;align-items:center;margin-top:auto;padding:12px 14px;border-radius:14px;border:1px solid rgba(238,242,234,.14);color:#6E746C;font-size:13.5px}
.mn .mn-inp i{font-style:normal;width:26px;height:26px;border-radius:50%;background:#8EFF01;color:#0D0E0F;display:grid;place-items:center;font-weight:700}
.mn .mn-inp.big{margin-top:0;color:#F2F4F0;font-size:15px;line-height:1.4;border-color:rgba(142,255,1,.4)}
.mn .mn-ins{display:grid;grid-template-columns:110px 1fr;gap:12px;padding:11px 0;border-bottom:1px solid rgba(238,242,234,.08);font-size:13.5px}
.mn .mn-ins b{color:#8A9086;font-weight:500}
.mn .mn-dc{display:flex;flex-direction:column;gap:8px;padding:18px;border-radius:12px;background:#EEF2EA}
.mn .mn-dc>i{height:6px;border-radius:3px;background:#C9CDC6}.mn .mn-dc>i.h{height:10px;width:55%;background:#0D0E0F;margin-bottom:4px}.mn .mn-dc>i.s{width:70%}
.mn .mn-sug{margin:6px -6px;padding:14px;border-radius:12px;background:#0D0E0F;color:#EEF2EA;font-size:13.5px;line-height:1.45;border:1px solid rgba(142,255,1,.5)}
.mn .mn-sug p+p{margin-top:6px}
.mn .mn-bt{display:flex;gap:8px;margin-top:10px}.mn .mn-bt span{padding:7px 14px;border-radius:99px;border:1px solid rgba(238,242,234,.18);font-size:12.5px;color:#EEF2EA}
.mn .mn-bt span.on{background:#8EFF01;border-color:#8EFF01;color:#0D0E0F;font-weight:600}
.mn .mn-dy{display:flex;gap:12px;align-items:baseline;padding:9px 0;border-bottom:1px solid rgba(238,242,234,.08);font-size:13.5px;line-height:1.4}
.mn .mn-who{flex:none;font-size:11px;padding:2px 8px;border-radius:99px;border:1px solid rgba(238,242,234,.16);color:#9AA096;min-width:44px;text-align:center}
.mn .mn-who.a{color:#8EFF01;border-color:rgba(142,255,1,.4)}
.mn .mn-run{display:flex;flex-direction:column;gap:8px;padding:12px 14px;border-radius:12px;border:1px solid rgba(238,242,234,.1);margin-left:38px}
.mn .mn-rs{display:flex;gap:10px;font-size:13px;color:#C9CDC6;opacity:0;transition:opacity .4s var(--d)}.mn .mngo .mn-rs{opacity:1}
.mn .mn-agent{align-items:stretch}
.mn .mn-ac{flex:1;display:flex;flex-direction:column;justify-content:center;gap:6px}
.mn .mn-srcs{flex:1.2;display:grid;grid-template-columns:1fr 1fr;gap:8px;align-content:center}
.mn .mn-src{display:flex;justify-content:space-between;align-items:center;padding:12px 14px;border-radius:12px;background:#18191B;border:1px solid rgba(238,242,234,.06);font-size:13px}
.mn .mn-src .mn-ok{font-size:9px}
.mn0 .mn-bub2{padding:12px 14px;border-radius:12px;border:1px dashed rgba(238,242,234,.22);color:#C9CDC6;font-size:13px;line-height:1.45;margin-left:38px}
.mn0 .mn-bt.mn-in{margin-left:38px;margin-top:0}
.mn .mn-fd{display:grid;grid-template-columns:84px 1fr;gap:12px;align-items:baseline;padding:13px 14px;border-radius:12px;background:#18191B;border:1px solid rgba(238,242,234,.06);font-size:14px}
.mn .mn-fd span{color:#8EFF01;font-size:12.5px}.mn .mn-fd b{font-weight:500;color:#F2F4F0}
.mn .mn-hd .mn-tgr{margin:0;gap:8px}.mn .mn-hd .mn-tgr b{color:#EEF2EA;font-weight:500}
.mn .mn-w6{font-weight:600;color:#F2F4F0}
.mn .mn-fs{display:flex;gap:14px;align-items:center;padding:14px 16px;border-radius:14px;border:1px solid rgba(238,242,234,.12)}
.mn .mn-fs i{font-style:normal;width:26px;height:26px;border-radius:50%;background:#8EFF01;color:#0D0E0F;display:grid;place-items:center;font-weight:700;font-size:12px;flex:none}
.mn .mn-fs b{display:block;margin-top:3px;font-weight:500;color:#F2F4F0;font-size:14px}
.mn .mn-vw2{display:block;width:2px;height:14px;background:rgba(142,255,1,.6);margin-left:28px}
.mn .mn-tpl{min-height:0}.mn .mn-tpl .mn-w{gap:4px}
.mn .mn-add{margin-top:10px;font-size:12px;color:#8EFF01}
@media(max-width:900px){.mn .mn-agent{flex-direction:column}.mn .mn-ins{grid-template-columns:90px 1fr}.mn .mn-run,.mn .mn-bub2,.mn .mn-bt.mn-in{margin-left:0}.mn .mn-dy{font-size:13px}}
'''
# Fabio 28/12 10:25: My Agent = prova 1 con l'anteprima del documento sotto, a riempire lo spazio.
# AI Flow = 4 card con interruttore acceso/spento, sulla falsa riga dei widget di AI Governance.
MA1=('Un compito in chat','<div class="mn-c">'+hdr('My Agent',LIVE)+me('Prepara l’offerta per Gamma partendo da quella dell’anno scorso.',0)+ag('Fatto. Ho aggiornato prezzi e condizioni dal CRM.',2)
 +f'<div class="mn-dp mn-in"{st(4)}><div class="mn-dph">{doc("DOC","#2B5797")}<span>Offerta Gamma 2027</span><b class="mn-g">Apri</b></div><div class="mn-dpp"><i class="h"></i><i></i><i class="s"></i><i></i><i class="t"></i><i></i><i class="s"></i><i></i><i class="t"></i><i></i><i></i><i class="s"></i><i class="t"></i><i></i><i class="s"></i></div></div></div>')
def fw(cat,t,d,on,k):return f'<div class="mn-w mn-fw mn-in"{st(k)}><div class="mn-fwh">{lab(cat)}{tg(on)}</div><b class="mn-w6">{t}</b><span class="mn-s">{d}</span></div>'
FL1=('Quattro flow','<div class="mn-g2">'+fw('Finanza','Fatture scadute','Avvisa dopo 15 giorni',1,0)+fw('Acquisti','Ordini in ritardo','Prepara il sollecito',1,1)+fw('Legale','Contratti in scadenza','Avvisa 30 giorni prima',1,2)+fw('HR','Nuovo dipendente','Avvisa Sicurezza e IT',0,3)+'</div>')
ALL=[[MA1],[FL1],[CN[4]],[GV[2]]]
CSS2+=r'''
.mn .mn-dp{border-radius:14px;border:1px solid rgba(238,242,234,.12);overflow:hidden;margin-top:4px}
.mn .mn-dph{display:flex;align-items:center;gap:10px;padding:11px 14px;font-size:13.5px}.mn .mn-dph b{margin-left:auto;font-size:12.5px}
.mn .mn-dpp{display:flex;flex-direction:column;gap:8px;margin:0 14px;padding:20px 22px 30px;background:#EEF2EA;border-radius:8px 8px 0 0}
.mn .mn-dpp i{height:6px;border-radius:3px;background:#C9CDC6}.mn .mn-dpp i.h{height:10px;width:50%;background:#0D0E0F;margin-bottom:6px}.mn .mn-dpp i.s{width:72%}.mn .mn-dpp i.t{width:38%;background:#0D0E0F;height:7px;margin-top:6px}
.mn .mn-fw{gap:6px}.mn .mn-fwh{display:flex;justify-content:space-between;align-items:center;margin-bottom:auto;padding-bottom:18px}
.mn .mn-fw .mn-w6{font-size:17px;letter-spacing:-.01em}
'''
CSS2+=r'''
.mn1 .mn-g2{min-height:330px}.mn1 .mn-v.on,.mn1 .mn-v.on>.mn-g2{height:100%}
.mn1 .mn-fw .mn-l{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
@media(max-width:900px){.mn1 .mn-g2{min-height:0}.mn .mn-fwh{flex-direction:column-reverse;align-items:flex-start;gap:12px;padding-bottom:14px}.mn1 .mn-fw .mn-l{max-width:100%}.mn .mn-fw .mn-w6{font-size:15.5px}}
'''
# Fabio 28/12 10:35: «implementa le versioni scelte»: le schermate minimali diventano la sezione Dmood Intelligence (alt 3), via le prove 4 e 5.
_mn2=apply_mn
def apply_mn(h):
    h=_mn2(h)
    s=h.index('<div class="slot" data-s="intelligence"')
    a3=h.index('<div class="alt on" data-a="3"',s);b3=end(h,a3);h=h[:a3]+h[b3:]
    a4=h.index('<div class="alt" data-a="4"',s);b4=end(h,a4);h=h[:a4]+h[b4:]
    a5=h.index('<div class="alt" data-a="5"',s);h=h[:a5]+'<div class="alt on" data-a="3"'+h[a5+len('<div class="alt" data-a="5"'):]
    i=h.index('META=')+5;d,kk=json.JSONDecoder().raw_decode(h[i:])
    nm=d['intelligence']['a'];del nm[3:];nm[2:3]=['Schermate minimali scelte']
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+kk:]
    return h
# Fabio 28/12 10:36: messaggio della persona su lime; documento stretto, in proporzione A4 piccola.
CSS2+=r'''
.mn0 .mn-q{background:#8EFF01;color:#0D0E0F}
.mn0 .mn-dp{align-self:flex-start;margin-left:38px;display:flex;align-items:flex-end;gap:14px;border:0;overflow:visible}
.mn0 .mn-dpp{order:-1;margin:0;width:118px;aspect-ratio:1/1.414;padding:14px 12px;gap:6px;border-radius:6px;box-shadow:0 0 0 1px rgba(238,242,234,.1)}
.mn0 .mn-dpp i{height:4px}.mn0 .mn-dpp i.h{height:7px;margin-bottom:4px}.mn0 .mn-dpp i.t{height:5px;margin-top:4px}
.mn0 .mn-dph{flex-direction:column;align-items:flex-start;gap:8px;padding:0 0 4px}.mn0 .mn-dph b{margin-left:0}
'''
# Fabio 28/12 11:38: via l'effetto per cui al passaggio del mouse le card di «Cosa comprende» si allargano e si spostano (e si sollevano).
CSS2+=r'''
html body .slot[data-s=intelligence] .L7.L7:has(.cd:hover) .k0,html body .slot[data-s=intelligence] .L7.L7:has(.cd:hover) .k3,html body .slot[data-s=intelligence] .L7.L7.sw .k0,html body .slot[data-s=intelligence] .L7.L7.sw .k3{flex-basis:calc(58.333% - var(--gut)/2)!important}
html body .slot[data-s=intelligence] .L7.L7:has(.cd:hover) .k1,html body .slot[data-s=intelligence] .L7.L7:has(.cd:hover) .k2,html body .slot[data-s=intelligence] .L7.L7.sw .k1,html body .slot[data-s=intelligence] .L7.L7.sw .k2{flex-basis:calc(41.667% - var(--gut)/2)!important}
html body .slot[data-s=intelligence] .L7 .cd.cd,html body .slot[data-s=intelligence] .L7 .cd.cd:hover{transform:none!important;transition:opacity .5s ease!important}
'''
