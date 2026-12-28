# Prova (Fabio 2026-12-28): gerarchia di Dmood Intelligence. My Agent usa AI Module, AI Flow, AI Connect; AI Governance governa l'utilizzo.
# Legge il sito pulito, aggiunge sei contenuti di AI Module sulla composizione scelta (quinto giro; giri precedenti in build_v1.py ... build_v4.py) accanto a quella attuale e una barra per confrontarle. Il sito vero non viene toccato.
# Uso: python3 build.py <cartella di uscita>
import re,sys,shutil,pathlib
SRC=pathlib.Path('/mnt/project-files/sito-ai-first/sito-pulito');OUT=pathlib.Path(sys.argv[1]);OUT.mkdir(parents=True,exist_ok=True)
h=(SRC/'index.html').read_text()
i=h.index('<div class="slot" data-s="intelligence"');j=h.index('<div class="slot" data-s="perche"');sec=h[i:j]
def scr(k):
    a=sec.index(f'<div class="scr mn mn{k}">');return sec[a:sec.index('</article>',a)]
AG,FL,CN,GV=(scr(k) for k in range(4))
def rows(cls,items):
    return f'<div class="scr mn {cls}"><div class="mn-v on" data-k="0"><div class="hx-ls">'+''.join(f'<div class="hx-li mn-in" style="--d:{.15+n*.12:.2f}s"><b>{a}</b>{b}</div>' for n,(a,b) in enumerate(items))+'</div></div></div>'
ch=lambda t,c='':f'<span class="hx-chip {c}">{t}</span>'
tg=lambda c:f'<i class="mn-tg {c}"></i>'
MODI=[('Redazione documenti',ch('Base')),('Estrazione dati',ch('Base')),('Sintesi riunioni',ch('Base')),('Analisi delle gare',ch('Su misura','on'))]
MD=rows('mnm',MODI)
MDs=rows('mnm',[MODI[0],MODI[1],MODI[3]])
FLs=rows('mnf',[('Fatture scadute',tg('on')),('Ordini in ritardo',tg('on')),('Nuovo dipendente',tg(''))])
FL4=rows('mnf',[('Fatture scadute',tg('on')),('Ordini in ritardo',tg('on')),('Contratti in scadenza',tg('on')),('Nuovo dipendente',tg(''))])
T={'a':('My Agent','Affianca le persone nello svolgimento delle attività quotidiane.'),
'm':('AI Module','Esegue compiti specifici, con moduli di base e su misura.'),
'f':('AI Flow','Monitora gli eventi e automatizza le attività operative.'),
'c':('AI Connect','Facilita lo scambio di informazioni e il coordinamento tra dipartimenti.'),
'g':('AI Governance','Garantisce il controllo e la tracciabilità dell’utilizzo dell’AI.')}
nl=lambda k,s='':f'<p class="hx-t {s}"><b>{T[k][0]}.</b> {T[k][1]}</p>'
card=lambda k,s,c='',t='':f'<article class="hx-c {c}">{nl(k,t)}{s}</article>'
def kp(items):return '<div class="scr mn hx-kp"><div class="mn-v on" data-k="0"><div class="hx-kr">'+''.join(f'<div><p class="mn-l">{l}</p><b class="mn-k"><b data-mn="{v}" data-f="{f}">0</b>{u}</b></div>' for l,v,f,u in items)+'</div></div></div>'
KPI=kp([('Adozione',78,'','%'),('Costo per mese',1760,'k',' €'),('Dati protetti',100,'','%')])
TRE=card('m',MD,'','s')+card('f',FL+FL4,'fl','s')+card('c',CN,'','s')
TX=lambda c='':f'<div class="hx-3 {c}">'+''.join(f'<div class="hx-tx">{nl(k,"s")}</div>' for k in 'mfc')+'</div>'
BAND=lambda c='':f'<div class="hx-c hx-gb {c}">{nl("g","s")}{KPI}</div>'
W=lambda k,s,c='':card(k,s,'wide '+c)
SM=''.join(card(k,'','sm','s') for k in 'mfc')
A=W('a',AG);TRI=f'<div class="hx-3">{TRE}</div>'
G4=f'<article class="hx-c hx-g4">{nl("g")}{GV}</article>'
M_=card('m',MD);F_=card('f',FL+FL4,'fl');C_=card('c',CN)
# chat di My Agent con un secondo scambio dopo il documento (Fabio 28/12)
X='<div class="mn-q mn-in" style="--d:0.95s">Aggiungi la manutenzione per il secondo anno.</div><div class="mn-a mn-in" style="--d:1.2s"><span class="mn-av">A</span><div>Aggiunta. Il totale è aggiornato e l’offerta è pronta per l’invio.</div></div>'
assert AG.rstrip().endswith('</div></div></div></div></div>')
AG2=AG.rstrip()[:-18]+X+'</div></div></div>'
AT=card('a',AG2,'hx-at')
R=lambda k,x,c='':card(k,x,'hx-r '+c)
# quinto giro: composizione 4 scelta, titoli tutti uguali, sei contenuti per lo schermo di AI Module
def sc(cls,x):return f'<div class="scr mn mnm {cls}"><div class="mn-v on" data-k="0">{x}</div></div>'
D=lambda n:f'style="--d:{.1+n*.08:.2f}s"'
IC={'mail':'<path d="M3 5.5h18v13H3z"/><path d="M3.5 6.5l8.500 6.500 8.500-6.500"/>','pen':'<path d="M4 20l1-4.500L16.500 4l3.500 3.500L8.500 19z"/>','bar':'<path d="M5 20v-7M12 20V4M19 20v-10"/>','scan':'<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4M8 12h8"/>','cal':'<path d="M4 6h16v14H4zM4 10.500h16M8.500 3.500V7M15.500 3.500V7"/>','ask':'<circle cx="10.500" cy="10.500" r="6"/><path d="M15 15l5 5"/>','ok':'<path d="M5 12.500l4.500 4.500L19 7.500"/>'}
ic=lambda k:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>'
hd=lambda l,r='':f'<div class="mn-hd"><span>{l}</span><span>{r}</span></div>'
P1=sc('m1','<div class="m-gr">'+''.join(f'<div class="mn-in" {D(n)}>{ic(i)}<b>{t}</b></div>' for n,(i,t) in enumerate([('mail','Smart<br>Inbox'),('pen','Smart<br>Writer'),('bar','Smart<br>Report'),('scan','Smart<br>Extract'),('cal','Smart<br>Deadline'),('ask','Smart<br>Search')]))+'</div>')
P2=sc('m2',hd('Smart Extract','Contratto.pdf')+'<div class="m-ex"><div class="m-pg mn-in" '+D(0)+'>'+''.join(f'<i class="{c}"></i>' for c in ['h','','s','k','','s','k2','','k','s'])+'</div><div class="m-fl">'+''.join(f'<div class="mn-in" {D(n+2)}><p class="mn-l">{l}</p><b>{v}</b></div>' for n,(l,v) in enumerate([('Fornitore','Gamma Srl'),('Importo','48.200 €'),('Scadenza','31 marzo 2027')]))+'</div></div>')
gl=lambda t,xs,c,o:f'<div class="{c}"><p class="mn-l">{t}</p>'+''.join(f'<b class="mn-in" {D(o+n)}>{x}</b>' for n,x in enumerate(xs))+'</div>'
P3=sc('m3','<div class="m-2">'+gl('Di base',['Smart Writer','Smart Extract','Smart Report'],'',0)+gl('Su misura',['Smart Tender','Smart Quality','Smart Contract'],'on',3)+'</div>')
P4=sc('m4',hd('Smart Tender',ch('Su misura','on'))+'<div class="m-st">'+''.join(f'<div class="mn-in" {D(n)}><p class="mn-l">{l}</p><b>{v}</b></div>' for n,(l,v) in enumerate([('Riceve','Bando di gara'),('Verifica','24 requisiti'),('Produce','Scheda di sintesi')]))+'</div>')
P5=sc('m5',hd('Offerta Gamma 2027','3 moduli usati')+'<div class="hx-ls">'+''.join(f'<div class="hx-li mn-in" {D(n*2)}><b><i class="m-ok">{ic("ok")}</i>{t}</b>{ch(c,"on" if c!="Base" else "")}</div>' for n,(t,c) in enumerate([('Smart Extract','Base'),('Smart Writer','Base'),('Smart Contract','Su misura')]))+'</div>')
P6=sc('m6',hd('Smart Report','Capitolato.pdf')+f'<div class="m-pd"><div class="mn-in" {D(0)}><b class="m-n">42</b><p>pagine lette</p></div><div class="mn-in on" {D(4)}><b class="m-n">1</b><p>pagina di sintesi</p></div></div>')
Q=lambda P:f'<div class="hx-tl2 due pari">{AT}<div>{R("m",P,"mo")}{R("f",FLs)}</div></div><div class="hx-57 inv">{C_}{card("g",GV,"out")}</div>'
V=[(t,Q(p)) for t,p in [('Catalogo dei moduli',P1),('Un modulo al lavoro',P2),('Di base e su misura',P3),('Come lavora un modulo',P4),('I moduli usati da My Agent',P5),('Il risultato',P6)]]
HX=''.join(f'<div class="hx hx{n}">{x}</div>' for n,(_,x) in enumerate(V,1))
QUI=pathlib.Path(__file__).parent
PRE=''.join(f'html[data-hx="{n}"] .slot[data-s=intelligence] .blk.ma{{display:none!important}}html[data-hx="{n}"] .hx{n}{{display:grid}}\n' for n in range(1,len(V)+1))
CSS=PRE+'''.hx{display:none;--ln:rgba(238,239,235,.1);--ln2:rgba(238,239,235,.26);--pd:clamp(22px,3vw,43px)}
.hx .hx-c{position:relative;background:#111214;border:1px solid var(--ln);border-radius:24px;padding:var(--pd) var(--pd) 0;overflow:hidden;display:flex;flex-direction:column;gap:32px;min-width:0}
.hx .hx-t{margin:0;font-size:clamp(22px,2.08vw,30px);line-height:1.12;font-weight:600;letter-spacing:-.04em;color:#ADAEB0;text-wrap:pretty}
.hx .hx-t b{display:block;font-weight:600;color:#EEF2EA;margin-bottom:.08em}
.hx .hx-t.s{font-size:clamp(20px,1.67vw,24px);line-height:1.18;letter-spacing:-.035em}
.hx .scr.mn{margin:auto 0 0!important;width:100%;box-sizing:border-box;border:0!important;border-radius:22px 22px 0 0!important;font-weight:600;letter-spacing:-.03em;font-size:15px;line-height:1.2;max-height:none!important;-webkit-mask-image:none!important;mask-image:none!important;opacity:1!important}
.hx-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.hx-ls{display:flex;flex-direction:column}
.hx-li{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:17px 0;border-bottom:1px solid rgba(238,242,234,.08)}
.hx-li:first-child{padding-top:4px}.hx-li:last-child{border-bottom:0}
.hx-li b{font-size:15.5px;font-weight:600;color:#F2F4F0;letter-spacing:-.015em;min-width:0}
.hx-chip{flex:none;font-size:12px;letter-spacing:0;padding:5px 11px;border-radius:99px;border:1px solid rgba(238,242,234,.14);color:#9AA096;white-space:nowrap}.hx-chip.on{color:#8EFF01;border-color:rgba(142,255,1,.4)}
'''+(QUI/'giro2.css').read_text()+(QUI/'giro3.css').read_text()+(QUI/'giro4.css').read_text()+(QUI/'giro5.css').read_text()+'''/* barra della prova */
#ck{display:none!important}html body .dmc{z-index:2147483647!important}
.hxb{position:fixed;left:50%;bottom:16px;transform:translate(-50%,24px);opacity:0;pointer-events:none;transition:opacity .25s,transform .25s;z-index:9000;display:flex;gap:4px;padding:5px;border-radius:99px;background:rgba(11,12,13,.94);border:1px solid rgba(255,255,255,.18);box-shadow:0 14px 36px -14px #000;max-width:calc(100vw - 16px)}
.hxb.on{opacity:1;pointer-events:auto;transform:translate(-50%,0)}
.hxb button{all:unset;box-sizing:border-box;cursor:pointer;min-height:40px;padding:0 15px;border-radius:99px;font:600 13.5px/40px 'Hanken Grotesk',system-ui,sans-serif;color:#C9CCC6;white-space:nowrap}
.hxb button:hover{color:#fff}.hxb button:focus-visible{outline:2px solid #8EFF01}
.hxb button[aria-pressed=true]{background:#EEF2EA;color:#0B0C0D}
@media(max-width:480px){.hxb button{padding:0 11px;font-size:12.5px}}
'''+(QUI/'barra.css').read_text()
JS='''(function(){var R=document.documentElement,B=document.querySelector('.hxb'),S=document.querySelector('.slot[data-s=intelligence]'),K='dm-gerarchia5';
function set(v,mv){R.setAttribute('data-hx',v);[].forEach.call(B.children,function(b){if(!b.dataset.v)return;b.setAttribute('aria-pressed',b.dataset.v===v);if(b.dataset.v===v)B.querySelector('p').textContent=b.title});try{localStorage.setItem(K,v)}catch(e){}
if(mv){var a=S.querySelector('.ccl').getBoundingClientRect().top;if(a<0||a>innerHeight*.6)scrollBy({top:a-90,behavior:'instant'})}}
var v='1';try{v=localStorage.getItem(K)||'1'}catch(e){}set(v);
B.addEventListener('click',function(e){var b=e.target.closest('button');if(b)set(b.dataset.v,true)});
function vis(){var r=S.getBoundingClientRect();B.classList.toggle('on',r.top<innerHeight*.6&&r.bottom>innerHeight*.35)}
addEventListener('scroll',vis,{passive:true});addEventListener('resize',vis);vis();
(function(){var c=document.querySelectorAll('.slot[data-s=perche] .rv');if(!window.IntersectionObserver)return;var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');o.unobserve(e.target)}})},{rootMargin:'0px 0px 35% 0px'});[].forEach.call(c,function(x){o.observe(x)})})();
/* link del menu e del pie' di pagina verso le sezioni; cursore sempre sopra a tutto (Fabio 28/12) */
var GO={'Il modello':'modello','Piattaforma':'intelligence','Perché':'perche','Formazione':'adozione','Team':'operativo','Clienti':'clienti'};
document.querySelectorAll('nav a,footer a').forEach(function(a){var k=GO[a.textContent.trim()];if(k){a.setAttribute('href','#'+k);a.setAttribute('data-sez',k)}});
document.addEventListener('click',function(e){var a=e.target.closest('[data-sez]');if(!a)return;var s=document.querySelector('.slot[data-s="'+a.dataset.sez+'"]');if(!s)return;e.preventDefault();e.stopPropagation();R.classList.remove('mo-open');s.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})},true);
var cu=document.querySelector('.dmc');if(cu)document.body.appendChild(cu);
if(!location.hash)addEventListener('load',function(){setTimeout(function(){if(scrollY<10)scrollTo({top:S.getBoundingClientRect().top+scrollY,behavior:'instant'})},250)});
})();'''
BAR='<div class="hxb" role="group" aria-label="Alternative per la sezione"><p aria-live="polite"></p>'+''.join(f'<button type="button" data-v="{v}" title="{t}">{v or "Attuale"}</button>' for v,t in enumerate(['Sito attuale']+[t for t,_ in V]))+'</div>'
# i tre blocchi entrano subito dopo quello attuale, dentro lo stesso contenitore
a=sec.rindex('</article></div>')+len('</article></div>');assert sec[a:].startswith('</div></section>')
sec=sec[:a]+HX+sec[a:]
h=h[:i]+sec+h[j:]
q='#mb,.mqs-tab,.mqs-menu,.mqs-m,[class^="mqs-"],#sb';assert q in h
h=h.replace(q,'#mb,#sb',1)   # nella prova resta il selettore dispositivi
assert 'Hanken+Grotesk:wght@400..700' in h;h=h.replace('Hanken+Grotesk:wght@400..700','Hanken+Grotesk:wght@400..800')
k=h.rindex('</body>');h=h[:k]+'<style>'+CSS+'</style>'+BAR+'<script>'+JS+'</script>'+h[k:]
h=re.sub(r'<title>.*?</title>','<title>Dmood · Gerarchia di Dmood Intelligence</title><meta name="claude:search" content="Prova del sito Dmood con sei contenuti per AI Module nella sezione Dmood Intelligence, da confrontare con quella attuale dalla barra in basso. Mostra My Agent che utilizza AI Module, AI Flow e AI Connect, con AI Governance che ne governa l’utilizzo. Pagina scura, nero e lime.">',h,count=1,flags=re.S)
(OUT/'index.html').write_text(h)
for d in('loghi','manifesto'):shutil.copytree(SRC/d,OUT/d,dirs_exist_ok=True)
