# Chiusura del sito (Fabio 2026-12-23 19:09): coerenza di stile + entrata del Chi siamo.
# Regole: scuri sempre #000 con pannelli grafite neutri (niente verdi); chiari solo due toni, #fff e #F4F4F2, alternati; pannelli chiari a filetto.
P='html.dms body main '
CSS=P+r'''section.sec.mp.mpl.mpl,html.dms body main section.sec.paper.tm.tm{background:#F4F4F2!important}
'''+P+r'''section.sec.paper.av.av{background:#fff!important}
'''+P+r'''section.sec .av-pan.av-pan,'''+P+r'''section.sec .tm-pan.tm-pan,'''+P+r'''section.sec .mq-p.mq-p{background:transparent!important;box-shadow:inset 0 0 0 1px rgba(18,19,20,.14)!important;border-color:transparent!important}
'''+P+r'''section.sec.paper .ic.ic,'''+P+r'''section.sec.mp .ic.ic{background:#E6E6E3!important}
'''+P+r'''section.ic4s article.cd.cd{background:#0D0E0F!important;box-shadow:inset 0 0 0 1px rgba(238,242,234,.14)!important}
'''+P+r'''section.ic4s .agm.agm{background:#1A1B1D!important;border-color:#2B2C2F!important}
'''+P+r'''section.ic4s .a-p.a-p{background:#2B2C2F!important}
'''+P+r'''section.ic4s .rw-tg.rw-tg{background:#3A3B3E!important}
'''+P+r'''section.pq .ic.ic{background:#1C1D1F!important}
/* Chi siamo: entrata */
html body .chs .chx .chw{display:inline-block;opacity:0;transform:translateY(.45em);filter:blur(6px);transition:opacity .6s ease var(--d,0ms),transform .9s cubic-bezier(.2,.7,.2,1) var(--d,0ms),filter .6s ease var(--d,0ms),color .35s ease,background-color .35s ease}
html body .chs.cs-in .chx .chw{opacity:1;transform:none;filter:none}
html body .chs.cs-done .chx .chw{--d:0ms}
html body .chs .cs-in-x{opacity:0;transform:translateY(16px);transition:opacity .7s ease .5s,transform .9s cubic-bezier(.2,.7,.2,1) .5s}
html body .chs.cs-in .cs-in-x{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){html body .chs .chx .chw,html body .chs .cs-lab,html body .chs .cs-in-x{opacity:1;transform:none;filter:none;transition:color .2s}}
'''
JS=r'''(function(){function prep(sec){if(sec._p)return;sec._p=1;sec.querySelectorAll('.chx').forEach(function(x){x.querySelectorAll('.chw').forEach(function(w,i){w.style.setProperty('--d',Math.min(i*16,900)+'ms')})});
 [].forEach.call(sec.querySelectorAll('.cs-3,.cs-pills,.cs-g66>div:last-child,.cs-rule2,.cs-mq,.cs-h,.cs-kw,.cs-t2'),function(e){e.classList.add('cs-in-x')})}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var s=e.target;s.classList.add('cs-in');io.unobserve(s);setTimeout(function(){s.classList.add('cs-done')},1800)}})},{threshold:.4,rootMargin:'0px 0px -12% 0px'});
document.querySelectorAll('.slot[data-s=chisiamo] section.chs').forEach(function(s){prep(s);io.observe(s)});})();'''

# Verdi rimasti nei componenti (modalità Verdone e schermi dei moduli) -> grafite neutra
GREENS={'#0E1A12':'#0D0E0F','#0e1a12':'#0D0E0F','#18301F':'#1A1B1D','#22402B':'#2B2C2F','#17291D':'#161718','#1C3323':'#1B1C1E','#213C29':'#202124','#13241A':'#121314','#12231A':'#121314','#1B3123':'#1B1C1E','#16301F':'#151617','#24382A':'#252629','#18221C':'#151617','#1E4A26':'#232427','#0F1F14':'#0F1011','#2F4D37':'#3A3B3E','#27492F':'#1C1D1F','#A3B5A6':'#A6A8A5','#93A396':'#979996','#7E9C85':'#888A87','rgb(14, 26, 18)':'#0D0E0F','rgb(24, 48, 31)':'#1A1B1D','rgb(34, 64, 43)':'#2B2C2F','rgb(39, 73, 47)':'#1C1D1F','rgb(47, 77, 55)':'#3A3B3E'}
def degreen(h):
    for a,b in GREENS.items():h=h.replace(a,b)
    return h
