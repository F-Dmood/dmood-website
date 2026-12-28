# Quattro stili minimali applicati alla Home scura (copy e information design invariati).
# Base: ../home-scura/index.html. Ogni stile è un <style> che si attiva dal selettore in basso.
import os,re
D=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(D,'..','home-scura','index.html')).read()

FONTS='<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600&family=Inter+Tight:wght@300;400;500&family=Geist+Mono:wght@400&family=Poppins:wght@400;500&family=Instrument+Sans:wght@400;500;600&family=Fragment+Mono&display=swap" rel="stylesheet">'
s=re.sub(r'<link href="https://fonts.googleapis.com/css2[^>]*>',FONTS,s)

COMMON=r'''
.sec,.hero,.foot{color:var(--ink)}
.hl{color:inherit}
.sw{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:99;display:flex;align-items:center;gap:4px;padding:6px;border-radius:14px;background:rgba(20,20,20,.86);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);box-shadow:0 10px 30px rgba(0,0,0,.25);font:500 14px/1 "Hanken Grotesk",system-ui,sans-serif;color:#fff;max-width:calc(100vw - 24px);overflow-x:auto}
.sw button{all:unset;cursor:pointer;padding:11px 14px;border-radius:9px;white-space:nowrap;color:rgba(255,255,255,.72)}
.sw button b{font-weight:700;margin-right:6px;color:#fff}
.sw button:hover{background:rgba(255,255,255,.08)}
.sw button.on{background:#fff;color:#111}.sw button.on b{color:#111}
.sw button:focus-visible{outline:2px solid #8EFF01;outline-offset:1px}
.sw small{padding:0 12px 0 10px;color:rgba(255,255,255,.55);white-space:nowrap;font-size:13px}
@media(max-width:700px){.sw small{display:none}.sw button{padding:10px}}
'''

# Stili ricavati dai siti veri (aperti in headless il 2026-12-14): font, colori e trattamenti misurati.
# ---------- A · Consulenza (Accenture: Graphik 500 -> Inter; tutto nero; card rettangolari a filetto o piene; etichette maiuscole; blocchi di colore pieno)
A=r"""
:root{--bg:#000;--ink:#fff;--mute:#A2A2A0;--line:rgba(255,255,255,.22);--lime:#8EFF01;--r:0px;--hero:#000;--card:#F1F1EF}
body{font-family:Inter,Arial,sans-serif;font-weight:400}
h1,h2,h3,.anm,.num,.nin{font-family:Inter,Arial,sans-serif;font-weight:500;letter-spacing:-.03em}
h1{font-weight:600;line-height:1.08;letter-spacing:-.035em}.hero h1{max-width:none}h2{line-height:1.12}h3{letter-spacing:-.02em;line-height:1.2}
em{font-family:inherit;font-style:normal;font-weight:inherit;letter-spacing:inherit}
.d1,.d2,.hero,main,.foot,.cls2{background:#000}
.bl,.grain{display:none}
.lab{text-transform:uppercase;font-size:13px;font-weight:600;letter-spacing:.03em;color:var(--ink)}
.btn{border-radius:0;background:var(--lime);color:#000;font-weight:500;padding:16px 24px}
.glass{background:transparent;border:0;border-radius:0;backdrop-filter:none;-webkit-backdrop-filter:none;padding:0;font-weight:400;font-size:15px}
.glass .btn{padding:10px 16px}
.ic{border-radius:0;background:transparent;color:var(--lime);width:auto;height:auto;justify-content:start}
.lvl{border:1px solid rgba(255,255,255,.6);padding:24px;min-height:380px;display:flex;flex-direction:column}
.lvl .ic{margin-bottom:auto;padding-bottom:40px}
.nums{border:0;padding:0;column-gap:var(--gut)}
.nums>div:not(:first-child){background:var(--lime);color:#000;padding:24px;min-height:300px;display:flex;flex-direction:column;justify-content:flex-end}
.nums>div:not(:first-child) .txt,.nums>div:not(:first-child) .src{color:#000;opacity:1}
.rows .row{border-color:rgba(255,255,255,.22)}
.more{border-radius:0;border:0;width:auto;height:auto;color:var(--ink)}
.more::before{content:"Esplora";font-size:14px;font-weight:500;margin-right:8px}
.more svg{width:11px;height:11px}
.dt .txt{max-width:30em}
.bd{border-radius:0}.bd1{border:1px solid rgba(255,255,255,.6)}.bd2{background:#F1F1EF;color:#000;box-shadow:none}.bd2 svg{color:#000}.bd3{border:1px solid rgba(255,255,255,.22)}
.p3>div{background:#F1F1EF;color:#000;border:0;padding:24px;min-height:360px;--mute:#4A4A48}
.p3 .no{color:#000;text-transform:uppercase;font-size:13px;letter-spacing:.03em}
.anm{font-weight:500}.an{font-size:13px}
.anote{border-radius:0;background:transparent;border:1px solid rgba(255,255,255,.6);padding:12px 16px;font-weight:500}
.orow .ic{color:var(--lime)}
.case{border:1px solid rgba(255,255,255,.6);border-radius:0;min-height:320px;justify-content:flex-start}
.case h3{margin-top:12px}
.mq{border-color:rgba(255,255,255,.22)}.mqi span{font-weight:500;opacity:.5}
.cls2{border-radius:0}.cls2 .w{text-align:center;justify-items:center}.cls2 .w>*{grid-column:1/-1!important}.cls2 h2{max-width:13em;font-weight:500}.cls2 .c-endb{display:flex;flex-direction:column;align-items:center}
"""

# ---------- B · Sistema (Palantir: Alliance No.1 400 -> Inter Tight 400; hero scuro ambrato; poi bianco e #F3F3F3 con inchiostro #1E1F2B; liste con indice /0.1; bottoni rettangolari a filetto; angoli tagliati)
B=r"""
:root{--bg:#fff;--ink:#1E1F2B;--mute:#666;--line:#E3E3E3;--lime:#8EFF01;--r:0px;--hero:#1E1A17}
body{font-family:"Inter Tight",system-ui,sans-serif;font-weight:400}
h1,h2,h3,.anm,.num,.nin{font-family:"Inter Tight",system-ui,sans-serif;font-weight:400;letter-spacing:-.045em}
h1{font-weight:300;letter-spacing:-.05em}
em{font-family:inherit;font-style:normal;font-weight:inherit;letter-spacing:inherit}
em.lime{color:#fff}
.hero{--ink:#fff;--mute:rgba(255,255,255,.62);background:radial-gradient(120% 80% at 45% 10%,#7A4F27 0%,#4A3220 35%,#231C17 70%,#16130F 100%)}
.bl{display:none}.grain::after{opacity:.22}
.d1{background:#fff}.d2{background:#F3F3F3}main,.foot{background:#fff}
.lab{text-transform:uppercase;font-size:12px;font-weight:500;letter-spacing:.06em;color:var(--ink)}
.btn{border-radius:0;background:#1E2124;color:#fff;font-weight:400;padding:15px 28px;box-shadow:inset 0 0 0 1px #1E2124}
.hero .btn,.glass .btn{background:#fff;color:#1E2124;box-shadow:none}
.glass{border-radius:2px;background:rgba(255,255,255,.08);border:0;padding:10px 10px 10px 24px;font-weight:400}
.ic{border-radius:0;background:transparent;box-shadow:inset 0 0 0 1px var(--line);color:var(--ink)}
.lvl{border:0;background:#F3F3F3;padding:24px;clip-path:polygon(0 0,calc(100% - 28px) 0,100% 28px,100% 100%,0 100%)}
.nums{border:0;background:#5A5D62;--ink:#fff;--mute:rgba(255,255,255,.75);color:#fff;padding:32px;margin-left:0;margin-right:0}
.num{font-weight:300;letter-spacing:-.06em}
.rows{counter-reset:r}.rows .row{counter-increment:r;position:relative;padding:24px 0 28px;border-color:var(--line)}
.rows .row::after{content:"/0." counter(r);position:absolute;right:0;top:20px;font-size:12px;color:var(--mute)}
.rnm h3{font-size:clamp(44px,5vw,76px);letter-spacing:-.05em}
.rnm .ic{display:none}
.td{font-size:clamp(16px,1.15vw,18px);color:var(--ink)}
.more{border-radius:0;border-color:var(--ink);width:32px;height:32px}
.bd{border-radius:0}.bd1{border:1px solid var(--line);background:#fff}.bd2{background:#1E2124;color:#fff;box-shadow:none}.bd2 svg{color:#fff}.bd3{border:1px solid var(--line);background:#fff}
.p3>div{border-top:1px solid var(--line)}.no{font-size:12px}
.anm{font-weight:400}
.anote{border-radius:0;background:transparent;box-shadow:inset 0 0 0 1px var(--ink);text-transform:uppercase;font-size:12px;letter-spacing:.06em;font-weight:500}
.case{border:0;border-radius:0;background:#F3F3F3;clip-path:polygon(0 0,calc(100% - 28px) 0,100% 28px,100% 100%,0 100%)}
.case .lab{font-family:"Geist Mono",monospace}
.mq{border-color:var(--line)}.mqi span{font-weight:400;opacity:.45}
.cls2{background:#1E2124;--ink:#fff;--mute:rgba(255,255,255,.65);border-radius:0}
.cls2 .btn{background:#fff;color:#1E2124}
.hd h2{color:var(--ink)}.hd .txt{color:#9A9A9A;font-size:clamp(18px,1.5vw,24px);line-height:1.35}
"""

# ---------- C · Fluido (Celonis: Poppins 400; nero; titoli bicolore etichetta bianca + titolo grigio; verde acido; quadratini-marcatore; card nere su sezioni bianche; raggio 4px)
C=r"""
:root{--bg:#000;--ink:#fff;--mute:#CBCBCB;--line:rgba(255,255,255,.16);--lime:#8EFF01;--r:4px;--hero:#000;--card:#1D1D1D}
body{font-family:Poppins,Helvetica,Arial,sans-serif;font-weight:400}
h1,h2,h3,.anm,.num,.nin{font-family:Poppins,Helvetica,Arial,sans-serif;font-weight:400;letter-spacing:-.04em}
h1{line-height:1}h2{line-height:1.02}h3{letter-spacing:-.02em}
h1 .ln:first-child{color:#767676}
em{font-family:inherit;font-style:normal;font-weight:inherit;letter-spacing:inherit}
.hero,.d1,.cls2,.foot,main{background:#000}
.d2{background:#fff;--ink:#000;--mute:#666;--line:rgba(0,0,0,.12)}
.bl{display:none}.grain{display:none}
.hero::before{content:"";position:absolute;left:50%;bottom:-62vw;width:110vw;height:110vw;transform:translateX(-50%);border-radius:50%;background:repeating-radial-gradient(circle at 50% 50%,rgba(255,255,255,.22) 0 2px,transparent 2px 9px);-webkit-mask-image:radial-gradient(circle,#000 55%,transparent 72%);mask-image:radial-gradient(circle,#000 55%,transparent 72%);opacity:.55}
.hl{color:var(--ink)}
.hd h2,.stick h2,.cls2 h2{color:#767676;max-width:14em}
.d2 .hd h2{color:#8E8D8D}
.lab{display:inline-flex;align-items:center;gap:8px;font-size:14px;color:var(--ink)}
.lab::before{content:"";width:9px;height:9px;background:var(--lime);flex:none}
.d2 .lab::before{background:#000}
.btn{border-radius:4px;background:var(--lime);color:#000;font-weight:400;padding:14px 22px}
.glass{background:transparent;border:0;backdrop-filter:none;-webkit-backdrop-filter:none;border-radius:0;font-weight:400}
.nv{border-bottom:1px solid rgba(255,255,255,.16)}
.ic{border-radius:4px;background:#1D1D1D;color:var(--ink)}
.d2 .ic{background:#000;color:#fff}
.lvl{border:0;background:#1D1D1D;border-radius:4px;padding:28px}
.lvl .lab{background:#333;padding:5px 9px;border-radius:2px;font-size:12px}.lvl .lab::before{display:none}
.nums{border:0;column-gap:var(--gut)}
.nums>div:not(:first-child){background:var(--lime);color:#000;border-radius:2px;padding:20px;min-height:280px;display:flex;flex-direction:column}
.nums>div:not(:first-child)::before{content:"";width:10px;height:10px;background:#000;margin-bottom:auto}
.nums>div:not(:first-child) .txt,.nums>div:not(:first-child) .src{color:#000;opacity:1}
.num{margin-top:auto;padding-top:24px}
.rows .row{border-color:var(--line)}
.more{border-radius:4px;border:0;background:#EFEFEF;color:#000}.more:hover,.open>.more{background:var(--lime);color:#000}
.bd{border-radius:4px}.bd1{border:1px solid var(--line)}.bd2{background:#1D1D1D;color:#fff;box-shadow:none}.bd2 svg{color:#fff}.bd3{border:1px solid var(--line)}
.p3>div{border-color:var(--line)}
.anm{color:#767676}.arow:first-child .anm{color:var(--ink)}
.arows .arow{border-color:var(--line)}
.anote{border-radius:2px;background:#F0F0F0;color:#000}
.case{border:0;background:#000;color:#fff;--mute:#CBCBCB;border-radius:4px;min-height:320px}
.case .lab{background:#333;color:#fff;padding:5px 9px;border-radius:2px;font-size:12px}.case .lab::before{display:none}
.mqi span{font-weight:400;opacity:.5}
.cls2{border-radius:0}
"""

# ---------- D · Editoriale (Bending Spoons: Instrument Sans 400 molto stretto + Instrument Serif corsivo verde chiaro; hero nero centrato; numeri enormi; sezioni centrate; card arrotondate pastello / nere su grafite)
Dd=r"""
:root{--bg:#000;--ink:#fff;--mute:rgba(255,255,255,.6);--line:rgba(255,255,255,.14);--lime:#C7FF9F;--r:28px;--hero:#000}
body{font-family:"Instrument Sans",system-ui,sans-serif;font-weight:400}
h1,h2,h3,.anm,.num,.nin{font-family:"Instrument Sans",system-ui,sans-serif;font-weight:400;letter-spacing:-.05em}
h1{font-size:clamp(56px,7vw,104px);letter-spacing:-.06em;line-height:1}
em{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;letter-spacing:-.01em;color:var(--lime)}
.hero{background:#000;align-items:center}
.hero-in{justify-items:center;text-align:center}.hero-in>*{grid-column:1/-1!important;justify-self:center}.hero h1{max-width:none}
.bl,.grain{display:none}
.nv{border-bottom:1px solid rgba(255,255,255,.12)}
.glass{background:transparent;border:0;backdrop-filter:none;-webkit-backdrop-filter:none}.glass a:not(.btn){opacity:.8}
.btn{border-radius:99px;background:#fff;color:#000;font-weight:600;letter-spacing:.02em;padding:15px 26px}
.d1{background:#fff;--ink:#000;--mute:rgba(0,0,0,.6);--line:rgba(0,0,0,.1)}
.d1 .btn{background:#000;color:#fff}
.d2{background:#232323}
.cls2,main,.foot{background:#000}
.hd{justify-items:center;text-align:center}.hd>*{grid-column:1/-1!important}.hd h2{max-width:15em;margin-top:8px}.hd .c-side{margin-top:24px;max-width:36em;align-self:auto}.hd .txt{margin:0 auto}
h2{font-size:clamp(40px,4.6vw,67px);line-height:.94}
.lab{font-family:"Fragment Mono",monospace;text-transform:uppercase;font-size:12px;letter-spacing:.02em;color:var(--mute)}
.ic{background:transparent;color:var(--ink);width:auto;height:auto}
.lvl{border:0;background:#D3EFAB;color:#000;--mute:rgba(0,0,0,.65);border-radius:var(--r);padding:32px;text-align:left}
.lvl .ic{color:#000}
.nums{border:0;background:#000;color:#fff;--mute:rgba(255,255,255,.6);border-radius:var(--r);padding:40px;margin-top:var(--gut)}
.num{font-size:clamp(80px,8.6vw,125px);letter-spacing:-.06em;line-height:.93}
.rows{display:grid;gap:12px}
.rows .row,.rows .row:last-child{border:0;background:#000;border-radius:var(--r);padding:32px;align-items:center}
.rnm h3{font-family:"Instrument Serif",serif;font-size:clamp(34px,3vw,42px);letter-spacing:-.01em}
.td{font-weight:600;font-size:17px;letter-spacing:0;margin:0}
.more{border-color:rgba(255,255,255,.3)}
.bd{border-radius:var(--r)}.bd1{background:#F2F2F2;border:0}.bd2{background:#000;color:#fff;box-shadow:none}.bd2 svg{color:#fff}.bd3{background:#F2F2F2;border:0;color:#000}
.p3>div{border:0;background:#F2F2F2;border-radius:var(--r);padding:32px}
.no{font-family:"Fragment Mono",monospace}
.arows .arow{border-color:var(--line)}
.anm{font-family:"Instrument Serif",serif;font-style:italic;letter-spacing:-.01em;color:var(--lime)}
.d1 .anm{color:#000}
.anote{display:flex;justify-content:center;align-items:center;gap:16px;background:transparent;width:100%;color:var(--mute);font-weight:500}
.anote::before,.anote::after{content:"";width:60px;height:1px;background:currentColor;opacity:.5}
.case{border:0;background:#000;color:#fff;--mute:rgba(255,255,255,.6);border-radius:var(--r);text-align:center;align-items:center}
.case h3{font-family:"Instrument Serif",serif;letter-spacing:-.01em;font-size:clamp(34px,3vw,42px)}
.mq{border-color:var(--line)}.mqi span{font-family:"Instrument Serif",serif;font-weight:400;letter-spacing:0;opacity:.5}
.cls2{border-radius:0}.cls2 .w{justify-items:center;text-align:center}.cls2 .w>*{grid-column:1/-1!important}.cls2 h2{max-width:12em}.cls2 .c-endb{display:flex;flex-direction:column;align-items:center}
"""

STY=[('consulenza','A','Consulenza','Accenture',A),('sistema','B','Sistema','Palantir',B),('fluido','C','Fluido','Celonis',C),('editoriale','D','Editoriale','Bending Spoons',Dd)]
blocks=''.join(f'<style id="st-{k}" media="not all">{c}</style>' for k,_,_,_,c in STY)
s=s.replace('</head>',f'<style>{COMMON}</style>{blocks}</head>',1)
bar='<nav class="sw" aria-label="Stili">'+''.join(f'<button type="button" data-k="{k}"><b>{l}</b>{n}</button>' for k,l,n,_,_ in STY)+'<small id="swr"></small></nav>'
refs='{'+','.join(f'"{k}":"Rif. {r}"' for k,_,_,r,_ in STY)+'}'
js=f'''<script>{{const R={refs},K=Object.keys(R);
function set(k){{if(!R[k])k=K[0];K.forEach(x=>{{document.getElementById('st-'+x).media=x===k?'all':'not all'}});document.querySelectorAll('.sw button').forEach(b=>{{const on=b.dataset.k===k;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)}});document.getElementById('swr').textContent=R[k];if(location.hash.slice(1)!==k)history.replaceState(null,'','#'+k)}}
document.querySelector('.sw').addEventListener('click',e=>{{const b=e.target.closest('button');if(b)set(b.dataset.k)}});
addEventListener('keydown',e=>{{const i='abcd'.indexOf(e.key.toLowerCase());if(i>-1&&!e.metaKey&&!e.ctrlKey)set(K[i])}});
document.querySelectorAll('.hd h2,.stick h2,.cls2 h2').forEach(h=>{{const t=h.textContent,i=t.indexOf(',');const w=t.split(' ');const cut=i>0?i+1:w.slice(0,Math.ceil(w.length/2)).join(' ').length;const a=document.createElement('span');a.className='hl';a.textContent=t.slice(0,cut);h.textContent=t.slice(cut);h.prepend(a)}});
addEventListener('hashchange',()=>set(location.hash.slice(1)));set(location.hash.slice(1));}}</script>'''
s=s.replace('</body>',bar+js+'</body>',1)
s=re.sub(r'<title>.*?</title>','<title>Dmood · Home in quattro stili</title>',s)
s=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="claude:search" content="Homepage Dmood con lo stesso copy e la stessa struttura in quattro stili visivi minimali da confrontare: Consulenza, Sistema, Fluido, Editoriale. Un selettore in basso cambia lo stile; tasti A, B, C, D.">',s)
open(os.path.join(D,'index.html'),'w').write(s)
print(len(s))
