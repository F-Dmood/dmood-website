import os,json
D=os.path.dirname(os.path.abspath(__file__))
_m=open(os.path.join(D,'mod10.py')).read()
exec(_m[:_m.index('V2=[')])
# hero: niente payoff sotto il logo (Fabio, 2026-12-13); il footer lo mantiene
NAV=f'<header class="nv"><div class="w nvi"><span class="brand"><svg viewBox="0 0 260 35" aria-label="Dmood">{LP}</svg></span><nav class="glass" aria-label="Principale"><a href="#">Il modello</a><a href="#">Piattaforma</a><a href="#">Clienti</a><a class="btn" href="#">{CTA}</a></nav></div></header>'
def I_split(bg):
    cards=''.join(f'<div class="lv {"dk2" if i%2 else "sg2"} rv">{ico(k)}<p class="lab">{n}</p><h3>{h}</h3><p class="txt s">{x}</p></div>' for i,(n,h,x,k) in enumerate(I_IT))
    return sec(bg,f'<div class="g spl"><div class="c-5 stick"><p class="lab rv">{I_LAB}</p><h2 class="rv">{I_TIT}</h2><p class="txt rv">{I_TX}</p></div><div class="c-6 c-off2 vstack">{cards}</div></div>')
def I_cols(bg):
    t=''.join(f'<div class="c-3 rv">{ico(k)}<p class="lab">{n}</p><h3>{h}</h3><p class="txt s">{x}</p></div>' for n,h,x,k in I_IT)
    return sec(bg,hdC(I_LAB,I_TIT,I_TX)+f'<div class="g p4 blk">{t}</div>')
def I_tall(bg):
    t=''.join(f'<div class="tc rv"><span class="gn">0{i+1}</span><div>{ico(k)}<p class="lab">{n}</p><h3>{h}</h3><p class="txt s">{x}</p></div></div>' for i,(n,h,x,k) in enumerate(I_IT))
    return sec(bg,hdA(I_LAB,I_TIT,I_TX)+f'<div class="t4 blk">{t}</div>')
def I_panel(bg):
    t=''.join(f'<div class="pc rv">{ico(k)}<p class="lab">{n}</p><h3>{h}</h3><p class="txt s">{x}</p></div>' for n,h,x,k in I_IT)
    wm=f'<div class="wm"><svg viewBox="0 0 260 35" aria-hidden="true">{LP}</svg><b>Intelligence</b></div>'
    return sec(bg,hdL(I_LAB,I_TIT,I_TX)+f'<div class="ipanel blk rv">{wm}<div class="pc4">{t}</div></div>')
def I_wide(bg):
    t=''.join(f'<div class="wc2 rv">{ico(k)}<div><p class="lab">{n}</p><h3>{h}</h3><p class="txt s">{x}</p></div></div>' for n,h,x,k in I_IT)
    return sec(bg,hdA(I_LAB,I_TIT,I_TX)+f'<div class="g22 blk">{t}</div>')
def I_shot(bg):
    t=''.join(f'<div class="c-3 rv">{ico(k)}<p class="lab">{n}</p><h3>{h}</h3><p class="txt s">{x}</p></div>' for n,h,x,k in I_IT)
    return sec(bg,hdA(I_LAB,I_TIT,I_TX)+f'<div class="shot blk rv"><div class="glow"></div><img src="img/piattaforma.jpg" alt="Interfaccia di Dmood Intelligence" loading="lazy"></div><div class="g p4 shp">{t}</div>')
ICSS=r"""
.tn{font-size:clamp(26px,2.6vw,38px)!important;letter-spacing:-.05em!important;line-height:1.08!important;margin:0 0 10px!important}
.t4 .tn,.p4 .tn,.pc4 .tn{font-size:clamp(24px,2.3vw,34px)!important;white-space:nowrap}
.td{margin:0;font-size:clamp(17px,1.3vw,20px);line-height:1.4;opacity:.72;max-width:22em}
.rows .rn{font-size:clamp(26px,2.6vw,38px)}
.more{all:unset;cursor:pointer;margin-top:20px;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;border:1px solid currentColor;opacity:.55;transition:transform .5s var(--ease),opacity .3s;flex:none}
.more svg{width:14px;height:14px;fill:currentColor}.more:hover{opacity:.9}.open>.more{transform:rotate(45deg);opacity:.9}
.more:focus-visible{outline:2px solid var(--lime);outline-offset:2px}
.dt{display:grid;grid-template-rows:0fr;transition:grid-template-rows .7s var(--ease)}.dt>div{overflow:hidden}.dt .txt{margin-top:16px}
.open>.dt{grid-template-rows:1fr}
.ly{grid-template-columns:auto 1fr!important}
.tl{min-height:400px}
.shot{position:relative;isolation:isolate}
.shot img{display:block;width:100%;height:auto;border-radius:20px;border:1px solid rgba(238,242,234,.14);box-shadow:0 40px 120px -40px rgba(0,0,0,.8);-webkit-mask-image:linear-gradient(180deg,#000 55%,transparent 98%);mask-image:linear-gradient(180deg,#000 55%,transparent 98%)}
.glow{position:absolute;z-index:-1;left:10%;right:10%;top:-8%;height:70%;background:radial-gradient(ellipse at 50% 40%,rgba(80,170,90,.7),rgba(142,255,1,.16) 45%,transparent 70%);filter:blur(60px)}
.shp{margin-top:-5%;position:relative;z-index:2}
@media(max-width:860px){.shp{margin-top:-10%}}
.c-3{grid-column:span 3}
.lv.sg2{background:#D5DECB;color:var(--k)}.lv.sg2 .ic{background:var(--k);color:var(--ink)}.lv.dk2{background:#17291D;color:var(--ink)}.lv.dk2 .ic{background:#1F3526;color:var(--ink)}
.paper .lv.dk2,.s-dp .lv.dk2{background:var(--k)}
.p4{row-gap:48px}.p4>div{border-top:1px solid var(--line);padding-top:32px}.p4 h3{font-size:clamp(22px,1.9vw,28px)}
.tc{border-radius:var(--r);padding:var(--pad);min-height:520px;display:flex;flex-direction:column;justify-content:space-between;background:#17291D;color:var(--ink)}
.tc .ic{background:#1F3526;color:var(--ink)}.tc .gn{opacity:.25}.tc h3{font-size:clamp(22px,1.9vw,28px)}
.s-dp .tc,.paper .tc{background:var(--k)}
.ipanel{background:var(--k);color:var(--ink);border-radius:calc(var(--r) + 8px);padding:clamp(32px,4vw,64px);--line:rgba(238,242,234,.16)}
.s-dp .ipanel .ic,.ipanel .ic{background:#1F3526;color:var(--ink)}
.night .ipanel{background:#17291D}
.wm{display:flex;align-items:center;gap:14px;padding-bottom:40px;border-bottom:1px solid var(--line)}.wm svg{height:26px;width:193px;color:var(--ink)}.wm b{font-size:28px;font-weight:600;letter-spacing:-.03em}
.pc4{display:grid;grid-template-columns:repeat(4,1fr)}.pc{padding:40px 28px 8px;border-left:1px solid var(--line)}.pc:first-child{border-left:0;padding-left:0}.pc:last-child{padding-right:0}.pc h3{font-size:clamp(21px,1.8vw,27px)}
.wc2{display:grid;grid-template-columns:auto 1fr;gap:28px;border-radius:var(--r);padding:var(--pad);background:#17291D;color:var(--ink)}.wc2 .ic{margin:0;background:#1F3526;color:var(--ink)}.wc2 h3{font-size:clamp(24px,2.2vw,32px)}
@media(max-width:860px){.pc4{grid-template-columns:1fr}.pc{border-left:0;border-top:1px solid var(--line);padding:28px 0}.pc:first-child{border-top:0}.tc{min-height:0;gap:32px}.wc2{grid-template-columns:1fr}}
"""
V3=[
("Tessere salvia","Quattro tessere salvia affiancate sul verde notte, intestazione con testo a lato.",I_tiles,'night'),
("Griglia numerata","Quattro card bianche 2×2 con numero 01–04 su carta scura; titolo largo.",I_grid,'s-dp'),
("Card impilate","I quattro strumenti come card che si impilano scorrendo.",I_stack,'night'),
("Strati","Strati che si allargano dalla persona (My Agent) al coordinamento tra dipartimenti (AI Connect).",I_layers,'night'),
("Righe","Nome dello strumento grande a sinistra, beneficio e descrizione a destra, filetti tra le righe.",I_rows,'night'),
("Titolo fisso a sinistra","Intestazione ferma a sinistra, a destra scorrono quattro card alternate salvia e verde.",I_split,'s-dp'),
("Quattro colonne aperte","Intestazione centrata e quattro colonne con filetto, senza card.",I_cols,'night'),
("Card alte numerate","Quattro card verdi alte in fila, numero in alto e testo in basso.",I_tall,'s-dp'),
("Pannello unico","Un solo pannello con il marchio Dmood Intelligence e i quattro strumenti divisi da filetti verticali: un unico ambiente.",I_panel,'s-dp'),
("Schermata con sfumatura","Come l'Engine AI del sito attuale: schermata della piattaforma grande, con alone verde dietro e sfumatura verso il fondo; sotto, i quattro strumenti in colonne.",I_shot,'night'),
]
import re as _re
PLUS='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 5h2v14h-2z"/><path d="M5 11h14v2H5z"/></svg>'
def det(x): return f'<button class="more" type="button" aria-expanded="false" aria-label="Apri il dettaglio">{PLUS}</button><div class="dt"><div><p class="txt s">{x}</p></div></div>'
def tools(html):
    for n,h,x,k in I_IT:
        html=html.replace(f'<p class="lab">{n}</p>','',1) if f'<p class="rn c-4">{n}</p>' not in html else html
        html=html.replace(f'<h3>{h}</h3>',(f'<p class="td">{h}</p>' if f'<p class="rn c-4">{n}</p>' in html else f'<h3 class="tn">{n}</h3><p class="td">{h}</p>'),1)
        html=_re.sub(r'<p class="txt( s)?">'+_re.escape(x)+'</p>',lambda m:det(x),html,count=1)
    return html
VARS=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{H_aurora()}{M_box("paper")}<div class="tgt"></div>{tools(f(bg))}</div>' for i,(_,_,f,bg) in enumerate(V3))
META=json.dumps([[n,d] for n,d,_,_ in V3],ensure_ascii=False)
css=open(os.path.join(D,'style.css')).read()+MCSS+ICSS
js=open(os.path.join(D,'script.js')).read().replace('__META__',META).replace("home-v1/","intelligence-v3/")
js=js.replace("go(1);","go(1);document.addEventListener('click',e=>{const b=e.target.closest('.more');if(!b)return;const o=b.parentElement.classList.toggle('open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Chiudi il dettaglio':'Apri il dettaglio')});",1)
js=js.replace("const top=()=>scrollTo({top:0,behavior:'instant'});","const top=()=>{const s=document.querySelector('.vr.on .tgt');if(s)s.scrollIntoView({behavior:'instant'})};")
html=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · Dmood Intelligence, 10 alternative</title>
<meta name="claude:search" content="Dieci alternative della sezione Dmood Intelligence dopo hero e Il modello AI First scelti, da votare.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<main>{VARS}</main>
{FOOT}
<div class="vb" id="vb"><div class="ar"><button class="pv" type="button" aria-label="Versione precedente">←</button><button class="nx" type="button" aria-label="Versione successiva">→</button></div><div class="nm"><b></b><small>Caricamento dei voti…</small></div><div class="vt2"><button type="button" data-vv="like">👍</button><button type="button" data-vv="no">👎</button><button class="ntb" type="button">Nota</button></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>
<script>{js}</script></body></html>'''
os.makedirs('/home/user/int10',exist_ok=True)
open('/home/user/int10/index.html','w').write(html)
print(len(html),js.count('intelligence-v3'),'.tgt' in js)
