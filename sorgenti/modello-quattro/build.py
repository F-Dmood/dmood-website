# «Cos'è l'AI First?» più corta (Fabio, 2026-12-15 10:07), partendo dall'attuale: senza numeri, numeri minimali,
# numeri su verde chiaro, layout diverso con le stesse informazioni. make(sec) riceve la <section> dell'attuale.
import re
def _blk(h,start):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[start:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0: return start+t.end()
def make(sec):
    i=sec.index('<div class="nb sgb2 rv">');j=_blk(sec,i);nb=sec[i:j]
    nums=re.findall(r'<p class="num">(.*?)</p><p class="txt s">(.*?)</p><p class="src">(.*?)</p>',nb)
    a=sec[:i]+sec[j:]
    small='<div class="mq-nm rv">'+''.join(f'<p><b>{n}</b><span>{t} <i>{s.replace("Fonte: ","")}</i></span></p>' for n,t,s in nums)+'</div>'
    b=sec[:i]+small+sec[j:]
    c=sec.replace('class="sec mp mpl mw1"','class="sec mp mpl mw1 mq-g"',1)
    # d: pannello unico (micro | macro) con i numeri in fondo al pannello
    g=sec.index('<div class="g2">');ge=_blk(sec,g);cards=re.findall(r'<div class="lv [a-z]+ rv">(.*?)</div>(?=<div class="lv|</div>$)',sec[g+len('<div class="g2">'):ge])
    halves=''.join(f'<div class="mq-h">{x}</div>' for x in cards)
    foot='<div class="mq-f">'+''.join(f'<p><b>{n}</b><span>{t} <i>{s.replace("Fonte: ","")}</i></span></p>' for n,t,s in nums)+'</div>'
    d0=sec[:g]+f'<div class="mq-p rv"><div class="mq-hs">{halves}</div>{foot}</div>'+sec[j:]
    d0=d0.replace('<p class="lab blk rv ">I benefici</p>','<p class="lab blk rv ">I benefici e i numeri</p>')
    return [('Senza numeri',a),('Numeri minimali',b),('Numeri su verde chiaro',c),('Pannello unico',d0)],len(cards)
CSS='''
/* «Cos'è l'AI First?» quattro versioni */
.mq-nm{display:grid;grid-template-columns:1fr 1fr;gap:clamp(20px,3vw,48px);margin-top:clamp(28px,3vw,40px);padding-top:22px;border-top:1px solid rgba(18,19,20,.12)}
.mq-nm p,.mq-f p{margin:0;display:flex;gap:14px;align-items:baseline}
.mq-nm b,.mq-f b{font-size:clamp(24px,2vw,30px);font-weight:600;letter-spacing:-.04em;color:#121314;flex:none;min-width:2.6em}
.mq-nm span,.mq-f span{font-size:15px;line-height:1.45;color:var(--mute,#5E605D)}
.mq-nm i,.mq-f i{font-style:normal;display:block;font-size:12px;opacity:.7;margin-top:4px}
html body [data-s=modello] .mp.mpl.mq-g .nb.sgb2.rv{background:#E3ECDA!important;border-color:transparent!important;box-shadow:none!important}
html body section.mq-g .nb .ni .num{color:#2F6B1F!important}
html body section.mq-g .nb .lab{color:#5E7F55!important}
html body section.mq-g .nb .ni{border-color:rgba(47,107,31,.2)!important}
.mq-p{border:1px solid rgba(18,19,20,.12);border-radius:24px;overflow:hidden}
.mq-hs{display:grid;grid-template-columns:1fr 1fr}
.mq-h{padding:clamp(24px,3vw,44px)}.mq-h+.mq-h{border-left:1px solid rgba(18,19,20,.12)}
.mq-h h3{margin:0 0 12px}
.mq-f{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid rgba(18,19,20,.12)}
.mq-f p{padding:28px clamp(24px,3vw,44px) 32px;flex-direction:column;align-items:flex-start;gap:10px}
.mq-f b{font-size:clamp(48px,4.6vw,76px)!important;line-height:1;letter-spacing:-.05em!important;font-variant-numeric:tabular-nums}
.mq-f span{font-size:16px}.mq-f p+p{border-left:1px solid rgba(18,19,20,.12)}
html.dkt .mq-nm,html.dkt .mq-p,html.dkt .mq-p *{border-color:rgba(238,242,234,.14)!important}
html.dkt .mq-nm b,html.dkt .mq-f b{color:#EEF2EA}
@media(max-width:860px){.mq-nm,.mq-hs,.mq-f{grid-template-columns:1fr}.mq-h+.mq-h,.mq-f p+p{border-left:0;border-top:1px solid rgba(18,19,20,.12)}.mq-nm{gap:18px}}
'''
JS='''(function(){var mo=!matchMedia('(prefers-reduced-motion: reduce)').matches;
function run(b){var t=b.dataset.t||(b.dataset.t=b.textContent),m=t.match(/^([^\\d]*)(\\d+)(.*)$/);if(!m)return;var to=+m[2],t0=performance.now();if(!mo){b.textContent=t;return}
 (function f(x){var p=Math.min(1,(x-t0)/1600);p=1-Math.pow(1-p,3);b.textContent=m[1]+Math.round(to*p)+m[3];if(p<1)requestAnimationFrame(f)})(t0)}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&!e.target._d){e.target._d=1;run(e.target)}else if(!e.isIntersecting&&e.boundingClientRect.top>0){e.target._d=0}})},{threshold:.6});
document.querySelectorAll('.mq-f b').forEach(function(b){b.dataset.t=b.textContent;io.observe(b)});})();
'''
