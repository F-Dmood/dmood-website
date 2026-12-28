# My Agent: 10 concept di animazione dentro la card (Fabio, 2026-12-14). Base: versione 5 di
# intelligence-card (card chiare sul verdone), con la schermata che riempie lo spazio della card.
import os,json
OUT=os.path.dirname(os.path.abspath(__file__))
IC=os.path.join(OUT,'..','intelligence-card','build.py')
g4={'__file__':IC,'__name__':'lib'}
exec(open(IC).read(),g4)
G=g4['G'];css=g4['css'];C=g4['C'];SCR=g4['SCR'];ico=G['ico'];hdA=G['hdA'];AR=g4['AR']
def r(cls,t,i,ex=''): return f'<div class="{cls}" style="--d:{i}{ex}">{t}</div>'
SH='<div class="sh"><i></i>My Agent · attivo</div>'
def A1(): return SH+r('msg','Prepara il riepilogo dei contratti in scadenza a marzo.',0)+r('stp','<b>✓</b> 38 contratti letti dal gestionale',1)+r('stp','<b>✓</b> Modulo Smart Report applicato',2)+r('stp','<b>✓</b> Riepilogo inviato all\'ufficio acquisti',3)+r('res','<p>Riepilogo contratti · marzo</p><span style="--w:90%"></span><span style="--w:72%"></span><span style="--w:80%"></span>',4)
def A2(): return SH+'<div class="inp"><span class="ty">Prepara la bozza di risposta al cliente Rossi</span><i class="caret"></i></div>'+r('think','<i></i><i></i><i></i>',1.6)+'<div class="doc">'+''.join(r('ln','',2.2+j*.35,f';--w:{w}%') for j,w in enumerate([46,92,88,95,60,84,70]))+'</div>'+r('ok2','Bozza pronta per la revisione',5)
def A3():
    T=[('08:30','Posta smistata','42 email'),('09:15','Agenda aggiornata','3 riunioni'),('11:00','Report vendite inviato','Direzione'),('14:30','Scadenze registrate','5 contratti'),('17:45','Sintesi della giornata','pronta')]
    return SH+'<div class="tml"><span class="tbar"></span>'+''.join(r('tr',f'<b>{h}</b><span>{a}</span><em>{c}</em>',j*.9) for j,(h,a,c) in enumerate(T))+'</div>'
def A4():
    M=[('Smart Inbox',0),('Smart Extract',0),('Smart Report',0),('Smart Writer',0),('Ask Knowledge',0),('Offerte fornitori',1)]
    return SH+'<div class="inp sm"><span class="ty">Analizza le offerte dei fornitori</span></div><div class="mg">'+''.join(f'<div class="mt{" cu" if c else ""}" style="--d:{[1.2,1.8,0,3,0,2.4][j]}"><span>{n}</span><small>{"Su misura" if c else "Base"}</small></div>' for j,(n,c) in enumerate(M))+'</div>'+r('ok2','Confronto pronto · 4 offerte',4)
def A5():
    E=[('Studio Verdi','Richiesta preventivo','Risposta pronta'),('Fornitore Alfa','Fattura di novembre','Inoltrata ad Amministrazione'),('Ufficio legale','Rinnovo contratto','Scadenza in agenda'),('Newsletter','Aggiornamenti di settore','Archiviata')]
    return SH.replace('My Agent · attivo','My Agent · posta in arrivo')+''.join(f'<div class="em"><div><b>{a}</b><span>{b}</span></div><em style="--d:{j*1.1+.6}">{c}</em></div>' for j,(a,b,c) in enumerate(E))
def A6():
    S=['CRM','ERP','Posta','Calendario','Documenti']
    L=[('Ordini letti dal CRM',0),('Stato aggiornato nell\'ERP',1),('Conferma inviata al cliente',2),('Consegna fissata in calendario',3),('Documento di trasporto archiviato',4)]
    return SH+'<div class="sys">'+''.join(f'<span style="--d:{j}">{s}</span>' for j,s in enumerate(S))+'</div><div class="log">'+''.join(r('lg',f'<i></i>{t}',d) for t,d in L)+'</div>'
def A7():
    return SH.replace('attivo','sempre attivo')+'<div class="clk">'+''.join(f'<span style="--k:{j}">{h}</span>' for j,h in enumerate(['19:00','23:00','03:00','07:00']))+'</div><div class="cnt"><b class="nn"></b><span>attività completate fuori orario</span></div>'+r('stp','<b>✓</b> Report settimanale preparato',1)+r('stp','<b>✓</b> Ordini notturni verificati',2.4)+r('stp','<b>✓</b> Agenda del mattino pronta',3.8)
def A8():
    return SH+r('msg','Invia l\'ordine 4821 al fornitore appena è disponibile il budget.',0)+r('prop','<p class="lab2">Azione proposta</p><b>Invio ordine 4821 · Fornitore Alfa</b><span>Importo 12.400 € · Budget Q1 disponibile</span><div class="btns"><u>Modifica</u><u class="ap">Approva</u></div>',1)+r('ok2','Ordine inviato · 10:42',3.6)+r('nt','L\'agente agisce nel perimetro autorizzato dalla persona.',4.4)
def A9():
    return SH+'<div class="inp sm"><span class="ty">Crea il report trimestrale del reparto</span></div><div class="doc d2">'+r('ln h','',1,';--w:52%')+''.join(r('ln','',1.4+j*.3,f';--w:{w}%') for j,w in enumerate([94,86,90]))+'<div class="ch">'+''.join(f'<s style="--h:{h}%;--d:{2.6+j*.2}"></s>' for j,h in enumerate([40,62,55,78,70,92]))+'</div></div>'+r('ok2','Report pronto · 6 pagine',4.6)
def A10():
    P=[('Riassumi la riunione di ieri','Sintesi inviata ai partecipanti'),('Trova il contratto con Fornitore Alfa','Contratto aperto · scade a marzo'),('Prepara l\'agenda di domani','4 impegni, 1 conflitto risolto'),('Rispondi alle richieste di preventivo','3 bozze pronte per la revisione')]
    return SH+'<div class="rot">'+''.join(f'<div class="rp" style="--k:{j}"><p class="ask"><span class="ty2">{a}</span></p><p class="ans">✓ {b}</p></div>' for j,(a,b) in enumerate(P))+'</div><div class="dots4">'+''.join(f'<i style="--k:{j}"></i>' for j in range(4))+'</div>'
V=[("Passi in sequenza","La richiesta, i passaggi spuntati uno dopo l'altro e il risultato finale.",A1),
("Scrittura dal vivo","La richiesta si scrive lettera per lettera, l'agente elabora, il documento si compone riga per riga.",A2),
("Una giornata dell'agente","Una linea del tempo che scorre: cosa ha già fatto l'agente durante la giornata.",A3),
("Moduli che si accendono","Un compito e la griglia degli AI Modules: si accendono quelli usati, di base e su misura.",A4),
("Posta gestita","Una casella di posta: a ogni email l'agente assegna l'azione svolta.",A5),
("Sistemi collegati","I sistemi aziendali si illuminano mentre scorre il registro delle operazioni.",A6),
("Sempre attivo","Un orologio che corre nella notte e il contatore delle attività svolte fuori orario.",A7),
("Per conto della persona","L'agente propone un'azione, la persona approva, l'ordine parte.",A8),
("Report che si costruisce","Righe e grafico che si compongono fino al report pronto.",A9),
("Richieste che cambiano","Quattro richieste diverse che si alternano, ognuna con il suo risultato.",A10)]
EXTRA=r'''
/* My Agent: schermata che riempie la card */
.ma .cd{min-height:700px}
.ma .cd .scr{flex:1;width:100%;max-width:none;min-height:360px;font-size:15px;gap:12px;padding:24px 24px 30px}
.ma .cd .bl{margin-bottom:28px}
.scr [style*="--d"]{animation:ap 12s var(--ease) infinite both;animation-delay:calc(var(--d)*1s)}
.lt .scr .res{background:#1A3022;border-radius:12px;padding:14px;display:flex;flex-direction:column;gap:8px}.res p{margin:0 0 4px;font-weight:600}
.res span,.ln{display:block;height:8px;border-radius:6px;background:#2F4D37;width:var(--w)}
.inp{display:flex;align-items:center;gap:2px;background:#1A3022;border-radius:14px;padding:14px 16px;font-weight:500;font-size:16px;white-space:nowrap;overflow:hidden}.inp.sm{font-size:15px;padding:12px 14px}
.ty{display:inline-block;animation:ty 12s steps(44) infinite}@keyframes ty{0%{clip-path:inset(0 100% 0 0)}12%,92%{clip-path:inset(0 0 0 0)}100%{clip-path:inset(0 100% 0 0)}}
.caret{display:inline-block;width:2px;height:1.1em;background:#8EFF01;animation:bk 1s steps(1) infinite}@keyframes bk{50%{opacity:0}}
.think{display:flex;gap:6px;padding:6px 4px}.think i{width:8px;height:8px;border-radius:50%;background:#8EFF01;animation:bo 1s ease-in-out infinite}.think i:nth-child(2){animation-delay:.15s}.think i:nth-child(3){animation-delay:.3s}
@keyframes bo{50%{transform:translateY(-5px);opacity:.4}}
.think{animation-name:ap,none}
.doc{background:#1A3022;border-radius:14px;padding:18px;display:flex;flex-direction:column;gap:10px;flex:1}
.doc .ln{animation:lw 12s var(--ease) infinite both!important;animation-delay:calc(var(--d)*1s)!important;background:#3A5C42}.doc .ln.h{height:12px;background:#8EFF01;opacity:.8}
@keyframes lw{0%,3%{width:0}10%,90%{width:var(--w)}97%,100%{width:0}}
.ok2{align-self:flex-start;font-size:13px;font-weight:600;padding:7px 14px;border-radius:99px;background:#8EFF01;color:#0E1A12}
.tml{position:relative;padding-left:26px;display:flex;flex-direction:column;gap:12px;flex:1}
.tbar{position:absolute;left:6px;top:6px;width:2px;bottom:6px;background:#27402E;overflow:hidden}.tbar::after{content:"";position:absolute;left:0;top:0;width:100%;background:#8EFF01;animation:tb 12s linear infinite}
@keyframes tb{0%{height:0}45%,92%{height:100%}100%{height:0}}
.tr{display:grid;grid-template-columns:56px 1fr auto;gap:12px;align-items:center;background:#1A3022;border-radius:12px;padding:12px 14px;position:relative}.tr::before{content:"";position:absolute;left:-25px;width:10px;height:10px;border-radius:50%;background:#8EFF01}
.tr b{font-size:13px;color:#93A396}.tr span{font-weight:500}.tr em{font-style:normal;font-size:12px;color:#93A396}
.mg{display:grid;grid-template-columns:1fr 1fr;gap:10px;flex:1}
.mt{border-radius:14px;padding:14px;background:#1A3022;display:flex;flex-direction:column;justify-content:space-between;min-height:74px;animation:ml 12s var(--ease) infinite!important;animation-delay:calc(var(--d)*1s)!important}
.mt span{font-weight:600}.mt small{font-size:11px;color:#93A396;font-weight:600}.mt.cu small{color:#C9F59A}.mt.cu{outline:1px dashed rgba(142,255,1,.5);outline-offset:-1px}
@keyframes ml{0%,4%{background:#1A3022;color:#EEF2EA}9%,30%{background:#8EFF01;color:#0E1A12}40%,100%{background:#1A3022;color:#EEF2EA}}
.mg .mt[style*="--d:0"]{animation:none!important;opacity:.45}
.em{display:flex;justify-content:space-between;align-items:center;gap:12px;background:#1A3022;border-radius:12px;padding:12px 14px}.em div{display:flex;flex-direction:column}.em b{font-size:14px}.em span{font-size:13px;color:#93A396}
.em em{font-style:normal;font-size:12px;font-weight:600;padding:5px 11px;border-radius:99px;background:#8EFF01;color:#0E1A12;white-space:nowrap}
.sys{display:flex;flex-wrap:wrap;gap:8px}.sys span{font-size:13px;font-weight:600;padding:8px 14px;border-radius:99px;background:#1A3022;animation:sl 12s infinite!important;animation-delay:calc(var(--d)*1.3s + .4s)!important}
@keyframes sl{0%,3%{background:#1A3022;color:#EEF2EA}6%,18%{background:#8EFF01;color:#0E1A12}24%,100%{background:#1A3022;color:#EEF2EA}}
.log{display:flex;flex-direction:column;gap:8px;flex:1;font-family:ui-monospace,Menlo,monospace;font-size:13px}.lg{display:flex;gap:10px;align-items:center;padding:8px 0;border-bottom:1px solid #1F3526}.lg i{width:6px;height:6px;border-radius:50%;background:#8EFF01}
.log .lg{animation-delay:calc(var(--d)*1.3s + .6s)!important}
.clk{position:relative;height:84px;overflow:hidden}.clk span{position:absolute;left:0;top:0;font-size:72px;font-weight:600;letter-spacing:-.05em;line-height:1;opacity:0;animation:ck 12s infinite;animation-delay:calc(var(--k)*3s)}
@keyframes ck{0%{opacity:0;transform:translateY(30px)}4%,22%{opacity:1;transform:none}27%,100%{opacity:0;transform:translateY(-30px)}}
@property --n{syntax:'<integer>';inherits:false;initial-value:0}
.cnt{display:flex;align-items:baseline;gap:12px}.nn{--n:0;counter-reset:n var(--n);font-size:44px;font-weight:600;color:#8EFF01;letter-spacing:-.04em;animation:cn 12s linear infinite}.nn::after{content:counter(n)}.cnt span{color:#93A396;font-weight:500}
@keyframes cn{0%{--n:0}80%,100%{--n:14}}
.prop{background:#1A3022;border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:6px}.lab2{margin:0;font-size:12px;font-weight:600;color:#93A396}.prop b{font-size:16px}.prop span{color:#93A396;font-size:14px}
.btns{display:flex;gap:8px;margin-top:10px}.btns u{text-decoration:none;font-size:14px;font-weight:600;padding:9px 16px;border-radius:99px;border:1px solid #2F4D37}
.btns .ap{animation:pr 12s infinite}@keyframes pr{0%,22%{background:none;color:#EEF2EA;transform:none}25%{transform:scale(.92);background:#8EFF01;color:#0E1A12}28%,92%{transform:none;background:#8EFF01;color:#0E1A12}100%{background:none;color:#EEF2EA}}
.nt{font-size:13px;color:#93A396}
.d2{gap:12px}.ch{display:flex;align-items:flex-end;gap:10px;height:110px;margin-top:8px}.ch s{flex:1;background:#8EFF01;border-radius:6px 6px 0 0;height:var(--h);opacity:.85;animation:ch 12s var(--ease) infinite both!important;animation-delay:calc(var(--d)*1s)!important;transform-origin:bottom}
@keyframes ch{0%,3%{transform:scaleY(0)}10%,90%{transform:scaleY(1)}97%,100%{transform:scaleY(0)}}
.rot{position:relative;flex:1;min-height:220px}.rp{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;gap:18px;opacity:0;animation:rp 16s infinite;animation-delay:calc(var(--k)*4s)}
@keyframes rp{0%{opacity:0}3%,22%{opacity:1}25%,100%{opacity:0}}
.ask{margin:0;font-size:clamp(22px,1.9vw,28px);font-weight:600;letter-spacing:-.03em;line-height:1.2}
.ty2{display:inline;animation:t2 16s steps(30) infinite;animation-delay:inherit}
.rp .ty2{animation-delay:calc(var(--k)*4s)}
@keyframes t2{0%{clip-path:inset(0 100% 0 0)}9%,100%{clip-path:inset(0 0 0 0)}}
.ans{margin:0;align-self:flex-start;font-size:14px;font-weight:600;padding:8px 14px;border-radius:99px;background:#8EFF01;color:#0E1A12;opacity:0;animation:an 16s infinite;animation-delay:calc(var(--k)*4s)}
@keyframes an{0%,10%{opacity:0}13%,22%{opacity:1}25%,100%{opacity:0}}
.dots4{display:flex;gap:6px}.dots4 i{width:22px;height:4px;border-radius:4px;background:#27402E;position:relative;overflow:hidden}.dots4 i::after{content:"";position:absolute;inset:0;background:#8EFF01;transform:scaleX(0);transform-origin:left;animation:dt 16s linear infinite;animation-delay:calc(var(--k)*4s)}
@keyframes dt{0%{transform:scaleX(0)}25%{transform:scaleX(1)}25.1%,100%{transform:scaleX(0)}}
@media(prefers-reduced-motion:reduce){.rp:not([style*="--k:0"]){display:none}.rp,.ans,.clk span[style*="--k:3"]{opacity:1}}
'''
css+=EXTRA
def S(inner): return f'<section class="sec night ic4s"><div class="w">{hdA(G["I_LAB"],G["I_TIT"],G["I_TX"])}{inner}</div></section>'
def page(f):
    cards=''
    for i in range(4):
        n,k,t,d,bl=C[i]
        scr=f'<div class="scr">{f()}</div>' if i==0 else SCR[k]()
        cards+=f'''<article class="cd rv"><div class="cdh"><div class="cdn">{ico(k)}<h3>{n}</h3></div><a class="pill" href="#">Dettagli {AR}</a></div><p class="ldl">{t}</p><p class="txt s">{d}</p><ul class="bl">{''.join(f"<li>{x}</li>" for x in bl)}</ul>{scr}</article>'''
    return S(f'<div class="c2 blk lt ma">{cards}</div>')
TOP=G['H_aurora']()+G['M_box']('paper')
REST=g4['REST']
VARS=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{page(f)}</div>' for i,(_,_,f) in enumerate(V))
META=json.dumps([[n,d] for n,d,_ in V],ensure_ascii=False)
js=g4['js'].replace('intel-card-v1/','myagent-v1/').replace(g4['META'],META)
html=g4['html']
import re
html=re.sub(r'<style>.*?</style>',lambda m:'<style>'+css+'</style>',html,count=1,flags=re.S)
html=re.sub(r'<main>.*?</main>',lambda m:f'<main><div>{TOP}</div><div class="tgt"></div>{VARS}<div>{REST}</div></main>',html,count=1,flags=re.S)
html=re.sub(r'<script>.*?</script>',lambda m:'<script>'+js+'</script>',html,count=1,flags=re.S)
html=html.replace('Dmood · Dmood Intelligence a card, 6 alternative','Dmood · My Agent, 10 animazioni')
html=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Dieci modi di animare la piccola schermata di My Agent nella sezione Dmood Intelligence della homepage Dmood, con card chiare sul verde scuro. Ogni versione mostra un concept diverso: passi, scrittura dal vivo, giornata, moduli, posta, sistemi, sempre attivo, approvazione, report, richieste. Si votano dalla barra in basso.">',html,count=1)
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html),html.count('class="vr'),'myagent-v1' in html)
