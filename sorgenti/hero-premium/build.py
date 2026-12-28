# 20 hero premium: stesso copy e layout della hero, cambiano solo dettagli.
# Base: sito pubblicato su Vercel (pezzi in vercel-finale), hero sul verdone del sito finale (#0D1811).
# Uscita: /tmp/hero/out/index.html (+ hx/ con gli shader HorizonX).
import os, re, json
V = '/mnt/project-files/sito-ai-first/vercel-finale/'
OUT = '/tmp/hero/out/'
html = ''.join(open(V + n + '.txt').read() for n in ['q0', 'q1', 'x', 'p', 'z', 'n0', 'r2'])
html = html.replace('initial-scale=1">', 'initial-scale=1,maximum-scale=1,user-scalable=no">', 1)

M = [  # (nome, descrizione, tipo)
 ('Attuale', 'La hero di oggi, per confronto.', ''),
 ('Punti di luce', 'Trama di puntini finissimi che si accende di verde in basso a destra.', 'HorizonX · Gradient Dots'),
 ('Vetro scanalato', 'Una lastra di vetro cannettato a destra, luce verde che scorre dietro.', 'HorizonX · A Shader'),
 ('Fascio di luce', 'Un solo raggio chiaro dall’alto, con pulviscolo sospeso.', 'HorizonX · Single Beam'),
 ('Filamenti', 'Ventaglio di linee sottilissime con un segnale lime che le percorre.', 'HorizonX · Hairline Fan'),
 ('Trama pixel', 'Onde lente di pixel tono su tono, quasi invisibili.', 'HorizonX · Pixel Beams'),
 ('Seta', 'Pieghe morbide di verde che si muovono lentamente.', 'HorizonX · Stripe Gradient'),
 ('Mirino', 'Il puntatore diventa un mirino con punto lime che si aggancia ai pulsanti.', 'Cursore in stile HorizonX · Dot & Ring'),
 ('Filetto', 'Una riga sottile si disegna sotto il titolo, con un tratto lime in testa.', ''),
 ('Griglia', 'Le 12 colonne del sito appena visibili, come un progetto tecnico.', ''),
 ('Riflesso', 'Un riflesso di luce attraversa il titolo ogni pochi secondi.', ''),
 ('Luce al cursore', 'Un alone verde morbido segue il mouse.', ''),
 ('Bordo vivo', 'Una luce gira lungo il bordo dei pulsanti.', ''),
 ('Orizzonte', 'Un arco luminoso in basso, come il bordo di un pianeta.', ''),
 ('Cornice', 'La hero diventa una lastra con angoli arrotondati e margine.', ''),
 ('Profondità', 'Aloni e titolo si spostano appena con il mouse.', ''),
 ('Firma', 'Sotto «AI First.» si traccia un segno lime a mano.', ''),
 ('Linee di livello', 'Curve topografiche sottili che ruotano piano in basso a destra.', ''),
 ('Messa a fuoco', 'Il titolo entra sfocato e si mette a fuoco riga per riga.', ''),
 ('Scorrimento', 'Una linea verticale con un punto che scende invita a scorrere.', ''),
 ('Luce radente', 'Una luce dall’alto, come in uno studio fotografico.', ''),
]
HX = {1: ('dots', 'mk-r'), 2: ('glass', 'mk-g'), 3: ('beam', 'mk-f'), 4: ('fan', 'mk-f'), 5: ('pixel', 'mk-l'), 6: ('silk', 'mk-f')}

# contour lines (Linee di livello)
import math, random
random.seed(7)
paths = []
for i in range(14):
    r = 40 + i * 26
    pts = []
    ph = [random.uniform(0, 6.28) for _ in range(3)]
    for k in range(73):
        a = k / 72 * 2 * math.pi
        rr = r * (1 + .07 * math.sin(3 * a + ph[0]) + .05 * math.sin(5 * a + ph[1]) + .03 * math.sin(2 * a + ph[2]))
        pts.append(f'{400 + rr * math.cos(a):.1f},{400 + rr * math.sin(a) * .82:.1f}')
    paths.append('<path d="M' + ' L'.join(pts) + 'Z"/>')
TOPO = '<svg viewBox="0 0 800 800" fill="none" stroke="currentColor" stroke-width="1">' + ''.join(paths) + '</svg>'

CSS = r'''
<style id="hvcss">
.hero{background:#0D1811!important}
@property --hva{syntax:'<angle>';inherits:false;initial-value:0deg}
.hvx>*,.hv-hx,.hv-cur{display:none}
.hvx{position:absolute;inset:0;z-index:1;pointer-events:none}
.hv-hx{position:absolute;inset:0;z-index:0;pointer-events:none}
.hv-hx iframe{position:absolute;inset:0;width:100%;height:100%;border:0;display:block;opacity:0;transition:opacity 1.2s ease}
.hv-hx iframe.on{opacity:1}
.hx .hv-hx{display:block}
.mk-r{-webkit-mask:radial-gradient(75% 85% at 88% 95%,#000 10%,transparent 72%);mask:radial-gradient(75% 85% at 88% 95%,#000 10%,transparent 72%)}
.mk-g{-webkit-mask:linear-gradient(90deg,transparent 38%,#000 78%);mask:linear-gradient(90deg,transparent 38%,#000 78%)}
.mk-l{-webkit-mask:linear-gradient(200deg,transparent 15%,#000 75%);mask:linear-gradient(200deg,transparent 15%,#000 75%)}
.hv1 .b2,.hv2 .b2,.hv5 .b2,.hv6 .b2,.hv3 .bl,.hv4 .bl{display:none}
.hv3 .hv-hx,.hv4 .hv-hx{opacity:.9}
.hv6 .hv-hx{opacity:.85}

/* 7 mirino */
.hv7,.hv7 *{cursor:none!important}
.hv7 .hv-cur{display:block}
.hv-cur{position:fixed;left:0;top:0;width:0;height:0;z-index:2147483000;pointer-events:none}
.hv-cur i{position:absolute;left:0;top:0;width:8px;height:8px;border:0 solid rgba(238,242,234,.9)}
.hv-cur i:nth-child(1){border-width:1px 0 0 1px}.hv-cur i:nth-child(2){border-width:1px 1px 0 0}
.hv-cur i:nth-child(3){border-width:0 1px 1px 0}.hv-cur i:nth-child(4){border-width:0 0 1px 1px}
.hv-cur b{position:absolute;left:-2px;top:-2px;width:4px;height:4px;border-radius:50%;background:#8EFF01}

/* 8 filetto */
.hv8 .hero h1{position:relative}
.hv8 .hero h1::after{content:"";position:absolute;left:0;bottom:-17px;height:1px;width:min(calc(100vw - 2*var(--side)),calc(1440px - 2*var(--side)));
 background:linear-gradient(90deg,#8EFF01 0 56px,rgba(238,242,234,.16) 56px);transform-origin:left;animation:hvdraw 1.8s cubic-bezier(.2,.8,.2,1) .5s both}
@keyframes hvdraw{from{transform:scaleX(0)}to{transform:scaleX(1)}}

/* 9 griglia */
.hv9 .hv-grid{display:grid;position:absolute;inset:0 0 0 0;max-width:1440px;margin:0 auto;padding:0 var(--side);grid-template-columns:repeat(12,1fr);column-gap:var(--gut);
 -webkit-mask:linear-gradient(180deg,transparent 0,#000 25%,#000 70%,transparent);mask:linear-gradient(180deg,transparent 0,#000 25%,#000 70%,transparent)}
.hv-grid span{border-left:1px solid rgba(238,242,234,.055);border-right:1px solid rgba(238,242,234,.055);animation:hvgrow 1.6s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(var(--k)*40ms);transform-origin:top}
@keyframes hvgrow{from{transform:scaleY(0)}to{transform:scaleY(1)}}

/* 10 riflesso */
.hv10 .hero h1 .ln>span{background:linear-gradient(100deg,#EEF2EA 42%,#FFFFFF 48%,#E4FFC6 50%,#FFFFFF 52%,#EEF2EA 58%);background-size:300% 100%;background-position:100% 0;
 -webkit-background-clip:text;background-clip:text;color:transparent;animation:hvsheen 7s cubic-bezier(.45,0,.2,1) 1s infinite!important;transform:none!important}
.hv10 .hero h1 em{-webkit-text-fill-color:#8EFF01}
@keyframes hvsheen{0%{background-position:100% 0}35%,100%{background-position:0 0}}

/* 11 luce al cursore */
.hv11 .hv-spot{display:block;position:absolute;inset:0;background:radial-gradient(520px circle at var(--mx,70%) var(--my,70%),rgba(142,255,1,.075),transparent 60%);transition:background .2s}

/* 12 bordo vivo */
.hv12 .hero .btn{position:relative;isolation:isolate}
.hv12 .hero .btn::before{content:"";position:absolute;inset:-3px;border-radius:inherit;padding:1.5px;
 background:conic-gradient(from var(--hva),transparent 0 62%,rgba(255,255,255,.95) 80%,transparent 96%);
 -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:hvspin 3.6s linear infinite}
.hv12 .hero .glass{border-color:rgba(142,255,1,.22)}
.hv12 .hero .acts .btn{transition:transform .4s cubic-bezier(.2,.8,.2,1),box-shadow .4s}
.hv12 .hero .acts .btn:hover{transform:translateY(-2px);box-shadow:0 14px 40px -12px rgba(142,255,1,.55)}
@keyframes hvspin{to{--hva:360deg}}

/* 13 orizzonte */
.hv13 .hv-hz{display:block;position:absolute;left:50%;width:240vw;height:240vw;border-radius:50%;top:calc(100% - 4.5vw);transform:translateX(-50%);
 background:radial-gradient(closest-side,#0A130D 96%,#0B150E 99%);box-shadow:0 -1px 0 rgba(198,255,140,.5),0 -2px 18px rgba(142,255,1,.22),0 -60px 160px -30px rgba(142,255,1,.16);animation:hvrise 2.4s cubic-bezier(.2,.8,.2,1) both}
@keyframes hvrise{from{top:100%;opacity:0}}
.hv13 .b1{opacity:.25}

/* 14 cornice */
.hv14 body{background:#0B140E}
.hv14 .hero{margin:12px;border-radius:28px;min-height:calc(100svh - 24px);box-shadow:inset 0 0 0 1px rgba(238,242,234,.09)}
@media(max-width:700px){.hv14 .hero{margin:8px;border-radius:22px}}

/* 15 profondità */
.hv15 .hero .b1{translate:calc(var(--px,0)*-60px) calc(var(--py,0)*-40px);transition:translate .9s cubic-bezier(.2,.8,.2,1)}
.hv15 .hero .b2{translate:calc(var(--px,0)*40px) calc(var(--py,0)*30px);transition:translate .9s cubic-bezier(.2,.8,.2,1)}
.hv15 .hero h1{translate:calc(var(--px,0)*8px) calc(var(--py,0)*6px);transition:translate .9s cubic-bezier(.2,.8,.2,1)}
.hv15 .hero .hero-in{perspective:1000px}

/* 16 firma */
.hv16 .hero h1 em{position:relative;display:inline-block}
.hv16 .hero h1 em::after{content:"";position:absolute;left:-2%;right:-4%;bottom:-.12em;height:.28em;
 background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 300 24' preserveAspectRatio='none'%3E%3Cpath d='M3 15 C 60 6, 140 4, 210 9 S 280 17, 297 8' fill='none' stroke='%238EFF01' stroke-width='3' stroke-linecap='round'/%3E%3C/svg%3E") no-repeat center/100% 100%;
 clip-path:inset(0 100% 0 0);animation:hvsign 1.4s cubic-bezier(.6,0,.2,1) 1.2s forwards}
@keyframes hvsign{to{clip-path:inset(0 0 0 0)}}

/* 17 linee di livello */
.hv17 .hv-topo{display:block;position:absolute;right:-14vw;bottom:-30vw;width:78vw;max-width:1100px;color:rgba(142,255,1,.10);animation:hvturn 120s linear infinite}
.hv-topo svg{display:block;width:100%;height:auto}
@keyframes hvturn{to{rotate:360deg}}

/* 18 messa a fuoco */
.hv18 .hero h1 .ln{overflow:visible}
.hv18 .hero h1 .ln>span{animation:hvfocus 2s cubic-bezier(.2,.8,.2,1) both!important;animation-delay:calc(.15s + var(--i)*.25s)!important;transform:none!important}
.hv18 .hero .lead,.hv18 .hero .acts{animation:hvfocus 1.8s cubic-bezier(.2,.8,.2,1) .9s both}
@keyframes hvfocus{from{filter:blur(16px);opacity:0;letter-spacing:.03em}to{filter:blur(0);opacity:1}}

/* 19 scorrimento */
.hv19 .hv-sc{display:block;position:absolute;right:calc(var(--side) - 24px);top:42%;width:1px;height:72px;background:rgba(238,242,234,.14);overflow:hidden}
.hv-sc::after{content:"";position:absolute;left:-1px;top:-14px;width:3px;height:14px;border-radius:2px;background:#8EFF01;animation:hvdrop 2.4s cubic-bezier(.6,0,.3,1) infinite}
@keyframes hvdrop{to{top:72px}}
@media(max-width:860px){.hv19 .hv-sc{right:12px;top:30%}}

/* 20 luce radente */
.hv20 .hv-top{display:block;position:absolute;inset:0;
 background:radial-gradient(55% 45% at 50% -8%,rgba(225,255,205,.13),transparent 70%),radial-gradient(130% 90% at 50% 40%,transparent 55%,rgba(0,0,0,.35))}
.hv20 .hv-top::before{content:"";position:absolute;left:15%;right:15%;top:0;height:1px;background:linear-gradient(90deg,transparent,rgba(225,255,205,.45),transparent)}
.hv20 .b2{display:none}

@media(prefers-reduced-motion:reduce){.hvx *,.hero h1 *,.hero .btn::before{animation:none!important}}

/* barra di scelta */
#hb{position:fixed;left:50%;bottom:8px;transform:translateX(-50%);z-index:2147483600;width:min(780px,calc(100vw - 16px));
 font:500 14px/1.35 "Hanken Grotesk",system-ui,sans-serif;color:#EEF2EA;background:rgba(10,18,12,.82);backdrop-filter:blur(18px) saturate(1.4);-webkit-backdrop-filter:blur(18px) saturate(1.4);
 border:1px solid rgba(238,242,234,.14);border-radius:20px;box-shadow:0 20px 60px -20px rgba(0,0,0,.7);cursor:auto}
#hb *{cursor:pointer}#hb input{cursor:text}
#hb .r{display:flex;align-items:center;gap:5px;padding:5px}
#hb button{font:inherit;color:inherit;background:rgba(238,242,234,.07);border:1px solid rgba(238,242,234,.1);border-radius:12px;min-width:40px;height:40px;padding:0 12px;display:inline-flex;align-items:center;justify-content:center;gap:6px}
#hb button:hover{background:rgba(238,242,234,.13)}
#hb button:focus-visible,#hb input:focus-visible{outline:2px solid #8EFF01;outline-offset:2px}
#hb .nm{flex:1;min-width:0;padding:0 6px}
#hb .nm b{display:block;font-weight:600;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#hb .nm b span{color:#8EFF01;margin-right:6px;font-variant-numeric:tabular-nums}
#hb .nm small{display:block;color:#A3B5A6;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#hb .nm em{all:unset;color:#7E9C85;font-size:12px}
#hb .si[aria-pressed=true]{background:#8EFF01;color:#0B140E;border-color:#8EFF01}
#hb .no[aria-pressed=true]{background:#EEF2EA;color:#0B140E}
#hb .r2{display:none;padding:0 8px 8px;gap:8px;align-items:center}
#hb.nt .r2{display:flex}
#hb input{flex:1;font:inherit;font-size:16px;color:inherit;background:rgba(238,242,234,.06);border:1px solid rgba(238,242,234,.14);border-radius:12px;height:44px;padding:0 12px}
#hb .st{display:none;padding:2px 10px 10px;color:#7E9C85;font-size:12px}
#hb .ls{display:none;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:6px;padding:0 8px 8px;max-height:46vh;overflow:auto}
#hb.op .ls{display:grid;padding-top:8px}#hb.op .st{display:block}
#hb .ls button{justify-content:flex-start;height:auto;min-height:44px;padding:8px 10px;text-align:left;font-size:13px}
#hb .ls button[aria-current=true]{border-color:#8EFF01}
#hb .ls i{font-style:normal;color:#7E9C85;font-variant-numeric:tabular-nums;margin-right:4px}
#hb .ls .y{color:#8EFF01;margin-left:auto}#hb .ls .n{color:#7E9C85;margin-left:auto}
#hb.mn{width:auto;border-radius:99px}
#hb.mn .r>*:not(.mx),#hb.mn .r2,#hb.mn .st,#hb.mn .ls{display:none!important}
#hb.mn .mx{border-radius:99px;padding:0 16px}
@media(max-width:640px){#hb{bottom:8px}#hbo{display:none!important}#hb.op .r2{display:flex}#hb .nm b{font-size:13px}#hb button{min-width:44px;height:44px}#hb .nm small,#hb .lt{display:none}#hb .r{gap:6px;padding:6px}#hb button{padding:0 10px}}
</style>'''

LAYER_PRE = '<div class="hv-hx" aria-hidden="true"></div>'
LAYER = ('<div class="hvx" aria-hidden="true"><div class="hv-grid">' + ''.join(f'<span style="--k:{k}"></span>' for k in range(12)) +
         '</div><div class="hv-spot"></div><div class="hv-hz"></div><div class="hv-topo">' + TOPO +
         '</div><div class="hv-sc"></div><div class="hv-top"></div></div>')

BAR = '''<div id="hb" role="region" aria-label="Scelta della hero">
<div class="ls" id="hbl"></div><div class="st" id="hbst"></div>
<div class="r2"><input id="hbn" placeholder="Nota su questa versione" aria-label="Nota"><button id="hbs">Salva</button></div>
<div class="r">
<button id="hbp" aria-label="Precedente">‹</button>
<div class="nm"><b><span id="hbi"></span><t id="hbt"></t></b><small id="hbd"></small></div>
<button id="hbn2" aria-label="Successiva">›</button>
<button class="si" id="hby" aria-pressed="false">👍<span class="lt">Mi piace</span></button>
<button class="no" id="hbx" aria-pressed="false">No</button>
<button id="hbo" aria-label="Nota">✎</button>
<button id="hba" aria-label="Tutte le versioni">☰</button>
<button class="mx" id="hbm" aria-label="Riduci la barra">–</button>
</div>
</div>
<div class="hv-cur" aria-hidden="true"><i></i><i></i><i></i><i></i><b></b></div>'''

JS = '''<script>
{const M=%s,HX=%s;
const R=document.documentElement,H=document.querySelector('.hero'),L=H.querySelector('.hv-hx'),B=document.getElementById('hb');
const $=id=>document.getElementById(id);let cur=0,db=null,busy=false;const V={};
try{if(localStorage.getItem('hbmin')==='1')B.classList.add('mn')}catch(e){}
function setHero(n){
 for(let i=0;i<=20;i++)R.classList.remove('hv'+i);R.classList.remove('hx');
 L.innerHTML='';L.className='hv-hx';
 // ricrea il contenuto della hero per far ripartire le animazioni d'entrata
 const IN=H.querySelector('.hero-in');const c=IN.cloneNode(true);IN.replaceWith(c);
 void R.offsetWidth;R.classList.add('hv'+n);
 if(HX[n]){R.classList.add('hx');L.classList.add(HX[n][1]);const f=document.createElement('iframe');f.src='hx/'+HX[n][0]+'.html';f.tabIndex=-1;f.title='';f.onload=()=>f.classList.add('on');L.appendChild(f)}
}
function show(n){cur=(n+21)%%21;setHero(cur);const m=M[cur];
 $('hbi').textContent=cur?cur:'0';$('hbt').textContent=m[0];$('hbd').textContent=m[1]+(m[2]?' · '+m[2]:'');
 try{history.replaceState(null,'','#h'+cur)}catch(e){}paint()}
function paint(){const v=V['h'+cur]||{};$('hby').setAttribute('aria-pressed',v.verdetto==='si');$('hbx').setAttribute('aria-pressed',v.verdetto==='no');
 $('hbn').value=v.nota||'';const n=Object.values(V);const s=n.filter(x=>x.verdetto==='si').length,x=n.filter(x=>x.verdetto==='no').length;
 $('hbst').textContent=db?s+' mi piace · '+x+' no · '+(20-s-x)+' da votare · frecce ← → per cambiare':(B.dataset.msg||'Caricamento dei voti…');
 $('hbl').innerHTML=M.map((m,i)=>{const w=V['h'+i]||{};const t=w.verdetto==='si'?'<span class="y">👍</span>':w.verdetto==='no'?'<span class="n">no</span>':'';
  return '<button data-i="'+i+'" aria-current="'+(i===cur)+'"><i>'+i+'</i>'+m[0]+t+'</button>'}).join('')}
async function save(p){if(!db){B.classList.add('op');$('hbst').textContent='Apri la pagina da claude.ai, con il tuo account, per votare';return}if(busy)return;busy=true;
 const id='h'+cur,next=Object.assign({},V[id]||{},p,{nome:M[cur][0]});
 try{await db.doc('hero-premium/'+id).set(next);V[id]=next;paint()}catch(e){$('hbst').textContent='Non salvato, riprova'}finally{busy=false}}
$('hbp').onclick=()=>show(cur-1);$('hbn2').onclick=()=>show(cur+1);
$('hby').onclick=()=>save({verdetto:(V['h'+cur]||{}).verdetto==='si'?'':'si'});
$('hbx').onclick=()=>save({verdetto:(V['h'+cur]||{}).verdetto==='no'?'':'no'});
$('hbo').onclick=()=>{B.classList.toggle('nt');if(B.classList.contains('nt'))$('hbn').focus()};
$('hbs').onclick=()=>save({nota:$('hbn').value.trim()});$('hbn').onkeydown=e=>{if(e.key==='Enter')save({nota:$('hbn').value.trim()})};
$('hba').onclick=()=>B.classList.toggle('op');
$('hbl').onclick=e=>{const b=e.target.closest('button');if(b){show(+b.dataset.i);B.classList.remove('op')}};
$('hbm').onclick=()=>{B.classList.toggle('mn');const m=B.classList.contains('mn');$('hbm').textContent=m?'Hero '+cur:'–';$('hbm').setAttribute('aria-label',m?'Apri la barra':'Riduci la barra');try{localStorage.setItem('hbmin',m?'1':'0')}catch(e){}};
document.addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea'))return;if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});
// mouse: luce, profondità, mirino
const C=document.querySelector('.hv-cur'),CI=[...C.querySelectorAll('i')];let mx=-99,my=-99,cx=-99,cy=-99,hot=null,bx=[0,0,0,0];
H.addEventListener('pointermove',e=>{const r=H.getBoundingClientRect();H.style.setProperty('--mx',(e.clientX-r.left)+'px');H.style.setProperty('--my',(e.clientY-r.top)+'px');
 H.style.setProperty('--px',((e.clientX-r.left)/r.width*2-1).toFixed(3));H.style.setProperty('--py',((e.clientY-r.top)/r.height*2-1).toFixed(3))});
addEventListener('pointermove',e=>{mx=e.clientX;my=e.clientY;hot=e.target.closest&&e.target.closest('a,button,input')},{passive:true});
(function tick(){requestAnimationFrame(tick);if(!R.classList.contains('hv7'))return;
 cx+=(mx-cx)*.22;cy+=(my-cy)*.22;let t;if(hot){const r=hot.getBoundingClientRect();t=[r.left-6,r.top-6,r.right+6,r.bottom+6]}else t=[cx-14,cy-14,cx+14,cy+14];
 for(let k=0;k<4;k++)bx[k]+=(t[k]-bx[k])*.28;
 const P=[[bx[0],bx[1]],[bx[2]-8,bx[1]],[bx[2]-8,bx[3]-8],[bx[0],bx[3]-8]];CI.forEach((el,k)=>el.style.transform='translate('+P[k][0]+'px,'+P[k][1]+'px)');
 C.querySelector('b').style.transform='translate('+mx+'px,'+my+'px)'})();
const h=parseInt((location.hash.match(/^#h(\\d+)$/)||[])[1]);show(h>=0&&h<=20?h:0);
if(B.classList.contains('mn'))$('hbm').textContent='Hero '+cur;
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(M.map((_,i)=>db.doc('hero-premium/h'+i).get().catch(()=>null)));all.forEach((s,i)=>{if(s&&s.exists)V['h'+i]=s.data()})}
 catch(e){db=null;B.dataset.msg='Apri la pagina da claude.ai, con il tuo account, per votare'}paint()})();
}
</script>''' % (json.dumps(M, ensure_ascii=False), json.dumps({k: v for k, v in HX.items()}))

assert html.find('<div class="bl b1">') > html.find('<section class="hero">') > 0
html = html.replace('<div class="bl b1">', LAYER_PRE + '<div class="bl b1">', 1)
html = html.replace('<div class="grain"></div>', '<div class="grain"></div>' + LAYER, 1)
html = re.sub(r'<title>[^<]*</title>', '<title>Hero premium · 20 alternative</title>\n<meta name="claude:search" content="Homepage Dmood con 20 varianti premium della hero: stesso titolo, testi e impaginazione, cambiano solo dettagli come shader, luci, griglie, cursore e micro animazioni. Una barra in basso permette di passare da una variante all\'altra e votarle con mi piace o no e una nota.">', html, count=1)
i = html.rfind('</head>'); html = html[:i] + CSS + html[i:]
i = html.rfind('</body>'); html = html[:i] + BAR + JS + html[i:]
os.makedirs(OUT, exist_ok=True)
open(OUT + 'index.html', 'w').write(html)
print('ok', len(html))
