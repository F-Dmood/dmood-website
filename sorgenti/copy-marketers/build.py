# Sito finale (stato attuale, invariato nel design) con il copy della versione Marketers.
# Legge sito-finale/index.html, sostituisce solo i testi. Uso: python3 build.py [out]
import os,sys,shutil,re
H=os.path.dirname(os.path.abspath(__file__));F=H+'/../sito-finale';O=sys.argv[1] if len(sys.argv)>1 else H+'/out'
s=open(F+'/index.html').read()
def R(a,b):
    global s
    n=s.count(a)
    if not n: sys.exit('Testo non trovato, il sito finale è cambiato: '+a[:90])
    s=s.replace(a,b)
R('<title>Dmood · Sito finale, scelta delle sezioni</title>','<title>Dmood · Sito finale, copy Marketers</title>')
s=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Il sito finale Dmood con lo stesso design e i testi brevi e diretti della versione ispirata a Marketers: hero, modello AI First, Dmood Intelligence, formazione, supporto, contatti e manifesto.">',s,count=1)
# hero
R('<span style="--i:0">Guidiamo le organizzazioni</span></span><span class="ln"><span style="--i:1">verso il modello <em class="lime">AI First.</em>','<span style="--i:0">Portiamo l’AI nel lavoro </span></span> <span class="ln"><span style="--i:1">di <em class="lime">tutta la tua azienda.</em>')
R('Uniamo ingegneria del software, progettazione dei processi e formazione per rendere l’intelligenza artificiale parte integrante del modo di lavorare.','Installiamo la tecnologia, formiamo le persone e restiamo accanto all’azienda mentre evolve.')
# il modello
R('Un nuovo modo di lavorare e collaborare.','Un nuovo mo(o)do di lavorare e&nbsp;collaborare.')
R('Un modello aziendale in cui l’intelligenza artificiale diventa parte integrante dell’operatività delle persone e del funzionamento dell’organizzazione.','Nel modello AI First l’intelligenza artificiale fa parte del lavoro, come l’email o il gestionale. La usano le persone nelle attività di ogni giorno. La usano i dipartimenti per scambiarsi informazioni e coordinarsi. L’azienda ne vede i benefici su due livelli.')
R('Nei micro-processi','Micro-processi, il lavoro delle persone');R('Nei macro-processi','Macro-processi, il lavoro tra i dipartimenti')
R('Le persone lavorano meglio e producono di più.','Le persone partono da una bozza già pronta.')
R('Potenziamo le capacità delle persone con strumenti precisi, sicuri e integrati nel contesto aziendale, migliorando la produttività e la qualità del lavoro.','L’AI cerca, confronta e prepara, con strumenti sicuri e collegati al contesto aziendale. Chi conosce il lavoro verifica e decide.')
R('L’organizzazione opera in modo più efficiente.','I reparti ricevono le informazioni quando servono.')
R('Connettiamo i dipartimenti, facilitando lo scambio di informazioni e il coordinamento dei processi, riducendo le inefficienze operative.','L’AI collega i dipartimenti, fa circolare documenti e richieste e segue il coordinamento fino alla consegna.')
# come operiamo
R('Progettiamo l’adozione, non solo la tecnologia.','Insieme alla tecnologia progettiamo l’adozione.')
R('Rendere un’organizzazione AI First significa progettare l’adozione intorno alle persone, garantire il controllo della tecnologia e creare le condizioni per un’evoluzione continua.','Un’azienda diventa AI First quando le persone usano l’AI ogni giorno, la direzione la governa e il sistema continua a evolvere.')
R('<p class="kd">L’adozione si progetta, non si impone.','<p class="kd">Gli strumenti si progettano con chi li userà.')
R('<p class="kd">Le persone mantengono il controllo delle decisioni.','<p class="kd">L’AI prepara, le persone decidono.')
R('<p class="kd">Sicurezza, controllo e tracciabilità fin dalla progettazione.','<p class="kd">Accessi, sicurezza e tracciabilità sono previsti dal primo giorno.')
R('<p class="kd">Tecnologie, competenze e processi evolvono insieme.','<p class="kd">Tecnologie, competenze e processi crescono insieme.')
# intelligence (il titolo è già lo stesso)
R('Una tecnologia in continua evoluzione che estende le capacità dell’intelligenza artificiale oltre il singolo utente, integrandole nei sistemi e nel modello operativo.','Quattro strumenti che lavorano insieme, dentro i sistemi già in uso in azienda.')
R('Affianca le persone nello svolgimento delle attività quotidiane.','Riceve la richiesta la sera, consegna il lavoro la mattina.')
R('Monitora gli eventi e automatizza le attività operative.','Tiene d’occhio le scadenze e fa partire le attività.')
R('Facilita lo scambio di informazioni e il coordinamento tra dipartimenti.','Fa arrivare a ogni reparto quello che aspetta.')
R('Garantisce il controllo e la tracciabilità dell’utilizzo dell’intelligenza artificiale.','Mostra chi usa l’AI, per cosa e a quale costo.')
# perché
R('Per trasformare le potenzialità dell’AI in capacità aziendali sicure e governate.','Un modello risponde.<br>Un’infrastruttura fa lavorare l’azienda.')
R('La conoscenza, le integrazioni e le logiche operative diventano un patrimonio dell’organizzazione, indipendentemente dai modelli AI utilizzati.','Conoscenza, integrazioni e regole operative restano un patrimonio dell’azienda, qualunque modello AI si usi. Sei domande che ogni direzione fa, con la nostra risposta.')
Q=[('Sicurezza e <br>riservatezza','Chi può <br>vedere i dati?','Lo decide l’azienda: quali dati usa l’AI, per quale scopo e con quali autorizzazioni per ogni persona.'),
('Integrazione con <br>i sistemi aziendali','Funziona con i sistemi <br>che abbiamo già?','Sì. L’AI legge le informazioni e svolge le attività nei sistemi in uso. Dati e lavoro non si duplicano.'),
('Valorizzazione <br>della conoscenza','Che fine fa l’esperienza <br>delle persone?','Competenze e procedure diventano un patrimonio comune, che ogni reparto può riutilizzare.'),
('Affidabilità <br>dei risultati','Possiamo fidarci <br>delle risposte?','L’AI le costruisce su fonti aziendali verificabili e su criteri definiti dall’azienda. Il rischio di errore si riduce.'),
("Controllo dell'utilizzo <br>e dei costi",'Quanto costa, <br>reparto per reparto?','L’azienda vede adozione e spesa di ogni dipartimento e sceglie il modello più adatto per ogni attività.'),
('Indipendenza <br>tecnologica','E se domani esce <br>un modello migliore?','Si adotta. Applicazioni, integrazioni e regole costruite nel tempo restano al loro posto.')]
for a,b,c in Q:
    s,n=re.subn('<h3>'+re.escape(a)+r'</h3><p class="txt s pq-x">.*?</p>',lambda m:f'<h3>{b}</h3><p class="txt s pq-x">{c}</p>',s)
    if not n: sys.exit('Vantaggio non trovato: '+a)
# formazione
R('Formiamo le competenze per lavorare con l’intelligenza artificiale.','L’AI si impara lavorando.')
R('Percorsi di formazione e affiancamento operativo, differenziati per ruolo, per accompagnare l’adozione dell’AI a tutti i livelli dell’organizzazione.','Percorsi di formazione e affiancamento operativo, diversi per ruolo. Ognuno impara sulle attività che svolge ogni giorno.')
R('<p class="lab">Per il management</p>','<p class="lab">Direzione</p>');R('<p class="lab">Per l’IT</p>','<p class="lab">IT</p>');R('<p class="lab">Per le persone</p>','<p class="lab">Persone</p>')
R('Guidare e governare il cambiamento.','Guida e governa il cambiamento.');R('Gestire ed estendere le funzionalità dell’AI.','Gestisce la piattaforma e la fa crescere.');R('<h3>Lavorare con l’AI ogni giorno.','<h3>Lavorano con l’AI ogni giorno.')
R('Percorsi per comprendere l’impatto dell’AI sull’organizzazione, individuare le opportunità di applicazione e misurare i risultati dell’adozione.','Capire l’impatto dell’AI sull’organizzazione, individuare dove applicarla e misurare i risultati dell’adozione.')
R('Percorsi tecnici per gestire l’infrastruttura, governarne l’utilizzo e sviluppare in autonomia nuovi strumenti e automazioni.','Gestire l’infrastruttura, governarne l’utilizzo e sviluppare in autonomia nuovi strumenti e automazioni.')
R('Percorsi e affiancamento operativo per comprendere come cambia il proprio lavoro, collaborare con l’AI e integrarla nelle attività quotidiane.','Capire come cambia il proprio lavoro, collaborare con l’AI e integrarla nelle attività quotidiane.')
R('<b>Formazione finanziabile.</b> I nostri percorsi formativi possono','<b>La formazione può essere finanziata.</b> I percorsi possono')
# supporto
R('Un team dedicato all’evoluzione del modello AI&nbsp;First.','Il progetto parte.<br>Il team resta.')
R('Affianchiamo l’organizzazione nel tempo, garantendo continuità operativa, aggiornamento tecnologico e sviluppo di nuove applicazioni, per estendere progressivamente i benefici dell’AI.','Affianchiamo l’azienda nel tempo, così i benefici dell’AI si estendono da un processo all’altro.')
R('<h3>Aggiornamento continuo','<h3>La piattaforma si aggiorna.');R('<h3>Nuove applicazioni','<h3>Le applicazioni aumentano.');R('<h3>Competenze dedicate','<h3>Gli specialisti ci sono già.')
R("L'infrastruttura evolve con i modelli e le opportunità offerte dal mercato dell'AI.",'L’infrastruttura evolve con i modelli e con le novità del mercato dell’AI.')
R('Nuovi strumenti e automazioni per rispondere alle esigenze che emergono nel tempo ed estendere progressivamente l’adozione dell’AI.','Quando emerge un’esigenza nuova, sviluppiamo lo strumento o l’automazione che serve.')
R('Il supporto continuativo di specialisti AI al fianco di IT e management, senza la necessità di costruire internamente un intero team dedicato.','IT e management lavorano con un team AI dedicato, già formato e operativo.')
# contatti
R('Ogni organizzazione ha il proprio progetto AI First.</span><br>Costruiamo insieme il tuo.','Ogni azienda parte da un punto&nbsp;diverso.</span><br>Troviamo il tuo.')
R('<div class="cn17c"><div class="cm-act cn17a">','<div class="cn17c"><p class="cn17q">In una conversazione capiamo dove l’AI può essere utile per prima e come impostare il progetto.</p><div class="cm-act cn17a">')
# senza strumenti di prova: resta solo il selettore dispositivi
R('</head>','<style>html body .mb,html body .mb-re,html body #mb{display:none!important}html body .hv-ds{text-wrap:pretty}@media(max-width:860px){html body .slot[data-s=hero] h1 .ln,html body .slot[data-s=hero] h1 .ln>span,html body .slot[data-s=hero] h1 em.lime{display:inline!important}html body .pq-k h3 br{display:none}}</style></head>') if s.count('</head>')==1 else sys.exit('head')
os.makedirs(O,exist_ok=True);open(O+'/index.html','w').write(s)
for d in('loghi','manifesto'): shutil.copytree(f'{F}/{d}',f'{O}/{d}',dirs_exist_ok=True)
