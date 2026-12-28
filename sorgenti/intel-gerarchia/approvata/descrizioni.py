# Descrizioni sotto i titoli delle sezioni: tolte dal sito su richiesta di Fabio (28/12 17:05), conservate qui perché potrebbe richiederle.
# togli(h) le elimina e uniforma lo spazio titolo-contenuto; rimetti(h) le ripristina identiche. Entrambe sull'HTML finale, si possono ripetere.
import re
P=lambda t:f'<p class="t3-d">{t}</p>'
S=lambda t:f'<div class="c-side rv"><p class="txt">{t}</p></div>'
# (sezione, titolo, descrizione completa di marcatura)
TESTI=[
('Cos’è il modello AI First?','Il modello con cui rendiamo l’AI parte integrante del lavoro di tutti i giorni.',P('Perché il potenziamento delle capacità individuali si traduca in un vantaggio per l’intera organizzazione, interveniamo su due livelli complementari.')),
('Come operiamo','Progettiamo l’adozione, non solo la tecnologia.',P('Rendere un’organizzazione AI First significa progettare l’adozione intorno alle persone, garantire il controllo della tecnologia e creare le condizioni per un’evoluzione continua.')),
('Dmood Intelligence','Installiamo l’infrastruttura che connette persone, conoscenza e processi.',S('Una tecnologia in continua evoluzione che estende le capacità dell’AI oltre il singolo utente, integrandole nei sistemi e nel modello operativo.')),
('Perché Dmood Intelligence?','Per ampliare le capacità dell’organizzazione mantenendo il controllo su dati, processi e costi.','<p class="txt pq-tx">La conoscenza, le integrazioni e le logiche operative diventano un patrimonio dell’organizzazione, indipendentemente dai modelli AI utilizzati.</p>'),
('Formazione e adozione','Progettiamo percorsi di formazione sull’AI per ogni ruolo.',S('Partiamo dai processi e dalle esigenze dell’organizzazione, combinando formazione e affiancamento sul campo per accompagnare le persone nel cambiamento.')),
('Supporto operativo','Un team dedicato all’evoluzione del modello AI First.',S('Affianchiamo l’organizzazione nel tempo, garantendo continuità operativa, aggiornamento tecnologico e sviluppo di nuove applicazioni, per estendere progressivamente i benefici dell’AI.')),
]
# titoli cambiati dopo (Fabio 28/12 18:06): valgono sia il vecchio sia il nuovo
ALIAS={'Per ampliare le capacità dell’organizzazione mantenendo il controllo su dati, processi e costi.':'Per ampliare le capacità mantenendo il controllo su dati, processi e costi.'}
SPAZI='<style id="no-descr">html body main :is(.t3 .t3-g,.slot[data-s=intelligence] .lab.blk.ccl,.slot[data-s=perche] .g.p3.blk,.slot[data-s=adozione] .fc,.slot[data-s=operativo] .tm-pan.blk){margin-top:clamp(40px,4.4vw,64px)!important}</style>'
_D=re.compile(r'\s*(?:<p class="t3-d[^"]*">.*?</p>|<div class="c-side[^"]*">.*?</div>|<p class="txt pq-tx[^"]*">.*?</p>)',re.S)
_n=lambda t:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',t).replace('&nbsp;',' ').replace('\xa0',' ').replace("'",'’')).strip()
def _cambia(h,metti):
    visti=set();out=[];k=0
    for m in re.finditer(r'<h2[^>]*>.*?</h2>',h,re.S):
        for i,(_,t,d) in enumerate(TESTI):
            if _n(m.group(0)) in (_n(t),_n(ALIAS.get(t,t))):
                visti.add(i);q=_D.match(h,m.end());out.append(h[k:m.end()]+(d if metti else ''));k=q.end() if q else m.end()
    mancano=[TESTI[i][0] for i in range(len(TESTI)) if i not in visti]
    if mancano:raise SystemExit('descrizioni.py: titoli non trovati: '+', '.join(mancano))
    return (''.join(out)+h[k:]).replace(SPAZI,'')
def rimetti(h):return _cambia(h,True)
def togli(h):return _cambia(h,False).replace('</body>',SPAZI+'</body>') if h.count('</body>')==1 else _ultimo(_cambia(h,False))
def _ultimo(h):k=h.rindex('</body>');return h[:k]+SPAZI+h[k:]
