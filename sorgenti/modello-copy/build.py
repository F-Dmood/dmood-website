# Copy «Come operiamo» per la sezione 1 (Fabio, 2026-12-15 11:59). apply(slot) riscrive la versione 10 «Pannello unico»
# con il copy completo (elenchi + numeri per ambito) e aggiorna i testi condivisi nelle altre versioni.
import re
LAB="Come operiamo"
H2="Due ambiti di intervento che estendono i benefici dell'AI a tutta l'organizzazione."
SIDE="Integriamo l'intelligenza artificiale nelle attività quotidiane delle persone e nei processi trasversali ai dipartimenti, partendo dai sistemi e dalle modalità di lavoro già in uso in azienda."
MI=dict(lab='Micro-processi',h3="Supportiamo l'operatività delle persone.",
 txt="Mettiamo a disposizione delle persone strumenti AI sicuri, affidabili e integrati con i sistemi e la conoscenza aziendale, a supporto delle attività quotidiane.",
 li=["Integrazione dell'AI nelle attività quotidiane",'Valorizzazione della conoscenza aziendale',"Governance e sicurezza nell'utilizzo dell'AI"],
 n='+40%',d="Qualità degli output nelle attività compatibili con le capacità dell'AI.",s=['Harvard Business School e BCG, 2023','Harvard Business School AI Institute'])
MA=dict(lab='Macro-processi',h3="Integriamo l'AI tra i dipartimenti.",
 txt="Interveniamo nei punti di connessione tra dipartimenti e nelle attività trasversali che, pur essendo rilevanti per l'azienda, non hanno una responsabilità chiaramente definita e vengono spesso trascurate.",
 li=['Connessione dei flussi di lavoro tra dipartimenti','Automazione delle attività di coordinamento','Presidio delle attività trasversali'],
 n='58%',d="Della giornata lavorativa è dedicato alle attività di coordinamento anziché al lavoro specialistico e strategico.",s=['Asana, Anatomy of Work Global Index, 2023'])
def _blk(h,start):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[start:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0: return start+t.end()
def _common(s):
    s=s.replace("Cos'è l'AI First?</p>",LAB+'</p>')
    s=re.sub(r"Il modello che estende i benefici dell'AI all'intera organizzazione\.",H2,s)
    s=re.sub(r"In un'azienda AI First l'intelligenza artificiale è parte integrante[^<]*",SIDE,s)
    s=s.replace('Amplifica le capacità delle persone.',MI['h3']).replace('Connette il lavoro dei dipartimenti.',MA['h3'])
    s=re.sub(r"L’AI affianca le persone nelle attività quotidiane[^<]*",MI['txt'],s)
    s=re.sub(r"L’AI interviene nelle attività di raccordo[^<]*",MA['txt'],s)
    s=s.replace('+25%',MI['n']).replace('>60%<','>'+MA['n']+'<')
    s=re.sub(r"di risultati di business per le aziende AI First entro il 2028",MI['d'].rstrip('.'),s)
    s=re.sub(r"del tempo di lavoro va nel coordinamento[^<·]*?interviene l'AI",MA['d'].rstrip('.'),s)
    s=s.replace('Gartner, 2025',MI['s'][0]).replace('Asana, Anatomy of Work Index',MA['s'][0])
    return s
def _half(icon,c):
    return (f'<div class="mq-h">{icon}<p class="lab">{c["lab"]}</p><h3>{c["h3"]}</h3><p class="txt s">{c["txt"]}</p>'
            f'<p class="lab mq-al">Ambiti di applicazione</p><ul class="mq-l">'+''.join(f'<li>{x}</li>' for x in c['li'])+'</ul></div>')
def _stat(c):
    return f'<p><b>{c["n"]}</b><span>{c["d"]}'+''.join(f'<i>{x}</i>' for x in c['s'])+'</span></p>'
def apply(slot):
    m=re.search(r'<div class="alt[^"]*" data-a="10">',slot);a=m.start();b=_blk(slot,a);alt=slot[a:b]
    icons=re.findall(r'<div class="mq-h">(<span class="ic[^"]*">.*?</span>)',alt)
    p=alt.index('<div class="mq-p rv">');pe=_blk(alt,p)
    panel=('<div class="mq-p rv"><div class="mq-hs">'+_half(icons[0],MI)+_half(icons[1],MA)+'</div>'
           '<div class="mq-f">'+_stat(MI)+_stat(MA)+'</div></div>')
    alt=alt[:p]+panel+alt[pe:]
    alt=alt.replace('<p class="lab blk rv ">I benefici e i numeri</p>','')
    return _common(slot[:a])+_common(alt)+_common(slot[b:])
CSS='''
.mq-p{margin-top:clamp(40px,4vw,56px)}
.mq-h{display:flex;flex-direction:column}.mq-h>.ic{align-self:flex-start}
.mq-al{margin:auto 0 0!important;padding-top:28px}
.mq-l{list-style:none;margin:12px 0 0;padding:0;border-top:1px solid rgba(18,19,20,.1)}
.mq-l li{font-size:15px;line-height:1.4;padding:11px 0;border-bottom:1px solid rgba(18,19,20,.1);color:#121314}
.mq-l li:last-child{border-bottom:0;padding-bottom:0}.mq-p .mq-h{padding-bottom:clamp(20px,2vw,28px)!important}
.mq-f i+i{margin-top:2px}
html.dkt .mq-l li{color:#EEF2EA}
@media(max-width:860px){.mq-p{display:flex;flex-direction:column}.mq-p .mq-hs,.mq-p .mq-f{display:contents}.mq-hs>.mq-h:first-child{order:1}.mq-f>p:first-child{order:2;border-top:1px solid rgba(18,19,20,.12)}.mq-hs>.mq-h+.mq-h{order:3}.mq-f>p+p{order:4}}
'''
