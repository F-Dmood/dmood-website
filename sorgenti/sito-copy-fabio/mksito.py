import re,json,os
_src=open('/tmp/mkperc_v.py').read()
exec(_src[:_src.index('pages=BASEPAGE')])
HERO_=hero("Guidiamo le organizzazioni",'verso il modello <em class="lime">AI First.</em>',"Installiamo l'infrastruttura di intelligenza artificiale, formiamo le persone a usarla e restiamo accanto all'azienda quando il modello è a regime.")
NUMS=[('+25%','di risultati di business per le aziende AI First entro il 2028.','Gartner, 2025'),('60%','del tempo di lavoro va nel coordinamento: è lo spazio in cui interviene l\'AI.','Asana, Anatomy of Work Index')]
# contenuti comuni (box)
MI=("Nei micro processi","Le attività diventano più rapide, precise e affidabili. Maggiori performance, con risultati migliori.")
MA=("Nei macro processi","Dipendenze, colli di bottiglia e informazioni vengono gestiti dall'AI. I dipartimenti sono collegati da un cervello centrale, che costruisce un'unica conoscenza aziendale.")
INF=[("Multimodello","Ogni attività usa il modello più adatto. Qualità, costi e riservatezza restano sotto controllo.","mod"),
     ("Dati aziendali","Un unico data layer collega i sistemi. I modelli ricevono il contesto utile e i dati restano all'azienda.","dat"),
     ("Governance","Accessi, regole e costi si gestiscono in un unico punto. Per tutti i modelli e tutti i reparti.","gov")]
TOOLS=[("My Agent","Un assistente per ogni ruolo.","Conosce documenti, regole e attività, e lavora al fianco di ogni persona."),
       ("AI Modules","Strumenti per ogni reparto.","Ogni modulo ricalca il modo di lavorare dell'azienda: linguaggio, regole, competenze."),
       ("AI Flows","Processi ripetitivi, automatici.","Report e aggiornamenti si generano da soli, con la supervisione delle persone."),
       ("AI Connect","Il project manager dell'azienda.","Segue dati, eventi, calendari ed email e mantiene in movimento i processi tra dipartimenti.")]
LEV=[("Management","Guida il cambiamento.","Dove introdurre l'AI, come cambiano ruoli e processi, come leggere adozione e risultati.","gov"),
     ("IT","Governa la piattaforma.","Integrazione con i sistemi esistenti, sicurezza, gestione dei modelli e dei flussi.","dat"),
     ("Persone","Lavorano con l'AI ogni giorno.","Formazione e affiancamento su My Agent e sui moduli, finché l'uso diventa abitudine.","mi")]
WHY=[("Un unico interlocutore","Strategia, piattaforma e formazione nello stesso team."),
     ("Indipendenti dai provider","L'infrastruttura usa sempre il modello migliore per ogni processo."),
     ("Continuità","Le stesse persone seguono l'azienda dall'avvio alla piena operatività.")]
# tre alternative di tono: titoli e argomentazioni per sezione
ALT=[
("Fedele al tuo copy","Titoli che affermano un beneficio o una visione, argomentazione in due frasi con \"oltre a\" e \"finalmente\", box con fatto + effetto.",{
 "s1":("Il futuro, che rende le aziende più performanti.","Le aziende che adottano il modello AI First ottengono molto più dei benefici comuni dell'AI. Oltre all'operatività dei singoli, l'azienda può finalmente connettere reparti, conoscenza e processi, assicurando la continuità del flusso di lavoro."),
 "s2":("Perché un modello, da solo, non basta.","ChatGPT, Claude e Gemini sono modelli potenti, pensati per la singola persona. Dmood Intelligence li mette al servizio dell'intera azienda: sceglie il modello migliore per ogni attività, conosce i dati aziendali e applica le stesse regole a tutti."),
 "s3":("Dmood Intelligence, il cervello centrale dell'azienda.","Per portare l'azienda nel modello AI First installiamo Dmood Intelligence: un'infrastruttura che si integra nei sistemi già in uso e copre tutto il lavoro, dal singolo ruolo ai processi tra dipartimenti. Quattro strumenti, un'unica intelligenza."),
 "s4":("La tecnologia crea valore quando le persone la usano.","Per questo l'installazione è accompagnata da un percorso di formazione su tre livelli. Ogni livello viene affiancato sui propri casi d'uso, finché l'AI entra nel modo di lavorare e il modello organizzativo evolve."),
 "s5":("Quando il percorso finisce, il team resta.","Un'azienda AI First continua a evolvere. Il team Dmood diventa il supporto operativo del modello: segue adozione e risultati, apre nuovi casi d'uso e aggiorna la piattaforma con l'evoluzione dei provider."),
 "s6":("Tutto parte da un assessment.","Analizziamo processi e conoscenza aziendale per capire dove l'AI porta valore per prima e come impostare il percorso.")}),
("Più sintetica","Stesso tono, titoli più corti e argomentazioni di una o due frasi brevi.",{
 "s1":("Il modello che connette tutta l'azienda.","Il modello AI First porta l'AI oltre il lavoro dei singoli. Reparti, conoscenza e processi finalmente lavorano insieme, in un flusso continuo."),
 "s2":("Un modello risponde. Un'infrastruttura fa lavorare l'azienda.","I modelli cambiano ogni pochi mesi. L'infrastruttura resta, e tiene insieme modelli, dati e regole dell'azienda."),
 "s3":("Dmood Intelligence: l'infrastruttura che installiamo.","Quattro strumenti e un unico cervello aziendale. Si integra nei sistemi esistenti e copre tutto il lavoro, dal singolo compito ai processi tra reparti."),
 "s4":("Un percorso che porta l'AI nel lavoro di ogni giorno.","Tre livelli di formazione, ognuno affiancato sui propri casi d'uso. Così gli strumenti diventano abitudine e l'organizzazione evolve."),
 "s5":("Un team che resta anche dopo.","Il team Dmood segue il modello nel tempo: risultati, nuovi casi d'uso, evoluzione della piattaforma."),
 "s6":("Il primo passo è capire dove l'AI crea valore.","Un assessment dei processi indica da dove partire e come impostare il percorso.")}),
("Più di posizionamento","Titoli che dichiarano ciò in cui Dmood crede; argomentazioni che spiegano il perché.",{
 "s1":("Il modello AI First è il futuro delle aziende.","Ci crediamo perché le aziende AI First ottengono molto più dei benefici comuni dell'AI. Oltre al lavoro dei singoli, finalmente si collegano reparti, conoscenza e processi, e il flusso di lavoro procede con continuità."),
 "s2":("L'intelligenza dell'azienda appartiene all'azienda.","Per questo i modelli dei provider sono il punto di partenza. Dmood Intelligence li porta su un'infrastruttura propria: usa il modello migliore per ogni attività, custodisce i dati aziendali e applica regole comuni a tutti i reparti."),
 "s3":("Dmood Intelligence dà all'azienda un'unica intelligenza.","È l'infrastruttura che installiamo per realizzare il modello AI First. L'abbiamo progettata come cervello centrale dell'organizzazione: si integra nei sistemi esistenti e lavora su quattro livelli, dal singolo ruolo ai processi tra dipartimenti."),
 "s4":("L'adozione si progetta, livello per livello.","Crediamo che l'AI più potente sia quella usata davvero. Per questo formiamo management, IT e persone sui propri casi d'uso, finché il nuovo modo di lavorare diventa quello di tutti."),
 "s5":("Crediamo nelle aziende AI First. Per questo restiamo.","Dopo il percorso il team Dmood diventa il supporto operativo del modello. Segue i risultati, apre nuovi casi d'uso e mantiene la piattaforma al passo con l'evoluzione dell'AI."),
 "s6":("Il futuro dell'azienda inizia da un'analisi.","Con l'assessment individuiamo dove l'AI porta valore per prima e disegniamo il percorso verso il modello AI First.")}),
]
EY={"s1":"Cos'è il modello AI First","s2":"Perché non bastano i modelli","s3":"Gli strumenti","s4":"Il percorso","s5":"Il team","s6":"Il primo passo"}
def hd(k,c): return head(EY[k],c[k][0],f'<p class="txt">{c[k][1]}</p>')
def page(c):
    s1=f'<section class="sec paper aif"><div class="w">{hd("s1",c)}<div class="bin rv"><p class="lab">I benefici</p><p class="nin">Il modello agisce su due livelli: le attività di ogni giorno e i processi che attraversano l\'azienda.</p></div><div class="g bxs"><div class="c-6 lt lv rv">{ico("mi")}<h3>{MI[0]}</h3><p class="txt s">{MI[1]}</p></div><div class="c-6 c-6b dk lv rv">{ico("ma")}<h3>{MA[0]}</h3><p class="txt s">{MA[1]}</p></div></div>'+'<div class="g blk nums"><p class="lab c-12">I numeri</p><p class="nin c-12">Un\'azienda AI First può ottenere grandi risultati.</p>'+''.join(f'<div class="c-4 rv"><p class="num">{a}</p><p class="txt s">{b}</p><p class="src">Fonte: {s}</p></div>' for a,b,s in NUMS)+'</div></div></section>'
    s2=f'<section class="sec s-lp"><div class="w">{hd("s2",c)}<p class="plog rv">ChatGPT · Claude · Gemini</p><div class="g blk p3c">'+''.join(f'<div class="c-4 pcc wc rv">{ico(k)}<h3>{a}</h3><p class="txt s">{b}</p></div>' for a,b,k in INF)+'</div></div></section>'
    s3=f'<section class="sec night"><div class="w">{hd("s3",c)}<div class="blk tl5">'+''.join(f'<div class="tl sg rv">{ico(CI[i])}<div><p class="lab">{n}</p><h3>{t}</h3><p class="txt s">{d}</p></div></div>' for i,(n,t,d) in enumerate(TOOLS))+'</div><p class="note rv">Si integra nei sistemi già in uso · AI governance su adozione e uso, anche tra provider diversi</p></div></section>'
    s4=f'<section class="sec s-paper"><div class="w">{hd("s4",c)}<div class="g blk p3c">'+''.join(f'<div class="c-4 pcc {["wc","sgc2","dkc2"][i]} rv">{ico(k)}<p class="lab">{n}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for i,(n,t,d,k) in enumerate(LEV))+'</div><p class="note rv">Formazione finanziabile con i fondi interprofessionali. Dmood è certificata ISO 9001, settore EA 37.</p></div></section>'
    s5=f'<section class="sec s-dp"><div class="w">{hd("s5",c)}<div class="g blk p3">'+''.join(f'<div class="c-4 rv"><h3>{a}</h3><p class="txt s">{b}</p></div>' for a,b in WHY)+'</div></div></section>'
    s6=f'<section class="sec night cls"><div class="w ctr"><p class="lab rv">{EY["s6"]}</p><h2 class="rv">{c["s6"][0]}</h2><p class="txt rv">{c["s6"][1]}</p><a class="btn rv" href="#">Prenota l\'assessment</a></div></section>'
    return s1+s3+s2+s4+s5+s6
CSSS=r""".bin{margin-top:var(--blk)}.bin .nin{max-width:30em}.bxs{margin-top:28px}.nin{font-size:var(--t-3);font-weight:600;letter-spacing:-.02em;margin:0 0 12px}
.plog{font-weight:600;opacity:.55;margin:28px 0 0;font-size:16px;letter-spacing:.02em}
.note{margin:28px 0 0;font-size:16px;opacity:.7;max-width:46em}
.night .tl5 .tl h3{margin:0}.night .tl5 .tl .txt.s{margin:10px 0 0}
.cls{border-radius:0 0 36px 36px;position:relative;z-index:1;text-align:center}.cls .w{max-width:900px}.cls h2{margin:12px auto 20px}.cls .txt{margin:0 auto 36px;max-width:34em}
.cls .btn{display:inline-block;background:var(--lime);color:var(--k);font-weight:600;border-radius:99px;padding:16px 28px;font-size:17px}
.pcc h3{margin:28px 0 10px}.p3 h3{font-size:var(--t-3);line-height:1.1;margin:0 0 10px}"""
pages=HERO_+''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">'+page(c)+'</div>' for i,(n,d,c) in enumerate(ALT))
a=pg.index('<div id="infra">');b=pg.index('</main>')
pg=pg[:a]+f'<div id="infra">{pages}</div>'+pg[b:]
pg=pg.replace(json.dumps([[v['name'],v['desc']] for v in VF],ensure_ascii=False),json.dumps([[n,d] for n,d,c in ALT],ensure_ascii=False)).replace("benefici-v1/","sito-copy-v1/")
pg=pg.replace("scrollTo({top:0,behavior:'instant'})));","document.querySelector('.vr.on .aif').scrollIntoView({behavior:'instant'})));",1)
pg=pg.replace("</style>",CSSPC+CSSS+"</style>",1)
pg=re.sub(r'<title>[^<]*</title>','<title>Dmood · sito completo nel tono del copy di Fabio</title>',pg)
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Il sito completo con il copy di tutte le sezioni scritto nello stile di Fabio, in tre alternative di tono.">',pg)
os.makedirs('/home/user/sito',exist_ok=True);open('/home/user/sito/index.html','w').write(pg);print(len(pg),pg.count('class="vr'))
