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
