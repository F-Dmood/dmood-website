import re,json,os
_src=open('/tmp/mkinfra2.py').read().replace("open('/home/user/infra2/index.html','w').write(html2)","").replace("os.makedirs('/home/user/infra2/img',exist_ok=True)","")
exec(_src)
INF={i+1:v for i,v in enumerate(V)}
hv=open('/home/user/home-verde/index.html').read()
BDG_CSS='\n'.join(l for l in hv[hv.index('/* chiusura */'):hv.index('/* footer che si rivela */')].split('\n') if l.startswith('.bdg') or l.startswith('@keyframes rot'))
FOOT_CSS=hv[hv.index('/* footer che si rivela */'):hv.index('@media(prefers-reduced-motion')]
BS=open('/mnt/project-files/brand/Logo_Dmood.svg').read()
LP=''.join(re.findall(r'<path[^>]*/>',re.sub(r'<metadata>.*?</metadata>','',BS,flags=re.S))).replace('fill="black"','fill="currentColor"').replace('fill="#311DBA"','fill="currentColor"')
LOGO=f'<span class="brand"><svg viewBox="0 0 260 35" aria-label="Dmood">{LP}</svg><small>AI Business Engineering</small></span>'
def nav(light=False,mx=False):
    return f'<header class="nv{" lt" if light else ""}{" mx" if mx else ""}"><div class="w nvi">{LOGO}<nav class="glass" aria-label="Principale"><a href="#">Il modello</a><a href="#">Piattaforma</a><a href="#">Clienti</a><a class="btn" href="#">Contattaci</a></nav></div></header>'
TITLE='<span class="ln"><span style="--i:0">Guidiamo le organizzazioni</span></span><span class="ln"><span style="--i:1">verso il modello <em class="lime">AI First.</em></span></span>'
LEAD="Affianchiamo le aziende nell'adozione dell'intelligenza artificiale, dal lavoro delle persone ai processi dell'intera organizzazione."
CTA='<div class="acts"><a class="btn" href="#">Prenota l\'assessment →</a><a class="lnk" href="#">Scopri di più</a></div>'
BADGE='<a class="bdg fi" href="#" aria-label="Prenota l\'assessment" style="position:absolute;z-index:3"><svg viewBox="0 0 100 100" aria-hidden="true"><defs><path id="cph{n}" d="M50,50 m-38,0 a38,38 0 1,1 76,0 a38,38 0 1,1 -76,0"/></defs><text textLength="236"><textPath href="#cph{n}" textLength="236">Parliamo del vostro percorso · Dmood ·</textPath></text></svg><span class="ct">→</span></a>'
def hero(kind,n):
    b=BADGE.replace('{n}',str(n))
    if kind=='verde':
        return nav()+f'<section class="hero hv"><div class="bl b1"></div><div class="bl b2"></div><div class="grain"></div>{b}<div class="w"><h1>{TITLE}</h1><div class="hrow fi"><p class="lead">{LEAD}</p>{CTA}</div></div></section>'
    if kind=='abisso':
        return nav()+f'<section class="hero ha"><div class="bl a1"></div><div class="bl a2"></div><div class="bl a3"></div><div class="grain"></div><div class="w"><h1>{TITLE}</h1><div class="hrow fi"><p class="lead">{LEAD}</p>{CTA}</div></div></section>'
    if kind=='meta':
        return nav(mx=True)+f'<section class="hero hm"><div class="hm-l"><h1>{TITLE.replace(" class=\"lime\"","")}</h1></div><div class="hm-r"><div class="grain"></div><p class="lead">{LEAD}</p>{CTA}</div></section>'
    if kind=='carta':
        return nav(True)+f'<section class="hero hc"><div class="w"><h1><span class="ln"><span style="--i:0">Guidiamo <span class="sw"><span class="sw-i">le persone</span><span class="sw-i">i processi</span><span class="sw-i">le organizzazioni</span></span></span></span><span class="ln"><span style="--i:1">verso il modello <em>AI First.</em></span></span></h1><div class="hrow fi"><p class="lead">{LEAD}</p><div class="acts"><a class="btn k" href="#">Prenota l\'assessment →</a><a class="lnk" href="#">Scopri di più</a></div></div></div></section>'
    if kind=='verde-sw':
        return nav()+f'<section class="hero hv"><div class="bl b1"></div><div class="bl b2"></div><div class="grain"></div><div class="w"><h1><span class="ln"><span style="--i:0">Guidiamo <span class="sw"><span class="sw-i">le persone</span><span class="sw-i">i processi</span><span class="sw-i">le organizzazioni</span></span></span></span><span class="ln"><span style="--i:1">verso il modello <em class="lime">AI First.</em></span></span></h1><div class="hrow fi"><p class="lead">{LEAD}</p>{CTA}</div></div></section>'
DEF="Un'azienda AI First integra l'intelligenza artificiale in tutte le attività, comprese quelle critiche, perché la usa in modo affidabile, sicuro, privato e indipendente dai provider. Le persone restano al centro, con le loro competenze e responsabilità."
MI=('Nella singola attività','Ogni persona lavora meglio.',"L'AI affianca il lavoro quotidiano: attività più rapide, risultati più precisi, decisioni più informate.",['Efficienza','Precisione','Capacità'])
MA=('Tra le funzioni','I processi diventano <em>uno</em>.',"Report, aggiornamenti, passaggi di consegne: lavoro utile a tutta l'azienda, che pesa su chi lo svolge e rallenta chi lo aspetta. L'AI lo automatizza e collega le funzioni, con l'organizzazione e i ruoli di oggi.",['Continuità','Coerenza','Conoscenza condivisa'])
NUMS=[('60%',"del tempo di lavoro va nel coordinamento: è lo spazio in cui l'AI interviene tra le funzioni.",'Asana, Anatomy of Work Index'),('+25%','di risultati di business in più per le aziende AI First, entro il 2028.','Gartner, 2025')]
tg=lambda k:'<p class="a-tg">'+''.join(f'<span>{x}</span>' for x in k)+'</p>'
def blk(d,c): return f'<div class="{c}"><p class="i-lb">{d[0]}</p><h3 class="a-bs">{d[1]}</h3><p class="a-bd">{d[2]}</p>{tg(d[3])}</div>'
def nums(): return '<div class="a-nr">'+''.join(f'<div><p class="a-nb">{a}</p><p class="a-sd">{b}</p><p class="a-src">Fonte: {c}</p></div>' for a,b,c in NUMS)+'</div>'
HEAD=f'<span class="eb">Il modello AI First</span><h2 class="a-t">L\'AI in ogni processo. <em>Anche nei più critici.</em></h2>'
def aif(kind):
    if kind=='tre':
        return f'<section class="sec paper a-s aif"><div class="w">{HEAD}<p class="a-def">{DEF}</p><div class="a-g">{blk(MI,"a-mi")}{blk(MA,"a-ma")}</div><div class="a-nums"><p class="i-lb">I numeri</p>{nums()}</div></div></section>'
    return f'''<section class="paper a-s aif i-pin a-pin"><div class="i-pt"><div class="i-ps"><div class="w i-pg"><div class="i-pl">{HEAD}<p class="a-def sm">{DEF}</p><div class="i-dots"><span></span><span></span><span></span></div></div><div class="i-pr">
<div class="i-pp ap0" data-k="0"><span class="i-n">01</span>{blk(MI,"")}</div><div class="i-pp ap1" data-k="1"><span class="i-n">02</span>{blk(MA,"")}</div><div class="i-pp ap2" data-k="2"><span class="i-n">03 · I numeri</span>{nums()}</div></div></div></div></div></section>'''
def inf(n):
    h=INF[n][4]
    h=h.replace('i-s','i-s inf',1).replace('id="lit"','')
    return h
# (nome, descrizione, hero, aif, stacco, infra)
C=[("Verde, domanda e risposta","Hero verde con badge; AI First in tre colonne; provider a domanda e risposta; stesso sfondo con spazio dimezzato.",'verde','tre',1,1),
("Abisso e risposta che si accende","Hero su verde abisso con aurora verde-lime; AI First come racconto fissato; la risposta sui provider si accende con lo scroll; carta più scura.",'abisso','pin',3,10),
("Metà e metà, centrata scura","Hero metà carta e metà verde; AI First in tre colonne; provider centrata su verde scuro.",'meta','tre',6,3),
("Carta, una frase per motivo","Hero chiara con la parola che cambia; AI First come racconto fissato; provider in tre frasi; stesso sfondo con una linea.",'carta','pin',2,6),
("Verde, confronto nel pannello","Hero verde; AI First in tre colonne; provider come confronto tra cosa danno e cosa aggiunge, dentro un pannello bianco.",'verde','tre',7,4),
("Abisso, domanda fissa","Hero su verde abisso; AI First in tre colonne; provider con la domanda ferma a sinistra e le risposte che scorrono; carta più chiara.",'abisso','tre',4,5),
("Parola che cambia, card impilate","Hero verde con la parola che cambia; AI First come racconto fissato; provider con card che si impilano su verde scuro.",'verde-sw','pin',6,8),
("Metà e metà, risposta che si accende","Hero metà e metà; AI First in tre colonne; risposta sui provider che si accende; stesso sfondo con spazio dimezzato.",'meta','tre',1,10),
("Carta, domanda e risposta","Hero chiara con la parola che cambia; AI First in tre colonne; provider a domanda e risposta su carta più scura.",'carta','tre',3,1),
("Abisso, racconto e confronto","Hero su verde abisso; AI First come racconto fissato; provider come confronto; stesso sfondo con una linea.",'abisso','pin',2,4)]
vs=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}" data-s="{c[4]}">{hero(c[2],i+1)}{aif(c[3])}{inf(c[5])}</div>' for i,c in enumerate(C))
META=[[c[0],c[1]] for c in C]
st2=stcss.replace('.inf>.w>.i-hd','.inf>.w>:first-child').replace('#infra .i-hd','x').replace('#aifirst','.vr.on .aif').replace('#infra .i-s','.vr.on .inf').replace('.next{background:var(--k)}','')
st2=re.sub(r'(?m)^\.s8[^\n]*\n','',st2)
st2=st2.replace('.inf>.w>.i-hd','.inf>.w>:first-child')
FOOT=f'''<footer class="foot"><div class="w"><div class="fgrid"><div><span class="brand fb"><svg viewBox="0 0 260 35" aria-label="Dmood">{LP}</svg><small>AI Business Engineering</small></span></div><div><b>Sede</b>The Social Hub<br>Via dello Scalo San Lorenzo 10, Roma</div><div><b>Contatti</b>info@developermood.com</div><div><b>Esplora</b>Il modello<br>Piattaforma<br>Clienti</div></div><div class="sig" aria-hidden="true">AI First.</div><div class="legal"><span>Dmood S.r.l. · P.IVA 17789571001</span><span>Privacy · Cookie</span></div></div></footer>'''
CSS3=r"""
.nv{position:absolute;top:0;left:0;right:0;z-index:20;padding:22px 0;color:var(--ink)}.nv.lt{color:var(--k)}
.nvi{display:flex;justify-content:space-between;align-items:center;gap:24px}
.brand{display:inline-flex;flex-direction:column;align-items:flex-start;gap:6px}.brand svg{height:20px;width:149px;display:block}.brand small{font-size:11px;font-weight:600;letter-spacing:.02em;opacity:.7}
.nv.lt .glass{background:rgba(255,255,255,.5);color:var(--k);border-color:rgba(14,26,18,.1);box-shadow:none}
.nv.mx .brand{color:var(--k)}.nv.lt .glass .btn{background:var(--k);color:var(--lime)}
.hv{background:var(--k)}
.ha{background:#07100A}.ha .a1{width:50vw;height:50vw;background:#2E7D4A;opacity:.5;right:-10vw;bottom:-22vw;animation:m1 18s ease-in-out infinite}
.ha .a2{width:26vw;height:26vw;background:#8EFF01;opacity:.22;right:22vw;bottom:-14vw;animation:m2 22s ease-in-out infinite}
.ha .a3{width:30vw;height:30vw;background:#1E5A3A;opacity:.45;left:-10vw;top:-12vw;animation:m2 26s ease-in-out infinite reverse}
.hm{display:grid;grid-template-columns:1.15fr 1fr;padding:0}
.hm-l{background:var(--paper);color:var(--k);display:flex;align-items:flex-end;padding:140px var(--side) clamp(48px,6vw,88px)}
.hm-l h1{font-size:clamp(44px,5.4vw,88px)}
.hm-r{background:var(--k);position:relative;overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end;gap:32px;padding:140px var(--side) clamp(48px,6vw,88px)}
.hm-r .lead{position:relative;z-index:2;margin:0;color:var(--mute)}.hm-r .acts{position:relative;z-index:2}
.hm .nv{}
.hc{background:var(--paper);color:var(--k)}.hc .lead{color:#4F564F}
.sw{display:inline-grid;vertical-align:top}.sw-i{grid-area:1/1;opacity:0;transform:translateY(40%);animation:swc 9s var(--ease) infinite}
.sw-i:nth-child(2){animation-delay:3s}.sw-i:nth-child(3){animation-delay:6s}
@keyframes swc{0%{opacity:0;transform:translateY(40%)}6%,30%{opacity:1;transform:none}36%,100%{opacity:0;transform:translateY(-40%)}}
.hc .sw-i{color:var(--k)}.hv .sw-i{color:var(--ink)}
.a-def.sm{font-size:18px}
.a-pin{padding:var(--sec) 0}
.i-pp.ap0{background:#fff}.i-pp.ap1{background:var(--k);color:var(--ink)}.i-pp.ap2{background:#fff}
.i-pp .a-bs{font-size:clamp(28px,2.8vw,42px)}.i-pp.ap1 .a-bs{font-size:clamp(30px,3.2vw,48px)}
.i-pp .a-tg span{background:rgba(14,26,18,.07)}.i-pp.ap1 .a-tg span{background:rgba(238,242,234,.1)}.i-pp.ap1 .i-lb{opacity:.7}
.i-pp.ap2{flex-direction:column;justify-content:flex-end}.i-pp.ap2 .a-nr{border:0;padding:0;grid-template-columns:1fr 1fr;gap:24px}.i-pp.ap2 .a-nb{font-size:clamp(48px,5vw,80px)}.i-pp.ap2 .a-sd{font-size:16px}
.i-pp>div{width:100%}
.vr.on .inf{border-radius:0 0 36px 36px;position:relative;z-index:1}
main{position:relative;z-index:1;background:var(--k)}
.foot .brand svg{height:22px;width:163px;color:var(--ink)}.foot .brand small{color:var(--mute)}
@media(max-width:860px){
 .hm{grid-template-columns:1fr}.hm-l{padding:130px var(--side) 48px}.hm-r{padding:56px var(--side) 64px}
 .glass{padding:6px}
 .i-pp.ap2 .a-nr{grid-template-columns:1fr}
 .vr.on .inf{border-radius:0 0 28px 28px}
}
"""
JS=r"""
{
const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp=v=>Math.min(1,Math.max(0,v));
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15,rootMargin:'0px 0px -8% 0px'});
const watch=()=>document.querySelectorAll('.vr.on .rv:not(.in)').forEach(el=>motion?io.observe(el):el.classList.add('in'));
document.querySelectorAll('.i-lit').forEach(l=>{l.innerHTML=l.textContent.split(' ').map(w=>`<span class="wd">${w}</span>`).join(' ')});
const META=%META%;
const vrs=[...document.querySelectorAll('.vr')];let cur=1;
const vb=document.getElementById('vb'),nm=vb.querySelector('.nm'),ds=vb.querySelector('.ds'),ta=vb.querySelector('textarea'),st=vb.querySelector('small');
const state={};let db=null;
const paint=()=>{const d=state['h'+cur];vb.querySelectorAll('[data-vv]').forEach(b=>b.classList.toggle('on',d?.verdetto===b.dataset.vv));ta.value=d?.nota||'';
 const v=Object.values(state),l=v.filter(x=>x.verdetto==='like').length,n=v.filter(x=>x.verdetto==='no').length;
 st.textContent=db?`${l} mi piace · ${n} no · ${META.length-l-n} da votare`:(st.dataset.msg||'Caricamento dei voti…')};
const onS=()=>{const vh=innerHeight;
 document.querySelectorAll('.vr.on .i-pt').forEach(p=>{if(innerWidth<=860)return;const r=p.getBoundingClientRect();const k=clamp(-r.top/(r.height-vh));const idx=Math.min(2,Math.floor(k*3.2));
  p.querySelectorAll('.i-pp').forEach((e,i)=>{e.classList.toggle('on',i===idx);e.classList.toggle('past',i<idx)});p.querySelectorAll('.i-dots span').forEach((e,i)=>e.classList.toggle('on',i<=idx))});
 document.querySelectorAll('.vr.on .i-lit').forEach(l=>{const ws=l.querySelectorAll('.wd');const r=l.getBoundingClientRect();const pr=clamp((vh*.85-r.top)/(r.height+vh*.35));const n=motion?Math.round(pr*ws.length):ws.length;ws.forEach((w,i)=>w.classList.toggle('on',i<n))})};
const go=(n)=>{cur=(n+META.length-1)%META.length+1;vrs.forEach(v=>v.classList.toggle('on',+v.dataset.v===cur));document.body.className='s'+vrs[cur-1].dataset.s;
 nm.querySelector('b').textContent=`${cur} di ${META.length} · ${META[cur-1][0]}`;ds.textContent=META[cur-1][1];paint();watch();scrollTo({top:0,behavior:'instant'});onS()};
vb.querySelector('.pv').onclick=()=>go(cur-1);vb.querySelector('.nx').onclick=()=>go(cur+1);
vb.querySelector('.ntb').onclick=()=>{vb.classList.toggle('nt');if(vb.classList.contains('nt'))ta.focus()};
let busy=false;
const save=async patch=>{if(!db){st.textContent='Apri la pagina da claude.ai, con il tuo account, per votare';return}if(busy)return;busy=true;const id='h'+cur;
 const next={...(state[id]||{}),...patch,nota:ta.value,numero:cur,nome:META[cur-1][0],aggiornato:new Date().toISOString()};
 try{await db.doc('combo-v1/'+id).set(next);state[id]=next;paint()}catch(e){st.textContent='Non salvato, riprova'}finally{busy=false}};
vb.querySelectorAll('[data-vv]').forEach(b=>b.onclick=()=>save({verdetto:state['h'+cur]?.verdetto===b.dataset.vv?'':b.dataset.vv}));
ta.addEventListener('blur',()=>{if(ta.value!==(state['h'+cur]?.nota||''))save({})});
addEventListener('scroll',()=>requestAnimationFrame(onS),{passive:true});addEventListener('resize',onS);
go(1);
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(META.map((_,i)=>db.doc('combo-v1/h'+(i+1)).get().catch(()=>null)));all.forEach((sn,i)=>{if(sn&&sn.exists)state['h'+(i+1)]=sn.data()});}catch(e){db=null;st.dataset.msg='Apri la pagina da claude.ai, con il tuo account, per votare'}paint()})();
}
""".replace('%META%',json.dumps(META,ensure_ascii=False))
VB='<div class="vb" id="vb"><div class="ar"><button class="pv" type="button" aria-label="Versione precedente">←</button><button class="nx" type="button" aria-label="Versione successiva">→</button></div><div class="nm"><b></b><small>Caricamento dei voti…</small></div><div class="vt2"><button type="button" data-vv="like">👍</button><button type="button" data-vv="no">👎</button><button class="ntb" type="button">Nota</button></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>'
out=f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · dieci combinazioni del sito</title>
<meta name="claude:search" content="Dieci combinazioni complete e responsive del sito Dmood: hero, il modello AI First, perché non usare direttamente i provider, footer che si rivela. Ogni versione combina hero, layout, stacchi e copy votati. Si votano dalla barra in basso.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>
{base_css}
{BDG_CSS}
{FOOT_CSS}
{css}
{css2}
{st2}
{CSS3}
@media(prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}.ln>span{{transform:none}}.fi,.rv{{opacity:1;transform:none}}.sw-i{{opacity:0}}.sw-i:last-child{{opacity:1;transform:none}}}}
</style>
</head>
<body>
<main>{vs}</main>
{FOOT}
{VB}
<script>
{JS}
</script>
</body>
</html>'''
os.makedirs('/home/user/combo',exist_ok=True)
open('/home/user/combo/index.html','w').write(out)
print(len(out))
