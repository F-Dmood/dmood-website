# 20 interventi premium (Fabio, 2026-12-14 17:05): livelli CSS/JS attivabili uno per uno dalla barra del sito finale.
# Ogni intervento = classe pzN su <html>. Usato da sito-finale/assemble.py (css+=CSS, JS+=JS, BAR nella barra).
L=[
 ("Icone con luce interna","Tessere più grandi, sfumate, con un filo di luce sul bordo e glifo che brilla appena."),
 ("Titoli bilanciati","Righe dei titoli equilibrate in automatico, interlinea e spaziatura più strette."),
 ("Titoli più leggeri","Peso 500 invece di 600: più eleganza, meno «bold da landing»."),
 ("Testo più leggibile","Corpo più grande, contrasto più alto, righe più corte; selezione del testo in tinta."),
 ("Titolini numerati","Ogni sezione ha il suo numero (01, 02…) con un filetto: ritmo editoriale."),
 ("Hero che si mette a fuoco","Il titolo entra riga per riga passando da sfocato a nitido."),
 ("Alone che segue il mouse","Nella hero la luce verde si sposta lentamente verso il cursore."),
 ("Grana sulle sezioni scure","La stessa grana fine della hero su tutte le parti scure: superficie materica."),
 ("Entrate morbide","Gli elementi arrivano da sfocati, più lenti e in cascata."),
 ("Titoli che si accendono","Scorrendo, le parole dei titoli passano dal grigio al pieno."),
 ("Numeri che contano","+25% e 60% partono da zero quando entrano nello schermo."),
 ("Luce sotto il cursore","Sulle card un riflesso morbido segue il mouse."),
 ("Card che si sollevano","Al passaggio la card sale di poco e il filetto si accende."),
 ("Bordo superiore illuminato","Sulle card scure una linea di luce sul bordo alto, come vetro."),
 ("Pulsanti magnetici","I pulsanti seguono appena il cursore, la freccia scorre, al clic si comprimono."),
 ("Navigazione in vetro","Il menu resta in alto, si compatta e diventa vetro scorrendo."),
 ("Scorrimento morbido","Lo scorrimento con rotella o trackpad ha inerzia, senza scatti."),
 ("Sezioni a lastre","Ogni sezione sale sulla precedente con angoli arrotondati."),
 ("Adozione in profondità","Le card impilate dell'adozione arretrano e si scuriscono quando arriva la successiva."),
 ("Loghi che si accendono","Il nastro rallenta, si ferma al passaggio e il logo indicato si illumina."),
]
NOISE="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")"
CARD=":is(.lv,.cd,.stk,.prow)"
CSS=f"""
/* ===== 20 interventi premium (pzN su html) ===== */
/* 1 icone */
.pz1 .ic{{width:54px!important;height:54px!important;border-radius:17px!important;background:linear-gradient(155deg,rgba(255,255,255,.13),rgba(255,255,255,.03) 60%)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.18),inset 0 0 0 1px rgba(255,255,255,.07),0 10px 24px -12px rgba(0,0,0,.6)!important}}
.pz1 :is(.mpl,.paper) .ic{{background:linear-gradient(155deg,#2A2D30,#101112 70%)!important}}
.pz1 .ic svg{{width:22px!important;height:22px!important;filter:drop-shadow(0 0 7px rgba(142,255,1,.45))}}
/* 2 titoli bilanciati */
.pz2 :is(h1,h2,h3){{text-wrap:balance}}.pz2 p{{text-wrap:pretty}}
.pz2 h2{{letter-spacing:-.045em!important;line-height:1.02!important}}.pz2 h1{{letter-spacing:-.05em!important}}
/* 3 titoli più leggeri */
.pz3 :is(h1,h2){{font-weight:500!important}}.pz3 h3{{font-weight:500!important;letter-spacing:-.03em}}
/* 4 testo */
.pz4 .txt{{opacity:.86!important;font-size:clamp(17px,1.22vw,19px)!important;line-height:1.58!important;max-width:31em}}
.pz4 .txt.s{{font-size:clamp(16px,1.08vw,17px)!important}}
.pz4 ::selection{{background:#8EFF01;color:#0B0C0D}}
/* 5 titolini numerati */
.pz5 .lab[data-no]::before{{content:attr(data-no);font-variant-numeric:tabular-nums;margin-right:14px;opacity:1}}
.pz5 .lab[data-no]::after{{content:"";display:inline-block;width:36px;height:1px;background:currentColor;vertical-align:middle;margin-left:14px;opacity:.6}}
/* 6 hero a fuoco */
@keyframes pzri{{from{{transform:translateY(60%);filter:blur(16px);opacity:0}}to{{transform:none;filter:none;opacity:1}}}}
.pz6 .hero .ln{{overflow:visible}}
.pz6 .hero .ln>span{{animation:pzri 1.5s cubic-bezier(.2,.7,.2,1) both!important;animation-delay:calc(.15s + var(--i)*.22s)!important}}
/* 7 alone che segue il mouse */
.pzsp{{position:absolute;width:52vw;height:52vw;border-radius:50%;background:radial-gradient(circle,rgba(76,140,62,.55),rgba(44,74,46,0) 65%);filter:blur(40px);pointer-events:none;left:0;top:0;transform:translate(var(--sx,60vw),var(--sy,40vh)) translate(-50%,-50%);opacity:0;transition:opacity 1s;z-index:0}}
.pz7 .pzsp{{opacity:.7}}
/* 8 grana */
.pz8 .sec.night{{position:relative}}
.pz8 .sec.night::after{{content:"";position:absolute;inset:0;pointer-events:none;opacity:.10;mix-blend-mode:overlay;background-image:{NOISE};z-index:3}}
/* 9 entrate morbide */
.pz9 .rv{{filter:blur(12px);transform:translateY(24px);transition:opacity 1.2s cubic-bezier(.2,.7,.2,1),transform 1.2s cubic-bezier(.2,.7,.2,1),filter 1.2s cubic-bezier(.2,.7,.2,1)!important;transition-delay:calc(var(--i,0)*.16s)!important}}
.pz9 .rv.in{{filter:none;transform:none}}
/* 10 titoli che si accendono */
.pz10 .pzw{{opacity:.2;transition:opacity .35s}}.pz10 .pzw.on{{opacity:1}}
/* 11 numeri: solo JS */
.pz11 .num{{font-variant-numeric:tabular-nums}}
/* 12 luce sotto il cursore */
.pz12 {CARD}{{position:relative}}
.pz12 {CARD}::after{{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;background:radial-gradient(460px circle at var(--mx,50%) var(--my,50%),rgba(238,242,234,.075),transparent 60%);opacity:0;transition:opacity .4s;z-index:2}}
.pz12 :is(.mpl,.paper) {CARD}::after{{background:radial-gradient(460px circle at var(--mx,50%) var(--my,50%),rgba(255,255,255,.8),transparent 60%);mix-blend-mode:soft-light}}
.pz12 {CARD}:hover::after{{opacity:1}}
/* 13 card che si sollevano */
.pz13 :is(.lv,.cd,.prow){{transition:transform .6s cubic-bezier(.2,.7,.2,1),box-shadow .6s!important}}
.pz13 :is(.lv,.cd):hover{{transform:translateY(-6px)}}
.pz13 .night :is(.lv,.cd):hover,.pz13 .ic4s .cd:hover{{box-shadow:inset 0 0 0 1px rgba(238,242,234,.30),0 30px 60px -30px rgba(0,0,0,.7)!important}}
.pz13 .mpl .lv:hover{{box-shadow:inset 0 0 0 1px rgba(18,19,20,.32),0 30px 60px -34px rgba(18,19,20,.35)!important}}
/* 14 bordo superiore illuminato */
.pz14 :is(.night,.ic4s) :is(.cd,.stk,.lv){{position:relative}}
.pz14 :is(.night,.ic4s) :is(.cd,.stk,.lv)::before{{content:"";position:absolute;left:8%;right:8%;top:0;height:1px;background:linear-gradient(90deg,transparent,rgba(238,242,234,.45),transparent);pointer-events:none;z-index:2}}
/* 15 pulsanti */
.pz15 .btn{{transition:transform .35s cubic-bezier(.2,.7,.2,1),background .3s,box-shadow .35s!important;will-change:transform}}
.pz15 .btn:hover{{box-shadow:0 10px 30px -10px rgba(142,255,1,.55)}}
.pz15 .btn:active{{transform:translate(var(--bx,0),var(--by,0)) scale(.96)!important}}
.pz15 .btn .pza{{display:inline-block;transition:transform .35s cubic-bezier(.2,.7,.2,1)}}.pz15 .btn:hover .pza{{transform:translateX(5px)}}
/* 16 navigazione in vetro */
.pz16 .hero .nv{{position:fixed;transition:padding .4s,background .4s,backdrop-filter .4s,border-color .4s;border-bottom:1px solid transparent}}
.pz16 .hero .nv.pzs{{padding:10px 0;background:rgba(12,22,16,.62);-webkit-backdrop-filter:blur(18px) saturate(1.4);backdrop-filter:blur(18px) saturate(1.4);border-bottom-color:rgba(238,242,234,.08)}}
.pz16 .hero .nv.pzs nav.glass{{background:transparent;border-color:transparent;box-shadow:none}}
/* 17 scorrimento morbido: solo JS */
/* 18 sezioni a lastre */
.pz18 main section.sec:not(.cls):not(.cls2):not(.cls3){{border-radius:44px 44px 0 0;margin-top:-44px;position:relative;z-index:1}}
.pz18 main section.sec.cls,.pz18 main section.sec.cls2,.pz18 main section.sec.cls3{{border-radius:44px;margin-top:-44px;position:relative;z-index:1}}
/* 19 adozione in profondità */
.pz19 .stk{{transform-origin:50% 0;will-change:transform}}
/* 20 loghi */
.pz20 .mqi{{animation-duration:70s!important}}
.pz20 .mq:hover .mqi{{animation-play-state:paused}}
.pz20 .mq .lgo{{transition:opacity .45s,transform .45s}}
.pz20 .mq:hover .lgo{{opacity:.28}}.pz20 .mq .lgo:hover{{opacity:1;transform:scale(1.06)}}
@media (prefers-reduced-motion: reduce){{.pz6 .hero .ln>span{{animation:none!important}}.pz9 .rv{{filter:none}}}}
/* barra */
.sb .pzb{{grid-column:1/-1;display:flex;align-items:center;gap:8px;flex-wrap:wrap;border-top:1px solid rgba(255,255,255,.1);padding-top:8px}}
.sb .pzb b{{font-size:13px;padding:0 8px;flex:1 1 160px}}
.sb .pzb button{{padding:7px 12px;font-size:13px}}
.sb .pzp{{grid-column:1/-1;display:none;max-height:min(52vh,460px);overflow:auto;gap:6px;grid-template-columns:1fr 1fr;padding:2px}}
.sb.pzo .pzp{{display:grid}}
.sb .pzp label{{display:grid;grid-template-columns:auto 1fr;gap:2px 10px;align-items:start;padding:9px 10px;border-radius:12px;background:rgba(255,255,255,.04);cursor:pointer;font-size:13px;line-height:1.35;color:#EEF2EA}}
.sb .pzp label:hover{{background:rgba(255,255,255,.08)}}
.sb .pzp input{{grid-row:1/3;margin-top:2px;accent-color:#8EFF01;width:16px;height:16px}}
.sb .pzp label b{{font-weight:600}}.sb .pzp label small{{color:#9AA59C;font-size:12px}}
.sb .pzp label.sv b::after{{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:#8EFF01;margin-left:7px;vertical-align:2px}}
@media(max-width:860px){{.sb .pzp{{grid-template-columns:1fr}}}}
"""
BAR='<div class="pzp" id="pzp"></div><div class="pzb" id="pzb"><b>Premium · 0/20 attivi</b><button type="button" class="pzl">Elenco</button><button type="button" class="pzt">Tutti</button><button type="button" class="pzn">Nessuno</button><button type="button" class="pzs2">Salva selezione</button></div>'
import json
JS="""
(function pzw(){if(!document.querySelector('.foot'))return setTimeout(pzw,40);const L=%s;const H=document.documentElement,sb=document.getElementById('sb'),P=document.getElementById('pzp'),B=document.getElementById('pzb');
const mo=!matchMedia('(prefers-reduced-motion: reduce)').matches;let on=new Set(window.PZON||[]),saved=new Set();
if(P)P.innerHTML=L.map((x,i)=>`<label data-n="${i+1}"><input type="checkbox" value="${i+1}"><b>${i+1}. ${x[0]}</b><small>${x[1]}</small></label>`).join('');
const paint=()=>{for(let i=1;i<=20;i++)H.classList.toggle('pz'+i,on.has(i));if(P){P.querySelectorAll('label').forEach(l=>{const n=+l.dataset.n;l.querySelector('input').checked=on.has(n);l.classList.toggle('sv',saved.has(n))});B.querySelector('b').textContent='Premium · '+on.size+'/20 attivi'+(saved.size?' · salvati '+saved.size:'')}hooks.forEach(f=>f())};
const hooks=[];
if(P){P.addEventListener('change',e=>{const n=+e.target.value;e.target.checked?on.add(n):on.delete(n);paint();if(e.target.checked)trig(n)});
B.querySelector('.pzl').onclick=()=>sb.classList.toggle('pzo');
B.querySelector('.pzt').onclick=()=>{for(let i=1;i<=20;i++)on.add(i);paint();trig(6)};
B.querySelector('.pzn').onclick=()=>{on.clear();paint()};
B.querySelector('.pzs2').onclick=async()=>{saved=new Set(on);paint();try{const db=typeof claude!=='undefined'&&await claude.use('db');if(db){await db.doc('sito-finale/premium').set({attivi:[...on].sort((a,b)=>a-b),nomi:[...on].sort((a,b)=>a-b).map(n=>L[n-1][0]),aggiornato:new Date().toISOString()});B.querySelector('b').textContent+=' ✓'}}catch(e){}};
(async()=>{try{const db=typeof claude!=='undefined'&&await claude.use('db');if(!db)return;const s=await db.doc('sito-finale/premium').get();if(s&&s.exists){const d=s.data();(d.attivi||[]).forEach(n=>{if(n>=1&&n<=20){on.add(+n);saved.add(+n)}});paint()}}catch(e){}})();}
/* 5 numeri di sezione */
const num=()=>{let k=0;document.querySelectorAll('main .slot').forEach(s=>{const a=s.querySelector('.alt.on')||s;const l=a.querySelector('section.sec .lab');if(!l)return;if(s.querySelector('.hero'))return;k++;s.querySelectorAll('section.sec .hd>.lab, section.sec .w>.lab:first-child, section.sec .stick>.lab:first-child').forEach(x=>x.dataset.no=String(k).padStart(2,'0'))})};num();hooks.push(num);
/* 6 replay hero */
function trig(n){if(n===6){document.querySelectorAll('.hero .ln>span').forEach(s=>{s.style.animation='none';s.offsetWidth;s.style.animation=''})}if(n===9){document.querySelectorAll('.rv.in').forEach(r=>{const b=r.getBoundingClientRect();if(b.top>innerHeight*.2&&b.top<innerHeight){r.classList.remove('in');setTimeout(()=>r.classList.add('in'),60)}})}if(n===11)nums.forEach(x=>x.done=0),cnt()}
/* 7 alone */
const hero=document.querySelector('.hero');if(hero){const sp=document.createElement('div');sp.className='pzsp';hero.insertBefore(sp,hero.querySelector('.grain'));let tx=innerWidth*.7,ty=innerHeight*.7,cx=tx,cy=ty,run=0;hero.addEventListener('pointermove',e=>{const r=hero.getBoundingClientRect();tx=e.clientX-r.left;ty=e.clientY-r.top;if(!run&&H.classList.contains('pz7')){run=1;requestAnimationFrame(st)}});function st(){cx+=(tx-cx)*.04;cy+=(ty-cy)*.04;sp.style.setProperty('--sx',cx+'px');sp.style.setProperty('--sy',cy+'px');if(Math.abs(tx-cx)+Math.abs(ty-cy)>1)requestAnimationFrame(st);else run=0}}
/* 10 parole */
let wrapped=0;const wrap=()=>{if(wrapped||!H.classList.contains('pz10'))return;wrapped=1;document.querySelectorAll('main section.sec h2').forEach(h=>{const tw=document.createTreeWalker(h,NodeFilter.SHOW_TEXT);const ns=[];while(tw.nextNode())ns.push(tw.currentNode);ns.forEach(t=>{const f=document.createDocumentFragment();t.textContent.split(/(\\s+)/).forEach(w=>{if(!w)return;if(/^\\s+$/.test(w))f.appendChild(document.createTextNode(w));else{const s=document.createElement('span');s.className='pzw';s.textContent=w;f.appendChild(s)}});t.parentNode.replaceChild(f,t)})})};hooks.push(()=>{wrap();lit()});
const lit=()=>{if(!H.classList.contains('pz10'))return;document.querySelectorAll('main section.sec h2').forEach(h=>{const r=h.getBoundingClientRect();if(r.bottom<-50||r.top>innerHeight+50)return;const ws=h.querySelectorAll('.pzw');const p=Math.max(0,Math.min(1,(innerHeight*.9-r.top)/(innerHeight*.45)));const k=Math.round(p*ws.length);ws.forEach((w,i)=>w.classList.toggle('on',i<k))})};
/* 11 numeri */
const nums=[...document.querySelectorAll('.num')].map(e=>{const m=e.textContent.match(/^([^0-9]*)([0-9]+)(.*)$/);return m?{e,p:m[1],v:+m[2],s:m[3],done:0}:null}).filter(Boolean);
const cnt=()=>{if(!H.classList.contains('pz11'))return;nums.forEach(x=>{if(x.done)return;const r=x.e.getBoundingClientRect();if(r.top<innerHeight*.9&&r.bottom>0&&x.e.offsetParent){x.done=1;const t0=performance.now(),d=1600;const f=t=>{const k=Math.min(1,(t-t0)/d),ez=1-Math.pow(1-k,4);x.e.textContent=x.p+Math.round(x.v*ez)+x.s;if(k<1)requestAnimationFrame(f)};mo?requestAnimationFrame(f):x.e.textContent=x.p+x.v+x.s}})};
/* 12 luce */
document.addEventListener('pointermove',e=>{if(!H.classList.contains('pz12')&&!H.classList.contains('pz15'))return;const c=e.target.closest&&e.target.closest('.lv,.cd,.stk,.prow');if(c&&H.classList.contains('pz12')){const r=c.getBoundingClientRect();c.style.setProperty('--mx',e.clientX-r.left+'px');c.style.setProperty('--my',e.clientY-r.top+'px')}},{passive:true});
/* 15 pulsanti */
document.querySelectorAll('main .btn, .hero .btn').forEach(b=>{b.innerHTML=b.innerHTML.replace(/\\s*→\\s*$/,' <span class="pza">→</span>');b.addEventListener('pointermove',e=>{if(!H.classList.contains('pz15')||!mo)return;const r=b.getBoundingClientRect();const x=(e.clientX-r.left-r.width/2)*.18,y=(e.clientY-r.top-r.height/2)*.3;b.style.setProperty('--bx',x+'px');b.style.setProperty('--by',y+'px');b.style.transform=`translate(${x}px,${y}px)`});b.addEventListener('pointerleave',()=>{b.style.transform='';b.style.removeProperty('--bx');b.style.removeProperty('--by')})});
/* 16 nav */
const nv=document.querySelector('.hero .nv');
/* 17 scorrimento morbido */
let tgt=scrollY,cur2=scrollY,sm=0;addEventListener('wheel',e=>{if(!H.classList.contains('pz17')||!mo||e.ctrlKey)return;if(H.classList.contains('mf-lock')||H.classList.contains('pq-lock')||(e.target.closest&&e.target.closest('.sb,.mf,.pq-mo,.mbt,.mb')))return;e.preventDefault();tgt=Math.max(0,Math.min(document.documentElement.scrollHeight-innerHeight,(sm?tgt:scrollY)+e.deltaY*(e.deltaMode===1?32:1)));if(!sm){cur2=scrollY;sm=1;requestAnimationFrame(sst)}},{passive:false});function sst(){cur2+=(tgt-cur2)*.085;if(Math.abs(tgt-cur2)<.5){cur2=tgt;sm=0}scrollTo(0,cur2);if(sm)requestAnimationFrame(sst)}
/* 19 adozione */
const dep=()=>{const all=document.querySelectorAll('.stks .stk');if(!H.classList.contains('pz19')){all.forEach(s=>{s.style.transform='';s.style.filter=''});return}document.querySelectorAll('.stks').forEach(g=>{const ss=[...g.querySelectorAll('.stk')];ss.forEach((s,i)=>{const n=ss[i+1];if(!n){s.style.transform='';s.style.filter='';return}const a=s.getBoundingClientRect(),b=n.getBoundingClientRect();const p=Math.max(0,Math.min(1,1-(b.top-a.top)/a.height));s.style.transform=`scale(${1-.05*p})`;s.style.filter=`brightness(${1-.35*p})`})})};hooks.push(dep);
const onS=()=>{lit();cnt();dep();if(nv)nv.classList.toggle('pzs',H.classList.contains('pz16')&&scrollY>60)};addEventListener('scroll',onS,{passive:true});addEventListener('resize',onS);hooks.push(onS);
document.addEventListener('click',e=>{if(e.target.closest('.sb .op button, .sb .vt button, .st-seg button'))setTimeout(()=>{num()},50)});
window.PZ={on,L,saved:()=>saved,set:(n,v)=>{v?on.add(n):on.delete(n);paint();if(v)trig(n)},save:async()=>{if(B)await B.querySelector('.pzs2').onclick()}};
paint()})();
""" % json.dumps(L,ensure_ascii=False)
