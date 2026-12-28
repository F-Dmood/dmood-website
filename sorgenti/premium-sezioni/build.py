# 10 versioni premium per sezione (Fabio, 2026-12-14 20:43): stesso layout, piccoli elementi di tendenza,
# coerenti su tutte le sezioni. Ogni .slot riceve data-pv="0..10". Pulsante «Premium» con pannello a tutto
# schermo (solo scelte premium) + selettore rapido in basso per la sezione in vista. db sito-finale/premium2.
V=[
 ("Editoriale","Filetto sopra l'intestazione, titolini in maiuscoletto con riga di servizio, ultima parola del titolo in corsivo serif, numeri in serif."),
 ("Griglia tecnica","Colonne della griglia visibili in filigrana e crocini agli angoli delle card, come un progetto tecnico."),
 ("Luce","Alone morbido dietro l'intestazione, titoli con sfumatura di luce, card con bordo superiore luminoso."),
 ("Mono","Titolini ed etichette in carattere monospaziato tra parentesi, con quadratino di stato: tono da prodotto tecnologico."),
 ("Vetro","Card in vetro smerigliato con bordo a gradiente e luci sfocate dietro."),
 ("Numeri fantasma","Numero della sezione grande e trasparente dietro il titolo, card numerate 01, 02, 03."),
 ("Bordo vivo","Una luce scorre lentamente lungo il bordo delle card."),
 ("Texture a punti","Griglia di punti sfumata dietro l'intestazione e una grana leggera sulle card."),
 ("Svizzero","Card senza fondo né bordo: solo un filetto in alto, più aria, quadratino come marcatore dei titolini."),
 ("Profondità","Card su più livelli con ombre morbide stratificate, angoli più ampi e luce sul bordo alto."),
]
C=":is(.lv,.cd,.stk,.prow,.p3>.c-4,.nb)"
def P(n): return f'.slot[data-pv="{n}"]'
CSS=f"""
/* ===== 10 versioni premium per sezione ===== */
.slot section{{--pvc:238,242,234;--pva:142,255,1}}
.slot :is(.mpl,.paper){{--pvc:18,19,20;--pva:18,19,20}}
html.dkt .slot :is(.mpl,.paper){{--pvc:238,242,234;--pva:142,255,1}}
.pvl{{display:inline}}
/* 1 Editoriale */
{P(1)} .hd{{border-top:1px solid rgba(var(--pvc),.22);padding-top:22px}}
{P(1)} :is(.hd>.lab,.w>.lab:first-child,.stick>.lab:first-child){{text-transform:uppercase;letter-spacing:.14em;font-size:12px!important;display:flex!important;justify-content:space-between;gap:16px;opacity:1}}
{P(1)} :is(.hd>.lab,.w>.lab:first-child)::after{{content:"Dmood — AI First";letter-spacing:.14em;opacity:.55}}
{P(1)} h2 .pvl,{P(1)} .cls2 h2 .pvl{{font-family:'Instrument Serif',serif;font-style:italic;font-weight:400;letter-spacing:-.02em}}
{P(1)} .num{{font-family:'Instrument Serif',serif;font-weight:400;letter-spacing:-.03em}}
{P(1)} {C}:not(.cd){{box-shadow:none!important;border-top:1px solid rgba(var(--pvc),.5)!important;border-radius:0!important;background:transparent!important}}
{P(1)} .cd{{border-radius:20px!important}}
{P(1)} .hero h1::before{{content:"Dmood — AI Business Engineering";display:block;font:600 12px/1 'Hanken Grotesk',sans-serif;letter-spacing:.14em;text-transform:uppercase;opacity:.6;border-top:1px solid rgba(238,242,234,.25);padding-top:18px;margin-bottom:28px;max-width:560px}}
/* 2 Griglia tecnica */
{P(2)} section{{position:relative}}
{P(2)} section>.w,{P(2)} .hero-in{{position:relative;z-index:1}}
{P(2)} section::before{{content:"";position:absolute;inset:0;pointer-events:none;z-index:0;background:repeating-linear-gradient(90deg,rgba(var(--pvc),.06) 0 1px,transparent 1px calc((min(100vw,1600px) - 2*var(--side))/12));background-position:var(--side) 0;-webkit-mask:linear-gradient(180deg,#000,transparent 85%);mask:linear-gradient(180deg,#000,transparent 85%)}}
{P(2)} {C}{{position:relative}}
{P(2)} {C}::before,{P(2)} {C}::after{{content:"";position:absolute;width:13px;height:13px;pointer-events:none;z-index:3;background:linear-gradient(rgba(var(--pvc),.7),rgba(var(--pvc),.7)) center/1px 100% no-repeat,linear-gradient(rgba(var(--pvc),.7),rgba(var(--pvc),.7)) center/100% 1px no-repeat}}
{P(2)} {C}::before{{left:-7px;top:-7px}}{P(2)} {C}::after{{right:-7px;bottom:-7px;opacity:1!important;inset:auto -7px -7px auto;border-radius:0}}
{P(2)} .cd,{P(2)} .stk{{overflow:visible!important}}
{P(2)} .cd .scr{{border-radius:0 0 28px 28px}}
/* 3 Luce */
{P(3)} section{{position:relative}}
{P(3)} section>.w{{position:relative;z-index:1}}
{P(3)} section::before{{content:"";position:absolute;left:-10%;top:-12%;width:70%;height:620px;pointer-events:none;z-index:0;background:radial-gradient(closest-side,rgba(var(--pva),.10),transparent);filter:blur(30px)}}
{P(3)} :is(.night,.ic4s,.pq) h2,{P(3)} .hero h1{{background:linear-gradient(180deg,#FFFFFF 30%,rgba(238,242,234,.55));-webkit-background-clip:text;background-clip:text;color:transparent!important}}
{P(3)} .hero h1 em{{-webkit-text-fill-color:#8EFF01}}
{P(3)} :is(.mpl,.paper) h2{{background:linear-gradient(180deg,#121314 35%,rgba(18,19,20,.55));-webkit-background-clip:text;background-clip:text;color:transparent!important}}
html.dkt {P(3)} :is(.mpl,.paper) h2{{background:linear-gradient(180deg,#FFFFFF 30%,rgba(238,242,234,.55));-webkit-background-clip:text;background-clip:text}}
{P(3)} {C}{{position:relative}}
{P(3)} {C}::before{{content:"";position:absolute;left:10%;right:10%;top:0;height:1px;z-index:3;pointer-events:none;background:linear-gradient(90deg,transparent,rgba(var(--pva),.75),transparent)}}
{P(3)} :is(.lv,.cd,.stk){{background-image:radial-gradient(120% 60% at 50% 0%,rgba(var(--pva),.07),transparent 60%)!important}}
/* 4 Mono */
{P(4)} :is(.hd>.lab,.w>.lab:first-child,.stick>.lab:first-child,.lab.blk,{C} .lab,.lab){{font-family:'JetBrains Mono',ui-monospace,monospace!important;text-transform:uppercase;letter-spacing:.04em;font-size:12px!important;font-weight:500!important}}
{P(4)} :is(.hd>.lab,.w>.lab:first-child,.stick>.lab:first-child)::before{{content:"[ " attr(data-no) " ]"!important;margin-right:10px;opacity:.8}}
{P(4)} :is(.hd>.lab,.w>.lab:first-child,.stick>.lab:first-child)::after{{content:""!important;display:inline-block!important;width:7px!important;height:7px!important;margin-left:12px!important;background:rgb(var(--pva))!important;vertical-align:1px!important;animation:pvbl 1.6s steps(1) infinite}}
@keyframes pvbl{{50%{{opacity:.15}}}}
{P(4)} :is(.src,.anote,.phn){{font-family:'JetBrains Mono',ui-monospace,monospace;font-size:12px;letter-spacing:.02em}}
{P(4)} .num{{font-variant-numeric:tabular-nums}}
{P(4)} .hero h1::before{{content:"[ AI FIRST · 2026 ]";display:block;font:500 13px/1 'JetBrains Mono',monospace;letter-spacing:.06em;color:#8EFF01;margin-bottom:28px}}
/* 5 Vetro */
{P(5)} section{{position:relative}}
{P(5)} section>.w{{position:relative;z-index:1}}
{P(5)} section::before{{content:"";position:absolute;inset:0;pointer-events:none;z-index:0;background:radial-gradient(30vw 30vw at 85% 30%,rgba(var(--pva),.10),transparent 70%),radial-gradient(28vw 28vw at 10% 85%,rgba(var(--pvc),.08),transparent 70%)}}
{P(5)} :is(.lv,.cd,.stk,.nb){{background:linear-gradient(rgba(var(--pvc),.045),rgba(var(--pvc),.02)) padding-box,linear-gradient(140deg,rgba(var(--pvc),.42),rgba(var(--pvc),.06) 38%,rgba(var(--pvc),.04) 62%,rgba(var(--pvc),.22)) border-box!important;border:1px solid transparent!important;box-shadow:0 30px 60px -40px rgba(0,0,0,.55)!important;-webkit-backdrop-filter:blur(18px) saturate(1.3);backdrop-filter:blur(18px) saturate(1.3)}}
{P(5)} .cd .scr{{background:rgba(var(--pvc),.05)!important}}
{P(5)} .hero .btn{{box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 10px 30px -12px rgba(142,255,1,.6)}}
/* 6 Numeri fantasma */
{P(6)} section{{position:relative}}
{P(6)} section>.w{{position:relative;z-index:1}}
{P(6)} .hd{{position:relative}}
{P(6)} .hd::before,{P(6)} .stick::before{{content:attr(data-ix);position:absolute;right:0;top:-.18em;z-index:-1;font:700 clamp(140px,19vw,300px)/1 'Hanken Grotesk',sans-serif;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:1px rgba(var(--pvc),.16);pointer-events:none}}
{P(6)} {C}{{position:relative}}
{P(6)} {C}[data-ci]::before{{content:attr(data-ci);position:absolute;right:22px;top:20px;z-index:3;font:500 12px/1 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.06em;opacity:.55;pointer-events:none}}
{P(6)} .cd[data-ci]::before{{right:auto;left:clamp(28px,3vw,48px);top:16px}}
{P(6)} .hero-in{{position:relative}}
{P(6)} .hero-in::before{{content:"AI";position:absolute;right:-1vw;bottom:-4vw;font:700 34vw/0.8 'Hanken Grotesk',sans-serif;letter-spacing:-.08em;color:transparent;-webkit-text-stroke:1px rgba(238,242,234,.09);pointer-events:none;z-index:-1}}
/* 7 Bordo vivo */
@property --pvang{{syntax:'<angle>';inherits:false;initial-value:0deg}}
@keyframes pvrot{{to{{--pvang:360deg}}}}
{P(7)} {C}:not(.p3>.c-4):not(.prow){{position:relative}}
{P(7)} {C}:not(.p3>.c-4):not(.prow)::before{{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;pointer-events:none;z-index:3;background:conic-gradient(from var(--pvang),transparent 0 62%,rgba(var(--pva),.85) 80%,transparent 92%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);animation:pvrot 9s linear infinite}}
{P(7)} {C}:nth-child(2)::before{{animation-delay:-3s}}{P(7)} {C}:nth-child(3)::before{{animation-delay:-6s}}
{P(7)} :is(.prow,.p3>.c-4){{border-top:1px solid rgba(var(--pvc),.12);background:linear-gradient(90deg,rgba(var(--pva),.9),rgba(var(--pva),.9)) 0 -1px/0 1px no-repeat;transition:background-size 1.2s cubic-bezier(.2,.7,.2,1)}}
{P(7)} :is(.prow,.p3>.c-4):hover{{background-size:100% 1px}}
{P(7)} .hero .btn{{position:relative}}
/* 8 Texture a punti */
{P(8)} section{{position:relative}}
{P(8)} section>.w,{P(8)} .hero-in{{position:relative;z-index:1}}
{P(8)} section::before{{content:"";position:absolute;inset:0;pointer-events:none;z-index:0;background-image:radial-gradient(rgba(var(--pvc),.16) 1px,transparent 1.2px);background-size:22px 22px;-webkit-mask:radial-gradient(60% 55% at 25% 18%,#000,transparent 70%);mask:radial-gradient(60% 55% at 25% 18%,#000,transparent 70%)}}
{P(8)} :is(.lv,.stk,.nb){{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.06'/%3E%3C/svg%3E")!important}}
/* 9 Svizzero */
{P(9)} :is(.lv,.stk,.nb){{background:transparent!important;box-shadow:none!important;border-radius:0!important;border-top:1px solid rgba(var(--pvc),.85)!important;padding-left:0!important;padding-right:0!important}}
{P(9)} .cd{{background:transparent!important;box-shadow:none!important;border-radius:0!important;border-top:1px solid rgba(var(--pvc),.85);padding-left:0!important;padding-right:0!important}}
{P(9)} .cd .scr{{border-radius:12px}}
{P(9)} .stk{{background:var(--dkb,#0E1A12)!important}}
{P(9)} .night .stk{{background:inherit}}
{P(9)} :is(.prow,.p3>.c-4){{border-top:1px solid rgba(var(--pvc),.85)!important;padding-top:20px}}
{P(9)} :is(.hd>.lab,.w>.lab:first-child,.stick>.lab:first-child){{display:flex!important;align-items:center;gap:10px}}
{P(9)} :is(.hd>.lab,.w>.lab:first-child,.stick>.lab:first-child)::before{{content:""!important;width:9px;height:9px;background:rgb(var(--pva));margin:0!important;flex:none}}
{P(9)} :is(.hd>.lab,.w>.lab:first-child,.stick>.lab:first-child)::after{{display:none!important}}
{P(9)} h2{{letter-spacing:-.055em!important}}
{P(9)} .ic{{background:transparent!important;box-shadow:none!important;width:24px!important;height:24px!important;place-items:start!important;color:rgb(var(--pva))!important}}
/* 10 Profondità */
{P(10)} :is(.lv,.cd,.stk,.nb){{border-radius:32px!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 1px 2px rgba(0,0,0,.2),0 8px 16px -8px rgba(0,0,0,.35),0 40px 80px -40px rgba(0,0,0,.65)!important}}
{P(10)} :is(.night,.ic4s,.pq) :is(.lv,.cd,.stk,.nb){{background-color:rgba(238,242,234,.035)!important}}
{P(10)} :is(.mpl,.paper) :is(.lv,.nb){{background:#FFFFFF!important;box-shadow:0 0 0 1px rgba(18,19,20,.05),0 2px 4px rgba(18,19,20,.04),0 12px 24px -12px rgba(18,19,20,.10),0 40px 80px -40px rgba(18,19,20,.18)!important}}
html.dkt {P(10)} :is(.mpl,.paper) :is(.lv,.nb){{background:rgba(238,242,234,.035)!important}}
{P(10)} .cd .scr{{box-shadow:inset 0 2px 12px rgba(0,0,0,.35)!important}}
{P(10)} .ic{{box-shadow:inset 0 1px 0 rgba(255,255,255,.12),0 8px 18px -8px rgba(0,0,0,.5)!important}}
{P(10)} .btn{{box-shadow:inset 0 1px 0 rgba(255,255,255,.45),0 12px 28px -12px rgba(142,255,1,.55)}}
/* pulsante e selettore rapido */
.pvf{{position:fixed;right:16px;bottom:78px;z-index:95;display:flex;align-items:center;gap:10px;height:52px;padding:0 20px 0 16px;border-radius:99px;background:#8EFF01;color:#0B0C0D;border:0;font:700 14px/1 'Hanken Grotesk',system-ui,sans-serif;cursor:pointer;box-shadow:0 12px 30px -12px rgba(0,0,0,.6)}}
.pvf svg{{width:18px;height:18px}}
@media(max-width:860px){{.pvf span{{display:none}}.pvf{{width:52px;padding:0;justify-content:center}}}}
.pvq{{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:94;display:flex;align-items:center;gap:4px;padding:6px;border-radius:99px;background:rgba(11,12,13,.88);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.14);color:#EEF2EA;font:600 13px/1 'Hanken Grotesk',system-ui,sans-serif;max-width:calc(100vw - 100px)}}
.pvq.hid{{display:none}}
.pvq button{{height:36px;min-width:36px;padding:0 10px;border-radius:99px;border:0;background:transparent;color:#EEF2EA;font:inherit;cursor:pointer}}
.pvq button:hover{{background:rgba(255,255,255,.08)}}
.pvq .pvn{{padding:0 10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:340px}}
.pvq .pvn small{{color:#9A9C99;font-weight:500;margin-right:6px}}
.pvq .pvsv{{color:#C9F59A}}
@media(max-width:860px){{.pvq{{left:16px;right:84px;transform:none;max-width:none}}.pvq .pvn{{flex:1;max-width:none;font-size:13px;text-align:center}}.pvq .pvn small{{display:none}}}}
#pvp .st-b{{height:auto;min-height:38px;padding:9px 14px;line-height:1.3;text-align:left}}
.st-pv{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px}}
.st-pv button{{display:flex;flex-direction:column;align-items:flex-start;gap:5px;padding:14px;border-radius:14px;border:1px solid rgba(255,255,255,.1);background:transparent;color:#EEF2EA;font:inherit;text-align:left;cursor:pointer;min-height:84px}}
.st-pv button:hover{{background:rgba(255,255,255,.05)}}
.st-pv button b{{font-size:14px}}.st-pv button small{{font-size:12px;color:#9A9C99;line-height:1.4}}
.st-pv button.on{{background:#EEF2EA;color:#0B0C0D;border-color:#EEF2EA}}.st-pv button.on small{{color:#4A4C48}}
.st-pv button.sv b::after{{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:#8EFF01;margin-left:8px;vertical-align:1px}}
.st-pv.sm button{{min-height:0;padding:10px 12px}}.st-pv.sm button small{{display:none}}
"""
HTML="""<button type="button" class="pvf" id="pvf" aria-label="Apri le versioni premium"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l2.2 6.6L21 11l-6.8 2.4L12 20l-2.2-6.6L3 11l6.8-2.4z"/></svg><span>Premium</span></button>
<div class="pvq hid" id="pvq"><button type="button" data-d="-1" aria-label="Versione precedente">‹</button><span class="pvn"></span><button type="button" data-d="1" aria-label="Versione successiva">›</button><button type="button" data-sv>Scegli</button></div>
<div class="st" id="pvp" role="dialog" aria-modal="true" aria-label="Versioni premium"><div class="st-top"><div class="st-tb"><div><h2>Versioni premium</h2><p id="pv-sum"></p></div><div class="sp"></div><button type="button" class="st-x" data-close>Torna al sito</button></div></div><div class="st-in" id="pv-in"></div><div class="st-bot"><button type="button" class="st-x" data-close>Torna al sito</button></div></div>"""
import json
JS=r"""
(()=>{const V=%s;const H=document.documentElement;const slots=[...document.querySelectorAll('main .slot')];const pan=document.getElementById('pvp'),inn=document.getElementById('pv-in'),fab=document.getElementById('pvf'),q=document.getElementById('pvq');if(!pan)return;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const name=s=>s.dataset.n||'Sezione';
slots.forEach((s,i)=>{s.dataset.pi=i;s.dataset.pv=s.dataset.pv||'0'});
/* ultima parola dei titoli, numeri di sezione e di card */
document.querySelectorAll('main h2').forEach(h=>{if(h.querySelector('.pvl'))return;const tw=document.createTreeWalker(h,NodeFilter.SHOW_TEXT);let last=null;while(tw.nextNode())if(tw.currentNode.textContent.trim())last=tw.currentNode;if(!last||last.parentNode.closest('.pzw'))return;const t=last.textContent,m=t.match(/^(.*?)(\S+\s*)$/s);if(!m)return;const sp=document.createElement('span');sp.className='pvl';sp.textContent=m[2];last.textContent=m[1];last.parentNode.insertBefore(sp,last.nextSibling)});
let k=0;slots.forEach(s=>{if(s.querySelector('.hero'))return;k++;const n=String(k).padStart(2,'0');s.querySelectorAll('.hd,.stick').forEach(h=>h.dataset.ix=n);s.querySelectorAll(':is(.hd>.lab,.w>.lab:first-child,.stick>.lab:first-child)').forEach(l=>{if(!l.dataset.no)l.dataset.no=n})});
document.querySelectorAll('main :is(.g2,.stks,.p3,.pg,.cds,.grid,.cgrid)').forEach(g=>{let j=0;[...g.children].forEach(c=>{if(c.matches('.lv,.cd,.stk,.prow,.c-4')){j++;c.dataset.ci=String(j).padStart(2,'0')}})});
document.querySelectorAll('main .cd').forEach((c,i,a)=>{if(!c.dataset.ci){const sib=[...c.parentElement.querySelectorAll(':scope>.cd')];c.dataset.ci=String(sib.indexOf(c)+1).padStart(2,'0')}});
let saved={};let db=null;const dbp=(async()=>{try{db=typeof claude!=='undefined'&&await claude.use('db')}catch(e){db=null}return db})();
const set=(s,v)=>{s.dataset.pv=String(v)};
dbp.then(d=>{if(!d)return;d.doc('sito-finale/premium2').get().then(x=>{if(x&&x.exists){saved=x.data().sezioni||{};slots.forEach(s=>{const v=saved[name(s)];if(v)set(s,v)});paintQ();render()}}).catch(()=>{})});
const store=()=>dbp.then(d=>d&&d.doc('sito-finale/premium2').set({sezioni:saved,nomi:Object.fromEntries(Object.entries(saved).map(([a,b])=>[a,b?b+' · '+V[b-1][0]:'Originale'])),aggiornato:new Date().toISOString()}).catch(()=>{}));
const vn=v=>v?v+' · '+V[v-1][0]:'Originale';
let cur=null;
function paintQ(){if(!cur)return;const v=+cur.dataset.pv,sv=saved[name(cur)]||0;q.querySelector('.pvn').innerHTML=`<small>${esc(name(cur))}</small>${esc(vn(v))}`;const b=q.querySelector('[data-sv]');b.textContent=sv===v&&v?'✓ Scelta':'Scegli';b.classList.toggle('pvsv',sv===v&&!!v)}
const pick=()=>{const m=innerHeight*.45;const s=slots.find(x=>{const r=x.getBoundingClientRect();return r.top<=m&&r.bottom>m})||slots[0];if(s!==cur){cur=s;paintQ()}};
addEventListener('scroll',()=>requestAnimationFrame(pick),{passive:true});pick();
q.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!cur)return;if(b.dataset.d){set(cur,(+cur.dataset.pv+ +b.dataset.d+11)%%11);paintQ()}else if(b.matches('[data-sv]')){const v=+cur.dataset.pv;saved[name(cur)]=saved[name(cur)]===v?0:v;store();paintQ()}});
let on=false;try{on=localStorage.getItem('pvq')==='1'}catch(e){}
const showQ=v=>{on=v;q.classList.toggle('hid',!v);try{localStorage.setItem('pvq',v?'1':'')}catch(e){}};showQ(on);
function render(){const y=pan.scrollTop;const n=Object.values(saved).filter(Boolean).length;document.getElementById('pv-sum').textContent=`${n} di ${slots.length} sezioni con una versione scelta`+(db?'':' · apri da claude.ai per salvare');
 const all=slots.every(s=>s.dataset.pv===slots[0].dataset.pv)?+slots[0].dataset.pv:-1;
 let h=`<section class="st-g"><h3>Tutto il sito</h3><p>Stesso layout, dieci linguaggi premium. Applica una versione a tutte le sezioni per vedere la coerenza, poi rifinisci sezione per sezione.</p><div class="st-pv">`+[['Originale','Nessun elemento aggiunto']].concat(V).map((x,i)=>`<button type="button" data-all="${i}" class="${all===i?'on':''}"><b>${i?i+'. ':''}${esc(x[0])}</b><small>${esc(x[1])}</small></button>`).join('')+`</div><div class="st-row"><button type="button" class="st-b ${on?'pr on':''}" data-q>${on?'✓ Selettore rapido attivo':'Mostra il selettore rapido sotto il sito'}</button><button type="button" class="st-b" data-saveall>Segna la versione attuale come scelta per tutte</button></div></section>`;
 h+=`<section class="st-g"><h3>Sezione per sezione</h3><p>La versione si vede subito dietro il pannello. Il pallino verde indica la versione scelta.</p><div class="st-cards">`;
 slots.forEach(s=>{const v=+s.dataset.pv,sv=saved[name(s)]||0;h+=`<div class="st-c" data-pi="${s.dataset.pi}"><div class="st-ch"><div><h4>${esc(name(s))}</h4><small>In vista: ${esc(vn(v))}</small></div><div class="sp"></div><span class="st-tag ${sv?'ok':''}">${sv?'Scelta: '+esc(vn(sv)):'Da scegliere'}</span></div><div class="st-pv sm">`+['Originale'].concat(V.map(x=>x[0])).map((x,i)=>`<button type="button" data-v="${i}" class="${v===i?'on':''} ${sv===i&&i?'sv':''}"><b>${i?i+'. ':''}${esc(x)}</b></button>`).join('')+`</div><div class="st-row"><button type="button" class="st-b pr ${sv===v&&v?'on':''}" data-pk>${sv===v&&v?'✓ Scelta':'Scegli questa versione'}</button><button type="button" class="st-b" data-go>Vedi nel sito ↗</button></div></div>`});
 inn.innerHTML=h+`</div></section>`;pan.scrollTop=y}
const open=()=>{render();pan.classList.add('op');H.classList.add('stl');pan.scrollTop=0};
const close=()=>{pan.classList.remove('op');H.classList.remove('stl');paintQ()};
fab.onclick=open;
pan.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.matches('[data-close]'))return close();
 if(b.dataset.all!==undefined){slots.forEach(s=>set(s,+b.dataset.all));return render()}
 if(b.matches('[data-q]')){showQ(!on);return render()}
 if(b.matches('[data-saveall]')){slots.forEach(s=>{saved[name(s)]=+s.dataset.pv});store();return render()}
 const c=b.closest('[data-pi]');if(!c)return;const s=slots[+c.dataset.pi];
 if(b.dataset.v!==undefined){set(s,+b.dataset.v);return render()}
 if(b.matches('[data-pk]')){const v=+s.dataset.pv;saved[name(s)]=saved[name(s)]===v?0:v;store();return render()}
 if(b.matches('[data-go]')){close();setTimeout(()=>{s.scrollIntoView({behavior:'instant',block:'start'});showQ(true);pick();paintQ()},30)}});
addEventListener('keydown',e=>{if(e.key==='Escape'&&pan.classList.contains('op'))close()});
})();
""" % json.dumps(V,ensure_ascii=False)
