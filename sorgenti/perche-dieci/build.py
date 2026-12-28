# Perché Dmood Intelligence: 10 alternative (Fabio, 2026-12-14). Mostrare la domanda
# "perché non usare direttamente i provider" e rendere la sezione un continuum di Dmood Intelligence,
# su un verde più chiaro. Sequenza: hero, Il modello, Intelligence (verdone), prova, resto del sito.
import os,json
OUT=os.path.dirname(os.path.abspath(__file__))
SF=os.path.join(OUT,'..','sito-finale','build.py')
g2={'__file__':SF,'__name__':'lib'}
exec(open(SF).read(),g2)
G=g2['G'];css=g2['css'];T=G['tools']
ico=G['ico'];logos=G['logos'];LP=G['LP'];P_IT=G['P_IT'];LAB=G['P_LAB'];A=G['P_TIT'];TX=G['P_TX']
Q="Perché non usare direttamente i provider?"  # Fabio 2026-12-14: niente titolo-risposta, sotto la domanda i 3 loghi
def S(inner,c=''): return f'<section class="sec night pq {c}"><div class="w">{inner}</div></section>'
def side(): return f'<p class="txt">{TX}</p>'
def QL(c='c-7'): return f'<div class="{c} qb rv"><h2>{Q}</h2>{logos("ql")}</div>'
def hdQ(): return f'<div class="g hd"><p class="lab c-12 rv">{LAB}</p>{QL()}<div class="c-side rv">{side()}</div></div>'
def cols(): return '<div class="g p3 blk">'+''.join(f'<div class="c-4 rv">{ico(k)}<h3>{h}</h3><p class="txt s">{x}</p></div>' for h,x,k in P_IT)+'</div>'
def V1():
    return S(f'<div class="g hd"><p class="lab c-12 rv">{LAB}</p>{QL("c-8")}</div><div class="g blk ansr"><p class="c-8 rv bt">{TX}</p></div>'+cols())
def V2():
    cards=f'<div class="lv rv"><p class="bt">{TX}</p></div>'+''.join(f'<div class="lv rv">{ico(k)}<h3>{h}</h3><p class="txt s">{x}</p></div>' for h,x,k in P_IT)
    return S(f'<div class="g spl"><div class="c-5 stick"><p class="lab rv">{LAB}</p><h2 class="rv">{Q}</h2>{logos("rv ql")}</div><div class="c-6 c-off2 vstack">{cards}</div></div>')
CMP=[("Modelli","Lo stesso modello per tutte le attività.","Il modello più adatto per ogni attività."),
     ("Conoscenza","Contesto da fornire a ogni richiesta.","Informazioni, regole e criteri aziendali sempre disponibili."),
     ("Controllo","Accessi e costi gestiti persona per persona.","Accessi, dati e costi governati da un unico punto.")]
def V3():
    rows=''.join(f'<div class="cr"><p class="lab">{n}</p><p class="cl">{a}</p><p class="cd">{b}</p></div>' for n,a,b in CMP)
    head=f'<div class="cr ch"><span></span><div><p class="lab">Il singolo provider</p></div><div class="wmm"><svg viewBox="0 0 260 35" aria-hidden="true">{LP}</svg><b>Intelligence</b></div></div>'
    return S(f'<div class="g hd"><p class="lab c-12 rv">{LAB}</p>{QL()}<div class="c-side rv"><p class="txt">{TX}</p></div></div><div class="cmp blk rv">{head}{rows}</div>')
def V4():
    rows=''.join(f'<div class="row g rv"><div class="c-4">{ico(k)}<p class="rn">{h}</p></div><div class="c-7 c-off3"><p class="txt s">{x}</p></div></div>' for h,x,k in P_IT)
    return S(f'<p class="lab rv">{LAB}</p><div class="qb rv"><h2 class="w12">{Q}</h2>{logos("ql")}</div><p class="lit i-lit">{TX}</p><div class="rows blk">{rows}</div>')
def V5():
    st=''.join(f'<div class="stk" style="--n:{i}">{ico(k)}<div><h3>{h}</h3><p class="txt">{x}</p></div></div>' for i,(h,x,k) in enumerate(P_IT))
    return S(hdQ()+f'<div class="stks blk">{st}</div>')
BIG=[("Il modello più adatto per ogni attività.",0),("Le regole dell'azienda in ogni risposta.",1),("Un unico punto di controllo.",2)]
def V6():
    r=''.join(f'<div class="bgl g rv"><p class="c-7 bgt">{t}</p><div class="c-4 c-endb"><p class="lab">{P_IT[i][0]}</p><p class="txt s">{P_IT[i][1]}</p></div></div>' for t,i in BIG)
    return S(hdQ()+f'<div class="blk bgls">{r}</div>')
def V7():
    t=''.join(f'<div class="pc rv">{ico(k)}<h3>{h}</h3><p class="txt s">{x}</p></div>' for h,x,k in P_IT)
    return S(hdQ()+f'<div class="ipanel blk rv"><div class="ptop"><div class="wm2"><svg viewBox="0 0 260 35" aria-hidden="true">{LP}</svg><b>Intelligence</b></div></div><div class="pc3">{t}</div></div>')
def V8():
    t=''.join(f'<div class="tl rv">{ico(k)}<div><h3 class="tn">{h}</h3><p class="td">{x}</p></div></div>' for h,x,k in P_IT)
    return S(hdQ()+f'<div class="t3 blk">{t}</div>')
def V9():
    return S(f'<p class="lab rv">{LAB}</p><div class="qb rv"><h2 class="qg">{Q}</h2>{logos("ql")}</div><div class="g blk"><p class="c-8 rv bt">{TX}</p></div>'+cols())
def V10():
    tabs=''.join(f'<button type="button" class="tb{" on" if i==0 else ""}" data-i="{i}">{ico(k)}<span>{h}</span></button>' for i,(h,x,k) in enumerate(P_IT))
    pans=''.join(f'<div class="tp{" on" if i==0 else ""}" data-i="{i}"><p class="lab">0{i+1} / 03</p><p class="tpx">{x}</p></div>' for i,(h,x,k) in enumerate(P_IT))
    return S(hdQ()+f'<div class="g blk tabs rv"><div class="c-4 tbl">{tabs}</div><div class="c-off3 tpp lv">{pans}</div></div>')
V=[("Domanda e risposta","La domanda con i loghi sotto, poi il testo in grande e i tre motivi in colonne aperte.",V1),
("Domanda fissa a sinistra","La domanda resta ferma a sinistra mentre a destra scorrono il testo e i tre motivi.",V2),
("Confronto","La domanda con i loghi; sotto, un confronto riga per riga tra il modello da solo e Dmood Intelligence.",V3),
("Risposta che si accende","Il testo si accende parola per parola scorrendo; i motivi in righe con filetti.",V4),
("Card impilate","Intestazione con la domanda; i tre motivi come card che si impilano scorrendo.",V5),
("Una frase per motivo","Ogni motivo diventa una frase grande, con il dettaglio piccolo a lato.",V6),
("Pannello unico","Un solo pannello: il marchio Dmood Intelligence, i tre motivi divisi da filetti.",V7),
("Tessere come gli strumenti","Tre tessere alte come quelle di Dmood Intelligence, per continuità con la sezione sopra.",V8),
("Domanda gigante","La domanda a tutta larghezza; il testo sotto, poi i tre motivi.",V9),
("Schede","I tre motivi come schede a sinistra; il dettaglio di quella attiva a destra, scorrono da sole.",V10)]
EXTRA=r'''
/* Perché: continuum di Dmood Intelligence, verde più chiaro */
body.vd .night.pq{background:linear-gradient(#0E1A12,#16301F 420px)!important;padding-top:calc(var(--sec)*.4);--line:rgba(238,242,234,.15);--mute:#A3B5A6}
body.vd .night.pq :is(.lv,.stk,.tl,.ipanel){background:#1D3A27!important}
body.vd .night.pq .ic{background:#27492F!important}
body.vd .night.pq .txt,body.vd .night.pq .td{color:#A3B5A6}
.pq .aw{color:var(--ink);font-weight:600}
.pq .qm{max-width:16em;color:var(--ink)}
.pq .xl{font-size:var(--t-3x);letter-spacing:-.045em;line-height:1.08}
.pq .ansr{align-items:end;border-top:1px solid var(--line);padding-top:var(--blk)}
.pq .pv3.sm{margin-top:var(--blk)}
.pq .qln{margin:0 0 20px;font-size:var(--t-3);font-weight:500;letter-spacing:-.02em;color:var(--lime)}
.cmp{border-top:1px solid var(--line)}.cr{display:grid;grid-template-columns:1.1fr 2fr 2fr;gap:40px;padding:30px 0;border-bottom:1px solid var(--line);align-items:center}
.cr .lab{margin:0}.cl{margin:0;color:var(--mute);font-size:var(--t-b)}.cd{margin:0;font-size:clamp(20px,1.7vw,26px);font-weight:600;letter-spacing:-.03em;line-height:1.2}
.ch .pv3{gap:22px}.ch .pv3 span{font-size:15px}.wmm{display:flex;align-items:center;gap:10px}.wmm svg{width:120px;height:16px;color:var(--ink)}.wmm b{font-size:18px}
.w12{max-width:16em}
.pq .rows .row .rn{margin-top:4px}
.bgls .bgl{border-top:1px solid var(--line);padding:44px 0;align-items:end}.bgls .bgl:last-child{border-bottom:1px solid var(--line)}
.bgt{margin:0;font-size:clamp(30px,3.6vw,54px);font-weight:600;letter-spacing:-.055em;line-height:1.04}
.ptop{display:flex;justify-content:space-between;align-items:flex-end;gap:32px;padding-bottom:36px;border-bottom:1px solid var(--line)}.ptop .pv3{margin-top:4px}
.wm2{display:flex;align-items:center;gap:12px}.wm2 svg{height:24px;width:178px;color:var(--ink)}.wm2 b{font-size:26px;font-weight:600;letter-spacing:-.03em}
.pc3{display:grid;grid-template-columns:repeat(3,1fr)}.pc3 .pc h3{font-size:clamp(22px,1.9vw,28px)}
.t3{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gut)}.t3 .tl{min-height:420px}.t3 .tn{white-space:normal!important}
.qg{font-size:clamp(46px,6.4vw,104px);max-width:13em;letter-spacing:-.065em}
.tabs{align-items:stretch}.tbl{display:flex;flex-direction:column;gap:10px}
.tb{all:unset;cursor:pointer;display:flex;align-items:center;gap:18px;padding:18px 20px;border-radius:var(--r);border:1px solid var(--line);font-size:clamp(19px,1.6vw,24px);font-weight:600;letter-spacing:-.03em;opacity:.55;transition:opacity .4s,background .4s}
.tb .ic{margin:0;width:44px;height:44px}.tb.on{opacity:1;background:#1D3A27;border-color:transparent}.tb:focus-visible{outline:2px solid var(--lime)}
.tpp{grid-column:6/span 7!important;position:relative;min-height:300px;display:grid}
.tp{grid-area:1/1;opacity:0;transition:opacity .6s;display:flex;flex-direction:column;justify-content:space-between;pointer-events:none}.tp.on{opacity:1;pointer-events:auto}
.tpx{margin:0;font-size:var(--t-3);font-weight:500;letter-spacing:-.025em;line-height:1.25;max-width:22em;color:var(--ink)}
@media(max-width:860px){.cr{grid-template-columns:1fr;gap:10px}.ch{display:none}.ptop{flex-direction:column;align-items:flex-start}.pc3,.t3{grid-template-columns:1fr}.pc3 .pc{border-left:0;border-top:1px solid var(--line);padding:28px 0}.t3 .tl{min-height:0;gap:24px}.tpp{grid-column:1/-1!important;margin-top:20px}}

.pq .qb h2{margin:0}.pq .pv3.ql{margin-top:28px;gap:32px}.pq .pv3.ql span{opacity:.85;color:var(--ink)}
.pq .bt{margin:0;font-size:var(--t-3);font-weight:500;letter-spacing:-.025em;line-height:1.3;color:var(--ink);max-width:28em}
.pq .lv .bt{font-size:clamp(20px,1.7vw,26px)}
main>div:first-child>section:last-child{padding-bottom:calc(var(--sec)*.5)}
body.vd .vb{background:rgba(10,20,13,.92)!important}
'''
css+=EXTRA
TOP=G['H_aurora']()+G['M_box']('paper')+T(G['I_tiles']('night'))
REST=G['A_stack']('night')+G['O_panel']('paper')+G['C_marquee']('night')+G['F_night']('night')
VARS=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{f()}</div>' for i,(_,_,f) in enumerate(V))
META=json.dumps([[n,d] for n,d,_ in V],ensure_ascii=False)
HD=os.path.join(OUT,'..','home-dieci')
js=open(os.path.join(HD,'script.js')).read().replace('__META__',META).replace("home-v1/","perche-v1/")
js=js.replace("const top=()=>scrollTo({top:0,behavior:'instant'});","const top=()=>{const s=document.querySelector('.tgt');if(s)s.scrollIntoView({behavior:'instant'})};")
js+=r"""
{const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const io2=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io2.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('main>:not(.vr) .rv').forEach(r=>motion?io2.observe(r):r.classList.add('in'));
document.addEventListener('click',e=>{const b=e.target.closest('.more');if(b){const o=b.parentElement.classList.toggle('open');b.setAttribute('aria-expanded',o)}
 const t=e.target.closest('.tb');if(t){selT(t.closest('.tabs'),+t.dataset.i);t.closest('.tabs').dataset.hold=1}});
const selT=(w,i)=>{w.querySelectorAll('.tb').forEach(x=>x.classList.toggle('on',+x.dataset.i===i));w.querySelectorAll('.tp').forEach(x=>x.classList.toggle('on',+x.dataset.i===i))};
if(motion)setInterval(()=>document.querySelectorAll('.vr.on .tabs:not([data-hold])').forEach(w=>{const c=+w.querySelector('.tb.on').dataset.i;selT(w,(c+1)%3)}),6000);}
"""
html=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · Perché Dmood Intelligence, 10 alternative</title>
<meta name="claude:search" content="Dieci alternative della sezione Perché Dmood Intelligence della homepage Dmood, in verde scuro come continuazione della sezione sopra. La domanda sul perché non usare direttamente ChatGPT, Claude o Gemini è in vista; si scorrono e si votano dalla barra in basso.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{css}</style></head><body class="vd">
<main><div>{TOP}</div><div class="tgt"></div>{VARS}<div>{REST}</div></main>
{G['FOOT']}
<div class="vb" id="vb"><div class="ar"><button class="pv" type="button" aria-label="Versione precedente">←</button><button class="nx" type="button" aria-label="Versione successiva">→</button></div><div class="nm"><b></b><small>Caricamento dei voti…</small></div><div class="vt2"><button type="button" data-vv="like">👍</button><button type="button" data-vv="no">👎</button><button class="ntb" type="button">Nota</button></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>
<script>{js}</script></body></html>'''
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html),html.count('class="vr'))
