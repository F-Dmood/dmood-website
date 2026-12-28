import re,json,os
exec(open('/tmp/mkp10.py').read())
def shot(src,alt,cls=''):
    return f'<figure class="shot {cls} rv"><img src="img/{src}.webp" alt="{alt}" decoding="async"></figure>'
HERO_P=hero("Guidiamo le organizzazioni",f"verso il modello {AF}","Formazione, metodo e tecnologia per portare l'AI nel lavoro delle persone e nei processi dell'azienda.")
HERO_P=HERO_P.replace('</section>',f'<div class="w hshot"><div class="tilt" id="tilt"><div class="glow"></div><figure class="shot"><img src="img/chat.webp" alt="Dmood Intelligence: una richiesta diventa un processo in tre passi"></figure></div></div></section>',1)
ST=f'''<section class="sec paper pst1"><div class="w"><p class="lab rv">Il modello AI First</p><h2 class="big rv">L'AI in ogni processo.<br><em>Anche nei più critici.</em></h2>
<p class="txt lead2 rv">Un'azienda AI First usa l'intelligenza artificiale in tutte le attività, perché la gestisce in modo affidabile, sicuro e indipendente dai provider.</p>
<div class="g two2"><div class="c-6 lv lt rv">{ico("mi")}<p class="lab">Nella singola attività</p><h3>Ogni persona lavora meglio.</h3><p class="txt s">Attività più rapide, risultati più precisi, decisioni più informate.</p></div>
<div class="c-6 c-6b lv dk rv">{ico("ma")}<p class="lab">Tra le funzioni</p><h3>I processi diventano <em>uno</em>.</h3><p class="txt s">Report, aggiornamenti e passaggi di consegne si automatizzano: le funzioni lavorano collegate.</p></div></div></div></section>'''
NUMP='<section class="sec s-dp pnum"><div class="w g">'+''.join(f'<div class="c-6{" c-6b" if j else ""} nb rv"><p class="num">{a}</p><p class="txt">{b}</p><p class="src">Fonte: {s}</p></div>' for j,(a,b,s) in enumerate(NUMS))+'</div></section>'
PROVP=f'''<section class="sec s-night pprov"><div class="w"><p class="lab rv">Perché un'infrastruttura</p><h2 class="big rv">Perché non usare<br><em>direttamente</em> i provider?</h2>
<div class="g pqa"><p class="txt lead2 c-6 rv">I provider offrono i modelli. Un'azienda ha bisogno di un sistema che li governi.</p><div class="c-6 rv">{LOGOS}</div></div>
<div class="g three">'''+''.join(f'<div class="c-4 rv">{ico(RK[i])}<p class="lab">{a}</p><h3>{b}</h3><p class="txt s">{d}</p></div>' for i,(a,b,d) in enumerate(R1))+'</div></div></section>'
COMP=[("mi","My Agent","Un assistente per ogni persona.","Conosce il ruolo, i documenti e le regole di chi lo usa, e ogni giorno riassume ciò che conta.","sintesi","Sintesi delle ultime 24 ore preparata da My Agent"),
      ("mod","AI Modules","Strumenti dedicati a ogni funzione.","Moduli verticali per le attività di ciascun reparto: posta, documenti, report, scadenze, conoscenza.","home","I moduli di Dmood Intelligence richiamati dalla chat"),
      ("fl","AI Flows","Il lavoro ripetitivo va avanti da solo.","Report e aggiornamenti si preparano in automatico, con la supervisione delle persone.","report","Un report di cassa generato in automatico"),
      ("con","AI Connect","Le funzioni lavorano come un'unica organizzazione.","Il sistema mappa la conoscenza dell'azienda e collega dipartimenti e persone.","mappa","La mappa della conoscenza aziendale")]
INTP=f'''<section class="sec s-lp pint"><div class="w"><p class="lab rv">Dmood Intelligence</p><h2 class="big rv">L'infrastruttura per<br>diventare <em>AI First</em>.</h2>
<p class="txt lead2 rv">Quattro componenti, dal lavoro della singola persona ai processi tra le funzioni.</p>'''+''.join(
 f'<div class="g comp{" rev" if i%2 else ""}"><div class="c-4 ctext rv">{ico(k)}<p class="lab">{n}</p><h3>{t}</h3><p class="txt s">{d}</p></div><div class="c-8 cimg">{shot(img,alt)}</div></div>' for i,(k,n,t,d,img,alt) in enumerate(COMP))+'</div></section>'
PLATP=f'''<section class="sec s-night pplat"><div class="w"><p class="lab rv">La piattaforma</p><h2 class="big rv">Si integra nei sistemi<br><em>già in uso</em>.</h2>
<p class="txt lead2 rv">Gestionali, CRM e archivi restano al loro posto: la piattaforma lavora sopra di loro.</p>
{shot("sistemi","I sistemi aziendali collegati a Dmood Intelligence","wide")}
<div class="g gov rv"><div class="c-6">{ico("gov")}<p class="lab">AI governance</p><h3>Adozione e uso dell'AI, sempre visibili.</h3></div><p class="txt s c-6">La governance mappa come l'organizzazione usa l'AI, anche tra provider diversi, e tiene regole e costi in un unico punto.</p></div>
<a class="btn rv" href="#">Prenota l'assessment →</a></div></section>'''
PAGE=HERO_P+ST+NUMP+PROVP+INTP+PLATP
CSSP=r"""
:root{--sec:clamp(112px,13vw,210px);--t-big:clamp(44px,6.6vw,104px)}
.hero h1{font-size:clamp(48px,6.8vw,108px);grid-column:1/-1}
.hero{min-height:auto;padding-bottom:0;display:block;padding-top:clamp(150px,18vw,240px)}
.hero .hero-in{position:relative;z-index:2}
.hshot{position:relative;z-index:2;margin-top:clamp(64px,8vw,120px);perspective:1800px}
.tilt{position:relative;transform-origin:50% 0;transform:rotateX(calc(var(--p,1)*22deg)) scale(calc(1 - var(--p,1)*.06));transition:transform .2s linear;will-change:transform}
.glow{position:absolute;inset:8% 10% auto;height:70%;background:radial-gradient(closest-side,rgba(142,255,1,.22),rgba(31,111,104,.18) 55%,transparent);filter:blur(60px);z-index:-1}
.shot{margin:0;border-radius:clamp(12px,1.6vw,22px);overflow:hidden;background:#121314;border:1px solid rgba(255,255,255,.1);box-shadow:0 50px 120px -30px rgba(0,0,0,.55),0 20px 40px -20px rgba(0,0,0,.35)}
.shot img{display:block;width:100%;height:auto}
.hero .shot{border-bottom-left-radius:0;border-bottom-right-radius:0;border-bottom:0}
.big{font-size:var(--t-big);line-height:.98;letter-spacing:-.055em;margin:0;max-width:12em}
.lead2{font-size:clamp(19px,1.7vw,25px);line-height:1.45;max-width:30em;margin-top:clamp(28px,3vw,44px)}
.two2{margin-top:clamp(72px,8vw,128px);row-gap:var(--gut)}
.two2 .lv{min-height:clamp(260px,24vw,340px);display:flex;flex-direction:column}.two2 .lv .ic{margin-bottom:auto}.two2 .lv h3{font-size:var(--t-3x);margin:28px 0 12px}
.pnum .num{font-size:clamp(84px,12vw,190px);line-height:.9;letter-spacing:-.06em;margin:0 0 24px;font-weight:600}
.pnum .txt{font-size:clamp(19px,1.6vw,24px);max-width:22em}.pnum .src{margin-top:16px;font-size:13px;opacity:.5}.pnum{padding:calc(var(--sec)*.8) 0}.pnum .g{row-gap:64px}
.pqa{align-items:end;row-gap:28px}.pqa .pl{justify-content:flex-end;margin:0}
.three{margin-top:clamp(72px,8vw,120px);row-gap:48px}.three>div{border-top:1px solid var(--line);padding-top:32px}.three h3{font-size:var(--t-3);margin:0 0 12px}
.comp{margin-top:clamp(96px,11vw,180px);align-items:center;row-gap:40px}
.comp .ctext{grid-column:1/span 4}.comp .cimg{grid-column:6/span 7}
.comp.rev .ctext{grid-column:9/span 4;grid-row:1}.comp.rev .cimg{grid-column:1/span 7;grid-row:1}
.ctext h3{font-size:var(--t-3x);line-height:1.05;letter-spacing:-.04em;margin:0 0 18px}
.ctext .ic{margin-bottom:28px}
.s-lp .shot{box-shadow:0 50px 100px -40px rgba(14,26,18,.45),0 18px 40px -24px rgba(14,26,18,.3)}
.shot.rv{opacity:0;transform:translateY(60px) scale(.97);transition:opacity var(--dur) var(--ease),transform var(--dur) var(--ease)}.shot.rv.in{opacity:1;transform:none}
.pplat .shot.wide{margin-top:clamp(64px,7vw,110px)}
.gov{margin-top:clamp(72px,8vw,120px);padding-top:40px;border-top:1px solid var(--line);row-gap:24px;align-items:end}.gov h3{font-size:var(--t-3x);line-height:1.05;letter-spacing:-.04em;margin:0}
.pplat .btn{margin-top:clamp(64px,7vw,110px)}
.pplat{border-radius:0 0 36px 36px;position:relative;z-index:1}
.grain{opacity:.08!important}
@media(max-width:860px){
 .comp .ctext,.comp .cimg,.comp.rev .ctext,.comp.rev .cimg{grid-column:1/-1;grid-row:auto}
 .comp .cimg{order:2}.pqa .pl{justify-content:flex-start}
 .tilt{transform:rotateX(calc(var(--p,1)*14deg))}
 .two2 .lv{min-height:0}.two2 .lv .ic{margin-bottom:24px}
 .pnum .g{row-gap:48px}
}
"""
TILTJS=r"""
(()=>{const t=document.getElementById('tilt');if(!t)return;const f=()=>{const r=t.getBoundingClientRect(),vh=innerHeight;const p=Math.min(1,Math.max(0,(r.top-vh*.15)/(vh*.6)));t.style.setProperty('--p',p.toFixed(3))};addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f();})();"""
a=pg.index('<div id="infra">');b=pg.index('</main>')
pg=pg[:a]+f'<div id="infra"><div class="vr on" data-v="1">{PAGE}</div></div>'+pg[b:]
pg=pg.replace(json.dumps(META3,ensure_ascii=False),json.dumps([["Prova premium","Schermate vere di Dmood Intelligence, titoli più grandi, un solo messaggio per sezione, movimento lento."]],ensure_ascii=False)).replace("pagina-v1/","premium-v1/")
pg=pg.replace("</style>",CSSP+"</style>",1)
pg=pg.replace("</script>",TILTJS+"</script>",1) if False else pg
i=pg.rindex('</script>');pg=pg[:i]+TILTJS+pg[i:]
pg=re.sub(r'<title>[^<]*</title>','<title>Dmood · prova premium</title>',pg)
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Prova premium della Home Dmood: schermate vere di Dmood Intelligence come immagini di prodotto, tipografia ampia, un messaggio per sezione.">',pg)
open('/home/user/prem/index.html','w').write(pg);print(len(pg),pg.count('img/'))
