import os,json
D=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(D,'build.py')).read()
exec(src[:src.index('V=[')])
NUMS=[('+25%','di risultati di business per le aziende AI First entro il 2028.','Gartner, 2025'),('60%',"del tempo di lavoro va nel coordinamento: è lo spazio in cui interviene l'AI.",'Asana, Anatomy of Work Index')]
NLAB='<p class="lab">I numeri</p>'
NIN="Un'azienda AI First può ottenere grandi risultati."
def nitems(c=''): return ''.join(f'<div class="ni {c}"><p class="num">{n}</p><p class="txt s">{t}</p><p class="src">Fonte: {f}</p></div>' for n,t,f in NUMS)
def nblock(cls): return f'<div class="nb {cls} rv">{NLAB}<p class="nin">{NIN}</p><div class="nrow">{nitems()}</div></div>'
def benef(c=''): return f'<p class="lab blk rv {c}">{M_BLAB}</p>'
B2=lambda: f'<div class="g2">{box(M_MI,"lt")}{box(M_MA,"dk")}</div>'
def M_box(bg): return sec(bg,hdA(M_LAB,M_TIT,M_TX)+benef()+B2()+nblock('sgb2'))
def M_lit(bg):
    cols=''.join(f'<div class="rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{x}</p></div>' for l,t,x,k in (M_MI,M_MA))
    return sec(bg,f'<p class="lab rv">{M_LAB}</p><h2 class="rv w9">{M_TIT}</h2><p class="lit i-lit">{M_TX}</p>'+benef()+f'<div class="cols2">{cols}</div>'+nblock('dkb2'))
def M_stack(bg):
    st=''.join(f'<div class="stk {c}" style="--n:{i}">{ico(it[3])}<div><p class="lab">{it[0]}</p><h3>{it[1]}</h3><p class="txt">{it[2]}</p></div></div>' for i,(it,c) in enumerate([(M_MI,'lt'),(M_MA,'dk')]))
    st+=f'<div class="stk sg stkn" style="--n:2"><div>{NLAB}<h3>{NIN}</h3></div><div class="nrow">{nitems()}</div></div>'
    return sec(bg,hdA(M_LAB,M_TIT,M_TX)+benef()+f'<div class="stks">{st}</div>')
def M_split(bg):
    right=f'<p class="lab">{M_BLAB}</p>'+box(M_MI,'lt')+box(M_MA,'dk')+nblock('sgc2b')
    return sec(bg,f'<div class="g spl"><div class="c-5 stick"><p class="lab rv">{M_LAB}</p><h2 class="rv">{M_TIT}</h2><p class="txt rv">{M_TX}</p></div><div class="c-6 c-off2 vstack">{right}</div></div>')
def M_center(bg): return sec(bg,hdC(M_LAB,M_TIT,M_TX)+benef('ctrl')+B2()+nblock('ctrn'))
def M_side(bg):
    return sec(bg,hdA(M_LAB,M_TIT,M_TX)+benef()+f'<div class="g sd"><div class="c-7 sdl">{box(M_MI,"lt")}{box(M_MA,"dk")}</div><div class="c-5 sdr lv sgc rv">{NLAB}<p class="nin">{NIN}</p><div class="ncol">{nitems()}</div></div></div>')
def M_rows(bg):
    r=''.join(f'<div class="row g rv"><div class="c-4">{ico(k)}<p class="lab">{l}</p></div><h3 class="c-4 rh">{t}</h3><p class="txt s c-4">{x}</p></div>' for l,t,x,k in (M_MI,M_MA))
    return sec(bg,hdL(M_LAB,M_TIT,M_TX)+benef()+f'<div class="rows">{r}</div>'+nblock('dkb2'))
def M_layers(bg):
    return sec(bg,hdA(M_LAB,M_TIT,M_TX)+benef()+f'<div class="lyw"><div class="g2 lyt">{box(M_MI,"lt")}{box(M_MA,"dk")}</div><div class="lyb rv">{NLAB}<p class="nin">{NIN}</p><div class="nrow">{nitems()}</div></div></div>')
def M_one(bg):
    half=lambda it,c:f'<div class="oh {c}">{ico(it[3])}<p class="lab">{it[0]}</p><h3>{it[1]}</h3><p class="txt s">{it[2]}</p></div>'
    return sec(bg,hdL(M_LAB,M_TIT,M_TX)+benef()+f'<div class="one rv">{half(M_MI,"lt")}{half(M_MA,"dk")}</div>'+nblock('lined'))
def M_hl(bg):
    tx=M_TX.replace("va oltre la produttività individuale: migliora il modo in cui l'intera azienda lavora",'<mark class="hl">va oltre la produttività individuale: migliora il modo in cui l\'intera azienda lavora</mark>')
    c=lambda it,cl:f'<div class="pcc {cl} rv" style="min-height:420px">{ico(it[3])}<p class="lab">{it[0]}</p><h3 class="xl3">{it[1]}</h3><p class="txt s">{it[2]}</p></div>'
    return sec(bg,f'<div class="g hd"><p class="lab c-12 rv">{M_LAB}</p><h2 class="c-7 rv">{M_TIT}</h2><div class="c-side rv"><p class="txt hlt">{tx}</p></div></div>'+benef()+f'<div class="g2">{c(M_MI,"wc")}{c(M_MA,"dkc")}</div>'+nblock('big'))
MCSS=r"""
.num{margin:0;font-size:clamp(60px,7vw,108px);font-weight:600;letter-spacing:-.075em;line-height:.9}.src{margin:10px 0 0;font-size:12px;opacity:.45}
.nin{font-size:var(--t-3);font-weight:600;letter-spacing:-.03em;line-height:1.15;margin:0 0 28px;max-width:20em}
.nb{margin-top:var(--blk)}.nrow{display:grid;grid-template-columns:1fr 1fr;gap:var(--gut) 60px}.ni{border-top:1px solid var(--line);padding-top:24px}
.nb.sgb2{margin-top:var(--gut);background:#D5DECB;color:var(--k);border-radius:var(--r);padding:var(--pad)}.sgb2 .ni{border-color:rgba(14,26,18,.18)}
.nb.dkb2{background:var(--k);color:var(--ink);border-radius:var(--r);padding:var(--pad);--line:rgba(238,242,234,.16)}
.nb.sgc2b{margin-top:0;background:#D5DECB;color:var(--k);border-radius:var(--r);padding:var(--pad)}.sgc2b .nrow{grid-template-columns:1fr}
.nb.ctrn{text-align:center;max-width:900px;margin-left:auto;margin-right:auto}.ctrn .nin{margin-left:auto;margin-right:auto}
.ncol{display:flex;flex-direction:column;gap:28px}.sdr .nin{margin-bottom:auto;padding-bottom:28px}.sdr{justify-content:flex-start!important}
.lyb .nrow{max-width:none}
.stkn{grid-template-columns:1fr 1.3fr!important;align-content:stretch!important}.stkn h3{font-size:var(--t-3)!important}
.nb.big .num{font-size:clamp(80px,11vw,170px)}
@media(max-width:860px){.nrow,.stkn{grid-template-columns:1fr!important}}
.ctrl{text-align:center}.apc{max-width:820px;margin:var(--blk) auto 0;text-align:center;border-top:1px solid var(--line);padding-top:40px}.apc h3{font-size:var(--t-3x);margin-bottom:18px}.apc .txt{margin:0 auto}
.sd{row-gap:var(--gut);align-items:stretch}.sdl{display:flex;flex-direction:column;gap:var(--gut)}.sdr{display:flex;flex-direction:column;justify-content:flex-end}.sdr h3{font-size:var(--t-3x)!important;margin-bottom:8px}
.rows .rh{font-size:clamp(26px,2.6vw,38px)}.rows .row .ic{margin-bottom:16px}
.lyw{position:relative}.lyt{position:relative;z-index:2;padding:0 clamp(16px,3vw,48px)}.lyt .lv{box-shadow:0 30px 60px -30px rgba(14,26,18,.35)}
.lyb{background:#D5DECB;color:var(--k);border-radius:calc(var(--r) + 8px);margin-top:-90px;padding:calc(90px + var(--pad)) var(--pad) var(--pad)}.lyb h3{font-size:clamp(26px,2.6vw,38px)}.lyb .g{align-items:end}
.one{display:grid;grid-template-columns:1fr 1fr;border-radius:calc(var(--r) + 8px);overflow:hidden}.oh{padding:clamp(32px,4vw,64px);min-height:440px;display:flex;flex-direction:column}.oh .ic{margin-bottom:auto}.oh .lab{margin-top:48px}
.oh.lt{background:#fff;color:var(--k)}.oh.dk{background:var(--k);color:var(--ink)}.oh.dk .ic{background:#1F3526;color:var(--ink)}.oh h3{font-size:var(--t-3x)}
.apl{margin-top:var(--blk);border-top:1px solid var(--line);padding-top:40px;align-items:end}.apl h3{font-size:clamp(26px,2.6vw,38px)}
.hl{background:linear-gradient(#D5DECB,#D5DECB) no-repeat 0 85%/0% 40%;color:inherit;transition:background-size 1.8s var(--ease) .5s}.in .hl,.rv.in .hl{background-size:100% 40%}.hlt{opacity:.85}
.pcc.wc{background:#fff}.pcc.dkc{background:var(--k);color:var(--ink)}.pcc.dkc .ic{background:#1F3526;color:var(--ink)}.xl3{font-size:var(--t-3x)!important;margin-top:0!important}
.paper .ap.dkb,.s-lp .ap.dkb,.s-dp .ap.dkb{margin-top:var(--blk)}
@media(max-width:860px){.one{grid-template-columns:1fr}.oh{min-height:0}.lyt{padding:0}.lyb{margin-top:-60px;padding-top:calc(60px + var(--pad))}}
"""
V2=[
("Box e fascia salvia","Intestazione con testo a lato, due box affiancati (micro bianco, macro verde) e numeri in una fascia salvia.",M_box,'paper'),
("Definizione che si accende","Il testo di definizione si accende parola per parola con lo scroll; benefici in due colonne con filetto, numeri in un pannello scuro.",M_lit,'s-lp'),
("Card impilate","I due benefici e i numeri sono tre card che si impilano scorrendo.",M_stack,'paper'),
("Titolo fisso a sinistra","Titolo e testo restano fermi a sinistra mentre a destra scorrono benefici e numeri.",M_split,'s-lp'),
("Centrata","Intestazione centrata, box affiancati e numeri centrati sotto un filetto.",M_center,'paper'),
("Numeri a lato","I due box in colonna a sinistra, i numeri in una card salvia alta a destra.",M_side,'s-dp'),
("Righe","Titolo largo, benefici in due righe su tre colonne (livello, beneficio, descrizione), numeri in pannello scuro.",M_rows,'paper'),
("Strati","I due box poggiano sopra una base salvia che contiene i numeri.",M_layers,'s-lp'),
("Pannello unico","Un solo pannello diviso a metà, bianco e verde; numeri in due colonne sotto un filetto.",M_one,'paper'),
("Evidenziatore","Nel testo si evidenzia con lo scroll la frase chiave sul valore per l'intera azienda; card alte e numeri molto grandi.",M_hl,'s-dp'),
]
VARS=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{H_aurora()}{f(bg)}</div>' for i,(_,_,f,bg) in enumerate(V2))
META=json.dumps([[n,d] for n,d,_,_ in V2],ensure_ascii=False)
css=open(os.path.join(D,'style.css')).read()+MCSS
js=open(os.path.join(D,'script.js')).read().replace('__META__',META).replace("home-v1/","modello-v9/")
js=js.replace("const top=()=>scrollTo({top:0,behavior:'instant'});","const top=()=>{const s=document.querySelector('.vr.on section.sec');if(s)s.scrollIntoView({behavior:'instant'})};")
html=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · Il modello AI First, 10 alternative</title>
<meta name="claude:search" content="Dieci alternative grafiche della sezione Il modello AI First, sotto la hero scelta, da votare.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<main>{VARS}</main>
{FOOT}
<div class="vb" id="vb"><div class="ar"><button class="pv" type="button" aria-label="Versione precedente">←</button><button class="nx" type="button" aria-label="Versione successiva">→</button></div><div class="nm"><b></b><small>Caricamento dei voti…</small></div><div class="vt2"><button type="button" data-vv="like">👍</button><button type="button" data-vv="no">👎</button><button class="ntb" type="button">Nota</button></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>
<script>{js}</script></body></html>'''
os.makedirs('/home/user/mod10',exist_ok=True)
open('/home/user/mod10/index.html','w').write(html)
print(len(html),js.count('modello-v8'),'scrollIntoView' in js)
