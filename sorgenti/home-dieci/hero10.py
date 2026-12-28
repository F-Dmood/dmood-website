import os,json
D=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(D,'build.py')).read()
exec(src[:src.index('V=[')])
H1=f'<span class="ln"><span style="--i:0">{HERO_T1}</span></span><span class="ln"><span style="--i:1">{HERO_T2}</span></span>'
def h1(c=''): return f'<h1 class="{c}">{H1}</h1>'
LEAD=f'<p class="lead fi">{HERO_TX}</p>'
ACT=f'<div class="acts fi">{BTN}</div>'
G='<div class="grain"></div>'
def hero(cls,inner,bg=''): return f'<section class="hero hx {cls}">{NAV}{bg}{inner}</section>'

H=[
("Aloni in basso","Titolo e testo in basso a sinistra, due aloni verdi lenti e grana. La versione più vicina a quella attuale.",
 hero('x1',f'<div class="w hx-in">{h1()}<div class="row2">{LEAD}{ACT}</div></div>','<div class="bl b1"></div><div class="bl b2"></div>'+G)),
("Titolo in alto, azione in basso","Il titolo apre in alto, testo e pulsante chiudono in basso. Al centro resta aria piena, il colore entra dal basso.",
 hero('x2',f'<div class="w hx-in x2i">{h1()}<div class="x2b">{LEAD}{ACT}</div></div>','<div class="bl b3"></div>'+G)),
("Titolo a tutta larghezza","Titolo molto grande che occupa la pagina; sotto, separati da un filetto, testo e pulsante sulla stessa riga.",
 hero('x3',f'<div class="w hx-in">{h1("big")}<div class="x3r">{LEAD}{ACT}</div></div>','<div class="bl b1"></div>'+G)),
("Griglia di punti","Fondo abisso con una griglia di punti che sfuma verso destra. Contenuto centrato in verticale, tutto a sinistra.",
 hero('x4',f'<div class="w hx-in">{h1()}{LEAD}{ACT}</div>','<div class="dots"></div>')),
("I tre impegni","Il testo si divide nei tre impegni, infrastruttura, percorso e team, in tre colonne con filetto sotto il titolo.",
 hero('x5',f'<div class="w hx-in">{h1()}<div class="x5c">'+''.join(f'<p class="fi" style="animation-delay:{1+i*.15}s">{t}</p>' for i,t in enumerate(HERO_3))+f'</div>{ACT}</div>','<div class="bl b2"></div>'+G)),
("Badge circolare","Badge che ruota lentamente in alto a destra con il payoff; contenuto a sinistra, centrato in verticale.",
 hero('x6',f'<div class="w hx-in">{h1()}{LEAD}{ACT}</div><div class="bdg fi"><svg viewBox="0 0 200 200"><defs><path id="cpx" d="M100,100 m-78,0 a78,78 0 1,1 156,0 a78,78 0 1,1 -156,0"/></defs><text><textPath href="#cpx">AI Business Engineering · AI Business Engineering · </textPath></text></svg><svg class="bpg" viewBox="0 0 260 35">{LP}</svg></div>','<div class="bl b1"></div>'+G)),
("Pannello incorniciato","La hero è un pannello verde con angoli morbidi, staccato dai bordi della pagina su fondo abisso.",
 f'<section class="hero hx x7">{NAV}<div class="x7p"><div class="bl b1"></div>{G}<div class="hx-in">{h1()}<div class="row2">{LEAD}{ACT}</div></div></div></section>'),
("Colore nelle lettere","«AI First.» si riempie di un gradiente verde e lime che si muove piano. Fondo scuro pulito, senza aloni.",
 hero('x8',f'<div class="w hx-in">{h1("grad")}{LEAD}{ACT}</div>',G)),
("Griglia a 12 colonne","Le colonne della griglia restano visibili come filigrana sottile; titolo e testo si appoggiano alle colonne.",
 hero('x9',f'<div class="cols12 w">'+'<span></span>'*12+f'</div><div class="w hx-in g"><div class="c-9">{h1()}</div><div class="c-5">{LEAD}</div><div class="c-12">{ACT}</div></div>','<div class="bl b3"></div>')),
("Luce dall'alto","Una sola luce verde scende dall'angolo in alto a sinistra sul titolo. Il resto della pagina è abisso pieno.",
 hero('x10',f'<div class="w hx-in">{h1()}{LEAD}{ACT}</div>','<div class="beam"></div>'+G)),
]
HCSS=r"""
.hx{align-items:stretch;padding:0}.hx .hx-in{position:relative;z-index:2;width:100%;display:flex;flex-direction:column;justify-content:flex-end;gap:32px;padding-top:160px;padding-bottom:var(--blk)}
.hx h1{max-width:12em}.hx .lead{max-width:30em}
.row2{display:flex;align-items:flex-end;justify-content:space-between;gap:40px;flex-wrap:wrap}
.x2i{justify-content:space-between!important}.x2b{display:flex;flex-direction:column;gap:32px}
.x3 .big{font-size:clamp(50px,8.4vw,136px);max-width:none;letter-spacing:-.07em}
.x3r{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;border-top:1px solid rgba(238,242,234,.18);padding-top:28px;flex-wrap:wrap}
.x4{background:#07100A}.x4 .hx-in,.x6 .hx-in,.x8 .hx-in{justify-content:center}.x10 .hx-in{justify-content:flex-start;padding-top:clamp(180px,24vh,260px)}.x10 .acts{margin-top:auto}
.x4 .dots{left:45%;background-image:radial-gradient(rgba(142,255,1,.0) 0,transparent 0),radial-gradient(rgba(238,242,234,.42) 1.6px,transparent 1.9px);background-size:auto,26px 26px;-webkit-mask-image:radial-gradient(ellipse at 70% 50%,#000 20%,transparent 72%);mask-image:radial-gradient(ellipse at 70% 50%,#000 20%,transparent 72%)}.x4 h1{max-width:9.5em}
.x5c{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gut);margin-top:8px}.x5c p{margin:0;border-top:1px solid rgba(238,242,234,.2);padding-top:20px;font-size:clamp(19px,1.7vw,25px);font-weight:500;letter-spacing:-.02em;line-height:1.25}
.x6 .bdg{top:auto;bottom:var(--blk);right:var(--side)}.bpg{position:relative;width:52%;height:auto;color:var(--ink)}
.x7{background:#07100A;padding:14px}.x7 .nv{padding:36px 0}.x7 .nvi{padding:0 calc(var(--side) + 14px)}
.x7p{position:relative;width:100%;border-radius:32px;background:var(--k);overflow:hidden;display:flex}.x7p .hx-in{padding-left:var(--side);padding-right:var(--side)}
.x8{background:#0B1510}.x8 h1{font-size:clamp(50px,7.6vw,124px);max-width:11em}.x8 .grad em{animation-duration:5s}.grad em{background:linear-gradient(100deg,#2F7A3E,#8EFF01 35%,#E4FFB8 50%,#8EFF01 65%,#2F7A3E);background-size:220% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:gr 9s ease-in-out infinite alternate;padding-right:.08em}
@keyframes gr{to{background-position:100% 0}}
.cols12{position:absolute;inset:0;display:grid;grid-template-columns:repeat(12,1fr);column-gap:var(--gut);pointer-events:none;left:50%;transform:translateX(-50%);width:100%}
.cols12 span{border-left:1px solid rgba(238,242,234,.1);border-right:1px solid rgba(238,242,234,.1)}
.x9 .hx-in{display:grid;row-gap:32px;align-content:end}
.x10{background:#060D08}.beam{position:absolute;left:-10vw;top:-30vh;width:60vw;height:110vh;background:radial-gradient(ellipse at 30% 20%,rgba(62,155,79,.55),transparent 60%);filter:blur(40px);transform:rotate(-18deg);pointer-events:none;animation:bm 16s ease-in-out infinite alternate}
@keyframes bm{to{transform:rotate(-12deg) translateX(4vw)}}
.vr{min-height:100svh}
@media(max-width:860px){.x5c{grid-template-columns:1fr}.cols12{grid-template-columns:repeat(4,1fr)}.cols12 span:nth-child(n+5){display:none}.x7 .nvi{padding:0 calc(var(--side) + 4px)}.x7{padding:8px}.x6 .bdg{display:none}}
"""
VARS=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{h}</div>' for i,(_,_,h) in enumerate(H))
META=json.dumps([[n,d] for n,d,_ in H],ensure_ascii=False)
css=open(os.path.join(D,'style.css')).read()+HCSS
js=open(os.path.join(D,'script.js')).read().replace('__META__',META).replace("'home-v1/","'hero-v3/").replace("'home-v1/h'","'hero-v3/h'")
html=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · 10 hero scure allineate a sinistra</title>
<meta name="claude:search" content="Dieci hero scure allineate a sinistra con il copy definitivo di Fabio, da votare per sceglierne una.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<main>{VARS}</main>
<div class="vb" id="vb"><div class="ar"><button class="pv" type="button" aria-label="Versione precedente">←</button><button class="nx" type="button" aria-label="Versione successiva">→</button></div><div class="nm"><b></b><small>Caricamento dei voti…</small></div><div class="vt2"><button type="button" data-vv="like">👍</button><button type="button" data-vv="no">👎</button><button class="ntb" type="button">Nota</button></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>
<script>{js}</script></body></html>'''
os.makedirs('/home/user/hero10',exist_ok=True)
open('/home/user/hero10/index.html','w').write(html)
print(len(html), js.count('hero-v3'))
