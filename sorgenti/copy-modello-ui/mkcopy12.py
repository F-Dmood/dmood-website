import re,json,os
_src=open('/tmp/mkperc_v.py').read()
exec(_src[:_src.index('pages=BASEPAGE')])
EYE="Cos'è il modello AI First"
HERO_=hero("Guidiamo le organizzazioni",'verso il modello <em class="lime">AI First.</em>',"Installiamo l'infrastruttura di intelligenza artificiale, formiamo le persone a usarla e restiamo accanto all'azienda quando il modello è a regime.")
# (nome, nota, titolo, [paragrafi], titolo box, [voci box], chiusura box (dato o frase))
G='<p class="bxn"><b>+25%</b> di risultati di business per le aziende AI First entro il 2028. <span>Gartner, 2025</span></p>'
A='<p class="bxn"><b>60%</b> del tempo di lavoro va nel coordinamento tra persone e funzioni. <span>Asana, Anatomy of Work Index</span></p>'
V=[
("Il valore nel modo di lavorare","Il titolo dà il contesto: dove nasce il valore dell'AI. Il testo definisce il modello e argomenta i due livelli.",
 "Il modello AI First è il futuro dell'organizzazione aziendale.",
 ["AI First è il modello organizzativo che integra l'intelligenza artificiale in ogni processo dell'azienda, compresi quelli critici. Ci crediamo perché l'AI crea valore quando passa da strumento di pochi a parte del lavoro di tutti.",
  "Il primo effetto riguarda le attività: richieste, documenti e analisi si completano in meno tempo e con maggiore precisione. Il secondo riguarda l'organizzazione, perché l'AI svolge il raccordo tra reparti che oggi assorbe gran parte delle giornate."],
 "Cosa ottiene l'azienda",["Attività più rapide e precise","Più lavoro gestito dalle stesse persone","Reparti collegati in automatico","Informazioni sempre allineate"],A),
("Un'unica organizzazione","Il titolo anticipa l'esito organizzativo. Il testo spiega che cos'è il modello e perché il valore maggiore sta nel collegamento tra funzioni.",
 "Il modello AI First trasforma l'azienda in un'unica organizzazione.",
 ["AI First è il modello organizzativo verso cui guidiamo le aziende: l'intelligenza artificiale entra in tutti i processi, anche in quelli critici, con regole, accessi e dati governati internamente.",
  "Nelle singole attività l'AI accelera il lavoro operativo. Tra le funzioni fa qualcosa di più: tiene insieme i passaggi, aggiorna i reparti coinvolti e porta avanti i processi. Per questo l'azienda guadagna in efficienza e in coesione."],
 "I due livelli del valore",["Operativo: compiti più veloci e accurati","Operativo: maggiore capacità a parità di persone","Organizzativo: processi uniti tra reparti","Organizzativo: continuità nel lavoro di ogni giorno"],G),
("Scelta organizzativa","Il titolo risponde all'obiezione \"è un progetto IT?\". Il testo definisce il modello e argomenta perché riguarda l'organizzazione.",
 "Il modello AI First è la scelta organizzativa che conta.",
 ["AI First è il modello organizzativo che integra l'intelligenza artificiale in ogni processo aziendale, compresi quelli critici. Per noi riguarda il modo in cui l'azienda lavora, prima ancora degli strumenti che usa.",
  "Le persone affidano all'AI la parte operativa delle attività e guadagnano tempo per il lavoro di valore. I reparti, collegati dall'AI, si passano informazioni e compiti in automatico: un ordine chiuso aggiorna produzione, logistica e fatturazione."],
 "Le condizioni che il modello crea",["Lavoro operativo più rapido","Qualità costante dell'output","Processi integrati tra funzioni","Conoscenza condivisa e aggiornata"],G),
("Dalle attività ai processi","Il titolo descrive l'estensione del modello. Il testo argomenta i due livelli con un esempio per ciascuno.",
 "Il modello AI First porta l'AI in ogni processo, dalle attività al lavoro tra reparti.",
 ["È il modello organizzativo in cui crediamo: l'intelligenza artificiale diventa parte stabile del lavoro, anche nei processi critici.",
  "Nelle attività quotidiane l'AI prepara, verifica e completa: una richiesta del cliente arriva già classificata, con la risposta impostata. Tra i reparti svolge il raccordo che di solito resta scoperto: una scadenza in amministrazione attiva da sola i compiti collegati negli acquisti."],
 "Cosa cambia",["Più produttività in ogni ruolo","Meno tempo sulle attività ripetitive","Passaggi automatici tra uffici","Stato dei processi sempre visibile"],A),
("Il risultato come contesto","Il titolo apre con il risultato atteso. Il testo spiega il modello che lo produce e i due livelli su cui agisce.",
 "Il modello AI First è la strada verso risultati migliori.",
 ["Secondo Gartner, entro il 2028 le aziende AI First otterranno il 25% di risultati in più. È il modello organizzativo su cui abbiamo costruito Dmood: l'intelligenza artificiale integrata in ogni processo, compresi quelli critici.",
  "Il modello agisce su due livelli. Rende più efficienti le singole attività, che richiedono meno tempo e producono più output. Collega i processi tra le funzioni, così l'organizzazione procede con continuità e prende decisioni su informazioni aggiornate."],
 "Da dove nasce il risultato",["Attività più efficienti","Maggiore capacità produttiva","Processi collegati tra funzioni","Decisioni su dati aggiornati"],A),
]
def sec(v):
    n,d,t,ps,bt,items,close=v
    left=''.join(f'<p class="txt arg rv">{p}</p>' for p in ps)
    box=f'<div class="c-5 c-r5 bx rv"><p class="bxt">{bt}</p><ul>'+''.join(f'<li>{x}</li>' for x in items)+f'</ul>{close}</div>'
    hd=f'<div class="g hd"><p class="lab c-12 rv">{EYE}</p><h2 class="c-8 rv">{t}</h2></div>'
    return f'<section class="sec paper aif ch"><div class="w">{hd}<div class="g blk cb"><div class="c-6">{left}</div>{box}</div></div></section>'
CSSC=r""".ch{border-radius:0 0 36px 36px;position:relative;z-index:1}
.ch .hd h2{margin:0}.cb{align-items:start;row-gap:40px}.arg{margin:0 0 22px;max-width:34em}.c-r5{grid-column:8/span 5}
.bx{background:#fff;border-radius:var(--r);padding:var(--pad)}.bxt{font-weight:600;font-size:clamp(19px,1.5vw,22px);margin:0 0 18px}
.bx ul{list-style:none;margin:0;padding:0}.bx li{display:flex;gap:12px;align-items:baseline;padding:9px 0;font-size:var(--t-b)}.bx li:before{content:"";flex:none;width:9px;height:9px;border-radius:2px;background:var(--k);transform:translateY(-2px)}
.bxn{margin:22px 0 0;padding-top:18px;border-top:1px solid var(--line);font-size:16px;line-height:1.45}.bxn b{font-size:30px;letter-spacing:-.03em;margin-right:6px}.bxn span{display:block;opacity:.55;font-size:13px;margin-top:4px}
@media(max-width:860px){.c-r5{grid-column:1/-1}}"""
pages=HERO_+''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">'+sec(v)+'</div>' for i,v in enumerate(V))
a=pg.index('<div id="infra">');b=pg.index('</main>')
pg=pg[:a]+f'<div id="infra">{pages}</div>'+pg[b:]
pg=pg.replace(json.dumps([[v['name'],v['desc']] for v in VF],ensure_ascii=False),json.dumps([[v[0],v[1]] for v in V],ensure_ascii=False)).replace("benefici-v1/","copy-modello-v7/")
pg=pg.replace("scrollTo({top:0,behavior:'instant'})));","document.querySelector('.vr.on .ch').scrollIntoView({behavior:'instant'})));",1)
pg=pg.replace("</style>",CSSPC+CSSC+"</style>",1)
pg=re.sub(r'<title>[^<]*</title>','<title>Dmood · Cos\'è il modello AI First, copy che argomenta</title>',pg)
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Cinque versioni del copy di Cos\'è il modello AI First nello stile del company profile: titolino, titolo di contesto, testo che argomenta, box con le voci.">',pg)
os.makedirs('/home/user/copy12',exist_ok=True);open('/home/user/copy12/index.html','w').write(pg);print(len(pg),pg.count('class="vr'),pg.count('aif ch'))
