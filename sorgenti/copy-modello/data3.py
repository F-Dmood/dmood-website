EYE='<p class="lab">Il modello AI First</p>'
SRC='<p class="src">Gartner, 2025</p>'
def ex(t): return f'<p class="eg">{t}</p>'
V=[]
V.append(("Essenziale, centrata","Due frasi e due benefici, al centro, come una pagina Apple. Un solo dato in chiusura.",
f'''<div class="ctr">{EYE}<h2>L'AI in ogni processo.<br>Anche nei più critici.</h2>
<p class="lead">Il modello AI First è un modello organizzativo. Rende più efficiente ogni attività e collega tra loro i processi dell'azienda.</p></div>
<div class="two"><div><h3>Attività più efficienti.</h3>{ex("Le richieste dei clienti arrivano già classificate, con la risposta impostata.")}</div>
<div><h3>Processi collegati.</h3>{ex("Un ordine chiuso aggiorna produzione, logistica e amministrazione.")}</div></div>
<div class="ctr big"><b>+25%</b><p>di risultati di business per le aziende AI First entro il 2028.</p>{SRC}</div>'''))
V.append(("Domanda e risposta secca","Il titolo è la domanda; la risposta è una sola frase, grande. Sotto, due righe di benefici.",
f'''{EYE}<h2>Che cos'è il modello AI First?</h2>
<p class="ans">Un modello organizzativo che integra l'intelligenza artificiale in ogni processo dell'azienda, anche in quelli critici.</p>
<div class="rw"><h3>Nelle attività</h3><div><p>Più velocità, più precisione, più lavoro svolto dalle stesse persone.</p>{ex("Un report mensile si prepara da solo, dai dati dei sistemi.")}</div></div>
<div class="rw"><h3>Tra i processi</h3><div><p>L'AI svolge il raccordo tra i dipartimenti e mantiene il lavoro in movimento.</p>{ex("Una scadenza in un reparto attiva le attività collegate negli altri.")}</div></div>
<div class="inl"><b>+25%</b> di risultati di business per le aziende AI First entro il 2028. <span>Gartner, 2025</span></div>'''))
V.append(("Voce di dizionario","Il modello presentato come una definizione: termine, categoria, significato. Poi gli effetti, numerati.",
f'''{EYE}<div class="dic"><h2>AI First</h2><p class="cat">modello organizzativo</p>
<p class="ans">Integrazione dell'intelligenza artificiale in ogni processo aziendale, compresi quelli critici.</p></div>
<ol class="eff"><li><h3>Rende più efficiente ogni attività.</h3>{ex("Un contratto si analizza con le clausole critiche già evidenziate.")}</li>
<li><h3>Collega i processi tra i dipartimenti.</h3>{ex("Le decisioni di una riunione diventano attività assegnate nei reparti coinvolti.")}</li></ol>
<div class="inl"><b>+25%</b> di risultati di business per le aziende AI First entro il 2028. <span>Gartner, 2025</span></div>'''))
V.append(("Un modello, due livelli","Il titolo annuncia la struttura; i due livelli sono due colonne grandi, con lo stesso peso.",
f'''{EYE}<h2>Un modello organizzativo, due livelli di valore.</h2>
<p class="lead">Il modello AI First integra l'intelligenza artificiale in ogni processo dell'azienda, anche in quelli critici.</p>
<div class="lv"><div><p class="k">Le attività</p><h3>Diventano più rapide e precise.</h3>{ex("Le email in arrivo sono già smistate e pronte per la risposta.")}</div>
<div><p class="k">I processi</p><h3>Si collegano tra i dipartimenti.</h3>{ex("Un reclamo avvia la verifica in qualità e aggiorna il commerciale.")}</div></div>
<div class="inl"><b>+25%</b> di risultati di business per le aziende AI First entro il 2028. <span>Gartner, 2025</span></div>'''))
V.append(("Tre frasi","Il copy è tre frasi grandi, una dopo l'altra: che cos'è, dove agisce, che cosa produce. Gli esempi sono piccoli, a lato.",
f'''{EYE}<div class="tf"><p class="big3">Il modello AI First è un modello organizzativo.</p>
<p class="big3">Porta l'intelligenza artificiale in ogni processo, anche nei più critici.</p>
<p class="big3">Rende più efficiente ogni attività e collega tra loro i dipartimenti.</p></div>
<div class="two sm"><div>{ex("Nelle attività: le richieste dei clienti arrivano già classificate.")}</div><div>{ex("Tra i dipartimenti: un ordine chiuso aggiorna produzione e logistica.")}</div></div>
<div class="inl"><b>+25%</b> di risultati di business per le aziende AI First entro il 2028. <span>Gartner, 2025</span></div>'''))
CSS3=r"""
.s2 h2{max-width:none}.ctr{text-align:center;max-width:820px;margin:0 auto}.ctr .lead{margin-left:auto;margin-right:auto}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:clamp(36px,5vw,56px) 0}.two>div{background:#F4F4F2;border-radius:18px;padding:clamp(22px,3vw,32px)}.two.sm>div{background:none;padding:0;border-top:1px solid #DDD;padding-top:14px}
.eg{margin:10px 0 0;color:#77776F;font-size:16px}
.big{margin-top:clamp(40px,6vw,64px)}.big b{display:block;font-size:clamp(56px,7vw,96px);font-weight:600;letter-spacing:-.05em;line-height:1}.big p{margin:12px auto 4px;max-width:28em}.src{color:#8A8A86;font-size:13px;margin:0}
.ans{font-size:clamp(24px,2.6vw,36px);line-height:1.2;letter-spacing:-.025em;font-weight:500;max-width:22em;margin:0 0 clamp(40px,6vw,64px)}
.rw{display:grid;grid-template-columns:1fr 2fr;gap:24px;border-top:1px solid #DDD;padding:22px 0}.rw p{margin:0}.rw h3{margin:0}
.inl{margin-top:clamp(36px,5vw,56px);border-top:2px solid #141414;padding-top:18px;font-size:18px}.inl b{font-size:28px;letter-spacing:-.03em;margin-right:6px}.inl span{color:#8A8A86;font-size:13px;margin-left:8px}
.dic h2{font-size:clamp(56px,8vw,112px);margin:0}.dic .cat{font-style:italic;color:#6E6E6A;font-size:20px;margin:6px 0 24px}
.eff{list-style:none;padding:0;margin:0;counter-reset:f;display:grid;grid-template-columns:1fr 1fr;gap:24px}.eff li{counter-increment:f;border-top:1px solid #DDD;padding-top:18px}.eff li:before{content:counter(f) ".";font-weight:600;color:#8A8A86;display:block;margin-bottom:8px}
.lv{display:grid;grid-template-columns:1fr 1fr;gap:16px}.lv>div{border:1.5px solid #141414;border-radius:20px;padding:clamp(24px,3vw,36px);min-height:240px;display:flex;flex-direction:column}.lv .k{font-size:15px;font-weight:600;color:#6E6E6A;margin:0 0 auto;padding-bottom:40px}.lv h3{font-size:clamp(24px,2.4vw,32px)}
.big3{font-size:clamp(26px,3vw,42px);line-height:1.15;letter-spacing:-.03em;font-weight:600;margin:0 0 18px;max-width:20em}.big3:nth-child(2){color:#555}.big3:nth-child(3){color:#888}
@media(max-width:820px){.two,.rw,.eff,.lv{grid-template-columns:1fr}.rw{gap:6px}.lv>div{min-height:0}}
"""
