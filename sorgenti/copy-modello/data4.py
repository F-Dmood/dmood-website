EYE='<p class="lab">Il modello AI First</p>'
def ex(t): return f'<p class="eg">{t}</p>'
GART='<div class="inl"><b>+25%</b> di risultati di business per le aziende AI First entro il 2028. <span>Gartner, 2025</span></div>'
ASA='<div class="inl"><b>60%</b> del tempo di lavoro va nel coordinamento. <span>Asana, Anatomy of Work Index</span></div>'
V=[]
V.append(("Minto: prima la conclusione","Piramide di Minto. Il titolo dà subito il risultato per l'azienda; poi la definizione, i due benefici con un esempio, il dato a supporto.",
f'''{EYE}<h2>Il modello AI First rende l'azienda più efficiente e più connessa.</h2>
<p class="lead">Si tratta di un assetto organizzativo che porta l'intelligenza artificiale in tutti i flussi di lavoro, compresi quelli critici.</p>
<div class="two"><div><h3>Compiti più rapidi.</h3>{ex("Le richieste dei clienti arrivano già classificate, con una bozza di risposta.")}</div>
<div><h3>Reparti collegati.</h3>{ex("Un ordine chiuso aggiorna produzione, logistica e fatturazione.")}</div></div>{GART}'''))
V.append(("SCQA: situazione, complicazione, domanda, risposta","Tecnica dei consulenti (McKinsey). Due righe di contesto, la domanda come titolo, la risposta in una frase, poi gli esempi.",
f'''{EYE}<p class="ctx">Molte aziende usano già l'AI, ma in modo sparso. Intanto i passaggi tra reparti assorbono il 60% del tempo.</p>
<h2>Che cos'è il modello AI First?</h2>
<p class="ans">Un assetto organizzativo che porta l'intelligenza artificiale in ogni processo, anche critico: velocizza le attività di ogni giorno e collega le funzioni.</p>
<div class="two sm"><div>{ex("Nelle attività: un report mensile si compone dai dati dei sistemi.")}</div><div>{ex("Tra gli uffici: una scadenza in amministrazione attiva i compiti collegati in acquisti e logistica.")}</div></div>
<p class="src">Dato: Asana, Anatomy of Work Index</p>'''))
V.append(("BAB: prima, dopo, ponte","Before, After, Bridge. Com'è oggi, com'è con il modello, e il modello come ponte tra i due stati.",
f'''{EYE}<h2>Dall'AI di pochi all'AI di tutta l'azienda.</h2>
<div class="bab"><div><p class="k">Prima</p><p>Alcune persone usano l'AI per alcuni compiti.</p></div>
<div><p class="k">Dopo</p><p>Ogni reparto la impiega e i passaggi tra le funzioni avvengono in automatico.</p>{ex("Un ordine chiuso aggiorna produzione, logistica e fatturazione.")}</div>
<div class="dk"><p class="k">Il ponte</p><p>Il modello AI First: un assetto organizzativo che porta l'intelligenza artificiale in ogni processo, anche critico.</p></div></div>{GART}'''))
V.append(("PAS: problema, approfondimento, soluzione","Problem, Agitate, Solve in versione sobria. Si parte dal costo del coordinamento, se ne mostra il peso, poi il modello come risposta.",
f'''{EYE}<h2>Il 60% del tempo di lavoro va nel coordinamento.</h2>
<p class="lead">Aggiornamenti, passaggi e allineamenti pesano su ogni reparto e sottraggono ore alle attività che producono valore.</p>
<p class="ans">Il modello AI First affida questo raccordo all'intelligenza artificiale. È un assetto organizzativo che la porta in ogni processo, anche critico, e accelera anche le attività quotidiane.</p>
<div class="two sm"><div>{ex("Le decisioni di una riunione diventano compiti assegnati nei reparti coinvolti.")}</div><div>{ex("Un contratto si legge con le clausole critiche già evidenziate.")}</div></div>
<p class="src">Fonte: Asana, Anatomy of Work Index</p>'''))
V.append(("FAB: caratteristica, vantaggio, beneficio","Feature, Advantage, Benefit. Tre righe in sequenza logica: che cosa fa il modello, che cosa cambia nel lavoro, che cosa guadagna l'azienda.",
f'''{EYE}<h2>Che cos'è il modello AI First?</h2>
<div class="fab"><div><p class="k">Che cos'è</p><p>Un assetto organizzativo che porta l'intelligenza artificiale in ogni processo, anche critico.</p></div>
<div><p class="k">Che cosa cambia</p><p>I compiti richiedono meno tempo e i reparti si passano il lavoro in automatico.</p>{ex("Le email in arrivo sono già smistate; un reclamo avvia da solo la verifica in qualità.")}</div>
<div><p class="k">Che cosa ottiene l'azienda</p><p>Più produttività e funzioni che operano come un sistema unico.</p></div></div>{GART}'''))
CSS4=r"""
.ctx{font-size:17px;color:#6E6E6A;max-width:34em;margin:0 0 20px}
.bab,.fab{display:grid;gap:12px;margin-bottom:8px}.bab>div,.fab>div{display:grid;grid-template-columns:180px 1fr;gap:24px;border-top:1px solid #DDD;padding:20px 0;align-items:start}.bab .k,.fab .k{font-size:15px;font-weight:600;color:#6E6E6A;margin:0}.bab p,.fab p{margin:0;font-size:clamp(19px,1.7vw,23px);line-height:1.35}.bab .eg,.fab .eg{grid-column:2;font-size:16px}
.bab .dk{background:#2B2B2B;color:#F2F2F0;border-radius:18px;padding:22px;border:0}.bab .dk .k{color:#AAA}
@media(max-width:820px){.bab>div,.fab>div{grid-template-columns:1fr;gap:6px}.bab .eg,.fab .eg{grid-column:1}}
"""
