import re,json,os
_src=open('/tmp/mkperc_v.py').read()
exec(_src[:_src.index('pages=BASEPAGE')])
EYE="Cos'è il modello AI First"
HERO_=hero("Guidiamo le organizzazioni",'verso il modello <em class="lime">AI First.</em>',"Installiamo l'infrastruttura di intelligenza artificiale, formiamo le persone a usarla e restiamo accanto all'azienda quando il modello è a regime.")
GA=('+25%','di risultati di business per le aziende AI First entro il 2028.','Gartner, 2025')
AS=('60%','del tempo di lavoro va nel coordinamento tra persone e funzioni.','Asana, Anatomy of Work Index')
V=[
("Definizione essenziale","Il titolo è la definizione in forma breve; a lato, che cosa comporta per l'azienda.",
 "Un modello organizzativo con l'AI in ogni processo.",
 "Anche nei processi critici: l'intelligenza artificiale lavora con regole, accessi e dati governati dall'azienda.",
 ("Nelle attività","Più lavoro, in meno tempo.","Richieste, documenti e report si preparano in automatico: le stesse persone completano più attività."),
 ("Tra le funzioni","Reparti allineati in automatico.","L'AI svolge il raccordo: un ordine chiuso aggiorna produzione, logistica e fatturazione."),[GA,AS],False),
("Definizione completa","Il titolo dice tutto: modello, ambito, processi critici. A lato, l'obiettivo.",
 "L'organizzazione che integra l'AI in ogni processo, anche critico.",
 "L'obiettivo è un'azienda più produttiva e più coesa, dove la tecnologia sostiene il lavoro di tutti i reparti.",
 ("Livello operativo","Produttività più alta.","Ogni compito richiede meno tempo: un contratto si legge con le clausole sensibili già evidenziate."),
 ("Livello organizzativo","Una sola regia tra i reparti.","Le informazioni passano da un ufficio all'altro: una scadenza in amministrazione attiva gli acquisti."),[GA,AS],False),
("Definizione e obiezione","Il titolo definisce; il testo a lato risponde all'obiezione \"è solo tecnologia?\".",
 "Un modo di organizzare l'azienda attorno all'intelligenza artificiale.",
 "È una scelta organizzativa prima che tecnologica: l'AI entra in ogni processo, compresi quelli critici, e cambia il modo di lavorare.",
 ("Nel lavoro quotidiano","Attività rapide e accurate.","Email, pratiche e analisi arrivano già preparate, pronte per la decisione."),
 ("Nei processi","Funzioni che procedono insieme.","Un reclamo avvia da solo la verifica in qualità e aggiorna il commerciale."),[GA,AS],False),
("Definizione e risultato (Minto)","Il titolo definisce; il testo a lato anticipa il risultato con il dato Gartner.",
 "Un modello in cui l'AI lavora in ogni processo aziendale.",
 "Secondo Gartner, entro il 2028 le aziende che lo adottano otterranno il 25% di risultati di business in più.",
 ("Nelle attività","Più output, stesse persone.","Bozze, verifiche e sintesi si producono in automatico e liberano tempo per il lavoro di valore."),
 ("Tra i reparti","Coordinamento automatico.","Le decisioni di una riunione diventano incarichi assegnati nei team coinvolti."),[AS],False),
("Definizione e problema (PAS)","Il titolo definisce; il testo a lato nomina il problema che il modello risolve. Numeri in alto.",
 "Un'organizzazione in cui l'AI fa parte di ogni processo, anche critico.",
 "Oggi il 60% del tempo di lavoro va nel coordinamento. Nel modello AI First questo raccordo passa all'intelligenza artificiale.",
 ("Il lavoro operativo","Ore restituite alle attività di valore.","I compiti ripetitivi si completano in automatico: un verbale arriva ai partecipanti a fine riunione."),
 ("Il coordinamento","Allineamento continuo tra gli uffici.","Lo stato di ogni progetto è aggiornato e visibile a tutti i team coinvolti."),[AS,GA],True),
("Definizione e confini","Il titolo definisce l'estensione: tutta l'azienda. A lato, i due livelli in una frase.",
 "Il modello organizzativo che porta l'AI in tutta l'azienda.",
 "Dalle attività di ogni ruolo ai passaggi tra i dipartimenti, compresi i processi critici.",
 ("Ogni ruolo","Più efficienza nel lavoro di tutti.","Ogni persona dispone di un assistente che prepara, verifica e completa: l'azienda produce di più."),
 ("Ogni dipartimento","Un'azienda che lavora come un sistema.","I flussi tra uffici si collegano: una variazione di prezzo aggiorna listini, offerte e previsioni."),[GA,AS],False),
("Definizione con i due livelli","Il titolo contiene già i due livelli; a lato, la garanzia sui processi critici.",
 "Un assetto organizzativo: l'AI in ogni attività e tra tutte le funzioni.",
 "Può entrare anche nei processi critici, perché dati, accessi e regole restano sotto il controllo dell'azienda.",
 ("Le attività","Velocità e precisione.","Una richiesta di un cliente arriva classificata, con la risposta già impostata."),
 ("Le funzioni","Continuità tra i reparti.","Un ordine chiuso aggiorna in tempo reale produzione, logistica e fatture."),[GA,AS],False),
("Definizione in due tempi","Titolo in due frasi: che cos'è, poi dove arriva. Ritmo breve.",
 "Un modello organizzativo. L'AI in ogni processo, anche nei più critici.",
 "Il valore cresce su due livelli: nel lavoro operativo e nel collegamento tra le funzioni.",
 ("Operativo","Più attività completate.","Report e pratiche si compongono dai dati dei sistemi aziendali."),
 ("Organizzativo","Uffici collegati tra loro.","Una scadenza in un reparto mette in moto i compiti collegati negli altri."),[GA,AS],False),
("Definizione dal compito al processo","Il titolo descrive l'estensione dal singolo compito ai processi tra reparti.",
 "L'AI integrata nell'organizzazione, dai singoli compiti ai processi tra reparti.",
 "Il modello AI First rende l'intelligenza artificiale parte del lavoro quotidiano, anche nelle aree più delicate.",
 ("I compiti","Tempi ridotti, qualità più alta.","Un'offerta si imposta partendo dallo storico del cliente, in pochi passaggi."),
 ("I processi","Raccordo affidato all'AI.","Le informazioni seguono il lavoro da un ufficio all'altro, sempre aggiornate."),[GA,AS],False),
("Definizione per stabilità","Il titolo mette l'accento sulla stabilità: l'AI come parte strutturale dell'azienda.",
 "Un modello che rende l'AI parte stabile dell'organizzazione.",
 "L'intelligenza artificiale entra in ogni processo, compresi quelli critici, e diventa il modo ordinario di lavorare.",
 ("Nell'operatività","Più capacità produttiva.","Le stesse persone gestiscono più pratiche, con maggiore accuratezza."),
 ("Nell'organizzazione","Reparti che agiscono come uno.","L'AI tiene uniti i flussi: una decisione della direzione diventa attività nei reparti."),[GA,AS],False),
]
def box(b,cls,k):
    return f'<div class="c-6 {cls} lv rv">{ico(k)}<p class="lab">{b[0]}</p><h3>{b[1]}</h3><p class="txt s">{b[2]}</p></div>'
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
pg=pg.replace(json.dumps([[v['name'],v['desc']] for v in VF],ensure_ascii=False),json.dumps([[v[0],v[1]] for v in V],ensure_ascii=False)).replace("benefici-v1/","copy-modello-v6/")
pg=pg.replace("scrollTo({top:0,behavior:'instant'})));","document.querySelector('.vr.on .ch').scrollIntoView({behavior:'instant'})));",1)
pg=pg.replace("</style>",CSSPC+CSSC+"</style>",1)
pg=re.sub(r'<title>[^<]*</title>','<title>Dmood · copy di Cos\'è il modello AI First, dieci versioni</title>',pg)
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Dieci versioni del copy della sezione Cos\'è il modello AI First, con la UI della Home e tecniche di copy. Si votano dalla barra in basso.">',pg)
os.makedirs('/home/user/copy11',exist_ok=True);open('/home/user/copy11/index.html','w').write(pg);print(len(pg),pg.count('class="vr'),pg.count('aif ch'))
