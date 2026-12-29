#!/usr/bin/env python3
"""Versione minimale del sito Dmood. Uso: python3 build.py  -> scrive minimale.html"""
import re,html,pathlib
D=pathlib.Path(__file__).parent
att=(D/'attuale.html').read_text()
LOGO=re.search(r'<svg viewBox="0 0 260 35".*?</svg>',att,re.S).group(0)
F=lambda p:f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{p}</svg>'
S=lambda p:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
I=dict(
 passi=F('<rect x="3" y="3.5" width="11" height="5" rx="2.5"/><rect x="7" y="9.5" width="11" height="5" rx="2.5"/><rect x="10" y="15.5" width="11" height="5" rx="2.5"/>'),
 persona=F('<circle cx="12" cy="7.5" r="4.5"/><path d="M4 21a8 8 0 0 1 16 0z"/>'),
 scudo=F('<path d="M12 2.5 4 5.5v6c0 4.8 3.4 8.6 8 10 4.6-1.4 8-5.2 8-10v-6z"/>'),
 barre=F('<rect x="3" y="13" width="5" height="8" rx="2"/><rect x="9.5" y="8" width="5" height="13" rx="2"/><rect x="16" y="3" width="5" height="18" rx="2"/>'),
 innesto=F('<path d="M3 6h5a6 6 0 0 1 0 12H3z"/><path d="M21 6h-5a6 6 0 0 0 0 12h5z"/>'),
 libro=F('<path d="M4 4h6v16H6a2 2 0 0 1-2-2z"/><path d="M12 4h3a6 6 0 0 1 6 6v4a6 6 0 0 1-6 6h-3z"/>'),
 quattro=F('<rect x="3" y="3" width="8" height="8" rx="3"/><rect x="13" y="3" width="8" height="8" rx="4"/><rect x="3" y="13" width="8" height="8" rx="4"/><rect x="13" y="13" width="8" height="8" rx="3"/>'),
 moduli=F('<rect x="3" y="4" width="7" height="16" rx="3"/><rect x="12" y="4" width="9" height="4.6" rx="2.3"/><rect x="12" y="9.7" width="9" height="4.6" rx="2.3"/><rect x="12" y="15.4" width="9" height="4.6" rx="2.3"/>'))

# Terzo livello: i testi completi del sito attuale, aperti al clic. chiave: (sezione, titolo, introduzione, [(voce, testo)])
P={
'perche':('Perché Dmood Intelligence','Sei garanzie per l’organizzazione.','La conoscenza, le integrazioni e le logiche operative diventano un patrimonio dell’organizzazione, indipendentemente dai modelli AI utilizzati.',[('Sicurezza e riservatezza', 'L’azienda stabilisce quali dati l’AI può utilizzare, per quali finalità e nel rispetto delle autorizzazioni assegnate a ciascun utente.'), ('Integrazione con i sistemi aziendali', 'L’AI accede alle informazioni e svolge attività sui sistemi già in uso, evitando la frammentazione dei dati e la duplicazione del lavoro.'), ('Valorizzazione della conoscenza', 'Competenze, procedure ed esperienza maturata nel tempo diventano un patrimonio comune e riutilizzabile in tutta l’organizzazione.'), ('Affidabilità dei risultati', 'L’AI elabora le risposte su fonti aziendali verificabili e su criteri definiti dall’azienda, riducendo il rischio di errori e incongruenze.'), ('Controllo dell’utilizzo e dei costi', 'L’azienda monitora l’adozione dell’AI nei dipartimenti, ne misura i costi e sceglie per ogni attività il modello più adatto ed efficiente.'), ('Indipendenza tecnologica', 'L’azienda può adottare nuovi modelli di AI senza ricostruire le applicazioni, le integrazioni e le logiche operative sviluppate nel tempo.')]),
'fondi':('Formazione','Formazione finanziabile attraverso i fondi interprofessionali.','Siamo certificati ISO 9001:2015 – EA 37 per la progettazione e l’erogazione di attività formative. Le aziende possono finanziare i nostri percorsi attraverso le risorse dei fondi interprofessionali a cui aderiscono, secondo le condizioni previste dal proprio fondo.',[]),
}
def pannello(k):
    s,t,d,v=P[k]
    li=''.join(f'<li><b>{a}</b>{f"<span>{b}</span>" if b else ""}</li>' for a,b in v)
    return f'<template id="p-{k}"><p class="lab">{s}</p><h2 id="dlg-t">{t}</h2>{f"<p class=d>{d}</p>" if d else ""}{f"<ul>{li}</ul>" if li else ""}</template>'
PIU='<i class="piu" aria-hidden="true"></i>'
def bt(k,cls,inner): return f'<button type="button" class="{cls}" data-p="{k}" aria-haspopup="dialog">{inner}</button>'
def tile(k,cls,n,t,vis): return f'<article class="tile {cls}"><div class="tx"><h3>{n}</h3><p>{t}</p></div><div class="vis" aria-hidden="true">{vis}</div></article>'
def pan(v,t,l): return f'<article class="pan"><div class="vis" aria-hidden="true">{v}</div><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in l)}</ul></article>'
CTA='<a class="btn" href="https://cal.com/dmood/30min" target="_blank" rel="noopener">Parliamone<i aria-hidden="true">↗</i></a>'
MAN='https://dmood-website.vercel.app/manifesto/Dmood-Manifesto.pdf'

V_PERS='<svg viewBox="0 0 400 220"><g class="onde" fill="none" stroke="#0A0A0A"><circle cx="200" cy="110" r="48"/><circle cx="200" cy="110" r="74"/><circle cx="200" cy="110" r="100"/></g><circle cx="200" cy="110" r="26" fill="#0A0A0A"/><g fill="#8EFF01"><circle cx="200" cy="103.500" r="6"/><path d="M188 122a12 11 0 0 1 24 0z"/></g></svg>'
nodi=[(80,60),(320,60),(80,160),(320,160)]
V_DIP='<svg viewBox="0 0 400 220"><g fill="none" stroke="#0A0A0A" stroke-opacity=".22" stroke-width="1.500">'+''.join(f'<path d="M{x} {y}L200 110"/>' for x,y in nodi)+'</g><g class="flussi" fill="none" stroke="#0A0A0A" stroke-width="2.500" stroke-linecap="round">'+''.join(f'<path pathLength="100" d="M{x} {y}L200 110L{400-x} {220-y}"/>' for x,y in nodi)+'</g>'+''.join(f'<circle cx="{x}" cy="{y}" r="22" fill="#fff" stroke="#0A0A0A" stroke-width="1.500"/><circle cx="{x}" cy="{y}" r="5" fill="#0A0A0A"/>' for x,y in nodi)+'<circle cx="200" cy="110" r="26" fill="#0A0A0A"/><circle cx="200" cy="110" r="7" fill="#8EFF01"/></svg>'
# Interni scelti da Fabio (28/12): My Agent 1, AI Module 6, AI Flow 10, AI Connect 2, AI Governance 1
import pezzi
_N=pezzi.tutti(1);_W=pezzi.tutti(1,True)
V_AG='<div class="largo">'+_W[0][1][0][1]+'</div><div class="stretto">'+_N[0][1][0][1]+'</div>'
V_MO,V_FL,V_CO,V_GO=(_N[c][1][n-1][1] for c,n in ((1,6),(2,10),(3,2),(4,1)))

perche=[('Sicurezza e riservatezza','scudo'),('Integrazione con i sistemi aziendali','innesto'),('Valorizzazione della conoscenza','libro'),('Affidabilità dei risultati','quattro'),('Controllo dell’utilizzo e dei costi','barre'),('Indipendenza tecnologica','moduli')]
ruoli=[('Management','Comprendere l’impatto dell’AI sul business, riconoscere le opportunità e guidare l’adozione.'),('IT','Acquisire le competenze per gestire l’infrastruttura, governare gli accessi e realizzare nuove automazioni.'),('Team operativi','Utilizzare gli strumenti nelle attività quotidiane, verificarne i risultati e valorizzare le proprie competenze.')]
supp=[('Aggiornamento continuo','L’infrastruttura evolve con i modelli e le opportunità offerte dal mercato dell’AI.'),('Nuove applicazioni','Nuovi strumenti e automazioni rispondono alle esigenze che emergono nel tempo.'),('Competenze dedicate','Specialisti AI lavorano in modo continuativo al fianco di IT e management.')]
princ=[('passi','Adoption by Design','L’adozione si progetta, non si impone.'),('persona','Human in the Loop','Le persone mantengono il controllo delle decisioni.'),('scudo','Governance by Design','Sicurezza, controllo e tracciabilità fin dalla progettazione.'),('barre','Continuous Evolution','Tecnologie, competenze e processi evolvono insieme.')]
loghi=[('siae','SIAE'),('mic','Ministero della Cultura'),('eiis','EIIS'),('danjohn','Dan John'),('pe-learning','Pe-Learning'),('ales','ALES'),('comunico','Comunico'),('samnium','Samnium Innovation Hub')]
LG=''.join(f'<img src="loghi/{f}.png" alt="{a}">' for f,a in loghi)

body=f'''
<header><a href="#top" aria-label="Dmood">{LOGO}</a><a class="ml" href="{MAN}" target="_blank" rel="noopener">Manifesto</a></header>
<main id="top">
<section class="hero"><div class="w">
<div class="su"><p class="lab">AI First</p><h1>Guidiamo le organizzazioni verso il modello AI&nbsp;First.</h1>{CTA}</div>
<p class="chi"><b>Siamo una software house specializzata in AI Business Engineering.</b> Uniamo ingegneria del software, progettazione dei processi e formazione per rendere l’AI parte integrante del modo di lavorare.</p></div></section>

<section class="carta" id="modello"><div class="w">
<p class="lab">Il modello AI First</p><h2>Il modello con cui rendiamo l’AI parte del lavoro di tutti i giorni.</h2>
<div class="due">{pan(V_PERS,'Amplifichiamo le capacità delle persone.',['Semplifichiamo le attività quotidiane','Valorizziamo la conoscenza aziendale','Supportiamo le analisi e le decisioni complesse'])}{pan(V_DIP,'Connettiamo i flussi di lavoro tra dipartimenti.',['Riduciamo i colli di bottiglia','Facilitiamo lo scambio di informazioni e conoscenze','Presidiamo le attività che rischiano di rimanere senza coordinamento'])}</div></div></section>

<section class="bianco" id="metodo"><div class="w">
<p class="lab">Come operiamo</p><h2>Progettiamo l’adozione, non solo la tecnologia.</h2>
<ul class="princ">{''.join(f'<li>{I[i]}<h3>{a}</h3><p>{b}</p></li>' for i,a,b in princ)}</ul></div></section>

<section class="nero" id="intelligence"><div class="w">
<p class="lab">Dmood Intelligence</p><h2>Installiamo l’infrastruttura che connette persone, conoscenza e processi.</h2>
<div class="bento">
{tile('agent','ag','My Agent','Affianca le persone nello svolgimento delle attività quotidiane.',V_AG)}
{tile('module','mo','AI Module','Esegue compiti specifici, con moduli di base e su misura.',V_MO)}
{tile('flow','fl','AI Flow','Monitora gli eventi e automatizza le attività operative.',V_FL)}
{tile('connect','co','AI Connect','Facilita lo scambio di informazioni e il coordinamento tra dipartimenti.',V_CO)}
{tile('governance','go','AI Governance','Garantisce il controllo e la tracciabilità dell’utilizzo dell’AI.',V_GO)}
</div></div></section>

<section class="nero att" id="perche"><div class="w">
<p class="lab">Perché Dmood Intelligence</p><h2>Per ampliare le capacità mantenendo il controllo su dati, processi e costi.</h2>
<ul class="sei">{''.join(f'<li class="mot">{I[i]}<b>{t}</b></li>' for t,i in perche)}</ul>
{bt('perche','lk','Che cosa garantisce'+PIU)}</div></section>

<section class="carta" id="formazione"><div class="w">
<p class="lab">Formazione e adozione</p><h2>Un percorso di formazione per ogni ruolo.</h2>
<div class="righe">{''.join(f'<div class="riga"><h3>{a}</h3><p>{b}</p></div>' for a,b in ruoli)}</div>
{bt('fondi','lk','Finanziabile con i fondi interprofessionali'+PIU)}</div></section>

<section class="bianco" id="supporto"><div class="w">
<p class="lab">Supporto operativo</p><h2>Un team dedicato all’evoluzione del modello AI&nbsp;First.</h2>
<ul class="tre">{''.join(f'<li class="voce"><h3>{a}</h3><p>{b}</p></li>' for a,b in supp)}</ul></div></section>

<section class="nero fine" id="contatti"><div class="w"><h2>Il tuo progetto,<br>il nostro prossimo successo.</h2><div class="az">{CTA}<a class="btn2" href="{MAN}" target="_blank" rel="noopener">Leggi il manifesto</a></div></div>
<div class="loghi" aria-label="Clienti"><div>{LG}</div><div aria-hidden="true">{LG.replace(' alt="',' data-a="')}</div></div></section>
</main>
<footer><div class="w"><span>Dmood S.r.l. · P.IVA 17789571001</span><span>Via dello Scalo San Lorenzo 10, Roma</span><a href="mailto:info@developermood.com">info@developermood.com</a></div></footer>
<dialog id="dlg" aria-labelledby="dlg-t"><button type="button" class="x" aria-label="Chiudi"></button><div id="dlg-c"></div></dialog>
{''.join(map(pannello,P))}
'''
page=f'''<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dmood, versione minimale</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400..800&display=swap" rel="stylesheet">
<style>{(D/'stile.css').read_text()}</style></head><body>{body}<script>{(D/'app.js').read_text()}</script></body></html>'''
(D/'minimale.html').write_text(page)
