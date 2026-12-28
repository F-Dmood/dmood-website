# Stile developermood.com su tutto il sito (Fabio, 2026-12-22): si attiva (html.dms) quando è mostrata la hero 22.
# Nero pieno sulle parti scure, etichette maiuscole con quadratino, seconda parte dei titoli grigia, pulsanti lime con freccia nel cerchio,
# menu maiuscolo senza capsula. Il cursore a punto+anello c'è già con la hero 22.
CSS=r'''
/* Fabio 2026-12-23: due pulsanti, «Leggi il manifesto» scuro e «Parliamone» lime (hero e fascia del manifesto) */
html body .btn.btn-dk.btn-dk.btn-dk.btn-dk.btn-dk.btn-dk.btn-dk{display:inline-flex!important;align-items:center;gap:14px;padding:6px 6px 6px 24px!important;min-height:52px;font-weight:500!important;border:0!important;background:#000!important;color:#EEF2EA!important;box-shadow:inset 0 0 0 1px rgba(238,242,234,.36)!important}
html body .btn.btn-dk.btn-dk.btn-dk.btn-dk.btn-dk.btn-dk.btn-dk::after{content:"↗";width:40px;height:40px;border-radius:50%;display:grid;place-items:center;font-size:15px;flex:none;background:#8EFF01!important;color:#0B0C0D!important}
html body .btn.btn-dk.btn-dk.btn-dk.btn-dk.btn-dk.btn-dk.btn-dk:has(.hv-ar)::after{display:none!important}
html body .btn.btn-dk .hv-ar{background:#8EFF01!important;color:#0B0C0D!important}
html body section.cmx-l .btn.btn-lt.btn-lt.btn-lt.btn-lt.btn-lt.btn-lt{background:transparent!important;color:#121314!important;box-shadow:inset 0 0 0 1px rgba(18,19,20,.3)!important}
html body section.cmx-l .btn.btn-lt.btn-lt.btn-lt.btn-lt.btn-lt.btn-lt::after{background:#121314!important;color:#8EFF01!important}
html body .acts.two,html body .cm-act.two{display:flex!important;flex-wrap:wrap;gap:12px!important;align-items:center}
/* hero 9 «Con indice» (scelta di Fabio 2026-12-23) allineata allo stile del sito */
html body .hero.hv9 h1{font-weight:640!important;letter-spacing:-.035em!important}
html body .hero.hv9 h1 .tww{opacity:1!important}
/* Fabio 2026-12-23: cursore visibile anche sopra il manifesto e le finestre */
html body .dmc{z-index:2147483000!important}
/* Fabio 2026-12-23: «AI First» non in corsivo */
html body main em.lime{font-family:inherit!important;font-style:normal!important;letter-spacing:inherit!important;font-weight:inherit!important}
/* manifesto con la stessa UI del sito */
html body .mf{background:#000!important}html body .mf::before{display:none!important}
html body .mf .mf-ey{display:flex;align-items:center;gap:10px;text-transform:uppercase;font-size:12px!important;letter-spacing:.08em!important;font-weight:600!important;color:#EEF2EA!important}
html body .mf .mf-ey::before{content:"";width:8px;height:8px;flex:none;background:#8EFF01}
html body .mf .mf-bt{display:flex;align-items:center;gap:10px}html body .mf .mf-bt::before{content:"";width:8px;height:8px;background:#8EFF01}
html body .mf h1,html body .mf h2,html body .mf h3{font-weight:640!important}
html body .mf h1 em,html body .mf h2 em{font-family:inherit!important;font-style:normal!important}
html body .mf-p p.mf-n{color:rgba(238,242,234,.32)!important;-webkit-text-stroke:0!important;font-weight:500!important;font-size:clamp(40px,4.4vw,68px)!important;letter-spacing:-.04em!important}
html body .mf-p.in p.mf-n{color:#8EFF01!important}
html body .mf .mf-dl,html body .mf .btn.mf-dl2{display:inline-flex!important;align-items:center;gap:12px;padding:5px 5px 5px 20px!important;min-height:44px;border-radius:999px;background:#8EFF01!important;color:#0B0C0D!important;font-weight:500!important;border:0!important}
html body .mf .mf-dl::after,html body .mf .btn.mf-dl2::after{content:"↓";width:34px;height:34px;border-radius:50%;background:#0B0C0D;color:#8EFF01;display:grid;place-items:center;font-size:14px;flex:none}
html body .mf .mf-dl svg{display:none}
html body .mf .mf-x{border:1px solid rgba(238,242,234,.22)!important;background:transparent!important}
/* Fabio 2026-12-22: niente riga legale in fondo alla hero (resta nel footer); tutti i titoli in pieno colore */
html body .hero .hv-ft{display:none!important}
html body main .tww.d,html body main .hero .tww,html body .hero.hv22 h1 .ln:nth-child(2) .tww{opacity:1!important;color:inherit!important}
html body .hero.hv22 h1 em.lime,html body .hero.hv22 h1 em.lime .tww{color:#8EFF01!important}
html.dms body,html.dms main{background:#000!important}
html.dms body main section.sec.night,html.dms body main section.night,html.dms body #manifesto-band,html.dms body main section.cm:not(.cm-lime),html.dms body footer.foot{background:#000!important}
html.dms body main section.night::before,html.dms body main section.night::after{opacity:.35}
html.dms body main section.night :is(.cd,.lv,.nb,.stk,.case,.tc,.pcc,.gc){background:#0B0C0D!important;box-shadow:inset 0 0 0 1px rgba(238,242,234,.1)!important}
/* etichette */
html.dms body main .lab,html.dms body .cm .cm-lab{text-transform:uppercase;font-size:12px!important;letter-spacing:.08em!important;font-weight:600!important;display:flex;align-items:center;gap:10px}
html.dms body main .lab::before,html.dms body .cm .cm-lab::before{content:"";width:8px;height:8px;flex:none;background:#8EFF01;display:inline-block}
html.dms body main :is(.paper,.light,.sec:not(.night)) .lab::before{background:#121314}
html.dms body main .lab[data-no]::before{content:""}
html.dms body main .night .lab{color:#EEF2EA!important}
/* titoli: parte attenuata in grigio pieno invece della trasparenza */
/* pulsanti */
html.dms body .btn:not(.mf-dl):not(.mf-dl2):not(.cm-bk){display:inline-flex!important;align-items:center;gap:14px;padding:6px 6px 6px 24px!important;min-height:52px;height:auto!important;font-weight:500!important;background:#8EFF01!important;color:#0B0C0D!important;border:0!important}
html.dms body .btn:not(.mf-dl):not(.mf-dl2):not(.cm-bk)::after{content:"↗";width:40px;height:40px;border-radius:50%;background:#0B0C0D;color:#8EFF01;display:grid;place-items:center;font-size:15px;flex:none;transition:transform .35s cubic-bezier(.2,.7,.2,1)}
html.dms body .btn:not(.mf-dl):not(.mf-dl2):not(.cm-bk):hover::after{transform:rotate(45deg)}
html.dms body .hv22 .acts .btn::after,html.dms body .btn:has(.hv-ar)::after{display:none!important}
html.dms body .nv nav .btn{min-height:44px;padding:4px 4px 4px 18px!important;font-size:13px;text-transform:uppercase;letter-spacing:.03em}
html.dms body .nv nav .btn::after{width:34px!important;height:34px!important;font-size:13px!important}
/* menu */
html.dms body .nv nav{background:transparent!important;border:0!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
html.dms body .nv nav a:not(.btn){text-transform:uppercase;font-size:13px;letter-spacing:.03em;font-weight:500}
html.dms body .mo-top{background:rgba(0,0,0,.82)!important}
'''
JS=r'''(function(){var H=document.documentElement;function up(){var a=document.querySelector('.slot[data-s=hero] .alt.on');var on=true;/* Fabio 2026-12-23: stile del sito sempre attivo, qualunque hero */H.classList.toggle('dms',on);
 if(on)document.querySelectorAll('.btn').forEach(function(b){if(b.querySelector('.hv-ar'))return;var t=b.lastChild;if(t&&t.nodeType===3&&/\s*[→↗]\s*$/.test(t.nodeValue))t.nodeValue=t.nodeValue.replace(/\s*[→↗]\s*$/,'')})}
var s=document.querySelector('.slot[data-s=hero]');if(s)new MutationObserver(up).observe(s,{subtree:true,attributes:true,attributeFilter:['class']});up()})();
'''
# Fabio 2026-12-23: via i numeri dalla prima sezione dopo la hero
JS+=r"""(function(){document.querySelectorAll('.slot[data-s=modello] .alt').forEach(function(a){
 var w=[].filter.call(a.querySelectorAll('*'),function(e){return !e.children.length&&/\+40|58%|impatto sulle/.test(e.textContent)});if(!w.length)return;
 var c=w[0];while(c&&!w.every(function(x){return c.contains(x)}))c=c.parentElement;if(!c)return;
 if(!c.querySelector('h3')){c.style.display='none';return}
 [].forEach.call(c.children,function(k){if(w.some(function(x){return k.contains(x)})&&!k.querySelector('h3'))k.style.display='none'})})})();
"""
JS+=r"""(function(){
 document.querySelectorAll('.slot[data-s=hero] .acts').forEach(function(a){var b=a.querySelector('.btn');if(!b||a.querySelector('.mf-open')||a.closest('.hv9c'))return;var m=document.createElement('a');m.className='btn btn-dk mf-open';m.href='#manifesto';
  m.innerHTML=b.querySelector('.hv-ar')?'Leggi il manifesto<i class="hv-ar" aria-hidden="true">↗</i>':'Leggi il manifesto';a.appendChild(m);a.classList.add('two')});
 document.querySelectorAll('.slot[data-s=chiusura] .cm-act').forEach(function(a){var m=a.querySelector('.btn.mf-open');if(!m||a.querySelector('.btn-p')||a.classList.contains('cn17a')){a.classList.add('two');return}
  var light=!!a.closest('.cmx-l');if(!light)m.classList.add('btn-dk');var p=document.createElement('a');p.className='btn btn-p'+(light?' btn-lt':'');p.href='#';p.textContent='Parliamone';
  m.insertAdjacentElement('afterend',p);a.classList.add('two')});
})();
"""

