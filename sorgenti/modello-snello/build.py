# «Cos'è l'AI First?» più snella (Fabio, 2026-12-14 21:13): 5 alternative senza box, testi più corti,
# stesse informazioni (definizione, micro, macro, due numeri con fonte). Usato da sito-finale/assemble.py.
T="Il modello che estende i benefici dell'AI all'intera organizzazione."
INTRO="L'intelligenza artificiale entra nel lavoro quotidiano e nei processi. Il suo valore supera la produttività individuale e migliora il funzionamento dell'intera organizzazione."
B=[("Micro-processi","Amplifica le capacità delle persone.","L'AI affianca le persone e ne valorizza le competenze: attività più rapide, precise e di qualità."),
   ("Macro-processi","Connette il lavoro dei dipartimenti.","L'AI presidia il raccordo tra dipartimenti: fa circolare le informazioni, anticipa le criticità e riduce i colli di bottiglia.")]
N=[("+25%","di risultati di business per le aziende AI First entro il 2028","Gartner, 2025"),
   ("60%","del tempo di lavoro va nel coordinamento, lo spazio in cui interviene l'AI","Asana, Anatomy of Work Index")]
def hd(intro=True):
    return f'<div class="g hd"><p class="lab c-12 rv">Cos\'è l\'AI First?</p><h2 class="c-7 rv">{T}</h2>'+(f'<div class="c-side rv"><p class="txt">{INTRO}</p></div>' if intro else '')+'</div>'
def sec(n,inner): return f'<section class="sec mp mpl mw1 mx mx{n}"><div class="w">{inner}</div></section>'
def v1():
    cols=''.join(f'<div class="mx-c rv"><p class="mx-l">{l}</p><h3>{t}</h3><p class="mx-d">{d}</p></div>' for l,t,d in B)
    cols+=''.join(f'<div class="mx-c rv"><p class="mx-n">{n}</p><p class="mx-d">{d}.</p><p class="mx-s">{s}</p></div>' for n,d,s in N)
    return sec(1,hd()+f'<div class="mx-row">{cols}</div>')
def v2():
    li=''.join(f'<li class="rv"><span class="mx-i">0{i+1}</span><div><p class="mx-l">{l}</p><h3>{t}</h3><p class="mx-d">{d}</p></div></li>' for i,(l,t,d) in enumerate(B))
    nm=''.join(f'<p class="mx-in"><b>{n}</b><span>{d} · {s}</span></p>' for n,d,s in N)
    return sec(2,f'<div class="mx-sp"><div class="mx-sl"><p class="lab rv">Cos\'è l\'AI First?</p><h2 class="rv">{T}</h2><p class="txt rv">{INTRO}</p></div><div class="mx-sr"><ol class="mx-ol">{li}</ol><div class="mx-ins rv">{nm}</div></div></div>')
def v3():
    st=f'<p class="mx-st rv"><span>{B[0][1][:-1]}</span> e <span>{B[1][1][0].lower()+B[1][1][1:]}</span></p>'
    two=''.join(f'<div class="mx-c rv"><p class="mx-l">{l}</p><p class="mx-d">{d}</p></div>' for l,t,d in B)
    nums=''.join(f'<div class="mx-c rv"><p class="mx-n">{n}</p><p class="mx-d">{d}.</p><p class="mx-s">{s}</p></div>' for n,d,s in N)
    return sec(3,hd(False)+st+f'<div class="mx-row mx-r2">{two}</div><div class="mx-row mx-r2 mx-nums">{nums}</div>')
def v4():
    rows=''.join(f'<div class="mx-tr rv"><p class="mx-l">{l}</p><h3>{t}</h3><p class="mx-d">{d}</p></div>' for l,t,d in B)
    rows+=f'<div class="mx-tr mx-tn rv"><p class="mx-l">I numeri</p>'+''.join(f'<div><p class="mx-n">{n}</p><p class="mx-d">{d}.</p><p class="mx-s">{s}</p></div>' for n,d,s in N)+'</div>'
    return sec(4,hd()+f'<div class="mx-tab">{rows}</div>')
def v5():
    acc=''.join(f'<div class="mx-ac rv"><button type="button" class="mx-ab" aria-expanded="false"><span class="mx-l">{l}</span><b>{t}</b><i></i></button><div class="mx-ad"><p class="mx-d">{d}</p></div></div>' for l,t,d in B)
    nm=''.join(f'<p class="mx-in"><b>{n}</b><span>{d} · {s}</span></p>' for n,d,s in N)
    return sec(5,hd()+f'<div class="mx-acc">{acc}</div><div class="mx-ins mx-ins2 rv">{nm}</div>')
ALTS=[("Una riga",v1()),("Elenco numerato",v2()),("Una frase",v3()),("Tabella",v4()),("Apri per leggere",v5())]
CSS="""
/* «Cos'è l'AI First?» snella */
.mx{--mxl:var(--line,rgba(18,19,20,.14))}
.mx .lab{color:var(--ml,#8A8C88)!important}
.mx h3{margin:0 0 10px;font-size:clamp(22px,1.75vw,28px);font-weight:600;letter-spacing:-.03em;line-height:1.15}
.mx .mx-l{margin:0 0 12px;font-size:13px;font-weight:600;color:var(--ml,#7A7C76)}
.mx .mx-d{margin:0;font-size:clamp(15px,1.05vw,17px);line-height:1.5;color:var(--mute)}
.mx .mx-s{margin:10px 0 0;font-size:12px;color:var(--ml,#7A7C76)}
.mx .mx-n{margin:0 0 10px;font-size:clamp(48px,4.6vw,76px);font-weight:600;letter-spacing:-.06em;line-height:.9}
.mx-row{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(20px,2.4vw,40px);margin-top:var(--blk)}
.mx-row .mx-c{border-top:1px solid var(--mxl);padding-top:22px}
.mx-r2{grid-template-columns:repeat(2,1fr)}
.mx-nums{margin-top:clamp(32px,4vw,56px)}
.mx-sp{display:grid;grid-template-columns:5fr 6fr;gap:clamp(32px,6vw,120px);align-items:start}
.mx-sl{position:sticky;top:120px}.mx-sl h2{margin:0 0 24px}
.mx-ol{list-style:none;margin:0;padding:0}
.mx-ol li{display:grid;grid-template-columns:56px 1fr;padding:28px 0;border-top:1px solid var(--mxl)}
.mx-ol li:last-child{border-bottom:1px solid var(--mxl)}
.mx-i{font-size:14px;font-weight:600;color:var(--ml,#7A7C76);font-variant-numeric:tabular-nums;padding-top:2px}
.mx-ins{display:grid;gap:14px;margin-top:36px}
.mx-in{display:grid;grid-template-columns:auto 1fr;gap:18px;align-items:baseline;margin:0}
.mx-in b{font-size:clamp(34px,3vw,48px);font-weight:600;letter-spacing:-.05em;line-height:1;min-width:2.6em}
.mx-in span{font-size:14px;line-height:1.45;color:var(--mute)}
.mx-ins2{grid-template-columns:1fr 1fr;gap:clamp(20px,3vw,48px);margin-top:clamp(36px,4vw,56px)}
.mx-st{margin:var(--blk) 0 0;max-width:20em;font-size:clamp(30px,3.2vw,52px);font-weight:500;letter-spacing:-.04em;line-height:1.1;color:var(--mute)}
.mx-st span{color:var(--ink)}
.mx3 .mx-row:not(.mx-nums){margin-top:clamp(32px,4vw,56px)}
.mx-tab{margin-top:var(--blk);border-bottom:1px solid var(--mxl)}
.mx-tr{display:grid;grid-template-columns:2fr 4fr 6fr;gap:clamp(16px,3vw,48px);padding:28px 0;border-top:1px solid var(--mxl);align-items:baseline}
.mx-tr h3{margin:0}
.mx-tn{grid-template-columns:2fr 5fr 5fr;align-items:start}
.mx-acc{margin-top:var(--blk);border-bottom:1px solid var(--mxl)}
.mx-ac{border-top:1px solid var(--mxl)}
.mx-ab{all:unset;box-sizing:border-box;width:100%;display:grid;grid-template-columns:200px 1fr 44px;align-items:center;gap:24px;padding:26px 0;cursor:pointer}
.mx-ab .mx-l{margin:0}
.mx-ab b{font-size:clamp(24px,2.3vw,36px);font-weight:600;letter-spacing:-.035em;line-height:1.1}
.mx-ab i{width:44px;height:44px;border-radius:50%;border:1px solid var(--mxl);position:relative}
.mx-ab i::before,.mx-ab i::after{content:"";position:absolute;left:50%;top:50%;width:14px;height:1.5px;background:currentColor;transform:translate(-50%,-50%);transition:transform .4s cubic-bezier(.2,.7,.2,1)}
.mx-ab i::after{transform:translate(-50%,-50%) rotate(90deg)}
.mx-ac.op .mx-ab i::after{transform:translate(-50%,-50%) rotate(0)}
.mx-ad{display:grid;grid-template-rows:0fr;transition:grid-template-rows .5s cubic-bezier(.2,.7,.2,1)}
.mx-ad>p{overflow:hidden;padding-left:224px;max-width:calc(224px + 38em)}
.mx-ac.op .mx-ad{grid-template-rows:1fr}.mx-ac.op .mx-ad>p{padding-bottom:28px}
@media(max-width:860px){
 .mx-row{grid-template-columns:1fr 1fr;gap:28px 20px}
 .mx1 .mx-row .mx-c:nth-child(-n+2){grid-column:1/-1}
 .mx-sp{grid-template-columns:1fr;gap:32px}.mx-sl{position:static}
 .mx-ol li{grid-template-columns:40px 1fr;padding:24px 0}
 .mx-tr,.mx-tn{grid-template-columns:1fr;gap:8px}.mx-tn{gap:22px}
 .mx-ab{grid-template-columns:1fr 40px;gap:6px 16px}.mx-ab .mx-l{grid-column:1/-1}.mx-ab i{width:40px;height:40px;grid-row:2;grid-column:2}
 .mx-ad>p{padding-left:0}
 .mx-ins2{grid-template-columns:1fr}
 .mx-r2{grid-template-columns:1fr}
}
"""
JS="""document.addEventListener('click',e=>{const b=e.target.closest('.mx-ab');if(!b)return;const o=b.parentElement.classList.toggle('op');b.setAttribute('aria-expanded',o)});"""
