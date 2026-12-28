import os,json
D=os.path.dirname(os.path.abspath(__file__))
_b=open(os.path.join(D,'build.py')).read()
exec(_b[:_b.index('V=[')])
NAV=f'<header class="nv"><div class="w nvi"><span class="brand"><svg viewBox="0 0 260 35" aria-label="Dmood">{LP}</svg></span><nav class="glass" aria-label="Principale"><a href="#">Il modello</a><a href="#">Piattaforma</a><a href="#">Clienti</a><a class="btn" href="#">{CTA}</a></nav></div></header>'
PLUS='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 5h2v14h-2z"/><path d="M5 11h14v2H5z"/></svg>'
def det(x): return f'<button class="more" type="button" aria-expanded="false" aria-label="Apri il dettaglio">{PLUS}</button><div class="dt"><div><p class="txt s">{x}</p></div></div>'
def S(bg,inner,c=''): return f'<section class="sec {bg} {c}"><div class="w">{inner}</div></section>'
def HD(l,t,x): return f'<div class="g hd"><p class="lab c-12 rv">{l}</p><h2 class="c-7 rv">{t}</h2><div class="c-side rv"><p class="txt">{x}</p></div></div>'
NUMS=[('+25%','di risultati di business per le aziende AI First entro il 2028.','Gartner, 2025'),('60%',"del tempo di lavoro va nel coordinamento: è lo spazio in cui interviene l'AI.",'Asana, Anatomy of Work Index')]

HERO=f'''<section class="hero">{NAV}<div class="bl b1"></div><div class="bl b2"></div><div class="grain"></div>
<div class="w g hero-in">{T("c-12")}<p class="lead c-6 fi">{HERO_TX}</p><div class="acts c-r fi">{BTN}</div></div></section>'''

def modello():
    lv=''.join(f'<div class="c-6 lvl rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{x}</p></div>' for l,t,x,k in (M_MI,M_MA))
    nums=''.join(f'<div class="c-4 rv"><p class="num">{n}</p><p class="txt s">{t}</p><p class="src">Fonte: {f}</p></div>' for n,t,f in NUMS)
    return S('d1',HD(M_LAB,M_TIT,M_TX)+f'<p class="lab blk rv">{M_BLAB}</p><div class="g">{lv}</div><div class="g nums blk"><div class="c-4 rv"><p class="lab">I numeri</p><p class="nin">Un\'azienda AI First può ottenere grandi risultati.</p></div>{nums}</div>')

def intelligence():
    rows=''.join(f'<div class="row g rv"><div class="c-4 rnm">{ico(k)}<h3>{n}</h3></div><div class="c-7 c-off3"><p class="td">{h}</p>{det(x)}</div></div>' for n,h,x,k in I_IT)
    return S('d2',HD(I_LAB,I_TIT,I_TX)+f'<div class="rows blk">{rows}</div>')

def perche():
    bands=f'<div class="bands rv"><div class="bd bd1">{logos()}</div><div class="bd bd2"><svg viewBox="0 0 260 35" aria-hidden="true">{LP}</svg><b>Intelligence</b></div><div class="bd bd3">Sistemi aziendali</div></div>'
    cols=''.join(f'<div class="c-4 rv"><span class="no">0{i+1}</span><h3>{h}</h3><p class="txt s">{x}</p></div>' for i,(h,x,k) in enumerate(P_IT))
    return S('d1',HD(P_LAB,P_TIT,P_TX)+f'<div class="blk">{bands}</div><div class="g p3 blk">{cols}</div>')

def adozione():
    rows=''.join(f'<div class="arow g rv"><p class="an c-1">0{i+1}</p><p class="anm c-4">{n}</p><div class="c-6 c-off4"><h3>{h}</h3><p class="txt s">{x}</p></div></div>' for i,(n,h,x,k) in enumerate(A_IT))
    return S('d2',HD(A_LAB,A_TIT,A_TX)+f'<div class="arows blk">{rows}</div><p class="anote rv">{A_NOTE}</p>')

def operativo():
    t=''.join(f'<div class="orow rv">{ico(k)}<div><h3>{h}</h3><p class="txt s">{x}</p></div></div>' for h,x,k in O_IT)
    return S('d1',f'<div class="g spl"><div class="c-6 stick"><p class="lab rv">{O_LAB}</p><h2 class="rv">{O_TIT}</h2><p class="txt rv">{O_TX}</p></div><div class="c-5 c-off2 orows">{t}</div></div>')

def clienti():
    n=''.join('<span>Logo cliente</span>' for _ in range(8))
    cs=''.join(f'<div class="c-6 case rv"><p class="lab">Case study · {s}</p><h3>Titolo del progetto</h3><p class="txt s">Settore, attività coinvolte e risultato.</p></div>' for s in ('operativo','in corso'))
    return f'<section class="sec d2">'+f'<div class="w">{HD(C_LAB,C_TIT,C_TX)}</div><div class="mq blk"><div class="mqi">{n}{n}</div></div><div class="w"><div class="g cs">{cs}</div><span class="phn">Segnaposto: loghi autorizzati e case study da inserire</span></div></section>'

def chiusura():
    return f'<section class="sec cls2"><div class="bl b1"></div><div class="grain"></div><div class="w g"><p class="lab c-12 rv">Il primo passo</p><h2 class="c-8 rv">{F_TIT}</h2><div class="c-4 c-endb rv"><p class="txt">{F_TX}</p>{BTN}</div></div></section>'

FOOTD=FOOT
CSS=r"""
:root{--bg:#121314;--d1:#121314;--d2:#18191B;--hero:#0B0C0D;--ink:#F1F1EF;--mute:#9A9C99;--lime:#8EFF01;--line:rgba(241,241,239,.12);--card:#1C1E20;--icon:#26292C;
--sec:clamp(96px,11vw,168px);--blk:clamp(56px,6.5vw,96px);--el:24px;--side:clamp(20px,5.5vw,80px);--gut:20px;--r:24px;--pad:clamp(28px,3vw,44px);
--t-d:clamp(50px,7vw,112px);--t-2:clamp(40px,5vw,76px);--t-3:clamp(26px,2.6vw,38px);--t-b:clamp(17px,1.35vw,22px);--dur:1.6s;--ease:cubic-bezier(.2,.8,.2,1)}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:400 var(--t-b)/1.5 "Hanken Grotesk",system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
em{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;letter-spacing:-.02em}a{color:inherit;text-decoration:none}
.w{max-width:1440px;margin:0 auto;padding:0 var(--side)}
.g{display:grid;grid-template-columns:repeat(12,1fr);column-gap:var(--gut)}
.c-1{grid-column:span 1}.c-4{grid-column:span 4}.c-5{grid-column:span 5}.c-6{grid-column:span 6}.c-7{grid-column:1/span 7}.c-8{grid-column:1/span 8}.c-12{grid-column:1/-1}
.c-side{grid-column:9/span 4;align-self:end}.c-r{grid-column:9/span 4;justify-self:end;align-self:end}.c-off2{grid-column:7/span 6}.c-off3{grid-column:6/span 7}.c-off4{grid-column:7/span 6}.c-endb{grid-column:9/span 4;align-self:end}
h1,h2,h3{margin:0;font-weight:600;letter-spacing:-.065em;line-height:1}h1{font-size:var(--t-d)}h2{font-size:var(--t-2)}h3{font-size:var(--t-3);letter-spacing:-.05em;line-height:1.08}
.lab{margin:0 0 16px;font-size:clamp(14px,1.05vw,16px);font-weight:600;letter-spacing:.01em;color:var(--mute)}
.txt{margin:0;color:var(--mute);max-width:32em}.txt.s{font-size:clamp(17px,1.3vw,20px);margin-top:12px}
.lime{color:var(--lime)}
.btn{display:inline-flex;align-items:center;gap:10px;background:var(--lime);color:#0B0C0D;font-weight:600;font-size:clamp(17px,1.2vw,19px);padding:16px 26px;border-radius:99px;white-space:nowrap}
.sec{padding:var(--sec) 0;position:relative}.d1{background:var(--d1)}.d2{background:var(--d2)}.blk{margin-top:var(--blk)}
.nv{position:absolute;top:0;left:0;right:0;z-index:20;padding:22px 0}.nvi{display:flex;justify-content:space-between;align-items:center}
.brand svg{height:20px;width:149px;display:block;color:var(--ink)}
.glass{display:flex;gap:28px;align-items:center;padding:8px 8px 8px 24px;border-radius:99px;background:rgba(18,19,20,.4);backdrop-filter:blur(16px) saturate(1.6);-webkit-backdrop-filter:blur(16px) saturate(1.6);border:1px solid rgba(255,255,255,.12);font-size:clamp(15px,1.05vw,17px);font-weight:500}.glass .btn{padding:11px 18px;font-size:clamp(15px,1.05vw,17px)}
.hero{position:relative;min-height:100svh;display:flex;align-items:flex-end;padding:160px 0 var(--blk);overflow:hidden;background:var(--hero)}
.hero-in{position:relative;z-index:2;width:100%;row-gap:var(--blk)}.hero h1{max-width:12em}h1 em{white-space:nowrap}.lead{margin:0;color:var(--mute);max-width:30em}.acts{display:flex;gap:28px;align-items:center}
.bl{position:absolute;border-radius:50%;filter:blur(120px);pointer-events:none}
.b1{width:46vw;height:46vw;background:#2C4A2E;opacity:.45;right:-12vw;bottom:-18vw;animation:m1 18s ease-in-out infinite}
.b2{width:34vw;height:34vw;background:#3A3F42;opacity:.4;left:-10vw;top:-8vw;animation:m2 22s ease-in-out infinite}
@keyframes m1{50%{transform:translate(-8vw,-4vw)}}@keyframes m2{50%{transform:translate(7vw,-5vw)}}
.grain{position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:1}
.grain::after{content:"";position:absolute;inset:-50%;opacity:.12;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");animation:gn 1.2s steps(4) infinite}
@keyframes gn{25%{transform:translate(-3%,2%)}50%{transform:translate(2%,-3%)}75%{transform:translate(-1%,-2%)}}
.ln{display:block;overflow:hidden;padding-bottom:.06em}.ln>span{display:block;transform:translateY(110%);animation:ri var(--dur) var(--ease) forwards;animation-delay:calc(.2s + var(--i)*.14s)}@keyframes ri{to{transform:none}}
.fi{opacity:0;animation:fi var(--dur) var(--ease) .9s forwards}@keyframes fi{to{opacity:1}}
.hd{row-gap:0}.hd h2{max-width:12em}
.ic{display:grid;place-items:center;width:48px;height:48px;border-radius:14px;background:var(--icon);color:var(--ink);margin-bottom:28px;flex:none}.ic svg{width:24px;height:24px}
/* modello: colonne aperte */
.lvl{border-top:1px solid var(--line);padding-top:36px}
.lvl h3{margin-bottom:4px}
.nums{border-top:1px solid var(--line);padding-top:40px;align-items:start}
.nin{font-size:clamp(22px,2vw,30px);font-weight:600;letter-spacing:-.03em;line-height:1.15;margin:0;max-width:12em}
.num{margin:0;font-size:clamp(64px,7.4vw,120px);font-weight:600;letter-spacing:-.075em;line-height:.9}.src{margin:12px 0 0;font-size:clamp(12px,.85vw,14px);color:var(--mute);opacity:.7}
/* intelligence: righe */
.rows .row{border-top:1px solid var(--line);padding:40px 0;align-items:start}.rows .row:last-child{border-bottom:1px solid var(--line)}
.rnm{display:flex;align-items:center;gap:20px}.rnm .ic{margin:0}
.td{margin:6px 0 0;font-size:clamp(20px,1.7vw,26px);line-height:1.3;letter-spacing:-.01em}
.more{all:unset;cursor:pointer;margin-top:18px;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;border:1px solid rgba(241,241,239,.35);transition:transform .5s var(--ease),border-color .3s}
.more svg{width:14px;height:14px;fill:currentColor}.more:hover{border-color:var(--ink)}.open>.more{transform:rotate(45deg)}.more:focus-visible{outline:2px solid var(--lime);outline-offset:2px}
.dt{display:grid;grid-template-rows:0fr;transition:grid-template-rows .7s var(--ease)}.dt>div{overflow:hidden}.open>.dt{grid-template-rows:1fr}
/* perché */
.pv3{display:flex;gap:40px;align-items:center;flex-wrap:wrap;justify-content:center}.pv3 span{display:inline-flex;align-items:center;gap:10px;font-weight:600;font-size:18px;color:var(--mute)}.pv3 svg{width:24px;height:24px}
.bands{display:flex;flex-direction:column;gap:10px}
.bd{border-radius:var(--r);padding:22px var(--pad);display:flex;align-items:center;justify-content:center;gap:14px;min-height:84px}
.bd1{border:1px dashed rgba(241,241,239,.2)}.bd2{background:var(--card);min-height:128px;box-shadow:inset 0 0 0 1px rgba(241,241,239,.14)}.bd2 svg{height:22px;width:164px;color:var(--ink)}.bd2 b{font-size:22px;font-weight:600;letter-spacing:-.03em}
.bd3{border:1px solid var(--line);font-weight:600;font-size:18px;color:var(--mute)}
.p3{row-gap:48px}.p3>div{border-top:1px solid var(--line);padding-top:28px}.no{display:block;font-size:15px;font-weight:600;color:var(--mute);margin-bottom:40px}
/* adozione */
.arows .arow{border-top:1px solid var(--line);padding:44px 0;align-items:baseline}.arows .arow:last-child{border-bottom:1px solid var(--line)}
.an{margin:0;font-size:15px;font-weight:600;color:var(--mute)}.anm{margin:0;font-size:var(--t-2);font-weight:600;letter-spacing:-.065em;line-height:1}
.anote{margin:32px 0 0;display:inline-block;font-size:clamp(15px,1.05vw,17px);font-weight:600;padding:10px 18px;border-radius:99px;background:rgba(241,241,239,.08)}
/* operativo */
.spl{align-items:start}.stick{position:sticky;top:90px}.stick h2{margin-bottom:24px}
.orows{display:flex;flex-direction:column}.orow{display:grid;grid-template-columns:auto 1fr;gap:24px;border-top:1px solid var(--line);padding:32px 0}.orow .ic{margin:0}.orow:last-child{border-bottom:1px solid var(--line)}
/* clienti */
.mq{overflow:hidden;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:34px 0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent);mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent)}
.mqi{display:flex;gap:80px;width:max-content;animation:mq 40s linear infinite}.mqi span{font-size:clamp(26px,2.6vw,40px);font-weight:600;letter-spacing:-.04em;color:var(--mute);opacity:.6;white-space:nowrap}@keyframes mq{to{transform:translateX(-50%)}}
.cs{margin-top:var(--gut);row-gap:var(--gut)}.case{border:1px dashed rgba(241,241,239,.2);border-radius:var(--r);padding:var(--pad);min-height:260px;display:flex;flex-direction:column;justify-content:flex-end}
.phn{display:block;margin-top:24px;font-size:13px;color:var(--mute);opacity:.7}
/* chiusura */
.cls2{overflow:hidden;background:var(--hero);border-radius:0 0 36px 36px;z-index:1}.cls2 .w{position:relative;z-index:2;row-gap:40px}.cls2 h2{font-size:clamp(44px,6vw,96px)}.cls2 .txt{margin-bottom:32px}
.rv{opacity:0;transform:translateY(48px);transition:opacity var(--dur) var(--ease),transform var(--dur) var(--ease);transition-delay:calc(var(--i,0)*.12s)}.rv.in{opacity:1;transform:none}
main{position:relative;z-index:1;background:var(--bg)}
.foot{padding:var(--sec) 0 64px;position:sticky;bottom:0;z-index:0;background:var(--bg)}
.foot .brand{display:inline-flex;flex-direction:column;gap:6px}.foot .brand small{font-size:11px;font-weight:600;color:var(--mute)}
.fgrid{font-size:17px;color:var(--mute);row-gap:32px}.fgrid b{display:block;color:var(--ink);font-weight:600;margin-bottom:8px;font-size:15px}
.fgrid>div:first-child{grid-column:1/span 5}.fgrid>div{grid-column:span 2}.fgrid>div:nth-child(3){grid-column:span 3}
.legal{display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;margin-top:var(--blk);padding-top:24px;border-top:1px solid var(--line);font-size:14px;color:#6A6C69}
@media(min-width:1600px){.w{max-width:1760px}.ic{width:56px;height:56px;border-radius:16px}.ic svg{width:28px;height:28px}.brand svg{height:24px;width:179px}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.ln>span{transform:none}.fi,.rv{opacity:1;transform:none}}
@media(max-width:860px){.g{grid-template-columns:1fr}.g>*{grid-column:1/-1!important}.glass a:not(.btn){display:none}.glass{padding:6px}.glass .btn{padding:10px 14px;font-size:14px}.brand svg{width:110px;height:15px}
 .hero-in{row-gap:32px}.hd .c-side{margin-top:var(--el)}.lvl+.lvl{margin-top:40px}.nums{row-gap:36px}.rows .row,.arows .arow{row-gap:14px}.anm{font-size:40px}.stick{position:static}.orows{margin-top:40px}.p3{row-gap:40px}.cls2 .w>div{margin-top:24px}}
"""
JS=r"""{const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
document.querySelectorAll('.rv').forEach(r=>{const sib=[...r.parentElement.children].filter(x=>x.classList.contains('rv'));r.style.setProperty('--i',Math.min(sib.indexOf(r),4));motion?io.observe(r):r.classList.add('in')});
document.addEventListener('click',e=>{const b=e.target.closest('.more');if(!b)return;const o=b.parentElement.classList.toggle('open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Chiudi il dettaglio':'Apri il dettaglio')});}"""
body=HERO+modello()+intelligence()+perche()+adozione()+operativo()+clienti()+chiusura()
html=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · Home scura</title>
<meta name="claude:search" content="Homepage Dmood in versione scura grafite e lime, con meno card, per continuare a iterare.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<main>{body}</main>
{FOOTD}
<script>{JS}</script></body></html>'''
os.makedirs('/home/user/dark',exist_ok=True)
open('/home/user/dark/index.html','w').write(html)
print(len(html))
