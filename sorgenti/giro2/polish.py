# Rifinitura generale (Fabio 24/12 13:20): una scala unica per titoli, testi, spazi; entrate e micro interazioni uniformi
CSS=r"""
:root{--ep:cubic-bezier(.16,1,.3,1)}
html{scroll-behavior:smooth}
/* titoli di sezione: stessa scala ovunque */
html body main section.t3 .t3-h h2{font-size:clamp(35px,4.3vw,62px)!important;line-height:1.02!important;font-weight:640!important;letter-spacing:-.065em!important}
html body main section.t3 .t3-h{max-width:900px}
/* etichetta → titolo: 24px in tutte le sezioni */
html body main .g.hd>.lab{margin-bottom:24px!important}html body main section.t3 .t3-h p.lab{margin-bottom:24px!important}
html body main .cm-lab{margin-bottom:24px!important}
/* testi introduttivi: stesso corpo e colore */
html body main section.t3 .t3-d{font-size:clamp(16px,1.35vw,19.5px);line-height:1.5;color:#5E605D;margin-top:24px;max-width:38em}
html body main section.t3 .t3-g{margin-top:clamp(40px,4.4vw,64px)}
html body main section.t3 .t3-b+.t3-b{margin-top:clamp(72px,7vw,104px);padding-top:clamp(64px,6vw,96px)}
html body main section.t3 .t3-g .kd{font-size:16px;line-height:1.55;color:#5E605D}
html body main section.t3 .t3-4 .kd{font-size:15px}
html[data-cs="29"] .slot[data-s=hero] .hv-ds{font-size:clamp(16px,1.35vw,19.5px)}
@media(prefers-reduced-motion:no-preference){
 /* entrate: stesso movimento, morbido, niente scatti */
 html body main .rv{transform:translate3d(0,28px,0);transition:opacity 1s var(--ep),transform 1.15s var(--ep)!important;transition-delay:calc(var(--i,0)*.09s)!important;backface-visibility:hidden}
 html body main .rv.in{transform:none;opacity:1}
 html body main .t3-h.rv>*,html body main .t3-g.rv>div{transform:translate3d(0,24px,0);transition:opacity 1s var(--ep),transform 1.15s var(--ep)}
 html body main .t3-h.rv.in>*,html body main .t3-g.rv.in>div{transform:none}
 /* micro interazioni */
 main .t3-g>div,main .tm-pan>div,main .av-pc>div,main .kp>div{transition:background-color .6s var(--ep)}
 main .t3-g>div:hover,main .tm-pan>div:hover,main .av-pc>div:hover{background-color:rgba(18,19,20,.028)}
 main .t3-g .ic,main .tm-pan .ic,main .av-pc .ic{transition:transform .6s var(--ep),background-color .6s var(--ep)}
 main .t3-g>div:hover .ic,main .tm-pan>div:hover .ic,main .av-pc>div:hover .ic{transform:translateY(-3px)}
 .btn{transition:transform .5s var(--ep),background-color .35s ease,color .35s ease,box-shadow .5s var(--ep)}
 .btn:hover{transform:translateY(-2px)}
 .btn:active{transform:translateY(0) scale(.98);transition-duration:.15s}
 .btn .hv-ar,.btn i{transition:transform .5s var(--ep)}
 .btn:hover .hv-ar{transform:rotate(45deg)}
 .nv nav a:not(.btn){transition:opacity .3s ease}.nv nav:hover a:not(.btn){opacity:.6}.nv nav a:not(.btn):hover{opacity:1}
}
"""
CSS+=r"""
/* titoli di sezione più contenuti (Fabio 24/12 14:11) */
html body main .slot section h2,html body main section.t3 .t3-h h2,html.dms body main .slot section.sec h2{font-size:clamp(30px,3.3vw,48px)!important;line-height:1.08!important;letter-spacing:-.045em!important}
html body main .slot section.cm h2{font-size:clamp(30px,3.3vw,48px)!important}
"""
CSS+=r"""@media(max-width:860px){html body main .slot section.cm.cm h2,html.dms body main .slot section.cm h2{font-size:30px!important}}"""
CSS+=r"""
/* REGOLA: la larghezza dei titoli non supera il 60% della griglia (Fabio 24/12 14:13) */
@media(min-width:861px){
html body main section.t3 .t3-h{max-width:60%!important}

html body main .slot section.pq .qb h2{max-width:90%!important}
html body main .slot section.cm .cn17h>div{max-width:60%!important}html body main .slot section.cm .cn17h h2{max-width:100%!important;white-space:normal!important}html body main .slot section.cm .cn17h h2 *{white-space:normal!important}
}
"""
CSS+=r"""html body main .slot section .tm-pan h3,html body main .slot section .av-pc h3{font-size:clamp(20px,1.7vw,24px)!important;letter-spacing:-.02em!important;line-height:1.2!important}"""
CSS+=r"""
/* hero: titolo un po' più piccolo, descrizione tutta bianca (Fabio 24/12 14:15) */
html body main .slot[data-s=hero] section.hero h1{font-size:clamp(42px,5.2vw,74px)!important;line-height:1.02!important}
html body .slot[data-s=hero] .hv-ds,html body .slot[data-s=hero] .hv-ds b{color:#EEF0EC!important}
"""
CSS+=r"""
/* nomi dei moduli Intelligence in bianco su una riga, frase sotto opacizzata (Fabio 24/12 14:40) */
html body p.nl b{display:block;color:#F2F4F0;margin-bottom:.08em}
html body section.ixq .cdh .nl b{color:#F2F4F0}
html body p.nl{color:rgba(238,242,234,.5)}
"""
CSS+=r"""
/* Perché da telefono: icona a sinistra, titolo, + a destra (Fabio 24/12 15:20) */
@media(max-width:860px){html body .pq-k{flex-direction:row!important;align-items:center}html body .pq-k .pq-top{display:contents}html body .pq-k .pq-top .ic{display:grid!important;order:0;flex:none;margin:0}html body .pq-k h3{order:1}html body .pq-k .pq-pl{order:2;margin-left:auto;flex:none}}
"""
CSS+=r"""
/* controllo «AI First» lime / bianco nella hero (Fabio 24/12 15:22) */
html.aifw .slot[data-s=hero] .lime{color:#F2F4F0!important;-webkit-text-fill-color:#F2F4F0!important;background:none!important}
#mb .mb-af{display:none;align-items:center;white-space:nowrap;flex:none;height:36px;padding:0 14px;border:0;border-radius:10px;background:rgba(255,255,255,.1);color:#fff;font:inherit;font-size:13px;font-weight:600;cursor:pointer}#mb.on-hero .mb-af{display:inline-flex}
#mb .mb-af i{display:inline-block;width:10px;height:10px;border-radius:50%;background:#8EFF01;margin-right:7px;align-self:center}html.aifw #mb .mb-af i{background:#F2F4F0}
"""
JS_AF=r"""(function(){var k='sf-aif',w=localStorage.getItem(k)==='w';function ap(){document.documentElement.classList.toggle('aifw',w)}ap();
function mk(){var m=document.getElementById('mb'),sy=m&&m.querySelector('.mb-sy');if(!m||m.querySelector('.mb-af'))return;var b=document.createElement('button');b.type='button';b.className='mb-af';
function tx(){b.innerHTML='<i></i>AI First '+(w?'bianco':'lime')}tx();b.onclick=function(){w=!w;localStorage.setItem(k,w?'w':'l');ap();tx();};
(sy?sy.parentNode.insertBefore(b,sy):m.appendChild(b));function hv(){var h=document.querySelector('.slot[data-s=hero]');if(!h)return;var r=h.getBoundingClientRect();m.classList.toggle('on-hero',r.bottom>innerHeight*.45)}hv();addEventListener('scroll',hv,{passive:true})}
setTimeout(mk,600);setTimeout(mk,2000)})();"""
CSS+=r"""
/* card del Perché con lo stesso fondo delle card di Dmood Intelligence (Fabio 24/12 16:05) */
html body .slot[data-s=perche] .pq-k{background:#0D0E0F!important;border-color:transparent!important;box-shadow:inset 0 0 0 1px rgba(238,242,234,.12)!important}
"""
CSS+=r"""
/* formazione finanziabile più evidente, sobria (Fabio 24/12 16:17) */
html.dms body main .slot[data-s=adozione] section.av .av-pf,html body .slot[data-s=adozione] .av-pf{display:grid!important;grid-template-columns:48px 1fr;column-gap:20px;row-gap:4px;align-items:center;margin-top:28px!important;padding:24px 28px!important;border-radius:20px!important;background:#F4F4F2!important;border:0!important;font-size:16px!important;line-height:1.5!important;color:#5E605D!important}
html body .slot[data-s=adozione] .av-pf::before{content:"";grid-row:1/span 2;width:48px;height:48px;border-radius:14px;background:#D8D9D4 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%234A4C49'%3E%3Cpath d='M12 2 3 6.5 12 11l9-4.5L12 2Zm-6 7.3V14c0 2.2 2.7 4 6 4s6-1.8 6-4V9.3l-6 3-6-3ZM20 8v6h1.5V7.2L20 8Z'/%3E%3C/svg%3E") center/24px no-repeat}
html body .slot[data-s=adozione] .av-pf b{display:block;font-size:18px;font-weight:640;letter-spacing:-.02em;color:#121314}
@media(max-width:860px){html.dms body main .slot[data-s=adozione] section.av .av-pf,html body .slot[data-s=adozione] .av-pf{grid-template-columns:1fr!important;padding:22px!important}html.dms body main .slot[data-s=adozione] section.av .av-pf::before,html body .slot[data-s=adozione] .av-pf::before{grid-row:auto;margin-bottom:10px}}
"""
# Fabio 25/12 18:05: nelle sezioni chiare il quadratino delle etichette è lime (prima grafite)
CSS+=r"""
html.dms body main :is(.paper,.light,.sec:not(.night)) .lab::before,html.dms body main .slot :is(.paper,.light) .lab::before{background:#8EFF01!important}
"""
# Fabio 25/12 18:08: paragrafo più vicino al titolo quando va sotto (tablet/telefono) e linea più leggera nei pannelli chiari
CSS+=r"""
@media(max-width:900px){html.dms body main .g.hd .c-side{margin-top:16px!important}html.dms body main .g.hd .c-side>.txt:first-child{margin-top:0!important}}
html.dms body main .av-pc{border-top-color:rgba(18,19,20,.16)!important}
"""
# Fabio 27/12 08:20: hero, la frase in grassetto e il testo che segue con la stessa interlinea (niente spazio in più)
CSS+=r"""
html body .slot[data-s=hero] .hv-ds b{margin-bottom:0!important}
"""
