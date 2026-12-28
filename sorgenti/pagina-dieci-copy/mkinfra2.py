import re,json
src=open('/tmp/mkinfra.py').read().replace("open('/home/user/infra/index.html','w').write(html)","")
exec(src)
st=open('/tmp/mkst.py').read()
stcss=st[st.index('stcss=r"""')+10:st.index('"""',st.index('stcss=r"""')+10)]
PROV2=[('ChatGPT',icon('openai','v13.0.0/')),('Claude',icon('claude')),('Gemini',icon('googlegemini'))]
def lg(c=''): return f'<div class="i-lg {c}">'+''.join(f'<span class="i-li">{s}<b>{n}</b></span>' for n,s in PROV2)+'</div>'
R2=[("Multimodello","Il modello giusto per ogni attività.","Un AI gateway sceglie tra i modelli in base a qualità, costo e riservatezza."),
    ("Dati","I dati restano dell'azienda.","Un unico data layer collega i vostri sistemi e passa ai modelli solo il contesto utile."),
    ("Governance","Regole e costi in un unico punto.","Accessi, policy e consumi si gestiscono centralmente, per tutti i modelli.")]
LK='<a class="lnk i-more" href="#">Come funziona Dmood Intelligence →</a>'
def rows(R=R2):
    return '<div class="i-rows">'+''.join(f'<div class="i-row rv"><p class="i-lb">{a}</p><h3 class="i-rt">{b}</h3><p class="i-rd">{c}</p></div>' for a,b,c in R)+'</div>'
def qa(q,a,extra=''):
    return f'<div class="i-qa"><p class="i-qq">{q}</p><div><p class="i-ans">{a}</p>{lg("row sm")}{extra}</div></div>'
V=[]
# stacco: 0 nessuno speciale,1 stesso sfondo meta,2 linea,3 carta scura,4 carta chiara,6 verde scuro,7 pannello
V.append(("Domanda e risposta",1,"Stesso sfondo, spazio dimezzato","La versione che hai scelto, con il copy più asciutto.",
 f'<section class="sec paper i-s"><div class="w">{qa("Perché non usare <em>direttamente</em> i provider?","I provider offrono i modelli. Un\'azienda ha bisogno di un sistema che li governi.")}{rows()}{LK}</div></section>'))
V.append(("La domanda del manager",3,"Carta di un tono più scuro","La domanda come la farebbe un manager, con i nomi che conosce. La risposta in una frase.",
 f'<section class="sec paper i-s"><div class="w">{qa("Abbiamo già ChatGPT. <em>Cosa serve di più?</em>","Un modello risponde alle domande. Un\'infrastruttura fa lavorare l\'AI dentro l\'azienda.")}{rows()}{LK}</div></section>'))
V.append(("Centrata",6,"Verde scuro","Domanda al centro, risposta sotto, tre benefici in tre colonne centrate.",
 f'<section class="sec night i-s i-ctr i-dk"><div class="w"><p class="i-qq">Perché non usare <em>direttamente</em> i provider?</p><p class="i-ans c">I provider offrono i modelli. Un\'infrastruttura li porta in tutti i processi.</p>{lg("row c sm")}<div class="i-3">'+''.join(f'<div class="i-r rv"><p class="i-lb">{a}</p><h3 class="i-rt">{b}</h3><p class="i-rd">{c}</p></div>' for a,b,c in R2)+f'</div>{LK}</div></section>'))
CMP=[("Un modello alla volta","Tutti i modelli, scelti per ogni attività"),("Le domande delle persone","I vostri sistemi e dati, in un unico data layer"),("Un account per persona","Regole, accessi e costi in un unico punto")]
V.append(("Cosa danno, cosa aggiunge",7,"Pannello bianco sulla carta","Dopo la domanda, due colonne: cosa danno i provider e cosa aggiunge l'infrastruttura. Tre righe.",
 f'<section class="sec paper i-s"><div class="w">{qa("Perché non usare <em>direttamente</em> i provider?","I provider danno il modello. L\'infrastruttura aggiunge tutto ciò che serve per usarlo in azienda.")}<div class="i-cmp"><div class="i-ch c2"><span>I provider danno</span><span class="on">L\'infrastruttura aggiunge</span></div>'+''.join(f'<div class="i-cr c2 rv"><span class="i-co">{a}</span><span class="i-cn">{b}</span></div>' for a,b in CMP)+f'</div>{LK}</div></section>'))
V.append(("Domanda fissa",4,"Carta di un tono più chiaro","La sezione si ferma: la domanda resta a sinistra, a destra le tre risposte si susseguono con lo scroll.",
 f'<section class="paper i-s i-pin"><div class="i-pt"><div class="i-ps"><div class="w i-pg"><div class="i-pl"><p class="i-qq">Perché non usare <em>direttamente</em> i provider?</p><p class="i-ans">I provider offrono i modelli. Un\'azienda ha bisogno di un sistema che li governi.</p>{lg("row sm")}<div class="i-dots"><span></span><span></span><span></span></div></div><div class="i-pr">'+''.join(f'<div class="i-pp" data-k="{i}"><div class="i-r"><span class="i-n">0{i+1}</span><p class="i-lb">{R2[i][0]}</p><h3 class="i-rt">{R2[i][1]}</h3><p class="i-rd">{R2[i][2]}</p></div></div>' for i in range(3))+f'</div></div></div></div><div class="w i-pend">{LK}</div></section>'))
V.append(("Una frase per motivo",2,"Stesso sfondo con una linea","La domanda in grande, la risposta, poi tre frasi brevi senza descrizioni. La versione più essenziale.",
 f'<section class="sec paper i-s"><div class="w"><div class="i-hd"><span class="eb">La domanda che ci fanno più spesso</span><p class="i-qq">Perché non usare <em>direttamente</em> i provider?</p></div><div class="i-one">'+''.join(f'<p class="rv"><span>0{i+1}</span>{R2[i][1]}</p>' for i in range(3))+f'</div>{lg("row sm")}{LK}</div></section>'))
QQ=[("Possiamo usare più modelli?","Sì. Un AI gateway sceglie il più adatto per ogni attività."),("Dove restano i dati?","Nell'azienda, in un unico data layer collegato ai vostri sistemi."),("Chi decide le regole?","Voi, da un unico punto, per tutti i modelli.")]
V.append(("Tre domande, tre risposte",1,"Stesso sfondo, spazio dimezzato","Dopo la domanda principale, le tre domande che seguono nella testa di un manager, con una risposta di una riga.",
 f'<section class="sec paper i-s"><div class="w">{qa("Perché non usare <em>direttamente</em> i provider?","I provider offrono i modelli. Per usarli in azienda servono tre risposte in più.")}<div class="i-faq">'+''.join(f'<div class="rv"><p class="i-fq">{a}</p><p class="i-fa">{b}</p></div>' for a,b in QQ)+f'</div>{LK}</div></section>'))
V.append(("Card che si impilano",6,"Verde scuro","Domanda e risposta in alto; i tre benefici in card che salgono e si impilano mentre scorri.",
 f'<section class="sec night i-s i-dk"><div class="w">{qa("Perché non usare <em>direttamente</em> i provider?","I provider offrono i modelli. Un\'azienda ha bisogno di un sistema che li governi.")}<div class="i-stk">'+''.join(f'<div class="i-sc d{i}" style="--i:{i}"><div class="i-r"><span class="i-n">0{i+1}</span><p class="i-lb">{R2[i][0]}</p><h3 class="i-rt">{R2[i][1]}</h3><p class="i-rd">{R2[i][2]}</p></div></div>' for i in range(3))+f'</div>{LK}</div></section>'))
V.append(("Domanda nel pannello",7,"Pannello bianco sulla carta","Tutta la sezione in un pannello: domanda a sinistra, risposta e benefici a destra in un elenco compatto.",
 f'<section class="sec paper i-s"><div class="w"><div class="i-pn"><div><p class="i-qq sm">Perché non usare <em>direttamente</em> i provider?</p>{lg("row sm")}</div><div><p class="i-ans">I provider offrono i modelli. Un\'azienda ha bisogno di un sistema che li governi.</p><ul class="i-ul">'+''.join(f'<li class="rv"><b>{R2[i][1]}</b>{R2[i][2]}</li>' for i in range(3))+f'</ul></div></div>{LK}</div></section>'))
V.append(("Risposta che si accende",3,"Carta di un tono più scuro","La risposta è una frase grande che si accende parola per parola con lo scroll; sotto, i tre benefici in riga.",
 f'<section class="sec paper i-s"><div class="w"><p class="i-q2">Perché non usare direttamente i provider?</p><p class="i-lit" id="lit">I provider offrono i modelli. Dmood Intelligence li fa lavorare insieme, con i vostri dati e le vostre regole.</p>{lg("row sm")}<div class="i-3">'+''.join(f'<div class="i-r rv"><p class="i-lb">{a}</p><h3 class="i-rt">{b}</h3><p class="i-rd">{c}</p></div>' for a,b,c in R2)+f'</div>{LK}</div></section>'))
css2=r"""
.i-ans.c{max-width:30em;margin:24px auto 0}
.i-ctr .i-qq{max-width:14em;margin:0 auto}
.i-dk .i-qq,.i-dk .i-rt{color:var(--ink)}.i-dk .i-ans{color:var(--ink)}.i-dk .i-row{border-color:rgba(238,242,234,.18)}
.i-ch.c2,.i-cr.c2{grid-template-columns:1fr 1.3fr}
.i-one{margin-top:clamp(56px,7vw,100px);border-top:1px solid rgba(14,26,18,.18)}
.i-one p{margin:0;display:grid;grid-template-columns:80px 1fr;align-items:baseline;font-size:clamp(28px,3.4vw,52px);font-weight:600;letter-spacing:-.055em;line-height:1.05;padding:clamp(24px,3vw,40px) 0;border-bottom:1px solid rgba(14,26,18,.18)}
.i-one p span{font-size:15px;letter-spacing:0;opacity:.45}
.i-faq{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gut);margin-top:clamp(56px,7vw,100px)}
.i-faq>div{border-top:2px solid var(--k);padding-top:24px}
.i-fq{margin:0;font-size:clamp(24px,2.2vw,32px);font-weight:600;letter-spacing:-.05em;line-height:1.1}
.i-fa{margin:14px 0 0;font-size:18px;line-height:1.45;opacity:.75}
.i-sc.d0{background:#17291D;color:var(--ink)}.i-sc.d1{background:#1F3526;color:var(--ink)}.i-sc.d2{background:var(--paper);color:var(--k)}.i-sc.d2 .i-rt{color:var(--k)}.i-pl .i-ans{margin-top:24px}
.i-sc .i-r{display:grid;grid-template-columns:1fr 1fr;gap:12px 48px;width:100%;align-items:end}.i-sc .i-n,.i-sc .i-lb{grid-column:1/-1}.i-sc .i-rt{font-size:clamp(30px,3.4vw,52px)}.i-sc .i-rd{margin:0}
.i-pn{display:grid;grid-template-columns:1fr 1.1fr;gap:clamp(32px,5vw,80px)}
.i-qq.sm{font-size:clamp(34px,3.6vw,56px)}
.i-ul{list-style:none;margin:36px 0 0;padding:0}.i-ul li{border-top:1px solid rgba(14,26,18,.15);padding:20px 0;font-size:17px;line-height:1.45;color:#4F564F}.i-ul b{display:block;color:var(--k);font-size:clamp(20px,1.8vw,26px);letter-spacing:-.04em;margin-bottom:4px}
.i-q2{margin:0 0 28px;font-size:15px;font-weight:600;color:#5A5A5A}
.i-lit{margin:0;font-size:var(--h2);font-weight:600;letter-spacing:-.06em;line-height:1.05;max-width:16em}
.i-lit .wd{color:rgba(14,26,18,.18);transition:color .6s}.i-lit .wd.on{color:var(--k)}
@media(max-width:860px){.i-faq,.i-pn,.i-ch.c2,.i-cr.c2{grid-template-columns:1fr}.i-ch.c2{display:none}.i-cr.c2 .i-co::before{content:"I provider danno: "}.i-cr.c2 .i-cn::before{content:"L'infrastruttura aggiunge:"}.i-one p{grid-template-columns:44px 1fr}.i-sc .i-r{grid-template-columns:1fr}}
"""
vs=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}" data-s="{v[1]}">{v[4]}</div>' for i,v in enumerate(V))
OLDMETA=json.dumps(META,ensure_ascii=False)
META=[[v[0],f"{v[3]} Stacco: {v[2].lower()}."] for v in V]
html2=html.replace(html[html.index('<div id="infra">'):html.index('<section class="next">')],f'<div id="infra">{vs}</div>\n')
html2=html2.replace(OLDMETA,json.dumps(META,ensure_ascii=False))
html2=html2.replace("vrs.forEach(v=>v.classList.toggle('on',+v.dataset.v===cur));","vrs.forEach(v=>v.classList.toggle('on',+v.dataset.v===cur));document.body.className='s'+vrs[cur-1].dataset.s;")
html2=html2.replace("'infra-v1/","'infra-v2/")
html2=html2.replace("go(1,false);","""go(1,false);
const lit=document.getElementById('lit');lit.innerHTML=lit.textContent.split(' ').map(w=>`<span class="wd">${w}</span>`).join(' ');const lw=[...lit.querySelectorAll('.wd')];
const litS=()=>{if(!lit.offsetParent)return;const r=lit.getBoundingClientRect();const p=clamp((innerHeight*.85-r.top)/(r.height+innerHeight*.35));const n=motion?Math.round(p*lw.length):lw.length;lw.forEach((w,i)=>w.classList.toggle('on',i<n))};
addEventListener('scroll',()=>requestAnimationFrame(litS),{passive:true});""")
html2=html2.replace("go=(n,scroll)=>{","go=(n,scroll)=>{setTimeout(()=>{typeof litS==='function'&&litS()},50);")
html2=html2.replace("<title>Dmood · perché un'infrastruttura sopra i provider</title>","<title>Dmood · perché non bastano i provider, dieci prove</title>")
html2=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Dieci prove della terza sezione della Home Dmood costruite sulla versione domanda e risposta: perché non usare direttamente i provider (ChatGPT, Claude, Gemini). In sequenza con hero e AI First, con gli stacchi votati. Si votano dalla barra in basso.">',html2)
html2=html2.replace("</style>",stcss+css2+"</style>")
import os;os.makedirs('/home/user/infra2/img',exist_ok=True)
open('/home/user/infra2/index.html','w').write(html2)
print(len(html2),html2.count('class="vr'))
