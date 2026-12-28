import re,json,os
_src=open('/tmp/mkperc_v.py').read()
exec(_src[:_src.index('pages=BASEPAGE')])
# pagina attuale: hero, AI First, provider, Intelligence, percorso v5
BASE2=BASEPAGE+V[4][2]
IC['ps']='<circle cx="12" cy="8" r="4.5"/><path d="M3.5 21a8.5 8.5 0 0 1 17 0z"/>'
LAB="Il team"
TIT="Un team che <em>resta</em> dopo il percorso."
SIDE="Quando l'azienda è AI First, il team Dmood diventa il supporto operativo del modello e lo fa evolvere insieme all'organizzazione."
R=[("01","Per il management","Consulenza sul modello.","Accompagna la direzione nelle scelte organizzative e legge adozione e risultati con la AI governance.","gov"),
   ("02","Per l'IT","Ingegneria della piattaforma.","Cura integrazioni, sicurezza e modelli, e aggiorna la piattaforma con l'evoluzione dei provider.","dat"),
   ("03","Per le persone","Affiancamento all'adozione.","Segue i reparti sui nuovi casi d'uso e accompagna nel modello chi entra in azienda.","mi")]
OPS=[("Monitoraggio","dell'adozione e dei risultati"),("Nuovi casi d'uso","e nuovi flussi tra dipartimenti"),("Evoluzione","di modelli, provider e piattaforma")]
WHY=[("Un unico interlocutore","Strategia, piattaforma e formazione nello stesso team."),
     ("Indipendente dai provider","L'infrastruttura usa il modello migliore per ogni processo."),
     ("Continuità","Il modello evolve con l'azienda, seguito dalle stesse persone.")]
CMP=[("Strumenti","Scelti reparto per reparto.","Un'infrastruttura unica per tutta l'azienda."),
     ("Adozione","Affidata alle singole persone.","Accompagnata su tre livelli, sui casi d'uso."),
     ("Dopo l'avvio","Competenze da costruire all'interno.","Un team che resta come supporto operativo.")]
OPSB=lambda lab="Dopo il percorso":'<div class="met rv"><p class="lab">'+lab+'</p><ol>'+''.join(f'<li><b>{a}</b> {b}</li>' for a,b in OPS)+'</ol></div>'
def WHYB(cls=''):
    return f'<div class="why {cls} rv"><p class="lab">Perché Dmood</p><div class="g">'+''.join(f'<div class="c-4"><h4>{a}</h4><p class="txt s">{b}</p></div>' for a,b in WHY)+'</div></div>'
CTA='<a class="lnk more rv" href="#">Prenota l\'assessment →</a>'
def S(inner,cls): return f'<section class="sec tm {cls}"><div class="w">{inner}</div></section>'
H=lambda t=TIT,s=SIDE:head(LAB,t,f'<p class="txt">{s}</p>')
POR=lambda k,cls='':f'<div class="por {cls}">{ico("ps")}<span>Ritratto</span></div>'
T=[]
T.append(("Tre ruoli in colonne","I tre ruoli riprendono i livelli del percorso, con il numero grande; sotto, cosa fa il team dopo e perché Dmood. Su carta chiara.",
 S(H()+OPSB()+'<div class="g blk p3">'+''.join(f'<div class="c-4 rv"><p class="pn">{n}</p><p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for n,l,t,d,k in R)+'</div>'+WHYB()+CTA,'s-lp')))
T.append(("Ritratti per ruolo","Su verde scuro: tre card con lo spazio per il ritratto del referente di ogni livello.",
 S(H()+OPSB()+'<div class="g blk p3c">'+''.join(f'<div class="c-4 tmc rv">{POR(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for n,l,t,d,k in R)+'</div>'+WHYB()+CTA,'s-night')))
T.append(("Domanda e risposta","Continua il tono domanda e risposta: e dopo il percorso? Poi i ruoli in righe e perché Dmood.",
 S(head(LAB,"E <em>dopo</em> il percorso?",'<p class="txt">Il team Dmood resta come supporto operativo: segue il modello AI First e lo fa evolvere insieme all\'azienda.</p>')+OPSB("Il supporto operativo")+'<div class="blk rows">'+''.join(f'<div class="g row rv"><p class="lab c-4 il">{ico(k)}{l}</p><h3 class="c-4">{t}</h3><p class="txt s c-4">{d}</p></div>' for n,l,t,d,k in R)+'</div>'+WHYB()+CTA,'s-lp')))
T.append(("Confronto","Parte dalla domanda dell'executive: perché affidarsi a Dmood. Confronto con un percorso interno, poi i ruoli del team. Su carta scura.",
 S(head(LAB,"Perché affidarsi a <em>Dmood</em>.",f'<p class="txt">{SIDE}</p>')+'<div class="blk rows"><div class="g row th"><span class="c-4"></span><p class="lab c-4">Con un percorso interno</p><p class="lab c-4 on">Con Dmood</p></div>'+''.join(f'<div class="g row rv"><p class="lab c-4">{a}</p><p class="txt s c-4 mut" data-h="Con un percorso interno">{b}</p><h3 class="c-4" data-h="Con Dmood">{c}</h3></div>' for a,b,c in CMP)+'</div><div class="g blk p3">'+''.join(f'<div class="c-4 rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for n,l,t,d,k in R)+'</div>'+CTA,'s-dp')))
T.append(("Durante e dopo","Due pannelli: il team durante il percorso e dopo, quando diventa supporto operativo. Su salvia.",
 S(H()+'<div class="g blk dd">'+'<div class="c-6 ddp wc rv"><p class="lab">Durante il percorso</p><h3>Formazione e affiancamento.</h3><p class="txt s">Il team forma management, IT e persone sugli strumenti e li accompagna sui casi d\'uso di ogni livello.</p></div>'+'<div class="c-6b ddp dkc2 rv"><p class="lab">Dopo il percorso</p><h3>Supporto operativo.</h3><ul>'+''.join(f'<li><b>{a}</b> {b}</li>' for a,b in OPS)+'</ul></div></div><div class="g blk p3">'+''.join(f'<div class="c-4 rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for n,l,t,d,k in R)+'</div>'+WHYB()+CTA,'s-sg')))
T.append(("Bento","Una tessera grande in verde scuro con il supporto operativo, tre tessere per i ruoli e una salvia per il perché Dmood. Su carta chiara.",
 S(H()+'<div class="blk tb"><div class="tbi big dkc2 rv"><p class="lab">Dopo il percorso</p><h3>Il supporto operativo.</h3><ul>'+''.join(f'<li><b>{a}</b> {b}</li>' for a,b in OPS)+'</ul></div>'+''.join(f'<div class="tbi wc rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for n,l,t,d,k in R)+'<div class="tbi sgc2 rv"><p class="lab">Perché Dmood</p>'+''.join(f'<p class="wl"><b>{a}</b> {b}</p>' for a,b in WHY)+'</div></div>'+CTA,'s-lp')))
T.append(("Card impilate","I tre ruoli salgono e si impilano mentre si scorre, dal bianco al verde scuro. Su carta scura.",
 S(H()+OPSB()+'<div class="blk tstk">'+''.join(f'<div class="tsc {["wc","sgc2","dkc2"][i]}" style="--i:{i}">{ico(k)}<div class="g"><div class="c-6"><p class="lab">{n} · {l}</p><h3 class="xl">{t}</h3></div><div class="c-r2"><p class="txt s">{d}</p></div></div></div>' for i,(n,l,t,d,k) in enumerate(R))+'</div>'+WHYB()+CTA,'s-dp')))
T.append(("Titolo fisso","Su verde scuro: titolo e perché Dmood restano fermi a sinistra, i ruoli scorrono a destra.",
 S('<div class="g fx"><div class="c-5 fxl"><p class="lab rv">'+LAB+'</p><h2 class="rv">'+TIT+'</h2><p class="txt rv">'+SIDE+'</p>'+OPSB()+CTA+'</div><div class="c-6r fxr">'+''.join(f'<div class="fxi tdk rv"><p class="pn">{n}</p><p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for n,l,t,d,k in R)+'<div class="fxi tsgw rv"><p class="lab">Perché Dmood</p>'+''.join(f'<p class="wl"><b>{a}</b> {b}</p>' for a,b in WHY)+'</div></div></div>','s-night')))
T.append(("Ritratti grandi","Tre ritratti grandi con il ruolo in sovrimpressione, poi il supporto operativo e perché Dmood. Su carta chiara.",
 S(H()+'<div class="g blk pg3">'+''.join(f'<div class="c-4 rv"><div class="por big">{ico("ps")}<span>Ritratto</span><div class="cap"><p class="lab">{l}</p><h3>{t}</h3></div></div><p class="txt s">{d}</p></div>' for n,l,t,d,k in R)+'</div>'+OPSB()+WHYB()+CTA,'s-lp')))
T.append(("Pannello centrato","Un pannello bianco centrato: il perché Dmood in tre numeri grandi, poi i ruoli in una riga. Su carta scura.",
 S(f'<div class="pnl2"><div class="ctr"><p class="lab rv">{LAB}</p><h2 class="rv">{TIT}</h2><p class="txt rv">{SIDE}</p></div><div class="g blk p3 cc">'+''.join(f'<div class="c-4 rv"><p class="pn">0{i+1}</p><h3>{a}</h3><p class="txt s">{b}</p></div>' for i,(a,b) in enumerate(WHY))+'</div><div class="rl rv">'+''.join(f'<div>{ico(k)}<div><p class="lab">{l}</p><p class="txt s"><b>{t}</b></p></div></div>' for n,l,t,d,k in R)+'</div></div>'+CTA,'s-dp')))
CSSTM=r"""
.pc{border-radius:0}.tm{border-radius:0 0 36px 36px;position:relative;z-index:1}
.s-sg{background:#D5DECB;color:var(--k)}.s-sg .ic{background:var(--k);color:var(--ink)}
.s-night{background:var(--k);color:var(--ink);--line:rgba(238,242,234,.16)}.s-night .ic{background:#1F3526;color:var(--ink)}
.tm .met{margin-top:40px}.tm .pn{background:none;border-radius:0;padding:0}
.why{margin-top:var(--blk);border-top:1px solid var(--line);padding-top:28px}.why .lab{margin:0 0 18px}.why .g{row-gap:24px}.why h4{font-size:var(--t-3);line-height:1.1;font-weight:600;letter-spacing:-.03em;margin:0 0 10px}.why .txt.s{margin:0}
.tm .more{display:inline-block;margin-top:var(--blk)}
.tmc{background:#17291D;border-radius:var(--r);padding:var(--pad)}.tmc h3{font-size:var(--t-3);line-height:1.1;margin:0 0 12px}
.por{position:relative;aspect-ratio:4/5;border-radius:18px;background:#1F3526;display:grid;place-items:center;margin-bottom:28px;overflow:hidden;color:var(--ink)}
.por .ic{width:72px;height:72px;border-radius:50%;background:rgba(238,242,234,.08);margin:0}.por .ic svg{width:34px;height:34px;opacity:.7}
.por>span{position:absolute;top:14px;left:16px;font-size:12px;font-weight:600;opacity:.5;letter-spacing:.04em;text-transform:uppercase}
.s-lp .por{background:#D5DECB;color:var(--k)}.s-lp .por .ic{background:rgba(14,26,18,.08);color:var(--k)}
.por.big{aspect-ratio:3/4;margin-bottom:18px}.por .cap{position:absolute;left:0;right:0;bottom:0;padding:22px;background:linear-gradient(transparent,rgba(14,26,18,.55));color:#fff}.por .cap .lab{margin:0 0 6px;opacity:.85}.por .cap h3{margin:0;font-size:var(--t-3);line-height:1.1}
.pg3{row-gap:40px}
.dd{row-gap:var(--gut)}.ddp{border-radius:var(--r);padding:var(--pad);min-height:320px}.ddp h3,.tbi h3{font-size:var(--t-3);line-height:1.1;margin:0 0 14px}.ddp .lab{margin:0 0 48px}
.ddp ul,.tbi ul{list-style:none;margin:0;padding:0}.ddp li,.tbi li{padding:12px 0;border-top:1px solid rgba(238,242,234,.16)}.ddp li b,.tbi li b{font-weight:600}
.tb{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gut)}.tbi{border-radius:var(--r);padding:var(--pad)}.tbi.big{grid-column:1/span 2;display:flex;flex-direction:column;justify-content:space-between;gap:40px}.tbi.big h3{font-size:var(--t-3x)}.tbi.sgc2{grid-column:auto}
.wl{margin:0 0 12px}.wl b{display:block;font-weight:600}
.tstk{margin-top:var(--blk)}.tsc{position:sticky;top:calc(90px + var(--i)*28px);border-radius:var(--r);padding:var(--pad);margin-bottom:80px;min-height:320px;display:flex;flex-direction:column;justify-content:space-between;gap:40px;box-shadow:0 -16px 40px rgba(14,26,18,.08)}.tsc:last-child{margin-bottom:0}.tsc .g{align-items:end}.tsc h3.xl{font-size:var(--t-3x);line-height:1.05;margin:0}.tsc .lab{margin:0 0 12px}
.tdk{background:#17291D!important;color:var(--ink)}.tsgw{background:#D5DECB!important;color:var(--k)}
.rl{margin-top:var(--blk);display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gut);border-top:1px solid var(--line);padding-top:28px}.rl>div{display:flex;gap:14px;align-items:flex-start}.rl .ic{margin:0;flex:none}.rl .lab{margin:0 0 4px}.rl .txt.s{margin:0}
.tm .pnl2 .p3>div{border:0;padding-top:0}
@media(max-width:860px){.tb,.rl{grid-template-columns:1fr}.tbi.big,.tbi.sgc2{grid-column:auto}.ddp{min-height:0}.ddp .lab{margin-bottom:24px}.tsc{min-height:0;margin-bottom:40px}.por.big{aspect-ratio:4/5}}
"""
pages=BASE2+''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">'+v[2]+'</div>' for i,v in enumerate(T))
a=pg.index('<div id="infra">');b=pg.index('</main>')
pg=pg[:a]+f'<div id="infra">{pages}</div>'+pg[b:]
pg=pg.replace(json.dumps([[v['name'],v['desc']] for v in VF],ensure_ascii=False),json.dumps([[v[0],v[1]] for v in T],ensure_ascii=False)).replace("benefici-v1/","team-v1/")
pg=pg.replace("scrollTo({top:0,behavior:'instant'})));","document.querySelector('.vr.on .tm').scrollIntoView({behavior:'instant'})));",1)
pg=pg.replace("</style>",CSSPC+CSSTM+"</style>",1)
pg=re.sub(r'<title>[^<]*</title>','<title>Dmood · sezione team, dieci alternative</title>',pg)
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Dieci alternative della sezione Team e modello operativo, dopo il percorso di formazione. Si votano dalla barra in basso.">',pg)
os.makedirs('/tmp/team',exist_ok=True);open('/tmp/team/index.html','w').write(pg);print(len(pg),pg.count('class="vr'),pg.count('class="sec tm'),'team-v1' in pg)
