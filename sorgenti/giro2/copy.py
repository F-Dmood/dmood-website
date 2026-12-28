# Copy definitivo di Fabio (24/12 12:33), applicato parola per parola alle sezioni mostrate di default
import re
def seg(h,k):
    s=h.index(f'<div class="slot" data-s="{k}"');e=h.find('<div class="slot" data-s=',s+10);e=e if e>0 else h.index('</main>',s)
    j=h.index('class="alt on"',s);n=h.find('<div class="alt',j+10);n=n if 0<n<e else e
    return j,n
def R(h,k,a,b,cnt=1):
    j,n=seg(h,k);x=h[j:n]
    if a not in x:raise ValueError(f'{k}: {a[:70]}')
    return h[:j]+x.replace(a,b,cnt)+h[n:]
def apply_copy(h):
    # Dmood Intelligence
    h=R(h,'intelligence',"Installiamo l'infrastruttura<br>che porta l'AI oltre la<br>dimensione individuale.","Installiamo l’infrastruttura che connette persone, conoscenza e processi.")
    h=R(h,'intelligence',"Quando ognuno utilizza l'AI in modo indipendente, informazioni, criteri e risultati rimangono frammentati. Dmood Intelligence integra gli strumenti AI in un unico ambiente, connesso ai sistemi esistenti e basato su logiche aziendali condivise.","Una tecnologia in continua evoluzione che estende le capacità dell’intelligenza artificiale oltre il singolo utente, integrandole nei sistemi e nel modello operativo.")
    h=R(h,'intelligence',"<b>AI Governance.</b> Il controllo dell'AI in azienda.","<b>AI Governance.</b> Il controllo e la governance dell’intelligenza artificiale.")
    # Perché
    h=R(h,'perche',"<h2>I vantaggi di un'infrastruttura AI aziendale.</h2>","<h2>I modelli AI evolvono. Il valore costruito rimane all’azienda.</h2>")
    # Fabio 27/12 08:31: etichetta con il punto di domanda e titolo nuovo
    h=R(h,'perche','<h2>I modelli AI evolvono. Il valore costruito rimane all’azienda.</h2>','<h2>Per trasformare le potenzialità dell’AI in capacità aziendali sicure e governate.</h2>')
    h=R(h,'perche','<p class="lab c-12 rv">Perché Dmood Intelligence</p>','<p class="lab c-12 rv">Perché Dmood Intelligence?</p>')
    j,n=seg(h,'perche');x=h[j:n];x=re.sub(r'<p class="txt pq-tx">.*?</p>','<p class="txt pq-tx">La conoscenza, le integrazioni e le logiche operative diventano un patrimonio dell’organizzazione, indipendentemente dai modelli AI utilizzati.</p>',x,1);h=h[:j]+x+h[n:]
    # Formazione
    h=R(h,'adozione','Formiamo le <br>competenze per un nuovo <br>modo di lavorare.','La tecnologia abilita il cambiamento. Le persone lo rendono possibile.')
    j,n=seg(h,'adozione');x=h[j:n];x=re.sub(r'(<div class="c-side rv"><p class="txt">).*?(</p>)',r'\1Per questo accompagniamo l’introduzione dell’AI con un percorso di formazione e affiancamento che coinvolge tutti i livelli dell’organizzazione.\2',x,1);h=h[:j]+x+h[n:]
    h=R(h,'adozione','Comprendere e guidare il cambiamento.','Guidare il cambiamento.')
    h=R(h,'adozione','Governare ed estendere le capacità dell’AI.','Governare ed estendere l’AI.')
    h=R(h,'adozione','Evolvere le proprie competenze.','Lavorare con l’AI.')
    j,n=seg(h,'adozione');x=h[j:n];x=re.sub(r'<div class="av-pf">.*?</div>','<div class="av-pf"><b>Formazione finanziabile.</b> I nostri percorsi formativi possono rientrare nei piani di formazione finanziata dell’azienda attraverso i fondi interprofessionali, nel rispetto dei relativi requisiti.</div>',x,1);h=h[:j]+x+h[n:]
    # Supporto operativo
    h=R(h,'operativo','<p class="lab c-12 rv">Il modello operativo</p>','<p class="lab c-12 rv">Supporto operativo</p>')
    h=R(h,'operativo',"Un team dedicato all'evoluzione continua della tua azienda.","Diventare AI First è un progetto a lungo termine.")
    j,n=seg(h,'operativo');x=h[j:n];x=re.sub(r'(<div class="c-side rv"><p class="txt">).*?(</p>)',r'\1Per questo, il nostro impegno va oltre l’introduzione dell’AI in azienda. Un team dedicato affianca l’organizzazione nel tempo, garantendo continuità operativa, aggiornamento tecnologico e sviluppo di nuove applicazioni.\2',x,1);h=h[:j]+x+h[n:]
    h=R(h,'operativo','Strumenti e automazioni per rispondere alle esigenze che emergono nel tempo.','Nuovi strumenti e automazioni per rispondere alle esigenze che emergono nel tempo ed estendere progressivamente l’adozione dell’AI.')
    h=R(h,'operativo','Il supporto di specialisti AI, senza la necessità di costruire internamente un intero team dedicato.','Il supporto continuativo di specialisti AI al fianco di IT e management, senza la necessità di costruire internamente un intero team dedicato.')
    # Contatti
    pass # Fabio 28/12 12:46: rimesso il titolo originale. h=R(h,'chiusura','<p class="cm-lab">Contattaci</p><h2><span class="cn17g">Il tuo progetto,</span><br>il nostro prossimo successo.</h2>','<p class="cm-lab">Contatti</p><h2><span class="cn17g">Ogni organizzazione ha il proprio progetto AI First.</span><br>Costruiamo insieme il tuo.</h2>')
    j,n=seg(h,'chiusura');x=h[j:n]
    x=re.sub(r'<p class="cm-t cn17s">.*?</p>','',x,1)
    x=re.sub(r'<p class="cn17q">.*?</p>','',x,1)
    x=x.replace("Let&#39;s Talk","Parliamone",1);h=h[:j]+x+h[n:]
    # Copy 24/12 16:17 (Fabio)
    for a,b in [("<b>My Agent.</b> Un agente autonomo per ogni persona.","<b>My Agent.</b> Affianca le persone nello svolgimento delle attività quotidiane."),
                ("<b>AI Flow.</b> Monitoraggio e automazione.","<b>AI Flow.</b> Monitora gli eventi e automatizza le attività operative."),
                ("<b>AI Connect.</b> Il coordinamento tra dipartimenti.","<b>AI Connect.</b> Facilita lo scambio di informazioni e il coordinamento tra dipartimenti."),
                ("<b>AI Governance.</b> Il controllo e la governance dell’intelligenza artificiale.","<b>AI Governance.</b> Garantisce il controllo e la tracciabilità dell’utilizzo dell’intelligenza artificiale."),
                ("<b>AI Governance.</b> Il controllo dell'AI in azienda.","<b>AI Governance.</b> Garantisce il controllo e la tracciabilità dell’utilizzo dell’intelligenza artificiale.")]:
        h=h.replace(a,b)
    h=R(h,'adozione','La tecnologia abilita il cambiamento. Le persone lo rendono possibile.','Formiamo le competenze per lavorare con l’intelligenza artificiale.')
    h=R(h,'adozione','Per questo accompagniamo l’introduzione dell’AI con un percorso di formazione e affiancamento che coinvolge tutti i livelli dell’organizzazione.','Percorsi di formazione e affiancamento operativo, differenziati per ruolo, per accompagnare l’adozione dell’AI a tutti i livelli dell’organizzazione.')
    h=R(h,'operativo','Diventare AI First è un progetto a lungo termine.','Un team dedicato all’evoluzione del modello AI&nbsp;First.')
    h=R(h,'operativo','Per questo, il nostro impegno va oltre l’introduzione dell’AI in azienda. Un team dedicato affianca l’organizzazione nel tempo, garantendo continuità operativa, aggiornamento tecnologico e sviluppo di nuove applicazioni.','Affianchiamo l’organizzazione nel tempo, garantendo continuità operativa, aggiornamento tecnologico e sviluppo di nuove applicazioni, per estendere progressivamente i benefici dell’AI.')
    return h
