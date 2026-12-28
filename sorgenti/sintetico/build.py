# Versione sintetica (Fabio, 2026-12-22): titoli più brevi con lo stesso senso, una riga di introduzione,
# descrizioni delle card nascoste e aperte nella finestra di dettaglio (come i vantaggi). Attiva di base; interruttore nella barra.
T={ # titolo attuale (testo, senza a capo) -> nuovo titolo
 "Due ambiti di intervento che estendono i benefici dell'AI a tutta l'organizzazione.":"Estendiamo i benefici dell'AI a tutta l'organizzazione.",
 "Installiamo l'infrastruttura che porta l'AI oltre la dimensione individuale.":"Portiamo l'AI oltre il singolo utente.",
 "Installiamo l'infrastrutturache porta l'AI oltre ladimensione individuale.":"Portiamo l'AI oltre il singolo utente.",
 "Formiamo le competenze per un nuovo modo di lavorare.":"Formiamo le competenze per lavorare con l'AI.",
 "Un team dedicato all'evoluzione continua della tua azienda.":"Un team dedicato all'evoluzione continua.",
 "L'AI nei processi reali delle aziende.":"L'AI nei processi delle aziende.",
 "La nostra visione di azienda AI First.":"La nostra visione dell'azienda AI First.",
}
H3={
 "Comprendere e guidare il cambiamento.":"Guidare il cambiamento.",
 "Governare ed estendere le capacità dell’AI.":"Governare ed estendere l'AI.",
 "Governare ed estendere le capacità dell'AI.":"Governare ed estendere l'AI.",
 "Evolvere le proprie competenze.":"Lavorare con l'AI.",
}
INTRO={ # sezione -> riga di introduzione
 "modello":"Partiamo dai sistemi e dai modi di lavorare già in uso in azienda.",
 "intelligence":"Una tecnologia in continua evoluzione che estende le capacità dell’intelligenza artificiale oltre il singolo utente, integrandole nei sistemi e nel modello operativo.",
 "perche":"La conoscenza, le integrazioni e le logiche operative diventano un patrimonio dell’organizzazione, indipendentemente dai modelli AI utilizzati.",
 "adozione":"Percorsi di formazione e affiancamento operativo, differenziati per ruolo, per accompagnare l’adozione dell’AI a tutti i livelli dell’organizzazione.",
 "operativo":"Affianchiamo l’organizzazione nel tempo, garantendo continuità operativa, aggiornamento tecnologico e sviluppo di nuove applicazioni, per estendere progressivamente i benefici dell’AI.",
}
P={ # testi brevi nei numeri e note
 "Qualità degli output nelle attività compatibili con le capacità dell'AI.":"Qualità degli output nelle attività adatte all'AI.",
 "Della giornata lavorativa è dedicato alle attività di coordinamento anziché al lavoro specialistico e strategico.":"Della giornata lavorativa va in attività di coordinamento.",
 "Nove principi su persone, conoscenza, tecnologia e processi aziendali.":"Nove principi su persone, conoscenza, tecnologia e processi.",
}
NOTE='<b>Formazione finanziabile.</b> I nostri percorsi formativi possono rientrare nei piani di formazione finanziata dell’azienda attraverso i fondi interprofessionali, nel rispetto dei relativi requisiti.'
# parti in grigio dei nuovi titoli (stile developermood: prima parte attenuata)
DIM=[["Estendiamo i benefici","Estendiamo i benefici dell'AI ","pre"],["Portiamo l'AI oltre","Portiamo l'AI ","pre"],
 ["Formiamo le competenze per lavorare","Formiamo le competenze ","pre"],["Un team dedicato all'evoluzione continua.","Un team dedicato ","pre"],
 ["L'AI nei processi delle","L'AI ","pre"]]
import json
CSS=r'''
html.syn main .slot :is(.sy-k){cursor:pointer;position:relative}
html.syn main .slot .sy-k .pq-x{display:none!important}
.sy-pl{position:absolute;top:clamp(18px,2vw,28px);right:clamp(18px,2vw,28px);width:36px;height:36px;border-radius:50%;border:1px solid currentColor;opacity:.35;transition:opacity .3s,transform .4s cubic-bezier(.2,.7,.2,1)}
.sy-pl::before,.sy-pl::after{content:"";position:absolute;left:50%;top:50%;width:12px;height:1.5px;margin:-.75px 0 0 -6px;background:currentColor;border-radius:2px}.sy-pl::after{transform:rotate(90deg)}
html.syn .sy-k:hover .sy-pl{opacity:.7}
html.syn main .slot .sy-k h3{padding-right:52px}
html.syn main .slot .c-side .txt.sy-i{font-size:clamp(17px,1.35vw,20px)!important;line-height:1.45!important;max-width:36ch}
html.syn main .slot :is(.c-side) .txt:not(.sy-i){display:none!important}
html.syn main .slot .pq-tx.sy-i{max-width:46ch}
html.syn main .slot .src{display:none}
html.syn main .slot[data-s=adozione] .stk{min-height:0!important}
.mb .mb-sy{width:auto!important;padding:0 12px!important;font:600 12px/1 'Hanken Grotesk',system-ui,sans-serif;white-space:nowrap;border-radius:999px;border:1px solid rgba(255,255,255,.2);background:transparent;color:#EEF2EA;height:34px;cursor:pointer}
html.syn .mb .mb-sy{background:#8EFF01;color:#0B0C0D;border-color:#8EFF01}
'''
JS=r'''(function(){var H=document.documentElement,on=true;try{on=localStorage.getItem('sf-syn')!=='0'}catch(e){}
H.classList.toggle('syn',on);window.SYN=on;
function bar(){var m=document.getElementById('mb');if(!m||m.querySelector('.mb-sy'))return;var b=document.createElement('button');b.type='button';b.className='mb-sy';b.textContent=on?'Testi sintetici':'Testi completi';b.title='Passa tra testi sintetici e testi completi';
 b.onclick=function(){try{localStorage.setItem('sf-syn',on?'0':'1')}catch(e){}location.reload()};var x=m.querySelector('.mb-x');m.insertBefore(b,x||null)}
document.addEventListener('DOMContentLoaded',bar);setTimeout(bar,1500);
if(!on)return;
var T=%T%,H3=%H3%,IN=%IN%,P=%P%,NOTE=%NOTE%;
var n=function(t){return t.replace(/\s+/g,' ').trim()};
document.querySelectorAll('main h2').forEach(function(h){var k=n(h.textContent);if(T[k])h.textContent=T[k]});
document.querySelectorAll('main h3').forEach(function(h){var k=n(h.textContent);if(H3[k])h.textContent=H3[k]});
document.querySelectorAll('main p').forEach(function(p){var k=n(p.textContent);if(P[k])p.textContent=P[k]});
document.querySelectorAll('main .anote').forEach(function(p){p.innerHTML=NOTE});
Object.keys(IN).forEach(function(s){document.querySelectorAll('.slot[data-s='+s+'] .alt').forEach(function(a){
 var t=a.querySelector('.hd .c-side .txt')||a.querySelector('.hd .pq-tx')||a.querySelector('.hd p.txt');if(t){t.textContent=IN[s];t.classList.add('sy-i')}})});
/* descrizioni delle card: nascoste, si aprono nella finestra di dettaglio */
['modello','adozione','operativo'].forEach(function(s){document.querySelectorAll('.slot[data-s='+s+'] h3').forEach(function(h){
 var p=h.nextElementSibling;if(!p||p.tagName!=='P'||!p.classList.contains('txt'))return;var k=h.closest('.stk')||h.parentElement;
 if(k.querySelectorAll('h3').length>1)return;if(k.children.length<=2&&!k.querySelector('.ic')&&k.parentElement&&k.parentElement.querySelectorAll('h3').length===1)k=k.parentElement;
 p.classList.add('pq-x');k.classList.add('sy-k');var pl=document.createElement('span');pl.className='sy-pl';pl.setAttribute('aria-hidden','true');k.appendChild(pl);
 k.setAttribute('role','button');k.tabIndex=0})});
document.addEventListener('click',function(e){var k=e.target.closest('.sy-k');if(k&&window.PQopen&&!e.target.closest('a'))PQopen(k)});
document.addEventListener('keydown',function(e){var k=e.target.closest&&e.target.closest('.sy-k');if(k&&(e.key==='Enter'||e.key===' ')&&window.PQopen){e.preventDefault();PQopen(k)}});
})();
'''
J=lambda o:json.dumps(o,ensure_ascii=False)
JS=JS.replace('%T%',J(T)).replace('%H3%',J(H3)).replace('%IN%',J(INTRO)).replace('%P%',J(P)).replace('%NOTE%',J(NOTE))
