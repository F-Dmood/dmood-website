import re,json,os
exec(open('/tmp/mkdi.py').read())
IC['fl']='<rect x="3" y="3.5" width="11" height="5" rx="2.5"/><rect x="7" y="9.5" width="11" height="5" rx="2.5"/><rect x="10" y="15.5" width="11" height="5" rx="2.5"/>'
SUB2="Quattro componenti accompagnano l'azienda nel percorso: dal lavoro delle persone ai processi tra le funzioni."
C4=[('mi',"My Agent","Un assistente per ogni persona.","Conosce il ruolo, i documenti e le regole di chi lo usa."),
    ('mod',"AI Modules","Strumenti dedicati a ogni funzione.","Moduli verticali per le attività specifiche di ciascun reparto."),
    ('fl',"AI Flows","Il lavoro ripetitivo va avanti da solo.","Report, aggiornamenti e passaggi tra funzioni si automatizzano, sotto la supervisione delle persone."),
    ('con',"AI Connect","Le funzioni lavorano come un'unica organizzazione.","Il sistema impara come lavora l'azienda e collega dipartimenti e persone.")]
P2=[('dat',"Integrata","Si integra nei sistemi già in uso.","Gestionali, CRM e archivi restano al loro posto: la piattaforma lavora sopra di loro."),
    ('gov',"AI governance","Adozione e uso dell'AI, sempre visibili.","Una piattaforma di governance mappa come l'organizzazione usa l'AI, anche tra provider diversi.")]
def h2(side=SUB2): return head(EB,H,f'<p class="txt">{side}</p>')
def it(f,cls=''):
    k,l,t,d=f; return f'<div class="it {cls} rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>'
def plat(kind='cols',cls=''):
    lab='<p class="lab pfl rv">La piattaforma</p>'
    if kind=='cols': body='<div class="g pfc">'+''.join(f'<div class="c-6 pfi rv">{ico(k)}<div><h3>{t}</h3><p class="txt s">{d}</p></div></div>' for k,l,t,d in P2)+'</div>'
    elif kind=='cards': body='<div class="g pfc">'+''.join(f'<div class="c-6 pcard {cls} rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for k,l,t,d in P2)+'</div>'
    elif kind=='band': body=f'<div class="band {cls} rv">'+''.join(f'<div class="pfi">{ico(k)}<div><h3>{t}</h3><p class="txt s">{d}</p></div></div>' for k,l,t,d in P2)+'</div>'
    elif kind=='stack': return f'<p class="lab">La piattaforma</p>'+''.join(f'<div class="pst">{ico(k)}<h3>{t}</h3><p class="txt s">{d}</p></div>' for k,l,t,d in P2)
    return f'<div class="pf">{lab}{body}</div>'
def S(inner,cls): return f'<section class="sec di {cls}"><div class="w">{inner}</div></section>'
LK=LINK
V=[]
V.append(("Verde scuro, griglia","Stacco in verde scuro. Tre componenti in card, AI Connect su tutta la larghezza in salvia; sotto, la piattaforma in due colonne.",
 S(h2()+'<div class="blk gr3">'+''.join(it(f,'dcard') for f in C4[:3])+it(C4[3],'sgcard wide')+'</div>'+plat('cols')+LK,'night')))
V.append(("Pannello bianco, righe","Stacco con un pannello bianco sulla carta: i quattro componenti in righe. La piattaforma resta fuori dal pannello, in due tessere salvia.",
 S('<div class="pn">'+h2()+'<div class="blk rows">'+''.join(f'<div class="g row rv{" hi" if i==3 else ""}"><p class="lab c-4 il">{ico(k)}{l}</p><h3 class="c-4">{t}</h3><p class="txt s c-4">{d}</p></div>' for i,(k,l,t,d) in enumerate(C4))+'</div></div>'+plat('cards','sg')+LK,'pwh')))
V.append(("Carta scura, bento","Stacco con una carta più scura. AI Connect è il blocco grande in verde scuro; la piattaforma in due tessere bianche.",
 S(h2()+'<div class="blk bn2">'+it(C4[3],'kcard big')+it(C4[0],'wcard')+it(C4[1],'wcard')+it(C4[2],'wcard w6')+'</div>'+plat('cards','wh')+LK,'dpaper')))
V.append(("Verde scuro, quattro colonne","Stacco in verde scuro. I componenti in quattro colonne, AI Connect in salvia; la piattaforma come fascia sotto.",
 S(h2()+'<div class="blk c4">'+''.join(it(f,'col'+(' sgcard' if i==3 else '')) for i,f in enumerate(C4))+'</div>'+plat('band','d')+LK,'night')))
V.append(("Carta chiara, elenco e schermata","Stacco con una carta più chiara. A sinistra i componenti in elenco, a destra una schermata di My Agent; sotto, la piattaforma.",
 S(h2()+f'<div class="g blk"><div class="c-5 lst">'+''.join(f'<div class="li rv">{ico(k)}<div><p class="lab">{l}</p><h3>{t}</h3></div></div>' for k,l,t,d in C4)+f'</div><div class="c-7r">{UI}</div></div>'+plat('cards','sg')+LK,'lpaper')))
V.append(("Verde scuro, card impilate","Stacco in verde scuro. I componenti salgono e si impilano mentre scorri, l'ultima è AI Connect in salvia; poi la piattaforma.",
 S(h2()+'<div class="blk stk">'+''.join(f'<div class="sc {"sgc" if i==3 else "dkc"}" style="--i:{i}">{ico(k)}<div class="g"><div class="c-6"><p class="lab">{l}</p><h3 class="xl">{t}</h3></div><p class="txt s c-r2">{d}</p></div></div>' for i,(k,l,t,d) in enumerate(C4))+'</div>'+plat('cols')+LK,'night')))
V.append(("Pannello bianco, centrata","Pannello bianco con titolo al centro e i quattro componenti in riga. La piattaforma sotto, in due colonne.",
 S(f'<div class="pn"><div class="ctr"><p class="lab rv">{EB}</p><h2 class="rv">{H}</h2><p class="txt rv">{SUB2}</p></div><div class="blk four">'+''.join(f'<div class="rv{" hi" if i==3 else ""}">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for i,(k,l,t,d) in enumerate(C4))+'</div></div>'+plat('cols')+LK,'pwh')))
V.append(("Carta scura, due blocchi","Stacco con una carta più scura. I componenti a sinistra in un blocco bianco, la piattaforma a destra in un blocco verde scuro.",
 S(h2()+'<div class="g blk"><div class="c-8 wbox rv"><p class="lab">I componenti</p>'+''.join(f'<div class="wr{" hi" if i==3 else ""}">{ico(k)}<div><p class="lab">{l}</p><h3>{t}</h3></div><p class="txt s">{d}</p></div>' for i,(k,l,t,d) in enumerate(C4))+'</div><div class="c-4r kbox rv">'+plat('stack')+'</div></div>'+LK,'dpaper')))
V.append(("Verde scuro, tessere salvia","Stacco in verde scuro. Quattro tessere salvia, AI Connect più larga; la piattaforma in due tessere scure.",
 S(h2()+'<div class="blk tl5">'+''.join(f'<div class="tl sg{" w2" if i==3 else ""} rv">{ico(k)}<div><p class="lab">{l}</p><h3>{t}</h3></div></div>' for i,(k,l,t,d) in enumerate(C4))+'</div>'+plat('cards','dk')+LK,'night')))
V.append(("Carta chiara, domanda e risposta","Stacco con una carta più chiara. Una domanda diretta, i componenti in righe e la piattaforma in fondo.",
 S(head(EB,"Da dove si <em>comincia</em>?",'<p class="txt">Da quattro componenti che danno all\'azienda gli strumenti per il nuovo modello, già dal primo giorno.</p>')+'<div class="blk rows">'+''.join(f'<div class="g row rv{" hi" if i==3 else ""}"><p class="lab c-4 il">{ico(k)}{l}</p><h3 class="c-4">{t}</h3><p class="txt s c-4">{d}</p></div>' for i,(k,l,t,d) in enumerate(C4))+'</div>'+plat('cols')+LK,'lpaper')))
CSS2=r"""
.inf{padding-bottom:var(--sec)}.inf .w::after{display:none}
.inf:has(+ #infra .vr.on .pwh){padding-bottom:calc(var(--sec)*.5)}
.di{padding-top:var(--sec)}.di.pwh{padding-top:calc(var(--sec)*.5);background:var(--paper);color:var(--k)}
.di.night{background:var(--k);color:var(--ink)}.di.dpaper{background:#E0DCD3;color:var(--k)}.di.lpaper{background:#F7F5F1;color:var(--k)}
.di .it{border-radius:var(--r);padding:var(--pad);display:flex;flex-direction:column}.it .txt.s{margin-top:12px}.it .ic{margin-bottom:28px}
.dcard{background:#17291D}.sgcard{background:#D5DECB;color:var(--k)}.sgcard .ic{background:var(--k)!important;color:var(--ink)!important}.sgcard .lab{opacity:.6}
.kcard{background:var(--k);color:var(--ink)}.kcard .ic{background:#1F3526;color:var(--ink)}.wcard{background:#fff}
.gr3{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gut)}.gr3 .wide{grid-column:1/-1;display:grid;grid-template-columns:auto 1fr 1fr;column-gap:28px;align-items:center}.gr3 .wide .ic{margin:0;grid-row:span 2}.gr3 .wide h3{font-size:var(--t-3x);grid-column:2;margin:0}.gr3 .wide .lab{grid-column:2;margin:0 0 8px}.gr3 .wide .txt.s{grid-column:3;grid-row:1/span 2;margin:0}
.pf{margin-top:var(--blk)}.pfl{margin-bottom:20px}.pfc{row-gap:var(--gut)}.pfc>:nth-child(2){grid-column:7/span 6}
.pfi{display:flex;gap:20px;align-items:flex-start;border-top:1px solid var(--line);padding-top:24px}.night .pfi{border-color:rgba(238,242,234,.18)}.pfi .ic{margin:0;flex:none}.pfi h3{margin:0 0 8px}.pfi .txt.s{margin:0}
.pcard{border-radius:var(--r);padding:var(--pad)}.pcard.sg{background:#D5DECB}.pcard.sg .ic{background:var(--k);color:var(--ink)}.pcard.wh{background:#fff}.pcard.dk{background:#17291D;border:1px solid rgba(238,242,234,.12)}.pcard .ic{margin-bottom:28px}.pcard .txt.s{margin-top:12px}
.band{display:grid;grid-template-columns:1fr 1fr;gap:40px;border-radius:var(--r);padding:var(--pad);margin-top:0}.band.d{background:#17291D}.band .pfi{border:0;padding:0}
.pn{background:#fff;border-radius:var(--r);padding:clamp(28px,5vw,80px)}
.rows .row.hi h3{font-size:clamp(26px,2.6vw,38px)}.rows .row.hi{padding-top:40px;padding-bottom:40px}
.bn2{display:grid;grid-template-columns:repeat(12,1fr);gap:var(--gut)}.bn2 .it{grid-column:span 3;min-height:280px;justify-content:flex-end}.bn2 .it .ic{margin-bottom:auto}.bn2 .big{grid-column:1/span 6;grid-row:span 2}.bn2 .big h3{font-size:var(--t-3x)}.bn2 .w6{grid-column:span 6}
.c4{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--gut)}.c4 .col{padding:28px 0 0;border-radius:0;border-top:1px solid rgba(238,242,234,.2)}.c4 .col.sgcard{padding:var(--pad);border-radius:var(--r);border:0}
.sc.dkc{background:#17291D;color:var(--ink);box-shadow:0 -18px 40px rgba(0,0,0,.25)}.sc.dkc .ic{background:#1F3526;color:var(--ink)}.sc.sgc{background:#D5DECB;color:var(--k)}.sc.sgc .ic{background:var(--k);color:var(--ink)}
.four{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--gut)}.four>div{border-top:1px solid var(--line);padding-top:24px}.four .ic{margin-bottom:20px}.four .hi{background:#D5DECB;border:0;border-radius:var(--r);padding:var(--pad)}.four .hi .ic{background:var(--k);color:var(--ink)}
.c-4r{grid-column:9/span 4}
.wbox{background:#fff;border-radius:var(--r);padding:var(--pad)}.wr{display:grid;grid-template-columns:auto 1fr 1fr;gap:20px;align-items:center;padding:22px 0;border-top:1px solid var(--line)}.wr .ic{margin:0}.wr .lab{margin:0 0 4px}.wr h3,.wr .txt.s{margin:0}.wr.hi h3{font-size:clamp(26px,2.6vw,38px)}
.kbox{background:var(--k);color:var(--ink);border-radius:var(--r);padding:var(--pad)}.kbox .ic{background:#1F3526;color:var(--ink)}.pst{border-top:1px solid rgba(238,242,234,.18);padding:24px 0 8px;margin-top:20px}.pst .ic{margin-bottom:18px}.pst h3{margin:0 0 8px}
.tl5{display:grid;grid-template-columns:repeat(3,1fr) 1.5fr;gap:var(--gut)}.tl5 .tl{grid-column:span 1;color:var(--k)}.tl5 .tl.w2{grid-column:span 1}.tl5 .w2 h3{font-size:var(--t-3x)}
@media(max-width:860px){
 .gr3,.c4,.four,.tl5,.band,.bn2{grid-template-columns:1fr}.gr3 .wide{display:flex;align-items:stretch}.gr3 .wide .ic{margin-bottom:28px}.gr3 .wide h3{font-size:var(--t-3)}
 .bn2 .it,.bn2 .big,.bn2 .w6,.tl5 .tl,.tl5 .tl.w2{grid-column:auto;grid-row:auto;min-height:0}.bn2 .it .ic{margin-bottom:28px}
 .c-4r{grid-column:1/-1;margin-top:var(--gut)}.wr{grid-template-columns:auto 1fr}.wr .txt.s{grid-column:2}
 .c4 .col.sgcard{margin-top:8px}.band{gap:28px}.pfc .c-6{grid-column:1/-1}
}
"""
vs2=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{v[2]}</div>' for i,v in enumerate(V))
META2=[[v[0],v[1]] for v in V]
pg=out
pg=re.sub(r'<a class="bdg fi".*?</a>\s*','',pg,count=1,flags=re.S)
pg=pg.replace('<a class="btn" href="#">Prenota l\'assessment →</a><a class="lnk" href="#">Scopri di più</a>','<a class="btn" href="#">Prenota l\'assessment →</a>',1)
pg=pg.replace(pg[pg.index('<div id="infra">'):pg.index('</main>')],VA+f'<div id="infra">{vs2}</div>')
pg=pg.replace(json.dumps(META,ensure_ascii=False),json.dumps(META2,ensure_ascii=False)).replace("armonia-v1/","intelligence-v2/")
pg=pg.replace("go(1);","go(1);document.querySelectorAll('.vb .pv,.vb .nx').forEach(b=>b.addEventListener('click',()=>document.getElementById('infra').scrollIntoView({behavior:'instant'})));")
pg=pg.replace("</style>",CSSD+CSS2+"</style>")
pg=re.sub(r'<title>[^<]*</title>','<title>Dmood · Dmood Intelligence, secondo giro</title>',pg)
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Dieci alternative della sezione Dmood Intelligence: quattro componenti (My Agent, AI Modules, AI Flows, AI Connect) e la piattaforma (integrata nei sistemi esistenti, AI governance), con uno stacco dalla sezione provider. Si votano dalla barra in basso.">',pg)
os.makedirs('/home/user/di2',exist_ok=True);open('/home/user/di2/index.html','w').write(pg)
print(len(pg),pg.count('class="vr'),pg.count('class="bdg'),pg.count('Scopri di più'))
