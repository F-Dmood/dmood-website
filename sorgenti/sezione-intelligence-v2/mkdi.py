import re,json,os
exec(open('/tmp/mkarm.py').read())
IC.update({'con':'<path d="M3 6h5a6 6 0 0 1 0 12H3z"/><path d="M21 6h-5a6 6 0 0 0 0 12h5z"/>'})
EB="Dmood Intelligence"
H="L'infrastruttura per diventare <em>AI First</em>."
SUBT="Un'unica piattaforma, integrata nei sistemi aziendali, dà all'azienda gli strumenti per iniziare il percorso: dal lavoro delle persone ai processi tra le funzioni."
F=[('dat',"Infrastruttura integrata","Un unico ambiente, collegato ai sistemi aziendali.","Modelli, dati e regole in un solo posto, pronto per ogni funzione."),
   ('ma',"Mappa della conoscenza","L'azienda impara come lavora.","Documenti, procedure e competenze diventano un patrimonio accessibile a tutti."),
   ('con',"AI Connect","Dipartimenti e persone, collegati.","Le informazioni arrivano a chi ne ha bisogno, quando serve."),
   ('mi',"My Agent","Un assistente per ogni persona.","Conosce il ruolo, i documenti e le regole di chi lo usa."),
   ('gov',"AI Flows","Il lavoro ripetitivo va avanti da solo.","Report, aggiornamenti e passaggi tra funzioni si automatizzano, sotto la supervisione delle persone.")]
LINK='<a class="lnk more rv" href="#">Scopri Dmood Intelligence →</a>'
def hd(side=SUBT,eb=EB,h=H): return head(eb,h,f'<p class="txt">{side}</p>')
def card(f,cls='',big=False,num=None):
    k,l,t,d=f
    return f'<div class="dc {cls} rv">{ico(k)}<p class="lab">{l}</p><h3{" class=xl" if big else ""}>{t}</h3><p class="txt s">{d}</p></div>'
def sec(inner,cls='paper'): return f'<section class="sec {cls} di"><div class="w">{inner}</div></section>'
UI='''<div class="ui rv" aria-hidden="true"><div class="ui-top"><span></span><span></span><span></span><b>My Agent</b></div>
<div class="ui-b"><div class="ui-side"><p class="on">Oggi</p><p>Flussi</p><p>Conoscenza</p><p>Connessioni</p></div>
<div class="ui-main"><p class="ui-q">Prepara il report di avanzamento per la direzione.</p><div class="ui-a"><p>Ho raccolto gli aggiornamenti da Operations e Amministrazione.</p><div class="ui-doc"><i></i><span>Report avanzamento · dicembre</span><em>Pronto</em></div></div>
<div class="ui-flow"><p class="lab">AI Flows attivi</p><div><span>Report mensile</span><em class="ok">In corso</em></div><div><span>Aggiornamento inventario</span><em>Completato</em></div></div></div></div></div>'''
V=[]
V.append(("Righe sulla griglia","Le cinque voci come righe, sulla stessa griglia della sezione provider: icona ed etichetta, titolo, testo.",
 sec(hd()+'<div class="blk rows">'+''.join(f'<div class="g row rv"><p class="lab c-4 il">{ico(k)}{l}</p><h3 class="c-4">{t}</h3><p class="txt s c-4">{d}</p></div>' for k,l,t,d in F)+'</div>'+LINK)))
V.append(("Bento","L'infrastruttura in un grande blocco scuro; le altre quattro voci in tessere chiare intorno.",
 sec(hd()+f'<div class="blk bn">{card(F[0],"k big",True)}{card(F[1],"w")}{card(F[2],"w")}{card(F[3],"w")}{card(F[4],"w")}</div>'+LINK)))
V.append(("Persone e azienda","Riprende i due livelli di AI First: strumenti per le persone a sinistra, per l'azienda a destra in scuro. Sotto, l'infrastruttura che li regge.",
 sec(hd()+f'<div class="g blk two"><div class="c-4 col rv"><p class="lab">Per le persone</p>{card(F[3],"pl0")}{card(F[4],"pl0")}</div><div class="c-8 col k rv"><p class="lab">Per l\'azienda</p><div class="g2">{card(F[1],"pl0")}{card(F[2],"pl0")}</div></div></div><div class="base rv">{ico("dat")}<div><p class="lab">{F[0][1]}</p><h3>{F[0][2]}</h3></div><p class="txt s">{F[0][3]}</p></div>'+LINK)))
ST=[("Si parte dalle persone",[F[3]]),("L'azienda impara",[F[1]]),("Le funzioni si collegano",[F[2],F[4]])]
V.append(("Tre tappe","Gli strumenti nell'ordine del percorso: si parte dalle persone, l'azienda impara, le funzioni si collegano. L'infrastruttura in apertura.",
 sec(hd()+f'<div class="base top rv">{ico("dat")}<div><p class="lab">{F[0][1]}</p><h3>{F[0][2]}</h3></div><p class="txt s">{F[0][3]}</p></div><div class="g steps">'+''.join(f'<div class="c-4 stp rv"><p class="sn">0{i+1}</p><h3 class="xl">{t}</h3>'+''.join(f'<div class="mini">{ico(f[0])}<div><b>{f[1]}</b><span>{f[2]}</span></div></div>' for f in fs)+'</div>' for i,(t,fs) in enumerate(ST))+'</div>'+LINK)))
V.append(("Elenco e schermata","A sinistra le cinque voci in un elenco compatto; a destra una schermata di My Agent come immagine di prodotto.",
 sec(hd()+f'<div class="g blk"><div class="c-5 lst">'+''.join(f'<div class="li rv">{ico(k)}<div><p class="lab">{l}</p><h3>{t}</h3></div></div>' for k,l,t,d in F)+f'</div><div class="c-7r">{UI}</div></div>'+LINK)))
V.append(("Card che si impilano","Le cinque voci in card che salgono e si impilano mentre scorri; l'ultima chiude in scuro.",
 sec(hd()+'<div class="blk stk">'+''.join(f'<div class="sc c{i%3}" style="--i:{i}">{ico(k)}<div class="g"><div class="c-6"><p class="lab">{l}</p><h3 class="xl">{t}</h3></div><p class="txt s c-r2">{d}</p></div></div>' for i,(k,l,t,d) in enumerate(F))+'</div>'+LINK)))
V.append(("Centrata, icone in riga","Titolo al centro e cinque voci in riga con icona, nome e una frase. La più essenziale.",
 sec(f'<div class="ctr"><p class="lab rv">{EB}</p><h2 class="rv">{H}</h2><p class="txt rv">{SUBT}</p></div><div class="blk five">'+''.join(f'<div class="rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3></div>' for k,l,t,d in F)+'</div><div class="ctr">'+LINK+'</div>')))
V.append(("Verde scuro","Sezione scura per staccare dal provider: quattro strumenti in griglia due per due, l'infrastruttura come fascia di base.",
 sec(hd()+f'<div class="blk g22">{card(F[3],"d")}{card(F[4],"d")}{card(F[1],"d")}{card(F[2],"d")}</div><div class="base d rv">{ico("dat")}<div><p class="lab">{F[0][1]}</p><h3>{F[0][2]}</h3></div><p class="txt s">{F[0][3]}</p></div>'+LINK,'night')))
V.append(("Tessere salvia","Cinque tessere piene, alternate tra salvia e bianco, ognuna con l'icona grande e una sola frase.",
 sec(hd()+'<div class="blk tiles">'+''.join(f'<div class="tl {"sg" if i%2==0 else "wh"} rv">{ico(k)}<div><p class="lab">{l}</p><h3>{t}</h3></div></div>' for i,(k,l,t,d) in enumerate(F))+'</div>'+LINK)))
V.append(("Domanda e risposta","Continua il tono della sezione provider: una domanda diretta, la risposta in una frase, poi le cinque voci.",
 sec(head(EB,"Da dove si <em>comincia</em>?",f'<p class="txt">Da un\'infrastruttura che dà all\'azienda gli strumenti per il nuovo modello, già dal primo giorno.</p>')+'<div class="blk rows">'+''.join(f'<div class="g row rv"><p class="lab c-4 il">{ico(k)}{l}</p><h3 class="c-4">{t}</h3><p class="txt s c-4">{d}</p></div>' for k,l,t,d in F)+'</div>'+LINK)))
CSSD=r"""
.inf{border-radius:0;padding-bottom:calc(var(--sec)*.5)}.inf .w::after{content:"";display:block;height:1px;background:var(--line);margin-top:calc(var(--sec)*.5)}
.di{padding-top:calc(var(--sec)*.5);border-radius:0 0 36px 36px;position:relative;z-index:1}
.night.di{padding-top:var(--sec);background:var(--k);color:var(--ink)}
.night .lab{opacity:.6}
.c-5{grid-column:1/span 5}.c-7r{grid-column:7/span 6}.c-r2{grid-column:8/span 5;align-self:end}
.dc{border-radius:var(--r);padding:var(--pad);display:flex;flex-direction:column}.dc .txt.s{margin-top:12px}
.dc.w{background:#fff}.dc.k{background:var(--k);color:var(--ink)}.dc.k .ic,.k .ic,.night .ic,.d .ic{background:#1F3526;color:var(--ink)}.dc.d{background:#17291D}
.dc.pl0{padding:0;margin-top:28px}
.bn{display:grid;grid-template-columns:repeat(12,1fr);gap:var(--gut)}.bn .dc{grid-column:span 3;min-height:300px;justify-content:flex-end}.bn .dc.big{grid-column:1/span 6;grid-row:span 2;justify-content:flex-end}
.bn .dc.big .ic{margin-bottom:auto}
.two .col{border-radius:var(--r);padding:var(--pad) 0}.two .col.k{background:var(--k);color:var(--ink);padding:var(--pad)}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:var(--gut) 40px}
.base{margin-top:var(--gut);display:grid;grid-template-columns:auto 1fr 1fr;gap:24px;align-items:center;background:#fff;border-radius:var(--r);padding:var(--pad)}.base .ic{margin:0}.base .lab{margin-bottom:6px}.base .txt.s{margin:0}
.base.top{margin-top:var(--blk)}.base.d{background:#17291D}
.steps{margin-top:var(--gut);row-gap:var(--gut)}.stp{border-top:2px solid var(--k);padding-top:24px}.sn{margin:0 0 12px;font-size:14px;font-weight:600;opacity:.45}
.stp h3.xl{margin-bottom:28px}
.mini{display:flex;gap:14px;align-items:flex-start;margin-top:16px}.mini .ic{margin:0;width:40px;height:40px;border-radius:12px;flex:none}.mini .ic svg{width:20px;height:20px}.mini b{display:block;font-size:15px}.mini span{font-size:16px;opacity:.72}
.lst .li{display:flex;gap:20px;align-items:center;padding:20px 0;border-bottom:1px solid var(--line)}.lst .li:first-child{border-top:1px solid var(--line)}.lst .ic{margin:0;flex:none}.lst .lab{margin-bottom:4px}
.ui{background:#fff;border-radius:var(--r);box-shadow:0 30px 80px rgba(14,26,18,.14);overflow:hidden;font-size:15px}
.ui-top{display:flex;gap:6px;align-items:center;padding:14px 18px;border-bottom:1px solid var(--line)}.ui-top span{width:10px;height:10px;border-radius:50%;background:#D9D5CC}.ui-top b{margin-left:12px;font-size:14px}
.ui-b{display:grid;grid-template-columns:150px 1fr;min-height:400px}.ui-side{background:#F4F2EE;padding:18px}.ui-side p{margin:0 0 6px;padding:8px 12px;border-radius:10px;opacity:.65}.ui-side p.on{background:#D5DECB;opacity:1;font-weight:600}
.ui-main{padding:22px;display:flex;flex-direction:column;gap:16px}
.ui-q{align-self:flex-end;margin:0;background:var(--k);color:var(--ink);padding:12px 16px;border-radius:16px 16px 4px 16px;max-width:80%}
.ui-a p{margin:0 0 10px;opacity:.8}.ui-doc{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:12px;padding:12px}.ui-doc i{width:28px;height:34px;border-radius:6px;background:#D5DECB}.ui-doc span{flex:1;font-weight:600}.ui-doc em,.ui-flow em{font-style:normal;font-size:13px;padding:4px 10px;border-radius:99px;background:#EEF2EA}
.ui-flow{margin-top:auto;border-top:1px solid var(--line);padding-top:14px}.ui-flow .lab{margin-bottom:8px}.ui-flow div{display:flex;justify-content:space-between;padding:8px 0}.ui-flow em.ok{background:var(--k);color:var(--lime)}
.stk{margin-top:var(--blk)}.sc{position:sticky;top:calc(80px + var(--i)*22px);margin-bottom:8vh;border-radius:var(--r);padding:clamp(32px,3.6vw,56px);min-height:min(340px,48vh);display:flex;flex-direction:column;justify-content:space-between;background:#fff;box-shadow:0 -18px 40px rgba(14,26,18,.08)}
.sc.c1{background:#D5DECB}.sc.c1 .ic{background:#fff}.ui em{font-family:inherit}.sc.c2{background:var(--k);color:var(--ink)}.sc.c2 .ic{background:#1F3526;color:var(--ink)}.sc:last-child{margin-bottom:0}.sc .g{align-items:end}
.ctr{text-align:center}.ctr h2{max-width:13em;margin:0 auto}.ctr .txt{margin:24px auto 0}.ctr .more{margin-top:var(--blk)}
.five{display:grid;grid-template-columns:repeat(5,1fr);gap:var(--gut);text-align:left}.five>div{border-top:1px solid var(--line);padding-top:24px}.five .ic{margin-bottom:20px}.five h3{font-size:clamp(19px,1.6vw,24px)}
.g22{display:grid;grid-template-columns:1fr 1fr;gap:var(--gut)}.g22 .dc{min-height:240px;justify-content:flex-end}.g22 .dc .ic{margin-bottom:auto}
.tiles{display:grid;grid-template-columns:repeat(6,1fr);gap:var(--gut)}.tl{grid-column:span 2;border-radius:var(--r);padding:var(--pad);min-height:280px;display:flex;flex-direction:column;justify-content:space-between}
.tl:nth-child(4),.tl:nth-child(5){grid-column:span 3}.tl.sg{background:#D5DECB}.tl.sg .ic{background:var(--k);color:var(--ink)}.tl.wh{background:#fff}.tl .ic{width:64px;height:64px;border-radius:18px}.tl .ic svg{width:32px;height:32px}
@media(max-width:860px){
 .c-5,.c-7r,.c-r2{grid-column:1/-1}.c-7r{margin-top:var(--blk)}
 .bn,.g22,.tiles,.five,.g2{grid-template-columns:1fr}.bn .dc,.bn .dc.big,.tl,.tl:nth-child(4),.tl:nth-child(5){grid-column:auto;grid-row:auto;min-height:0}
 .bn .dc.big .ic{margin-bottom:28px}.g22 .dc{min-height:0}.g22 .dc .ic{margin-bottom:28px}
 .two .col{padding:0}.two .col.k{margin-top:var(--gut);padding:var(--pad)}
 .base{grid-template-columns:1fr}.five{gap:28px}
 .ui-b{grid-template-columns:1fr}.ui-side{display:none}
 .sc{position:relative;top:auto;margin-bottom:12px;min-height:0;gap:24px}
 .tl{min-height:0;gap:24px}
}
"""
vs2=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{v[2]}</div>' for i,v in enumerate(V))
META2=[[v[0],v[1]] for v in V]
pg=out
pg=pg.replace(pg[pg.index('<div id="infra">'):pg.index('</main>')],VA+f'<div id="infra">{vs2}</div>')
pg=pg.replace(json.dumps(META,ensure_ascii=False),json.dumps(META2,ensure_ascii=False)).replace("armonia-v1/","intelligence-v1/")
pg=pg.replace("go(1);","go(1);document.querySelectorAll('.vb .pv,.vb .nx').forEach(b=>b.addEventListener('click',()=>document.getElementById('infra').scrollIntoView({behavior:'instant'})));")
pg=pg.replace("</style>",CSSD+"</style>")
pg=pg.replace("<title>Dmood · versione armonizzata</title>","<title>Dmood · sezione Dmood Intelligence, dieci alternative</title>")
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Dieci alternative della sezione Dmood Intelligence dopo hero, AI First e provider: infrastruttura integrata, mappa della conoscenza, AI Connect, My Agent, AI Flows, raccontati come benefici. Si votano dalla barra in basso.">',pg)
os.makedirs('/home/user/di',exist_ok=True);open('/home/user/di/index.html','w').write(pg);print(len(pg),pg.count('class="vr'))
