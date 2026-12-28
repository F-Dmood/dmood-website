# Manifesto Dmood nel sito (Fabio, 2026-12-18): pulsante -> transizione a tutto schermo -> manifesto leggibile + download PDF.
# Testi dal PDF di Fabio (Dmood_Manifesto_grafite.pdf), file servito come manifesto/Dmood-Manifesto.pdf. Classi mf-*.
PDF='manifesto/Dmood-Manifesto.pdf'
INTRO_H="Un’azienda che utilizza l’intelligenza artificiale non è necessariamente un’azienda AI First."
INTRO=["L’intelligenza artificiale sta cambiando il modo in cui le persone lavorano. La sfida delle aziende è trasformare questo cambiamento individuale in una capacità dell’intera organizzazione.",
"Crediamo che questa trasformazione richieda un nuovo modo di concepire il rapporto tra persone, conoscenza, tecnologia e processi aziendali.",
"Da questa convinzione nasce la visione di Dmood."]
P=[("Diventare AI First non è una scelta. Governare il cambiamento lo è.",[
"L’intelligenza artificiale sta ridefinendo le capacità operative delle aziende e, di conseguenza, le condizioni in cui competono.",
"Non crediamo che le organizzazioni possano scegliere se affrontare questa trasformazione. Possono scegliere se subirla o governarla, sviluppando le competenze, le conoscenze e le capacità operative necessarie per beneficiare della sua continua evoluzione.",
"Essere AI First significa assumere un ruolo attivo in questo cambiamento."]),
("La competitività dell’azienda è un interesse condiviso.",[
"Il dibattito sull’intelligenza artificiale tende a contrapporre gli interessi delle aziende a quelli delle persone che vi lavorano.",
"Crediamo che questa contrapposizione non tenga conto di un elemento fondamentale: la capacità di un’azienda di rimanere competitiva è una delle condizioni per garantire continuità, occupazione e opportunità professionali.",
"Le aziende hanno la responsabilità di investire nelle competenze delle persone e di creare le condizioni per la loro evoluzione. Le persone, attraverso la propria esperienza e conoscenza, hanno un ruolo determinante nella costruzione delle nuove capacità dell’organizzazione."]),
("La produttività individuale non coincide con quella aziendale.",[
"Un’organizzazione in cui tutti utilizzano l’AI non è necessariamente un’organizzazione AI First.",
"Migliorare le prestazioni dei singoli non significa automaticamente migliorare il funzionamento dell’insieme.",
"Il valore organizzativo dell’intelligenza artificiale emerge quando le capacità acquisite dalle persone diventano parte di un modello operativo condiviso, in grado di migliorare anche le relazioni e le dipendenze tra le funzioni aziendali."]),
("Il maggiore potenziale dell’AI risiede nello spazio tra i processi.",[
"Per decenni le aziende hanno investito nell’ottimizzazione delle singole funzioni. Rimane uno spazio meno presidiato: quello delle dipendenze, degli scambi informativi e delle attività di raccordo.",
"In questo spazio, chi sostiene il carico di un’attività spesso non coincide con chi ne riceve il beneficio.",
"L’intelligenza artificiale offre la possibilità di ridurre questo disallineamento, intervenendo nei punti di connessione tra persone, funzioni e processi e contribuendo al funzionamento dell’organizzazione nel suo insieme."]),
("L’AI aziendale è un problema di conoscenza prima ancora che di tecnologia.",[
"La qualità dei modelli di intelligenza artificiale è soltanto una parte dell’equazione.",
"A differenza dell’utilizzo individuale, l’utilizzo aziendale dell’AI richiede la comprensione di un contesto complesso, fatto di procedure, regole, responsabilità, eccezioni e criteri decisionali.",
"Questa conoscenza è frammentata tra persone, documenti e sistemi informativi.",
"Ricostruirla e renderla disponibile nei processi è una delle condizioni fondamentali affinché l’intelligenza artificiale possa esprimere il proprio potenziale all’interno dell’organizzazione."]),
("La conoscenza si costruisce attraverso uno scambio di valore.",[
"Non crediamo che la conoscenza operativa di un’azienda possa essere ricostruita semplicemente chiedendo alle persone di documentare il proprio lavoro.",
"Crediamo in uno scambio continuo di valore: l’AI supporta le persone nelle loro attività e, attraverso le loro indicazioni, correzioni e validazioni, acquisisce il contesto necessario per supportarle sempre meglio.",
"La costruzione della conoscenza diventa così parte integrante del lavoro quotidiano e contribuisce alla formazione di un patrimonio condiviso dell’organizzazione."]),
("L’adozione non si impone. Si progetta.",[
"La disponibilità di una tecnologia non determina il suo utilizzo.",
"Le persone adottano nuovi strumenti quando ne riconoscono il valore, ne comprendono le possibilità e sviluppano le competenze necessarie per utilizzarli.",
"Per questo consideriamo l’adozione una condizione progettuale, non un’attività da affrontare dopo l’implementazione.",
"Il cambiamento deve partire dal lavoro delle persone, dalle loro esigenze e dalla loro esperienza."]),
("L’autonomia dell’AI non deve tradursi nella perdita di controllo delle persone.",[
"Crediamo nello Human-in-the-Loop come principio di progettazione, non come semplice meccanismo di sicurezza.",
"L’intelligenza artificiale può acquisire livelli crescenti di autonomia operativa, ma le persone devono mantenere la capacità di definirne le regole, supervisionarne le attività e intervenire quando necessario.",
"L’autonomia tecnologica deve essere compatibile con la responsabilità umana."]),
("L’intelligenza di un’azienda non può dipendere da un modello AI.",[
"I modelli di intelligenza artificiale evolvono, si alternano e diventano obsoleti.",
"La conoscenza, le regole, le integrazioni e le capacità operative costruite da un’organizzazione devono poter sopravvivere a questi cambiamenti.",
"Crediamo in aziende capaci di beneficiare dell’evoluzione tecnologica mantenendo il controllo del proprio patrimonio informativo, della propria infrastruttura e delle proprie scelte.",
"L’intelligenza costruita dall’azienda deve appartenere all’azienda."])]
IMP_H="Non semplicemente introdurre l’AI in azienda, ma contribuire a costruire aziende AI First."
IMP=["Crediamo che l’intelligenza artificiale rappresenti un’opportunità per ripensare il funzionamento delle organizzazioni, amplificare le capacità delle persone e valorizzare il patrimonio di conoscenze costruito nel tempo.",
"Il nostro impegno è accompagnare le aziende in questa trasformazione, mettendo a disposizione metodo, tecnologia e competenze per integrare l’intelligenza artificiale nel loro modo di operare."]
DL='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2v8m0 0L4.5 6.5M8 10l3.5-3.5M3 13h10" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def words(t,cls=''):
    return ' '.join(f'<span class="mf-w{cls}"><span style="--i:{i}">{w}</span></span>' for i,w in enumerate(t.split()))
NAV='<a href="#manifesto" class="mf-open mf-nav">Manifesto</a>'
BAND=f'''<section class="sec night mf-band" id="manifesto-band"><div class="w mf-bw"><div><p class="lab rv">Il Manifesto Dmood</p><h2 class="rv">La nostra visione<br>di azienda AI First.</h2></div>
<div class="mf-bs rv"><p class="txt">Nove principi su persone, conoscenza, tecnologia e processi aziendali.</p><div class="mf-ba"><a class="btn mf-open" href="#manifesto">Leggi il manifesto</a><a class="mf-dl0" href="{PDF}" download="Dmood-Manifesto.pdf">{DL}Scarica PDF</a></div></div></div></section>'''
def overlay():
    pr=''.join(f'''<article class="mf-p mf-r"><p class="mf-n">{i+1:02d}</p><div><h3>{h}</h3>{''.join(f'<p>{x}</p>' for x in ps)}</div></article>''' for i,(h,ps) in enumerate(P))
    return f'''<div class="mf" id="manifesto" role="dialog" aria-modal="true" aria-label="Il Manifesto Dmood" hidden>
<div class="mf-bar"><span class="mf-bt">Il Manifesto Dmood</span><div class="mf-bx"><a class="mf-dl" href="{PDF}" download="Dmood-Manifesto.pdf">{DL}<span>Scarica PDF</span></a><button type="button" class="mf-x" aria-label="Chiudi il manifesto"></button></div><i class="mf-pg"></i></div>
<div class="mf-sc">
<header class="mf-cv"><p class="mf-ey">AI Business Engineering</p><h1>{words('Il Manifesto')}<br>{words('Dmood','')}</h1><p class="mf-sub">{words('La nostra visione di azienda AI First.',' s')}</p><p class="mf-meta"><span>Dmood S.r.l.</span><span>Dicembre 2026</span></p><span class="mf-scroll" aria-hidden="true"></span></header>
<section class="mf-in"><h2 class="mf-r">{INTRO_H}</h2><div class="mf-r">{''.join(f'<p>{x}</p>' for x in INTRO)}</div></section>
<section class="mf-ps">{pr}</section>
<section class="mf-imp"><p class="mf-ey mf-r">Il nostro impegno</p><h2 class="mf-r">{IMP_H}</h2><div class="mf-r">{''.join(f'<p>{x}</p>' for x in IMP)}</div></section>
<footer class="mf-end mf-r"><p class="mf-sign">AI Business Engineering.</p><a class="btn mf-dl2" href="{PDF}" download="Dmood-Manifesto.pdf">Scarica il manifesto in PDF</a><p class="mf-meta"><span>Dmood S.r.l.</span><span>Dicembre 2026</span></p></footer>
</div></div>'''
CSS=r'''
/* Manifesto (mf-) */
.nv nav .mf-nav{white-space:nowrap}
html body #manifesto-band{padding:clamp(72px,7.5vw,120px) 0!important;background:#0B0C0D!important;border-top:1px solid rgba(238,242,234,.08)}
.mf-bw{display:grid;grid-template-columns:7fr 5fr;gap:clamp(32px,5vw,96px);align-items:end}
.mf-band h2{margin:0}.mf-bs .txt{margin:0 0 28px;max-width:26em}
.mf-ba{display:flex;align-items:center;gap:24px;flex-wrap:wrap}
.mf-dl0{display:inline-flex;align-items:center;gap:8px;color:#A3A6A1;text-decoration:none;font-size:15px;font-weight:500;min-height:44px;transition:color .3s}.mf-dl0:hover{color:#EEF2EA}
.mf-dl0 svg,.mf-dl svg{width:16px;height:16px}
.mf{position:fixed;inset:0;z-index:300;background:#0B0C0D;color:#EEF2EA;clip-path:circle(0 at var(--x,50%) var(--y,50%));transition:clip-path 1s cubic-bezier(.77,0,.18,1);display:flex;flex-direction:column}
.mf[hidden]{display:none}
.mf.on{clip-path:circle(150% at var(--x,50%) var(--y,50%))}
.mf::before{content:"";position:absolute;inset:-20%;pointer-events:none;background:radial-gradient(40% 35% at 85% 95%,rgba(44,74,46,.42),transparent 70%),radial-gradient(35% 30% at 10% 0%,rgba(58,63,66,.25),transparent 70%);opacity:0;transition:opacity 1.4s .5s}
.mf.on::before{opacity:1}
.mf-bar{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;padding:18px clamp(20px,4vw,56px);opacity:0;transform:translateY(-8px);transition:opacity .5s .7s,transform .6s .7s}
.mf.on .mf-bar{opacity:1;transform:none}
.mf-bt{font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:#8A8C88}
.mf-bx{display:flex;align-items:center;gap:10px}
.mf-dl{display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 18px;border-radius:999px;background:#8EFF01;color:#0B0C0D;text-decoration:none;font-size:14px;font-weight:600;transition:transform .3s}.mf-dl:hover{transform:translateY(-1px)}
.mf-x{width:44px;height:44px;border-radius:50%;border:1px solid rgba(238,242,234,.18);background:transparent;color:#EEF2EA;cursor:pointer;position:relative;transition:background .3s,transform .5s cubic-bezier(.2,.7,.2,1)}
.mf-x:hover{background:rgba(238,242,234,.08);transform:rotate(90deg)}
.mf-x::before,.mf-x::after{content:"";position:absolute;left:50%;top:50%;width:14px;height:1.5px;margin:-.75px 0 0 -7px;background:currentColor;transform:rotate(45deg)}.mf-x::after{transform:rotate(-45deg)}
.mf-pg{position:absolute;left:0;bottom:0;height:1px;width:100%;background:#8EFF01;transform-origin:left;transform:scaleX(var(--p,0))}
.mf-sc{position:relative;z-index:1;flex:1;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;padding:0 clamp(20px,4vw,56px)}
.mf-sc>*{max-width:1160px;margin-left:auto;margin-right:auto}
.mf-cv{min-height:calc(100svh - 80px);display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:clamp(40px,6vh,72px);position:relative}
.mf-ey{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#8EFF01;margin:0 0 28px;font-weight:600}
.mf-cv h1{margin:0;font-size:clamp(56px,10vw,168px);line-height:.92;letter-spacing:-.05em;font-weight:600}
.mf-w{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.08em}
.mf-w>span{display:inline-block;transform:translateY(105%);transition:transform 1.1s cubic-bezier(.2,.8,.2,1);transition-delay:calc(.55s + var(--i)*.07s)}
.mf-cv h1 br+.mf-w>span{transition-delay:.75s}
.mf.ld .mf-w>span{transform:none}
.mf-sub{margin:28px 0 0;font-size:clamp(22px,2.4vw,36px);letter-spacing:-.02em;color:#A3A6A1;font-weight:500}
.mf-sub .mf-w>span{transition-delay:calc(1s + var(--i)*.05s)}
.mf-meta{display:flex;gap:28px;margin:clamp(40px,6vh,72px) 0 0;font-size:14px;color:#6F726E;opacity:0;transition:opacity .8s 1.5s}
.mf.ld .mf-meta{opacity:1}
.mf-scroll{position:absolute;right:0;bottom:clamp(40px,6vh,72px);width:1px;height:64px;background:linear-gradient(#8EFF01,transparent);opacity:0;transition:opacity .8s 1.7s;animation:mfs 2.2s ease-in-out infinite}
.mf.ld .mf-scroll{opacity:1}
@keyframes mfs{0%{transform:scaleY(0);transform-origin:top}50%{transform:scaleY(1);transform-origin:top}51%{transform-origin:bottom}100%{transform:scaleY(0);transform-origin:bottom}}
.mf-r{opacity:0;transform:translateY(28px);transition:opacity .9s,transform 1.1s cubic-bezier(.2,.8,.2,1)}
.mf-r.in{opacity:1;transform:none}
.mf-in{display:grid;grid-template-columns:7fr 5fr;gap:clamp(32px,5vw,96px);padding:clamp(96px,14vh,160px) 0;border-top:1px solid rgba(238,242,234,.1)}
.mf-in h2,.mf-imp h2{margin:0;font-size:clamp(32px,3.8vw,58px);line-height:1.04;letter-spacing:-.04em;font-weight:600}
.mf-in p,.mf-p p,.mf-imp p{font-size:clamp(17px,1.25vw,19px);line-height:1.6;color:#A3A6A1;margin:0 0 1em}
.mf-in>div{transition-delay:.12s}
.mf-p{display:grid;grid-template-columns:3fr 9fr;gap:clamp(24px,4vw,64px);padding:clamp(56px,8vh,96px) 0;border-top:1px solid rgba(238,242,234,.1)}
.mf-p p.mf-n{margin:0;font-size:clamp(56px,7vw,112px);line-height:.85;font-weight:600;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:1.2px rgba(238,242,234,.35);position:sticky;top:24px;align-self:start;transition:color .8s,-webkit-text-stroke-color .8s}
.mf-p.in p.mf-n{-webkit-text-stroke-color:#8EFF01}
.mf-p h3{margin:0 0 24px;font-size:clamp(26px,2.6vw,40px);line-height:1.08;letter-spacing:-.03em;font-weight:600;color:#EEF2EA;max-width:20em}
.mf-p div p{max-width:40em}
.mf-imp{padding:clamp(96px,14vh,160px) 0;border-top:1px solid rgba(238,242,234,.1)}
.mf-imp h2{max-width:16em;margin-bottom:40px}.mf-imp>div{max-width:40em;margin-left:auto;margin-right:0}
.mf-end{padding:clamp(72px,10vh,120px) 0 clamp(56px,8vh,96px);border-top:1px solid rgba(238,242,234,.1);display:flex;flex-direction:column;align-items:flex-start;gap:32px}
.mf-sign{margin:0;font-size:clamp(44px,7vw,112px);line-height:.95;letter-spacing:-.05em;font-weight:600}
.mf-end .mf-meta{opacity:1;margin:0}
html.mf-lock,html.mf-lock body{overflow:hidden}
@media(max-width:860px){
.mf-bw,.mf-in,.mf-p{grid-template-columns:1fr}.mf-bw{align-items:start}
.nv nav .mf-nav{display:none}
.mf-bar{padding:12px 16px}.mf-dl span{display:none}.mf-dl{width:44px;padding:0;justify-content:center}
.mf-p{gap:12px}.mf-p p.mf-n{position:static;font-size:56px}
.mf-scroll{display:none}.mf-imp>div{margin-left:0}
}
@media(prefers-reduced-motion:reduce){.mf{transition:none}.mf-w>span,.mf-r{transition:none!important;transform:none!important;opacity:1!important}}
'''
JS=r'''(function(){
var mf=document.getElementById('manifesto');if(!mf)return;var sc=mf.querySelector('.mf-sc'),last=null,io;
function open(e,el){if(e)e.preventDefault();last=el||null;var r=el?el.getBoundingClientRect():{left:innerWidth/2,top:innerHeight/2,width:0,height:0};
 mf.style.setProperty('--x',(r.left+r.width/2)+'px');mf.style.setProperty('--y',(r.top+r.height/2)+'px');
 mf.hidden=false;sc.scrollTop=0;document.documentElement.classList.add('mf-lock');
 requestAnimationFrame(function(){requestAnimationFrame(function(){mf.classList.add('on');setTimeout(function(){mf.classList.add('ld')},50);setTimeout(function(){mf.querySelector('.mf-x').focus({preventScroll:true})},900)})});
 if(!io){io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting)x.target.classList.add('in')})},{root:sc,threshold:.18});mf.querySelectorAll('.mf-r').forEach(function(x){io.observe(x)})}
 if(location.hash!=='#manifesto')history.pushState({mf:1},'','#manifesto')}
function close(){if(mf.hidden)return;if(last){var r=last.getBoundingClientRect();mf.style.setProperty('--x',(r.left+r.width/2)+'px');mf.style.setProperty('--y',(r.top+r.height/2)+'px')}
 mf.classList.remove('on');setTimeout(function(){mf.classList.remove('ld');mf.hidden=true;document.documentElement.classList.remove('mf-lock');last&&last.focus&&last.focus({preventScroll:true})},1000);
 if(location.hash==='#manifesto')history.replaceState(null,'',location.pathname+location.search)}
document.addEventListener('click',function(e){var a=e.target.closest('.mf-open');if(a)open(e,a)});
mf.querySelector('.mf-x').onclick=close;
document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
addEventListener('popstate',function(){if(location.hash!=='#manifesto')close()});
sc.addEventListener('scroll',function(){var m=sc.scrollHeight-sc.clientHeight;mf.style.setProperty('--p',m>0?sc.scrollTop/m:0)},{passive:true});
if(location.hash==='#manifesto')setTimeout(function(){open(null,null)},400);
window.MF={open:function(){open(null,null)},close:close};
/* download: nel viewer di Claude serve la capability downloads; altrove (es. Vercel) resta il link normale */
var DLN=null,BL=null;(async function(){try{DLN=typeof claude!=='undefined'?await claude.use('downloads'):null}catch(e){DLN=null}
 if(DLN)fetch('manifesto/Dmood-Manifesto.pdf').then(function(r){return r.blob()}).then(function(b){BL=b}).catch(function(){})})();
document.addEventListener('click',function(e){var a=e.target.closest('a[download][href$=".pdf"]');if(!a||!DLN)return;e.preventDefault();
 (BL?Promise.resolve(BL):fetch(a.getAttribute('href')).then(function(r){return r.blob()})).then(function(b){BL=b;return DLN.save({filename:'Dmood-Manifesto.pdf',data:b})}).catch(function(){})});
})();
'''
def apply(body):
    import re
    body=body.replace('<a class="btn" href="#">Prenota un assessment</a></nav>',NAV+'<a class="btn" href="#">Prenota un assessment</a></nav>',1)
    i=body.index('<div class="slot" data-s="chiusura"')
    body=body[:i]+BAND+body[i:]
    return body
