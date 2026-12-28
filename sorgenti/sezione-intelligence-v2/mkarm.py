import re,json,os
exec(open('/tmp/mkcombo.py').read())
IC={'mi':'<path d="M3 6h9a6 6 0 0 1 6 6 6 6 0 0 1-6 6H3z"/>','ma':'<rect x="3" y="3" width="8" height="8" rx="3"/><rect x="13" y="3" width="8" height="8" rx="4"/><rect x="3" y="13" width="8" height="8" rx="4"/><rect x="13" y="13" width="8" height="8" rx="3"/>',
'mod':'<rect x="3" y="4" width="7" height="16" rx="3"/><rect x="12" y="4" width="9" height="4.6" rx="2.3"/><rect x="12" y="9.7" width="9" height="4.6" rx="2.3"/><rect x="12" y="15.4" width="9" height="4.6" rx="2.3"/>',
'dat':'<path d="M4 4h6v16H6a2 2 0 0 1-2-2z"/><path d="M12 4h3a6 6 0 0 1 6 6v4a6 6 0 0 1-6 6h-3z"/>',
'gov':'<rect x="3" y="10" width="5" height="10" rx="2"/><rect x="10" y="6" width="5" height="14" rx="2"/><path d="M17 3h1a3 3 0 0 1 3 3v14h-4z"/>'}
ico=lambda k:f'<span class="ic"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{IC[k]}</svg></span>'

LOGOS='<div class="pl">'+''.join(f'<span>{s}<b>{n}</b></span>' for n,s in PROV2)+'</div>'
NAV=f'<header class="nv"><div class="w nvi"><span class="brand"><svg viewBox="0 0 260 35" aria-label="Dmood">{LP}</svg><small>AI Business Engineering</small></span><nav class="glass" aria-label="Principale"><a href="#">Il modello</a><a href="#">Piattaforma</a><a href="#">Clienti</a><a class="btn" href="#">Contattaci</a></nav></div></header>'
HERO=f'''<section class="hero">{NAV}<div class="bl b1"></div><div class="bl b2"></div><div class="grain"></div>
<div class="w g hero-in"><h1 class="c-9"><span class="ln"><span style="--i:0">Guidiamo le organizzazioni</span></span><span class="ln"><span style="--i:1">verso il modello <em class="lime">AI First.</em></span></span></h1>
<p class="lead c-6 fi">Affianchiamo le aziende nell'adozione dell'intelligenza artificiale, dal lavoro delle persone ai processi dell'intera organizzazione.</p>
<div class="acts c-r fi"><a class="btn" href="#">Prenota l'assessment →</a></div></div></section>'''
def head(eb,title,side):
    return f'<div class="g hd"><p class="lab c-12 rv">{eb}</p><h2 class="c-7 rv">{title}</h2><div class="c-side rv">{side}</div></div>'
tags=lambda k:'<p class="tg">'+''.join(f'<span>{x}</span>' for x in k)+'</p>'
AIF=f'''<section class="sec paper aif"><div class="w">
{head("Il modello AI First","L'AI in ogni processo. <em>Anche nei più critici.</em>",f'<p class="txt">{DEF}</p>')}
<div class="g blk"><div class="c-6 lv lt rv">{ico("mi")}<p class="lab">{MI[0]}</p><h3>{MI[1]}</h3><p class="txt s">{MI[2]}</p>{tags(MI[3])}</div>
<div class="c-6 c-6b lv dk rv">{ico("ma")}<p class="lab">{MA[0]}</p><h3>{MA[1]}</h3><p class="txt s">{MA[2]}</p>{tags(MA[3])}</div></div>
<div class="g blk nums"><p class="lab c-12">I numeri</p>'''+''.join(f'<div class="c-4 rv"><p class="num">{a}</p><p class="txt s">{b}</p><p class="src">Fonte: {c}</p></div>' for a,b,c in NUMS)+'</div></div></section>'
RK=['mod','dat','gov']
R=[("Multimodello","Il modello giusto per ogni attività.","Un AI gateway sceglie tra i modelli in base a qualità, costo e riservatezza."),
   ("Dati","I dati restano dell'azienda.","Un unico data layer collega i sistemi aziendali e passa ai modelli solo il contesto utile."),
   ("Governance","Regole e costi in un unico punto.","Accessi, policy e consumi si gestiscono centralmente, per tutti i modelli.")]
SIDE=f'<p class="txt">I provider offrono i modelli. Un\'azienda ha bisogno di un sistema che li governi.</p>{LOGOS}'
QH=head("Perché un'infrastruttura","Perché non usare <em>direttamente</em> i provider?",SIDE)
VA=f'<section class="sec paper inf">{"<div class=w>"}{QH}<div class="blk rows">'+''.join(f'<div class="g row rv"><p class="lab c-4 il">{ico(RK[i])}{a}</p><h3 class="c-4">{b}</h3><p class="txt s c-4">{c}</p></div>' for i,(a,b,c) in enumerate(R))+'</div><a class="lnk more rv" href="#">Come funziona Dmood Intelligence →</a></div></section>'
CMP=[("Modelli","Un modello alla volta.","Tutti i modelli, scelti per ogni attività."),("Dati","Le domande delle persone.","I sistemi e i dati aziendali, in un unico data layer."),("Regole","Un account per persona.","Regole, accessi e costi in un unico punto.")]
VB_=f'<section class="sec paper inf">{"<div class=w>"}{QH}<div class="blk rows"><div class="g row th"><span class="c-4"></span><p class="lab c-4">I provider danno</p><p class="lab c-4 on">L\'infrastruttura aggiunge</p></div>'+''.join(f'<div class="g row rv"><p class="lab c-4 il">{ico(RK[i])}{a}</p><p class="txt s c-4 mut" data-h="I provider danno">{b}</p><h3 class="c-4" data-h="L\'infrastruttura aggiunge">{c}</h3></div>' for i,(a,b,c) in enumerate(CMP))+'</div><a class="lnk more rv" href="#">Come funziona Dmood Intelligence →</a></div></section>'
VERS=[("Domanda e risposta","Il provider a domanda e risposta, con le tre righe allineate alle colonne della sezione AI First.",VA),("Confronto","Il provider come confronto tra cosa danno e cosa aggiunge l'infrastruttura, sulla stessa griglia.",VB_)]
CSS=r"""
:root{--k:#0E1A12;--ink:#EEF2EA;--paper:#ECE9E2;--lime:#8EFF01;--mute:#93A396;--line:rgba(14,26,18,.16);
--sec:clamp(96px,11vw,168px);--blk:clamp(56px,6.5vw,96px);--el:24px;--side:clamp(20px,5.5vw,80px);--gut:20px;--r:24px;--pad:clamp(28px,3vw,44px);
--t-d:clamp(46px,6.4vw,100px);--t-2:clamp(36px,4.4vw,66px);--t-3:clamp(23px,2.2vw,32px);--t-3x:clamp(30px,3.4vw,50px);--t-n:clamp(60px,7vw,108px);--t-b:clamp(17px,1.35vw,20px);--t-l:14px;
--ease:cubic-bezier(.2,.8,.2,1);--dur:1.6s}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--k);color:var(--ink);font:400 var(--t-b)/1.5 "Hanken Grotesk",system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
em{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;letter-spacing:-.02em}
a{color:inherit;text-decoration:none}
.w{max-width:1440px;margin:0 auto;padding:0 var(--side)}
.g{display:grid;grid-template-columns:repeat(12,1fr);column-gap:var(--gut)}
.c-4{grid-column:span 4}.c-6{grid-column:1/span 6}.c-7{grid-column:1/span 7}.c-8{grid-column:span 8}.c-9{grid-column:1/span 9}.c-12{grid-column:1/-1}
.c-side{grid-column:9/span 4;align-self:end}.c-r{grid-column:8/span 5;justify-self:end;align-self:end}
h1,h2,h3{margin:0;font-weight:600;letter-spacing:-.065em;line-height:1}
h1{font-size:var(--t-d)}h2{font-size:var(--t-2)}h3{font-size:var(--t-3);letter-spacing:-.05em;line-height:1.08}h3.xl{font-size:var(--t-3x)}
.lab{margin:0 0 16px;font-size:var(--t-l);font-weight:600;letter-spacing:.01em;opacity:.55}
.txt{margin:0;color:inherit;opacity:.72;max-width:32em}.txt.s{font-size:17px;margin-top:16px}
.lime{color:var(--lime)}
.btn{display:inline-flex;align-items:center;gap:10px;background:var(--lime);color:var(--k);font-weight:600;font-size:17px;padding:16px 26px;border-radius:99px;white-space:nowrap}
.lnk{font-weight:600;font-size:17px;border-bottom:2px solid currentColor;padding-bottom:3px}
.sec{padding:var(--sec) 0}.paper{background:var(--paper);color:var(--k)}
/* nav */
.nv{position:absolute;top:0;left:0;right:0;z-index:20;padding:22px 0}.nvi{display:flex;justify-content:space-between;align-items:center}
.brand{display:inline-flex;flex-direction:column;gap:6px}.brand svg{height:20px;width:149px;display:block;color:var(--ink)}.brand small{font-size:11px;font-weight:600;opacity:.65}
.glass{display:flex;gap:28px;align-items:center;padding:8px 8px 8px 24px;border-radius:99px;background:rgba(14,26,18,.35);backdrop-filter:blur(16px) saturate(1.8);-webkit-backdrop-filter:blur(16px) saturate(1.8);border:1px solid rgba(255,255,255,.14);box-shadow:inset 0 1px 0 rgba(255,255,255,.3);font-size:15px;font-weight:500}
.glass .btn{padding:10px 18px;font-size:15px}
/* hero */
.hero{position:relative;min-height:100svh;display:flex;align-items:flex-end;padding:160px 0 var(--blk);overflow:hidden;background:#0A140D}
.hero-in{position:relative;z-index:2;width:100%;row-gap:var(--blk)}
.hero h1{max-width:12em}.hero .lead{margin:0;color:var(--mute);align-self:end}
.acts{display:flex;gap:28px;align-items:center;flex-wrap:wrap}
.bl{position:absolute;border-radius:50%;filter:blur(110px);pointer-events:none}
.b1{width:46vw;height:46vw;background:#24603A;opacity:.42;right:-12vw;bottom:-18vw;animation:m1 18s ease-in-out infinite}
.b2{width:38vw;height:38vw;background:#1A5A54;opacity:.36;right:20vw;bottom:-26vw;animation:m2 20s ease-in-out infinite}
@keyframes m1{50%{transform:translate(-8vw,-4vw)}}@keyframes m2{50%{transform:translate(7vw,-5vw)}}
.grain{position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:1}
.grain::after{content:"";position:absolute;inset:-50%;opacity:.14;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");animation:gn 1s steps(4) infinite}
@keyframes gn{25%{transform:translate(-3%,2%)}50%{transform:translate(2%,-3%)}75%{transform:translate(-1%,-2%)}}
.bdg{position:absolute;z-index:3;right:var(--side);top:150px;width:clamp(110px,11vw,160px);aspect-ratio:1}
.bdg svg{width:100%;height:100%;animation:rot 24s linear infinite}.bdg text{font:600 9.2px "Hanken Grotesk",sans-serif;letter-spacing:2.4px;fill:#F2F0EA;text-transform:uppercase}
.bdg .ct{position:absolute;inset:30%;border-radius:50%;background:var(--ink);color:var(--k);display:grid;place-items:center;font-size:clamp(20px,2.2vw,30px);font-weight:600}
@keyframes rot{to{transform:rotate(360deg)}}
.ln{display:block;overflow:hidden;padding-bottom:.06em}.ln>span{display:block;transform:translateY(110%);animation:ri var(--dur) var(--ease) forwards;animation-delay:calc(.2s + var(--i)*.14s)}@keyframes ri{to{transform:none}}
.fi{opacity:0;animation:fi var(--dur) var(--ease) .9s forwards}@keyframes fi{to{opacity:1}}
/* intestazione di sezione: sempre uguale */
.hd{row-gap:0}.hd h2{max-width:12em}.hd .c-side .txt{font-size:var(--t-b)}
.blk{margin-top:var(--blk)}
/* AI First */
.lv{border-radius:var(--r);padding:var(--pad)}.lv.lt{background:#fff}.c-6b{grid-column:7/span 6}
.lv.dk{background:var(--k);color:var(--ink)}
.tg{margin:24px 0 0;display:flex;flex-wrap:wrap;gap:8px}.tg span{font-size:14px;font-weight:500;padding:7px 14px;border-radius:99px;background:rgba(14,26,18,.07)}.dk .tg span{background:rgba(238,242,234,.1)}
.nums{border-top:1px solid var(--line);padding-top:var(--el)}
.num{margin:0;font-size:var(--t-n);font-weight:600;letter-spacing:-.075em;line-height:.9}
.src{margin:10px 0 0;font-size:12px;opacity:.45}
/* stacco: stesso sfondo, spazio dimezzato */
.aif{padding-bottom:calc(var(--sec)*.5)}.inf{padding-top:calc(var(--sec)*.5);border-radius:0 0 36px 36px;position:relative;z-index:1}
.aif .w::after{content:"";display:block;height:1px;background:var(--line);margin-top:calc(var(--sec)*.5)}
/* provider */
.pl{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:var(--el)}.pl span{display:inline-flex;align-items:center;gap:10px;font-size:17px;font-weight:600;letter-spacing:-.02em;opacity:.8}.pl svg{width:22px;height:22px}
.rows{border-top:1px solid var(--line)}
.row{padding:var(--el) 0 calc(var(--el)*1.3);border-bottom:1px solid var(--line);align-items:baseline}
.row .lab{margin:0}.row .txt.s{margin:0}
.row.th{padding:16px 0}.row.th .on{opacity:1}
.mut{opacity:.55}
.ic{display:grid;place-items:center;width:48px;height:48px;border-radius:14px;background:#D5DECB;color:var(--k);margin-bottom:28px}.ic svg{width:24px;height:24px}
.dk .ic{background:#1F3526;color:var(--ink)}
.lab.il{display:flex;align-items:center;gap:14px;opacity:1}.lab.il .ic{margin:0;width:40px;height:40px;border-radius:12px}.lab.il .ic svg{width:20px;height:20px}
.row{align-items:center}
.more{display:inline-block;margin-top:var(--blk)}
/* movimento unico */
.rv{opacity:0;transform:translateY(48px);transition:opacity var(--dur) var(--ease),transform var(--dur) var(--ease);transition-delay:calc(var(--i,0)*.12s)}.rv.in{opacity:1;transform:none}
/* footer */
main{position:relative;z-index:1;background:var(--k)}
.foot{padding:var(--sec) 0 40px;position:sticky;bottom:0;z-index:0}
.fgrid{font-size:17px;color:var(--mute);row-gap:32px}.fgrid b{display:block;color:var(--ink);font-weight:600;margin-bottom:8px;font-size:15px}
.fgrid>div:first-child{grid-column:1/span 6}.fgrid>div{grid-column:span 2}
.sig{margin-top:var(--blk);font-size:clamp(80px,19vw,300px);font-weight:700;letter-spacing:-.075em;line-height:.82;background:radial-gradient(30% 60% at 20% 40%,#3FA066,transparent 70%),radial-gradient(30% 60% at 70% 60%,#8EFF01,transparent 70%),radial-gradient(25% 50% at 50% 30%,#1F6F68,transparent 70%),#1E3426;background-size:200% 200%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:inl 14s ease-in-out infinite alternate;padding-bottom:.05em}
@keyframes inl{0%{background-position:0% 0%}50%{background-position:100% 60%}100%{background-position:40% 100%}}
.legal{display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;margin-top:var(--blk);padding-top:24px;border-top:1px solid rgba(238,242,234,.12);font-size:14px;color:#6A6A66}
.vr{display:none}.vr.on{display:block}
@media(max-width:860px){
 .g{grid-template-columns:1fr}.c-4,.c-6,.c-7,.c-8,.c-9,.c-12,.c-side,.c-r{grid-column:1/-1;justify-self:start}
 .glass a:not(.btn){display:none}.glass{padding:6px}
 .bdg{display:none}.hero-in{row-gap:32px}
 .hd .c-side{margin-top:var(--el)}
 .blk.g{row-gap:var(--gut)}.c-6b{grid-column:1/-1}
 .nums{row-gap:40px}
 .row{row-gap:8px}.row.th{display:none}.row [data-h]::before{content:attr(data-h);display:block;font-family:inherit;font-size:13px;font-weight:600;letter-spacing:0;opacity:.6;margin:8px 0 2px}
 .fgrid>div,.fgrid>div:first-child{grid-column:1/-1}
}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.ln>span{transform:none}.fi,.rv{opacity:1;transform:none}}
"""
FOOT2=f'''<footer class="foot"><div class="w"><div class="g fgrid"><div><span class="brand"><svg viewBox="0 0 260 35" aria-label="Dmood" style="width:163px;height:22px">{LP}</svg><small>AI Business Engineering</small></span></div><div><b>Sede</b>The Social Hub<br>Via dello Scalo San Lorenzo 10, Roma</div><div><b>Contatti</b>info@developermood.com</div><div><b>Esplora</b>Il modello<br>Piattaforma<br>Clienti</div></div><div class="legal"><span>Dmood S.r.l. · P.IVA 17789571001</span><span>Privacy · Cookie</span></div></div></footer>'''
vs=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{v[2]}</div>' for i,v in enumerate(VERS))
META=[[v[0],v[1]] for v in VERS]
JS2=JS.replace(json.dumps([[c[0],c[1]] for c in C],ensure_ascii=False),json.dumps(META,ensure_ascii=False)).replace("combo-v1/","armonia-v1/").replace("document.body.className='s'+vrs[cur-1].dataset.s;","").replace("scrollTo({top:0,behavior:'instant'});","")
JS2=JS2.replace("const watch=()=>document.querySelectorAll('.vr.on .rv:not(.in)')","const watch=()=>document.querySelectorAll('.rv:not(.in)')")
JS2=JS2.replace("go(1);","go(1);document.querySelectorAll('.rv').forEach(r=>{const sib=[...r.parentElement.children].filter(x=>x.classList.contains('rv'));r.style.setProperty('--i',sib.indexOf(r))});")
out=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · versione armonizzata</title>
<meta name="claude:search" content="Versione armonizzata del sito Dmood: una griglia a 12 colonne, cinque misure di testo, tre misure di spazio, un'intestazione di sezione uguale per tutte, un solo movimento. Hero, il modello AI First, perché non usare direttamente i provider, footer.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{CSS}
{re.search(r'\.vb\{.*?@media\(max-width:860px\)',css,re.S).group(0).rsplit('@media',1)[0]}
@media(max-width:860px){{.vb{{grid-template-columns:auto 1fr auto}}.vb .vt2{{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr 1fr}}}}
</style></head><body>
<main>{HERO}{AIF}<div id="infra">{vs}</div></main>
{FOOT2}
{VB}
<script>{JS2}</script></body></html>'''
os.makedirs('/home/user/armonia',exist_ok=True)
open('/home/user/armonia/index.html','w').write(out);print(len(out))
