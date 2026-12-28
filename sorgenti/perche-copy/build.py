# Copy di «Perché Dmood Intelligence» (Fabio, 2026-12-15 15:09): titolo sui vantaggi, testo, sei vantaggi con icona.
# Sostituisce domanda sui provider, loghi e i tre motivi della V1 di perche-dieci.
import re
H2="I vantaggi di un'infrastruttura AI aziendale."
TX=("Con Dmood Intelligence, l'azienda gestisce la propria conoscenza, le regole operative e le integrazioni con i sistemi informativi "
    "indipendentemente dai modelli di AI utilizzati. Può così scegliere le tecnologie più adatte alle proprie esigenze e aggiornarle nel tempo, "
    "preservando gli investimenti già effettuati.")
IT=[("Sicurezza e <br>riservatezza","L'azienda stabilisce quali dati l'AI può utilizzare, per quali finalità e nel rispetto delle autorizzazioni assegnate a ciascun utente.","sh"),
("Integrazione con <br>i sistemi aziendali","L'AI accede alle informazioni e svolge attività sui sistemi già in uso, evitando la frammentazione dei dati e la duplicazione del lavoro.","con"),
("Valorizzazione <br>della conoscenza","Competenze, procedure ed esperienza maturata nel tempo diventano un patrimonio comune e riutilizzabile in tutta l'organizzazione.","dat"),
("Affidabilità <br>dei risultati","L'AI elabora le risposte su fonti aziendali verificabili e su criteri definiti dall'azienda, riducendo il rischio di errori e incongruenze.","ma"),
("Controllo dell'utilizzo <br>e dei costi","L'azienda monitora l'adozione dell'AI nei dipartimenti, ne misura i costi e sceglie per ogni attività il modello più adatto ed efficiente.","gov"),
("Indipendenza <br>tecnologica","L'azienda può adottare nuovi modelli di AI senza ricostruire le applicazioni, le integrazioni e le logiche operative sviluppate nel tempo.","mod")]
def apply(h,ico):
    h=re.sub(r'<h2>[^<]*</h2>',f'<h2>{H2}</h2>',h,count=1)
    h=re.sub(r'<div class="pv3 ql">.*?</div>','',h,count=1,flags=re.S)
    h=re.sub(r'<div class="g blk ansr">.*?</div>','',h,count=1,flags=re.S)
    h=h.replace(f'<h2>{H2}</h2>',f'<h2>{H2}</h2><p class="txt pq-tx">{TX}</p>',1)
    # Fabio 2026-12-16 15:41: nei blocchi solo icona e titolo; il testo si apre in una finestra (pq-mo, apertura dal blocco cliccato)
    cols='<div class="g p3 blk pq6">'+''.join(f'<button type="button" class="c-4 rv pq-k" aria-haspopup="dialog"><span class="pq-top">{ico(k)}<span class="pq-pl" aria-hidden="true"></span></span><h3>{t}</h3><p class="txt s pq-x">{x}</p></button>' for t,x,k in IT)+'</div>'
    i=h.index('<div class="g p3 blk">');j=h.rindex('</div></section>')
    return h[:i]+cols+h[j:]
CSS='.pq6 h3{white-space:nowrap}.pq-tx{margin-top:clamp(20px,2vw,28px);max-width:44em}.pq6{row-gap:clamp(40px,4vw,64px)!important}'

CSS+=r"""
.pq6{row-gap:clamp(16px,1.6vw,24px)!important}
.pq-k{font:inherit;color:inherit;text-align:left;background:transparent;border:1px solid rgba(238,242,234,.12);border-radius:24px;padding:clamp(22px,2.2vw,32px);cursor:pointer;display:flex;flex-direction:column;gap:clamp(28px,3vw,48px);transition:background .35s,border-color .35s,transform .35s cubic-bezier(.2,.7,.2,1)}
.pq-k:hover{border-color:rgba(238,242,234,.24)}.pq-k:active{transform:scale(.99)}
.pq-k:focus-visible{outline:2px solid #8EFF01;outline-offset:3px}
.pq-k h3{margin:0!important}.pq-k .pq-x{display:none}
.pq-top{display:flex;justify-content:space-between;align-items:flex-start;width:100%}
.pq-pl{width:36px;height:36px;border-radius:50%;border:1px solid rgba(238,242,234,.2);position:relative;flex:none;transition:background .3s,border-color .3s,transform .4s cubic-bezier(.2,.7,.2,1)}
.pq-pl::before,.pq-pl::after{content:"";position:absolute;left:50%;top:50%;width:12px;height:1.5px;margin:-.75px 0 0 -6px;background:currentColor;border-radius:2px}.pq-pl::after{transform:rotate(90deg)}
.pq-k:hover .pq-pl{border-color:rgba(238,242,234,.45)}
.pq-mo{position:fixed;inset:0;z-index:120;display:grid;place-items:center;padding:20px;pointer-events:none;visibility:hidden}
.pq-mo.on{pointer-events:auto;visibility:visible}
.pq-bd{position:absolute;inset:0;background:rgba(8,9,10,.55);-webkit-backdrop-filter:blur(0);backdrop-filter:blur(0);opacity:0;transition:opacity .5s,backdrop-filter .5s,-webkit-backdrop-filter .5s}
.pq-mo.on .pq-bd{opacity:1;-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
.pq-pn{position:relative;width:min(560px,100%);background:#1A1C1E;color:#EEF2EA;border:1px solid rgba(238,242,234,.12);border-radius:28px;padding:clamp(28px,3.4vw,48px);box-shadow:0 40px 120px -30px rgba(0,0,0,.7);transform-origin:top left;will-change:transform}
.pq-pn .ic{margin-bottom:clamp(28px,3vw,44px)}
.pq-pn h3{margin:0 0 16px;font-size:clamp(26px,2.4vw,36px)!important;letter-spacing:-.03em;line-height:1.1;color:#EEF2EA}
.pq-pn p{margin:0;font-size:clamp(17px,1.3vw,19px);line-height:1.55;color:#A3A6A1}
.pq-pn .ic,.pq-pn h3,.pq-pn p{opacity:0;transform:translateY(12px);transition:opacity .45s,transform .55s cubic-bezier(.2,.7,.2,1)}
.pq-mo.ld .pq-pn .ic,.pq-mo.ld .pq-pn h3,.pq-mo.ld .pq-pn p{opacity:1;transform:none}
.pq-mo.ld .pq-pn h3{transition-delay:.06s}.pq-mo.ld .pq-pn p{transition-delay:.12s}
.pq-cl{position:absolute;top:16px;right:16px;width:44px;height:44px;border-radius:50%;border:1px solid rgba(238,242,234,.16);background:transparent;color:#EEF2EA;cursor:pointer;opacity:0;transition:opacity .3s .15s,background .3s}
.pq-cl::before,.pq-cl::after{content:"";position:absolute;left:50%;top:50%;width:14px;height:1.5px;margin:-.75px 0 0 -7px;background:currentColor;transform:rotate(45deg)}.pq-cl::after{transform:rotate(-45deg)}
.pq-mo.ld .pq-cl{opacity:1}.pq-cl:hover{background:rgba(238,242,234,.08)}
html.pq-lock{overflow:hidden}
@media(max-width:860px){.pq-k{flex-direction:row-reverse;align-items:center;gap:16px;padding:18px 20px;border-radius:20px}.pq-k .pq-top{width:auto}.pq-k .pq-top .ic{display:none}.pq-k h3{flex:1;white-space:normal!important}
.pq-mo{align-items:end;padding:10px}.pq-pn{border-radius:28px}}
@media(prefers-reduced-motion:reduce){.pq-pn,.pq-bd{transition:none!important}}
"""
JS=r"""(function(){
var mo,pn,last;
function mk(){mo=document.createElement('div');mo.className='pq-mo';mo.setAttribute('role','dialog');mo.setAttribute('aria-modal','true');
 mo.innerHTML='<div class="pq-bd"></div><div class="pq-pn"><button type="button" class="pq-cl" aria-label="Chiudi"></button><div class="pq-c"></div></div>';
 document.body.appendChild(mo);pn=mo.querySelector('.pq-pn');
 mo.querySelector('.pq-bd').onclick=close;mo.querySelector('.pq-cl').onclick=close;}
function fl(r){var p=pn.getBoundingClientRect();return 'translate('+(r.left-p.left)+'px,'+(r.top-p.top)+'px) scale('+(r.width/p.width)+','+(r.height/p.height)+')'}
function open(k){if(!mo)mk();last=k;var ic=k.querySelector('.ic'),c=mo.querySelector('.pq-c');
 c.innerHTML=(ic?ic.outerHTML:'')+'<h3>'+k.querySelector('h3').innerHTML+'</h3><p>'+k.querySelector('.pq-x').textContent+'</p>';
 mo.classList.add('on');document.documentElement.classList.add('pq-lock');
 var r=k.getBoundingClientRect();
 if(matchMedia('(prefers-reduced-motion:reduce)').matches){mo.classList.add('ld');return}
 pn.animate([{transform:fl(r),borderRadius:'24px',opacity:.4},{transform:'none',borderRadius:'28px',opacity:1}],{duration:620,easing:'cubic-bezier(.2,.9,.2,1)'});
 k.style.opacity='0';
 setTimeout(function(){mo.classList.add('ld');mo.querySelector('.pq-cl').focus({preventScroll:true})},180);}
function close(){if(!mo||!mo.classList.contains('on'))return;var k=last;mo.classList.remove('ld');
 var a=pn.animate([{transform:'none',opacity:1},{transform:fl(k.getBoundingClientRect()),opacity:.2}],{duration:420,easing:'cubic-bezier(.4,0,.2,1)'});
 a.onfinish=function(){mo.classList.remove('on');k.style.opacity='';document.documentElement.classList.remove('pq-lock');k.focus({preventScroll:true})};}
document.addEventListener('click',function(e){var k=e.target.closest('.pq-k');if(k)open(k)});
document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
window.PQopen=open;
})();
"""
