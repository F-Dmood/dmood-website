# Fabio 28/12 13:37: prova degli effetti 4 (cifre che si compongono), 5 (quadratino che pulsa), 24 (cambio di tono tra sezioni), 30 (menu in vetro allo scroll).
# (28/12 15:11: tolti cambio di tono e interruttore; 4 e 5 sempre attivi) Interruttore «Effetti in prova» in basso a sinistra (localStorage dm-fx). Classe html.fxp.
# Fabio 28/12 13:38: menu in alto = solo «Manifesto» con freccia (al posto di Parliamone e dei link).
import re
CSS=r"""
html.fxm *,html.fxm *::before{transition:none!important}
/* 4 cifre */
html.fxp [data-mn]{display:none!important}
.fx4d{display:none}html.fxp .fx4d{display:inline}
html.fxp .fx4d span{display:inline-block}
html.fxp .mngo .fx4d span{animation:fx4 .7s cubic-bezier(.2,.7,.1,1) both}
@keyframes fx4{from{opacity:0;transform:translateY(.35em)}to{opacity:1;transform:none}}
/* 5 quadratino */
@keyframes fx5{0%{box-shadow:0 0 0 0 rgba(142,255,1,.65)}100%{box-shadow:0 0 0 8px rgba(142,255,1,0)}}
html.fxp .lab.in::before{animation:fx5 1.1s ease-out .2s 2}
/* Fabio 28/12 15:11: via il + dai moduli Intelligence, titolo più largo */
html body main .slot[data-s=intelligence] .cdh .rb{display:none!important}
html body main .slot[data-s=intelligence] p.nl{max-width:none!important}
/* Fabio 28/12 15:21: niente trasparenza sulle card di Cosa comprende al passaggio; dentro gli schermi niente dissolvenza, solo una piccola salita */
html body main .slot[data-s=intelligence] .ma .cd,html body main .slot[data-s=intelligence] .ma:has(.cd:hover) .cd:not(:hover){opacity:1!important}
html body main .slot[data-s=intelligence] .alt.on .blk.ma>article.cd.rv.in{opacity:1!important}
html body .mn .mn-in{opacity:1!important;transform:translateY(6px);transition:transform .5s cubic-bezier(.2,.7,.1,1) var(--d,.1s)!important}
html body .mn .mngo .mn-in{transform:none}
/* Fabio 28/12 15:39: iPhone Duo. Aperto in verticale (626pt, piega al centro): box a due colonne con lo spazio tra le colonne sulla piega. Intelligence resta a una colonna (schermi troppo stretti a due). Aperto in orizzontale (890pt): Intelligence a 2x2 uguali */
@media (min-width:600px) and (max-width:860px){
html body main .slot .alt.on .t3-g.t3-2,html body main .slot .alt.on .t3-g.t3-4,html body main .slot[data-s=perche] .alt.on .pq6,html body main .slot[data-s=operativo] .alt.on .tm-pan{grid-template-columns:repeat(2,minmax(0,1fr))!important;column-gap:24px!important;row-gap:24px!important}
html body main .slot[data-s=perche] .alt.on .pq6>*{grid-column:auto!important;min-width:0}
html body main .slot[data-s=operativo] .alt.on .tm-pan>:last-child:nth-child(odd){grid-column:1/-1!important}
}
@media (min-width:861px) and (max-width:1024px){
html body main .slot[data-s=intelligence] .alt.on .blk.ma{grid-template-columns:repeat(2,minmax(0,1fr))!important}
html body main .slot[data-s=intelligence] .alt.on .blk.ma>*{grid-column:auto!important;min-width:0;flex:0 0 calc(50% - 10px)!important;max-width:calc(50% - 10px)!important}
}
/* Fabio 28/12 16:24: card di Perché Dmood Intelligence più rapide (prima 1,2 s a cascata, arrivando si vedeva nero) */
html body main .slot[data-s=perche] .alt.on .pq6>.rv{transition:opacity .45s cubic-bezier(.2,.7,.2,1),transform .45s cubic-bezier(.2,.7,.2,1),filter .45s ease!important}
html body main .slot[data-s=perche] .alt.on .pq6>.rv:nth-child(1){transition-delay:0s!important}
html body main .slot[data-s=perche] .alt.on .pq6>.rv:nth-child(2){transition-delay:.04s!important}
html body main .slot[data-s=perche] .alt.on .pq6>.rv:nth-child(3){transition-delay:.08s!important}
html body main .slot[data-s=perche] .alt.on .pq6>.rv:nth-child(4){transition-delay:.12s!important}
html body main .slot[data-s=perche] .alt.on .pq6>.rv:nth-child(5){transition-delay:.16s!important}
html body main .slot[data-s=perche] .alt.on .pq6>.rv:nth-child(6){transition-delay:.2s!important}
/* Fabio 28/12 16:25: in hero «AI First.» del titolo bianco come il resto (non lime) */
html body main .slot[data-s=hero] h1 em.lime,html.aifw body main .slot[data-s=hero] h1 em.lime{color:#fff!important;-webkit-text-fill-color:#fff!important;background:none!important}
/* Fabio 28/12 16:31: cursore sempre sopra a tutto (anche al riquadro cookie) */
html body .dmc{z-index:2147483647!important}html body #ck{z-index:2147483600!important}
html body main .slot[id]{scroll-margin-top:0}
/* Fabio 28/12 16:33: su telefono via la colonna Esplora dal footer */
@media(max-width:860px){html body .slot[data-s=footer] .alt.on footer div:has(>nav.fz-v){display:none!important}}
/* Fabio 28/12 16:35: logo Dan John più piccolo (scritta lunga, sembrava più grande degli altri) */
html body img[src$="danjohn.png"]{height:20px!important;width:auto!important}
/* Fabio 28/12 16:47: su telefono (Duo chiuso) testi e spazi più grandi, in proporzione */
@media (max-width:600px){html body{zoom:1.15}
/* Fabio 28/12 17:12: titolini mai su due righe */
html body p.lab,html body .hv-ey,html body p.cm-lab{white-space:nowrap!important;flex-wrap:nowrap!important;min-width:0}
html body p.lab::after{display:none!important}
/* Fabio 28/12 17:29: footer su telefono senza etichette Contatti/Sede, solo email e indirizzo divisi dalla linea */
html body footer .fr-g .fz-lb{display:none!important}
html body footer .fr-g>div:not(.fr-b){grid-template-columns:1fr!important}
/* Fabio 28/12 17:32: card della formazione su telefono allineate a sinistra, con un pezzo della successiva visibile */
html body .fc-tr>.fc-c{flex:0 0 84%!important;width:84%!important;max-width:none!important}
/* Fabio 28/12 17:41: titoli di sezione su telefono a tutta larghezza (niente bilanciamento né a capo forzati) e poco più grandi */
html:root:root:root body:not(#_):not(#__) main .slot .alt.on section h2,html:root body main h2{text-wrap:wrap!important;max-width:none!important;font-size:26px!important}
html:root body main h2 br{display:none!important}
/* Fabio 28/12 18:44: su telefono anche hero e titoli dei box a tutta larghezza */
html:root body main h1 .ln,html:root body main h1 .ln>span{display:inline!important}
html:root body main h1 .ln+.ln::before{content:' '}
html:root body main .hv-ds,html:root body main .hv-ds *{text-wrap:wrap!important}
html:root body main .hv-ds br{display:none!important}
html:root body main h1,html:root body main h3,html:root body main .hx-t{text-wrap:wrap!important;max-width:none!important}
html:root body main h1 br,html:root body main h3 br{display:none!important}
/* Fabio 28/12 18:50: box del Perché su telefono a 18, sono stretti (icona e +) e andavano su tre righe */
html:root:root:root:root:root body:not(#_):not(#__):not(#___):not(#____) main .slot[data-s=perche] h3{font-size:18px!important}
/* Fabio 28/12 18:39: su telefono hero 36, sezioni 26, titoli dei box 20 */
html:root:root:root:root body:not(#_):not(#__):not(#___) main .slot h1,html:root:root:root:root body:not(#_):not(#__):not(#___) main .slot h1 *{font-size:36px!important}
html:root:root:root:root body:not(#_):not(#__):not(#___) main .slot h3,html:root:root:root:root body:not(#_):not(#__):not(#___) main .slot .hx-t,html:root:root:root:root body:not(#_):not(#__):not(#___) main .slot .hx-t b{font-size:20px!important}}
/* Fabio 28/12 15:12: pulsante Scarica nel Manifesto su telefono, solo il cerchio con la freccia */
@media(max-width:860px){html body .mf .mf-dl{width:auto!important;padding:5px!important;gap:0!important;background:transparent!important}html body .mf .mf-dl::after{width:34px;height:34px;background:#8EFF01!important;color:#0B0C0D!important}}
@media (prefers-reduced-motion: reduce){html.fxp .lab.in::before,html.fxp .mngo .fx4d span,html.fxp header.nv.fx30{animation:none}}
"""
JS=r"""(function(){var R=document.documentElement,k='dm-fx';
function fmt(v,f){var r=String(Math.round(v));return f==='k'?r.replace(/\B(?=(\d{3})+(?!\d))/g,'.'):r}
document.querySelectorAll('[data-mn]').forEach(function(e){var s=document.createElement('span');s.className='fx4d';fmt(+e.dataset.mn,e.dataset.f).split('').forEach(function(c,i){var d=document.createElement('span');d.textContent=c;d.style.animationDelay=(i*.07)+'s';s.appendChild(d)});e.after(s)});
R.classList.add('fxp');
/* Fabio 28/12 16:31: il menu del footer porta alle sezioni */
var SEC={'il modello':'chisiamo','piattaforma':'intelligence','clienti':'chiusura','formazione':'adozione','supporto operativo':'operativo'};
Object.keys(SEC).forEach(function(k){var sl=document.querySelector('.slot[data-s='+SEC[k]+']');if(sl&&!sl.id)sl.id=k==='il modello'?'modello-ai-first':k==='piattaforma'?'dmood-intelligence':k==='clienti'?'clienti':SEC[k]});
document.querySelectorAll('footer a').forEach(function(a){var t=(a.textContent||'').trim().toLowerCase();if(SEC[t]&&(a.getAttribute('href')||'#')==='#'){var sl=document.querySelector('.slot[data-s='+SEC[t]+']');if(sl)a.setAttribute('href','#'+sl.id)}});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('footer a[href^="#"]');if(!a)return;var id=a.getAttribute('href').slice(1);if(!id||id==='manifesto')return;var el=document.getElementById(id);if(!el)return;e.preventDefault();var y=el.getBoundingClientRect().top+scrollY;scrollTo({top:y,behavior:'smooth'});history.replaceState(null,'','#'+id)});
/* Perché: le card entrano appena la griglia si avvicina allo schermo */
var pq=document.querySelector('.slot[data-s=perche] .alt.on .pq6');if(pq&&'IntersectionObserver' in window){var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){[].forEach.call(pq.children,function(c){c.classList.add('in')});o.disconnect()}})},{rootMargin:'0px 0px 15% 0px'});o.observe(pq)}
})();"""
# Fabio 28/12 15:25: le CTA «Parliamone» aprono il calendario Cal.com come sul sito attuale (dmood/30min, vista mese, colore lime)
CAL=r"""<script>(function (C, A, L) { let p = function (a, ar) { a.q.push(ar); }; let d = C.document; C.Cal = C.Cal || function () { let cal = C.Cal; let ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement("script")).src = A; cal.loaded = true; } if (ar[0] === L) { const api = function () { p(api, arguments); }; const namespace = ar[1]; api.q = api.q || []; if(typeof namespace === "string"){cal.ns[namespace] = cal.ns[namespace] || api;p(cal.ns[namespace], ar);p(cal, ["initNamespace", namespace]);} else p(cal, ar); return;} p(cal, ar); }; })(window, "https://app.cal.com/embed/embed.js", "init");
try{Cal("init","30min",{origin:"https://cal.com"});Cal.ns["30min"]("ui",{"styles":{"branding":{"brandColor":"#8EFF01"}},"hideEventTypeDetails":false,"layout":"month_view"})}catch(e){}
(function(){var U='https://cal.com/dmood/30min';function isCta(a){if(!a||a.tagName!=='A')return false;var t=(a.textContent||'').trim().toLowerCase();return /^(parliamone|let.s talk)/.test(t)&&(a.getAttribute('href')==='#'||a.getAttribute('href')===U)}
function mark(){document.querySelectorAll('a').forEach(function(a){if(isCta(a)){a.href=U;a.target='_blank';a.rel='noopener'}})}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a');if(!isCta(a))return;e.preventDefault();var ok=false;try{if(window.Cal&&Cal.ns&&Cal.ns['30min']&&document.querySelector('script[src*="app.cal.com/embed"]')&&window.Cal.__ready!==false){Cal.ns['30min']('modal',{calLink:'dmood/30min',config:{layout:'month_view'}});ok=true}}catch(x){}
 setTimeout(function(){if(!document.querySelector('cal-modal-box,cal-floating-button,[class*="cal-modal"]'))window.open(U,'_blank','noopener')},ok?1500:0)},true);
mark();addEventListener('load',mark);setTimeout(mark,1500);setTimeout(mark,4000)})();</script>"""
def apply_fx(h):
    i=h.index('<nav class="glass" aria-label="Principale">');j=h.index('</nav>',i)
    h=h[:i]+'<nav class="glass" aria-label="Principale"><a class="btn mf-open" href="#manifesto">Manifesto</a>'+h[j:]
    return h.replace('</body>','<style>'+CSS+'</style><script>'+JS+'</script>'+CAL+'</body>',1)
