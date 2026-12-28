import re,json
hv=open('/home/user/home-verde/index.html').read()
base_css=hv[hv.index('<style>')+7:hv.index('/* reveal */')]
base_css+=hv[hv.index('/* reveal */'):hv.index('/* cosa cambia')]
hero=hv[hv.index('<header class="nav"'):hv.index('<section class="sec paper" id="cambia">')]
hero=hero.replace('<main>\n','')
def icon(name,ver=''):
    p=f'/tmp/si/{ver}package/icons/{name}.svg'
    s=open(p).read()
    s=re.sub(r'<title>.*?</title>','',s).replace('<svg ','<svg aria-hidden="true" fill="currentColor" ')
    return s
PROV=[('OpenAI',icon('openai','v13.0.0/')),('Anthropic',icon('anthropic')),('Google Gemini',icon('googlegemini'))]
def logos(c=''): return f'<div class="i-lg {c}">'+''.join(f'<span class="i-li">{s}<b>{n}</b></span>' for n,s in PROV)+'</div>'
EB="Perché un'infrastruttura"
Q="Perché non usare direttamente i provider?"
H="Modelli eccellenti. <em>Un solo sistema</em> per usarli in azienda."
SUB="OpenAI, Anthropic e Google offrono modelli di altissimo livello. Per portarli in tutti i processi serve un'infrastruttura che li coordini, li colleghi ai sistemi aziendali e custodisca i dati."
R=[("Multimodello","Il modello giusto per ogni attività.","Un AI gateway assegna ogni richiesta al modello più adatto per qualità, costo e riservatezza. La scelta del provider resta sempre vostra."),
   ("Dati","Un unico data layer, di proprietà dell'azienda.","L'infrastruttura si collega ai vostri sistemi e passa ai modelli solo il contesto necessario. I dati restano nel vostro perimetro."),
   ("Governance","Regole, accessi e costi in un unico punto.","Permessi, policy e consumi si gestiscono centralmente, per tutte le funzioni e per tutti i modelli.")]
LINK='<a class="lnk i-more" href="#">Come funziona Dmood Intelligence →</a>'
def head(c='',q=False):
    top=f'<p class="i-q">{Q}</p>' if q else f'<span class="eb">{EB}</span>'
    return f'<div class="i-hd {c}">{top}<h2 class="i-t">{H}</h2><p class="i-sub">{SUB}</p></div>'
def reason(i,c='',num=True):
    l,t,d=R[i]
    return f'<div class="i-r {c}">{f"<span class=i-n>0{i+1}</span>" if num else ""}<p class="i-lb">{l}</p><h3 class="i-rt">{t}</h3><p class="i-rd">{d}</p></div>'
V=[]
# 1 tre colonne
V.append(("Tre colonne","Titolo e testo a sinistra, i tre provider in riga, poi i tre motivi in tre colonne.",
 f'<section class="sec paper i-s">{"<div class=w>"}{head()}{logos("row")}<div class="i-3">{reason(0,"rv")}{reason(1,"rv")}{reason(2,"rv")}</div>{LINK}</div></section>'))
# 2 domanda e risposta
V.append(("Domanda e risposta","La domanda del manager in grande a sinistra, la risposta a destra. Sotto, i motivi come righe di un elenco.",
 f'<section class="sec paper i-s"><div class="w"><div class="i-qa"><p class="i-qq">Perché non usare <em>direttamente</em> i provider?</p><div><p class="i-ans">I provider offrono i modelli. Per usarli in tutti i processi serve un\'infrastruttura sopra di loro.</p>{logos("row sm")}</div></div><div class="i-rows">'+''.join(f'<div class="i-row rv"><p class="i-lb">{R[i][0]}</p><h3 class="i-rt">{R[i][1]}</h3><p class="i-rd">{R[i][2]}</p></div>' for i in range(3))+f'</div>{LINK}</div></section>'))
# 3 strati
V.append(("Tre strati","Sopra i modelli, sotto i vostri sistemi, in mezzo l'infrastruttura con i tre benefici. Gli strati entrano uno alla volta.",
 f'<section class="sec paper i-s"><div class="w">{head()}<div class="i-lay"><div class="i-band ba1 rv"><p class="i-lb">I modelli</p>{logos("row sm")}</div><div class="i-band ba2 rv"><p class="i-lb">Dmood Intelligence</p><div class="i-3 in">{reason(0,"",False)}{reason(1,"",False)}{reason(2,"",False)}</div></div><div class="i-band ba3 rv"><p class="i-lb">I vostri sistemi</p><p class="i-sys">ERP · CRM · Documenti · Posta · Gestionali</p></div></div>{LINK}</div></section>'))
# 4 racconto fissato
V.append(("Racconto fissato","La sezione si ferma: il titolo resta a sinistra, a destra i tre motivi si susseguono con lo scroll. Dopo il terzo, la sezione riparte.",
 f'<section class="paper i-s i-pin"><div class="i-pt"><div class="i-ps"><div class="w i-pg"><div class="i-pl">{head("m")}{logos("row sm")}<div class="i-dots"><span></span><span></span><span></span></div></div><div class="i-pr">'+''.join(f'<div class="i-pp" data-k="{i}">{reason(i)}</div>' for i in range(3))+f'</div></div></div></div><div class="w i-pend">{LINK}</div></section>'))
# 5 verde notte
V.append(("Verde notte","Sezione scura: i loghi grandi in apertura, poi titolo e i tre motivi in colonna, divisi da linee sottili.",
 f'<section class="sec night i-s i-dk"><div class="w">{logos("row big")}<div class="i-gap"></div>{head()}<div class="i-3 lines">{reason(0,"rv")}{reason(1,"rv")}{reason(2,"rv")}</div>{LINK}</div></section>'))
# 6 metà e metà
V.append(("Metà scura, metà carta","A sinistra, fissa, la domanda con i loghi su verde scuro. A destra, su carta, scorrono i tre motivi.",
 f'<section class="i-s i-half"><div class="i-hl"><div class="i-hls">{head("m",True)}{logos("row sm")}</div></div><div class="i-hr">'+''.join(f'<div class="i-hb">{reason(i,"rv")}</div>' for i in range(3))+f'<div class="i-hb end">{LINK}</div></div></section>'))
# 7 card impilate
V.append(("Card che si impilano","Titolo in alto; i tre motivi sono card che salgono e si impilano una sull'altra mentre scorri.",
 f'<section class="sec paper i-s"><div class="w">{head()}{logos("row")}<div class="i-stk">'+''.join(f'<div class="i-sc c{i}" style="--i:{i}">{reason(i)}</div>' for i in range(3))+f'</div>{LINK}</div></section>'))
# 8 bento
V.append(("Bento essenziale","Un blocco scuro con titolo e loghi; i tre motivi in tre blocchi pieni, uno in salvia.",
 f'<section class="sec paper i-s"><div class="w"><div class="i-bn"><div class="i-bb k full">{head("m")}{logos("row sm")}</div><div class="i-bb wh rv">{reason(0)}</div><div class="i-bb sg rv">{reason(1)}</div><div class="i-bb wh rv">{reason(2)}</div></div>{LINK}</div></section>'))
# 9 centrato
V.append(("Centrato","Titolo al centro, loghi sotto, i tre motivi in tre colonne centrate. Molta aria.",
 f'<section class="sec paper i-s i-ctr"><div class="w">{head()}{logos("row c")}<div class="i-3">{reason(0,"rv")}{reason(1,"rv")}{reason(2,"rv")}</div>{LINK}</div></section>'))
# 10 confronto
CMP=[("Modelli","Un solo modello per tutte le attività.",R[0][1]),("Dati","Contesto sparso tra strumenti diversi.",R[1][1]),("Regole","Regole diverse per ogni strumento.",R[2][1])]
V.append(("Confronto","Titolo, poi due colonne: cosa avete usando un solo provider e cosa avete con un'infrastruttura. Tre righe, una per motivo.",
 f'<section class="sec paper i-s"><div class="w">{head()}<div class="i-cmp"><div class="i-ch"><span></span><span>Con un solo provider</span><span class="on">Con un\'infrastruttura</span></div>'+''.join(f'<div class="i-cr rv"><span class="i-lb">{a}</span><span class="i-co">{b}</span><span class="i-cn">{c}</span></div>' for a,b,c in CMP)+f'</div>{logos("row sm")}{LINK}</div></section>'))

AIF=f'''<section class="sec paper a-s" id="aifirst"><div class="w">
<span class="eb">Il modello AI First</span><h2 class="a-t">L'AI in ogni processo. <em>Anche nei più critici.</em></h2>
<p class="a-def">Un'azienda AI First integra l'intelligenza artificiale in tutte le attività, comprese quelle critiche, perché la usa in modo affidabile, sicuro, privato e indipendente dai provider. Le persone restano al centro, con le loro competenze e responsabilità.</p>
<div class="a-g"><div class="a-mi"><p class="i-lb">Nella singola attività</p><h3 class="a-bs">Ogni persona lavora meglio.</h3><p class="a-bd">L'AI affianca il lavoro quotidiano: attività più rapide, risultati più precisi, decisioni più informate.</p><p class="a-tg"><span>Efficienza</span><span>Precisione</span><span>Capacità</span></p></div>
<div class="a-ma"><p class="i-lb">Tra le funzioni</p><h3 class="a-bs">I processi diventano <em>uno</em>.</h3><p class="a-bd">Report, aggiornamenti, passaggi di consegne: lavoro utile a tutta l'azienda, che pesa su chi lo svolge e rallenta chi lo aspetta. L'AI lo automatizza e collega le funzioni, con l'organizzazione e i ruoli di oggi.</p><p class="a-tg"><span>Continuità</span><span>Coerenza</span><span>Conoscenza condivisa</span></p></div></div>
<div class="a-nums"><p class="i-lb">I numeri</p><div class="a-nr"><div><p class="a-nb">60%</p><p class="a-sd">del tempo di lavoro va nel coordinamento: è lo spazio in cui l'AI interviene tra le funzioni.</p><p class="a-src">Fonte: Asana, Anatomy of Work Index</p></div><div><p class="a-nb">+25%</p><p class="a-sd">di risultati di business in più per le aziende AI First, entro il 2028.</p><p class="a-src">Fonte: Gartner, 2025</p></div></div></div>
</div></section>'''
css=r"""
.a-t,.i-t{font-size:var(--h2);max-width:12em}
.a-def,.i-sub{margin:26px 0 0;max-width:34em;color:#4F564F}
.i-lb{margin:0 0 12px;font-size:15px;font-weight:600;opacity:.55}
.a-g{display:grid;grid-template-columns:1fr 2fr;gap:var(--gut);margin-top:clamp(64px,8vw,120px)}
.a-mi{padding:var(--pad) 0}.a-ma{background:var(--k);color:var(--ink);border-radius:var(--r);padding:var(--pad)}.a-ma .i-lb{opacity:.7}
.a-bs{font-size:clamp(28px,2.8vw,42px);letter-spacing:-.055em;line-height:1.05}.a-ma .a-bs{font-size:clamp(32px,3.8vw,58px)}
.a-bd{margin:16px 0 0;font-size:17px;line-height:1.5;opacity:.75;max-width:30em}
.a-tg{margin:22px 0 0;display:flex;flex-wrap:wrap;gap:8px}.a-tg span{font-size:14px;font-weight:500;padding:7px 14px;border-radius:99px;background:rgba(14,26,18,.07)}.a-ma .a-tg span{background:rgba(238,242,234,.1)}
.a-nums{margin-top:clamp(56px,7vw,100px)}.a-nr{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,72px);border-top:1px solid rgba(14,26,18,.18);padding-top:clamp(28px,3vw,44px)}
.a-nb{margin:0;font-size:clamp(64px,8vw,120px);font-weight:600;letter-spacing:-.075em;line-height:.9}
.a-sd{margin:14px 0 0;font-size:18px;opacity:.75;max-width:22em}.a-src{margin:10px 0 0;font-size:12px;opacity:.45}
/* sezione infrastruttura */
.i-s{position:relative}
.vr{display:none}.vr.on{display:block}
.i-hd .eb{color:#5A5A5A}.i-dk .i-hd .eb,.i-half .eb{color:var(--mute)}
.i-q{margin:0 0 18px;font-size:15px;font-weight:600;color:var(--mute)}
.i-lg{display:flex;flex-wrap:wrap;gap:12px 40px;align-items:center;margin-top:clamp(40px,5vw,64px)}
.i-li{display:inline-flex;align-items:center;gap:12px;font-size:22px;font-weight:600;letter-spacing:-.03em;opacity:.8}
.i-li svg{width:26px;height:26px;flex:none}
.i-lg.sm .i-li{font-size:18px}.i-lg.sm svg{width:22px;height:22px}.i-lg.sm{margin-top:28px;gap:10px 28px}
.i-lg.big{margin-top:0;gap:18px clamp(40px,6vw,96px)}.i-lg.big .i-li{font-size:clamp(26px,3.2vw,44px);opacity:.9}.i-lg.big svg{width:clamp(30px,3.4vw,46px);height:auto}
.i-lg.c{justify-content:center}
.i-3{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(28px,4vw,64px);margin-top:clamp(64px,8vw,120px)}
.i-n{display:block;font-size:15px;font-weight:600;opacity:.45;margin-bottom:28px}
.i-rt{font-size:clamp(26px,2.6vw,38px);letter-spacing:-.055em;line-height:1.05;max-width:11em}
.i-rd{margin:16px 0 0;font-size:17px;line-height:1.5;opacity:.75;max-width:26em}
.i-more{display:inline-block;margin-top:clamp(56px,6vw,88px)}
.i-3.lines>.i-r{border-top:1px solid rgba(238,242,234,.18);padding-top:28px}
.i-gap{height:clamp(56px,7vw,100px)}
.i-dk .i-sub{color:var(--mute)}.i-dk .i-li{opacity:.95}
/* 2 */
.i-qa{display:grid;grid-template-columns:1.3fr 1fr;gap:clamp(32px,5vw,80px);align-items:end}
.i-qq{margin:0;font-size:var(--h2);font-weight:600;letter-spacing:-.07em;line-height:1}
.i-ans{margin:0;font-size:clamp(20px,1.9vw,26px);line-height:1.4;letter-spacing:-.02em}
.i-rows{margin-top:clamp(64px,8vw,120px)}
.i-row{display:grid;grid-template-columns:1fr 1.4fr 1.6fr;gap:24px 48px;align-items:baseline;border-top:1px solid rgba(14,26,18,.18);padding:clamp(28px,3vw,40px) 0}
.i-row .i-lb{margin:0}.i-row .i-rd{margin:0}.i-row:last-child{border-bottom:1px solid rgba(14,26,18,.18)}
/* 3 */
.i-lay{margin-top:clamp(56px,7vw,100px);display:grid;gap:12px}
.i-band{border-radius:var(--r);padding:var(--pad)}.i-band .i-lg{margin-top:0}
.i-band.ba1{background:#fff;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:16px}.i-band.ba1 .i-lb{margin:0}
.i-band.ba2{background:var(--k);color:var(--ink);padding:clamp(32px,4vw,56px) var(--pad)}.i-band.ba2>.i-lb{color:var(--lime);opacity:1}
.i-3.in{margin-top:28px}.i-band.ba2 .i-rt{font-size:clamp(22px,2vw,30px)}.i-band.ba2 .i-rd{font-size:16px}
.i-band.ba3{background:var(--sage);display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:16px}.i-band.ba3 .i-lb{margin:0}
.i-sys{margin:0;font-size:18px;font-weight:600;letter-spacing:-.02em}
/* 4 */
.i-pin{padding:var(--sec) 0}
.i-pt{height:340vh;position:relative}
.i-ps{position:sticky;top:0;height:100vh;display:flex;align-items:center}
.i-pg{display:grid;grid-template-columns:1fr 1fr;gap:clamp(40px,6vw,110px);align-items:center;width:100%}
.i-pl .i-t{font-size:clamp(36px,3.8vw,58px)}.i-pl .i-sub{font-size:18px}
.i-pr{position:relative;height:min(460px,62vh)}
.i-pp{position:absolute;inset:0;background:#fff;border-radius:var(--r);padding:clamp(32px,3.6vw,56px);display:flex;align-items:flex-end;transform:translateY(60px);opacity:0;transition:transform 1.1s var(--ease),opacity .7s var(--ease)}
.i-pp[data-k="1"]{background:var(--sage)}.i-pp[data-k="2"]{background:var(--k);color:var(--ink)}
.i-pp.on{transform:none;opacity:1}.i-pp.past{transform:translateY(-30px) scale(.96);opacity:0}
.i-pp .i-n{position:absolute;top:clamp(32px,3.6vw,56px);left:clamp(32px,3.6vw,56px);margin:0}
.i-pp .i-rt{font-size:clamp(30px,3vw,46px)}
.i-dots{display:flex;gap:8px;margin-top:40px}.i-dots span{width:28px;height:4px;border-radius:4px;background:rgba(14,26,18,.15);transition:background .6s}.i-dots span.on{background:var(--k)}
.i-pend{margin-top:-20vh}
/* 6 */
.i-half{display:grid;grid-template-columns:1fr 1fr}
.i-hl{background:var(--k);color:var(--ink)}.i-hls{position:sticky;top:0;min-height:100vh;display:flex;flex-direction:column;justify-content:center;padding:var(--sec) var(--side)}
.i-hls .i-t{font-size:clamp(34px,3.6vw,56px)}.i-hls .i-sub{color:var(--mute);font-size:18px}.i-hls .i-q{color:var(--lime)}
.i-hr{background:var(--paper);color:var(--k);padding:var(--sec) var(--side)}
.i-hb{min-height:62vh;display:flex;align-items:center;border-bottom:1px solid rgba(14,26,18,.15)}.i-hb.end{min-height:0;border:0}
.i-hb .i-rt{font-size:clamp(30px,3vw,46px)}
/* 7 */
.i-stk{margin-top:clamp(56px,7vw,100px)}
.i-sc{position:sticky;top:calc(90px + var(--i)*28px);min-height:min(400px,56vh);margin-bottom:10vh;border-radius:var(--r);padding:clamp(32px,3.6vw,56px);display:flex;align-items:flex-end;background:#fff;box-shadow:0 -18px 40px rgba(14,26,18,.08)}
.i-sc.c1{background:var(--sage)}.i-sc.c2{background:var(--k);color:var(--ink);margin-bottom:0}
.i-sc .i-r{display:grid;grid-template-columns:1fr 1fr;gap:12px 48px;width:100%;align-items:end}.i-sc .i-n,.i-sc .i-lb{grid-column:1/-1}.i-sc .i-rt{font-size:clamp(30px,3.4vw,52px)}.i-sc .i-rd{margin:0}
/* 8 */
.i-bn{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gut)}
.i-bb{border-radius:var(--r);padding:var(--pad);min-height:300px;display:flex;align-items:flex-end}
.i-bb.full{grid-column:1/-1;min-height:0;display:block;padding:clamp(36px,4.4vw,64px)}.i-bb.k{background:var(--k);color:var(--ink)}.i-bb.k .i-sub{color:var(--mute)}.i-bb.k .eb{color:var(--mute)}
.i-bb.wh{background:#fff}.i-bb.sg{background:var(--sage)}
/* 9 */
.i-ctr{text-align:center}.i-ctr .i-t,.i-ctr .i-sub{margin-left:auto;margin-right:auto}.i-ctr .i-rt,.i-ctr .i-rd{margin-left:auto;margin-right:auto}
/* 10 */
.i-cmp{margin-top:clamp(56px,7vw,100px)}
.i-ch,.i-cr{display:grid;grid-template-columns:.7fr 1fr 1fr;gap:0 clamp(16px,3vw,40px)}
.i-ch span{font-size:15px;font-weight:600;color:#5A5A5A;padding:0 0 16px}.i-ch span.on{color:var(--k)}
.i-cr{border-top:1px solid rgba(14,26,18,.18);padding:clamp(22px,2.6vw,34px) 0;align-items:baseline}
.i-cr .i-lb{margin:0}
.i-co{font-size:clamp(18px,1.6vw,22px);color:#7A7F79;line-height:1.3}
.i-cn{font-size:clamp(22px,2.2vw,32px);font-weight:600;letter-spacing:-.05em;line-height:1.1}
.i-cmp+.i-lg{margin-top:48px}
/* prossima */
.next{padding:clamp(80px,9vw,130px) 0 200px;color:var(--mute)}.next h2{font-size:clamp(28px,3vw,44px);color:#3A5242}
/* barra voti */
.vb{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:80;width:min(760px,calc(100vw - 20px));background:rgba(14,26,18,.9);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.14);border-radius:22px;color:var(--ink);font-size:15px;padding:10px;display:grid;grid-template-columns:auto 1fr auto auto;gap:8px;align-items:center;box-shadow:0 14px 40px rgba(0,0,0,.35)}
.vb button{all:unset;cursor:pointer;border-radius:99px;padding:10px 14px;background:rgba(238,242,234,.1);font-weight:600;font-size:15px;text-align:center;white-space:nowrap}
.vb button.on{background:var(--lime);color:var(--k)}
.vb .nm{padding:0 6px;line-height:1.25;overflow:hidden}.vb .nm b{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.vb .nm small{color:var(--mute);font-size:13px}
.vb .ar{display:flex;gap:6px}.vb .vt2{display:flex;gap:6px}
.vb textarea{grid-column:1/-1;display:none;background:rgba(238,242,234,.08);border:1px solid rgba(255,255,255,.14);border-radius:14px;color:var(--ink);font:inherit;padding:10px 12px;resize:none}
.vb.nt textarea{display:block}
.vb .ds{grid-column:1/-1;font-size:13px;color:var(--mute);padding:0 6px;display:none}.vb.nt .ds{display:block}
.vb button:focus-visible{outline:2px solid var(--lime)}
@media(max-width:860px){
 .a-g,.a-nr,.i-3,.i-qa,.i-row,.i-pg,.i-half,.i-bn,.i-sc .i-r{grid-template-columns:1fr}
 .i-row{gap:10px}
 .i-pt{height:auto}.i-ps{position:static;height:auto;display:block}.i-pr{height:auto;display:grid;gap:12px;margin-top:40px}.i-pp{position:relative;transform:none;opacity:1;min-height:300px}.i-pp.past{transform:none;opacity:1}.i-pp .i-n{position:static;margin-bottom:28px}.i-pp{display:block}.i-dots{display:none}.i-pend{margin-top:0}
 .i-hls{position:static;min-height:0}.i-hb{min-height:0;padding:48px 0}
 .i-sc{position:relative;top:auto;margin-bottom:12px;min-height:0}
 .i-ch{display:none}.i-cr{grid-template-columns:1fr;gap:8px}.i-co::before{content:"Con un solo provider: ";font-weight:600}.i-cn::before{content:"Con un'infrastruttura: ";display:block;font-size:14px;font-weight:600;letter-spacing:0;color:#5A5A5A;margin:6px 0 4px}
 .vb{grid-template-columns:auto 1fr auto}.vb .vt2{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr 1fr}
}
@media(prefers-reduced-motion:reduce){.i-pp{transition:none}}
"""
vs=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{v[2]}</div>' for i,v in enumerate(V))
META=[[v[0],v[1]] for v in V]
js=r"""
{
const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp=v=>Math.min(1,Math.max(0,v));
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15,rootMargin:'0px 0px -8% 0px'});
const watch=()=>document.querySelectorAll('.vr.on .rv:not(.in)').forEach(el=>motion?io.observe(el):el.classList.add('in'));
document.querySelectorAll('.a-s .rv').forEach(el=>el.classList.add('in'));
const META=%META%;
const vrs=[...document.querySelectorAll('.vr')];let cur=1;
const vb=document.getElementById('vb'),nm=vb.querySelector('.nm'),ds=vb.querySelector('.ds'),ta=vb.querySelector('textarea'),st=vb.querySelector('small');
const infra=document.getElementById('infra');
const state={};let db=null;
const paint=()=>{const d=state['h'+cur];vb.querySelectorAll('[data-vv]').forEach(b=>b.classList.toggle('on',d?.verdetto===b.dataset.vv));ta.value=d?.nota||'';
 const v=Object.values(state),l=v.filter(x=>x.verdetto==='like').length,n=v.filter(x=>x.verdetto==='no').length;
 st.textContent=db?`${l} mi piace · ${n} no · ${META.length-l-n} da votare`:(st.dataset.msg||'Caricamento dei voti…')};
const go=(n,scroll)=>{cur=(n+META.length-1)%META.length+1;vrs.forEach(v=>v.classList.toggle('on',+v.dataset.v===cur));nm.querySelector('b').textContent=`${cur} di ${META.length} · ${META[cur-1][0]}`;ds.textContent=META[cur-1][1];paint();watch();if(scroll)infra.scrollIntoView({behavior:'instant',block:'start'});onS()};
vb.querySelector('.pv').onclick=()=>go(cur-1,true);vb.querySelector('.nx').onclick=()=>go(cur+1,true);
vb.querySelector('.ntb').onclick=()=>{vb.classList.toggle('nt');if(vb.classList.contains('nt'))ta.focus()};
let busy=false;
const save=async patch=>{if(!db){st.textContent='Apri la pagina da claude.ai, con il tuo account, per votare';return}if(busy)return;busy=true;const id='h'+cur;
 const next={...(state[id]||{}),...patch,nota:ta.value,numero:cur,nome:META[cur-1][0],aggiornato:new Date().toISOString()};
 try{await db.doc('infra-v1/'+id).set(next);state[id]=next;paint()}catch(e){st.textContent='Non salvato, riprova'}finally{busy=false}};
vb.querySelectorAll('[data-vv]').forEach(b=>b.onclick=()=>save({verdetto:state['h'+cur]?.verdetto===b.dataset.vv?'':b.dataset.vv}));
ta.addEventListener('blur',()=>{if(ta.value!==(state['h'+cur]?.nota||''))save({})});
/* racconto fissato */
const onS=()=>{const p=document.querySelector('.vr.on .i-pt');if(!p||innerWidth<=860)return;const r=p.getBoundingClientRect();const k=clamp(-r.top/(r.height-innerHeight));const idx=Math.min(2,Math.floor(k*3.2));
 p.querySelectorAll('.i-pp').forEach((e,i)=>{e.classList.toggle('on',i===idx);e.classList.toggle('past',i<idx)});p.querySelectorAll('.i-dots span').forEach((e,i)=>e.classList.toggle('on',i<=idx))};
addEventListener('scroll',()=>requestAnimationFrame(onS),{passive:true});addEventListener('resize',onS);
go(1,false);
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(META.map((_,i)=>db.doc('infra-v1/h'+(i+1)).get().catch(()=>null)));all.forEach((sn,i)=>{if(sn&&sn.exists)state['h'+(i+1)]=sn.data()});}catch(e){db=null;st.dataset.msg='Apri la pagina da claude.ai, con il tuo account, per votare'}paint()})();
}
""".replace('%META%',json.dumps(META,ensure_ascii=False))
html=f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · perché un'infrastruttura sopra i provider</title>
<meta name="claude:search" content="Dieci versioni della terza sezione della Home Dmood: perché serve un'infrastruttura sopra i provider (OpenAI, Anthropic, Google Gemini): multimodello con AI gateway, data layer dell'azienda, governance. In sequenza con hero e sezione AI First. Si votano dalla barra in basso.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>
{base_css}
{css}
</style>
</head>
<body>
{hero}
{AIF}
<div id="infra">{vs}</div>
<section class="next"><div class="w"><span class="eb">Sezione successiva</span><h2>La dimostrazione: la faremo nella prossima prova.</h2></div></section>
<div class="vb" id="vb"><div class="ar"><button class="pv" type="button" aria-label="Versione precedente">←</button><button class="nx" type="button" aria-label="Versione successiva">→</button></div><div class="nm"><b></b><small>Caricamento dei voti…</small></div><div class="vt2"><button type="button" data-vv="like">👍</button><button type="button" data-vv="no">👎</button><button class="ntb" type="button">Nota</button></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>
<script>
{js}
</script>
</body>
</html>'''

print(len(html))

ST=[("Stesso sfondo, spazio dimezzato","Carta su carta. Tra le due sezioni resta lo spazio di una sola sezione, invece del doppio."),
("Stesso sfondo con una linea","Carta su carta, spazio dimezzato e una linea sottile che segna l'inizio della nuova sezione."),
("Carta di un tono più scuro","La sezione nuova passa a una carta appena più scura: il cambio si sente senza vederlo come un blocco."),
("Carta di un tono più chiaro","La sezione nuova passa a una carta quasi bianca."),
("Salvia","La sezione nuova su salvia, il tono intermedio della palette."),
("Verde scuro","Alternanza chiaro e scuro: la sezione nuova su verde scuro."),
("Pannello sulla carta","Sfondo continuo; la sezione nuova sta dentro un grande pannello bianco con angoli morbidi."),
("Pannello scuro che sale","La sezione nuova è un pannello verde scuro con gli angoli superiori arrotondati, che sale sopra la carta entrando in vista.")]
v1=V[0][2]
html2=html.replace(vs,f'<div class="vr on" data-v="1">{v1}</div>')
html2=html2.replace(json.dumps(META,ensure_ascii=False),json.dumps([[a,b] for a,b in ST],ensure_ascii=False))
html2=html2.replace("vrs.forEach(v=>v.classList.toggle('on',+v.dataset.v===cur));","document.body.className='s'+cur;")
html2=html2.replace("'infra-v1/","'stacchi-v1/")
html2=html2.replace("<title>Dmood · perché un'infrastruttura sopra i provider</title>","<title>Dmood · stacco tra le sezioni</title>")
html2=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Otto modi di separare due sezioni vicine della Home Dmood (AI First e infrastruttura): stesso sfondo con meno spazio, linea, toni di carta, salvia, verde scuro, pannelli. Si votano dalla barra in basso.">',html2)
stcss=r"""
.s1 #aifirst,.s2 #aifirst,.s3 #aifirst,.s4 #aifirst,.s5 #aifirst,.s6 #aifirst,.s7 #aifirst{transition:none}
.s1 #aifirst,.s2 #aifirst,.s7 #aifirst{padding-bottom:calc(var(--sec)*.5)}
.s1 #infra .i-s{padding-top:calc(var(--sec)*.5)}
.s2 #infra .i-s{padding-top:0}.s2 #infra .i-s>.w>.i-hd{border-top:1px solid rgba(14,26,18,.18);padding-top:calc(var(--sec)*.5)}
.s3 #infra .i-s{background:#E2DED4}
.s4 #infra .i-s{background:#F6F4EF}
.s5 #infra .i-s{background:var(--sage)}.s5 .i-sub{color:var(--sage-t)}
.s6 #infra .i-s,.s8 #infra .i-s{background:var(--k);color:var(--ink)}
.s6 .i-sub,.s8 .i-sub,.s6 #infra .eb,.s8 #infra .eb{color:var(--mute)}
.s7 #infra .i-s{padding:0 var(--side) var(--sec)}.s7 #infra .i-s>.w{background:#fff;border-radius:36px;padding:clamp(40px,6vw,96px)}
.s8 #infra{background:var(--paper)}.s8 #infra .i-s{border-radius:40px 40px 0 0;transform:translateY(var(--rise,0px));transition:transform .2s linear}
.next{background:var(--k)}
@media(max-width:860px){.s7 #infra .i-s{padding:0 12px var(--sec)}.s7 #infra .i-s>.w{padding:40px 24px;border-radius:28px}.s8 #infra .i-s{border-radius:28px 28px 0 0}}
"""
html2=html2.replace("</style>",stcss+"</style>")
html2=html2.replace("go(1,false);","go(1,false);const sec8=()=>{if(document.body.className!=='s8'||!motion)return;const r=document.querySelector('#infra .i-s').getBoundingClientRect();const k=clamp((innerHeight-r.top)/innerHeight);document.documentElement.style.setProperty('--rise',((1-k)*80)+'px')};addEventListener('scroll',()=>requestAnimationFrame(sec8),{passive:true});")
import os;os.makedirs('/home/user/stacchi/img',exist_ok=True)
open('/home/user/stacchi/index.html','w').write(html2)
print(len(html2), 'stacchi-v1' in html2, 's1' in html2)
