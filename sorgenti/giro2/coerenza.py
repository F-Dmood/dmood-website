# Fabio 28/12 11:53: coerenza tra le sezioni. 1) sempre «AI», mai «intelligenza artificiale» (manifesto escluso: è un testo a parte).
# 2) descrizione sempre sotto il titolo, anche in Intelligence, Formazione e Supporto operativo.
import re
def apply_co(h):
    mi=h.index('class="mf-in"')
    a,b=h[:mi],h[mi:]
    for o,n in [('dell’intelligenza artificiale','dell’AI'),('l’intelligenza artificiale','l’AI'),("l'intelligenza artificiale",'l’AI'),('L’intelligenza artificiale','L’AI'),('intelligenza artificiale','AI')]:
        a=a.replace(o,n)
    h=a+b
    css=r'''<style>
html body .slot:is([data-s=intelligence],[data-s=adozione],[data-s=operativo]) .g.hd>.c-side{grid-column:1/span 7!important;grid-row:auto!important;margin:20px 0 0!important;padding:0!important;align-self:start!important;max-width:none}
html body .slot:is([data-s=intelligence],[data-s=adozione],[data-s=operativo]) .g.hd>.c-side .txt{font-size:18px!important;line-height:1.55!important;max-width:40em!important;margin:0!important}
html body .slot:is([data-s=intelligence],[data-s=adozione],[data-s=operativo]) .g.hd>h2{grid-column:1/span 7!important}
html body .slot:is([data-s=adozione],[data-s=operativo]) .g.hd>.c-side .txt{color:#4A4C49!important}
@media(max-width:860px){html body .slot:is([data-s=intelligence],[data-s=adozione],[data-s=operativo]) .g.hd>.c-side .txt{font-size:17px!important}}
</style>'''
    return h.replace('</body>',css+'</body>',1)
# Fabio 28/12 12:07: sezione Formazione e adozione riscritta. Tre box (icona, titolo, descrizione) in un solo pannello,
# allineati, più bassi; via etichette «Per il…»; formazione finanziabile come nota discreta sotto, senza contenitore. Classi fm3-.
FM_T='Progettiamo percorsi<br class="ap-dbr"> di formazione sull’AI<br class="ap-dbr"> per&nbsp;ogni&nbsp;ruolo.'
FM_D='Partiamo dai processi e dalle esigenze dell’organizzazione, combinando formazione e affiancamento sul campo per accompagnare le persone nel cambiamento.'
FM_B=[('Management','Individuare le opportunità di applicazione, definire le priorità e misurare l’impatto dell’adozione sui risultati.'),
      ('IT','Gestire l’infrastruttura, governare gli accessi e realizzare in autonomia nuove funzionalità e automazioni.'),
      ('Team operativi','Integrare gli strumenti nelle attività quotidiane, valutare i risultati e contribuire al loro miglioramento.')]
def _end(h,i):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[i:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0:return i+t.end()
_co=apply_co
def apply_co(h):
    h=_co(h)
    s=h.index('<div class="slot" data-s="adozione"');a=h.index('<div class="alt on" data-a="18"',s);b=_end(h,a);x=h[a:b]
    x=re.sub(r'(<h2 class="c-7 rv">).*?(</h2>)',lambda m:m.group(1)+FM_T+m.group(2),x,1)
    x=re.sub(r'(<div class="c-side rv"><p class="txt">).*?(</p>)',lambda m:m.group(1)+FM_D+m.group(2),x,1)
    p=x.index('<div class="ad4-pan rv">');pe=_end(x,p);pan=x[p:pe]
    IC=re.findall(r'<span class="ad4-ic">(<svg.*?</svg>)</span>',pan)
    new='<div class="fm3 rv">'+''.join(f'<div class="fm3-b"><span class="ic">{IC[i]}</span><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(FM_B))+'</div>'
    x=x[:p]+new+x[pe:]
    f=x.index('<div class="ad4-pf rv">');fe=_end(x,f);fic=re.search(r'<svg.*?</svg>',x[f:fe]).group(0)
    x=x[:f]+f'<p class="fm3-n rv"><b>Formazione finanziabile attraverso i fondi interprofessionali.</b> <span>Siamo certificati ISO&nbsp;9001:2015 – EA&nbsp;37 per la progettazione e l’erogazione di attività formative. Le aziende possono finanziare i nostri percorsi attraverso le risorse dei fondi interprofessionali a cui aderiscono, secondo le condizioni previste dal proprio fondo.</span></p>'+x[fe:]
    h=h[:a]+x+h[b:]
    for old in ['Percorsi di formazione e affiancamento operativo, differenziati per ruolo, per accompagnare l’adozione dell’AI a tutti i livelli dell’organizzazione.']:
        h=h.replace(old,FM_D)
    return h.replace('</body>','<style>'+FMCSS+'</style></body>',1)
FMCSS=r'''
@media(min-width:861px){html body main .slot[data-s=adozione] .alt.on .g.hd>h2{grid-column:1/-1!important;max-width:none!important}}
html body .slot[data-s=adozione] .fm3{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:auto auto auto;margin-top:clamp(40px,4vw,56px);border:1px solid rgba(18,19,20,.12);border-radius:24px;overflow:hidden}
html body .slot[data-s=adozione] .fm3-b{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;padding:clamp(26px,2.4vw,34px) clamp(26px,2.4vw,36px)}
html body .slot[data-s=adozione] .fm3-b+.fm3-b{border-left:1px solid rgba(18,19,20,.12)}
html body .slot[data-s=adozione] .fm3-b .ic{margin:0!important;align-self:start}
html body main .slot[data-s=adozione] .fm3-b h3{margin:22px 0 0!important;font-size:clamp(22px,1.9vw,26px)!important;line-height:1.2!important;font-weight:620!important;letter-spacing:-.02em!important;color:var(--ink)!important}
html body .slot[data-s=adozione] .fm3-b p{margin:10px 0 0!important;font-size:16px;line-height:1.5;color:#5E605D;max-width:30em}
html body .slot[data-s=adozione] .fm3-n{display:flex;align-items:center;flex-wrap:wrap;gap:4px 8px;margin:28px 0 0!important;font-size:15px;line-height:1.5;color:#5E605D}
html body .slot[data-s=adozione] .fm3-n b{color:var(--ink);font-weight:600}
html body .slot[data-s=adozione] .fm3-ni{display:inline-grid;place-items:center;width:20px;height:20px;color:var(--ink);margin-right:4px}
html body .slot[data-s=adozione] .fm3-ni svg{width:18px;height:18px}
@media(max-width:860px){html body .slot[data-s=adozione] .fm3{grid-template-columns:1fr;grid-template-rows:none}html body .slot[data-s=adozione] .fm3-b{display:block;grid-row:auto}html body .slot[data-s=adozione] .fm3-b+.fm3-b{border-left:0;border-top:1px solid rgba(18,19,20,.12)}html body .slot[data-s=adozione] .fm3-n{align-items:flex-start;font-size:14.5px}}
'''
# Fabio 28/12 12:11: prova con card grandi che scorrono in orizzontale (alt 19 di adozione; la 18 resta). Classi fc-.
import json,re
_co2=apply_co
def apply_co(h):
    h=_co2(h)
    s=h.index('<div class="slot" data-s="adozione"');a=h.index('<div class="alt on" data-a="18"',s);b=_end(h,a);x=h[a:b]
    x=x.replace('<div class="alt on" data-a="18"','<div class="alt" data-a="19"',1)
    p=x.index('<div class="fm3 rv">');pe=_end(x,p);pan=x[p:pe]
    IC=re.findall(r'<span class="ic">(<svg.*?</svg>)</span>',pan)
    cards=''.join(f'<article class="fc-c"><span class="ic">{IC[i]}</span><div class="fc-t"><span class="fc-n">0{i+1}</span><h3>{t}</h3><p>{d}</p></div></article>' for i,(t,d) in enumerate(FM_B))
    car=f'<div class="fc rv"><div class="fc-tr">{cards}</div><div class="fc-nav"><button type="button" class="fc-b" data-d="-1" aria-label="Precedente">←</button><button type="button" class="fc-b" data-d="1" aria-label="Successiva">→</button></div></div>'
    x=x[:p]+car+x[pe:]
    h=h[:b]+x+h[b:]
    i=h.index('META=')+5;d,kk=json.JSONDecoder().raw_decode(h[i:])
    nm=d['adozione']['a'];nm+=['']*(18-len(nm));del nm[18:];nm[17]='Tre box in un pannello';nm.append('Card grandi che scorrono')
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+kk:]
    return h.replace('</body>','<style>'+FCCSS+'</style><script>'+FCJS+'</script></body>',1)
FCJS=r'''document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.fc-b');if(!b)return;var t=b.closest('.fc').querySelector('.fc-tr'),c=t.querySelector('.fc-c');t.scrollBy({left:(+b.dataset.d)*(c.offsetWidth+20),behavior:'smooth'})});'''
FCCSS=r'''
html body .slot[data-s=adozione] .fc{margin-top:clamp(40px,4vw,56px)}
html body .slot[data-s=adozione] .fc-tr{display:flex;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin:0 calc(-1*var(--pad,80px));padding:0 var(--pad,80px);scroll-padding:0 var(--pad,80px)}
html body .slot[data-s=adozione] .fc-tr::-webkit-scrollbar{display:none}
html body .slot[data-s=adozione] .fc-c{flex:0 0 min(560px,82vw);min-height:clamp(340px,30vw,420px);scroll-snap-align:start;display:flex;flex-direction:column;justify-content:space-between;padding:clamp(28px,2.8vw,40px);border-radius:28px;background:#F4F4F2;border:1px solid rgba(18,19,20,.08)}
html body .slot[data-s=adozione] .fc-c .ic{margin:0!important}
html body .slot[data-s=adozione] .fc-n{display:block;font-size:13px;font-weight:600;letter-spacing:.06em;color:#8A8C88;margin-bottom:14px}
html body main .slot[data-s=adozione] .fc-c h3{margin:0!important;font-size:clamp(30px,3vw,44px)!important;line-height:1.05!important;font-weight:640!important;letter-spacing:-.03em!important;color:var(--ink)!important}
html body .slot[data-s=adozione] .fc-c p{margin:14px 0 0!important;font-size:17px;line-height:1.5;color:#5E605D;max-width:28em}
html body .slot[data-s=adozione] .fc-nav{display:flex;gap:10px;justify-content:flex-end;margin-top:20px}
html body .slot[data-s=adozione] .fc-b{all:unset;cursor:pointer;width:44px;height:44px;border-radius:50%;border:1px solid rgba(18,19,20,.16);display:grid;place-items:center;font-size:17px;color:var(--ink);transition:background .2s}
html body .slot[data-s=adozione] .fc-b:hover{background:rgba(18,19,20,.06)}
@media(max-width:860px){html body .slot[data-s=adozione] .fc-tr{gap:12px}html body .slot[data-s=adozione] .fc-c{min-height:320px}html body .slot[data-s=adozione] .fc-c p{font-size:16px}}
'''

# Fabio 28/12 12:14 (screenshot): titolo e descrizione nuovi; alt 20 a colonne aperte: etichetta «Per il…», filetto, sottotitolo, filetto, testo. Classi fk-.
FK=[('Per il management','Formazione strategica','Comprendere l’impatto dell’AI sul business, riconoscere le opportunità e guidare l’adozione.'),
 ('Per l’IT','Formazione tecnica','Acquisire le competenze per gestire l’infrastruttura, governare gli accessi e realizzare nuove automazioni.'),
 ('Per i team operativi','Formazione operativa','Imparare a utilizzare gli strumenti nelle attività quotidiane, verificarne i risultati e valorizzare le proprie competenze.')]
_co3=apply_co
def apply_co(h):
    h=_co3(h)
    h=h.replace('Progettiamo percorsi di formazione e affiancamento operativo, differenziati per ruolo e responsabilità, per integrare l’AI nel lavoro quotidiano dell’intera organizzazione.',FM_D)
    s=h.index('<div class="slot" data-s="adozione"');a=h.index('<div class="alt" data-a="19"',s);b=_end(h,a);x=h[a:b]
    x=x.replace('<div class="alt" data-a="19"','<div class="alt" data-a="20"',1)
    p=x.index('<div class="fc rv">');pe=_end(x,p)
    cols='<div class="fk rv">'+''.join(f'<div class="fk-c"><span class="fk-l">{l}</span><h3>{t}</h3><p>{d}</p></div>' for l,t,d in FK)+'</div>'
    x=x[:p]+cols+x[pe:]
    h=h[:b]+x+h[b:]
    # alt 20 diventa quella mostrata
    s=h.index('<div class="slot" data-s="adozione"')
    h=h[:s]+h[s:].replace('<div class="alt on" data-a="18"','<div class="alt" data-a="18"',1).replace('<div class="alt" data-a="20"','<div class="alt on" data-a="20"',1)
    i=h.index('META=')+5;d,kk=json.JSONDecoder().raw_decode(h[i:])
    d['adozione']['a'].append('Colonne con etichetta');h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+kk:]
    return h.replace('</body>','<style>'+FKCSS+'</style></body>',1)
FKCSS=r"""
html body .slot[data-s=adozione] .fk{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:auto auto auto;column-gap:clamp(24px,2.4vw,40px);margin-top:clamp(44px,4.4vw,64px)}
html body .slot[data-s=adozione] .fk-c{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0}
html body .slot[data-s=adozione] .fk-l{display:block;padding-bottom:16px;border-bottom:1px solid rgba(18,19,20,.16);font-size:12.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#8A8C88}
html body main .slot[data-s=adozione] .fk-c h3{margin:0!important;padding:18px 0;border-bottom:1px solid rgba(18,19,20,.08);font-size:clamp(21px,1.8vw,24px)!important;line-height:1.25!important;font-weight:620!important;letter-spacing:-.02em!important;color:var(--ink)!important}
html body .slot[data-s=adozione] .fk-c p{margin:18px 0 0!important;font-size:16.5px;line-height:1.55;color:#5E605D;max-width:30em}
@media(max-width:860px){html body .slot[data-s=adozione] .fk{grid-template-columns:1fr;grid-template-rows:none;row-gap:40px}html body .slot[data-s=adozione] .fk-c{display:block;grid-row:auto}}
"""

# Fabio 28/12 12:15: titolo su 3 righe; alt 19 card grandi con i contenuti di FK (etichetta, sottotitolo, testo), mostrata di default.
_co4=apply_co
def apply_co(h):
    h=_co4(h)
    s=h.index('<div class="slot" data-s="adozione"');a=h.index('data-a="19"',s);a=h.rindex('<div',0,a);b=_end(h,a);x=h[a:b]
    for i,(l,t,d) in enumerate(FK):
        x=re.sub(r'<span class="fc-n">0%d</span><h3>.*?</h3><p>.*?</p>'%(i+1),f'<span class="fc-n">{l}</span><h3>{t}</h3><p>{d}</p>',x,1)
    h=h[:a]+x+h[b:]
    s=h.index('<div class="slot" data-s="adozione"')
    h=h[:s]+h[s:].replace('<div class="alt on" data-a="20"','<div class="alt" data-a="20"',1).replace('<div class="alt" data-a="19"','<div class="alt on" data-a="19"',1)
    return h.replace('</body>','<style>html body .slot[data-s=adozione] .fc-n{text-transform:uppercase;letter-spacing:.08em;font-size:12.5px}html body main .slot[data-s=adozione] .fc-c h3{font-size:clamp(28px,2.6vw,38px)!important}@media(min-width:861px){html body main .slot[data-s=adozione] .alt.on .g.hd>h2{grid-column:1/span 8!important}}</style></body>',1)

_co5=apply_co
def apply_co(h):
    h=_co5(h)
    return h.replace('</body>','<style>html body .slot[data-s=adozione] .fm3-n{display:block;max-width:62em}html body .slot[data-s=adozione] .fm3-n b{display:block;margin-bottom:4px}</style></body>',1)

# Fabio 28/12 12:58: Supporto operativo in dark mode, alt 25 (copia della 14 su fondo night). Classe tmd.
_co6=apply_co
def apply_co(h):
    h=_co6(h)
    s=h.index('<div class="slot" data-s="operativo"');a=h.index('<div class="alt on" data-a="14"',s);b=_end(h,a);x=h[a:b]
    x=x.replace('<div class="alt on" data-a="14"','<div class="alt" data-a="25"',1).replace('<section class="sec paper tm tm11"','<section class="sec night tm tm11 tmd"',1)
    h=h[:b]+x+h[b:]
    i=h.index('META=')+5;d,kk=json.JSONDecoder().raw_decode(h[i:]);nm=d['operativo']['a'];nm+=['']*(24-len(nm));del nm[24:];nm.append('Pannello unico scuro')
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+kk:]
    return h.replace('</body>','<style>'+TMD+'</style></body>',1)
TMD=r"""
html body section.tmd{background:#121314!important;color:#EEEFEB}
html body section.tmd .lab{color:#8A8C88!important}
html body main section.tmd h2,html body main section.tmd h3{color:#F2F2EF!important}
html body main .slot[data-s=operativo] .alt section.tmd p.txt,html body main .slot[data-s=operativo] .alt section.tmd .c-side p.txt{color:#B4B6B1!important;-webkit-text-fill-color:#B4B6B1!important;opacity:1!important}
html body main .slot[data-s=operativo] .alt section.tmd .tm-pan{background:transparent!important;border:1px solid rgba(238,239,235,.14)!important;box-shadow:none!important}
html body section.tmd .tm-pan>div+div{border-color:rgba(238,239,235,.12)!important}
html body section.tmd .ic{background:#202225!important;color:#8EFF01!important}
"""

# Fabio 28/12 13:01: la 6 di Supporto operativo (alt 19, tabella) in dark mode = alt 26.
_co7=apply_co
def apply_co(h):
    h=_co7(h)
    s=h.index('<div class="slot" data-s="operativo"');a=h.index('<div class="alt" data-a="19"',s);b=_end(h,a);x=h[a:b]
    x=x.replace('<div class="alt" data-a="19"','<div class="alt" data-a="26"',1).replace('<section class="sec paper tm op2 op2-5"','<section class="sec night tm op2 op2-5 tmd"',1)
    e=h.index('<div class="alt" data-a="25"',s);e=_end(h,e)
    h=h[:e]+x+h[e:]
    i=h.index('META=')+5;d,kk=json.JSONDecoder().raw_decode(h[i:]);d['operativo']['a'].append('Tabella scura')
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+kk:]
    return h.replace('</body>','<style>'+TMD2+'</style></body>',1)
TMD2=r"""
html body main .slot[data-s=operativo] .alt section.tmd .op2-tr{border-color:rgba(238,239,235,.12)!important}
html body main .slot[data-s=operativo] .alt section.tmd .op2-tab{border-color:rgba(238,239,235,.14)!important;background:transparent!important}
html body main .slot[data-s=operativo] .alt section.tmd .op2-th span{color:#8A8C88!important}
html body main .slot[data-s=operativo] .alt section.tmd .op2-tr p{color:#B4B6B1!important}
html body main .slot[data-s=operativo] .alt section.tmd .op2-tr p.op2-g{color:#EEEFEB!important}
html body main .slot[data-s=operativo] .alt section.tmd .op2-ic{background:#1E2A21!important;color:#8EFF01!important}
"""

# Fabio 28/12 13:05: Supporto operativo = tabella scura (alt 26) di default, titolo su 2 righe come da allegato, meno spazio verso la sezione sotto.
_co8=apply_co
def apply_co(h):
    h=_co8(h)
    for n in ('25','26'):
        s=h.index('<div class="slot" data-s="operativo"');a=h.index('data-a="%s"'%n,s);a=h.rindex('<div',0,a);b=_end(h,a);x=h[a:b]
        x=x.replace('Un team dedicato all’evoluzione del modello AI&nbsp;First.','Un team dedicato all’evoluzione<br class="ap-dbr"> del modello AI&nbsp;First.',1)
        h=h[:a]+x+h[b:]
    s=h.index('<div class="slot" data-s="operativo"')
    h=h[:s]+h[s:].replace('<div class="alt on" data-a="14"','<div class="alt" data-a="14"',1).replace('<div class="alt" data-a="25"','<div class="alt on" data-a="25"',1)
    return h.replace('</body>','<style>html body main .slot[data-s=operativo] .alt section.tmd{padding-bottom:clamp(40px,4vw,64px)!important}@media(min-width:861px){html body main .slot[data-s=operativo] .alt section.tmd .g.hd>h2{grid-column:1/span 9!important;max-width:none!important}}</style></body>',1)
_co9=apply_co
def apply_co(h):
    h=_co9(h)
    return h.replace('</body>','<style>html:has(.slot[data-s=operativo] .alt.on section.tmd) body main .slot[data-s=chiusura] .alt.on>section{padding-top:clamp(40px,4vw,64px)!important}</style></body>',1)
_co10=apply_co
def apply_co(h):
    h=_co10(h);B={};exec(open('/mnt/project-files/sito-ai-first/giro2/boxuni.py').read(),B);return B['apply_bx'](h)

# Fabio 28/12 13:19: dissolvenza delle animazioni di Dmood Intelligence più leggera (non scende a zero), bordo leggero intorno ai box di Intelligence.
_co11=apply_co
def apply_co(h):
    h=_co11(h)
    return h.replace('</body>','<style>.fw.dz-out{opacity:.4!important}.fw{transition:opacity .45s ease!important}.scr.acx.out,.scr.agx.out{opacity:.4!important}.scr.acx,.scr.agx{transition:opacity .45s ease!important}html.bxS body main .slot[data-s=intelligence] .alt.on .blk.ma>article.cd{border:1px solid rgba(238,239,235,.1)!important}</style></body>',1)
_co12=apply_co
def apply_co(h):
    h=_co12(h);F={};exec(open('/mnt/project-files/sito-ai-first/giro2/effetti4.py').read(),F);h=F['apply_fx'](h)
    # Fabio 28/12 16:37: nuova sezione Dmood Intelligence (gerarchia, AI Module proposta 5), dopo effetti4
    import sys as _s;_s.path.insert(0,'/mnt/project-files/sito-ai-first/intel-gerarchia/approvata');import importlib as _il,sezione as _sz;_il.reload(_sz);h=_sz.apply_gerarchia(h)
    # Fabio 28/12 17:05: via le descrizioni sotto i titoli di sezione (testi salvati in descrizioni.py, rimetti(h) li ripristina)
    # Fabio 28/12 19:14: di nuovo SENZA descrizioni
    import descrizioni as _de;_il.reload(_de);pass  # descrizioni di nuovo visibili (Fabio 29/12 12:47: testi lunghi su desktop e telefono); per toglierle: h=_de.togli(h)
    # Fabio 28/12 17:33: My Agent 1, griglia nuova, scala testi (intel-gerarchia/approvata/griglia.py)
    import griglia as _gr;_il.reload(_gr);h=_gr.apply_griglia(h)
    # Fabio 28/12 19:20: interni scelti 1-6-10-2-1 (intel-gerarchia/approvata/scelta.py), in shadow DOM
    import scelta as _sc;_il.reload(_sc);h=_sc.apply_scelta(h)
    # spazio prima dei <br> nei titoli h2, così su telefono (br nascosti) le parole restano separate
    import re as _re;h=_re.sub(r'<h2([^>]*)>(.*?)</h2>',lambda m:'<h2'+m.group(1)+'>'+_re.sub(r'(?<=\S)<br\s*/?>',' <br>',m.group(2))+'</h2>',h,flags=_re.S);return h.replace('user-scalable=no"','user-scalable=no,shrink-to-fit=no"')
