import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from testi import *  # noqa
A=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets.json')))
LP=A['LP'];PROV=A['prov']
IC={'mi':'<path d="M3 6h9a6 6 0 0 1 6 6 6 6 0 0 1-6 6H3z"/>',
'ma':'<rect x="3" y="3" width="8" height="8" rx="3"/><rect x="13" y="3" width="8" height="8" rx="4"/><rect x="3" y="13" width="8" height="8" rx="4"/><rect x="13" y="13" width="8" height="8" rx="3"/>',
'mod':'<rect x="3" y="4" width="7" height="16" rx="3"/><rect x="12" y="4" width="9" height="4.6" rx="2.3"/><rect x="12" y="9.7" width="9" height="4.6" rx="2.3"/><rect x="12" y="15.4" width="9" height="4.6" rx="2.3"/>',
'dat':'<path d="M4 4h6v16H6a2 2 0 0 1-2-2z"/><path d="M12 4h3a6 6 0 0 1 6 6v4a6 6 0 0 1-6 6h-3z"/>',
'gov':'<rect x="3" y="10" width="5" height="10" rx="2"/><rect x="10" y="6" width="5" height="14" rx="2"/><path d="M17 3h1a3 3 0 0 1 3 3v14h-4z"/>',
'fl':'<rect x="3" y="3.5" width="11" height="5" rx="2.5"/><rect x="7" y="9.5" width="11" height="5" rx="2.5"/><rect x="10" y="15.5" width="11" height="5" rx="2.5"/>',
'con':'<path d="M3 6h5a6 6 0 0 1 0 12H3z"/><path d="M21 6h-5a6 6 0 0 0 0 12h5z"/>',
'ag':'<circle cx="12" cy="7.5" r="4.5"/><path d="M4 21a8 8 0 0 1 16 0z"/>',
'sh':'<path d="M12 2.5l8.5 3.2v6.1c0 5.2-3.6 8.6-8.5 9.7-4.9-1.1-8.5-4.5-8.5-9.7V5.7z"/>'}
def ico(k,c=''): return f'<span class="ic {c}"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{IC[k]}</svg></span>'
BRAND=f'<span class="brand"><svg viewBox="0 0 260 35" aria-label="Dmood">{LP}</svg><small>AI Business Engineering</small></span>'
NAV=f'<header class="nv"><div class="w nvi">{BRAND}<nav class="glass" aria-label="Principale"><a href="#">Il modello</a><a href="#">Piattaforma</a><a href="#">Clienti</a><a class="btn" href="#">{CTA}</a></nav></div></header>'
BTN=f'<a class="btn" href="#">{CTA} →</a>'
def logos(c=''): return f'<div class="pv3 {c}">'+''.join(f'<span>{s}<b>{n}</b></span>' for n,s in PROV)+'</div>'
def sec(bg,inner,c=''): return f'<section class="sec {bg} {c}"><div class="w">{inner}</div></section>'
def T(h1cls=''):
    return f'<h1 class="{h1cls}"><span class="ln"><span style="--i:0">{HERO_T1}</span></span><span class="ln"><span style="--i:1">{HERO_T2}</span></span></h1>'
# intestazioni
def hdA(l,t,x): return f'<div class="g hd"><p class="lab c-12 rv">{l}</p><h2 class="c-7 rv">{t}</h2><div class="c-side rv"><p class="txt">{x}</p></div></div>'
def hdC(l,t,x): return f'<div class="hdc"><p class="lab rv">{l}</p><h2 class="rv">{t}</h2><p class="txt rv">{x}</p></div>'
def hdL(l,t,x): return f'<div class="g hdl"><p class="lab c-12 rv">{l}</p><h2 class="c-9 rv">{t}</h2><p class="txt c-5 c-off rv">{x}</p></div>'

# ---------------- HERO
def H_aurora():
    return f'''<section class="hero">{NAV}<div class="bl b1"></div><div class="bl b2"></div><div class="grain"></div>
<div class="w g hero-in">{T("c-12")}<p class="lead c-6 fi">{HERO_TX}</p><div class="acts c-r fi">{BTN}</div></div></section>'''
def H_center():
    txt="AI Business Engineering · Prenota un assessment · "
    return f'''<section class="hero hc">{NAV}<div class="bl b1"></div><div class="bl b3"></div><div class="grain"></div>
<div class="bdg fi"><svg viewBox="0 0 200 200"><defs><path id="cp" d="M100,100 m-78,0 a78,78 0 1,1 156,0 a78,78 0 1,1 -156,0"/></defs><text><textPath href="#cp">{txt}{txt}</textPath></text></svg>{ico("con")}</div>
<div class="w hero-in hci">{T()}<p class="lead fi">{HERO_TX}</p><div class="acts fi">{BTN}</div></div></section>'''
def H_tre():
    cols=''.join(f'<p class="c-4 h3c fi" style="animation-delay:{.9+i*.15}s">{t}</p>' for i,t in enumerate(HERO_3))
    return f'''<section class="hero">{NAV}<div class="bl b2"></div><div class="grain"></div>
<div class="w g hero-in">{T("c-12")}{cols}<div class="acts c-12 fi">{BTN}</div></div></section>'''
def H_giant():
    return f'''<section class="hero hg">{NAV}<div class="bl b1"></div><div class="grain"></div>
<div class="w g hero-in">{T("c-12 xg")}<div class="c-12 hgr fi"><p class="lead">{HERO_TX}</p>{BTN}</div></div></section>'''
def H_punti():
    return f'''<section class="hero hp">{NAV}<div class="dots"></div><div class="bl b3"></div>
<div class="w g hero-in"><div class="c-8">{T()}</div><div class="c-4 hpr fi"><p class="lead">{HERO_TX}</p>{BTN}</div></div></section>'''

# ---------------- 1 IL MODELLO
def box(it,cls):
    l,t,x,k=it
    return f'<div class="lv {cls} rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{x}</p></div>'
def apband(c='sgb'):
    return f'<div class="ap {c} rv"><p class="lab">Approfondimento</p><div class="g"><h3 class="c-6">{M_AP[0]}</h3><p class="txt c-5 c-off">{M_AP[1]}</p></div></div>'
def M_box(bg):
    return sec(bg,hdA(M_LAB,M_TIT,M_TX)+f'<p class="lab blk rv">{M_BLAB}</p><div class="g2">{box(M_MI,"lt")}{box(M_MA,"dk")}</div>'+apband())
def M_lit(bg):
    cols=''.join(f'<div class="rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{x}</p></div>' for l,t,x,k in (M_MI,M_MA))
    return sec(bg,f'<p class="lab rv">{M_LAB}</p><h2 class="rv w9">{M_TIT}</h2><p class="lit i-lit">{M_TX}</p><p class="lab blk rv">{M_BLAB}</p><div class="cols2">{cols}</div>'+apband('dkb'))
def M_stack(bg):
    cards=[(M_MI,'lt'),(M_MA,'dk')]
    st=''.join(f'<div class="stk {c}" style="--n:{i}">{ico(it[3])}<div><p class="lab">{it[0]}</p><h3>{it[1]}</h3><p class="txt">{it[2]}</p></div></div>' for i,(it,c) in enumerate(cards))
    st+=f'<div class="stk sg" style="--n:2"><span></span><div><p class="lab">Approfondimento</p><h3>{M_AP[0]}</h3><p class="txt">{M_AP[1]}</p></div></div>'
    return sec(bg,hdA(M_LAB,M_TIT,M_TX)+f'<p class="lab blk rv">{M_BLAB}</p><div class="stks">{st}</div>')
def M_split(bg):
    right=f'<p class="lab">{M_BLAB}</p>'+box(M_MI,'lt')+box(M_MA,'dk')+f'<div class="lv sgc rv"><p class="lab">Approfondimento</p><h3>{M_AP[0]}</h3><p class="txt s">{M_AP[1]}</p></div>'
    return sec(bg,f'<div class="g spl"><div class="c-5 stick"><p class="lab rv">{M_LAB}</p><h2 class="rv">{M_TIT}</h2><p class="txt rv">{M_TX}</p></div><div class="c-6 c-off2 vstack">{right}</div></div>')

# ---------------- 2 DMOOD INTELLIGENCE
def I_tiles(bg):
    t=''.join(f'<div class="tl rv">{ico(k)}<div><p class="lab">{n}</p><h3>{h}</h3><p class="txt s">{x}</p></div></div>' for n,h,x,k in I_IT)
    return sec(bg,hdA(I_LAB,I_TIT,I_TX)+f'<div class="t4 blk">{t}</div>')
def I_grid(bg):
    t=''.join(f'<div class="gc rv"><div class="gct"><span class="gn">0{i+1}</span>{ico(k)}</div><p class="lab">{n}</p><h3>{h}</h3><p class="txt s">{x}</p></div>' for i,(n,h,x,k) in enumerate(I_IT))
    return sec(bg,hdL(I_LAB,I_TIT,I_TX)+f'<div class="g22 blk">{t}</div>')
def I_stack(bg):
    cls=['sg','lt','sg','lt']
    st=''.join(f'<div class="stk {cls[i]}" style="--n:{i}">{ico(k)}<div><p class="lab">{n}</p><h3>{h}</h3><p class="txt">{x}</p></div></div>' for i,(n,h,x,k) in enumerate(I_IT))
    return sec(bg,hdA(I_LAB,I_TIT,I_TX)+f'<div class="stks blk">{st}</div>')
def I_layers(bg):
    t=''.join(f'<div class="ly ly{i} rv" style="--w:{58+i*14}%">{ico(k)}<p class="lab">{n}</p><div><h3>{h}</h3><p class="txt s">{x}</p></div></div>' for i,(n,h,x,k) in enumerate(I_IT))
    return sec(bg,hdC(I_LAB,I_TIT,I_TX)+f'<div class="lys blk">{t}</div>')
def I_rows(bg):
    t=''.join(f'<div class="row g rv"><p class="rn c-4">{n}</p><div class="c-7 c-off3"><h3>{h}</h3><p class="txt s">{x}</p></div></div>' for n,h,x,k in I_IT)
    return sec(bg,hdA(I_LAB,I_TIT,I_TX)+f'<div class="rows blk">{t}</div>')

# ---------------- 3 PERCHÉ
def pcols(c='p3'):
    return f'<div class="g {c} blk">'+''.join(f'<div class="c-4 rv">{ico(k)}<h3>{h}</h3><p class="txt s">{x}</p></div>' for h,x,k in P_IT)+'</div>'
def P_band(bg):
    bands=f'''<div class="bands rv"><div class="bd bd1">{logos()}</div><div class="bd bd2"><svg viewBox="0 0 260 35" aria-hidden="true">{LP}</svg><b>Intelligence</b></div><div class="bd bd3">Sistemi aziendali</div></div>'''
    return sec(bg,hdA(P_LAB,P_TIT,P_TX)+f'<div class="blk">{bands}</div>'+pcols())
def P_center(bg):
    cards=''.join(f'<div class="c-4 pcc rv">{ico(k)}<h3>{h}</h3><p class="txt s">{x}</p></div>' for h,x,k in P_IT)
    return sec(bg,logos('ctr rv')+hdC(P_LAB,P_TIT,P_TX)+f'<div class="g blk gcards">{cards}</div>')
def P_sticky(bg):
    cards=''.join(f'<div class="lv lt rv">{ico(k)}<h3>{h}</h3><p class="txt s">{x}</p></div>' for h,x,k in P_IT)
    return sec(bg,f'<div class="g spl"><div class="c-5 stick"><p class="lab rv">{P_LAB}</p><h2 class="rv">{P_TIT}</h2><p class="txt rv">{P_TX}</p>{logos("rv sm")}</div><div class="c-6 c-off2 vstack">{cards}</div></div>')
def P_lit(bg):
    return sec(bg,f'<p class="lab rv">{P_LAB}</p><h2 class="rv w9">{P_TIT}</h2>{logos("rv")}<p class="lit i-lit">{P_TX}</p>'+pcols('p3'))

# ---------------- 4 ADOZIONE
def anote(): return f'<p class="anote rv">{A_NOTE}</p>'
def A_stair(bg):
    t=''.join(f'<div class="st st{i} rv" style="--h:{300+i*70}px">{ico(k)}<div><p class="lab">{n}</p><h3>{h}</h3><p class="txt s">{x}</p></div></div>' for i,(n,h,x,k) in enumerate(A_IT))
    return sec(bg,hdA(A_LAB,A_TIT,A_TX)+f'<div class="stair blk">{t}</div>'+anote())
def A_rows(bg):
    t=''.join(f'<div class="arow g rv"><p class="an c-1">0{i+1}</p><p class="anm c-4">{n}</p><div class="c-6 c-off4"><h3>{h}</h3><p class="txt s">{x}</p></div></div>' for i,(n,h,x,k) in enumerate(A_IT))
    return sec(bg,hdL(A_LAB,A_TIT,A_TX)+f'<div class="arows blk">{t}</div>'+anote())
def A_cards(bg):
    t=''.join(f'<div class="c-4 pcc rv">{ico(k)}<p class="lab">{n}</p><h3>{h}</h3><p class="txt s">{x}</p></div>' for n,h,x,k in A_IT)
    return sec(bg,hdA(A_LAB,A_TIT,A_TX)+f'<div class="g blk gcards">{t}</div>'+anote())
def A_stack(bg):
    cls=['lt','sg','dk']
    st=''.join(f'<div class="stk {cls[i]}" style="--n:{i}">{ico(k)}<div><p class="lab">0{i+1} · {n}</p><h3>{h}</h3><p class="txt">{x}</p></div></div>' for i,(n,h,x,k) in enumerate(A_IT))
    return sec(bg,hdC(A_LAB,A_TIT,A_TX)+f'<div class="stks blk">{st}</div>'+anote())

# ---------------- 5 MODELLO OPERATIVO
def O_cols(bg):
    t=''.join(f'<div class="c-4 rv">{ico(k)}<h3>{h}</h3><p class="txt s">{x}</p></div>' for h,x,k in O_IT)
    return sec(bg,hdA(O_LAB,O_TIT,O_TX)+f'<div class="g p3 blk">{t}</div>')
def O_statement(bg):
    t=''.join(f'<div class="orow rv">{ico(k)}<div><h3>{h}</h3><p class="txt s">{x}</p></div></div>' for h,x,k in O_IT)
    return sec(bg,f'<div class="g spl"><div class="c-6 stick"><p class="lab rv">{O_LAB}</p><h2 class="rv">{O_TIT}</h2><p class="txt rv">{O_TX}</p></div><div class="c-5 c-off2 orows">{t}</div></div>')
def O_panel(bg):
    t=''.join(f'<div class="c-4 prow">{ico(k)}<h3>{h}</h3><p class="txt s">{x}</p></div>' for h,x,k in O_IT)
    return sec(bg,f'<div class="panel rv">'+hdA(O_LAB,O_TIT,O_TX)+f'<div class="g blk pg">{t}</div></div>')
def O_badge(bg):
    txt="Aggiornamento continuo · Nuove applicazioni · Competenze dedicate · "
    t=''.join(f'<div class="c-4 pcc sgc rv">{ico(k)}<h3>{h}</h3><p class="txt s">{x}</p></div>' for h,x,k in O_IT)
    b=f'<div class="bdg2 rv"><svg viewBox="0 0 200 200"><defs><path id="cp2" d="M100,100 m-78,0 a78,78 0 1,1 156,0 a78,78 0 1,1 -156,0"/></defs><text><textPath href="#cp2">{txt}</textPath></text></svg><svg class="bl0" viewBox="0 0 260 35">{LP}</svg></div>'
    return sec(bg,f'<div class="obg">{hdC(O_LAB,O_TIT,O_TX)}{b}</div><div class="g blk gcards">{t}</div>')

# ---------------- 6 CLIENTI (segnaposto)
PH='<span class="phn">Segnaposto: loghi autorizzati e case study da inserire</span>'
def case(st,c=''): return f'<div class="case {c} rv"><p class="lab">Case study · {st}</p><h3>Titolo del progetto</h3><p class="txt s">Settore, attività coinvolte e risultato.</p></div>'
def C_grid(bg):
    tiles=''.join('<div class="lg rv">Logo cliente</div>' for _ in range(8))
    return sec(bg,hdA(C_LAB,C_TIT,C_TX)+f'<div class="lgs blk">{tiles}</div><div class="g2 cs">{case("operativo")}{case("in corso")}</div>{PH}')
def C_marquee(bg):
    n=''.join('<span>Logo cliente</span>' for _ in range(8))
    return sec(bg,hdC(C_LAB,C_TIT,C_TX)+f'</div><div class="mq blk"><div class="mqi">{n}{n}</div></div><div class="w"><div class="g2 cs">{case("operativo")}{case("in corso")}</div>{PH}')
def C_cases(bg):
    return sec(bg,hdL(C_LAB,C_TIT,C_TX)+f'<div class="g3 blk">{case("operativo","tall")}{case("operativo","tall")}{case("in corso","tall")}</div>{PH}')

# ---------------- CHIUSURA
def F_center(bg): return f'<section class="sec {bg} cls"><div class="w"><p class="lab rv">Il primo passo</p><h2 class="rv">{F_TIT}</h2><p class="txt rv">{F_TX}</p><div class="rv">{BTN}</div></div></section>'
def F_night(bg): return f'<section class="sec night cls2"><div class="bl b1"></div><div class="grain"></div><div class="w g"><h2 class="c-8 rv">{F_TIT}</h2><div class="c-4 c-endb rv"><p class="txt">{F_TX}</p>{BTN}</div></div></section>'
def F_split(bg): return f'<section class="sec {bg} cls3"><div class="w g"><h2 class="c-7 rv">{F_TIT}</h2><div class="c-side rv"><p class="txt">{F_TX}</p>{BTN}</div></div></section>'

FOOT=f'''<footer class="foot"><div class="w"><div class="g fgrid"><div>{BRAND}</div><div><b>Sede</b>The Social Hub<br>Via dello Scalo San Lorenzo 10, Roma</div><div><b>Contatti</b>info@developermood.com</div><div><b>Esplora</b>Il modello<br>Piattaforma<br>Clienti</div></div><div class="legal"><span>Dmood S.r.l. · P.IVA 17789571001</span><span>Privacy · Cookie</span></div></div></footer>'''

V=[
("Aurora e tessere","Hero con aloni. Box micro/macro, tessere salvia sul verde, fasce modelli → Intelligence → sistemi, scala di colore sui livelli, colonne sul verde, griglia di loghi.",
 [H_aurora,(M_box,'paper'),(I_tiles,'night'),(P_band,'s-lp'),(A_stair,'paper'),(O_cols,'night'),(C_grid,'s-dp'),(F_center,'paper')]),
("Centrata e strati","Hero centrata con badge. Definizione che si accende, strumenti come strati che si allargano dalla persona all'azienda, perché centrato, card dei livelli, team a lato, nastro di loghi.",
 [H_center,(M_lit,'s-lp'),(I_layers,'night'),(P_center,'paper'),(A_cards,'s-dp'),(O_statement,'night'),(C_marquee,'paper'),(F_split,'s-dp')]),
("Tre impegni e card impilate","Hero che divide il testo nei tre impegni. Benefici in card impilate, strumenti in righe, perché che si accende, livelli impilati, badge del team, case study.",
 [H_tre,(M_stack,'paper'),(I_rows,'night'),(P_lit,'s-dp'),(A_stack,'paper'),(O_badge,'night'),(C_cases,'s-lp'),(F_split,'s-dp')]),
("Titolo gigante e griglia","Hero con titolo grande. Modello con titolo fisso a sinistra, strumenti in griglia 2×2 numerata, fasce sul verde, scala dei livelli, pannello bianco del team, nastro di loghi sul verde.",
 [H_giant,(M_split,'paper'),(I_grid,'s-dp'),(P_band,'night'),(A_stair,'paper'),(O_panel,'s-dp'),(C_marquee,'night'),(F_center,'paper')]),
("Punti e righe","Hero con griglia di punti. Box micro/macro su carta chiara, strumenti impilati sul verde, perché centrato, livelli in righe grandi sul verde, team a lato, griglia di loghi.",
 [H_punti,(M_box,'s-lp'),(I_stack,'night'),(P_center,'paper'),(A_rows,'night'),(O_statement,'paper'),(C_grid,'s-dp'),(F_night,'night')]),
("Aurora e strati","Hero con aloni. Modello con titolo fisso, strati degli strumenti, perché con domanda fissa a sinistra, card dei livelli, colonne del team sul verde, case study.",
 [H_aurora,(M_split,'s-lp'),(I_layers,'night'),(P_sticky,'paper'),(A_cards,'s-dp'),(O_cols,'night'),(C_cases,'paper'),(F_night,'night')]),
("Centrata e impilata","Hero centrata con badge. Benefici impilati, tessere salvia, perché che si accende, livelli impilati, badge del team, griglia di loghi.",
 [H_center,(M_stack,'paper'),(I_tiles,'night'),(P_lit,'s-lp'),(A_stack,'s-dp'),(O_badge,'night'),(C_grid,'paper'),(F_split,'s-dp')]),
("Tre impegni e fasce","Hero con i tre impegni. Box micro/macro, strumenti in righe su carta scura, fasce sul verde, livelli in righe, pannello del team, nastro sul verde.",
 [H_tre,(M_box,'paper'),(I_rows,'s-dp'),(P_band,'night'),(A_rows,'s-lp'),(O_panel,'paper'),(C_marquee,'night'),(F_center,'paper')]),
("Titolo gigante e definizione","Hero con titolo grande. Definizione che si accende, strumenti impilati, perché centrato su carta scura, scala dei livelli, team a lato sul verde, case study.",
 [H_giant,(M_lit,'paper'),(I_stack,'night'),(P_center,'s-dp'),(A_stair,'paper'),(O_statement,'night'),(C_cases,'s-lp'),(F_split,'s-dp')]),
("Punti e domanda fissa","Hero con griglia di punti. Modello con titolo fisso, tessere salvia, perché con domanda fissa, card dei livelli, badge del team, nastro di loghi.",
 [H_punti,(M_split,'paper'),(I_tiles,'night'),(P_sticky,'s-lp'),(A_cards,'s-dp'),(O_badge,'night'),(C_marquee,'paper'),(F_night,'night')]),
]
def page(parts):
    out=parts[0]()
    for f,bg in parts[1:]: out+=f(bg)
    return out
VARS=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{page(p)}</div>' for i,(_,_,p) in enumerate(V))
META=json.dumps([[n,d] for n,d,_ in V],ensure_ascii=False)
D=os.path.dirname(os.path.abspath(__file__))
css=open(os.path.join(D,'style.css')).read();js=open(os.path.join(D,'script.js')).read().replace('__META__',META)
html=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · Home, 10 alternative grafiche</title>
<meta name="claude:search" content="Dieci alternative grafiche della homepage Dmood con il copy definitivo di Fabio, da votare.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<main>{VARS}</main>
{FOOT}
<div class="vb" id="vb"><div class="ar"><button class="pv" type="button" aria-label="Versione precedente">←</button><button class="nx" type="button" aria-label="Versione successiva">→</button></div><div class="nm"><b></b><small>Caricamento dei voti…</small></div><div class="vt2"><button type="button" data-vv="like">👍</button><button type="button" data-vv="no">👎</button><button class="ntb" type="button">Nota</button></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>
<script>{js}</script></body></html>'''
open(os.path.join(D,'index.html'),'w').write(html)
print(len(html))
