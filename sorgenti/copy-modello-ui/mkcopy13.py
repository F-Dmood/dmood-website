import re,json,os
_src=open('/tmp/mkperc_v.py').read()
exec(_src[:_src.index('pages=BASEPAGE')])
EYE="Cos'è il modello AI First"
HERO_=hero("Guidiamo le organizzazioni",'verso il modello <em class="lime">AI First.</em>',"Installiamo l'infrastruttura di intelligenza artificiale, formiamo le persone a usarla e restiamo accanto all'azienda quando il modello è a regime.")
ARG="Le aziende che adottano il modello AI First ottengono molto più dei benefici comuni dell'AI. Oltre all'operatività dei singoli, l'azienda può finalmente connettere reparti, conoscenza e processi, assicurando la continuità del flusso di lavoro."
MI=("Nei micro processi","Le attività diventano più rapide, precise e affidabili. Maggiori performance, con risultati migliori.")
MA=("Nei macro processi","Dipendenze, colli di bottiglia e informazioni vengono gestiti interamente dall'AI. I singoli dipartimenti sono collegati da un cervello centrale, che lavora per costruire un'unica, grande conoscenza aziendale.")
NUMS=[('+25%','di risultati di business per le aziende AI First entro il 2028.','Gartner, 2025'),('60%','del tempo di lavoro va nel coordinamento: è lo spazio in cui interviene l\'AI.','Asana, Anatomy of Work Index')]
V=[("Il tuo copy","Il copy di Fabio, con il \"3 volte\" nel titolo (dato da verificare).","Il futuro, che rende le aziende 3 volte più performanti."),
   ("Senza il moltiplicatore","Stesso copy, titolo senza il \"3 volte\" finché non c'è una fonte.","Il futuro, che rende le aziende più performanti.")]
def sec(v):
    n,d,t=v
    box=lambda b,cls,k:f'<div class="c-6 {cls} lv rv">{ico(k)}<h3>{b[0]}</h3><p class="txt s">{b[1]}</p></div>'
    boxes=f'<div class="g blk">{box(MI,"lt","mi")}{box(MA,"c-6b dk","ma")}</div>'
    nm='<div class="g blk nums"><p class="lab c-12">I numeri</p><p class="nin c-12">Un\'azienda AI First può ottenere grandi risultati.</p>'+''.join(f'<div class="c-4 rv"><p class="num">{a}</p><p class="txt s">{b}</p><p class="src">Fonte: {c}</p></div>' for a,b,c in NUMS)+'</div>'
    return f'<section class="sec paper aif ch"><div class="w">{head(EYE,t,f"<p class=txt>{ARG}</p>")}{boxes}{nm}</div></section>'
CSSC=r""".nin{font-size:var(--t-3);font-weight:600;letter-spacing:-.02em;margin:0 0 12px}.ch{border-radius:0 0 36px 36px;position:relative;z-index:1}
.ch .hd h2{margin:0}.cb{align-items:start;row-gap:40px}.arg{margin:0 0 22px;max-width:34em}.c-r5{grid-column:8/span 5}
.bx{background:#fff;border-radius:var(--r);padding:var(--pad)}.bxt{font-weight:600;font-size:clamp(19px,1.5vw,22px);margin:0 0 18px}
.bx ul{list-style:none;margin:0;padding:0}.bx li{display:flex;gap:12px;align-items:baseline;padding:9px 0;font-size:var(--t-b)}.bx li:before{content:"";flex:none;width:9px;height:9px;border-radius:2px;background:var(--k);transform:translateY(-2px)}
.bxn{margin:22px 0 0;padding-top:18px;border-top:1px solid var(--line);font-size:16px;line-height:1.45}.bxn b{font-size:30px;letter-spacing:-.03em;margin-right:6px}.bxn span{display:block;opacity:.55;font-size:13px;margin-top:4px}
@media(max-width:860px){.c-r5{grid-column:1/-1}}"""
pages=HERO_+''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">'+sec(v)+'</div>' for i,v in enumerate(V))
a=pg.index('<div id="infra">');b=pg.index('</main>')
pg=pg[:a]+f'<div id="infra">{pages}</div>'+pg[b:]
pg=pg.replace(json.dumps([[v['name'],v['desc']] for v in VF],ensure_ascii=False),json.dumps([[v[0],v[1]] for v in V],ensure_ascii=False)).replace("benefici-v1/","copy-modello-fabio/")
pg=pg.replace("scrollTo({top:0,behavior:'instant'})));","document.querySelector('.vr.on .ch').scrollIntoView({behavior:'instant'})));",1)
pg=pg.replace("</style>",CSSPC+CSSC+"</style>",1)
pg=re.sub(r'<title>[^<]*</title>','<title>Dmood · Cos\'è il modello AI First, il copy di Fabio</title>',pg)
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Cinque versioni del copy di Cos\'è il modello AI First nello stile del company profile: titolino, titolo di contesto, testo che argomenta, box con le voci.">',pg)
os.makedirs('/home/user/copy13',exist_ok=True);open('/home/user/copy13/index.html','w').write(pg);print(len(pg),pg.count('class="vr'),pg.count('aif ch'))
