# Formazione e adozione, giro 3 (Fabio 27/12 08:20): i 10 layout ad3 bocciati perché disordinati e poco armoniosi.
# Ora 10 layout ordinati: griglia a 12 colonne, una sola gerarchia (etichetta, titolo, testo) con le misure delle altre
# sezioni (h3 24/640, testo 18,7, tessera icona 48, pannello a filetto r28), tutte le informazioni visibili.
# Classi ad4-*. Alt 19-28. Intestazione e formazione finanziabile = testi di Fabio. Copy dei percorsi mio, da confermare.
import re,json
def end(h,i):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[i:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0:return i+t.end()
P=[dict(n='Management',l='Formazione per il management',t='Per guidare e governare il cambiamento.',w='Direzione e responsabili di funzione',
        d='Percorsi per comprendere l’impatto dell’AI sull’organizzazione, individuare le opportunità di applicazione e misurare i risultati dell’adozione.',
        c='Impatto organizzativo, opportunità di applicazione, misura dei risultati.'),
   dict(n='IT',l='Formazione per l’IT',t='Per gestire ed estendere le funzionalità dell’AI.',w='Team IT e sistemi informativi',
        d='Percorsi tecnici per gestire l’infrastruttura, governarne l’utilizzo e sviluppare in autonomia nuovi strumenti e automazioni.',
        c='Gestione dell’infrastruttura, governo dell’utilizzo, sviluppo di strumenti e automazioni.'),
   dict(n='Persone',l='Formazione per le persone',t='Per lavorare con l’AI ogni giorno.',w='Tutte le persone dell’organizzazione',
        d='Percorsi e affiancamento operativo per comprendere come cambia il proprio lavoro, collaborare con l’AI e integrarla nelle attività quotidiane.',
        c='Nuovi modi di lavorare, collaborazione con l’AI, uso nelle attività quotidiane.')]
def apply_ad2(h):
    s=h.index('<div class="slot" data-s="adozione"');a=h.index('<div class="alt on" data-a="18"',s);b=end(h,a);src=h[a:b]
    lab=re.search(r'<p class="lab c-12 rv">(.*?)</p>',src).group(1)
    tit=re.search(r'<h2 class="c-7 rv">(.*?)</h2>',src).group(1)
    desc=re.search(r'<div class="c-side rv"><p class="txt">(.*?)</p>',src).group(1)
    IC=re.findall(r'<span class="ic ">(<svg.*?</svg>)</span>',src)
    pf=re.search(r'<div class="av-pf"><b>(.*?)</b>\s*(.*?)</div>',src);pft,pfd=pf.group(1),pf.group(2)
    CAP='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3 1.5 8.5 12 14l8.6-4.5V16h1.9V8.5L12 3Zm-6.5 8.9V15c0 2.3 2.9 4.2 6.5 4.2s6.5-1.9 6.5-4.2v-3.1L12 15.3l-6.5-3.4Z"/></svg>'
    ic=lambda k:f'<span class="ad4-ic">{IC[k] if k<3 else CAP}</span>'
    L=lambda x:f'<p class="ad4-l">{x}</p>'
    head=f'<div class="g hd hdl"><p class="lab c-12 rv">{lab}</p><h2 class="c-7 rv">{tit}</h2><div class="c-side rv"><p class="txt">{desc}</p></div></div>'
    PF=f'<div class="ad4-pf rv">{ic(3)}<p><b>{pft}</b> {pfd}</p></div>'
    sec=lambda n,body:f'<section class="sec paper av ad4 ad4-{n}"><div class="w">{body}</div></section>'
    V=[]
    # 1 tabella in pannello, finanziabile come ultima riga
    # Fabio 08:47: come le card di «Come operiamo»: icona in alto, un solo titolo, testo
    # Fabio 08:49: stesso schema delle card di «Cos'è il modello AI First»: icona, etichetta con quadratino (per chi), titolo, testo
    T1=[('Per il management','Guidare e governare il cambiamento.',P[0]['d']),
        ('Per l’IT','Gestire ed estendere le funzionalità dell’AI.',P[1]['d']),
        ('Per le persone','Lavorare con l’AI ogni giorno.',P[2]['d'])]
    rows=''.join(f'<div class="ad4-tr ad4-op">{ic(i)}<p class="lab">{l}</p><h3>{t}</h3><p class="ad4-d">{d}</p></div>' for i,(l,t,d) in enumerate(T1))
    V.append(('Tre percorsi',sec(1,head+f'<div class="ad4-pan rv">{rows}</div>'+PF)))
    # 2 pannello a due colonne: percorsi a sinistra in elenco, finanziabile a destra
    rr=''.join(f'<div class="ad4-r">{ic(i)}<div>{L(p["l"])}<h3>{p["t"]}</h3><p>{p["d"]}</p></div></div>' for i,p in enumerate(P))
    V.append(('Due colonne in pannello',sec(2,head+f'<div class="ad4-pan ad4-two rv"><div class="ad4-lst">{rr}</div><div class="ad4-sd">{ic(3)}{L("Fondi interprofessionali")}<h3>{pft}</h3><p>{pfd}</p></div></div>')))
    # 3 griglia 2x2
    cc=''.join(f'<div class="ad4-q">{ic(i)}{L(p["l"])}<h3>{p["t"]}</h3><p>{p["d"]}</p></div>' for i,p in enumerate(P))
    V.append(('Griglia due per due',sec(3,head+f'<div class="ad4-pan ad4-quad rv">{cc}<div class="ad4-q ad4-qf">{ic(3)}{L("Fondi interprofessionali")}<h3>{pft}</h3><p>{pfd}</p></div></div>')))
    # 4 righe numerate a filetto
    nr=''.join(f'<div class="ad4-nr"><span class="ad4-n">0{i+1}</span><div class="ad4-nh">{L(p["l"])}<h3>{p["t"]}</h3></div><p>{p["d"]}</p></div>' for i,p in enumerate(P))
    V.append(('Righe numerate',sec(4,head+f'<div class="ad4-nrs rv">{nr}</div>'+PF)))
    # 5 titolo a sinistra, percorsi a destra
    sr=''.join(f'<div class="ad4-r">{ic(i)}<div>{L(p["l"])}<h3>{p["t"]}</h3><p>{p["d"]}</p></div></div>' for i,p in enumerate(P))
    V.append(('Titolo a sinistra',sec(5,f'<div class="ad4-split"><div class="ad4-sh rv"><p class="lab">{lab}</p><h2>{tit}</h2><p class="txt">{desc}</p></div><div class="ad4-lst rv">{sr}<div class="ad4-r ad4-rf">{ic(3)}<div>{L("Fondi interprofessionali")}<h3>{pft}</h3><p>{pfd}</p></div></div></div></div>')))
    # 6 matrice: per chi, obiettivo, competenze
    mh='<div class="ad4-mx ad4-mh"><span></span><span>Per chi</span><span>Obiettivo</span><span>Competenze</span></div>'
    mr=''.join(f'<div class="ad4-mx"><div class="ad4-c1">{ic(i)}<b>{p["n"]}</b></div><p>{p["w"]}</p><p class="ad4-ob">{p["t"]}</p><p>{p["c"]}</p></div>' for i,p in enumerate(P))
    V.append(('Matrice',sec(6,head+f'<div class="ad4-mxs rv">{mh}{mr}</div>'+PF)))
    # 7 scheda: nome a sinistra, voci a destra
    sk=''.join(f'<div class="ad4-sk"><div class="ad4-skn">{ic(i)}<h3>{p["n"]}</h3></div><dl><dt>Percorso</dt><dd>{p["l"]}</dd><dt>Per chi</dt><dd>{p["w"]}</dd><dt>Obiettivo</dt><dd>{p["t"]}</dd><dt>Contenuti</dt><dd>{p["d"]}</dd></dl></div>' for i,p in enumerate(P))
    V.append(('Scheda per percorso',sec(7,head+f'<div class="ad4-sks rv">{sk}</div>'+PF)))
    # 8 linea del percorso
    tl=''.join(f'<div class="ad4-tl"><span class="ad4-dot"></span><div class="ad4-th">{L(p["l"])}<h3>{p["t"]}</h3></div><p>{p["d"]}</p></div>' for i,p in enumerate(P))
    V.append(('Linea verticale',sec(8,head+f'<div class="ad4-tls rv">{tl}</div>'+PF)))
    # 9 pannelli impilati
    st=''.join(f'<div class="ad4-pan ad4-st"><div class="ad4-c1">{ic(i)}{L(p["l"])}</div><div><h3>{p["t"]}</h3><p>{p["d"]}</p></div></div>' for i,p in enumerate(P))
    V.append(('Pannelli impilati',sec(9,head+f'<div class="ad4-sts rv">{st}</div>'+PF)))
    # 10 elenco essenziale: solo nome e testo
    es=''.join(f'<div class="ad4-es"><h3>{p["l"]}</h3><p><b>{p["t"]}</b> {p["d"]}</p></div>' for i,p in enumerate(P))
    V.append(('Elenco essenziale',sec(10,head+f'<div class="ad4-ess rv">{es}</div>'+PF)))
    # Fabio 08:49: tolte le altre soluzioni, resta solo questa al posto della 18
    h=h[:a]+f'<div class="alt on" data-a="18">{V[0][1]}</div>'+h[b:]
    i=h.index('META=')+5;d,k=json.JSONDecoder().raw_decode(h[i:])
    nm=d['adozione']['a'];nm+=['']*(18-len(nm));del nm[18:];nm[17]=V[0][0]
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+k:]
    return h.replace('</body>','<style>'+CSS+'</style></body>',1)
CSS=r'''
.ad4{--ln:rgba(18,19,20,.12);--mu:#5E605D;--ink:#121314}
.ad4 .ad4-ic{width:48px;height:48px;border-radius:14px;background:#E6E6E3;color:#4A4C49;display:grid;place-items:center;flex:none}.ad4 .ad4-ic svg{width:22px;height:22px}
.ad4 .ad4-l{margin:0 0 10px!important;font-size:12px!important;line-height:1.3!important;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#888A87!important}
.ad4 h3{margin:0 0 12px;font-size:24px;line-height:1.2;font-weight:640;letter-spacing:-.02em;color:var(--ink)}
.ad4 .w p:not(.ad4-l):not(.lab):not(.txt){margin:0;font-size:18.72px;line-height:1.5;color:var(--mu)}
.ad4 .ad4-k{font-size:12px!important;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#888A87!important;margin:0 0 10px!important;line-height:1.3!important}
.ad4 .w .ad4-w{color:var(--ink)!important;font-weight:500}
.ad4-pan{border:1px solid var(--ln);border-radius:28px;overflow:hidden}
.ad4-pf{display:grid;grid-template-columns:48px 1fr;gap:20px;align-items:center;margin-top:20px;padding:20px 24px;border-radius:20px;background:#F4F4F2}.ad4-pf b{color:var(--ink);font-weight:640}
.ad4 .ad4-pf p{font-size:16px!important}
.ad4 .g.hd{margin-bottom:56px}
/* 1 */
.ad4-tr{display:grid;grid-template-columns:repeat(12,1fr);gap:20px;padding:32px 36px;border-top:1px solid var(--ln)}.ad4-tr:first-child{border-top:0}
.ad4-c1{grid-column:span 4;display:flex;flex-direction:column;gap:16px;align-items:flex-start}.ad4-c1 .ad4-l{margin:0!important}
.ad4-1 .ad4-c2{grid-column:span 3}.ad4-1 .ad4-c3{grid-column:span 5}.ad4-1 .ad4-wide{grid-column:span 8}
.ad4-tf{background:#F4F4F2}
/* 2 */
.ad4-two{display:grid;grid-template-columns:8fr 4fr}
.ad4-lst .ad4-r{display:grid;grid-template-columns:48px 1fr;gap:24px;padding:32px 36px;border-top:1px solid var(--ln)}.ad4-lst .ad4-r:first-child{border-top:0}
.ad4-sd{background:#F4F4F2;padding:32px 36px;display:flex;flex-direction:column;align-items:flex-start;border-left:1px solid var(--ln)}.ad4-sd .ad4-ic{margin-bottom:auto;background:#E6E6E3}.ad4-sd .ad4-l{margin-top:40px!important}
/* 3 */
.ad4-quad{display:grid;grid-template-columns:1fr 1fr}
.ad4-q{padding:36px;display:flex;flex-direction:column;align-items:flex-start;border-top:1px solid var(--ln)}.ad4-q:nth-child(-n+2){border-top:0}.ad4-q:nth-child(even){border-left:1px solid var(--ln)}
.ad4-q .ad4-ic{margin-bottom:28px}.ad4-qf{background:#F4F4F2}
/* 4 */
.ad4-nrs{border-top:1px solid var(--ink)}
.ad4-nr{display:grid;grid-template-columns:repeat(12,1fr);gap:20px;padding:32px 0;border-bottom:1px solid var(--ln);align-items:start}
.ad4-n{grid-column:span 1;font-size:24px;font-weight:640;letter-spacing:-.02em;color:#B9BBB6;line-height:1.2;margin-top:23px}
.ad4-nh{grid-column:span 4}.ad4-nh h3{margin:0}.ad4-nr>p{grid-column:7/span 6;margin-top:23px!important}
/* 5 */
.ad4-split{display:grid;grid-template-columns:repeat(12,1fr);gap:20px}
.ad4-sh{grid-column:span 5;padding-right:20px}.ad4-sh .lab{margin-bottom:24px}.ad4-sh h2{margin:0 0 24px}
.ad4-5 .ad4-lst{grid-column:7/span 6;border-top:1px solid var(--ink)}
.ad4-5 .ad4-lst .ad4-r{padding:28px 0;border-top:0;border-bottom:1px solid var(--ln)}.ad4-5 .ad4-rf{background:#F4F4F2;border-radius:20px;padding:28px 24px!important;margin-top:20px;border:0!important}
/* 6 */
.ad4-mxs{border-top:1px solid var(--ink)}
.ad4-mx{display:grid;grid-template-columns:3fr 3fr 3fr 3fr;gap:20px;padding:28px 0;border-bottom:1px solid var(--ln);align-items:start}
.ad4-mh{padding:14px 0}.ad4-mh span{font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#888A87}
.ad4-6 .ad4-c1{grid-column:auto;flex-direction:row;align-items:center;gap:16px}.ad4-6 .ad4-c1 b{font-size:24px;font-weight:640;letter-spacing:-.02em;color:var(--ink)}
.ad4 .w .ad4-ob{color:var(--ink)!important;font-weight:600}
.ad4-mx>p{padding-top:10px}
/* 7 */
.ad4-sks{border-top:1px solid var(--ink)}
.ad4-sk{display:grid;grid-template-columns:repeat(12,1fr);gap:20px;padding:36px 0;border-bottom:1px solid var(--ln)}
.ad4-skn{grid-column:span 4;display:flex;align-items:center;gap:16px}.ad4-skn h3{margin:0;font-size:28px}
.ad4-sk dl{grid-column:5/span 8;display:grid;grid-template-columns:2fr 6fr;gap:14px 20px;margin:0}
.ad4-sk dt{font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#888A87;padding-top:5px}
.ad4-sk dd{margin:0;font-size:18.72px;line-height:1.5;color:var(--mu)}.ad4-sk dd:nth-of-type(-n+3){color:var(--ink);font-weight:500}
/* 8 */
.ad4-tls{position:relative}
.ad4-tl{display:grid;grid-template-columns:repeat(12,1fr);gap:20px;position:relative;padding:0 0 44px}
.ad4-tl::before{content:"";position:absolute;left:7px;top:14px;bottom:-14px;width:1px;background:var(--ln)}.ad4-tl:last-child::before{display:none}.ad4-tl:last-child{padding-bottom:0}
.ad4-dot{grid-column:1;width:15px;height:15px;border-radius:50%;background:#fff;border:1px solid var(--ink);margin-top:6px;position:relative;z-index:1}
.ad4-dot::after{content:"";position:absolute;inset:3px;border-radius:50%;background:#8EFF01}
.ad4-th{grid-column:2/span 4}.ad4-th h3{margin:0}.ad4-tl>p{grid-column:7/span 6;margin-top:23px!important}
/* 9 */
.ad4-sts{display:flex;flex-direction:column;gap:12px}
.ad4-st{display:grid;grid-template-columns:repeat(12,1fr);gap:20px;padding:32px 36px}.ad4-st>div:last-child{grid-column:span 8}
/* 10 */
.ad4-ess{border-top:1px solid var(--ink)}
.ad4-es{display:grid;grid-template-columns:repeat(12,1fr);gap:20px;padding:32px 0;border-bottom:1px solid var(--ln)}
.ad4-es h3{grid-column:span 5;margin:0}.ad4-es p{grid-column:7/span 6}.ad4-es b{color:var(--ink);font-weight:600}
@media(max-width:900px){
.ad4 .g.hd{margin-bottom:36px}
.ad4 h3{font-size:20px;margin-bottom:10px}.ad4 .w p:not(.ad4-l):not(.lab):not(.txt),.ad4-sk dd{font-size:16px}
.ad4-tr,.ad4-nr,.ad4-split,.ad4-sk,.ad4-tl,.ad4-st,.ad4-es{grid-template-columns:1fr;gap:12px}
.ad4-tr>*,.ad4-nr>*,.ad4-split>*,.ad4-sk>*,.ad4-st>*,.ad4-es>*{grid-column:1/-1!important}
.ad4-tr,.ad4-lst .ad4-r,.ad4-sd,.ad4-q,.ad4-st{padding:24px}
.ad4-c1{flex-direction:row;align-items:center}
.ad4-two,.ad4-quad{grid-template-columns:1fr}.ad4-sd{border-left:0;border-top:1px solid var(--ln)}.ad4-q{border-left:0!important;border-top:1px solid var(--ln)!important}.ad4-q:first-child{border-top:0!important}
.ad4-n,.ad4-nr>p,.ad4-tl>p{margin-top:0!important}
.ad4-sh{padding:0;margin-bottom:24px}
.ad4-mh{display:none}.ad4-mx{grid-template-columns:1fr;gap:8px}.ad4-mx>p{padding-top:0}
.ad4-sk dl{grid-template-columns:1fr;gap:4px}.ad4-sk dd{margin-bottom:12px}
.ad4-tl{grid-template-columns:15px 1fr;column-gap:16px;padding-bottom:32px}.ad4-tl>.ad4-th,.ad4-tl>p{grid-column:2!important}.ad4-tl::before{left:7px}.ad4-dot{grid-column:1;grid-row:1/span 2}
.ad4-pf{grid-template-columns:40px 1fr;gap:16px;padding:18px}.ad4-pf .ad4-ic{width:40px;height:40px}
}
'''
# Fabio 27/12 08:28: scelto il layout 2 (Tabella in pannello, alt 19). Nome del percorso a sinistra più grande, come un titolino;
# riga della formazione finanziabile con lo stesso fondo delle altre.
CSS+=r'''
.ad4-1 .ad4-c1 .ad4-l{font-size:20px!important;line-height:1.25!important;font-weight:640!important;letter-spacing:-.01em;text-transform:none;color:#121314!important}
.ad4-1 .ad4-tf{background:transparent}
@media(max-width:900px){.ad4-1 .ad4-c1 .ad4-l{font-size:18px!important}}
'''
# Fabio 08:32: anche la fascia della formazione finanziabile con il filetto e il fondo trasparente, come il pannello dei corsi
CSS+=r'''
.ad4-1 .ad4-pf{background:transparent;border:1px solid rgba(18,19,20,.12);border-radius:28px;padding:24px 36px}
@media(max-width:900px){.ad4-1 .ad4-pf{padding:20px 24px}}
'''
# Fabio 08:37: i tre corsi uno accanto all'altro, sempre in un unico pannello (colonne separate da filetti)
CSS+=r'''
.ad4-1 .ad4-pan{display:grid;grid-template-columns:repeat(3,1fr)}
.ad4-1 .ad4-tr{display:flex;flex-direction:column;gap:0;padding:36px;border-top:0;border-left:1px solid rgba(18,19,20,.12)}.ad4-1 .ad4-tr:first-child{border-left:0}
.ad4-1 .ad4-c1{gap:24px;margin-bottom:24px}
.ad4-1 .ad4-c2{padding:20px 0;margin-bottom:24px;border-top:1px solid rgba(18,19,20,.12);border-bottom:1px solid rgba(18,19,20,.12)}
.ad4-1 .ad4-c1 .ad4-l{min-height:2.5em}
@media(max-width:900px){.ad4-1 .ad4-pan{grid-template-columns:1fr}.ad4-1 .ad4-tr{border-left:0;border-top:1px solid rgba(18,19,20,.12);padding:24px}.ad4-1 .ad4-tr:first-child{border-top:0}.ad4-1 .ad4-c1{gap:16px;margin-bottom:16px}.ad4-1 .ad4-c1 .ad4-l{min-height:0}.ad4-1 .ad4-c2{padding:14px 0;margin-bottom:16px}}
'''
# Fabio 08:41: via «Per chi»; nome del corso accanto all'icona; sotto l'obiettivo più grande, come i titoli delle card di Perché Dmood Intelligence
CSS+=r'''
.ad4-1 .ad4-c1{flex-direction:row;align-items:center;gap:16px;margin-bottom:32px}
.ad4-1 .ad4-c1 .ad4-l{font-size:18px!important;min-height:0}
.ad4-1 .ad4-c3 h3{font-size:31.68px;line-height:1.1;letter-spacing:-.04em;margin-bottom:16px}
@media(max-width:900px){.ad4-1 .ad4-c1{margin-bottom:20px}.ad4-1 .ad4-c1 .ad4-l{font-size:17px!important}.ad4-1 .ad4-c3 h3{font-size:22px}}
'''
# Fabio 08:46: nome del corso più piccolo su due righe, alto quanto l'icona; obiettivo più piccolo (come gli h3 delle altre sezioni)
CSS+=r'''
.ad4-1 .ad4-c1 .ad4-l{font-size:16px!important;line-height:1.35!important;letter-spacing:0}
.ad4-1 .ad4-c3 h3{font-size:24px;line-height:1.2;letter-spacing:-.02em;margin-bottom:12px}
@media(max-width:900px){.ad4-1 .ad4-c1 .ad4-l{font-size:15px!important}.ad4-1 .ad4-c3 h3{font-size:20px}}
'''
CSS+=r'''
.ad4-1 .ad4-op>.ad4-ic{margin-bottom:28px}.ad4-1 .ad4-op h3{font-size:24px;line-height:1.2;letter-spacing:-.02em;margin:0 0 12px}
@media(max-width:900px){.ad4-1 .ad4-op>.ad4-ic{margin-bottom:20px}.ad4-1 .ad4-op h3{font-size:20px}}
'''
CSS+=r'''
.ad4-1 .ad4-op .lab{margin:0 0 12px!important}
.ad4-1 .ad4-op h3{font-size:25.2px;line-height:1.2;letter-spacing:-.02em;margin:0 0 12px}
.ad4-1 .w .ad4-op p.ad4-d{font-size:16px!important;line-height:1.55!important}.ad4-1 .ad4-op .lab{color:#121314!important}
@media(max-width:900px){.ad4-1 .ad4-op h3{font-size:21px}}
'''
# Fabio 08:57: senza quadratino accanto a «Per il management» ecc.
CSS+=r'''
html body main .ad4-1 .ad4-op .lab::before,html body main .ad4-1 .ad4-op .lab::after{display:none!important;content:none!important}
html body main .ad4-1 .ad4-op .lab{padding-left:0!important;gap:0!important}
'''
