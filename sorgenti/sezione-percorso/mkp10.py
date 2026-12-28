import re,json,os
exec(open('/tmp/mkdi2.py').read())
TAGS_MI=['Efficienza','Precisione','Capacità'];TAGS_MA=['Continuità','Coerenza','Conoscenza condivisa']
CI=['mi','mod','fl','con'];CN=['My Agent','AI Modules','AI Flows','AI Connect'];PI=['dat','gov'];PN=['Integrata','AI governance']
HERO_T=HERO
def hero(l1,l2,lead):
    h=HERO_T
    h=re.sub(r'<span class="ln"><span style="--i:0">.*?</span></span><span class="ln"><span style="--i:1">.*?</em></span></span>',
             f'<span class="ln"><span style="--i:0">{l1}</span></span><span class="ln"><span style="--i:1">{l2}</span></span>',h,count=1,flags=re.S)
    h=re.sub(r'<p class="lead c-6 fi">.*?</p>',f'<p class="lead c-6 fi">{lead}</p>',h,count=1,flags=re.S)
    return h
def aif(c):
    mi,ma=c['mi'],c['ma']
    boxes=f'''<div class="g blk"><div class="c-6 lv lt rv">{ico("mi")}<p class="lab">{mi[0]}</p><h3>{mi[1]}</h3><p class="txt s">{mi[2]}</p>{tags(TAGS_MI)}</div>
<div class="c-6 c-6b lv dk rv">{ico("ma")}<p class="lab">{ma[0]}</p><h3>{ma[1]}</h3><p class="txt s">{ma[2]}</p>{tags(TAGS_MA)}</div></div>'''
    nums='<div class="g blk nums"><p class="lab c-12">I numeri</p>'+''.join(f'<div class="c-4 rv"><p class="num">{a}</p><p class="txt s">{b}</p><p class="src">Fonte: {s}</p></div>' for a,b,s in NUMS)+'</div>'
    body=nums+boxes if c.get('numfirst') else boxes+nums
    return f'<section class="sec paper aif"><div class="w">{head(c["aif_lab"],c["aif_t"],f"""<p class="txt">{c["aif_side"]}</p>""")}{body}</div></section>'
def prov(c):
    side=f'<p class="txt">{c["prov_side"]}</p>{LOGOS}'
    hd_=head(c['prov_lab'],c['prov_t'],side)
    if c['prov_lay']=='rows':
        body='<div class="blk rows">'+''.join(f'<div class="g row rv"><p class="lab c-4 il">{ico(RK[i])}{a}</p><h3 class="c-4">{b}</h3><p class="txt s c-4">{d}</p></div>' for i,(a,b,d) in enumerate(c['rows']))+'</div>'
    else:
        ha,hb=c.get('cmp_h',("Un provider","Con l'infrastruttura"))
        body=f'<div class="blk rows"><div class="g row th"><span class="c-4"></span><p class="lab c-4">{ha}</p><p class="lab c-4 on">{hb}</p></div>'+''.join(f'<div class="g row rv"><p class="lab c-4 il">{ico(RK[i])}{a}</p><p class="txt s c-4 mut" data-h="{ha}">{b}</p><h3 class="c-4" data-h="{hb}">{d}</h3></div>' for i,(a,b,d) in enumerate(c['cmp']))+'</div>'
    return f'<section class="sec sx {c["prov_bg"]}"><div class="w">{hd_}{body}</div></section>'
def intel(c):
    C=[(CI[i],CN[i],t,d) for i,(t,d) in enumerate(c['comps'])]
    P=[(PI[i],PN[i],t,d) for i,(t,d) in enumerate(c['plat'])]
    hd_=head(c['int_lab'],c['int_t'],f'<p class="txt">{c["int_side"]}</p>')
    def platf(kind,cls=''):
        lab='<p class="lab pfl rv">La piattaforma</p>'
        if kind=='cols': b='<div class="g pfc">'+''.join(f'<div class="c-6 pfi rv">{ico(k)}<div><h3>{t}</h3><p class="txt s">{d}</p></div></div>' for k,l,t,d in P)+'</div>'
        else: b='<div class="g pfc">'+''.join(f'<div class="c-6 pcard {cls} rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for k,l,t,d in P)+'</div>'
        return f'<div class="pf">{lab}{b}</div>'
    L=c['int_lay']
    if L=='grid': body='<div class="blk gr3">'+''.join(it(f,'dcard') for f in C[:3])+it(C[3],'sgcard wide')+'</div>'+platf('cols')
    elif L=='bento': body='<div class="blk bn2">'+it(C[3],'kcard big')+it(C[0],'wcard')+it(C[1],'wcard')+it(C[2],'wcard w6')+'</div>'+platf('cards','wh')
    elif L=='tiles': body='<div class="blk tl5">'+''.join(f'<div class="tl sg{" w2" if i==3 else ""} rv">{ico(k)}<div><p class="lab">{l}</p><h3>{t}</h3></div></div>' for i,(k,l,t,d) in enumerate(C))+'</div>'+platf('cards','dk')
    elif L=='stack': body='<div class="blk stk">'+''.join(f'<div class="sc {"sgc" if i==3 else "dkc"}" style="--i:{i}">{ico(k)}<div class="g"><div class="c-6"><p class="lab">{l}</p><h3 class="xl">{t}</h3></div><p class="txt s c-r2">{d}</p></div></div>' for i,(k,l,t,d) in enumerate(C))+'</div>'+platf('cols')
    else: body='<div class="blk rows">'+''.join(f'<div class="g row rv{" hi" if i==3 else ""}"><p class="lab c-4 il">{ico(k)}{l}</p><h3 class="c-4">{t}</h3><p class="txt s c-4">{d}</p></div>' for i,(k,l,t,d) in enumerate(C))+'</div>'+platf('cols')
    return f'<section class="sec di {c["int_bg"]}"><div class="w">{hd_}{body}{LINK}</div></section>'
AF='<em class="lime">AI First.</em>'
R1=[("Multimodello","Il modello giusto per ogni attività.","Un AI gateway sceglie tra i modelli in base a qualità, costo e riservatezza."),
    ("Dati","I dati restano all'azienda.","Un unico data layer collega i sistemi aziendali e passa ai modelli solo il contesto utile."),
    ("Governance","Regole e costi in un unico punto.","Accessi, policy e consumi si gestiscono centralmente, per tutti i modelli.")]
CMP1=[("Modelli","Un modello alla volta.","Tutti i modelli, scelti per ogni attività."),("Dati","Le domande delle singole persone.","I sistemi e i dati aziendali, in un unico data layer."),("Regole","Un account per persona.","Regole, accessi e costi in un unico punto.")]
CO1=[("Un assistente per ogni persona.","Conosce il ruolo, i documenti e le regole di chi lo usa."),("Strumenti dedicati a ogni funzione.","Moduli verticali per le attività specifiche di ciascun reparto."),
     ("Il lavoro ripetitivo va avanti da solo.","Report, aggiornamenti e passaggi tra funzioni si automatizzano, con la supervisione delle persone."),("Le funzioni lavorano come un'unica organizzazione.","Il sistema impara come lavora l'azienda e collega dipartimenti e persone.")]
PL1=[("Si integra nei sistemi già in uso.","Gestionali, CRM e archivi restano al loro posto: la piattaforma lavora sopra di loro."),("Adozione e uso dell'AI, sempre visibili.","La governance mappa come l'organizzazione usa l'AI, anche tra provider diversi.")]
SIDE1="I provider offrono i modelli. Un'azienda ha bisogno di un sistema che li governi."
MI1=("Nella singola attività","Ogni persona lavora meglio.","Attività più rapide, risultati più precisi, decisioni più informate.")
MA1=("Tra le funzioni","I processi diventano <em>uno</em>.","Report, aggiornamenti e passaggi di consegne si automatizzano: le funzioni lavorano collegate.")
BASE=dict(aif_lab="Il modello AI First",mi=MI1,ma=MA1,prov_lab="Perché un'infrastruttura",prov_t="Perché non usare <em>direttamente</em> i provider?",prov_side=SIDE1,rows=R1,cmp=CMP1,
          int_lab="Dmood Intelligence",int_t="L'infrastruttura per diventare <em>AI First</em>.",int_side="Quattro componenti, dal lavoro della singola persona ai processi tra le funzioni.",comps=CO1,plat=PL1)
def V_(name,desc,**k):
    d=dict(BASE);d.update(k);d['name']=name;d['desc']=desc;return d
VV=[
V_("Diretta","Il racconto più lineare: cosa fa Dmood, cos'è AI First, perché un'infrastruttura, con quali strumenti. Provider su verde scuro, Intelligence a bento su carta scura.",
   h=("Guidiamo le organizzazioni",f"verso il modello {AF}"),lead="Formazione, metodo e tecnologia per portare l'intelligenza artificiale nel lavoro delle persone e nei processi dell'azienda.",
   aif_t="L'AI in ogni processo. <em>Anche nei più critici.</em>",aif_side="Un'azienda AI First usa l'intelligenza artificiale in tutte le attività, perché la gestisce in modo affidabile, sicuro e indipendente dai provider.",
   prov_lay='rows',prov_bg='s-night',int_lay='bento',int_bg='dpaper'),
V_("Domande guida","Ogni sezione risponde a una domanda: che cosa significa, perché un'infrastruttura, con quali strumenti. Provider a confronto su carta chiara, Intelligence su verde scuro.",
   h=("Dall'adozione dell'AI",f"al modello {AF}"),lead="Dmood accompagna le aziende in ogni passaggio: formazione delle persone, metodo di lavoro, infrastruttura tecnologica.",
   aif_t="Che cosa significa <em>AI First</em>?",aif_side="Significa usare l'intelligenza artificiale in tutti i processi, compresi quelli critici, con regole chiare e dati protetti.",
   mi=("Per le persone","Ogni attività richiede meno tempo.","L'AI prepara, verifica e riassume: alle persone restano analisi e decisioni."),
   ma=("Per l'organizzazione","Le funzioni lavorano <em>insieme</em>.","I passaggi tra reparti si automatizzano: ogni funzione ha il quadro aggiornato."),
   prov_lab="L'infrastruttura",prov_t="Perché serve un'<em>infrastruttura</em>?",prov_side="Un provider offre un modello. Un'azienda ha bisogno di più modelli, dei propri dati e di regole comuni.",
   int_t="Con quali <em>strumenti</em>?",int_side="Dmood Intelligence: quattro componenti su un'unica piattaforma.",
   comps=[("Un assistente personale per ogni ruolo.",CO1[0][1]),("Moduli per le attività di ogni reparto.",CO1[1][1]),("Processi ripetitivi, automatizzati.",CO1[2][1]),("Reparti e persone, collegati.",CO1[3][1])],
   prov_lay='cmp',prov_bg='s-lp',int_lay='grid',int_bg='night'),
V_("Tre passi","Le tre sezioni numerate come un percorso: il modello, l'infrastruttura, gli strumenti. Provider su verde scuro, Intelligence a bento su carta scura.",
   h=("Tre passi per diventare",f"un'azienda {AF}"),lead="Capire il modello, scegliere l'infrastruttura, adottare gli strumenti. Dmood affianca l'azienda in ogni passo.",
   aif_lab="01 · Il modello",aif_t="L'AI entra in <em>ogni</em> processo.",aif_side="Anche nei processi critici, perché l'azienda la usa in modo affidabile, sicuro e indipendente dai provider.",
   mi=("Nel lavoro quotidiano","Attività più rapide e precise.","Ogni persona ha un supporto per preparare, verificare e decidere."),
   ma=("Tra i reparti","Processi collegati, <em>da un capo all'altro</em>.","Report e aggiornamenti tra funzioni si automatizzano: l'informazione arriva dove serve."),
   prov_lab="02 · L'infrastruttura",prov_t="Sopra i provider, un unico <em>sistema</em>.",prov_side="ChatGPT, Claude e Gemini offrono i modelli. L'infrastruttura li coordina per l'azienda.",
   rows=[("Multimodello","Ogni attività usa il modello più adatto.",R1[0][2]),("Dati","Un solo data layer, di proprietà dell'azienda.",R1[1][2]),("Governance","Un unico punto per regole, accessi e costi.",R1[2][2])],
   int_lab="03 · Gli strumenti",int_t="Dmood <em>Intelligence</em>.",int_side="Quattro componenti per adottare il modello, dalla persona all'organizzazione.",
   prov_lay='rows',prov_bg='s-night',int_lay='bento',int_bg='dpaper'),
V_("Il risultato","Il copy parte dal risultato su due livelli, la persona e l'organizzazione. Provider a confronto su carta scura, Intelligence su verde scuro.",
   h=("Le persone, i processi,",f"l'organizzazione. {AF}"),lead="Dmood guida le aziende nell'adozione dell'intelligenza artificiale, con obiettivi chiari per ogni livello.",
   aif_t="Più valore dal lavoro di <em>ogni giorno</em>.",aif_side="Un'azienda AI First usa l'AI in tutti i processi, anche i più critici. Il risultato si vede su due livelli.",
   mi=("Livello 1 · La persona","Più tempo per il lavoro che conta.","L'AI si occupa di ricerca, sintesi e controlli; le persone di analisi e decisioni."),
   ma=("Livello 2 · L'organizzazione","Un'organizzazione <em>collegata</em>.","Il coordinamento tra funzioni si automatizza: informazioni aggiornate e passaggi più rapidi."),
   prov_lab="L'infrastruttura",prov_t="Un provider dà un modello. <em>L'azienda</em> ha bisogno di più.",prov_side="Per usare l'AI in ogni processo servono più modelli, i dati aziendali e regole comuni.",
   int_t="Gli strumenti per arrivare <em>al risultato</em>.",int_side="Quattro componenti, integrati nei sistemi aziendali.",
   prov_lay='cmp',prov_bg='s-dp',int_lay='grid',int_bg='night'),
V_("Definizione","AI First presentato come un modo di lavorare, con micro e macro in chiaro. Provider su carta chiara, Intelligence a tessere salvia su verde scuro.",
   h=("Guidiamo le organizzazioni",f"verso il modello {AF}"),lead="AI First è un modo di lavorare: l'intelligenza artificiale diventa parte di ogni processo, con le persone al centro.",
   aif_lab="Definizione",aif_t="L'AI come parte del <em>modo di lavorare</em>.",aif_side="Le attività delle persone e i processi tra le funzioni usano l'AI in modo stabile, sicuro e governato.",
   mi=("Micro · Le attività","Ogni attività, più rapida e precisa.","Documenti, analisi e controlli richiedono meno tempo e meno passaggi."),
   ma=("Macro · I processi","Ogni funzione, <em>connessa</em> alle altre.","I passaggi tra reparti si automatizzano: l'organizzazione condivide le stesse informazioni."),
   prov_t="Un sistema <em>sopra</em> i provider.",prov_side="I modelli cambiano in fretta. L'infrastruttura resta e tiene insieme modelli, dati e regole.",
   int_t="Quattro componenti, <em>una</em> piattaforma.",int_side="Dal supporto alla singola persona alla collaborazione tra funzioni.",
   comps=[("Un assistente per ogni persona.",CO1[0][1]),("Moduli per ogni funzione.",CO1[1][1]),("Processi automatici.",CO1[2][1]),("Funzioni collegate.",CO1[3][1])],
   prov_lay='rows',prov_bg='s-lp',int_lay='tiles',int_bg='night'),
V_("Essenziale","Il minimo di parole per ogni blocco. Provider a confronto su verde scuro, Intelligence a bento su carta scura.",
   h=("L'AI in ogni processo.",f"Il modello {AF}"),lead="Dmood guida le aziende nell'adozione dell'intelligenza artificiale.",
   aif_t="Due livelli di <em>valore</em>.",aif_side="AI First: l'intelligenza artificiale in tutte le attività, anche le più critiche.",
   mi=("Persone","Lavoro più rapido.","Attività preparate, verificate, sintetizzate."),ma=("Organizzazione","Processi <em>collegati</em>.","Passaggi tra funzioni, automatizzati."),
   prov_lab="Infrastruttura",prov_t="Più modelli, un <em>sistema</em>.",prov_side="Modelli, dati e regole in un unico punto.",
   int_t="Dmood <em>Intelligence</em>.",int_side="Quattro componenti, integrati nei sistemi aziendali.",
   comps=[("Assistente personale.","Conosce ruolo, documenti e regole."),("Moduli per funzione.","Le attività specifiche di ogni reparto."),("Flussi automatici.","Report e aggiornamenti in automatico."),("Funzioni collegate.","Reparti e persone condividono le informazioni.")],
   plat=[("Integrata nei sistemi esistenti.","Gestionali, CRM e archivi restano in uso."),("AI governance.","Adozione e uso dell'AI, anche tra provider.")],
   prov_lay='cmp',prov_bg='s-night',int_lay='bento',int_bg='dpaper'),
V_("Il coordinamento","Il copy parte dal tempo speso nel coordinamento, il punto in cui l'AI fa la differenza tra le funzioni. Provider su carta chiara, Intelligence a card impilate su verde scuro.",
   h=("Più tempo per il lavoro",f"che conta. {AF}"),lead="Gran parte del lavoro è coordinamento. Dmood porta l'intelligenza artificiale tra le attività e tra le funzioni.",
   aif_t="Il coordinamento pesa. <em>L'AI lo alleggerisce.</em>",aif_side="Il 60% del tempo va in attività di raccordo. Un'azienda AI First le affida all'AI, anche nei processi critici.",
   mi=("Nella singola attività","Ogni persona recupera tempo.","Ricerca, sintesi e controlli passano all'AI; restano analisi e decisioni."),
   ma=("Tra le funzioni","Il raccordo diventa <em>automatico</em>.","Report, aggiornamenti e passaggi di consegne arrivano a chi serve, al momento giusto."),
   prov_t="Un provider risponde a una domanda. <em>L'azienda</em> ha processi.",
   int_t="Gli strumenti per il <em>raccordo</em>.",int_side="Quattro componenti che collegano persone, attività e funzioni.",
   prov_lay='rows',prov_bg='s-lp',int_lay='stack',int_bg='night'),
V_("Persone al centro","Il copy mette in primo piano le persone e il loro ruolo. Provider a confronto tra uso personale e uso aziendale, Intelligence a tessere salvia.",
   h=("L'AI al fianco delle persone.",f"Il modello {AF}"),lead="Dmood accompagna l'adozione con formazione, affiancamento e strumenti, finché l'AI diventa parte del lavoro di ogni giorno.",
   aif_t="Le persone decidono. <em>L'AI le supporta.</em>",aif_side="In un'azienda AI First l'intelligenza artificiale entra in tutti i processi. Ruoli e responsabilità restano quelli di oggi.",
   mi=("Per ogni persona","Un supporto in ogni attività.","Preparare, verificare, riassumere: il lavoro procede più rapido e preciso."),
   ma=("Per l'organizzazione","Persone e funzioni <em>collegate</em>.","Le informazioni passano da un reparto all'altro in automatico, sempre aggiornate."),
   prov_t="Dall'uso personale all'uso <em>aziendale</em>.",prov_side="L'infrastruttura porta modelli, dati e regole al livello dell'organizzazione.",cmp_h=("Uso personale","Uso aziendale"),
   int_t="Gli strumenti per ogni persona e <em>ogni funzione</em>.",int_side="Quattro componenti, integrati nei sistemi aziendali.",
   prov_lay='cmp',prov_bg='s-lp',int_lay='tiles',int_bg='night'),
V_("Numeri in apertura","La sezione AI First apre con i due numeri e poi spiega i due livelli. Provider su verde scuro, Intelligence a bento su carta scura.",
   h=("Guidiamo le organizzazioni",f"verso il modello {AF}"),lead="Persone, processi e tecnologia: un unico percorso per portare l'intelligenza artificiale in tutta l'azienda.",
   aif_t="Il valore si misura in <em>tempo</em> e risultati.",aif_side="Un'azienda AI First usa l'AI in tutti i processi, anche i più critici, e ne raccoglie il valore su due livelli.",numfirst=True,
   prov_lay='rows',prov_bg='s-night',int_lay='bento',int_bg='dpaper'),
V_("Domanda e risposta","Ogni sezione apre con una domanda diretta e risponde in una frase. Provider su carta chiara, Intelligence in righe su verde scuro.",
   h=("Guidiamo le organizzazioni",f"verso il modello {AF}"),lead="Dall'adozione nelle singole attività alla collaborazione tra le funzioni, con un metodo e un'infrastruttura dedicati.",
   aif_t="Che cosa cambia con <em>AI First</em>?",aif_side="L'intelligenza artificiale entra in tutti i processi, anche i più critici. Il cambiamento si vede su due livelli.",
   int_t="Da dove si <em>comincia</em>?",int_side="Da quattro componenti che danno all'azienda gli strumenti per il nuovo modello.",
   prov_lay='rows',prov_bg='s-lp',int_lay='rows',int_bg='night'),
]
CSS3=r"""
.sx{padding:var(--sec) 0}.s-night{background:var(--k);color:var(--ink)}.s-lp{background:#F9F8F5;color:var(--k)}.s-dp{background:#E0DCD3;color:var(--k)}
.s-night,.di.night{--line:rgba(238,242,234,.16)}.s-night .ic{background:#1F3526;color:var(--ink)}
.di.lpaper{background:#F9F8F5}
.di.night .rows .row.hi{background:none}
.dkb{white-space:nowrap}
.hero .ln>span{white-space:normal}
"""
pages=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">'+hero(v['h'][0],v['h'][1],v['lead'])+aif(v)+prov(v)+intel(v)+'</div>' for i,v in enumerate(VV))
META3=[[v['name'],v['desc']] for v in VV]
pg=out
a=pg.index('<main>')+len('<main>');b=pg.index('</main>')
pg=pg[:a]+f'<div id="infra">{pages}</div>'+pg[b:]
pg=pg.replace(json.dumps(META,ensure_ascii=False),json.dumps(META3,ensure_ascii=False)).replace("armonia-v1/","pagina-v1/")
pg=pg.replace("go(1);","go(1);document.querySelectorAll('.vb .pv,.vb .nx').forEach(b=>b.addEventListener('click',()=>scrollTo({top:0,behavior:'instant'})));"+r"""
(()=>{const st=document.querySelector('style'),orig=st.textContent;let on=false;
const vt=document.querySelector('.vb .vt2'),bt=document.createElement('button');bt.type='button';bt.className='dkb';bt.textContent='Desktop';vt.insertBefore(bt,vt.querySelector('.ntb'));
const conv=t=>t.replace(/(-?\d*\.?\d+)(svh|dvh|lvh|vw|vh)\b/g,(m,n,u)=>(parseFloat(n)*(u=='vw'?14.4:9)).toFixed(2)+'px').replace(/@media\s*\(max-width:\s*\d+px\)/g,'@media (max-width:1px)');
const vbcss=(()=>{let t='.vb{width:min(760px,calc(100vw - 20px))!important}';const mq=[];for(const sh of document.styleSheets){let rs;try{rs=sh.cssRules}catch(e){continue}for(const r of rs){if(r.media&&/max-width/.test(r.media.mediaText)){let inner='';for(const x of r.cssRules)if(x.selectorText&&/\.vb|#vb/.test(x.selectorText))inner+=x.cssText;if(inner)t+='@media '+r.media.mediaText+'{'+inner+'}'}}}return t})();
const fx=document.createElement('style');document.head.appendChild(fx);
const fit=()=>{const z=innerWidth/1440;document.querySelectorAll('body>*:not(#vb):not(script):not(style)').forEach(e=>e.style.zoom=on?z:'')};
bt.addEventListener('click',()=>{on=!on;st.textContent=on?conv(orig):orig;fx.textContent=on?vbcss:'';bt.textContent=on?'Telefono':'Desktop';bt.classList.toggle('on',on);fit();scrollTo({top:0,behavior:'instant'})});
addEventListener('resize',fit);})();""",1)
pg=pg.replace("</style>",CSSD+CSS2+CSS3+"</style>",1)
pg=re.sub(r'<title>[^<]*</title>','<title>Dmood · pagina completa, dieci alternative di copy</title>',pg)
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Dieci versioni della pagina completa (hero scura, AI First, provider, Dmood Intelligence, footer), diverse soprattutto nel copy. Si votano dalla barra in basso; da telefono si può passare alla vista desktop.">',pg)
open('/home/user/pg10/index.html','w').write(pg)
print(len(pg),pg.count('class="vr'),pg.count('vostr'),pg.count('Scopri di più'))
