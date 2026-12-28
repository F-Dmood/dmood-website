# 10 alternative ordinate della seconda sezione (prove 18-27), stesso copy della 17
H2='L’AI come parte integrante del modello aziendale.'
SIDE='Dmood è una società di ingegneria del software specializzata nell’adozione dell’intelligenza artificiale. Progettiamo tecnologie, competenze e percorsi di adozione per accompagnare le aziende verso il modello AI First.'
ML='Il modello AI First';MS='Un nuovo modo di lavorare, decidere e collaborare.'
MD='L’intelligenza artificiale diventa una capacità diffusa dell’organizzazione, su due ambiti complementari.'
SV=lambda d:f'<span class="ic"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{d}</svg></span>'
IM=SV('<path d="M3 6h9a6 6 0 0 1 6 6 6 6 0 0 1-6 6H3z"/>')
IX=SV('<rect x="3" y="3" width="8" height="8" rx="3"/><rect x="13" y="3" width="8" height="8" rx="4"/><rect x="3" y="13" width="8" height="8" rx="4"/><rect x="13" y="13" width="8" height="8" rx="3"/>')
AMB=[(IM,'Micro-processi','Amplificare le capacità delle persone','Integrare l’AI nei micro-processi, supportando le persone nelle attività quotidiane con strumenti precisi, sicuri e integrati nel contesto aziendale.'),
     (IX,'Macro-processi','Connettere l’organizzazione','Integrare l’AI nei macro-processi, facilitando lo scambio di informazioni, la collaborazione e il coordinamento tra dipartimenti.')]
PI=[SV('<rect x="3" y="3.5" width="11" height="5" rx="2.5"/><rect x="7" y="9.5" width="11" height="5" rx="2.5"/><rect x="10" y="15.5" width="11" height="5" rx="2.5"/>'),
    SV('<circle cx="12" cy="7.5" r="4.5"/><path d="M4 21a8 8 0 0 1 16 0z"/>'),
    SV('<path d="M12 2.5 4 5.5v6c0 4.8 3.4 8.6 8 10 4.6-1.4 8-5.2 8-10v-6z"/>'),
    SV('<rect x="3" y="13" width="5" height="8" rx="2"/><rect x="9.5" y="8" width="5" height="13" rx="2"/><rect x="16" y="3" width="5" height="18" rx="2"/>')]
PR=[('Adoption by Design','L’adozione si progetta, non si impone.'),('Human in the Loop','Le persone mantengono il controllo delle decisioni.'),('Governance by Design','Sicurezza, controllo e tracciabilità fin dalla progettazione.'),('Continuous Evolution','Tecnologie, competenze e processi evolvono insieme.')]
HD=f'<div class="g hd"><p class="lab c-12 rv">Chi siamo</p><h2 class="c-7 rv">{H2}</h2><div class="c-side rv"><p class="txt">{SIDE}</p></div></div>'
def S(k,inner,hd=True):return f'<section class="sec paper cq3 k10 {k}"><div class="w">{HD if hd else ""}{inner}</div></section>'
def amb(i,ic=True,lab=True,n=False):
    c,l,t,d=AMB[i]
    return (c if ic else '')+(f'<p class="lab">{("0"+str(i+1)+" · ") if n else ""}{l}</p>' if lab else '')+f'<h3>{t}</h3><p class="kd">{d}</p>'
def pr(i,ic=False):a,t=PR[i];return (PI[i] if ic else '')+f'<h4>{a}</h4><p>{t}</p>'
def ROW(l,body,cls=''):return f'<div class="kr {cls} rv"><p class="lab">{l}</p><div class="kc">{body}</div></div>'
MH=f'<h3 class="kms">{MS}</h3>'
P4=lambda ic=False,cls='kp kp4':f'<div class="{cls}">'+''.join(f'<div>{pr(i,ic)}</div>' for i in range(4))+'</div>'
A2=lambda cls='kp kp2',**kw:f'<div class="{cls}">'+''.join(f'<div>{amb(i,**kw)}</div>' for i in range(2))+'</div>'
ALTS10=[]
# 18 pannello a filetto (come Il modello operativo)
ALTS10.append((18,'Prova · pannello a filetto',S('k1',ROW(ML,MH)+f'<div class="rv">{A2()}</div>'+ROW('Principi',P4(cls='kq4'),'kpr'))))
# 19 righe come Formazione
rows=''.join(f'<div class="kf rv"><div class="kf-l">{AMB[i][0]}<p class="lab">{AMB[i][1]}</p></div><h3>{AMB[i][2]}</h3><p class="kd">{AMB[i][3]}</p></div>' for i in range(2))
ALTS10.append((19,'Prova · righe come Formazione',S('k2',ROW(ML,MH,'kr0')+f'<div class="kfs">{rows}</div>'+ROW('Principi',P4(cls='kq4'),'kpr'))))
# 20 pannello unico a celle
cells=f'<div class="kg-c s4"><p class="lab">{ML}</p><h3>{MS}</h3><p class="kd">{MD}</p></div>'+''.join(f'<div class="kg-c s4">{amb(i)}</div>' for i in range(2))+''.join(f'<div class="kg-c s3">{pr(i,True)}</div>' for i in range(4))
ALTS10.append((20,'Prova · pannello unico a celle',S('k3',f'<div class="kg rv">{cells}</div>')))
# 21 card bianche e principi a pannello
ALTS10.append((21,'Prova · card bianche e principi',S('k4',ROW(ML,MH)+f'<div class="rv">{A2("kw kp2")}</div><div class="rv">{P4(True,"kp kp4 kpt")}</div>')))
# 22 indice a sinistra
r22=''.join(f'<div class="kl-r">{amb(i)}</div>' for i in range(2))
p22='<div class="k22p">'+''.join(f'<div>{pr(i)}</div>' for i in range(4))+'</div>'
ALTS10.append((22,'Prova · indice a sinistra',S('k5',f'<div class="kl rv"><div class="kl-a"><p class="lab">{ML}</p><h3>{MS}</h3><p class="kd">{MD}</p></div><div class="kl-b">{r22}</div></div><div class="kl rv"><div class="kl-a"><p class="lab">Principi</p></div><div class="kl-b">{p22}</div></div>')))
# 23 due colonne numerate
c23=''.join(f'<div class="kn-c">{amb(i,ic=False,n=True)}</div>' for i in range(2))
ALTS10.append((23,'Prova · due colonne numerate',S('k6',ROW(ML,MH)+f'<div class="kn rv">{c23}</div>'+ROW('Principi',P4(cls='kq4'),'kpr'))))
# 24 ambiti e principi affiancati
a24='<div class="kp ks">'+''.join(f'<div>{amb(i)}</div>' for i in range(2))+'</div>'
p24='<div class="kp kq22">'+''.join(f'<div>{pr(i,True)}</div>' for i in range(4))+'</div>'
ALTS10.append((24,'Prova · ambiti e principi affiancati',S('k7',f'<div class="ka rv"><div><p class="lab ka-l">{ML}</p>{a24}</div><div><p class="lab ka-l">Principi</p>{p24}</div></div>')))
# 25 pannello bianco
w25=f'<div class="kb rv"><div class="kb-h"><p class="lab">{ML}</p><h3>{MS}</h3></div>{A2("kb2")}<div class="kb-p">'+''.join(f'<div>{pr(i)}</div>' for i in range(4))+'</div></div>'
ALTS10.append((25,'Prova · pannello bianco',S('k8',w25)))
# 26 tre colonne con introduzione
t26=f'<div class="kt rv"><div class="kt-i"><p class="lab">{ML}</p><h3>{MS}</h3><p class="kd">{MD}</p></div>'+''.join(f'<div class="kt-c">{amb(i)}</div>' for i in range(2))+'</div>'
ALTS10.append((26,'Prova · tre colonne con introduzione',S('k9',t26+f'<div class="rv">{P4(True,"kq4 kti")}</div>')))
# 27 griglia a etichette (tutto allineato su 5 colonne)
g27=(f'<div class="ke-r ke-1 rv"><p class="lab">Chi siamo</p><h2>{H2}</h2><p class="txt">{SIDE}</p></div>'
     f'<div class="ke-r rv"><p class="lab">{ML}</p><h3 class="kms">{MS}</h3>'+''.join(f'<div>{amb(i,lab=False)}</div>' for i in range(2))+'</div>'
     '<div class="ke-r ke-p rv"><p class="lab">Principi</p>'+''.join(f'<div>{pr(i)}</div>' for i in range(4))+'</div>')
ALTS10.append((27,'Prova · griglia a etichette',S('k10',g27,hd=False)))

CSS10=r"""
"""+''.join(f'html[data-cs="{n}"] .slot[data-s=modello]{{display:none!important}}' for n in range(18,28))+r"""
.k10{--ink:#121314;--mu:#5E605D;--fl:rgba(18,19,20,.14)}
.k10 .ic{flex:none}
html body .k10 h3{margin:0;font-size:clamp(21px,1.75vw,26px);line-height:1.2;font-weight:620;letter-spacing:-.02em;color:var(--ink)}
html body .k10 h4{margin:0 0 6px;font-size:16px;line-height:1.3;font-weight:620;color:var(--ink)}
.k10 .kd{margin:10px 0 0;font-size:16px;line-height:1.55;color:var(--mu);max-width:32em}
.k10 h4+p{margin:0;font-size:15px;line-height:1.5;color:var(--mu)}
.k10 .lab{margin:0}
.k10 .ic+.lab,.k10 .ic+h3,.k10 .ic+h4{margin-top:24px}
.k10 .lab+h3{margin-top:10px}
/* riga con etichetta a sinistra (3/9) */
.k10 .kr{display:grid;grid-template-columns:3fr 9fr;column-gap:clamp(24px,4vw,64px);align-items:baseline;margin-top:clamp(56px,6vw,88px);padding-top:24px;border-top:1px solid var(--fl)}
.k10 .kr.kpr{margin-top:clamp(40px,4vw,56px)}
html body .k10 .kms{font-size:clamp(22px,1.9vw,28px)}
/* pannello a filetto con celle divise */
.k10 .kp{display:grid;border:1px solid var(--fl);border-radius:24px;overflow:hidden;margin-top:28px}
.k10 .kp>div{padding:clamp(28px,2.6vw,40px)}
.k10 .kp2{grid-template-columns:1fr 1fr}.k10 .kp2>div+div{border-left:1px solid var(--fl)}
.k10 .kp4{grid-template-columns:repeat(4,1fr)}.k10 .kp4>div+div{border-left:1px solid var(--fl)}
.k10 .kq4{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(16px,2vw,32px)}
/* 19 righe */
.k2 .kpr{border-top:0;padding-top:0}
.k2 .kr0{border-top:0;padding-top:0}
.k2 .kfs{margin-top:28px;border-top:1px solid var(--ink)}
.k2 .kf{display:grid;grid-template-columns:3fr 4fr 5fr;column-gap:clamp(24px,3vw,48px);padding:32px 0;border-bottom:1px solid var(--fl);align-items:start}
.k2 .kf-l{display:flex;align-items:center;gap:14px}.k2 .kf-l .lab{margin:0!important}
.k2 .kf h3{margin:0}.k2 .kf .kd{margin:0}
/* 20 celle */
.k3 .kg{display:grid;grid-template-columns:repeat(12,1fr);margin-top:clamp(48px,5vw,72px);border:1px solid var(--fl);border-radius:24px;overflow:hidden}
.k3 .kg-c{padding:clamp(28px,2.6vw,40px);border-right:1px solid var(--fl)}
.k3 .s4{grid-column:span 4}.k3 .s3{grid-column:span 3;border-top:1px solid var(--fl)}
.k3 .kg-c:nth-child(3),.k3 .kg-c:nth-child(7){border-right:0}
.k3 .kg-c:first-child{background:rgba(18,19,20,.035)}
/* 21 card bianche */
.k4 .kw{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:28px}
.k4 .kw>div{background:#fff;border-radius:24px;padding:clamp(28px,3vw,40px)}
.k4 .kpt{margin-top:16px}.k4 .kpt>div{padding:28px}
.k4 .kpt .ic+h4{margin-top:18px}
/* 22 indice a sinistra */
.k5 .kl{display:grid;grid-template-columns:4fr 8fr;column-gap:clamp(32px,5vw,80px);margin-top:clamp(56px,6vw,88px);padding-top:28px;border-top:1px solid var(--fl)}
.k5 .kl+.kl{margin-top:40px}
.k5 .kl-r{display:grid;grid-template-columns:auto 1fr;column-gap:24px;padding-bottom:28px}
.k5 .kl-r+.kl-r{padding-top:28px;border-top:1px solid var(--fl);padding-bottom:0}
.k5 .kl-r .ic{grid-row:1/4}.k5 .kl-r .lab{margin-top:0!important}
.k5 .k22p{display:grid;grid-template-columns:1fr 1fr;gap:28px 40px}
/* 23 numerate */
.k6 .kn{display:grid;grid-template-columns:1fr 1fr;column-gap:clamp(32px,5vw,80px);margin-top:36px}
.k6 .kn-c{border-top:2px solid var(--ink);padding-top:22px}
html body .k6 .kn-c h3{font-size:clamp(26px,2.4vw,36px);letter-spacing:-.03em;margin-top:16px}
/* 24 affiancati */
.k7 .ka{display:grid;grid-template-columns:7fr 5fr;gap:16px;margin-top:clamp(56px,6vw,88px)}
.k7 .ka-l{margin-bottom:14px!important}
.k7 .ks{margin-top:0}.k7 .ks>div{display:grid;grid-template-columns:auto 1fr;column-gap:24px}.k7 .ks>div+div{border-top:1px solid var(--fl)}
.k7 .ks .ic{grid-row:1/4}.k7 .ks .lab{margin-top:0!important}
.k7 .kq22{margin-top:0;grid-template-columns:1fr 1fr}.k7 .kq22>div{padding:24px}
.k7 .kq22>div:nth-child(even){border-left:1px solid var(--fl)}.k7 .kq22>div:nth-child(n+3){border-top:1px solid var(--fl)}
.k7 .kq22 .ic+h4{margin-top:16px}
/* 25 pannello bianco */
.k8 .kb{margin-top:clamp(48px,5vw,72px);background:#fff;border-radius:28px;padding:clamp(32px,3.4vw,56px)}
.k8 .kb-h{display:grid;grid-template-columns:3fr 9fr;column-gap:clamp(24px,4vw,64px);align-items:baseline}
.k8 .kb-h h3{margin:0!important}
.k8 .kb2{display:grid;grid-template-columns:1fr 1fr;column-gap:clamp(32px,4vw,64px);margin-top:32px;padding-top:32px;border-top:1px solid var(--fl)}
.k8 .kb-p{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:32px;padding-top:28px;border-top:1px solid var(--fl)}
/* 26 tre colonne */
.k9 .kt{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;margin-top:clamp(56px,6vw,88px);align-items:stretch}
.k9 .kt-i{padding:8px 24px 0 0}
.k9 .kt-c{border:1px solid var(--fl);border-radius:24px;padding:clamp(28px,2.6vw,36px)}
.k9 .kti{margin-top:clamp(40px,4vw,56px);padding-top:28px;border-top:1px solid var(--fl)}
.k9 .kti .ic+h4{margin-top:16px}
/* 27 griglia a etichette */
.k10.k10 .ke-r{display:grid;grid-template-columns:repeat(5,1fr);column-gap:clamp(20px,2.4vw,40px);padding:32px 0;border-top:1px solid var(--fl);align-items:start}
.k10.k10 .ke-1{border-top:0;padding-top:0;padding-bottom:clamp(48px,5vw,72px);align-items:end}
.k10 .ke-1 h2{grid-column:2/4;margin:0!important}
.k10 .ke-1 .txt{grid-column:4/6;margin:0}
.k10 .ke-r>.lab{align-self:start;padding-top:6px}
.k10 .ke-r .kms{grid-column:span 2}
"""+r"""
@media(max-width:860px){
.k10 .kr,.k5 .kl,.k8 .kb-h{grid-template-columns:1fr;row-gap:12px}
.k10 .kp2,.k10 .kp4,.k4 .kw,.k6 .kn,.k7 .ka,.k8 .kb2,.k9 .kt{grid-template-columns:1fr;row-gap:16px}
.k10 .kp2>div+div,.k10 .kp4>div+div{border-left:0;border-top:1px solid var(--fl)}
.k10 .kq4,.k8 .kb-p,.k5 .k22p{grid-template-columns:1fr 1fr;row-gap:24px}
.k2 .kf{grid-template-columns:1fr;row-gap:12px}
.k3 .kg{grid-template-columns:1fr 1fr}.k3 .s4{grid-column:1/-1;border-right:0;border-top:1px solid var(--fl)}.k3 .s4:first-child{border-top:0}.k3 .s3{grid-column:span 1}.k3 .s3:nth-child(odd){border-right:0}
.k7 .kq22>div{padding:20px}
.k9 .kt-i{padding:0}
.k10.k10 .ke-r{grid-template-columns:1fr 1fr;row-gap:20px}
.k10.k10 .ke-r:not(.ke-p)>div{grid-column:1/-1}
.k10 .ke-r>.lab,.k10 .ke-1 h2,.k10 .ke-1 .txt,.k10 .ke-r .kms{grid-column:1/-1}
}
"""

# 28 tre blocchi collegati (Fabio 24/12 09:27): intestazione impilata, griglia comune
def BH(lab,t,d):return f'<div class="t3-h rv"><p class="lab">{lab}</p><h2>{t}</h2><p class="t3-d">{d}</p></div>'
b1=BH('Chi siamo','Ingegneria del software al servizio dei processi aziendali.','Dmood è una società di ingegneria del software specializzata nell’adozione dell’intelligenza artificiale. Progettiamo tecnologie, competenze e percorsi di adozione per accompagnare le aziende verso il modello AI First.')
AMB2=[(IM,'Nei micro-processi','Le persone lavorano meglio e producono di più.','Potenziamo le capacità delle persone con strumenti precisi, sicuri e integrati nel contesto aziendale, migliorando la produttività e la qualità del lavoro.'),(IX,'Nei macro-processi','L’organizzazione opera in modo più efficiente.','Connettiamo i dipartimenti, facilitando lo scambio di informazioni e il coordinamento dei processi, riducendo le inefficienze operative.')]
b2=BH('Cos’è il modello AI First?','Un nuovo modo di lavorare e collaborare.','Un modello aziendale in cui l’intelligenza artificiale diventa parte integrante dell’operatività delle persone e del funzionamento dell’organizzazione.')+'<div class="t3-g t3-2 rv">'+''.join(f'<div>{AMB2[i][0]}<p class="lab">{AMB2[i][1]}</p><h3>{AMB2[i][2]}</h3><p class="kd">{AMB2[i][3]}</p></div>' for i in range(2))+'</div>'
b3=BH('Come operiamo','Progettiamo l’adozione, non solo la tecnologia.','Rendere un’organizzazione AI First significa progettare l’adozione intorno alle persone, garantire il controllo della tecnologia e creare le condizioni per un’evoluzione continua.')+'<div class="t3-g t3-4 rv">'+''.join(f'<div>{PI[i]}<h3>{a}</h3><p class="kd">{t}</p></div>' for i,(a,t) in enumerate(PR))+'</div>'
ALTS10.append((28,'Prova · tre blocchi collegati',f'<section class="sec paper cq3 k10 t3"><div class="w"><div class="t3-b">{b1}</div><div class="t3-b">{b2}</div><div class="t3-b">{b3}</div></div></section>'))
CSS10+=r"""
html[data-cs="28"] .slot[data-s=modello]{display:none!important}
html body main section.sec.t3{display:block!important}html body main section.t3>.w{display:block!important}.t3 .t3-b{grid-column:1/-1;width:100%}
.t3 .t3-b+.t3-b{margin-top:clamp(64px,6vw,96px);padding-top:clamp(56px,5vw,80px);border-top:1px solid var(--fl)}
html body .t3 .t3-h{max-width:820px}
html body .t3 .t3-h .lab{margin:0 0 24px!important}
html body main .t3 .t3-h h2{margin:0!important;font-size:clamp(34px,3.4vw,50px)!important;line-height:1.08!important;font-weight:640!important;letter-spacing:-.035em!important;color:var(--ink)!important;max-width:none}
html body .t3 .t3-d{margin:20px 0 0;font-size:18px;line-height:1.55;color:#4A4C49;max-width:40em}
.t3 .t3-g{display:grid;margin-top:clamp(40px,4vw,56px);border:1px solid var(--fl);border-radius:24px;overflow:hidden}
.t3 .t3-g>div{padding:clamp(28px,2.6vw,40px)}
.t3 .t3-2{grid-template-columns:1fr 1fr}.t3 .t3-4{grid-template-columns:repeat(4,1fr)}
.t3 .t3-g>div+div{border-left:1px solid var(--fl)}
.t3 .t3-g .ic+.lab,.t3 .t3-g .ic+h3{margin-top:28px!important}
html body .t3 .t3-g .lab+h3{margin-top:12px}
html body .t3 .t3-4 h3{font-size:19px;letter-spacing:-.01em}
.t3 .t3-4 .kd{font-size:15px;margin-top:8px}
@media(max-width:860px){.t3 .t3-2,.t3 .t3-4{grid-template-columns:1fr}.t3 .t3-g>div+div{border-left:0;border-top:1px solid var(--fl)}html body .t3 .t3-h .lab{margin-bottom:18px!important}.t3 .t3-d{font-size:17px}}
@media(min-width:861px) and (max-width:1100px){.t3 .t3-4{grid-template-columns:1fr 1fr}.t3 .t3-4>div:nth-child(3){border-left:0}.t3 .t3-4>div:nth-child(n+3){border-top:1px solid var(--fl)}}
"""

# 29 hero a tutto schermo con descrizione, sezione = modello + come operiamo
# 30 hero attuale + testo grande che si accende con lo scroll, poi modello + come operiamo
HDS0='Dmood è una società di ingegneria del software specializzata nell’adozione dell’intelligenza artificiale. Integriamo l’AI nei processi e nel lavoro delle persone, con tecnologie proprietarie e percorsi di adozione strutturati.'
HDS='<b>Siamo una software house specializzata in AI Business Engineering.</b> Uniamo ingegneria del software, progettazione dei processi e formazione per rendere l’intelligenza artificiale parte integrante del modo di lavorare.'
ST='Dmood è una società di ingegneria del software. Integriamo l’intelligenza artificiale nei processi aziendali e nel lavoro delle persone, con tecnologie proprietarie e percorsi di adozione strutturati.'
JS29=r"""<script>(function(){if(window.__hds)return;window.__hds=1;function go(){var h=document.querySelector('.slot[data-s=hero] .alt h1');if(!h){return setTimeout(go,200)}[].forEach.call(document.querySelectorAll('.slot[data-s=hero] .alt h1'),function(x){if(x.nextElementSibling&&x.nextElementSibling.classList.contains('hv-ds'))return;var sec=x.closest('section');if(sec.querySelector('.hv-dsw'))return;var p=document.createElement('div');p.className='w hv-dsw';p.innerHTML='<p class="hv-ds">'+"""+__import__('json').dumps(HDS,ensure_ascii=False)+r"""+'</p>';sec.appendChild(p)})}
var ws=[];function lit(){if(!ws.length)ws=[].slice.call(document.querySelectorAll('.st30 .stw'));var vh=innerHeight;ws.forEach(function(w){var r=w.getBoundingClientRect();w.classList.toggle('on',r.top<vh*0.62)})}
addEventListener('scroll',lit,{passive:true});addEventListener('resize',lit);
if(document.readyState!='loading')go();else document.addEventListener('DOMContentLoaded',go);setTimeout(lit,300)})();</script>"""
SEC23=lambda cls:f'<section class="sec paper cq3 k10 t3 {cls}"><div class="w"><div class="t3-b">{b2}</div><div class="t3-b">{b3}</div></div></section>'
words=' '.join(f'<span class="stw">{w}</span>' for w in ST.split())
ALTS10.append((29,'Prova · hero a tutto schermo con descrizione',SEC23('t29')+JS29))
ALTS10.append((30,'Prova · testo grande dopo la hero',f'<section class="sec paper st30"><div class="w"><p class="lab">Chi siamo</p><p class="st-t">{words}</p></div></section>'+SEC23('t30')+JS29))
CSS10+=r"""
html[data-cs="29"] .slot[data-s=modello],html[data-cs="30"] .slot[data-s=modello]{display:none!important}
.hv-ds{display:none}
.hv-dsw{display:none}
html[data-cs="29"] .slot[data-s=hero] .hv-dsw{display:block;position:relative;z-index:2;width:100%}
html[data-cs="29"] .slot[data-s=hero] .hv-ds{display:block;margin:0;padding:28px 0 clamp(36px,4vw,56px);border-top:1px solid rgba(238,240,236,.16);max-width:none;font-size:clamp(17px,1.3vw,19px);line-height:1.55;color:rgba(238,240,236,.62)}
html[data-cs="29"] .slot[data-s=hero] .hv-ds b{display:block;font-weight:500;color:#EEF0EC;margin-bottom:6px}
@media(min-width:861px){html[data-cs="29"] .slot[data-s=hero] .hv-ds{padding-right:38%}}
html[data-cs="29"] .slot[data-s=hero] section.hero{min-height:100vh;min-height:100svh;display:flex!important;flex-direction:column}
html[data-cs="29"] .slot[data-s=hero] .hero-in{flex:1;align-content:center;padding-bottom:clamp(48px,5vw,72px)!important}
/* 30: testo grande che si accende */
html body main section.st30{display:block!important;padding-bottom:calc(var(--sec) * .5)!important}
.st30 .lab{margin:0 0 28px!important}
.st30 .st-t{margin:0;max-width:1180px;font-size:clamp(34px,4.2vw,62px);line-height:1.12;font-weight:620;letter-spacing:-.035em}
.st30 .stw{color:#C9CAC6;transition:color .5s ease}
.st30 .stw.on{color:#121314}
html body main section.t30{padding-top:calc(var(--sec) * .6)!important}
@media(max-width:860px){.st30 .st-t{font-size:34px;line-height:1.15}}
"""
