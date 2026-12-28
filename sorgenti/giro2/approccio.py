# titolo Perché precedente (fino al 28/12 18:06): «Per ampliare le capacità dell’organizzazione mantenendo il controllo su dati, processi e costi.»
# Fabio 28/12 09:38: «Cos'è il modello AI First» + «Come operiamo» unite in «Il nostro approccio», Dmood soggetto. Testi suoi.
# 4 prove (alt 31-34 di chisiamo): 1-2 con accordion dei principi, 3-4 senza. Classi ap-*.
import re,json
def end(h,i):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[i:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0:return i+t.end()
LAB='Il nostro approccio'
TIT='Integriamo l’AI nel modo in cui le persone lavorano e collaborano.'
D1='Per noi, diventare AI First significa rendere l’intelligenza artificiale parte integrante del funzionamento di un’organizzazione.'
D2='Per questo progettiamo la tecnologia e la sua adozione insieme alle persone, intervenendo su due livelli complementari.'
LV=[('Nei microprocessi','Amplifichiamo le capacità delle persone.','Sviluppiamo strumenti AI sicuri e integrati con i sistemi aziendali per migliorare la qualità del lavoro e ridurre il carico operativo.'),
    ('Nei macroprocessi','Connettiamo i dipartimenti.','Integriamo l’AI nei processi trasversali per facilitare il coordinamento tra dipartimenti e la condivisione delle conoscenze.')]
ACC='I principi che guidano la nostra progettazione'
def apply_ap(h):
    s=h.index('<div class="slot" data-s="chisiamo"');a=h.index('<div class="alt on" data-a="29"',s);b=end(h,a);src=h[a:b]
    IC=re.findall(r'<div><(span class="ic">.*?</span>)<p class="lab">',src)
    IC=['<'+x for x in IC]
    q=src.index('<div class="t3-g t3-4');g4=src[q:end(src,q)]
    PR=re.findall(r'<div>(<span class="ic"><svg.*?</svg></span>)<h3>(.*?)</h3><p class="kd">(.*?)</p></div>',g4)
    assert len(PR)==4,len(PR)
    head=f'<div class="t3-h rv"><p class="lab">{LAB}</p><h2>{TIT}</h2><p class="t3-d">{D1}</p><p class="t3-d ap-d2">{D2}</p></div>'
    pri=lambda cls:f'<div class="{cls}">'+''.join(f'<div>{i}<h3>{t}</h3><p class="kd">{d}</p></div>' for i,t,d in PR)+'</div>'
    acc=lambda cls:f'<details class="ap-acc {cls} rv"><summary><span>{ACC}</span><i class="ap-pl" aria-hidden="true"></i></summary>{pri("t3-g t3-4 ap-pg")}</details>'
    pan='<div class="t3-g t3-2 rv">'+''.join(f'<div>{IC[i]}<p class="lab">{l}</p><h3>{t}</h3><p class="kd">{d}</p></div>' for i,(l,t,d) in enumerate(LV))+'</div>'
    cols='<div class="ap-cols rv">'+''.join(f'<div><p class="ap-k">{l}</p><h3>{t}</h3><p class="kd">{d}</p></div>' for l,t,d in LV)+'</div>'
    sec=lambda n,body:f'<section class="sec paper cq3 k10 t3 ap ap-{n}"><div class="w"><div class="t3-b">{body}</div></div></section>'
    V=[('Approccio · colonne e principi a scomparsa',sec(1,head+cols+acc('ap-a1'))),
       ('Approccio · pannello e principi a scomparsa',sec(2,head+pan+acc('ap-a2'))),
       ('Approccio · pannello e principi in fila',sec(3,head+pan+f'<div class="ap-ps rv"><p class="ap-k">{ACC}</p>{pri("ap-pst")}</div>')),
       ('Approccio · titolo a sinistra',sec(4,f'<div class="ap-split">{head}<div class="ap-lvs rv">'+''.join(f'<div class="ap-lv">{IC[i]}<div><p class="ap-k">{l}</p><h3>{t}</h3><p class="kd">{d}</p></div></div>' for i,(l,t,d) in enumerate(LV))+f'</div></div><div class="ap-ps rv"><p class="ap-k">{ACC}</p>{pri("ap-pst")}</div>'))]
    out=''.join(f'<div class="alt" data-a="{31+i}">{x}</div>' for i,(n,x) in enumerate(V))
    h=h[:b]+out+h[b:]
    i=h.index('META=')+5;d,k=json.JSONDecoder().raw_decode(h[i:])
    nm=d['chisiamo']['a'];nm+=['']*(30-len(nm));del nm[30:];nm+=[n for n,_ in V]
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+k:]
    h=h.replace('html[data-cs="29"] ','html:is([data-cs="29"],[data-cs="31"],[data-cs="32"],[data-cs="33"],[data-cs="34"]) ')
    return h.replace('</body>','<style>'+CSS+'</style></body>',1)
CSS=r'''
@media(max-width:700px){.ap-dbr{display:none}}
.ap .ap-d2{margin-top:12px!important}
.ap .ap-k{margin:0;font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#8A8C88}
/* 1 colonne a filetto */
.ap-cols{display:grid;grid-template-columns:1fr 1fr;column-gap:clamp(32px,4vw,64px);margin-top:clamp(40px,4vw,56px)}
.ap-cols>div>.ap-k{padding-bottom:16px;border-bottom:1px solid var(--fl)}
html body .ap-cols h3{margin:22px 0 0;font-size:22px;letter-spacing:-.015em}
.ap-cols .kd{margin-top:10px}
/* accordion */
.ap-acc{margin-top:clamp(36px,3.6vw,48px);border-top:1px solid var(--fl);border-bottom:1px solid var(--fl)}
.ap-acc summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:24px;padding:24px 0;font-size:19px;font-weight:600;letter-spacing:-.01em;color:var(--ink)}
.ap-acc summary::-webkit-details-marker{display:none}
.ap-pl{position:relative;flex:none;width:40px;height:40px;border-radius:50%;border:1px solid var(--fl);transition:transform .35s ease,background .25s}
.ap-pl::before,.ap-pl::after{content:"";position:absolute;left:50%;top:50%;width:14px;height:1.5px;margin:-.75px 0 0 -7px;background:currentColor}
.ap-pl::after{transform:rotate(90deg)}
.ap-acc[open] .ap-pl{transform:rotate(45deg)}
.ap-acc summary:hover .ap-pl{background:rgba(18,19,20,.05)}
html body .ap-acc .ap-pg{margin:4px 0 28px!important}
.ap-acc[open] .ap-pg{animation:apIn .45s ease both}
@keyframes apIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.ap-a2{border-top:0;margin-top:0}
.ap-a2 summary{padding:28px 0}
/* principi in fila */
.ap-ps{margin-top:clamp(48px,4.6vw,64px)}
.ap-pst{display:grid;grid-template-columns:repeat(4,1fr);column-gap:clamp(24px,2.6vw,40px);margin-top:20px;padding-top:28px;border-top:1px solid var(--fl)}
html body .ap-pst h3{margin:20px 0 0;font-size:19px;letter-spacing:-.01em}
.ap-pst .kd{font-size:15px;margin-top:8px}
/* 4 titolo a sinistra */
.ap-split{display:grid;grid-template-columns:1fr 1fr;column-gap:clamp(40px,5vw,80px);align-items:start}
html body .ap-4 .t3-h{max-width:none}
html body main .ap-4 .t3-h h2{font-size:clamp(32px,3vw,44px)!important}
.ap-lvs{border:1px solid var(--fl);border-radius:24px;overflow:hidden}
.ap-lv{display:grid;grid-template-columns:48px 1fr;column-gap:24px;padding:clamp(28px,2.6vw,36px)}
.ap-lv+.ap-lv{border-top:1px solid var(--fl)}
html body .ap-lv h3{margin:10px 0 0;font-size:22px;letter-spacing:-.015em}
.ap-lv .kd{margin-top:8px}
@media(max-width:860px){.ap-cols,.ap-split{grid-template-columns:1fr;row-gap:32px}.ap-cols>div+div{margin-top:8px}.ap-pst{grid-template-columns:1fr 1fr;row-gap:28px}.ap-acc summary{font-size:17px}.ap-lv{grid-template-columns:1fr;row-gap:20px}}
'''
# Fabio 28/12 09:52: nuova copy del primo blocco della sezione attuale (alt 29), design invariato.
_ap=apply_ap
def apply_ap(h):
    h=_ap(h)
    s=h.index('<div class="slot" data-s="chisiamo"');a=h.index('<div class="alt on" data-a="29"',s);b=end(h,a);x=h[a:b]
    R=[('<p class="lab">Cos’è il modello AI First?</p>','<p class="lab">Cos’è il modello AI First?</p>'),
       ('<h2>Un nuovo modo di lavorare e collaborare.</h2>','<h2>Il modello con cui rendiamo l’AI<br class="ap-dbr"> parte integrante del lavoro di&nbsp;tutti&nbsp;i&nbsp;giorni.</h2>'),
       ('Un modello aziendale in cui l’intelligenza artificiale diventa parte integrante dell’operatività delle persone e del funzionamento dell’organizzazione.','Progettiamo l’adozione dell’intelligenza artificiale insieme alle persone, intervenendo su due livelli complementari.'),
       ('Le persone lavorano meglio e producono di più.','Amplifichiamo le capacità delle persone.'),
       ('Potenziamo le capacità delle persone con strumenti precisi, sicuri e integrati nel contesto aziendale, migliorando la produttività e la qualità del lavoro.','Sviluppiamo strumenti AI sicuri e integrati con i sistemi aziendali, a supporto delle attività quotidiane e specialistiche.'),
       ('L’organizzazione opera in modo più efficiente.','Connettiamo i dipartimenti.'),
       ('Connettiamo i dipartimenti, facilitando lo scambio di informazioni e il coordinamento dei processi, riducendo le inefficienze operative.','Integriamo l’AI nei processi trasversali, facilitando lo scambio di informazioni e il coordinamento tra dipartimenti.')]
    R+=[('<p class="lab">Nei micro-processi</p>','<p class="lab">Nei microprocessi</p>'),('<p class="lab">Nei macro-processi</p>','<p class="lab">Nei macroprocessi</p>')]
    for o,n in R:
        assert o in x,o;x=x.replace(o,n,1)
    return h[:a]+x+h[b:]
# Fabio 28/12 11:35: sezione dopo la hero più sintetica. Descrizione nuova; nei due box solo icona, titolo e tre punti
# (quadratino lime, filetti grigi tra le righe), titoli e righe allineati tra i due box (subgrid). Etichette e testi discorsivi via.
B1=('Amplifichiamo le capacità delle persone.',['Semplifichiamo le attività quotidiane','Valorizziamo la conoscenza aziendale','Supportiamo le analisi e le decisioni complesse'])
B2=('Connettiamo i flussi di lavoro tra dipartimenti.',['Riduciamo i colli di bottiglia tra i dipartimenti','Facilitiamo lo scambio di informazioni e conoscenze','Presidiamo le attività che rischiano di rimanere senza coordinamento'])
DS2='Perché il potenziamento delle capacità individuali si traduca in un vantaggio per l’intera organizzazione, interveniamo su due livelli complementari.'
_ap3=apply_ap
def apply_ap(h):
    h=_ap3(h)
    s=h.index('<div class="slot" data-s="chisiamo"');a=h.index('<div class="alt on" data-a="29"',s);b=end(h,a);x=h[a:b]
    o='Progettiamo l’adozione dell’intelligenza artificiale insiede alle persone'.replace('insiede','insieme')+', intervenendo su due livelli complementari.'
    assert o in x;x=x.replace(o,DS2,1)
    g=x.index('<div class="t3-g t3-2 rv">');ge=end(x,g);src=x[g:ge]
    IC=re.findall(r'(<span class="ic"><svg.*?</svg></span>)',src)
    box=lambda ic,t,L:f'<div class="amf-b">{ic}<h3>{t}</h3><ul>'+''.join(f'<li>{l}</li>' for l in L)+'</ul></div>'
    x=x[:g]+'<div class="t3-g t3-2 amf rv">'+box(IC[0],*B1)+box(IC[1],*B2)+'</div>'+x[ge:]
    h=h[:a]+x+h[b:]
    return h.replace('</body>','<style>'+MFCSS+'</style></body>',1)
MFCSS=r'''
html body .t3 .t3-g.amf{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:auto auto auto}
html body .t3 .t3-g.amf>.amf-b{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;padding:clamp(28px,2.6vw,40px) clamp(28px,2.6vw,40px) clamp(20px,1.8vw,28px)}
html body .t3 .amf .ic+h3{margin:24px 0 0!important}html body .t3 .amf .ic{margin:0!important;align-self:start}
html body main .t3 .amf h3{font-size:clamp(22px,1.9vw,28px)!important;line-height:1.2!important;font-weight:620!important;letter-spacing:-.02em!important;color:var(--ink)!important;max-width:22em;align-self:start}
.t3 .amf ul{list-style:none;margin:24px 0 0;padding:0}
.t3 .amf li{display:flex;align-items:center;gap:14px;padding:14px 0;border-top:1px solid var(--fl);font-size:16px;line-height:1.4;color:#5E605D;white-space:nowrap}
.t3 .amf li::before{content:"";width:7px;height:7px;background:#8EFF01;flex:none}
@media(max-width:1180px){.t3 .amf li{white-space:normal;align-items:baseline}.t3 .amf li::before{transform:translateY(-2px)}}
@media(max-width:860px){html body .t3 .t3-g.amf{grid-template-columns:1fr;grid-template-rows:none}html body .t3 .t3-g.amf>.amf-b{grid-row:auto;grid-template-rows:none;display:block}.t3 .amf li{font-size:15.5px;padding:13px 0}}
'''
# Fabio 28/12 11:37: via il filetto e parte dello spazio tra «Cos’è il modello AI First?» e «Come operiamo».
MFCSS+=r'''
html body .t3.t29 .t3-b+.t3-b{border-top:0!important;padding-top:0!important;margin-top:clamp(72px,7vw,112px)!important}
'''
# Fabio 28/12 11:42 (commenti sull'artifact): due titoli nuovi per «Perché Dmood Intelligence?». Alt 1 = primo, alt 2 = secondo (copia con il solo titolo cambiato).
PT0='Per trasformare le potenzialità dell’AI in capacità aziendali sicure e governate.'
PT=['Per ampliare le capacità mantenendo il controllo su dati, processi e costi.','Per costruire un patrimonio<br class="ap-dbr"> tecnologico sicuro,<br class="ap-dbr"> integrato e indipendente.']
_ap4=apply_ap
def apply_ap(h):
    h=_ap4(h)
    s=h.index('<div class="slot" data-s="perche"');a=h.index('<div class="alt on" data-a="1"',s);b=end(h,a);x=h[a:b]
    assert x.count(PT0)==1
    x2=x.replace(PT0,PT[1]).replace('<div class="alt on" data-a="1"','<div class="alt" data-a="2"',1)
    h=h[:a]+x.replace(PT0,PT[0])+x2+h[b:]
    i=h.index('META=')+5;d,kk=json.JSONDecoder().raw_decode(h[i:])
    d['perche']['a']=['Titolo · ampliare le capacità','Titolo · patrimonio tecnologico']
    return h[:i]+json.dumps(d,ensure_ascii=False)+h[i+kk:]
