import re,json,os
exec(open('/tmp/mkfin.py').read())
B=VF[1]
BASEPAGE=hero(B['h'][0],B['h'][1],B['lead'])+aif(B)+prov(B)+intel(B)
LAB="Il percorso"
TIT="Una formazione per <em>adottare</em> il modello."
SIDE="Tre livelli, ognuno accompagnato sui propri casi d'uso. Insieme agli strumenti, evolve il modello organizzativo dell'azienda."
L=[("01","Management","Il modello organizzativo evolve.","Casi d'uso della direzione: dove introdurre l'AI, come cambiano ruoli e processi, come leggere adozione e risultati.",["AI governance","AI Connect"],"gov"),
   ("02","IT","La piattaforma entra nei sistemi.","Casi d'uso dell'IT: integrazione con i sistemi esistenti, sicurezza, gestione dei modelli e configurazione dei flussi.",["Integrazione","AI Flows"],"dat"),
   ("03","Persone","L'AI entra nel lavoro di ogni reparto.","Casi d'uso di ogni reparto: formazione e affiancamento su My Agent e sui moduli dedicati, finché l'uso diventa abitudine.",["My Agent","AI Modules"],"mi")]
MSTEPS=[("Formazione","sugli strumenti della piattaforma"),("Affiancamento","sui casi d'uso di ogni livello"),("Adozione","nel modello organizzativo")]
MET='<div class="met rv"><p class="lab">Per ogni livello</p><ol>'+''.join(f'<li><b>{a}</b> {b}</li>' for a,b in MSTEPS)+'</ol></div>'
CO=[("Un assistente per ogni ruolo.","Conosce documenti, regole e attività di chi lo usa."),
    ("Moduli per ogni funzione.","Strumenti verticali per le attività di ciascun reparto."),
    ("Processi ripetitivi, automatici.","Report e aggiornamenti si generano da soli, con la supervisione delle persone."),
    ("Processi che non si interrompono.","Segue dati, eventi, calendari ed email, prepara i passaggi tra dipartimenti e pianifica le attività in base a ciò che accade.")]
import re as _re
TILES='<div class="blk tl5">'+''.join(f'<div class="tl sg rv">{ico(CI[i])}<div><p class="lab">{CN[i]}</p><h3>{t}</h3><p class="txt s">{d}</p></div></div>' for i,(t,d) in enumerate(CO))+'</div>'
_a=BASEPAGE.index('<div class="blk tl5">');_b=BASEPAGE.index('<div class="pf">',_a)
BASEPAGE=BASEPAGE[:_a]+TILES+BASEPAGE[_b:]
BASEPAGE=BASEPAGE.replace("Dal supporto alla singola persona alla collaborazione tra funzioni.","Dal lavoro di ogni ruolo ai processi tra dipartimenti.")
chips=lambda t:'<p class="chips">'+''.join(f'<span>{x}</span>' for x in t)+'</p>'
CTA='<a class="lnk more rv" href="#">Prenota l\'assessment →</a>'
def S(inner,cls): return f'<section class="sec pc {cls}"><div class="w">{inner}</div></section>'
H=lambda t=TIT,s=SIDE:head(LAB,t,f'<p class="txt">{s}</p>')+MET
V=[]
V.append(("Tre colonne con numero","Tre livelli affiancati, con il numero grande e gli strumenti sotto. Su carta.",
 S(H()+'<div class="g blk p3">'+''.join(f'<div class="c-4 rv"><p class="pn">{n}</p><p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p>{chips(c)}</div>' for n,l,t,d,c,k in L)+'</div>'+CTA,'s-paper')))
V.append(("Scala","Tre blocchi che salgono come una scala: ogni livello poggia sul precedente. Su carta chiara.",
 S(H()+'<div class="blk stair">'+''.join(f'<div class="st s{i} rv">{ico(k)}<div><p class="lab">{n} · {l}</p><h3>{t}</h3>{chips(c)}</div></div>' for i,(n,l,t,d,c,k) in enumerate(L))+'</div>'+CTA,'s-lp')))
V.append(("Righe sulla griglia","I livelli come righe allineate alle colonne delle sezioni sopra: livello, beneficio, cosa succede e strumenti.",
 S(H()+'<div class="blk rows">'+''.join(f'<div class="g row rv"><p class="lab c-4 il">{ico(k)}{n} · {l}</p><h3 class="c-4">{t}</h3><div class="c-4"><p class="txt s">{d}</p>{chips(c)}</div></div>' for n,l,t,d,c,k in L)+'</div>'+CTA,'s-paper')))
V.append(("Card impilate","I tre livelli salgono e si impilano mentre si scorre; l'ultimo chiude in verde scuro. Su carta scura.",
 S(H()+'<div class="blk stk">'+''.join(f'<div class="sc {["wc","sgc2","dkc2"][i]}" style="--i:{i}">{ico(k)}<div class="g"><div class="c-6"><p class="lab">{n} · {l}</p><h3 class="xl">{t}</h3></div><div class="c-r2"><p class="txt s">{d}</p>{chips(c)}</div></div></div>' for i,(n,l,t,d,c,k) in enumerate(L))+'</div>'+CTA,'s-dp')))
V.append(("Colore che cresce","Tre card affiancate dal bianco al verde scuro: il colore segue la crescita dell'adozione.",
 S(H()+'<div class="g blk p3c">'+''.join(f'<div class="c-4 pcc {["wc","sgc2","dkc2"][i]} rv">{ico(k)}<p class="lab">{n} · {l}</p><h3>{t}</h3><p class="txt s">{d}</p>{chips(c)}</div>' for i,(n,l,t,d,c,k) in enumerate(L))+'</div>'+CTA,'s-paper')))
V.append(("Bento","Le persone sono il blocco grande in verde scuro; management e IT in due tessere. Su carta chiara.",
 S(H()+f'<div class="blk pb">'+''.join(f'<div class="pbi {"big dkc2" if i==2 else "wc"} rv">{ico(k)}<p class="lab">{n} · {l}</p><h3>{t}</h3><p class="txt s">{d}</p>{chips(c)}</div>' for i,(n,l,t,d,c,k) in enumerate(L))+'</div>'+CTA,'s-lp')))
V.append(("Pannello bianco, centrata","Titolo al centro e tre colonne in un pannello bianco sulla carta.",
 S(f'<div class="pnl2"><div class="ctr"><p class="lab rv">{LAB}</p><h2 class="rv">{TIT}</h2><p class="txt rv">{SIDE}</p></div>'+MET+'<div class="g blk p3 cc">'+''.join(f'<div class="c-4 rv">{ico(k)}<p class="lab">{n} · {l}</p><h3>{t}</h3><p class="txt s">{d}</p>{chips(c)}</div>' for n,l,t,d,c,k in L)+'</div></div>'+CTA,'s-paper')))
V.append(("Domanda e risposta","Continua il tono domanda e risposta: come si arriva al modello, poi i tre livelli in righe.",
 S(head(LAB,"Come si arriva al modello <em>AI First</em>?",'<p class="txt">Con una formazione su tre livelli per adottare gli strumenti: ognuno accompagnato sui propri casi d\'uso, mentre evolve il modello organizzativo.</p>')+MET+'<div class="blk rows">'+''.join(f'<div class="g row rv"><p class="lab c-4 il">{ico(k)}{n} · {l}</p><h3 class="c-4">{t}</h3><div class="c-4"><p class="txt s">{d}</p>{chips(c)}</div></div>' for n,l,t,d,c,k in L)+'</div>'+CTA,'s-lp')))
V.append(("Titolo fisso","Il titolo resta fermo a sinistra mentre i tre livelli scorrono a destra. Su carta scura.",
 S('<div class="g fx"><div class="c-5 fxl"><p class="lab rv">'+LAB+'</p><h2 class="rv">'+TIT+'</h2><p class="txt rv">'+SIDE+'</p>'+MET+CTA+'</div><div class="c-6r fxr">'+''.join(f'<div class="fxi rv"><p class="pn">{n}</p><p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p>{chips(c)}</div>' for n,l,t,d,c,k in L)+'</div></div>','s-dp')))
V.append(("Tessere salvia","Tre tessere salvia con il numero grande, il beneficio e gli strumenti. Su carta.",
 S(H()+'<div class="g blk p3">'+''.join(f'<div class="c-4 tsg rv"><p class="pn">{n}</p><div><p class="lab">{l}</p><h3>{t}</h3>{chips(c)}</div></div>' for n,l,t,d,c,k in L)+'</div>'+CTA,'s-paper')))
CSSPC=r"""
.met{margin-top:40px;border-top:1px solid var(--line);padding-top:24px}.met .lab{margin:0 0 14px}.met ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gut);counter-reset:m}.met li{counter-increment:m;font-size:clamp(17px,1.35vw,20px);line-height:1.35}.met li:before{content:"0" counter(m);display:block;font-size:13px;font-weight:600;opacity:.5;margin-bottom:6px}.met b{font-weight:600;display:block}.fxl .met ol{grid-template-columns:1fr;gap:14px}.ctr+.met{max-width:900px;margin-left:auto;margin-right:auto}
@media(max-width:860px){.met ol{grid-template-columns:1fr;gap:14px}}
.tl5{grid-template-columns:repeat(4,1fr)}.tl5 .tl{justify-content:flex-start;gap:56px;min-height:0}.tl5 .tl .txt.s{margin:10px 0 0}
@media(max-width:1100px){.tl5{grid-template-columns:1fr 1fr}}@media(max-width:860px){.tl5{grid-template-columns:1fr}}
.fin{margin-top:var(--blk);display:grid;grid-template-columns:1fr 1fr;gap:var(--gut) 40px;border-top:1px solid var(--line);padding-top:32px}.fin .lab{margin:0 0 8px}.fin .txt.s{margin:0}.iso{margin:0 0 6px;font-weight:600;font-size:15px;letter-spacing:.02em}
.free{grid-column:1/-1;margin:0;background:#D5DECB;color:var(--k);border-radius:16px;padding:18px 22px;font-size:clamp(17px,1.3vw,19px)}
.fxl .fin{grid-template-columns:1fr}
@media(max-width:860px){.fin{grid-template-columns:1fr}}
.di{border-radius:0}.pc{border-radius:0 0 36px 36px;position:relative;z-index:1}.s-paper{background:var(--paper);color:var(--k)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0 0}.chips span{font-size:14px;font-weight:600;padding:7px 14px;border-radius:99px;background:rgba(14,26,18,.07)}
.dkc2 .chips span{background:rgba(238,242,234,.12)}
.pn{font-size:clamp(56px,6vw,96px);font-weight:600;letter-spacing:-.06em;line-height:.9;margin:0 0 28px}
.p3{row-gap:48px}.p3>div{border-top:1px solid var(--line);padding-top:32px}.p3 h3,.pcc h3,.pbi h3,.fxi h3,.tsg h3{font-size:var(--t-3);line-height:1.1;margin:0 0 12px}
.p3.cc>div{border:0;padding-top:0}
.stair{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gut);align-items:end}
.st{border-radius:var(--r);padding:var(--pad);display:flex;flex-direction:column;justify-content:space-between;gap:40px}
.st.s0{background:#fff;min-height:300px}.st.s1{background:#D5DECB;min-height:400px}.st.s2{background:var(--k);color:var(--ink);min-height:500px}.st.s2 .ic{background:#1F3526;color:var(--ink)}.st.s1 .ic{background:var(--k);color:var(--ink)}.st.s2 .chips span{background:rgba(238,242,234,.12)}
.st h3{font-size:var(--t-3);margin:0}
.wc{background:#fff;color:var(--k)}.sgc2{background:#D5DECB;color:var(--k)}.sgc2 .ic{background:var(--k);color:var(--ink)}.dkc2{background:var(--k);color:var(--ink)}.dkc2 .ic{background:#1F3526;color:var(--ink)}
.pcc{border-radius:var(--r);padding:var(--pad);min-height:380px;display:flex;flex-direction:column}.pcc .ic{margin-bottom:auto}.pcc .lab{margin-top:40px}.p3c{row-gap:var(--gut)}
.pb{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:auto auto;gap:var(--gut)}.pbi{border-radius:var(--r);padding:var(--pad)}.pbi.big{grid-column:2;grid-row:1/span 2;display:flex;flex-direction:column;justify-content:flex-end}.pbi.big .ic{margin-bottom:auto}.pbi.big h3{font-size:var(--t-3x)}
.pnl2{background:#fff;border-radius:var(--r);padding:clamp(28px,5vw,80px)}
.fx{align-items:start;row-gap:48px}.fxl{position:sticky;top:120px}.c-6r{grid-column:7/span 6}.fxl .more{display:inline-block}
.fxi{background:#fff;border-radius:var(--r);padding:var(--pad);margin-bottom:var(--gut)}.fxi .pn{font-size:clamp(44px,4.4vw,64px)}
.tsg{background:#D5DECB;border-radius:var(--r);padding:var(--pad);min-height:360px;display:flex;flex-direction:column;justify-content:space-between;border:0!important}
.sc.wc{background:#fff}.sc.sgc2{background:#D5DECB}.sc.dkc2{background:var(--k);color:var(--ink)}
@media(max-width:860px){.stair,.pb{grid-template-columns:1fr}.st.s0,.st.s1,.st.s2{min-height:0}.pbi.big{grid-column:auto;grid-row:auto}.pbi.big .ic{margin-bottom:28px}
 .fxl{position:static}.c-6r{grid-column:1/-1}.pcc,.tsg{min-height:0;gap:24px}.pcc .ic{margin-bottom:0}}
"""
FREE={1,4,9}
def FIN(i):
    free='<p class="free"><b>Con la formazione finanziata</b> il primo anno di piattaforma e l\'installazione sono gratuiti.</p>' if i in FREE else ''
    return f'<div class="fin rv"><div class="fi1"><p class="lab">Formazione finanziata</p><p class="txt s">Il percorso può essere coperto dai fondi per la formazione.</p></div><div class="fi2"><p class="iso">ISO 9001</p><p class="txt s">Dmood è certificata per la formazione, settore EA 37.</p></div>{free}</div>'
V=[(n,d+(" Con il primo anno gratuito in caso di formazione finanziata." if i in FREE else ""),sec.replace(CTA,FIN(i)+CTA,1)) for i,(n,d,sec) in enumerate(V)]
pages=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">'+BASEPAGE+v[2]+'</div>' for i,v in enumerate(V))
a=pg.index('<div id="infra">');b=pg.index('</main>')
pg=pg[:a]+f'<div id="infra">{pages}</div>'+pg[b:]
pg=pg.replace(json.dumps([[v['name'],v['desc']] for v in VF],ensure_ascii=False),json.dumps([[v[0],v[1]] for v in V],ensure_ascii=False)).replace("benefici-v1/","percorso-v1/")
pg=pg.replace("scrollTo({top:0,behavior:'instant'})));","document.querySelector('.vr.on .pc').scrollIntoView({behavior:'instant'})));",1)
pg=pg.replace("</style>",CSSPC+"</style>",1)
pg=re.sub(r'<title>[^<]*</title>','<title>Dmood · sezione percorso, dieci alternative</title>',pg)
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Dieci alternative della sezione sul percorso di formazione su tre livelli (persona, funzione, organizzazione), dopo Dmood Intelligence. Si votano dalla barra in basso.">',pg)
os.makedirs('/home/user/perc',exist_ok=True);open('/home/user/perc/index.html','w').write(pg);print(len(pg),pg.count('class="vr'),pg.count('class="sec pc'))
