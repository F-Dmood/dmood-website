# Chi siamo, 6 alternative coerenti con le altre sezioni (Fabio 2026-12-23 19:15): stessa griglia .w/.g, etichetta .lab, scala dei titoli.
# Le 10 precedenti restano in ../chisiamo-dieci/build.py.
exec(open('/mnt/project-files/sito-ai-first/chisiamo-dieci/build.py').read().split('P=lambda')[0]);JS=None
COMP=['Ingegneria del software','Design dei processi','Governance dell’AI']
def sec(cls,inner):return f'<section class="sec chs {cls}"><div class="w"><div class="g hd">{inner}</div></div></section>'
LAB='<p class="lab c-12 rv">Chi siamo</p>'
T=lambda c='c-10',k='':f'<p class="chx cs-tt {k} {c}">{W(ALL)}</p>'
CMP='<div class="c-12 cs-cmp rv">'+''.join(f'<div><b>0{i+1}</b><span>{c}</span></div>' for i,c in enumerate(COMP))+'</div>'
A=[('Come le altre sezioni, chiaro',sec('cs-lt',LAB+T())),
   ('Come le altre sezioni, nero',sec('night cs-dk cs-ln',LAB+T())),
   ('Etichetta a sinistra, chiaro',sec('cs-lt',LAB.replace('c-12','c-3 cs-l3')+T('c-9'))),
   ('Testo e competenze, chiaro',sec('cs-lt',LAB+T()+CMP)),
   ('Grande come un titolo, chiaro',sec('cs-lt',LAB+T('c-11','cs-xl'))),
   ('Etichetta a sinistra, nero',sec('night cs-dk cs-ln',LAB.replace('c-12','c-3 cs-l3')+T('c-9')))]
CSS=r'''
html body main section.sec.chs.cs-lt{background:#fff!important}
html body main section.sec.chs.cs-dk{background:#000!important}
html body main section.sec.chs.cs-ln .w{border-top:1px solid rgba(238,242,234,.18);padding-top:calc(var(--sec) * .9)}
html body main section.sec.chs.cs-ln{padding-top:0!important}
.chs .hd{row-gap:0}
.cs-tt{margin:0;font-size:clamp(30px,3.3vw,48px);line-height:1.16;font-weight:560;letter-spacing:-.032em}
.cs-tt.cs-xl{font-size:clamp(34px,4.3vw,62px);line-height:1.06;font-weight:640;letter-spacing:-.04em}
.chs .g.hd>.cs-tt{grid-column:1/span 10}.chs .g.hd>.cs-tt.c-11{grid-column:1/span 11}.chs .g.hd>.cs-tt.c-9{grid-column:4/span 9}.chs .g.hd>.cs-l3{grid-column:1/span 3;margin-top:.9em;align-self:start}.chs .g.hd{align-items:start}.chs .chw-l1{padding-right:.26em;margin-right:-.26em}.chs .g.hd>.cs-cmp{grid-column:1/-1}
.chw{transition:color .35s ease,background-color .35s ease}
.cs-lt .chw{color:rgba(18,19,20,.2)}.cs-lt .chw.on{color:#121314}.cs-lt .chw-l.on{background:rgba(142,255,1,.3)}
.cs-dk .chw{color:rgba(238,242,234,.22)}.cs-dk .chw.on{color:#EEF2EA}.cs-dk .chw-l.on{color:#8EFF01}
.cs-cmp{display:grid;grid-template-columns:repeat(3,1fr);margin-top:clamp(40px,4.5vw,64px);border-top:1px solid rgba(18,19,20,.16)}
.cs-cmp>div{display:flex;gap:14px;align-items:baseline;padding:22px 24px 0 0;font-size:19px;font-weight:560;letter-spacing:-.01em;color:#121314}
.cs-cmp>div+div{padding-left:24px;border-left:1px solid rgba(18,19,20,.16)}
.cs-cmp b{font-size:13px;font-weight:500;color:#5E605D}
@media(max-width:860px){.chs .g.hd>*{grid-column:1/-1!important}.cs-tt{font-size:28px;line-height:1.22}.cs-tt.cs-xl{font-size:32px;line-height:1.12}.cs-l3{margin-top:0}
 .cs-cmp{grid-template-columns:1fr}.cs-cmp>div+div{padding-left:0;border-left:0;border-top:1px solid rgba(18,19,20,.12)}.cs-cmp>div{padding:16px 0}}
@media(prefers-reduced-motion:reduce){.cs-lt .chw{color:#121314}.cs-dk .chw{color:#EEF2EA}}
'''
def slot():return '<div class="slot" data-s="chisiamo" data-n="Chi siamo">'+''.join(f'<div class="alt{" on" if k==0 else ""}" data-a="{k+1}">{h}</div>' for k,(_,h) in enumerate(A))+'</div>'
NAMES=[n for n,_ in A]

exec('JS='+repr(open('/mnt/project-files/sito-ai-first/chisiamo-dieci/build.py').read().split("JS=r'''")[1].split("'''")[0]))

# 7-10 (Fabio 19:41: «non arriva, lo stile è diverso»): stessa costruzione delle altre sezioni — etichetta, titolo h2, testo a lato, pannello a tre voci o loghi dei clienti.
IC=['<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="3"/><rect x="6" y="8" width="5" height="2" rx="1" fill="#fff" opacity=".0"/></svg>',
    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="3" y="3.5" width="11" height="5" rx="2.5"/><rect x="7" y="9.5" width="11" height="5" rx="2.5"/><rect x="10" y="15.5" width="11" height="5" rx="2.5"/></svg>',
    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5 20 6v6c0 4.6-3.3 8.4-8 9.5-4.7-1.1-8-4.9-8-9.5V6z"/></svg>']
H2='<h2 class="c-7 rv">Una Software House specializzata in AI Business Engineering.</h2>'
SIDE=f'<div class="c-side rv"><p class="txt">{S2}</p></div>'
# Paragrafo che introduce i due livelli (Fabio 20:01): frasi di developermood.com più il raccordo con micro e macroprocessi
SIDE2='<div class="c-side rv"><p class="txt">Siamo una Software House specializzata in AI Business Engineering. Miglioriamo i processi aziendali integrando l’intelligenza artificiale solo dove serve e interveniamo su due livelli: le attività delle persone e i processi tra i dipartimenti.</p></div>'
# Titolo vicino all'hero (Fabio 2026-12-24 08:00, punto 5)
H2B='<h2 class="c-7 rv">Ingegneria del software al servizio del modello AI First.</h2>'
PAN='<div class="tm-pan blk rv cs-pan">'+''.join(f'<div><span class="ic">{IC[i]}</span><h3>{c}</h3></div>' for i,c in enumerate(COMP))+'</div>'
FOOT=f'<p class="cs-ft rv">{S3}</p>'
L=[('siae','SIAE'),('mic','Ministero della Cultura'),('eiis','EIIS'),('danjohn','Dan John'),('pe-learning','Pe-Learning'),('ales','ALES'),('comunico','Comunico'),('samnium','Samnium Innovation Hub')]
LOG='<div class="cn17m cs-log" aria-label="Clienti"><div class="cn17r"><div>'+''.join(f'<span class="cp"><img src="loghi/{k}.png" alt="{a}" loading="lazy"></span>' for k,a in L)*3+'</div></div></div>'
def sec2(cls,mid,after='',hd=False):return f'<section class="sec chs cs2 {cls}"><div class="w"><div class="g hd">{LAB}{H2}{SIDE2 if hd else SIDE}</div>{mid}</div>{after}</section>'
A+= [('Titolo, testo e tre competenze, chiaro',sec2('paper tm tm11 cs-lt',PAN+FOOT)),
     ('Titolo, testo e tre competenze, nero',sec2('night tm tm11 cs-dk cs-ln',PAN+FOOT)),
     ('Titolo, testo e clienti, chiaro',sec2('paper cs-lt','',LOG)),
     ('Titolo, testo e clienti, nero',sec2('night cs-dk cs-ln','',LOG))]
CSS+=r'''
.cs2 .cs-pan{display:grid;grid-template-columns:repeat(3,1fr)}
.cs2 .cs-pan>div{display:flex;flex-direction:column;gap:18px}
.cs2 .cs-pan h3{margin:0}
.cs2 .cs-ft{margin:28px 0 0;max-width:46em;font-size:17px;line-height:1.5;color:#5E605D}
.cs2.cs-dk .cs-ft{color:rgba(238,242,234,.62)}
html body main section.sec.chs.cs2.cs-dk .tm-pan{background:transparent!important;box-shadow:inset 0 0 0 1px rgba(238,242,234,.16)!important;border-color:transparent!important}
html body main section.sec.chs.cs2.cs-dk .tm-pan>div+div{border-color:rgba(238,242,234,.16)!important}
html body main section.sec.chs.cs2.cs-dk .tm-pan h3{color:#EEF2EA!important}
html body main section.sec.chs.cs2.cs-dk .ic{background:#1C1D1F!important;color:#8EFF01!important}
.cs2 .cs-log{margin:clamp(48px,5vw,72px) 0 0}
.cs2.cs-lt .cp{border-color:rgba(18,19,20,.14)}.cs2.cs-lt .cp img{filter:brightness(0);opacity:.78}
@media(max-width:860px){.cs2 .cs-pan{grid-template-columns:1fr}}
'''
NAMES=[n for n,_ in A]
CSS+='html.dms body main section.sec.chs.cs2.cs-lt.cs-lt.cs-lt{background:#fff!important}'

# 11 (Fabio 19:49): Chi siamo unito al modello AI First — intestazione del Chi siamo e sotto lo schema micro/macro della sezione successiva, che perde la propria intestazione.
A.append(('Chi siamo con lo schema del modello',sec2('paper cs-lt cs-mg','',hd=True).replace(H2,H2B)))
CSS+=r'''
html.dms body main section.sec.chs.cs2.cs-lt.cs-mg.cs-mg.cs-mg.cs-mg{background:#F4F4F2!important;padding-bottom:0!important}
html.dms[data-cs="11"] body main .slot[data-s=modello] .alt section.sec.sec.sec.sec{padding-top:clamp(40px,4.5vw,64px)!important}
html[data-cs="11"] body main .slot[data-s=modello] section.sec .g.hd{display:none!important}
'''
JS+=r'''(function(){var s=document.querySelector('.slot[data-s=chisiamo]');if(!s)return;function u(){var a=s.querySelector('.alt.on');document.documentElement.dataset.cs=a?a.dataset.a:''}new MutationObserver(u).observe(s,{subtree:true,attributes:true,attributeFilter:['class']});u()})();'''
NAMES=[n for n,_ in A]
