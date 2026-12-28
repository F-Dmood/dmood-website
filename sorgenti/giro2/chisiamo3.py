# Prove della seconda sezione (Fabio 2026-12-24 08:17): chi siamo senza ripetere «AI First», accanto «Il modello AI First» in piccolo,
# sotto come integriamo l'AI (micro/macro) con un titolo più parlante e i principi.
# Fonti: definizione AI First = testo di Fabio (company profile, slide 02); principi = Manifesto e company profile («La nostra visione»).
DEF_AF='Diventare un’azienda AI First significa considerare sistematicamente il contributo dell’intelligenza artificiale nelle scelte strategiche e operative, mantenendo al centro le persone, le competenze e le responsabilità.'
CHI='Dmood è una Software House specializzata in AI Business Engineering. Miglioriamo i processi aziendali integrando l’intelligenza artificiale solo dove serve, con competenze di ingegneria del software, design dei processi e governance dell’AI.'
PR=[('Adoption by design','L’adozione non si impone. Si progetta.'),
    ('Human in the loop','Le persone decidono quali attività affidare all’AI, ne verificano i risultati e mantengono la responsabilità delle decisioni.'),
    ('Conoscenza al centro','L’AI aziendale è un problema di conoscenza prima ancora che di tecnologia.'),
    ('Indipendenza dai modelli','L’intelligenza di un’azienda non può dipendere da un modello AI.')]
COME='Integriamo l’AI su due livelli: il lavoro delle persone e i processi tra i dipartimenti.'
T=['Progettiamo e integriamo l’intelligenza artificiale nei processi delle aziende.',
   'Ingegneri del software al servizio dei processi aziendali.',
   'Uniamo ingegneria del software, processi e governance dell’AI.']
LAB='<p class="lab c-12 rv">Chi siamo</p>'
AF=f'<div class="c3-af rv"><p class="lab">Il modello AI First</p><p>{DEF_AF}</p></div>'
def sec(cls,inner):return f'<section class="sec paper chs cs2 cs-lt cs-mg cq3 {cls}"><div class="w">{inner}</div></section>'
ALTS=[(12,'Prova · chi siamo e definizione affiancati',sec('c3a',f'<div class="c3-g">{LAB}<div class="c3-l"><h2 class="rv">{T[0]}</h2><p class="txt rv">{CHI}</p></div>{AF}</div>')),
      (13,'Prova · titolo corto e definizione a lato',sec('c3b',f'<div class="c3-g">{LAB}<div class="c3-l"><h2 class="rv">{T[1]}</h2><p class="txt rv">{CHI}</p></div>{AF}</div>')),
      (14,'Prova · competenze nel titolo',sec('c3c',f'<div class="c3-g">{LAB}<div class="c3-l"><h2 class="rv">{T[2]}</h2><p class="txt rv">{CHI}</p></div>{AF}</div>'))]
SUB=f'<div class="c3-sub"><p class="lab">Come operiamo</p><h3>{COME}</h3></div>'
PRI='<div class="c3-pr"><p class="lab">I nostri principi</p><div class="c3-prg">'+''.join(f'<div><b>0{i+1}</b><h4>{n}</h4><p>{t}</p></div>' for i,(n,t) in enumerate(PR))+'</div></div>'
CSS=r'''
html.dms body main section.sec.chs.cq3.cq3.cq3.cq3{background:#F4F4F2!important;padding-bottom:0!important}
.c3-g{display:grid;grid-template-columns:7fr 5fr;column-gap:clamp(40px,6vw,120px);align-items:end}
.c3-g>.lab{grid-column:1/-1}
.c3-l h2{margin:0 0 24px!important;font-size:clamp(34px,3.6vw,56px)!important;line-height:1.08!important;font-weight:640!important;letter-spacing:-.035em!important;color:#121314!important}
.c3-l .txt{margin:0;max-width:36em;font-size:19px;line-height:1.55;color:#4A4C49}
.c3-af{border-top:1px solid #121314;padding-top:18px}
.c3-af .lab{margin:0 0 12px!important}
.c3-af p:last-child{margin:0;font-size:16px;line-height:1.55;color:#4A4C49}
.c3b .c3-l h2{font-size:clamp(38px,4.4vw,66px)!important}
.c3c .c3-g{align-items:start}.c3c .c3-af{margin-top:10px}
/* blocchi in modello: sottotitolo e principi (solo con le prove 12-14) */
.slot[data-s=modello] .c3-sub,.slot[data-s=modello] .c3-pr{display:none}
html:is([data-cs="12"],[data-cs="13"],[data-cs="14"]) .slot[data-s=modello] .c3-sub{display:block}
html:is([data-cs="12"],[data-cs="13"],[data-cs="14"]) .slot[data-s=modello] .c3-pr{display:block}
html.dms:is([data-cs="12"],[data-cs="13"],[data-cs="14"]) body main .slot[data-s=modello] .alt section.sec.sec.sec.sec{padding-top:clamp(56px,6vw,96px)!important}
html.dms:is([data-cs="12"],[data-cs="13"],[data-cs="14"]) body main .slot[data-s=modello] section.sec .g.hd{display:none!important}
.c3-sub{border-top:1px solid rgba(18,19,20,.16);padding-top:28px;margin-bottom:28px}
.c3-sub .lab{margin:0 0 10px!important}
.c3-sub h3{margin:0;font-size:clamp(22px,1.9vw,28px);line-height:1.3;font-weight:600;letter-spacing:-.02em;color:#121314;max-width:30em}
.c3-pr{margin-top:clamp(56px,6vw,96px)}
.c3-pr>.lab{margin:0 0 20px!important}
.c3-prg{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid #121314}
.c3-prg>div{padding:22px 24px 0 0}
.c3-prg>div+div{padding-left:24px;border-left:1px solid rgba(18,19,20,.16)}
.c3-prg b{font-size:13px;font-weight:500;color:#8A8C88}
.c3-prg h4{margin:10px 0 10px;font-size:19px;font-weight:600;letter-spacing:-.01em;color:#121314}
.c3-prg p{margin:0;font-size:15px;line-height:1.5;color:#5E605D}
html[data-cs="13"] .c3-prg{grid-template-columns:1fr}
html[data-cs="13"] .c3-prg>div{display:grid;grid-template-columns:60px 3fr 6fr;gap:24px;align-items:baseline;padding:20px 0;border-left:0!important;border-bottom:1px solid rgba(18,19,20,.14)}
html[data-cs="13"] .c3-prg h4,html[data-cs="13"] .c3-prg p{margin:0}
html[data-cs="14"] .c3-prg{grid-template-columns:1fr 1fr;border-top:0;gap:16px}
html[data-cs="14"] .c3-prg>div{background:#fff;border-radius:20px;padding:28px!important;border:0!important}
@media(max-width:860px){.c3-g{grid-template-columns:1fr}.c3-af{margin-top:32px}.c3-prg,html[data-cs="14"] .c3-prg{grid-template-columns:1fr}.c3-prg>div+div{padding-left:0;border-left:0;border-top:1px solid rgba(18,19,20,.14);margin-top:20px}
 html[data-cs="13"] .c3-prg>div{grid-template-columns:40px 1fr;}html[data-cs="13"] .c3-prg p{grid-column:2}}
'''

# 15 (Fabio 08:21 testi suoi; 08:25: stesso design delle prove 12-14, cambia solo il copy)
CHI15='<p class="txt rv">Dmood è una società di ingegneria del software specializzata nell’adozione dell’intelligenza artificiale nelle organizzazioni. Progettiamo tecnologie, competenze e percorsi di adozione per accompagnare le aziende verso il modello AI First.</p>'
ALTS.append((15,'Prova · narrativa di Fabio',sec('c3a c3f',f'<div class="c3-g">{LAB}<div class="c3-l"><h2 class="rv">L’AI come parte integrante del modello aziendale.</h2>{CHI15}</div></div>')))
SUB+='<div class="c3-sub c3-15"><p class="lab">Il modello AI First</p><h3>Un nuovo modo di lavorare, decidere e collaborare.</h3><p class="c3-st">Un modello in cui l’intelligenza artificiale diventa una capacità diffusa dell’organizzazione, integrata nell’operatività delle persone e nei processi aziendali.</p></div>'
PR15=[('Adoption by Design','L’adozione si progetta, non si impone.'),('Human in the Loop','Le persone mantengono il controllo delle decisioni.'),('Governance by Design','Sicurezza, controllo e tracciabilità fin dalla progettazione.'),('Continuous Evolution','Tecnologie, competenze e processi evolvono insieme.')]
PRI+='<div class="c3-pr c3-15"><p class="lab">I principi del modello</p><div class="c3-prg">'+''.join(f'<div><b>0{i+1}</b><h4>{n}</h4><p>{t}</p></div>' for i,(n,t) in enumerate(PR15))+'</div></div>'
BLK15=[('Amplificare le capacità delle persone','Integrare l’AI nei micro-processi, supportando le persone nelle attività quotidiane con strumenti precisi, sicuri e integrati nel contesto aziendale.'),
       ('Connettere l’organizzazione','Integrare l’AI nei macro-processi, facilitando lo scambio di informazioni, la collaborazione e il coordinamento tra dipartimenti.')]
JS15=r"""(function(){var B="""+__import__('json').dumps(BLK15,ensure_ascii=False)+r""";var hs=[].slice.call(document.querySelectorAll('.slot[data-s=modello] .mq-h'));hs.forEach(function(h){var t=h.querySelector('h3'),x=h.querySelector('.pq-x');h._o=[t?t.innerHTML:'',x?x.innerHTML:'']});
function u(){var on=document.documentElement.dataset.cs==='15';hs.forEach(function(h,i){var t=h.querySelector('h3'),x=h.querySelector('.pq-x'),v=on&&B[i]?B[i]:h._o;if(t)t.innerHTML=v[0];if(x)x.innerHTML=v[1];h.classList.toggle('c3-nol',on)})}
new MutationObserver(u).observe(document.documentElement,{attributes:true,attributeFilter:['data-cs']});u()})();"""
CSS+=r"""
html:is([data-cs="12"],[data-cs="13"],[data-cs="14"],[data-cs="15"]) .slot[data-s=modello] .c3-sub,html:is([data-cs="12"],[data-cs="13"],[data-cs="14"],[data-cs="15"]) .slot[data-s=modello] .c3-pr{display:block}
html[data-cs="15"] .slot[data-s=modello] .c3-sub:not(.c3-15),html[data-cs="15"] .slot[data-s=modello] .c3-pr:not(.c3-15),html:not([data-cs="15"]) .slot[data-s=modello] .c3-15{display:none!important}
html.dms[data-cs="15"] body main .slot[data-s=modello] .alt section.sec.sec.sec.sec{padding-top:clamp(56px,6vw,96px)!important}
html.dms[data-cs="15"] body main .slot[data-s=modello] section.sec .g.hd{display:none!important}
.c3-st{margin:14px 0 0;font-size:17px;line-height:1.55;color:#4A4C49;max-width:44em}
.c3f .c3-g{grid-template-columns:8fr 4fr}
"""

# 16 (Fabio 08:27): stessa grafica, lettura guidata. Tre righe con etichetta numerata a sinistra (01 Chi siamo, 02 Il modello AI First, 03 Come lo adottiamo),
# contenuto a destra; le card del modello dentro la riga 02; principi compatti nella 03, che fa da ponte verso Dmood Intelligence. Testi di Fabio (08:21), asciugati.
def alt16(cards):
    r=lambda n,name,body,cls='':f'<div class="c6-r {cls} rv"><p class="c6-l"><b>{n}</b>{name}</p><div class="c6-c">{body}</div></div>'
    pr=''.join(f'<li><b>{a}</b>{t}</li>' for a,t in PR15[1:])
    return ('<section class="sec paper chs cs2 cs-lt cq3 c6"><div class="w">'
      +r('01','Chi siamo','<h2>L’AI come parte integrante del modello aziendale.</h2><p class="c6-t">Dmood è una società di ingegneria del software specializzata nell’adozione dell’intelligenza artificiale nelle organizzazioni.</p>','c6-1')
      +r('02','Il modello AI First','<h3>Un nuovo modo di lavorare, decidere e collaborare.</h3><p class="c6-t">L’intelligenza artificiale diventa una capacità diffusa dell’organizzazione, integrata nell’operatività delle persone e nei processi aziendali.</p>'+cards)
      +r('03','Come lo adottiamo','<h3>L’adozione si progetta, non si impone.</h3><p class="c6-t">Progettiamo tecnologie, competenze e percorsi di adozione per accompagnare le aziende verso il modello AI First.</p><ul class="c6-p">'+pr+'</ul>')
      +'</div></section>')
CSS+=r"""
html[data-cs="16"] .slot[data-s=modello]{display:none!important}
html.dms body main section.sec.chs.c6.c6.c6.c6{padding-bottom:calc(var(--sec) * 1)!important}
.c6-r{display:grid;grid-template-columns:3fr 9fr;gap:clamp(24px,4vw,64px);padding:clamp(36px,4vw,56px) 0;border-top:1px solid rgba(18,19,20,.16)}
.c6-r.c6-1{border-top:0;padding-top:0}
.c6-l{margin:6px 0 0;display:flex;gap:14px;align-items:baseline;font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#121314}
.c6-l b{font-weight:500;color:#8A8C88;letter-spacing:0}
html body .c6 .c6-c h2{margin:0 0 18px!important;font-size:clamp(36px,4vw,60px)!important;line-height:1.05!important;font-weight:640!important;letter-spacing:-.04em!important;color:#121314!important;max-width:15em}
html body .c6 .c6-c h3{margin:0 0 12px;font-size:clamp(24px,2.1vw,32px);line-height:1.15;font-weight:620;letter-spacing:-.025em;color:#121314}
.c6-t{margin:0;max-width:38em;font-size:18px;line-height:1.55;color:#4A4C49}
.c6 .mq-p{margin-top:32px}
.c6-p{list-style:none;margin:28px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-top:1px solid rgba(18,19,20,.16)}
.c6-p li{padding:16px 20px 0 0;font-size:15px;line-height:1.45;color:#5E605D}
.c6-p li+li{padding-left:20px;border-left:1px solid rgba(18,19,20,.12)}
.c6-p b{display:block;margin-bottom:4px;font-size:15px;font-weight:620;color:#121314}
html body main .c6 .mq-h .pq-x,html body main .c6 .mq-h .txt,html body main .c6 .mq-h .mq-al,html body main .c6 .mq-h .mq-l,html body main .c6 .mq-f{display:none!important}
html body main .c6 .mq-h{cursor:pointer;position:relative}
html body main .c6 .mq-h h3{padding-right:52px;margin-bottom:0;font-size:22px}html body main .c6 .mq-h .sy-pl{display:grid!important;opacity:1!important}
@media(max-width:860px){.c6-r{grid-template-columns:1fr;gap:16px}.c6-p{grid-template-columns:1fr}.c6-p li+li{padding-left:0;border-left:0;border-top:1px solid rgba(18,19,20,.12);margin-top:12px}}
"""

# 17 (Fabio 09:01 «troppo lunga»; skill progressive-information-design): una schermata. Titolo + descrizione visibili, card con descrizione visibile, principi in una riga.
def alt17(cards):
    pr=''.join(f'<div><h4>{a}</h4><p>{t}</p></div>' for a,t in PR15)
    return ('<section class="sec paper chs cs2 cs-lt cq3 c7"><div class="w">'
      '<div class="c7-hd"><p class="lab rv">Chi siamo</p><h2 class="rv">L’AI come parte integrante del modello aziendale.</h2>'
      '<p class="c7-in rv">Dmood è una società di ingegneria del software specializzata nell’adozione dell’intelligenza artificiale. Progettiamo tecnologie, competenze e percorsi di adozione per accompagnare le aziende verso il modello AI First.</p></div>'
      '<div class="c7-row rv"><p class="lab">Il modello AI First</p><h3>Un nuovo modo di lavorare, decidere e collaborare.</h3></div>'
      +cards+'<div class="c7-row c7-pr rv"><p class="lab">Principi</p><div class="c7-pg">'+pr+'</div></div></div></section>')
CSS+=r"""
html[data-cs="17"] .slot[data-s=modello]{display:none!important}
html.dms body main section.sec.chs.c7.c7.c7.c7{padding:calc(var(--sec) * 1) 0!important}
.c7-hd{display:grid;grid-template-columns:7fr 5fr;column-gap:clamp(40px,6vw,96px);align-items:end}
.c7-hd>.lab{grid-column:1/-1;margin:0 0 20px!important}
html body .c7 .c7-hd h2{margin:0!important;font-size:clamp(34px,3.5vw,52px)!important;line-height:1.08!important;font-weight:640!important;letter-spacing:-.035em!important;color:#121314!important}
.c7-in{margin:0;font-size:18px;line-height:1.55;color:#3E403D}
.c7-row{display:grid;grid-template-columns:3fr 9fr;column-gap:clamp(24px,4vw,64px);align-items:baseline;margin-top:clamp(64px,7vw,104px);padding-top:24px;border-top:1px solid rgba(18,19,20,.14)}
.c7-row .lab{margin:0!important}
html body .c7 .c7-row h3{margin:0;font-size:clamp(22px,1.9vw,28px);line-height:1.2;font-weight:620;letter-spacing:-.02em;color:#121314}
html body main .c7 .mq-p.mq-p{margin-top:28px;background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;border-radius:0!important}
html body main .c7 .mq-p.mq-p *{border-left:0!important;border-right:0!important}html.dms body main section.sec.c7 .mq-p.mq-p.mq-p{box-shadow:none!important}
html body main .c7 .mq-hs{display:grid!important;grid-template-columns:1fr 1fr;gap:16px}
html body main .c7 .mq-h.mq-h{background:#fff!important;border:0!important;border-radius:24px!important;padding:clamp(28px,3vw,40px)!important;box-shadow:none!important;cursor:default}
html body main .c7 .mq-h>.lab,html body main .c7 .mq-h .mq-al,html body main .c7 .mq-h .mq-l,html body main .c7 .mq-f,html body main .c7 .mq-h .sy-pl{display:none!important}
html body main .c7 .mq-h h3{margin:22px 0 0!important;font-size:clamp(21px,1.7vw,25px)!important;line-height:1.2;color:#121314}
html body main .c7 .mq-h .txt{display:block!important;margin:10px 0 0!important;font-size:16px!important;line-height:1.55!important;color:#5E605D!important;max-width:30em}
.c7-pr{margin-top:clamp(48px,5vw,72px)}
.c7-pg{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(16px,2vw,32px)}
html body .c7-pg h4{margin:0 0 6px;font-size:16px;font-weight:620;color:#121314}
.c7-pg p{margin:0;font-size:15px;line-height:1.5;color:#5E605D}
@media(max-width:860px){.c7-hd,.c7-row{grid-template-columns:1fr;row-gap:12px}.c7-in{margin-top:16px;font-size:17px}html body main .c7 .mq-hs{grid-template-columns:1fr}.c7-pg{grid-template-columns:1fr 1fr;row-gap:20px}}
"""
