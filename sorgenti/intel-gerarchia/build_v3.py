# Prova (Fabio 2026-12-28): gerarchia di Dmood Intelligence. My Agent usa AI Module, AI Flow, AI Connect; AI Governance governa l'utilizzo.
# Legge il sito pulito, aggiunge otto composizioni minimali (terzo giro: bento con Governance in chiusura; giri precedenti in build_v1.py e build_v2.py) accanto a quella attuale e una barra per confrontarle. Il sito vero non viene toccato.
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
V=[('Tre in fila',A+TRI+W('g',GV)),
('My Agent in verticale',card('a',AG,'hx-av')+TRI+BAND()),
('Tre in fila, quattro indicatori',A+TRI+G4),
('Strumenti compatti',A+f'<div class="hx-3">{SM}</div>'+G4),
('Strumenti uniti',A+f'<div class="hx-c hx-uni">{TRI}</div>'+BAND()),
('Due più uno',A+f'<div class="hx-26">{M_}{F_}</div>'+W('c',CN,'hx-wm')+BAND()),
('Uno alto, due affiancati',A+f'<div class="hx-tl2">{card("f",FL+FL4,"fl")}<div>{card("m",MDs,"hx-r","s")}{card("c",CN,"hx-r","s")}</div></div>'+BAND()),
('Due e due',A+f'<div class="hx-57">{M_}{F_}</div><div class="hx-57 inv">{C_}{card("g",GV,"out")}</div>')]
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
'''+(QUI/'giro2.css').read_text()+(QUI/'giro3.css').read_text()+'''/* barra della prova */
#ck{display:none!important}
.hxb{position:fixed;left:50%;bottom:16px;transform:translate(-50%,24px);opacity:0;pointer-events:none;transition:opacity .25s,transform .25s;z-index:9000;display:flex;gap:4px;padding:5px;border-radius:99px;background:rgba(11,12,13,.94);border:1px solid rgba(255,255,255,.18);box-shadow:0 14px 36px -14px #000;max-width:calc(100vw - 16px)}
.hxb.on{opacity:1;pointer-events:auto;transform:translate(-50%,0)}
.hxb button{all:unset;box-sizing:border-box;cursor:pointer;min-height:40px;padding:0 15px;border-radius:99px;font:600 13.5px/40px 'Hanken Grotesk',system-ui,sans-serif;color:#C9CCC6;white-space:nowrap}
.hxb button:hover{color:#fff}.hxb button:focus-visible{outline:2px solid #8EFF01}
.hxb button[aria-pressed=true]{background:#EEF2EA;color:#0B0C0D}
@media(max-width:480px){.hxb button{padding:0 11px;font-size:12.5px}}
'''+(QUI/'barra.css').read_text()
JS='''(function(){var R=document.documentElement,B=document.querySelector('.hxb'),S=document.querySelector('.slot[data-s=intelligence]'),K='dm-gerarchia3';
function set(v,mv){R.setAttribute('data-hx',v);[].forEach.call(B.children,function(b){if(!b.dataset.v)return;b.setAttribute('aria-pressed',b.dataset.v===v);if(b.dataset.v===v)B.querySelector('p').textContent=b.title});try{localStorage.setItem(K,v)}catch(e){}
if(mv){var a=S.querySelector('.ccl').getBoundingClientRect().top;if(a<0||a>innerHeight*.6)scrollBy({top:a-90,behavior:'instant'})}}
var v='1';try{v=localStorage.getItem(K)||'1'}catch(e){}set(v);
B.addEventListener('click',function(e){var b=e.target.closest('button');if(b)set(b.dataset.v,true)});
function vis(){var r=S.getBoundingClientRect();B.classList.toggle('on',r.top<innerHeight*.6&&r.bottom>innerHeight*.35)}
addEventListener('scroll',vis,{passive:true});addEventListener('resize',vis);vis();
if(!location.hash)addEventListener('load',function(){setTimeout(function(){if(scrollY<10)scrollTo({top:S.getBoundingClientRect().top+scrollY,behavior:'instant'})},250)});
})();'''
BAR='<div class="hxb" role="group" aria-label="Alternative per la sezione"><p aria-live="polite"></p>'+''.join(f'<button type="button" data-v="{v}" title="{t}">{v or "Attuale"}</button>' for v,t in enumerate(['Sito attuale']+[t for t,_ in V]))+'</div>'
# i tre blocchi entrano subito dopo quello attuale, dentro lo stesso contenitore
a=sec.rindex('</article></div>')+len('</article></div>');assert sec[a:].startswith('</div></section>')
sec=sec[:a]+HX+sec[a:]
h=h[:i]+sec+h[j:]
q='#mb,.mqs-tab,.mqs-menu,.mqs-m,[class^="mqs-"],#sb';assert q in h
h=h.replace(q,'#mb,#sb',1)   # nella prova resta il selettore dispositivi
k=h.rindex('</body>');h=h[:k]+'<style>'+CSS+'</style>'+BAR+'<script>'+JS+'</script>'+h[k:]
h=re.sub(r'<title>.*?</title>','<title>Dmood · Gerarchia di Dmood Intelligence</title><meta name="claude:search" content="Prova del sito Dmood con otto composizioni della sezione Dmood Intelligence, da confrontare con quella attuale dalla barra in basso. Mostra My Agent che utilizza AI Module, AI Flow e AI Connect, con AI Governance che ne governa l’utilizzo. Pagina scura, nero e lime.">',h,count=1,flags=re.S)
(OUT/'index.html').write_text(h)
for d in('loghi','manifesto'):shutil.copytree(SRC/d,OUT/d,dirs_exist_ok=True)
