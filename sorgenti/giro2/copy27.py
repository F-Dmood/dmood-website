# Copy di Fabio (27/12 09:27), applicato parola per parola alle sezioni mostrate. Ultimo passo della pipeline.
import re
def seg(h,k):
    s=h.index(f'<div class="slot" data-s="{k}"');e=h.find('<div class="slot" data-s=',s+10);e=e if e>0 else h.index('</main>',s)
    j=h.index('class="alt on"',s);n=h.find('<div class="alt',j+10);n=n if 0<n<e else e
    return j,n
def R(h,k,a,b):
    j,n=seg(h,k);x=h[j:n]
    if a not in x:raise ValueError(f'{k}: {a[:70]}')
    return h[:j]+x.replace(a,b,1)+h[n:]
PQ=[('Sicurezza e <br>riservatezza','Sicurezza e riservatezza','Chi può accedere ai dati?'),
    ('Integrazione con <br>i sistemi aziendali','Integrazione con i sistemi aziendali','Funziona con i sistemi che abbiamo già?'),
    ('Valorizzazione <br>della conoscenza','Valorizzazione della conoscenza','Come valorizziamo l’esperienza delle persone?'),
    ('Affidabilità <br>dei risultati','Affidabilità dei risultati','Possiamo fidarci delle risposte dell’AI?'),
    ("Controllo dell'utilizzo <br>e dei costi",'Controllo dell’utilizzo e dei costi','Come controlliamo l’utilizzo e i costi dell’AI?'),
    ('Indipendenza <br>tecnologica','Indipendenza tecnologica','E se domani esce un modello migliore?')]
def apply_copy27(h):
    # Cos'è il modello AI First?
    h=R(h,'chisiamo','<p class="t3-d">Un modello aziendale in cui l’intelligenza artificiale diventa parte integrante dell’operatività delle persone e del funzionamento dell’organizzazione.</p>','<p class="t3-d">Un modello in cui l’intelligenza artificiale diventa parte integrante del funzionamento dell’organizzazione, agendo su due livelli complementari.</p>')
    h=R(h,'chisiamo','<p class="lab">Nei micro-processi</p>','<p class="lab">Micro-processi · Il lavoro delle persone</p>')
    h=R(h,'chisiamo','<p class="lab">Nei macro-processi</p>','<p class="lab">Macro-processi · Il lavoro tra i dipartimenti</p>')
    # Come operiamo
    h=R(h,'chisiamo','<h3>Adoption by Design</h3><p class="kd">L’adozione si progetta, non si impone.</p>','<h3>Adoption by Design</h3><p class="kd">Gli strumenti si progettano con chi li utilizzerà.</p>')
    # Perché Dmood Intelligence?
    h=R(h,'perche','<h2>Per trasformare le potenzialità dell’AI in capacità aziendali sicure e governate.</h2>','<h2>Per rendere l’AI una capacità dell’organizzazione.</h2>')
    h=R(h,'perche','<p class="txt pq-tx">La conoscenza, le integrazioni e le logiche operative diventano un patrimonio dell’organizzazione, indipendentemente dai modelli AI utilizzati.</p>','<p class="txt pq-tx">Un’infrastruttura che permette di integrare l’AI nei processi, valorizzare la conoscenza e governarne l’utilizzo, indipendentemente dai modelli AI adottati.</p>')
    for old,lab,q in PQ:
        h=R(h,'perche',f'<h3>{old}</h3>',f'<span class="pq-lb">{lab}</span><h3>{q}</h3>')
    # Formazione e adozione
    h=R(h,'adozione','<h2 class="c-7 rv">Formiamo le competenze per lavorare con l’intelligenza artificiale.</h2>','<h2 class="c-7 rv">Sviluppiamo le competenze per lavorare con l’intelligenza artificiale.</h2>')
    h=R(h,'adozione','<p class="txt">Percorsi di formazione e affiancamento operativo, differenziati per ruolo, per accompagnare l’adozione dell’AI a tutti i livelli dell’organizzazione.</p>','<p class="txt">L’AI si impara lavorando. Per questo integriamo nel progetto percorsi di formazione e affiancamento operativo, differenziati per ruolo e calati nelle attività quotidiane.</p>')
    # le descrizioni compaiono anche nella mappa dei testi usata dallo script: stessa sostituzione ovunque
    for a,b in [('La conoscenza, le integrazioni e le logiche operative diventano un patrimonio dell’organizzazione, indipendentemente dai modelli AI utilizzati.','Un’infrastruttura che permette di integrare l’AI nei processi, valorizzare la conoscenza e governarne l’utilizzo, indipendentemente dai modelli AI adottati.'),
                ('Percorsi di formazione e affiancamento operativo, differenziati per ruolo, per accompagnare l’adozione dell’AI a tutti i livelli dell’organizzazione.','L’AI si impara lavorando. Per questo integriamo nel progetto percorsi di formazione e affiancamento operativo, differenziati per ruolo e calati nelle attività quotidiane.')]:
        h=h.replace(a,b)
    css='''<style>
html body .slot[data-s=perche] .pq-k .pq-lb{display:block;margin:0 0 12px;font-size:12px;line-height:1.3;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:rgba(238,242,234,.5)}
html body .slot[data-s=perche] .pq-k h3{white-space:normal!important;max-width:14em}
</style>'''
    return h.replace('</body>',css+'</body>',1)
