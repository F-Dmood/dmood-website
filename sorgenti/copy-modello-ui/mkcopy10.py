import re,json,os
_src=open('/tmp/mkperc_v.py').read()
exec(_src[:_src.index('pages=BASEPAGE')])
EYE="Cos'è il modello AI First"
HERO_=hero("Guidiamo le organizzazioni",'verso il modello <em class="lime">AI First.</em>',"Installiamo l'infrastruttura di intelligenza artificiale, formiamo le persone a usarla e restiamo accanto all'azienda quando il modello è a regime.")
GA=('+25%','di risultati di business per le aziende AI First entro il 2028.','Gartner, 2025')
AS=('60%','del tempo di lavoro va nel coordinamento tra persone e funzioni.','Asana, Anatomy of Work Index')
# (nome, tecnica, titolo, testo a lato, box micro (lab,tit,testo,esempio), box macro, numeri, numeri prima)
V=[
("Minto: prima la conclusione","Il titolo anticipa la risposta: che cosa ottiene l'azienda. La definizione segue a lato.",
 "Un'azienda più efficiente e più connessa.",
 "Il modello AI First è un assetto organizzativo che porta l'intelligenza artificiale in tutti i processi, compresi quelli critici.",
 ("Nelle attività","Compiti più rapidi e precisi.","Le stesse persone gestiscono più lavoro, con maggiore accuratezza.","Le richieste dei clienti arrivano classificate, con una bozza di risposta."),
 ("Tra i reparti","Funzioni collegate in automatico.","L'AI svolge il raccordo tra gli uffici e tiene allineate le informazioni.","Un ordine chiuso aggiorna produzione, logistica e fatturazione."),[GA,AS],False),
("Obiezione: è solo tecnologia?","Il titolo risponde all'obiezione più comune dell'executive: l'AI come progetto IT.",
 "Una scelta organizzativa, prima che tecnologica.",
 "Il modello AI First ridisegna il modo di lavorare: l'intelligenza artificiale entra in ogni processo, anche critico, secondo regole definite dall'azienda.",
 ("Livello operativo","Più lavoro svolto, in meno tempo.","Ogni ruolo dispone di un assistente che prepara, verifica e completa.","Un report mensile si compone dai dati dei sistemi."),
 ("Livello organizzativo","Un'unica regia tra le funzioni.","Passaggi e aggiornamenti tra dipartimenti avvengono da soli.","Una scadenza in amministrazione attiva i compiti collegati in acquisti."),[GA,AS],False),
("Obiezione: e i processi critici?","Risponde al timore su sicurezza e controllo, poi mostra i benefici.",
 "L'AI anche nei processi critici, sotto il controllo dell'azienda.",
 "Il modello AI First è un assetto organizzativo che integra l'intelligenza artificiale in ogni flusso di lavoro. Dati, accessi e regole restano gestiti internamente.",
 ("Nel lavoro quotidiano","Attività veloci e accurate.","Documenti, richieste e analisi si preparano in una frazione del tempo.","Un contratto si legge con le clausole sensibili già evidenziate."),
 ("Tra le funzioni","Reparti che procedono insieme.","L'AI collega i reparti e porta avanti i passaggi.","Un reclamo avvia la verifica in qualità e informa il commerciale."),[GA,AS],False),
("SCQA: dal contesto alla risposta","Situazione e complicazione nel testo a lato; il titolo dà la risposta.",
 "Il valore dell'AI cresce quando collega i reparti.",
 "Oggi l'intelligenza artificiale aiuta singole persone. Il modello AI First la porta in ogni processo, anche critico, e la mette al servizio dell'intera organizzazione.",
 ("Nelle attività","Più produttività operativa.","Compiti ripetitivi più brevi, analisi più accurate.","Le email in arrivo sono smistate e pronte per la risposta."),
 ("Tra gli uffici","Più coordinamento tra le funzioni.","Informazioni e passaggi scorrono da un dipartimento all'altro.","Le decisioni di una riunione diventano incarichi assegnati nei team coinvolti."),[AS,GA],False),
("BAB: prima, dopo, ponte","Il titolo racconta il passaggio; il testo a lato presenta il modello come ponte.",
 "Dall'AI di pochi all'AI di tutta l'azienda.",
 "Il modello AI First è l'assetto organizzativo che compie questo passaggio: integra l'intelligenza artificiale in ogni processo, compresi quelli critici.",
 ("Prima: le attività","Ogni compito, più rapido.","Le persone affidano all'AI la parte operativa del lavoro.","Una pratica si compila partendo dai documenti ricevuti."),
 ("Dopo: l'organizzazione","Ogni reparto, collegato.","L'AI unisce i flussi delle diverse funzioni.","Una variazione di prezzo aggiorna listini, offerte e previsioni."),[GA,AS],False),
("PAS: problema, peso, soluzione","Apre con il problema misurato, ne mostra il peso, presenta il modello come soluzione. Numeri in alto.",
 "Il 60% del tempo va nel coordinamento. Qui interviene l'AI.",
 "Il modello AI First è un assetto organizzativo che affida all'intelligenza artificiale il raccordo tra le funzioni e la porta in ogni processo, anche critico.",
 ("Il lavoro operativo","Meno ore sulle attività ripetitive.","Bozze, verifiche e sintesi si preparano in automatico.","Un verbale arriva ai partecipanti a fine riunione."),
 ("Tra gli uffici","Allineamento continuo.","Aggiornamenti e passaggi avanzano con continuità.","Lo stato di un progetto è visibile a tutti i team coinvolti."),[AS,GA],True),
("FAB: dai vantaggi al beneficio","Il titolo è il beneficio finale; i box spiegano i vantaggi che lo producono.",
 "Più produttività, reparti allineati.",
 "È l'effetto del modello AI First: un assetto organizzativo che porta l'intelligenza artificiale in ogni processo, anche in quelli critici.",
 ("Nelle attività","Ogni attività richiede meno tempo.","Più volume di lavoro con le stesse risorse.","Un'offerta si imposta partendo dallo storico del cliente."),
 ("Tra i reparti","Le funzioni lavorano come un sistema.","L'AI tiene uniti i processi e le informazioni.","Un ordine chiuso aggiorna produzione e fatturazione."),[GA,AS],False),
("Domanda dell'executive","Il titolo risponde alla domanda implicita: che cosa cambia per noi?",
 "Cambia il modo in cui l'azienda lavora, ogni giorno.",
 "Il modello AI First è un assetto organizzativo: integra l'intelligenza artificiale nei compiti di ogni ruolo e nei passaggi tra le funzioni, anche quelli critici.",
 ("Nelle attività","Velocità e precisione.","Più risultati dalle stesse persone.","Una richiesta di un cliente riceve subito una risposta impostata."),
 ("Tra i processi","Continuità e coerenza.","L'AI fa da collegamento tra dipartimenti e unit.","Una scadenza in un ufficio mette in moto i compiti collegati negli altri."),[GA,AS],False),
("Il risultato in apertura","Anticipa il risultato con il dato Gartner, poi spiega il modello che lo produce. Numeri in alto.",
 "Le aziende AI First otterranno il 25% di risultati in più entro il 2028.",
 "Il modello AI First è un assetto organizzativo che integra l'intelligenza artificiale in ogni processo, compresi quelli critici.",
 ("Da dove nasce","Attività più efficienti.","Compiti più brevi, accurati e numerosi a parità di persone.","Un report si prepara da solo, dai dati dei sistemi."),
 ("Dove cresce","Processi uniti tra le funzioni.","L'AI svolge il raccordo che di solito resta scoperto.","Un ordine chiuso aggiorna produzione, logistica e fatture."),[GA,AS],True),
("Regola del tre","Tre frasi brevi e parallele nel titolo, per ritmo e memoria; la definizione completa a lato.",
 "In ogni processo. In ogni reparto. Anche dove conta di più.",
 "Il modello AI First è un assetto organizzativo che integra l'intelligenza artificiale nel lavoro quotidiano e nei passaggi tra le funzioni.",
 ("Le attività","Attività rapide e accurate.","Ogni ruolo lavora con un assistente dedicato.","Le richieste arrivano classificate, con la risposta impostata."),
 ("L'organizzazione","Uffici collegati tra loro.","Informazioni e consegne scorrono in automatico.","Le decisioni di una riunione diventano compiti nei team."),[GA,AS],False),
]
def box(b,cls,k):
    return f'<div class="c-6 {cls} lv rv">{ico(k)}<p class="lab">{b[0]}</p><h3>{b[1]}</h3><p class="txt s">{b[2]}</p><p class="egx">{b[3]}</p></div>'
def sec(v):
    n,d,t,s,mi,ma,nums,nf=v
    boxes=f'<div class="g blk">{box(mi,"lt","mi")}{box(ma,"c-6b dk","ma")}</div>'
    nm='<div class="g blk nums"><p class="lab c-12">I risultati</p>'+''.join(f'<div class="c-4 rv"><p class="num">{a}</p><p class="txt s">{b}</p><p class="src">Fonte: {c}</p></div>' for a,b,c in nums)+'</div>'
    body=nm+boxes if nf else boxes+nm
    return f'<section class="sec paper aif ch">{"<div class=w>"}{head(EYE,t,f"<p class=txt>{s}</p>")}{body}</div></section>'
CSSC=r""".egx{margin:18px 0 0;padding-top:16px;border-top:1px solid var(--line);font-size:16px;line-height:1.45;opacity:.75}.lv.dk .egx{border-color:rgba(238,242,234,.18)}
.ch{border-radius:0 0 36px 36px;position:relative;z-index:1}"""
pages=HERO_+''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">'+sec(v)+'</div>' for i,v in enumerate(V))
a=pg.index('<div id="infra">');b=pg.index('</main>')
pg=pg[:a]+f'<div id="infra">{pages}</div>'+pg[b:]
pg=pg.replace(json.dumps([[v['name'],v['desc']] for v in VF],ensure_ascii=False),json.dumps([[v[0],v[1]] for v in V],ensure_ascii=False)).replace("benefici-v1/","copy-modello-v5/")
pg=pg.replace("scrollTo({top:0,behavior:'instant'})));","document.querySelector('.vr.on .ch').scrollIntoView({behavior:'instant'})));",1)
pg=pg.replace("</style>",CSSPC+CSSC+"</style>",1)
pg=re.sub(r'<title>[^<]*</title>','<title>Dmood · copy di Cos\'è il modello AI First, dieci versioni</title>',pg)
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Dieci versioni del copy della sezione Cos\'è il modello AI First, con la UI della Home e tecniche di copy. Si votano dalla barra in basso.">',pg)
os.makedirs('/home/user/copy10',exist_ok=True);open('/home/user/copy10/index.html','w').write(pg);print(len(pg),pg.count('class="vr'),pg.count('aif ch'))
