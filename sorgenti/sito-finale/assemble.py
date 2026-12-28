# Sito finale con le scelte approvate (Fabio, 2026-12-14). Esegue la catena di prove (aiflow-prove → … → sito-finale/build.py)
# e sostituisce lo slot di Dmood Intelligence con la versione fissata: card scure (schermo più chiaro, dk2),
# My Agent = sequenza chat/notte/chat con report, AI Flow = prova 1 (campi e zoom sull'attivazione), AI Connect e AI Governance animati.
import os,json,re
OUT=os.path.dirname(os.path.abspath(__file__))
AF=os.path.join(OUT,'..','aiflow-prove','build.py')
g={'__file__':AF,'__name__':'lib'}
exec(open(AF).read(),g)
SQ=g['g'];M=SQ['g'];IC=M['g4'];PQ=IC['g3'];SF=PQ['g2']
css=g['css']
sec=g['page'](g['V'][0][2]).replace('c2 blk ma lt','c2 blk ma lt dk2')

# Layout card scelto (Fabio, 2026-12-14): n.2 «Nome e frase» + palette 5 «Filetto»; su mobile il + resta a destra, titolo più grande
import re as _re
PLUS='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
def _v2(a):
    h=_re.search(r'<h3>(.*?)</h3>',a).group(1);ld=_re.search(r'<p class="ldl">(.*?)</p>',a).group(1);scr=a[a.index('<div class="scr">'):]
    return f'<div class="cdh"><p class="nl"><b>{h}.</b> {ld}</p><a class="rb" href="#" aria-label="Dettagli su {h}">{PLUS}</a></div>{scr}'
sec=_re.sub(r'(<article class="cd rv">)(.*?)(</article>)',lambda m:m.group(1)+_v2(m.group(2))+m.group(3),sec,flags=_re.S)
sec=sec.replace('<section class="sec night ic4s">','<section class="sec night ic4s pal">',1)
# Fabio 2026-12-14: via l'etichetta col pallino in alto negli schermi dei moduli
sec=_re.sub(r'<div class="sh"><i></i>[^<]*</div>','',sec)
body=SF['body']
i=body.index('<div class="slot" data-s="intelligence"');j=body.index('<div class="slot" data-s="perche"')
body=body[:i]+'<div class="slot fx" data-n="Dmood Intelligence">'+sec+'</div>'+body[j:]

# Dmood Intelligence: layout votati da Fabio (intel-venti-v1, 2026-12-14) scelti dalla barra in basso. Il primo è quello pubblicato.
IV=os.path.join(OUT,'..','intel-venti')
ivh=open(os.path.join(IV,'index.html')).read()
INTEL=[(1,'Due per riga'),(5,'Card impilate'),(7,'Bento'),(8,'Righe alternate'),(9,'Indice che si apre'),(16,'Scorrimento orizzontale'),(18,'Colonne sfalsate')]
def _ivsec(n):
    m=_re.search(r'<section class="sec night ic4s pal vr(?: on)?" data-v="%d">.*?</section>(?=<section class="sec night ic4s pal vr|</div><div class="slot)'%n,ivh,_re.S)
    return m.group(0).replace(' vr on"','"').replace(' vr"','"').replace(' data-v="%d"'%n,'',1)
alts=''.join(f'<div class="alt{" on" if k==0 else ""}" data-a="{k+1}">{_ivsec(n)}</div>' for k,(n,_) in enumerate(INTEL))
i=body.index('<div class="slot fx" data-n="Dmood Intelligence">');j=body.index('<div class="slot" data-s="perche"')
INTEL_SLOT='<div class="slot" data-s="intelligence" data-n="Dmood Intelligence">'+alts+'</div>'
body_pub=body
body=body[:i]+INTEL_SLOT+body[j:]
# AI Flow = «Regola scritta» (Fabio, 2026-12-14, alternativa 2 di aiflow-alt): sostituisce lo schermo .fw in tutti i layout
_RW={'__file__':os.path.join(OUT,'..','aiflow-regola','build.py'),'__name__':'rw'};exec(open(os.path.join(OUT,'..','aiflow-regola','build.py')).read(),_RW)
def _swapfw(h):
    out=[];k=0
    while True:
        i=h.find('<div class="scr"><div class="fw',k)
        if i<0: out.append(h[k:]);break
        d=0;m=i
        for t in _re.finditer(r'<div\b|</div>',h[i:]):
            d+=1 if t.group(0)!='</div>' else -1
            if d==0: m=i+t.end();break
        out.append(h[k:i]);out.append(_RW['MARKUP']);k=m
    return ''.join(out)
body=_swapfw(body)
# AI Connect: 10 animazioni (aiconnect-dieci), scelta dalla seconda riga della barra quando si è su Dmood Intelligence
_AC={'__name__':'ac'};exec(open(os.path.join(OUT,'..','aiconnect-sr','build.py')).read(),_AC)
def _swapac(h):
    out=[];k=0;n=0
    while True:
        i=h.find('<div class="scr"><div class="ho"',k)
        if i<0: out.append(h[k:]);break
        d=0;m=i
        for t in _re.finditer(r'<div\b|</div>',h[i:]):
            d+=1 if t.group(0)!='</div>' else -1
            if d==0: m=i+t.end();break
        _dv=_AC.get('DEFV',1);v=_AC['ACV'][_dv-1];out.append(h[k:i]);out.append(f'<div class="scr acx" data-v="{_dv}" data-ts="{v['ts']}">{v['h']}</div>');k=m;n+=1
    return ''.join(out),n
body,_nac=_swapac(body);print('aiconnect',_nac)
# AI Governance: alternative animate (aigov-dieci), tra cui la AI Map; scelta dal pannello Impostazioni
_AG={'__name__':'ag'};exec(open(os.path.join(OUT,'..','aigov-sr','build.py')).read(),_AG)
def _swapag(h):
    out=[];k=0;n=0
    while True:
        i=h.find('<div class="scr"><div class="br"',k)
        if i<0: out.append(h[k:]);break
        d=0;m=i
        for t in _re.finditer(r'<div\b|</div>',h[i:]):
            d+=1 if t.group(0)!='</div>' else -1
            if d==0: m=i+t.end();break
        _dv=_AG.get('DEFV',1);v=_AG['AGV'][_dv-1];out.append(h[k:i]);out.append(f'<div class="scr agx" data-v="{_dv}" data-ts="{v["ts"]}">{v["h"]}</div>');k=m;n+=1
    return ''.join(out),n
body,_nag=_swapag(body);print('aigov',_nag)
body=body.replace('Il modello che connette persone, dipartimenti e processi.','Il sistema che connette persone, dipartimenti e processi.')
# Titolo «Il modello AI First»: proposte di Fabio (2026-12-14) sceglibili dalla barra; 3 = titolo attuale
TIT=[('La più distintiva',"Il modello aziendale in cui l'intelligenza artificiale connette persone, dipartimenti e processi."),('La più equilibrata',"Il modello che estende i benefici dell'AI dai singoli all'intera organizzazione."),('Attuale','Il sistema che connette persone, dipartimenti e processi.')]
_i=body.index('<div class="slot fx" data-n="Il modello AI First">');_j=body.index('<div class="slot',_i+10)
_ms=body[_i:_j];_ms=_ms[_ms.index('>')+1:_ms.rindex('</div>')]
assert _ms.count(TIT[2][1])==1
body=body.replace('<p class="lab c-12 rv">Il modello AI First</p>','<p class="lab c-12 rv">Cos\'è l\'AI First?</p>',1) # Fabio 2026-12-14
body=body.replace(TIT[2][1],"Il modello che estende i benefici dell'AI all'intera organizzazione.") # scelto da Fabio 2026-12-14
if 0: body=body[:_i]+'<div class="slot" data-s="modello" data-n="Il modello AI First">'+''.join(f'<div class="alt{" on" if k==0 else ""}" data-a="{k+1}">'+_ms.replace(TIT[2][1],t)+'</div>' for k,(_,t) in enumerate(TIT))+'</div>'+body[_j:]
# Testi dei benefici (Fabio, 2026-12-14)
for _a,_b in [('<h3>Persone più performanti.</h3>','<h3>Amplificare le capacità delle persone.</h3>'),
 ('Attività quotidiane più rapide, precise e affidabili. Meno tempo dedicato alle operazioni ripetitive, più tempo alle attività di valore.',"L’AI affianca le persone nelle attività quotidiane, valorizzandone le competenze e permettendo loro di lavorare con maggiore rapidità, precisione e qualità."),
 ("<h3>Un'azienda più performante.</h3>",'<h3>Connettere il lavoro dei dipartimenti.</h3>'),
 ("L'AI coordina le attività tra dipartimenti, monitora le dipendenze e riduce i colli di bottiglia, favorendo la continuità dei flussi di lavoro.","L’AI interviene nelle attività di raccordo tra dipartimenti, spesso prive di una responsabilità definita. Facilita lo scambio di informazioni, anticipa le criticità e riduce i colli di bottiglia, senza stravolgere il lavoro delle persone."),
 ("<p class=\"nin\">Un'azienda AI First può ottenere grandi risultati.</p>","<p class=\"nin\">L'impatto sulle performance aziendali.</p>")]:
    assert body.count(_a)==1,_a; body=body.replace(_a,_b)
# Palette della sezione «Cos'è l'AI First?» (Fabio, 2026-12-14: la carta chiara stacca troppo dalla hero), scelta dalla barra
MPAL=[('Attuale','mpl mw1')]  # Fabio ha scelto «Quasi bianco» (2026-12-14); le altre palette sono state tolte
# (2026-12-14) le palette scure provate qui ora sono su «Perché Dmood Intelligence»
_i=body.index('<div class="slot fx" data-n="Il modello AI First">');_j=body.index('<div class="slot',_i+10)
_ms=body[_i:_j];_ms=_ms[_ms.index('>')+1:_ms.rindex('</div>')]
assert _ms.count('<section class="sec paper ">')==1
body=body[:_i]+'<div class="slot" data-s="modello" data-n="Cos\'è l\'AI First?">'+''.join(f'<div class="alt{" on" if k==0 else ""}" data-a="{k+1}">'+(_ms if not c else _ms.replace('<section class="sec paper ">',f'<section class="sec mp {c}"><div class="mpg"></div>'))+'</div>' for k,(_,c) in enumerate(MPAL))+'</div>'+body[_j:]
# «Cos'è l'AI First?» più snella: 5 alternative (Fabio, 2026-12-14 21:13)
MX={'__name__':'mx'};exec(open(os.path.join(OUT,'..','modello-snello','build.py')).read(),MX)
_a=body.index('<div class="slot" data-s="modello"');_b=body.index('</section></div>',_a)+len('</section></div>')
body=body[:_b]+''.join(f'<div class="alt" data-a="{k+2}">{h}</div>' for k,(_,h) in enumerate(MX['ALTS']))+body[_b:]
MPAL=MPAL+[(n,None) for n,_ in MX['ALTS']]
# «Cos'è l'AI First?» quattro versioni dall'attuale (Fabio, 2026-12-15 10:07)
MQ={'__name__':'mq'};exec(open(os.path.join(OUT,'..','modello-quattro','build.py')).read(),MQ)
_a=body.index('<div class="slot" data-s="modello"');_s0=body.index('<section',_a);_s1=body.index('</section>',_s0)+len('</section>')
_mq,_nc=MQ['make'](body[_s0:_s1]);assert _nc==2,_nc
_b=body.index('<div class="slot',_a+10);_b=body.rindex('</div>',_a,_b)
body=body[:_b]+''.join(f'<div class="alt" data-a="{len(MPAL)+k+1}">{h}</div>' for k,(_,h) in enumerate(_mq))+body[_b:]
MPAL=MPAL+[(n,None) for n,_ in _mq]
# Copy «Come operiamo» (Fabio, 2026-12-15 11:59)
MC={'__name__':'mc'};exec(open(os.path.join(OUT,'..','modello-copy','build.py')).read(),MC)
_a=body.index('<div class="slot" data-s="modello"');_b=body.index('<div class="slot',_a+10)
body=body[:_a]+MC['apply'](body[_a:_b])+body[_b:]
# Prova (Fabio, 2026-12-16 16:12): box micro/macro con titolo più parlante e senza descrizione = copia della 10
_a=body.index('<div class="slot" data-s="modello"');_b=body.index('<div class="slot',_a+10);_sl=body[_a:_b]
_m=re.search(r'<div class="alt[^"]*" data-a="10">',_sl);_e=MC['_blk'](_sl,_m.start());_h=_sl[_m.end():_e-6]
_h=_h.replace('<h3>'+MC['MI']['h3']+'</h3><p class="txt s">'+MC['MI']['txt']+'</p>','<h3 class="mq-t2">Forniamo alle persone strumenti AI sicuri e integrati con i sistemi aziendali.</h3>',1)
_h=_h.replace('<h3>'+MC['MA']['h3']+'</h3><p class="txt s">'+MC['MA']['txt']+'</p>','<h3 class="mq-t2">Connettiamo i dipartimenti e automatizziamo le attività di coordinamento.</h3>',1)
assert _h.count('mq-t2')==2
_h=_h.replace('<section class="','<section class="mqt2 ',1).replace('Ambiti di applicazione</p>',"Esempi di casi d'uso</p>")
for _o,_n in zip(MC['MI']['li']+MC['MA']['li'],["Analisi e sintesi di documenti e contratti","Redazione di report, email e presentazioni","Ricerca nelle procedure e nella documentazione interna",
  "Passaggio degli ordini tra commerciale e logistica","Report periodici consolidati per la direzione","Solleciti e verifiche tra amministrazione e fornitori"]):
    assert _h.count('<li>'+_o+'</li>')==1,_o;_h=_h.replace('<li>'+_o+'</li>','<li>'+_n+'</li>')
_z=body.rindex('</div>',_a,_b)
body=body[:_z]+f'<div class="alt" data-a="{len(MPAL)+1}">{_h}</div>'+body[_z:]
MPAL=MPAL+[('Titoli parlanti, senza descrizione',None)]
css+='.mq-t2{max-width:16em}html body .mqt2 h3.mq-t2{font-size:clamp(26px,2.3vw,34px)!important;line-height:1.1!important;letter-spacing:-.025em;margin-bottom:0!important}html body .mqt2 .mq-al{margin-top:clamp(24px,2.4vw,32px)!important;padding-top:0!important}html body .mqt2 .mq-h{justify-content:flex-start}'
MPCSS="""
.mp{--ink:#EEF2EA;--mute:#9A9C99;--line:rgba(238,242,234,.12);color:var(--ink);position:relative;overflow:hidden}
.mp>.w{position:relative;z-index:1}
.mp :is(.lv,.nb.sgb2){background:var(--mc)!important;color:var(--ink)!important;box-shadow:inset 0 0 0 1px var(--mf,rgba(238,242,234,.1))!important}
.mp .ic{background:var(--mi)!important;color:var(--lime)!important}
.mp .txt,.mp .src{color:var(--mute)!important}
.mp .sgb2 .ni{border-color:rgba(238,242,234,.14)!important}
main .mp :is(.hd)>.lab,main .mp>.w>.lab,.mp .blk{color:var(--ml,#8A8C88)!important}
.mp .lv .lab,.mp .nb .lab{color:var(--ml,#8A8C88)!important}
.mpg{display:none}
.mp2{background:#1E2123!important;--mc:#1E2123;--mi:#2E3235;--mf:rgba(238,242,234,.08)}
.mp3{background:linear-gradient(180deg,#1E2123 0%,#18221C 55%,#0E1A12 100%)!important;--mc:rgba(238,242,234,.075);--mi:#24382A;--mute:#93A396;--ml:#7E9C85}
.mp4{background:#292C2F!important;--mc:#2A2D30;--mi:#3A3E42;--mf:rgba(238,242,234,.06)}
.mp5{background:#1E2123!important;--mc:rgba(40,44,46,.62);--mi:#33383B}
.mp5 .mpg{display:block;position:absolute;width:56vw;height:56vw;right:-14vw;top:-28vw;border-radius:50%;background:#2C4A2E;opacity:.4;filter:blur(120px);pointer-events:none}
.mp5 :is(.lv,.nb.sgb2){backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)}
.mp6{background:#D9DAD4!important;--ink:#121314;--mute:#55574F;--mc:#E6E7E2;--mi:#121314;--mf:rgba(18,19,20,.08);--ml:#6E706A;--line:rgba(18,19,20,.12)}
.mp6 .sgb2 .ni{border-color:rgba(18,19,20,.14)!important}
.mpl{--ink:#121314;--mute:#55574F;--mi:#121314;--ml:#7A7C76;--line:rgba(18,19,20,.12)}
.mpl .sgb2 .ni{border-color:rgba(18,19,20,.14)!important}
.mw1{background:#F3F1EB!important}
[data-s=modello] .mp.noic .ic{background:none!important;box-shadow:none!important;width:36px;height:36px;padding:0;border-radius:0;display:block;color:#121314!important}
[data-s=modello] .mp.noic .ic svg{width:36px!important;height:36px!important;display:block}
[data-s=modello] .mp.noic.icg .ic{color:#2E7D3A!important}
.mw2{background:#E8EBE6!important;--ml:#6F8072}.mw3{background:#EBEAE5!important}
[data-s=modello] .mp.mpl :is(.lv,.nb.sgb2){background:transparent!important;box-shadow:inset 0 0 0 1px rgba(18,19,20,.14)!important}
/* Card a filetto come in Dmood Intelligence (Fabio, 2026-12-14): stesso sfondo della sezione + bordino */
[data-s=modello] .mp :is(.lv,.nb.sgb2){background:transparent!important;box-shadow:inset 0 0 0 1px rgba(238,242,234,.12)!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important}
[data-s=modello] .mp6 :is(.lv,.nb.sgb2),[data-s=modello] .paper :is(.lv,.nb.sgb2){background:transparent!important;box-shadow:inset 0 0 0 1px rgba(18,19,20,.14)!important}
"""
# Ritocchi di Fabio (commenti, 2026-12-14): verbi al presente nei benefici, titolo Intelligence su tre righe
for _a,_b in [('<h3>Amplificare le capacità delle persone.</h3>','<h3>Amplifica le capacità delle persone.</h3>'),('<h3>Connettere il lavoro dei dipartimenti.</h3>','<h3>Connette il lavoro dei dipartimenti.</h3>')]:
    assert body.count(_a)>=1,_a; body=body.replace(_a,_b)
assert body.count("L'infrastruttura che porta l'AI oltre la dimensione individuale.")>=1
body=body.replace("L'infrastruttura che porta l'AI oltre la dimensione individuale.","L'infrastruttura che<br>porta l'AI oltre la<br>dimensione individuale.")
# Loghi clienti dal sito attuale developermood.com (Fabio, 2026-12-14), versioni bianche in loghi/
LOGHI=[('siae','SIAE',1.1),('mic','Ministero della Cultura',1.0),('eiis','EIIS',1.0),('danjohn','Dan John',.5),('pe-learning','Pe-Learning',1.0),('ales','ALES',.95),('comunico','Comunico',.7),('samnium','Samnium Innovation Hub',1.0)]
_lg=lambda: ''.join(f'<span class="lgo"><img src="loghi/{f}.png" alt="{n}" style="--k:{k}" loading="lazy"></span>' for f,n,k in LOGHI)
body=_re.sub(r'(<span>Logo cliente</span>)+',lambda m:_lg()+_lg().replace('alt="','aria-hidden="true" alt="'),body)
_it=iter(LOGHI)
body=_re.sub(r'<div class="lg rv">Logo cliente</div>',lambda m:(lambda t:f'<div class="lg rv"><img src="loghi/{t[0]}.png" alt="{t[1]}" style="--k:{t[2]}" loading="lazy"></div>')(next(_it)),body)
body=body.replace('Segnaposto: loghi autorizzati e case study da inserire','Segnaposto: case study da inserire')
meta=json.loads(SF['META']);meta.pop('intelligence',None)
# Copy nuovo di «Perché Dmood Intelligence» (Fabio, 2026-12-15 15:09): perche-copy/build.py
_PC={'__name__':'pc'};exec(open(os.path.join(OUT,'..','perche-copy','build.py')).read(),_PC)
_pv1=PQ['V1'];PQ['V1']=lambda: _PC['apply'](_pv1(),PQ['ico'])
PQP=[('Verde (attuale)',''),('Grafite continua','pq2'),('Sfumata dal verde','pq3'),('Grafite chiara','pq4'),('Alone che continua','pq5')]
_i=body.index('<div class="slot" data-s="perche"');_j=body.index('<div class="slot',_i+10)
_v=PQ['V1']();assert _v.count('<section class="sec night pq ">')==1
body=body[:_i]+'<div class="slot" data-s="perche" data-n="Perché Dmood Intelligence">'+''.join(f'<div class="alt{" on" if k==0 else ""}" data-a="{k+1}">'+(_v if not c else _v.replace('<section class="sec night pq ">',f'<section class="sec night pq {c}"><div class="mpg"></div>'))+'</div>' for k,(_,c) in enumerate(PQP))+'</div>'+body[_j:]
meta['perche']={'n':'Perché Dmood Intelligence','a':[x for x,_ in PQP]}
# Titolo Perché (Fabio, 2026-12-14 16:28)
body=body.replace("<h2>Perché non usare direttamente i provider?</h2>","<h2>Perché non usiamo direttamente i provider?</h2>")
meta={'modello':{'n':"Cos'è l'AI First?",'a':[x for x,_ in MPAL]},'intelligence':{'n':'Dmood Intelligence','a':[x for _,x in INTEL]},**meta}
# Hero: 20 alternative (Fabio, 2026-12-15 11:10), 1 = attuale
HV={'__name__':'hv'};exec(open(os.path.join(OUT,'..','hero-venti','build.py')).read(),HV)
_i=body.index('<div class="slot fx" data-n="Hero">');_j=body.index('<div class="slot',_i+10)
_cur=body[_i+len('<div class="slot fx" data-n="Hero">'):body.rindex('</div>',_i,_j)]
_hv=[('Attuale',_cur)]+HV['make'](_cur)
# Hero su iPhone (Fabio, 2026-12-21 23:35 «non mi fa impazzire»): 6 versioni della 10 che cambiano solo su mobile (alternative 23-28)
_h10=_hv[9][1];assert 'class="hero hv hv10 "' in _h10
_HM=['Mobile · compatta con i tre punti','Mobile · etichette sotto il titolo','Mobile · centrata con alone','Mobile · schede scorrevoli','Mobile · titolo a metà schermo','Mobile · tre colonne piccole']
_hv=_hv+[(n,_h10.replace('class="hero hv hv10 "',f'class="hero hv hv10 hm hm{k+1} "',1)) for k,n in enumerate(_HM)]
# Hero 22 con il design system Dmood (Fabio, 2026-12-23): fondo grafite, alone verde spento in basso a destra, grana, titoli Dmood
_h22=_hv[21][1];assert 'class="hero hv hv22 "' in _h22 and '<div class="w g hero-in">' in _h22
_hv=_hv+[('Stile developermood con design Dmood',_h22.replace('class="hero hv hv22 "','class="hero hv hv22 hvdm "',1).replace('<div class="w g hero-in">','<div class="hvdm-a" aria-hidden="true"><i></i><i></i></div><div class="hvdm-g" aria-hidden="true"></div><div class="w g hero-in">',1))]
_h9=_hv[8][1];assert 'class="hero hv hv9 "' in _h9 and '<div class="bl b1"></div><div class="bl b2"></div><div class="grain"></div>' in _h9
# Fabio 2026-12-23: «con indice ma con lo stile developermood» (alt 30)
_hv=_hv+[('Con indice, stile developermood',_h9.replace('class="hero hv hv9 "','class="hero hv hv22 hv9x "',1).replace('<div class="bl b1"></div><div class="bl b2"></div><div class="grain"></div>','',1).replace('<div class="w g hero-in"><h1','<div class="w g hero-in"><p class="hv-ey c-12 fi"><i></i><span class="hv-ty" data-t="AI FIRST"></span><b class="hv-ca">|</b></p><h1',1).replace(' →</a></div></div>','<i class="hv-ar" aria-hidden="true">↗</i></a></div></div>',1))]
# Fabio 2026-12-23 15:40: hero più pulita (alt 31): un solo pulsante, menu senza pillola, indice con i soli nomi
_hv=_hv+[('Con indice, pulita',_hv[29][1].replace('class="hero hv hv22 hv9x "','class="hero hv hv22 hv9x hv9c "',1))]
HVDM=r"""
html body section.hero.hv22.hv9c ol.hv-ix.hv-ix{display:none!important}/* Fabio 2026-12-23 16:01: via i tre punti */
html body .hero.hv9c .hv-ix{border-top:0!important;margin-top:clamp(40px,4.5vw,64px);display:flex!important;gap:clamp(24px,3vw,48px)}
html body .hero.hv9c .hv-ix li{padding:0!important;border:0!important;display:flex!important;gap:10px;align-items:baseline}
html body .hero.hv9c .hv-ix span{font-size:13px}html body .hero.hv9c .hv-ix b{font-size:13px;color:rgba(238,242,234,.72)}
html body .hero.hv9c .acts .btn-dk{display:none!important}
html.dms body .hero.hv9c .nv nav .btn:not(.z1):not(.z2):not(.z3){background:transparent!important;color:#EEF2EA!important;padding:0!important;min-height:0!important;box-shadow:none!important;font-size:13px;text-transform:uppercase;letter-spacing:.03em}
html.dms body .hero.hv9c .nv nav .btn:not(.z1):not(.z2):not(.z3)::after{width:auto!important;height:auto!important;background:transparent!important;color:#8EFF01!important;margin-left:-6px}
@media(max-width:860px){html body .hero.hv9c .hv-ix{flex-wrap:wrap;gap:8px 18px}html body .hero.hv9c .hv-ix span,html body .hero.hv9c .hv-ix b{font-size:12px}}

html body .hero.hv9x .hv-ix{margin-top:clamp(48px,6vw,88px);border-top-color:rgba(238,242,234,.18)}
html body .hero.hv9x .hv-ix li{padding-top:20px}
html body .hero.hv9x .hv-ix span{font-size:13px;font-weight:500;letter-spacing:.04em}
html body .hero.hv9x .hv-ix b{font-size:13px;font-weight:500;letter-spacing:.04em;text-transform:uppercase;color:#EEF2EA}
html body .hero.hv9x .hv-ix p{font-size:15px;color:#8E918C;max-width:34ch}
html body .hero.hv9x .acts{margin-top:clamp(40px,4vw,56px)}
html.nr body .hero.hv22.hv9x,html body .hero.hv22.hv9x{min-height:0!important;justify-content:flex-start!important;padding:calc(var(--sec) * 1.7 + 72px) 0 var(--sec)!important}
html body .hero.hv9x .hv-ix li{align-content:start}
@media(max-width:860px){html.nr body .hero.hv22.hv9x,html body .hero.hv22.hv9x{min-height:0!important;padding:calc(var(--sec) * 1.5 + 64px) 0 var(--sec)!important;justify-content:flex-start!important}html body .hero.hv9x .hv-ix{margin-top:40px}}

html body .hero.hv22.hvdm{background:#0B0C0D!important;position:relative;overflow:hidden}
.hvdm-a,.hvdm-g{position:absolute;inset:0;pointer-events:none;z-index:0}
.hvdm-a i{position:absolute;border-radius:50%;filter:blur(90px)}
.hvdm-a i:first-child{width:70vw;height:70vw;right:-22vw;bottom:-38vw;background:radial-gradient(closest-side,rgba(44,74,46,.62),transparent 72%);animation:hvdmA 18s ease-in-out infinite alternate}
.hvdm-a i:last-child{width:46vw;height:46vw;left:-14vw;top:-22vw;background:radial-gradient(closest-side,rgba(58,63,66,.36),transparent 72%)}
@keyframes hvdmA{to{transform:translate(-5vw,-3vw) scale(1.08)}}
.hvdm-g{opacity:.16;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
html body .hero.hvdm .nv{z-index:3}html body .hero.hvdm .hero-in{z-index:2}
html body .hero.hvdm h1{font-weight:640!important;letter-spacing:-.04em!important}
html body .hero.hvdm .hv-ey{color:rgba(238,242,234,.72)}
@media(prefers-reduced-motion:reduce){.hvdm-a i{animation:none}}
html.dms body:has(.slot[data-s=hero] .alt.on .hvdm) main section.night{background:#0B0C0D!important}
"""
HMCSS=r"""@media(max-width:860px){
html body .hero.hv10.hm{min-height:auto!important;padding-top:118px!important;padding-bottom:44px!important;justify-content:flex-start!important}
html body .hm .hv-bar>div:not(.acts) p{font-size:15px;line-height:1.45;margin:0}
html body .hm1 .hv-bar>div:not(.acts),html body .hm4 .hv-bar>div:not(.acts),html body .hm6 .hv-bar>div:not(.acts){display:block!important}
html body .hm1 .hv-bar{display:flex!important;flex-direction:column;gap:0;border-top:0!important}
html body .hm1 .hv-bar>div:not(.acts){padding:14px 0;border-top:1px solid rgba(238,242,234,.12)}html body .hm1 .hv-bar>div:not(.acts) span{display:block;font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:#8EFF01;margin-bottom:6px}
html body .hm1 .hv-bar .acts{order:-1;margin:0 0 24px;display:flex;justify-content:flex-start;align-self:flex-start}html body .hm4 .hv-bar{align-items:stretch}
html body .hm .hv-bar .hl{display:inline;white-space:normal!important}html body .hm .hero-in>*{min-width:0;max-width:100%}html body .hm .hv-bar>div:not(.acts){margin:0!important;grid-column:auto!important}html body .hm .hv-bar>div:not(.acts) p{white-space:normal!important}html body .hm .hv-bar .hl::after{content:" "}
html body .hm2 .hv-bar{display:flex!important;flex-wrap:wrap;gap:8px;border-top:0!important}
html body .hm2 .hv-bar>div:not(.acts){display:inline-flex!important;padding:0 14px;height:36px;align-items:center;border:1px solid rgba(238,242,234,.18);border-radius:999px}
html body .hm2 .hv-bar>div:not(.acts) p{display:none}html body .hm2 .hv-bar>div:not(.acts) span{font-size:13px;color:#C9CCC6}
html body .hm2 .hv-bar .acts{flex-basis:100%;margin-top:16px}
html body .hero.hv10.hm3{min-height:78svh!important;justify-content:center!important;text-align:center;padding-top:96px!important}
html body .hm3 h1{text-align:center}html body .hm3 .hv-bar{justify-content:center;border-top:0!important}html body .hm3 .acts{justify-content:center;display:flex}
html body .hm3 .b1{left:50%!important;top:55%!important;transform:translate(-50%,-50%) scale(1.5)!important;opacity:.9!important}
html body .hm4 .hv-bar{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin:0 -20px;padding:0 20px 4px;border-top:0!important;scrollbar-width:none}
html body .hm4 .hv-bar::-webkit-scrollbar{display:none}
html body .hm4 .hv-bar>div:not(.acts){flex:0 0 78%;scroll-snap-align:start;padding:18px;border:1px solid rgba(238,242,234,.14);border-radius:20px;background:rgba(11,12,13,.35)}
html body .hm4 .hv-bar>div:not(.acts) span{display:block;font-size:13px;font-weight:600;color:#EEF2EA;margin-bottom:8px}
html body .hm4 .hv-bar .acts{order:-1;flex:0 0 100%;margin:0 0 8px}
html body .hm4 .hv-bar{flex-wrap:wrap}html body .hm4 .hv-bar{flex-wrap:nowrap}html body .hm4 .hero-in{row-gap:20px!important}
html body .hm4 .hv-bar .acts{display:none}html body .hm4 h1{margin-bottom:0}
html body .hm4 .hero-in::after{content:"";display:none}
html body .hero.hv10.hm5{min-height:72svh!important;justify-content:center!important;padding-top:96px!important;position:relative}
html body .hero.hv10.hm5::after{content:"";position:absolute;left:50%;bottom:20px;width:1px;height:44px;background:linear-gradient(#8EFF01,transparent);animation:hm5 2s ease-in-out infinite}
@keyframes hm5{0%{transform:scaleY(0);transform-origin:top}50%{transform:scaleY(1);transform-origin:top}51%{transform-origin:bottom}100%{transform:scaleY(0);transform-origin:bottom}}
html body .hm6 h1{font-size:44px!important}
html body .hm6 .hv-bar{display:grid!important;grid-template-columns:repeat(3,1fr);gap:10px;border-top:1px solid rgba(238,242,234,.14)!important;padding-top:16px!important}
html body .hm6 .hv-bar>div:not(.acts) p{display:none}html body .hm6 .hv-bar>div:not(.acts) span{font-size:13px;color:#C9CCC6}
html body .hm6 .hv-bar>div:not(.acts)::before{content:"";display:block;width:6px;height:6px;border-radius:50%;background:#8EFF01;margin-bottom:10px}
html body .hm6 .hv-bar .acts{grid-column:1/-1;margin-top:12px}
}"""
body=body[:_i]+'<div class="slot" data-s="hero" data-n="Hero">'+''.join(f'<div class="alt{" on" if k==0 else ""}" data-a="{k+1}">{h}</div>' for k,(_,h) in enumerate(_hv))+'</div>'+body[_j:]
meta={'hero':{'n':'Hero','a':[n for n,_ in _hv]},**meta}
# Formazione e adozione: 20 layout (Fabio, 2026-12-15 15:31), alternative 4-23 dello slot adozione
AV={'__name__':'av'};exec(open(os.path.join(OUT,'..','adozione-venti','build.py')).read(),AV)
_avs=AV['make'](PQ['ico'])
_i=body.index('<div class="slot" data-s="adozione"');_j=body.index('<div class="slot',_i+10);assert body[_j-6:_j]=='</div>'
_n0=len(meta['adozione']['a'])
body=body[:_j-6]+''.join(f'<div class="alt" data-a="{_n0+k+1}">{h}</div>' for k,(_,h) in enumerate(_avs))+body[_j-6:]
_i=body.index('<div class="slot" data-s="adozione"');_j=body.index('<div class="slot',_i+10)
body=body[:_i]+body[_i:_j].replace('class="sec night','class="sec paper')+body[_j:]
meta['adozione']={**meta['adozione'],'n':'Formazione e adozione','a':meta['adozione']['a']+[n for n,_ in _avs]}
css+=AV['CSS'];JS_AV=AV['JS']
# Team / Il modello operativo: nuove proposte (Fabio, 2026-12-16 15:40), alternative 4-15
TP={'__name__':'tp'};exec(open(os.path.join(OUT,'..','team-proposte','build.py')).read(),TP)
_tps=TP['make'](PQ['ico'])
_i=body.index('<div class="slot" data-s="operativo"');_j=body.index('<div class="slot',_i+10);assert body[_j-6:_j]=='</div>'
_n0=len(meta['operativo']['a'])
body=body[:_j-6]+''.join(f'<div class="alt" data-a="{_n0+k+1}">{h}</div>' for k,(_,h) in enumerate(_tps))+body[_j-6:]
meta['operativo']={**meta['operativo'],'a':meta['operativo']['a']+[n for n,_ in _tps]}
css+=TP['CSS'];JS_AV+='\n'+TP['JS']
JS_AV+='\n'+_PC.get('JS','')
# Intelligence (Fabio, 2026-12-16 15:45): al passaggio su un modulo gli altri vanno a 0.2; nel Bento il modulo stretto si allarga
css+="""@media (hover:hover) and (min-width:861px){
html body .slot[data-s=intelligence] .ma .cd{transition:opacity .5s ease,flex-basis .85s cubic-bezier(.45,0,.15,1),transform .6s cubic-bezier(.2,.7,.2,1),box-shadow .6s!important}
.slot[data-s=intelligence] .ma:has(.cd:hover) .cd:not(:hover){opacity:.2}
.slot[data-s=intelligence] .L7{display:flex;flex-wrap:wrap}
.slot[data-s=intelligence] .L7 .cd{flex:0 0 calc(58.333% - var(--gut)/2);min-width:0}
.slot[data-s=intelligence] .L7 .k1,.slot[data-s=intelligence] .L7 .k2{flex-basis:calc(41.667% - var(--gut)/2)}
.slot[data-s=intelligence] .L7:has(.k1:hover) .k0,.slot[data-s=intelligence] .L7:has(.k2:hover) .k3{flex-basis:calc(41.667% - var(--gut)/2)}
.slot[data-s=intelligence] .L7:has(.k1:hover) .k1,.slot[data-s=intelligence] .L7:has(.k2:hover) .k2{flex-basis:calc(58.333% - var(--gut)/2)}
.slot[data-s=intelligence] .L7.sw .k0,.slot[data-s=intelligence] .L7.sw .k3{flex-basis:calc(41.667% - var(--gut)/2)!important}
.slot[data-s=intelligence] .L7.sw .k1,.slot[data-s=intelligence] .L7.sw .k2{flex-basis:calc(58.333% - var(--gut)/2)!important}
html body .slot[data-s=intelligence] .L7.nt .cd{transition:none!important}
.slot[data-s=intelligence] .L7 .cd{overflow:hidden}
}"""
# altezza delle righe del Bento bloccata sul massimo dei due stati (stretto/largo), così allargando non scatta
JS_AV+=r'''
(function(){var mq=matchMedia('(hover:hover) and (min-width:861px)'),W=0;
function lock(L){var cs=[].slice.call(L.querySelectorAll(':scope>.cd'));cs.forEach(function(c){c.style.height=''});if(!mq.matches||!L.offsetParent)return;
 L.classList.add('nt');var h={};function m(){cs.forEach(function(c,i){var r=i<2?0:1;h[r]=Math.max(h[r]||0,c.getBoundingClientRect().height)})}
 m();L.classList.add('sw');m();L.classList.remove('sw');cs.forEach(function(c,i){c.style.height=Math.ceil(h[i<2?0:1])+'px'});void L.offsetWidth;L.classList.remove('nt');L._w=innerWidth}
document.addEventListener('mouseover',function(e){var L=e.target.closest&&e.target.closest('.slot[data-s=intelligence] .L7');if(L&&L._w!==innerWidth)lock(L)});
addEventListener('resize',function(){document.querySelectorAll('.slot[data-s=intelligence] .L7').forEach(function(L){L._w=0;L.querySelectorAll(':scope>.cd').forEach(function(c){c.style.height=''})})});
})();
'''

# Versioni mobile (Fabio, 2026-12-15 15:36): mobile-std/build.py, scelta dalla barra (icona telefono)
MS={'__name__':'ms'};exec(open(os.path.join(OUT,'..','mobile-std','build.py')).read(),MS);css+=MS['CSS'];JS_AV+='\n'+MS['JS']
JS=SF['JS'].replace(SF['META'],json.dumps(meta,ensure_ascii=False))
js_all=g['js']
seq=js_all[js_all.index("const D=[")-80:]
seq=seq[seq.index("{const motion"):]
JS+="\n"+open(os.path.join(IV,'engine.js')).read()
JS=JS.replace("querySelectorAll('.seq,.fw')","querySelectorAll('.seq,.fw,.rwf')")
JS+="\n"+_RW['JS']
JS=JS.replace("querySelectorAll('.seq,.fw,.rwf')","querySelectorAll('.seq,.fw,.rwf,.acx')")
JS=JS.replace("querySelectorAll('.seq,.fw,.rwf,.acx')","querySelectorAll('.seq,.fw,.rwf,.acx,.agx')")
JS+="\nwindow.AGV="+json.dumps([{k:x[k] for k in ('n','ts','h')} for x in _AG['AGV']],ensure_ascii=False)+";\n"+_AG['JS']
JS+="\nwindow.ACV="+json.dumps([{k:x[k] for k in ('n','ts','h')} for x in _AC['ACV']],ensure_ascii=False)+";\n"+_AC['JS']
_o5="const paint=()=>{if(!cur)return;const s=cur;const k=s.dataset.s;"
assert _o5 in JS
JS=JS.replace(_o5,_o5+"const _ab=document.getElementById('acb');if(_ab)_ab.style.display=k==='intelligence'?'':'none';")
JS+="""
(function(){const ab=document.getElementById('acb');if(!ab)return;const N=window.ACV;const lb=ab.querySelector('b'),bx=ab.querySelector('.acn');let v=1,saved=0;
const pt=()=>{lb.textContent='AI Connect · '+v+' '+N[v-1].n;bx.querySelectorAll('button').forEach(b=>{b.classList.toggle('on',+b.dataset.v===v);b.classList.toggle('lk',+b.dataset.v===saved)});ab.querySelector('.acok').textContent=saved===v?'✓ Scelta':'Scegli questa'};
bx.innerHTML=N.map((_,i)=>`<button type="button" data-v="${i+1}">${i+1}</button>`).join('');
bx.onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;v=+b.dataset.v;acSet(v);pt()};
ab.querySelector('.acok').onclick=async()=>{saved=saved===v?0:v;pt();try{const db=typeof claude!=='undefined'&&await claude.use('db');if(db)await db.doc('sito-finale/aiconnect').set({scelta:saved,nome:saved?N[saved-1].n:'',aggiornato:new Date().toISOString()})}catch(e){}};
(async()=>{try{const db=typeof claude!=='undefined'&&await claude.use('db');if(!db)return;const sn=await db.doc('sito-finale/aiconnect').get();if(sn&&sn.exists){const d=sn.data();if(d.scelta&&d.scelta<=N.length){saved=v=+d.scelta;acSet(v)}}}catch(e){}pt()})();pt()})();
"""

_o="s.querySelectorAll('.alt.on .rv').forEach(r=>r.classList.add('in'));"
assert _o in JS
JS=JS.replace(_o,_o+"window.ivShow&&ivShow(s.querySelector('.alt.on'));")
_o2="if(n>=1&&n<=3)show(cur.dataset.s,n)"
assert _o2 in JS
_o4="if(d.scelta)show(keys[i],+d.scelta)"
assert _o4 in JS
JS=JS.replace(_o4,"if(d.scelta&&+d.scelta<=META[keys[i]].a.length)show(keys[i],+d.scelta)")
JS=JS.replace(_o2,"if(n>=1&&n<=META[cur.dataset.s].a.length)show(cur.dataset.s,n)")
_o3="op.innerHTML=META[k].a.map((n,j)=>`<button type=\"button\" data-a=\"${j+1}\" class=\"${a===j+1?'on':''}\">${j+1} · ${n}</button>`).join('');"
_o3=_o3.replace('\\"','"')
assert _o3 in JS,'op'
JS=JS.replace(_o3,"const many=META[k].a.length>3;op.classList.toggle('many',many);if(many)nmB.textContent=s.dataset.n+' · '+a+' '+META[k].a[a-1];"+_o3.replace("${j+1} · ${n}","${many?j+1:(j+1)+' · '+n}"))
JS=JS.replace("aiflow-v1/","sito-finale-x/")
css+=".ma .cd{min-height:560px}"
DARK="""
/* Fabio 2026-12-14: moduli più scuri, verdone e gradazioni scure */
body.vd .night .dk2 .cd{background:#12231A!important}
body.vd .night .dk2 .scr{background:#0B1610!important;box-shadow:inset 0 0 0 1px rgba(238,242,234,.06)!important}
body.vd .night .dk2 :is(.stp,.ev,.ho,.agm,.frow){background:#162A1E!important;border-color:#203828!important}
body.vd .night .dk2 :is(.ho u,.br div,.fh .nb){background:#203828!important}
body.vd .night .dk2 .cd .ic{background:#1B3123!important}
body.vd .night .dk2 .pill{border-color:rgba(238,242,234,.16)}
body.vd .night .dk2 .fp{border-color:#182E20}
"""
css+=DARK
MOB="""
/* Fabio 2026-12-14 (mobile): niente zoom né scorrimento laterale; titoli più grandi */
html{overflow-x:hidden;overscroll-behavior:none;touch-action:pan-y;-webkit-text-size-adjust:100%}
body{overscroll-behavior:none}
@media(max-width:860px){:root{--t-d:54px;--t-2:44px}
.cls2 h2{font-size:50px}
.cdn h3{font-size:32px}
.stk h3,.lv h3{font-size:30px!important}
.nin{font-size:26px}}
@media(max-width:380px){:root{--t-d:48px;--t-2:40px}}
"""
css+=MOB
V2="""
/* Palette 5 «Filetto» + layout 2 «Nome e frase» (Fabio 2026-12-14) */
body.vd section.ic4s.pal{background:#0E1A12!important}
body.vd section.ic4s.pal .dk2 .cd{background:#0E1A12!important;box-shadow:inset 0 0 0 1px rgba(238,242,234,.12)!important}
body.vd section.ic4s.pal .dk2 .scr{background:#12231A!important}
body.vd section.ic4s.pal .dk2 :is(.stp,.ev,.ho,.agm,.frow){background:#18301F!important;border-color:#22402B!important}
body.vd section.ic4s.pal .dk2 :is(.ho u,.br div,.fh .nb){background:#22402B!important}
body.vd section.ic4s.pal .dk2 .fp{border-color:#22402B}
section.ic4s .cdh{align-items:flex-start;flex-wrap:nowrap!important;margin-bottom:32px}
section.ic4s .nl{margin:0;font-size:clamp(28px,2.6vw,40px);font-weight:600;letter-spacing:-.04em;line-height:1.12;color:#A3B5A6;max-width:15em}
section.ic4s .nl b{color:#EEF2EA;font-weight:600}
section.ic4s .rb{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;border:1px solid rgba(238,242,234,.2);flex:none;margin-top:2px}
section.ic4s .rb svg{width:16px;height:16px}
section.ic4s .rb:hover{border-color:var(--lime);color:var(--lime)}
section.ic4s .fh .nb{margin-top:0!important}
@media(max-width:860px){section.ic4s .nl{font-size:28px}section.ic4s .cdh{gap:16px}section.ic4s .rb{width:40px;height:40px}}
"""
css+=V2

LOGHICSS="""
/* Loghi clienti (Fabio 2026-12-14) */
.mqi{align-items:center}.mqi .lgo{display:flex;align-items:center;opacity:.62}
.lgo img,.lg img{display:block;height:calc(clamp(34px,3vw,46px)*var(--k,1));width:auto}
.lg{border:1px solid var(--line)!important;opacity:1!important}.lg img{opacity:.7;max-width:80%;height:calc(clamp(28px,2.4vw,40px)*var(--k,1))}
"""
css+=LOGHICSS
css+=MPCSS
css+=_AG['CSS']
# Icone chiare fissate su «Grigi · deciso» e titoli mobile più piccoli (Fabio 2026-12-15): mobile-titoli.css
css+=open(os.path.join(OUT,'..','mobile-titoli.css')).read()
css+=open(os.path.join(OUT,'..','titolini-lime.css')).read()
css+=open(os.path.join(OUT,'..','intel-filetto.css')).read()
css+=HV['CSS'];JS+='\n'+HV['JS']
# parola della hero a rotazione tolta (Fabio, 2026-12-23: fissa «le organizzazioni»)
MB={'__name__':'mb'};exec(open(os.path.join(OUT,'..','barra-mini','build.py')).read(),MB);css+=MB['CSS'];JS+='\n'+MB['JS']
_TW={'__name__':'tw'};exec(open(os.path.join(OUT,'..','titoli-duetoni','build.py')).read(),_TW);css+=_TW['CSS'];JS+='\n'+_TW['JS']
css+=_AC['CSS']+'\n.sb .acb{grid-column:1/-1;display:flex;align-items:center;gap:8px;flex-wrap:wrap;border-top:1px solid rgba(255,255,255,.1);padding-top:8px}.sb .acb b{font-size:13px;padding:0 8px;min-width:0;flex:1 1 180px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.sb .acn{display:grid;grid-template-columns:repeat(10,36px);gap:4px}.sb .acn button{padding:7px 0;font-size:13px;position:relative}.sb .acn button.on{background:#F1F1EF;color:#0B0C0D}.sb .acn button.lk::after{content:"";position:absolute;top:3px;right:5px;width:5px;height:5px;border-radius:50%;background:#8EFF01}.sb .acb .acok{padding:7px 12px;font-size:13px}@media(max-width:860px){.sb .acn{grid-template-columns:repeat(10,1fr);width:100%}}\n'
css+="""
body.vd .night.pq:is(.pq2,.pq3,.pq4,.pq5){--line:rgba(238,242,234,.12);--mute:#9A9C99;position:relative;overflow:hidden}
body.vd .night.pq:is(.pq2,.pq3,.pq4,.pq5)>.w{position:relative;z-index:1}
body.vd .night.pq:is(.pq2,.pq3,.pq4,.pq5) :is(.txt,.td){color:#9A9C99}
body.vd .night.pq:is(.pq2,.pq4,.pq5) .lab.c-12{color:#8A8C88!important}
body.vd .night.pq.pq2,body.vd .night.pq.pq5{background:#1E2123!important}
body.vd .night.pq:is(.pq2,.pq5) .ic{background:#2E3235!important}
body.vd .night.pq.pq3{background:linear-gradient(#0E1A12,#1E2123 520px)!important}
body.vd .night.pq.pq3 .ic{background:#2A332D!important}
body.vd .night.pq.pq4{background:#292C2F!important}
body.vd .night.pq.pq4 .ic{background:#3A3E42!important}
.pq5 .mpg{display:block;position:absolute;width:56vw;height:56vw;right:-14vw;top:-28vw;border-radius:50%;background:#2C4A2E;opacity:.4;filter:blur(120px);pointer-events:none}
"""
# Hero che tende al verdone (Fabio, 2026-12-14)
css+="\nbody.vd .hero,.hero{background:#0D1811!important}\n"
css+=_RW['CSS']
css+=open(os.path.join(OUT,'..','intel-venti','engine.css')).read()+'\n.sb .op.many{grid-template-columns:repeat(7,44px)!important;display:grid}@media(max-width:860px){.sb .op.many{grid-template-columns:repeat(7,1fr)!important}}\n'
# Le classi .ln e .bl delle card collidono con le righe del titolo e gli aloni della hero: le limito alle card
for a,b in [('.res span,.ln{','.res span,.scr .ln{'),('\n.bl{list-style','\n.cd .bl{list-style'),('\n.bl li{','\n.cd .bl li{'),('}.bl li::before{','}.cd .bl li::before{'),('}.lg{display:flex','}.log .lg{display:flex'),('}.lg i{','}.log .lg i{'),('}.nb{font-size:12px','}.fh .nb{font-size:12px'),('\n.ok{align-self','\n.cd .ok{align-self')]:
    assert a in css,a; css=css.replace(a,b)
# Barra riducibile a icona (Fabio, 2026-12-14 19:34)
css+="""
.sb .sbm{position:absolute;top:-14px;right:14px;width:32px;height:32px;padding:0!important;border-radius:50%;display:grid;place-items:center;background:#1A2A1F;border:1px solid rgba(255,255,255,.2);color:#EEF2EA;z-index:2;cursor:pointer}
.sb .sbm .mx{display:none}
.sb.min{width:52px!important;height:52px;padding:0!important;left:auto!important;right:16px;transform:none!important;border-radius:50%!important;overflow:visible}
.sb.min>*:not(.sbm){display:none!important}
.sb.min .sbm{position:static;width:52px;height:52px;border:0;background:transparent}
.sb.min .sbm .mn{display:none}.sb.min .sbm .mx{display:inline}
"""
JS+="""
(()=>{const sb=document.getElementById('sb');if(!sb)return;const m=sb.querySelector('.sbm');const set=v=>{sb.classList.toggle('min',v);m.setAttribute('aria-label',v?'Apri la barra':'Riduci la barra');try{localStorage.setItem('sbmin',v?'1':'')}catch(e){}};let v=false;try{v=localStorage.getItem('sbmin')==='1'}catch(e){}set(v);m.onclick=()=>set(!sb.classList.contains('min'))})();
"""
# 20 interventi premium (Fabio, 2026-12-14 17:05), attivabili dalla barra
PZ={'__name__':'pz'};exec(open(os.path.join(OUT,'..','premium-venti','build.py')).read(),PZ)
css+=PZ['CSS']
JS+=PZ['JS']
# Impostazioni a tutto schermo + Nero senza verdi + dark totale (Fabio, 2026-12-14 19:57)
ST={'__name__':'st'};exec(open(os.path.join(OUT,'..','impostazioni','build.py')).read(),ST)
_k="pick();\n(async()=>{try{if(typeof claude==='undefined')throw 0;"
assert JS.count(_k)==1,'pick anchor'
JS=JS.replace(_k,"pick();\nwindow.SF={META,keys,state,shown,show,save:async(k,patch)=>{if(!db)return;const next={...(state[k]||{}),...patch,sezione:META[k].n,aggiornato:new Date().toISOString()};next.nome=next.scelta?META[k].a[next.scelta-1]:'';try{await db.doc('sito-finale/'+k).set(next);state[k]=next}catch(e){}}};\n(async()=>{try{if(typeof claude==='undefined')throw 0;")
css+=ST['DARK']
css+='\n/* Nero: verdi convertiti in neri e grigi (generato) */\n'+ST['nero_css'](css)
css+=ST['CSS']
JS+=ST['JS']
# 10 versioni premium per sezione (Fabio, 2026-12-14 20:43)
PV={'__name__':'pv'};exec(open(os.path.join(OUT,'..','premium-sezioni','build.py')).read(),PV)
css+=PV['CSS']
JS+=PV['JS']
css+=MX['CSS']
css+=MQ['CSS']+MC['CSS']+_PC['CSS'];css+=('/* ritocchi 15/12: titoli più pesanti, mobile senza blocchetti hero e titoli in tinta unica */'
 'html body :is(h1,h2,h3,h4,h5,h6){font-weight:640!important}'
 '@media(max-width:860px){.hv-bar>div:not(.acts){display:none!important}.hv-bar{border-top:0!important;padding-top:0!important}}'
 'html body .nv .brand svg{width:127px!important;height:17px!important}@media(max-width:860px){html body .nv .brand svg{width:94px!important;height:13px!important}}'
 'html body p.nl{font-size:clamp(22px,2.1vw,30px)!important}'
 '@media(max-width:860px){html body .slot h2{font-size:35px!important}html body .slot[data-s=chiusura] h2{font-size:35px!important}html body .hero.hv10{min-height:84svh!important;display:flex!important;flex-direction:column;justify-content:flex-end;padding-bottom:56px!important}html body .hero.hv10 h1,html body .hero.hv22 h1{font-size:50px!important}html body .slot h3{font-size:21px!important}}');JS+='\n'+MQ['JS']
JS+=MX['JS']
JS+='\n'+JS_AV
# Testi adozione (Fabio, 2026-12-14 21:44)
AD={'__name__':'ad'};exec(open(os.path.join(OUT,'..','adozione-testi.py')).read(),AD)
body=AD['apply'](body)
IT={'__name__':'it'};exec(open(os.path.join(OUT,'..','intel-testi.py')).read(),IT)
body=IT['apply'](body)
css+=IT['CSS']
css+='\n.anote b{font-weight:700;margin-right:4px}\n'
html=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>Dmood · Sito finale, scelta delle sezioni</title>
<meta name="claude:search" content="Homepage completa di Dmood dalla hero al footer. Hero, Il modello AI First e Dmood Intelligence con card scure animate (My Agent, AI Flow, AI Connect, AI Governance) sono fissati; per le altre sezioni si confrontano sul posto tre layout e si sceglie dalla barra in basso.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{css}</style></head><body class="vd">
<main>{body}</main>
{SF['G']['FOOT']}
<div class="sb" id="sb"><button type="button" class="sbm" aria-label="Riduci la barra"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path class="mn" d="M6 12h12"/><path class="mx" d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle class="mx" cx="16" cy="7" r="2"/><circle class="mx" cx="10" cy="17" r="2"/></svg></button><div class="nm"><b></b><small></small></div><div class="vt"><button type="button" data-t="nero">Nero</button><button type="button" data-t="vd" class="on">Verdone</button></div><div class="op"></div><div class="ac"><button class="ok" type="button">Scegli questa</button><button class="ntb" type="button">Nota</button></div><textarea rows="2" placeholder="Nota su questa sezione (facoltativa)"></textarea></div>
{ST['HTML']}{MB['HTML']}
{PV['HTML']}
<script>{JS}</script></body></html>'''
html=html.replace('<textarea rows="2" placeholder="Nota su questa sezione','<div class="acb" id="acb" style="display:none"><b></b><div class="acn"></div><button type="button" class="acok">Scegli questa</button></div><textarea rows="2" placeholder="Nota su questa sezione',1)
html=html.replace('<textarea rows="2" placeholder="Nota su questa sezione',PZ['BAR']+'<textarea rows="2" placeholder="Nota su questa sezione',1)
# Nota formazione (Fabio, 2026-12-16 15:56): certificazione ISO 9001 EA37 e fondi interprofessionali
html=html.replace('<b>Formazione finanziata.</b> Il percorso formativo può essere finanziato attraverso i fondi interprofessionali.','<b>Formazione finanziabile.</b> Dmood è certificata ISO 9001 per il settore EA37 ed eroga corsi finanziabili attraverso i fondi interprofessionali. Il percorso formativo può quindi rientrare nei piani di formazione finanziata dell\'azienda.')
# Manifesto Dmood (Fabio, 2026-12-18): voce nel menu + fascia prima della chiusura, apertura a tutto schermo, PDF in manifesto/
MF={'__name__':'mf'};exec(open(os.path.join(OUT,'..','manifesto','build.py')).read(),MF)
# Chiusura (Fabio, 2026-12-18 18:45): dopo il Team la fascia del Manifesto (10 alternative) e solo il footer che si svela; CTA = «Parliamone»
# Il pulsante del manifesto sta solo sotto (niente voce nel menu).
CM={'__name__':'cm'};exec(open(os.path.join(OUT,'..','chiusura-manifesto','build.py')).read(),CM)
_mo=re.search(r'"chiusura": \{"n": "[^"]*", "a": \[[^\]]*\]\}',html).group(0)
html=CM['apply'](html,_mo)
# Fascia del Manifesto, alternative 11-16 (Fabio, 2026-12-23)
CN2={'__name__':'cn2'};exec(open(os.path.join(OUT,'..','chiusura-nuove','build.py')).read(),CN2);_nw=CN2['build'](CM)
_ci=html.index('<div class="slot" data-s="chiusura"');_ce=html.index('</div></main>',_ci)
html=html[:_ce]+''.join(f'<div class="alt" data-a="{11+k}">{b}</div>' for k,(_,b) in enumerate(_nw))+html[_ce:]
_m2=re.search(r'"chiusura": \{"n": "[^"]*", "a": \[([^\]]*)\]\}',html);_names=json.loads('['+_m2.group(1)+']');_names[0]='Scura, titolo e testo'
html=html[:_m2.start()]+json.dumps({'chiusura':{'n':'Manifesto e footer','a':_names+[n for n,_ in _nw]}},ensure_ascii=False)[1:-1]+html[_m2.end():]
html=html.replace('</head>','<style>'+CN2['CSS']+''.join(f'html[data-cm="{11+k}"] .cmf .cm-fv[data-f="2"]{{display:block!important}}' for k in range(len(_nw)))+'</style></head>',1)
html=html.replace('Prenota un assessment →','Parliamone →').replace('Prenota un assessment','Parliamone').replace('<a class="btn" href="#">Prenota</a>','<a class="btn" href="#">Parliamone</a>')
# Clienti (Fabio, 2026-12-18 18:50): via i case study, resta la carrellata dei loghi, sezione più snella (2 versioni: nastro, griglia)
_a=html.index('<div class="slot" data-s="clienti"');_b=html.index('<div class="slot',_a+10);_c=html[_a:_b]
_c=re.sub(r'<div class="g2 cs">.*?</div></div><span class="phn">[^<]*</span>','',_c,flags=re.S)
_c=re.sub(r'<div class="alt" data-a="3">.*$','',_c,flags=re.S)
assert 'case' not in _c and _c.count('data-a=')==2,_c.count('data-a=')
_c=_c.replace('data-n="Clienti e progetti"','data-n="Clienti"').replace('<p class="lab c-12 rv">Clienti e progetti</p>','<p class="lab c-12 rv">Clienti</p>')
_c=re.sub(r'<div class="c-side rv"><p class="txt">Organizzazioni, settori ed esigenze differenti\.[^<]*</p></div>','',_c)
_c=_c.replace('<section class="sec night ">','<section class="sec night cl-sn">')
html=html[:_a]+_c+'</div>'+html[_b:]  # la regex sull'alternativa 3 toglie anche la chiusura dello slot
html=html.replace('"clienti": {"n": "Clienti e progetti", "a": ["Nastro di loghi", "Griglia di loghi", "Case study"]}','"clienti": {"n": "Clienti", "a": ["Nastro di loghi", "Griglia di loghi"]}')
_fix_cl='html body .cl-sn{padding-top:clamp(64px,6vw,96px)!important;padding-bottom:clamp(64px,6vw,96px)!important}html body .cl-sn .mq.blk,html body .cl-sn .lgs.blk{margin-top:clamp(32px,3.5vw,56px)!important}'
# Titoli un filo più pesanti (Fabio, 2026-12-18): 640 sul font variabile, quindi il link a Google Fonts chiede l'intervallo 400..700
html=html.replace('family=Hanken+Grotesk:wght@400;500;600;700','family=Hanken+Grotesk:wght@400..700')
# Fluidità (Fabio, 2026-12-18, da iPhone: scatti in hero e nei loghi). 1) su iOS la barra degli indirizzi che compare/sparisce
# manda eventi resize a ogni scroll: i gestori resize partono solo se cambia la larghezza; 2) i gestori scroll vengono raggruppati
# in un requestAnimationFrame; 3) il nastro dei loghi gira senza il salto di mezzo gap a ogni giro.
_perf="""<script>(function(){var A=EventTarget.prototype.addEventListener,R=EventTarget.prototype.removeEventListener,M=new WeakMap();
function wrap(t,f){if(typeof f!=='function')return f;var w=M.get(f);if(w)return w;
 if(t==='scroll'){var q=0,ev;w=function(e){ev=e;if(q)return;q=1;requestAnimationFrame(function(){q=0;f.call(this,ev)})}}
 else{var lw=innerWidth;w=function(e){if(innerWidth===lw)return;lw=innerWidth;f.call(this,e)}}M.set(f,w);return w}
window.addEventListener=function(t,f,o){return A.call(this,t,(t==='scroll'||t==='resize')?wrap(t,f):f,o)};
window.removeEventListener=function(t,f,o){return R.call(this,t,(t==='scroll'||t==='resize')&&M.get(f)||f,o)};})();</script>"""
html=html.replace('<meta charset="utf-8">','<meta charset="utf-8">'+_perf,1)
_fix_mq='html body .mqi{gap:0!important;will-change:transform;backface-visibility:hidden}html body .mqi>*{padding-right:80px;flex:none}@keyframes mq{from{transform:translate3d(0,0,0)}to{transform:translate3d(-50%,0,0)}}'
_fix='html:not(.mos) .mo-top,html:not(.mos) .mo-sh{display:none!important}'  # senza la base mobile la barra .mo-top mostrava il logo enorme in fondo alla pagina
html=html.replace('</body>','<style>'+MF['CSS']+CM['CSS']+_fix+_fix_cl+_fix_mq+HMCSS+HVDM+'</style>'+MF['overlay']()+'<script>'+MF['JS']+CM['JS']+'</script></body>',1)
# Stile developermood su tutto il sito quando c'è la hero 22 (Fabio, 2026-12-22)
DMS={'__name__':'dms'};exec(open(os.path.join(OUT,'..','dm-stile','build.py')).read(),DMS)
html=html.replace('</body>','<style>'+DMS['CSS']+'</style><script>'+DMS['JS']+'</script></body>',1)
# Versione sintetica (Fabio, 2026-12-22): prima dello script dei titoli, così i titoli nuovi vengono divisi in parole
SYN={'__name__':'syn'};exec(open(os.path.join(OUT,'..','sintetico','build.py')).read(),SYN)
_i=html.find('<script>',html.find('</main>'));html=html.replace('>Come operiamo</p>','>Il modello AI First</p>')  # Fabio 2026-12-23: «Come operiamo» troppo operativo subito dopo la hero
html=html[:_i]+'<style>'+SYN['CSS']+'</style><script>'+SYN['JS']+'</script>'+html[_i:]
_j=html.find('(function(){var S=[[');assert _j>0
html=html[:_j]+'(function(){var S='+json.dumps(SYN['DIM'],ensure_ascii=False)[:-1]+','+html[_j+len('(function(){var S=['):]
# (Canali dell'Intelligence tolti: Fabio li voleva nella proposta strategica, 2026-12-23)
# Chi siamo sotto la hero (Fabio, 2026-12-23 16:02), testo dal Chi siamo del company profile (company-profile/build.py, CHI)
CS10={'__name__':'cs10'};exec(open(os.path.join(OUT,'..','chisiamo-sei','build.py')).read(),CS10);_chi=CS10['slot']()
_k=html.index('<div class="slot" data-s="modello"');html=html[:_k]+_chi+html[_k:]
html=html.replace('</head>','<style>'+CS10['CSS']+'html body section.hero.hv9c{padding-bottom:var(--sec)!important}</style></head>',1)
html=html.replace('</body>','<script>'+CS10['JS']+'</script></body>',1)
_mh=re.search(r'"hero": \{"n": "Hero", "a": \[[^\]]*\]\}',html);assert _mh
html=html[:_mh.end()]+', '+json.dumps({'chisiamo':{'n':'Chi siamo','a':CS10['NAMES']}},ensure_ascii=False)[1:-1]+html[_mh.end():]
# Media query switcher (skill di Fabio, 2026-12-21)
MQS={'__name__':'mqs'};exec(open(os.path.join(OUT,'..','mq-switcher','build.py')).read(),MQS)
html=html.replace('</body>','<style>'+MQS['CSS']+'</style>'+MQS['HTML']+'<script>'+MQS['JS']+'</script></body>',1)
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html),'slot fx' in html,html.count('data-s="intelligence"'),'const ST=' in JS,'const D=' in JS)

# Versione pulita per Vercel (mobile): niente barra di scelta; Perché = versione 1 di perche-dieci (titolo provider + loghi, verde in continuità)
body2=body
i=body2.index('<div class="slot" data-s="perche"');j=body2.index('<div class="slot" data-s="adozione"')
body2=body2[:i]+'<div class="slot fx" data-n="Perché Dmood Intelligence">'+PQ['V1']()+'</div>'+body2[j:]
clean=html.replace(body,body2).replace('</style>','.sb{display:none!important}</style>',1).replace('<title>Dmood · Sito finale, scelta delle sezioni</title>','<title>Dmood · AI First</title>')
os.makedirs(os.path.join(OUT,'..','vercel-finale'),exist_ok=True)
open(os.path.join(OUT,'..','vercel-finale','index.html'),'w').write(clean)
print('clean',len(clean))

COE={'__name__':'coe'};exec(open(os.path.join(OUT,'..','coerenza','build.py')).read(),COE)
_h=COE['degreen'](open(os.path.join(OUT,'index.html')).read()).replace('<body class="vd">','<body>',1).replace('<button type="button" data-t="nero">Nero</button><button type="button" data-t="vd" class="on">Verdone</button>','<button type="button" data-t="nero" class="on">Nero</button><button type="button" data-t="vd">Verdone</button>',1).replace('</body>','<style>'+COE['CSS']+'</style><script>'+COE['JS']+'</script></body>',1)
open(os.path.join(OUT,'index.html'),'w').write(_h)

# Scelte di Fabio come predefinite, anche quando il db non risponde (2026-12-23 16:35)
DEF={'hero':31,'chisiamo':29,'chiusura':17,'adozione':18,'aigov':7,'intelligence':3,'modello':10,'operativo':14}
html=open(os.path.join(OUT,'index.html')).read()
_js="<script>(function(){var D="+json.dumps(DEF)+";if(!window.SF)return;for(var k in D){if(SF.META[k]&&D[k]<=SF.META[k].a.length&&document.querySelector('.slot[data-s=\"'+k+'\"]'))try{SF.show(k,D[k])}catch(e){}}scrollTo(0,0)})();</script></body>"
assert html.count('</body>')==1
html=html.replace('</body>',_js)
open(os.path.join(OUT,'index.html'),'w').write(html);print('def ok')

# Secondo giro (2026-12-24): solo il sito attuale nella barra + prove nuove
G2={'__name__':'g2'};exec(open(os.path.join(OUT,'..','giro2','build.py')).read(),G2)
_h=G2['apply'](open(os.path.join(OUT,'index.html')).read());open(os.path.join(OUT,'index.html'),'w').write(_h);print('giro2 ok',len(_h))
