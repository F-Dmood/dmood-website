import json
src=open('/home/user/navvar/index.html').read()
shell=src[src.index('<style>')+7:src.index('/* ===== mini sito')]
shell=shell.replace('--k:#0B0B0B','--k:#0E1A12').replace('background:#111110','background:#0F1511').replace('#1C1C1B','#16201A').replace('#2E2E2C','#2A372E')
votes=src[src.index('/* voti */'):src.index('</script>')].replace("menu-v1/","ai-first-v7/")
EB="Il modello AI First"
HL="L'AI in ogni processo. <em>Anche nei più critici.</em>"
DEF="Un'azienda AI First integra l'intelligenza artificiale in tutte le attività, comprese quelle critiche, perché la usa in modo affidabile, sicuro, privato e indipendente dai provider. Le persone restano al centro, con le loro competenze e responsabilità."
MI=dict(lb="Nella singola attività",t="Ogni persona lavora meglio.",d="L'AI affianca il lavoro quotidiano: attività più rapide, risultati più precisi, decisioni più informate.",k=["Efficienza","Precisione","Capacità"])
MA=dict(lb="Tra le funzioni",kick="Qui si crea il valore più grande",t="I processi diventano <em>uno</em>.",d="Report, aggiornamenti, passaggi di consegne: lavoro utile a tutta l'azienda, che pesa su chi lo svolge e rallenta chi lo aspetta. L'AI lo automatizza e collega le funzioni, con l'organizzazione e i ruoli di oggi.",k=["Continuità","Coerenza","Conoscenza condivisa"])
N1=("60","%","del tempo di lavoro va nel coordinamento: è lo spazio in cui l'AI interviene tra le funzioni.","Asana, Anatomy of Work Index")
N2=("25","%","di risultati di business in più per le aziende AI First, entro il 2028.","Gartner, 2025")
def head(c=''): return f'<p class="eb">{EB}</p><h3 class="t {c}">{HL}</h3><p class="def">{DEF}</p>'
def tags(k): return '<p class="tg">'+'<span>'+'</span><span>'.join(k)+'</span></p>'
def micro(c=''): return f'<div class="lv mi {c}"><p class="lb">{MI["lb"]}</p><p class="bs">{MI["t"]}</p><p class="bd">{MI["d"]}</p>{tags(MI["k"])}</div>'
def macro(c='',extra=''): return f'<div class="lv ma {c}"><p class="lb">{MA["lb"]}</p><p class="bs">{MA["t"]}</p><p class="bd">{MA["d"]}</p>{extra}{tags(MA["k"])}</div>'
def num(n,c=''): 
    pre='+' if n is N2 else ''
    return f'<div class="sx obs {c}"><p class="nb">{pre}<span class="cnt" data-to="{n[0]}">{n[0]}</span>{n[1]}</p><p class="sd">{n[2]}</p><p class="src">Fonte: {n[3]}</p></div>'
def nums(c=''): return f'<div class="nums {c}"><p class="lb">I numeri</p><div class="nrow">{num(N1)}{num(N2,"hi")}</div></div>'
FN=["Commerciale","Operations","Amministrazione","Persone","IT","Legale"]
def net(c=""):
    import math
    out=''
    for mob in (False,True):
        if mob: W,Hh=340,400;cx,cy=W/2,Hh/2;pts=[(80,60),(260,60),(80,340),(260,340),(74,200),(266,200)];rw=150;fs=15
        else: W,Hh=620,330;cx,cy=W/2,Hh/2;pts=[(cx+230*math.cos(math.radians(a)),cy+128*math.sin(math.radians(a))) for a in [-150,-90,-30,30,90,150]];rw=160;fs=17
        sfx='m' if mob else 'd'
        lines=''.join(f'<path id="p{sfx}{c}{i}" d="M{x:.0f},{y:.0f} L{cx:.0f},{cy:.0f}"/>' for i,(x,y) in enumerate(pts))
        dots=''.join(f'<circle r="4" class="dt"><animateMotion dur="{2.6+i*.35:.2f}s" repeatCount="indefinite" begin="{i*.4:.1f}s" keyPoints="{"0;1" if i%2 else "1;0"}" keyTimes="0;1" calcMode="linear"><mpath href="#p{sfx}{c}{i}"/></animateMotion></circle>' for i in range(6))
        labs=''.join(f'<g transform="translate({x:.0f},{y:.0f})"><rect x="{-(w:=(100 if mob and len(FN[i])<8 else rw))/2:.0f}" y="-21" width="{w}" height="42" rx="21"/><text y="6" style="font-size:{fs}px">{FN[i]}</text></g>' for i,(x,y) in enumerate(pts))
        out+=f'<svg class="net {c} {"mob" if mob else "dsk"}" viewBox="0 0 {W} {Hh}" aria-label="Le funzioni aziendali collegate dall\'AI"><g class="ln">{lines}</g>{dots}<g class="nd">{labs}</g><g transform="translate({cx:.0f},{cy:.0f})" class="core"><circle r="34"/><text y="6">AI</text></g></svg>'
    return out
L=[]
L.append(('Tre colonne, il livello tra le funzioni in evidenza','Titolo e definizione a sinistra. Sotto, la singola attività in una colonna e il livello tra le funzioni in un blocco scuro largo il doppio. I due numeri chiudono la sezione.',
 f'<section class="S">{head("l")}<div class="gap"></div><div class="g12">{micro()}{macro("dk")}</div><div class="gap s"></div>{nums()}</section>'))
L.append(('Bento','Blocco scuro con titolo e definizione; la singola attività in un blocco bianco; il livello tra le funzioni nel blocco più grande, in salvia; il dato Gartner in lime.',
 f'<section class="S"><div class="bt"><div class="bb k full">{head("m")}</div><div class="bb w">{micro("in")}</div><div class="bb sg tall">{macro("in",net("lt"))}</div><div class="bb w">{num(N1,"in")}</div><div class="bb lm full">{num(N2,"in row")}</div></div></section>'))
L.append(('Dalla persona all\'azienda','Due fasce a scala crescente: la singola attività sulla carta, il livello tra le funzioni in una fascia scura con lo schema delle funzioni collegate. Poi i numeri.',
 f'<section class="S p0"><div class="pad">{head("l")}<div class="gap"></div>{micro("wide")}</div><div class="band"><div class="pad bandin">{macro("dk2")}<div class="netw">{net()}</div></div></div><div class="pad">{nums()}</div></section>'))
L.append(('Racconto in quattro passi','Titolo fermo a sinistra mentre a destra scorrono quattro passi: cos\'è, singola attività, tra le funzioni, numeri. Il terzo passo è il più grande e sta su fondo scuro.',
 f'<section class="S"><div class="rc"><div class="rcl"><p class="eb">{EB}</p><h3 class="t m">{HL}</h3></div><div class="rcr"><div class="stp obs"><p class="sn">01 · Cos\'è</p><p class="def big">{DEF}</p></div><div class="stp obs"><p class="sn">02</p>{micro()}</div><div class="stp obs ma3"><p class="sn">03</p>{macro()}</div><div class="stp obs"><p class="sn">04</p>{nums("col")}</div></div></div></section>'))
css=r"""
.demo{container-type:inline-size;border-radius:12px;overflow:hidden;background:#ECE9E2;color:#0E1A12;font-family:"Hanken Grotesk",system-ui,sans-serif}
.he{height:40px;background:#0E1A12;color:#5E7363;font-size:12px;display:flex;align-items:flex-end;padding:0 0 8px 20px}
.S{position:relative;padding:clamp(64px,12cqw,160px) clamp(20px,6cqw,80px)}
.S.p0{padding:clamp(64px,12cqw,160px) 0}.pad{padding:0 clamp(20px,6cqw,80px)}
.eb{margin:0 0 22px;font-size:15px;font-weight:600;opacity:.5}
.t{margin:0;font-weight:600;font-size:clamp(40px,7.2cqw,96px);letter-spacing:-.07em;line-height:.98;max-width:11em}
.t em,.bs em{font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-style:italic;letter-spacing:-.02em}
.t.m{font-size:clamp(34px,5cqw,64px)}
.def{margin:26px 0 0;font-size:clamp(18px,2cqw,22px);line-height:1.45;max-width:34em;opacity:.72}
.def.big{margin:0;font-size:clamp(20px,2.3cqw,26px);opacity:.85}
.gap{height:clamp(64px,10cqw,130px)}.gap.s{height:clamp(48px,7cqw,90px)}
.lb{margin:0 0 14px;font-size:15px;font-weight:600;opacity:.55}.lb b{font-weight:600}
.bs{margin:0;font-size:clamp(26px,3.4cqw,42px);font-weight:600;letter-spacing:-.055em;line-height:1.05}
.bd{margin:16px 0 0;font-size:clamp(16px,1.6cqw,18px);line-height:1.5;opacity:.72;max-width:30em}
.tg{margin:22px 0 0;display:flex;flex-wrap:wrap;gap:8px}.tg span{font-size:14px;font-weight:500;padding:7px 14px;border-radius:99px;background:rgba(14,26,18,.07)}
.lv.ma .bs{font-size:clamp(32px,4.6cqw,58px)}
.lv.dk,.lv.dk2{color:#EEF2EA}.lv.dk .tg span,.lv.dk2 .tg span,.bb.k .tg span{background:rgba(238,242,234,.1)}
.lv.dk .lb b,.lv.dk2 .lb b,.ma3 .lb b{color:#8EFF01;opacity:1}.lv.dk .lb,.lv.dk2 .lb{opacity:.7}
.bb.sg .lb b{color:#0E1A12}
.g12{display:grid;grid-template-columns:1fr 2fr;gap:20px;align-items:stretch}
.g12 .mi{padding:clamp(28px,3.5cqw,44px) 0}
.lv.dk{background:#0E1A12;border-radius:22px;padding:clamp(28px,3.5cqw,44px)}
.nums .lb{margin-bottom:20px}.nrow{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5cqw,72px);border-top:1px solid rgba(14,26,18,.18);padding-top:clamp(28px,4cqw,44px)}
.sx .nb{margin:0;font-size:clamp(64px,9cqw,128px);font-weight:600;letter-spacing:-.075em;line-height:.9}
.sx .sd{margin:14px 0 0;font-size:clamp(16px,1.7cqw,19px);line-height:1.4;opacity:.75;max-width:22em}
.src{margin:10px 0 0;font-size:12px;opacity:.45}
.sx.hi .nb span,.sx.hi .nb{color:#0E1A12}.sx.hi .nb{background:linear-gradient(#8EFF01,#8EFF01) 0 100%/100% .09em no-repeat;display:inline-block;padding:0 .04em .12em}
.sx .nb{opacity:0;transform:translateY(30px);transition:opacity 1s,transform 1.6s cubic-bezier(.2,.8,.2,1)}.sx.in-view .nb{opacity:1;transform:none}
.bt{display:grid;grid-template-columns:1fr 2fr;gap:20px}.bb{border-radius:22px;padding:clamp(28px,4cqw,52px)}
.bb.full{grid-column:1/-1}.bb.k{background:#0E1A12;color:#EEF2EA}.bb.w{background:#fff}.bb.sg{background:#D5DECB}.bb.lm{background:#8EFF01}
.bb.tall{grid-column:2;grid-row:2/span 2}.net.lt{margin:30px 0 6px}
.bb .sx .nb{font-size:clamp(56px,7cqw,96px)}
.bb.lm .sx.row{display:grid;grid-template-columns:auto 1fr;gap:4px 40px;align-items:end}.bb.lm .sx.row .nb{grid-row:span 2}.bb.lm .sd{margin:0;opacity:.85}
.lv.wide{max-width:40em}
.band{background:#0E1A12;margin:clamp(56px,8cqw,100px) 0;padding:clamp(56px,9cqw,120px) 0}
.bandin{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,5cqw,72px);align-items:center}
.net{width:100%;height:auto;display:block}.net.mob{display:none}.net .ln path{stroke:rgba(238,242,234,.22);stroke-width:1.2;fill:none}
.net .dt{fill:#8EFF01}.net .nd rect{fill:#17291D;stroke:rgba(238,242,234,.25)}.net text{fill:#EEF2EA;font:500 17px "Hanken Grotesk",sans-serif;text-anchor:middle}
.net .core circle{fill:#8EFF01}.net.lt .ln path{stroke:rgba(14,26,18,.25)}.net.lt .nd rect{fill:#ECE9E2;stroke:rgba(14,26,18,.2)}.net.lt text{fill:#0E1A12}.net.lt .dt{fill:#0E1A12}.net.lt .core circle{fill:#0E1A12}.net.lt .core text{fill:#8EFF01}
.net .core text{fill:#0E1A12;font-weight:700;font-size:18px}
.rc{display:grid;grid-template-columns:1fr 1.3fr;gap:clamp(32px,6cqw,90px);align-items:start}
.rcl{position:sticky;top:90px}
.stp{padding:clamp(36px,5cqw,64px) 0;border-top:1px solid rgba(14,26,18,.16);opacity:0;transform:translateY(40px);transition:opacity 1s,transform 1.6s cubic-bezier(.2,.8,.2,1)}
.stp.in-view{opacity:1;transform:none}
.sn{margin:0 0 18px;font-size:14px;font-weight:600;opacity:.45}
.ma3{background:#0E1A12;color:#EEF2EA;border-radius:22px;padding:clamp(32px,4.5cqw,56px);border-top:0;margin:20px 0}
.ma3 .tg span{background:rgba(238,242,234,.1)}.ma3 .sn{color:#EEF2EA}
.nums.col .nrow{grid-template-columns:1fr;border-top:0;padding-top:0;gap:36px}.nums.col .lb{display:none}
@container (max-width:700px){
.g12,.bt,.bandin,.rc,.nrow{grid-template-columns:1fr}
.bb.tall{grid-column:auto;grid-row:auto}
.bb.lm .sx.row{grid-template-columns:1fr}.bb.lm .sx.row .nb{grid-row:auto}
.rcl{position:static}.g12 .mi{padding:0 0 12px}
.net.dsk{display:none}.net.mob{display:block;max-width:360px;margin-left:auto;margin-right:auto}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}.stp{opacity:1;transform:none}}
"""
intro=f'''<div class="logic"><h2>Il copy</h2><p class="cp"><span>Titolo</span>L'AI in ogni processo. Anche nei più critici.</p><p class="cp"><span>1 · Cos'è</span>{DEF}</p><p class="cp"><span>2 · Micro</span>{MI["lb"]}. {MI["t"]} {MI["d"]}</p><p class="cp"><span>3 · Macro</span>{MA["lb"]}. I processi diventano uno. {MA["d"]}</p><p class="cp"><span>4 · Numeri</span>60% {N1[2]} ({N1[3]}). +25% {N2[2]} ({N2[3]}).</p><p class="nt">Il livello tra le funzioni riprende il tuo documento: le attività di raccordo hanno valore per l'organizzazione ma pesano su chi le svolge, e l'AI le automatizza mantenendo ruoli e assetti. In tutte le versioni ha il peso visivo maggiore.</p></div>'''
cards=''.join(f'<article class="card" data-id="h{i+1}"><div class="hd"><span class="n">{i+1}</span><h2>{h[0]}</h2></div><p class="ds">{h[1]}</p><div class="demo"><div class="he">Fine della hero</div>{h[2]}</div><div class="vote"><div class="vt"><button type="button" data-v="like">👍 Mi piace</button><button type="button" data-v="no">👎 No</button></div><textarea rows="1" placeholder="Perché? (facoltativo)"></textarea><div class="st"></div></div></article>' for i,h in enumerate(L))
H=[[h[0]] for h in L]
js=r"""
const H=%H%;
const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const count=el=>{if(el.dataset.done)return;el.dataset.done=1;const to=+el.dataset.to;if(!motion){el.textContent=to;return}const t0=performance.now();const f=now=>{const k=Math.min(1,(now-t0)/1500);el.textContent=Math.round(to*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
document.querySelectorAll('.cnt').forEach(c=>c.textContent='0');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in-view');e.target.querySelectorAll('.cnt').forEach(count)}}),{threshold:.2});
document.querySelectorAll('.obs').forEach(s=>io.observe(s));
""".replace('%H%',json.dumps(H,ensure_ascii=False))
html=f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · sezione AI First, copy che spiega</title>
<meta name="claude:search" content="Quattro versioni della sezione sotto la hero del sito Dmood: cos'è il modello AI First, benefici nella singola attività e tra le funzioni, numeri Asana 60% e Gartner +25%. Si votano con mi piace o no.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>
{shell}
.logic{{background:#16201A;border:1px solid #2A372E;border-radius:18px;padding:22px 24px;margin-bottom:22px}}.logic h2{{margin:0 0 14px}}
.cp{{margin:0;padding:9px 0;display:grid;grid-template-columns:110px 1fr;gap:16px;color:#EEF2EA;font-size:16px;line-height:1.45}}.cp span{{color:#A09E98;font-size:14px;padding-top:2px}}.nt{{margin:14px 0 0;color:#A09E98}}
@media(max-width:600px){{.cp{{grid-template-columns:1fr;gap:2px}}}}
{css}
</style>
</head>
<body>
<div class="wrap">
<h1>Cos'è il modello <em>AI First</em>, spiegato</h1>
<p class="lead">Un copy in quattro parti: cos'è, il beneficio nella singola attività, il beneficio tra le funzioni, i numeri. Quattro versioni curate a partire dalle due che ti sono piaciute. Vota con 👍 o 👎; la nota è facoltativa.</p>
{intro}
<div class="bar" id="cnt">Caricamento dei voti…</div>
<div id="grid">{cards}</div>
</div>
<script>
{{
{js}
{votes}</script>
</body>
</html>'''
open('/home/user/af8/index.html','w').write(html)
print(len(html))
