# Prova (Fabio 2026-12-28): gerarchia di Dmood Intelligence. My Agent usa AI Module, AI Flow, AI Connect; AI Governance governa l'utilizzo.
# Legge il sito pulito, aggiunge tre composizioni accanto a quella attuale e una barra per confrontarle. Il sito vero non viene toccato.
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
H1=f'''<div class="hx hx1" data-h="1">{card('a',AG,'wide')}
<div class="hx-j dn"><span>Utilizza</span></div>
<div class="hx-3">{card('m',MD,'',"s")}{card('f',FL+FL4,'fl',"s")}{card('c',CN,'',"s")}</div>
<div class="hx-j up"><span>L’utilizzo è governato da</span></div>
{card('g',GV,'wide')}</div>'''
H2=f'''<div class="hx hx2" data-h="2"><div class="hx-in"><div class="hx-top">{nl('a')}{AG}</div>
<div class="hx-tl"><p class="hx-lb">Utilizza</p><div class="hx-3">{nl('m','s')}{nl('f','s')}{nl('c','s')}</div></div></div>
<div class="hx-gv">{nl('g')}{KPI}</div></div>'''
H3=f'''<div class="hx hx3" data-h="3"><div class="hx-lr">{card('a',AG,'tall')}<div class="hx-br"><span>Utilizza</span></div>
<div class="hx-st">{card('m',MDs,'row','s')}{card('f',FLs,'row','s')}{card('c',CN,'row cn','s')}</div></div>
<div class="hx-j up"><span>L’utilizzo è governato da</span></div><div class="hx-c hx-gb">{nl('g','s')}{KPI}</div></div>'''
CSS='''
html[data-hx="1"] .slot[data-s=intelligence] .blk.ma,html[data-hx="2"] .slot[data-s=intelligence] .blk.ma,html[data-hx="3"] .slot[data-s=intelligence] .blk.ma{display:none!important}
.hx{display:none;--ln:rgba(238,239,235,.1);--ln2:rgba(238,239,235,.26);--pd:clamp(22px,3vw,43px)}
html[data-hx="1"] .hx1,html[data-hx="2"] .hx2,html[data-hx="3"] .hx3{display:block}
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
/* raccordi */
.hx-j{position:relative;height:84px;display:flex;justify-content:center;align-items:center;--c:calc((100% - 40px)/6)}
.hx-j span,.hx-br span{position:relative;z-index:1;font-size:12px;line-height:1;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#EEF2EA!important;background:#000;white-space:nowrap;border:1px solid var(--ln2);border-radius:99px;padding:9px 14px}
.hx-j::before{content:"";position:absolute;left:50%;top:0;bottom:0;border-left:1px solid var(--ln2)}
.hx-j::after{content:"";position:absolute;left:var(--c);right:var(--c);height:16px;border:1px solid var(--ln2)}
.hx-j.dn::after{bottom:0;border-bottom:0;border-radius:12px 12px 0 0}.hx-j.up::after{top:0;border-top:0;border-radius:0 0 12px 12px}
.hx-j.dn span{margin-bottom:14px}.hx-j.up span{margin-top:14px}
/* 1 tre livelli */
.hx1 .wide{display:grid;grid-template-columns:5fr 7fr;gap:clamp(24px,4vw,60px)}
.hx1 .hx-3 .scr.mn{min-height:300px!important}
.hx1 .hx-3 .hx-t{min-height:5.98em}.hx1 .hx-3 .scr.mn{flex:1 0 auto}
.hx1 .hx-3 .mn-g2{min-height:0!important}.hx1 .hx-3 .mn-w{padding:13px}.hx1 .hx-3 .mn-fw .mn-w6{font-size:15.5px}
.hx1 .hx-3 .mn-c{min-height:0;height:100%}
/* 2 perimetro */
.hx2{border:1px solid rgba(142,255,1,.5);border-radius:32px;padding:12px;background:#000}
.hx2 .hx-in{background:#111214;border:1px solid var(--ln);border-radius:22px;overflow:hidden}
.hx2 .hx-top{display:grid;grid-template-columns:5fr 7fr;gap:clamp(24px,4vw,60px);padding:var(--pd) var(--pd) 0}
.hx2 .hx-tl{border-top:1px solid var(--ln);background:#18191B;padding:28px var(--pd) var(--pd)}
.hx2 .hx-lb{margin:0 0 22px;font-size:12px;line-height:1.5;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#8EFF01}
.hx2 .hx-3{gap:0}.hx2 .hx-3 .hx-t{padding:0 28px;border-left:1px solid rgba(238,239,235,.16)}.hx2 .hx-3 .hx-t:first-child{padding-left:0;border-left:0}.hx2 .hx-3 .hx-t:last-child{padding-right:0}
.hx2 .hx-gv{display:grid;grid-template-columns:5fr 7fr;gap:clamp(24px,4vw,60px);align-items:center;padding:36px calc(var(--pd) + 1px) 28px}
html[data-hx] body section.ic4s.pal .hx .hx-kp.scr.mn{box-shadow:none!important;min-height:0!important;padding:0!important;border:0!important;background:transparent!important;border-radius:0!important;margin:0!important}
.hx-kr{display:grid;grid-template-columns:repeat(3,auto);justify-content:space-between;gap:24px}.hx-kr>div{display:flex;flex-direction:column;gap:12px}.hx-kr .mn-l{white-space:nowrap}.hx-kr .mn-k{white-space:nowrap}
/* 3 una sola vista */
.hx-lr{display:grid;grid-template-columns:minmax(0,5fr) 76px minmax(0,6.4fr)}
.hx-st{display:grid;gap:16px;grid-template-rows:repeat(3,1fr)}
.hx-br{position:relative;display:grid;place-items:center}
.hx-br::before{content:"";position:absolute;left:0;right:0;top:50%;border-top:1px solid var(--ln2)}
.hx-br::after{content:"";position:absolute;right:0;width:14px;top:calc(100%/6 - 5px);bottom:calc(100%/6 - 5px);border:1px solid var(--ln2);border-right:0;border-radius:12px 0 0 12px}
.hx-br span{writing-mode:vertical-rl;transform:rotate(180deg) translateX(6px);padding:14px 9px}
.hx3 .row{display:grid!important;grid-template-columns:1fr 1fr;gap:24px;padding:28px 28px 0}
.hx3 .row .hx-t{padding-bottom:28px}
.hx3 .row .scr.mn{min-height:0!important;height:100%;padding:14px 18px 10px!important}
.hx3 .row .hx-li{padding:12px 0}.hx3 .row .hx-li:first-child{padding-top:4px}.hx3 .row .hx-li b{font-size:14px}
.hx3 .cn .mn-c{min-height:0}.hx3 .cn .mn-mx{grid-template-columns:34px repeat(4,1fr);gap:5px}.hx3 .cn .mn-mx i{aspect-ratio:auto;height:22px;border-radius:5px}.hx3 .cn .mn-mh{font-size:10px}
.hx3 .hx-j{height:76px}.hx3 .hx-j::before{top:16px}.hx3 .hx-j::after{left:20.6%;right:26.4%}
.hx3 .hx-gb{display:grid;grid-template-columns:5fr 6.4fr;gap:76px;align-items:center;padding:28px var(--pd)}
.hx3 .hx-gb .hx-kr{padding-right:20px}
@media(max-width:1100px) and (min-width:861px){.hx3 .hx-lr{grid-template-columns:minmax(0,4fr) 64px minmax(0,6fr)}}
.hx1 .fl .mnf{display:none!important}
@media(max-width:1240px) and (min-width:861px){.hx1 .fl .mn1{display:none!important}.hx1 .fl .mnf{display:block!important}.hx1 .hx-3 .hx-c{padding:28px 24px 0}.hx1 .hx-3 .scr.mn{padding:18px!important}.hx1 .hx-3 .hx-li{gap:8px}.hx1 .hx-3 .hx-li b{font-size:13.5px}.hx1 .hx-3 .hx-chip{font-size:11px;padding:4px 8px}.hx1 .hx-3 .mn-mx{gap:5px}.hx1 .hx-3 .mn-mx,.hx3 .cn .mn-mx{grid-template-columns:28px repeat(4,minmax(0,1fr))!important}.hx1 .hx-3 .mn-mh,.hx3 .cn .mn-mh{font-size:9px}}
@media(max-width:860px){
.hx-3,.hx1 .wide,.hx2 .hx-top,.hx2 .hx-gv,.hx-lr,.hx3 .hx-gb{grid-template-columns:minmax(0,1fr)!important}
.hx .hx-c{gap:24px}.hx1 .hx-3 .hx-t{min-height:0}
.hx1 .mn-mx i{aspect-ratio:auto!important;height:clamp(28px,7vw,54px)}.hx-3{gap:12px}.hx-st{grid-template-rows:none;gap:12px}
.hx-j{height:76px}.hx-j::after{display:none}.hx-j.dn span,.hx-j.up span{margin:0}
.hx-br{height:76px}.hx-br::before{left:50%;right:auto;top:0;bottom:0;border-top:0;border-left:1px solid var(--ln2)}.hx-br::after{display:none}.hx-br span{writing-mode:horizontal-tb;transform:none;padding:9px 14px}
.hx2{border-radius:28px;padding:8px}.hx2 .hx-tl{padding-top:24px}.hx2 .hx-3{gap:0}.hx2 .hx-3 .hx-t{padding:18px 0!important;border-left:0;border-top:1px solid rgba(238,239,235,.12)}.hx2 .hx-3 .hx-t:first-child{border-top:0;padding-top:0!important}.hx2 .hx-3 .hx-t:last-child{padding-bottom:0!important}
.hx2 .hx-gv{padding:26px var(--pd) 24px}
.hx3 .row{grid-template-columns:minmax(0,1fr);gap:0;padding:var(--pd) var(--pd) 0}.hx3 .row .hx-t{padding-bottom:20px}
.hx3 .hx-j::before{top:0}.hx3 .hx-gb{gap:24px;padding:var(--pd)}.hx3 .hx-gb .hx-kr{padding:0}
.hx-kr{gap:14px}.hx-kr .mn-l{font-size:10.5px!important;letter-spacing:.03em!important}.hx .hx-kr .mn-k{font-size:23px}
.hx .mn-dph{min-width:0}.hx .mn-k{white-space:nowrap;font-size:22px}.hx .mn-wr{gap:7px}.hx .mn-rg.sm{width:36px;height:36px}.hx .mn-g2 .mn-l{font-size:10.5px;letter-spacing:.03em}.hx3 .cn .scr.mn{padding-bottom:20px!important}}
/* barra della prova */
#ck{display:none!important}
.hxb{position:fixed;left:50%;bottom:16px;transform:translate(-50%,24px);opacity:0;pointer-events:none;transition:opacity .25s,transform .25s;z-index:9000;display:flex;gap:4px;padding:5px;border-radius:99px;background:rgba(11,12,13,.94);border:1px solid rgba(255,255,255,.18);box-shadow:0 14px 36px -14px #000;max-width:calc(100vw - 16px)}
.hxb.on{opacity:1;pointer-events:auto;transform:translate(-50%,0)}
.hxb button{all:unset;box-sizing:border-box;cursor:pointer;min-height:40px;padding:0 15px;border-radius:99px;font:600 13.5px/40px 'Hanken Grotesk',system-ui,sans-serif;color:#C9CCC6;white-space:nowrap}
.hxb button:hover{color:#fff}.hxb button:focus-visible{outline:2px solid #8EFF01}
.hxb button[aria-pressed=true]{background:#EEF2EA;color:#0B0C0D}
@media(max-width:480px){.hxb button{padding:0 11px;font-size:12.5px}}
'''
JS='''(function(){var R=document.documentElement,B=document.querySelector('.hxb'),S=document.querySelector('.slot[data-s=intelligence]'),K='dm-gerarchia';
function set(v,mv){R.setAttribute('data-hx',v);[].forEach.call(B.children,function(b){b.setAttribute('aria-pressed',b.dataset.v===v)});try{localStorage.setItem(K,v)}catch(e){}
if(mv){var a=S.querySelector('.ccl').getBoundingClientRect().top;if(a<0||a>innerHeight*.6)scrollBy({top:a-90,behavior:'instant'})}}
var v='1';try{v=localStorage.getItem(K)||'1'}catch(e){}set(v);
B.addEventListener('click',function(e){var b=e.target.closest('button');if(b)set(b.dataset.v,true)});
function vis(){var r=S.getBoundingClientRect();B.classList.toggle('on',r.top<innerHeight*.6&&r.bottom>innerHeight*.35)}
addEventListener('scroll',vis,{passive:true});addEventListener('resize',vis);vis();
if(!location.hash)addEventListener('load',function(){setTimeout(function(){if(scrollY<10)scrollTo({top:S.getBoundingClientRect().top+scrollY,behavior:'instant'})},250)});
})();'''
BAR='<div class="hxb" role="group" aria-label="Proposte per la sezione">'+''.join(f'<button type="button" data-v="{v}">{t}</button>' for v,t in [('0','Attuale'),('1','1 · Livelli'),('2','2 · Perimetro'),('3','3 · Vista unica')])+'</div>'
# i tre blocchi entrano subito dopo quello attuale, dentro lo stesso contenitore
a=sec.rindex('</article></div>')+len('</article></div>');assert sec[a:].startswith('</div></section>')
sec=sec[:a]+H1+H2+H3+sec[a:]
h=h[:i]+sec+h[j:]
q='#mb,.mqs-tab,.mqs-menu,.mqs-m,[class^="mqs-"],#sb';assert q in h
h=h.replace(q,'#mb,#sb',1)   # nella prova resta il selettore dispositivi
k=h.rindex('</body>');h=h[:k]+'<style>'+CSS+'</style>'+BAR+'<script>'+JS+'</script>'+h[k:]
h=re.sub(r'<title>.*?</title>','<title>Dmood · Gerarchia di Dmood Intelligence</title><meta name="claude:search" content="Prova del sito Dmood con tre composizioni della sezione Dmood Intelligence, da confrontare con quella attuale dalla barra in basso. Mostra My Agent che utilizza AI Module, AI Flow e AI Connect, con AI Governance che ne governa l’utilizzo. Pagina scura, nero e lime.">',h,count=1,flags=re.S)
(OUT/'index.html').write_text(h)
for d in('loghi','manifesto'):shutil.copytree(SRC/d,OUT/d,dirs_exist_ok=True)
