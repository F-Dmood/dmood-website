# 20 hero alternative (Fabio, 2026-12-15 11:10: "l'hero non mi convince più"). Stesso testo, un solo pulsante lime,
# sempre scure, niente schermate di prodotto, foto o diagrammi a nodi. make(sec) riceve la <section class="hero"> attuale.
import re
def make(cur):
    H=cur[cur.index('<header'):cur.index('</header>')+9]
    i=cur.index('<div class="w g hero-in">')+len('<div class="w g hero-in">');inner=cur[i:cur.rindex('</div></section>')]
    T=inner[:inner.index('</h1>')+5];rest=inner[len(T):]
    L=rest[:rest.index('<div class="acts')];A=rest[len(L):]
    LT=re.sub('<[^>]+>','',L)
    BL='<div class="bl b1"></div><div class="bl b2"></div><div class="grain"></div>'
    GR='<div class="grain"></div>'
    def S(n,bg,inn=None,cls=''):
        return f'<section class="hero hv hv{n} {cls}">{H}{bg}<div class="w g hero-in">{inn if inn is not None else T+L+A}</div></section>'
    IT=[('01','Tecnologia','Una piattaforma AI proprietaria, integrata con i sistemi aziendali.'),('02','Adozione','Un percorso per sviluppare nuove competenze e integrare l\'AI nel lavoro delle persone.'),('03','Evoluzione','Un supporto continuativo per estendere l\'AI ai processi aziendali.')]
    idx='<ol class="hv-ix fi">'+''.join(f'<li><span>{a}</span><b>{b}</b><p>{c}</p></li>' for a,b,c in IT)+'</ol>'
    L3={'Tecnologia':['Una piattaforma AI','proprietaria, integrata con','i sistemi aziendali.'],'Adozione':['Un percorso per sviluppare','nuove competenze e integrare',"l'AI nel lavoro delle persone."],'Evoluzione':['Un supporto continuativo',"per estendere l'AI",'ai processi aziendali.']}
    bar='<div class="hv-bar fi">'+''.join(f'<div><span>{b}</span><p>'+''.join(f'<i class="hl">{x}</i>' for x in L3[b])+'</p></div>' for a,b,c in IT)+A.replace('acts c-r fi','acts')+'</div>'
    T19='<h1 class="c-12 hv-big"><span class="ln"><span style="--i:0">Guidiamo le organizzazioni verso il modello</span></span><span class="ln"><span style="--i:1"><em class="lime">AI First.</em></span></span></h1>'
    mods=' · '.join(['My Agent','AI Flow','AI Connect','AI Governance'])
    V=[
     ('Centrata',S(2,'<div class="hv-glow"></div>'+GR)),
     ('Titolo enorme in basso',S(3,BL,'<div class="hv-top">'+L+A+'</div>'+T)),
     ('Griglia tecnica',S(4,'<div class="hv-grid"></div>'+GR)),
     ('Aurora',S(5,'<div class="hv-au"><i></i><i></i><i></i></div>'+GR)),
     ('Onde di punti',S(6,'<canvas class="hv-cv" data-fx="dots"></canvas>')),
     ('Cerchi concentrici',S(7,'<div class="hv-rg">'+'<i></i>'*6+'</div>'+GR)),
     ('Orizzonte',S(8,'<div class="hv-hz"></div>'+GR)),
     ('Con indice',S(9,BL,T+idx+A)),
     ('Barra in basso',S(10,BL,T+bar)),
     ('Nastro dei moduli',S(11,BL,T+L+A+f'<div class="hv-mq" aria-hidden="true"><div><span>{mods} · {mods} · </span><span>{mods} · {mods} · </span></div></div>')),
     ('Luce sul cursore',S(12,'<div class="hv-sp"></div>'+GR)),
     ('Barre di dati',S(13,'<div class="hv-br">'+''.join(f'<i style="--h:{18+((k*37)%61)}%;--d:{(k*53)%40/10}s"></i>' for k in range(48))+'</div>'+GR)),
     ('Linee di flusso',S(14,'<div class="hv-fl">'+''.join(f'<i style="--d:{(k*7)%11/2}s;--t:{6+(k*3)%7}s"></i>' for k in range(12))+'</div>'+GR)),
     ('Sfera di punti',S(15,'<canvas class="hv-cv" data-fx="sphere"></canvas>'+GR)),
     ('Pannello',S(16,'<div class="hv-pn"></div>'+GR)),
     ('Svizzero',S(17,'<div class="hv-sw"><i></i><i></i><i></i></div>')),
     ('Verde verticale',S(18,GR)),
     ('AI First gigante',S(19,BL,T19+L+A)),
     ('Diagonale di luce',S(20,'<div class="hv-dg"></div>'+GR)),
     ('Mosaico',S(21,'<div class="hv-ms">'+'<i></i>'*96+'</div>'+GR)),     ('Stile developermood.com',S(22,'',
       '<p class="hv-ey c-12 fi"><i></i><span class="hv-ty" data-t="AI FIRST"></span><b class="hv-ca">|</b></p>'+T
       +A.replace('Prenota un assessment →','Prenota un assessment<i class="hv-ar" aria-hidden="true">↗</i>')
       +'<div class="hv-ft"><span>Dmood S.r.l. P.IVA 17789571001</span><span>AI Business Engineering</span></div>')),
    ]
    return V
CSS='''
/* 22 stile developermood.com (Fabio, 2026-12-15 15:10): nero pieno, etichetta con quadratino lime e testo digitato, seconda riga grigia, pulsante con freccia in cerchio, riga legale in basso, cursore puntino + cerchio */
.hv22,html body .hero.hv22,html.nr body .hero.hv22{background:#000!important;min-height:100svh!important;padding:0!important;display:flex!important;flex-direction:column;justify-content:center}
.hv22::before,.hv22::after{display:none!important}
.hv22 .nv nav{background:transparent!important;border:0!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
.hv22 .nv nav a:not(.btn){text-transform:uppercase;font-size:13px;letter-spacing:.03em;font-weight:500}
.hv22 .nv nav .btn{background:transparent!important;color:#EEF2EA!important;border:1px solid rgba(238,242,234,.22)!important}
.hv22 .hero-in{row-gap:0!important;align-content:center}
.hv22 .hv-ey{display:flex;align-items:center;gap:12px;margin:0 0 28px;font-size:15px;font-weight:500;letter-spacing:.02em;color:#EEF2EA}
.hv22 .hv-ey>i{width:10px;height:10px;background:#8EFF01;display:block}
.hv22 .hv-ca{font-weight:300;animation:hvca 1s steps(1) infinite;margin-left:-11px}@keyframes hvca{50%{opacity:0}}
.hv22 h1{font-weight:500!important;letter-spacing:-.035em!important}
html body .hero.hv22 h1 .ln:nth-child(2) .tww{color:#8E918C;opacity:1!important}
html body .hero.hv22 h1 .ln:nth-child(2) em.lime,html body .hero.hv22 h1 .ln:nth-child(2) em.lime .tww{color:#8EFF01}
html body .hv22 .acts{margin-top:44px;justify-content:flex-start!important;justify-self:start!important;grid-column:1/-1!important;text-align:left}
.hv22 .acts .btn{display:inline-flex;align-items:center;gap:16px;padding:8px 8px 8px 30px!important;height:auto!important;min-height:60px;font-weight:500}
.hv22 .hv-ar{font-style:normal;width:44px;height:44px;border-radius:50%;background:#0B0C0D;color:#8EFF01;display:grid;place-items:center;font-size:17px}
.hv22 .hv-ft{position:absolute;left:0;right:0;bottom:28px;width:min(var(--wmax,1280px),calc(100% - 2*var(--pad,40px)));margin:0 auto;display:flex;justify-content:space-between;font-size:13px;font-weight:500;letter-spacing:.04em;text-transform:uppercase;color:#EEF2EA}
.hv22 .hero-in{position:static}
.dmc{position:fixed;left:0;top:0;z-index:200;pointer-events:none;opacity:0;transition:opacity .3s}
.dmc.on{opacity:1}.dmc i{position:fixed;left:0;top:0;border-radius:50%;will-change:transform}
.dmc .d{width:8px;height:8px;margin:-4px 0 0 -4px;background:#EEF2EA}
.dmc .r{width:52px;height:52px;margin:-26px 0 0 -26px;border:1.5px solid rgba(238,242,234,.85);transition:width .25s,height .25s,margin .25s,background .25s,border-color .25s}
.dmc.h .r{width:72px;height:72px;margin:-36px 0 0 -36px;border-color:#8EFF01;background:rgba(142,255,1,.08)}
html.dmc-on,html.dmc-on *{cursor:none!important}
@media(max-width:860px){.hv22 .hv-ey{margin-bottom:22px;font-size:13px}.hv22 .acts{margin-top:32px}.hv22 .hv-ft{bottom:20px;font-size:10.5px;gap:12px}.hv22 .hv-ft span:last-child{text-align:right}}
/* 20 hero alternative */
.hv>*:not(.nv):not(.hero-in){z-index:0}
.hv2{align-items:center}.hv2 .hero-in{justify-items:center;text-align:center}.hv2 .hero-in>*{grid-column:1/-1!important;margin-inline:auto}.hv2 h1{max-width:13em;margin-inline:auto}.hv2 .acts{justify-content:center}
.hv-glow{position:absolute;left:50%;bottom:-40vh;width:120vw;height:80vh;transform:translateX(-50%);background:radial-gradient(closest-side,rgba(142,255,1,.28),rgba(44,74,46,.35) 45%,transparent 75%);filter:blur(30px);animation:hvb 10s ease-in-out infinite alternate}
@keyframes hvb{to{opacity:.7;transform:translateX(-50%) scale(1.08)}}
.hv3{align-items:stretch}.hv3 .hero-in{display:flex;flex-direction:column;justify-content:space-between;min-height:calc(100svh - 220px)}
.hv3 .hv-top{display:flex;justify-content:space-between;align-items:flex-start;gap:40px;flex-wrap:wrap}.hv3 .hv-top .lead{max-width:26em}
.hv3 h1{font-size:clamp(56px,9.6vw,176px)!important;max-width:none!important;letter-spacing:-.055em;line-height:.92}
.hv-grid{position:absolute;inset:-80px;background-image:linear-gradient(rgba(238,242,234,.11) 1px,transparent 1px),linear-gradient(90deg,rgba(238,242,234,.11) 1px,transparent 1px);background-size:80px 80px;-webkit-mask-image:radial-gradient(ellipse at 70% 80%,#000 10%,transparent 70%);mask-image:radial-gradient(ellipse at 70% 80%,#000 10%,transparent 70%);animation:hvg 24s linear infinite}
@keyframes hvg{to{transform:translate(80px,80px)}}
html body .hero.hv4{background:#0B0C0D!important}
.hv-au{position:absolute;inset:0;filter:blur(90px)}.hv-au i{position:absolute;border-radius:50%;mix-blend-mode:screen}
.hv-au i:nth-child(1){width:60vw;height:40vw;background:#1F5C2A;left:30%;bottom:-20%;animation:hva1 16s ease-in-out infinite alternate}
.hv-au i:nth-child(2){width:40vw;height:30vw;background:rgba(142,255,1,.35);right:-5%;bottom:5%;animation:hva2 13s ease-in-out infinite alternate}
.hv-au i:nth-child(3){width:50vw;height:30vw;background:#0F3B2A;left:-10%;top:10%;animation:hva1 19s ease-in-out infinite alternate-reverse}
@keyframes hva1{to{transform:translate(12vw,-6vw) scale(1.2)}}@keyframes hva2{to{transform:translate(-14vw,-10vw) scale(.85)}}
.hv-cv{position:absolute;inset:0;width:100%;height:100%}
html body .hero.hv6{background:#0A0F0B!important}
.hv-rg{position:absolute;right:-10vw;bottom:-30vw;width:80vw;height:80vw}
.hv-rg i{position:absolute;inset:0;border-radius:50%;border:1px solid rgba(142,255,1,.4);animation:hvr 9s linear infinite;opacity:0}
.hv-rg i:nth-child(2){animation-delay:1.5s}.hv-rg i:nth-child(3){animation-delay:3s}.hv-rg i:nth-child(4){animation-delay:4.5s}.hv-rg i:nth-child(5){animation-delay:6s}.hv-rg i:nth-child(6){animation-delay:7.5s}
@keyframes hvr{0%{transform:scale(.08);opacity:0}15%{opacity:1}100%{transform:scale(1);opacity:0}}
.hv-hz{position:absolute;left:50%;top:78%;width:190vw;height:190vw;transform:translateX(-50%);border-radius:50%;background:#070A08;box-shadow:0 -2px 0 rgba(142,255,1,.55),0 -30px 120px rgba(142,255,1,.18),0 -120px 260px rgba(44,110,50,.25)}
html body .hero.hv8{background:radial-gradient(ellipse at 50% 85%,#13301A,#0A0F0B 60%)!important}
.hv-ix{list-style:none;margin:0;padding:0;grid-column:1/-1;display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-top:1px solid rgba(238,242,234,.14)}
.hv-ix li{padding:22px 24px 0 0;display:grid;gap:6px}.hv-ix li+li{padding-left:24px;border-left:1px solid rgba(238,242,234,.14)}
.hv-ix span{font-size:12px;color:#8EFF01;font-weight:600}.hv-ix b{font-size:20px;font-weight:600;letter-spacing:-.02em}.hv-ix p{margin:0;color:var(--mute);font-size:15px;line-height:1.45}
.hv10{min-height:min(100svh,780px)!important;padding-top:150px!important}.hv10 .hero-in{row-gap:40px!important}
.hv-bar{grid-column:1/-1;display:grid;grid-template-columns:repeat(3,1fr) auto;align-items:center;gap:24px;padding-top:22px;border-top:1px solid rgba(238,242,234,.14)}
.hv-bar span{font-size:12px;color:#8EFF01;font-weight:600}.hv-bar p{margin:6px 0 0;color:var(--mute);font-size:15px;line-height:1.4}.hv-bar .hl{display:block;font-style:normal;white-space:nowrap}@media(max-width:1180px) and (min-width:861px){.hv-bar{grid-template-columns:repeat(3,1fr)}.hv-bar>.acts{grid-column:1/-1}}
.hv11 .hero-in{padding-bottom:110px}
.hv-mq{position:absolute;left:0;right:0;bottom:-6px;overflow:hidden;white-space:nowrap;pointer-events:none}
.hv-mq>div{display:inline-flex;animation:hvm 40s linear infinite}.hv-mq span{font-size:clamp(40px,5vw,84px);font-weight:600;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:1px rgba(238,242,234,.16);padding-right:.3em}
@keyframes hvm{to{transform:translateX(-50%)}}
.hv12{--mx:70%;--my:70%}.hv-sp{position:absolute;inset:0;background-image:radial-gradient(rgba(238,242,234,.5) 1px,transparent 1.4px);background-size:22px 22px;-webkit-mask-image:radial-gradient(320px circle at var(--mx) var(--my),#000,transparent 70%);mask-image:radial-gradient(320px circle at var(--mx) var(--my),#000,transparent 70%)}
.hv12::before{content:"";position:absolute;inset:0;background:radial-gradient(500px circle at var(--mx) var(--my),rgba(142,255,1,.10),transparent 70%);z-index:0}
html body .hero.hv12{background:#0B0E0C!important}
.hv-br{position:absolute;left:0;right:0;bottom:0;height:48%;display:flex;align-items:flex-end;gap:.6%;padding:0 2%;-webkit-mask-image:linear-gradient(90deg,transparent,#000 40%,#000);mask-image:linear-gradient(90deg,transparent,#000 40%,#000);opacity:.55}
.hv-br i{flex:1;height:var(--h);background:linear-gradient(180deg,rgba(142,255,1,.55),rgba(44,74,46,.15) 6%,rgba(44,74,46,.05));border-radius:3px 3px 0 0;transform-origin:bottom;animation:hvbr 3.6s ease-in-out var(--d) infinite alternate}
@keyframes hvbr{from{transform:scaleY(.55)}to{transform:scaleY(1.1)}}
.hv-fl{position:absolute;inset:18% 0 0 30%;display:flex;flex-direction:column;justify-content:space-around;-webkit-mask-image:linear-gradient(90deg,transparent,#000 30%);mask-image:linear-gradient(90deg,transparent,#000 30%)}
.hv-fl i{display:block;height:1px;background:rgba(238,242,234,.12);position:relative;overflow:hidden}
.hv-fl i::after{content:"";position:absolute;top:0;left:-20%;width:18%;height:1px;background:linear-gradient(90deg,transparent,#8EFF01);animation:hvf var(--t) linear var(--d) infinite}
@keyframes hvf{to{left:110%}}
html body .hero.hv15{background:#0A0F0B!important}.hv15 .hv-cv{left:auto;width:min(60vw,900px)}
html body .hero.hv16{background:#060807!important;padding:12px!important}
.hv-pn{position:absolute;inset:12px;border-radius:28px;background:radial-gradient(ellipse at 85% 100%,rgba(142,255,1,.22),transparent 45%),radial-gradient(ellipse at 70% 110%,#1E4A26,transparent 60%),#0E1A12;box-shadow:inset 0 0 0 1px rgba(238,242,234,.08)}
.hv16 .hero-in{padding:0 28px 40px}.hv16 .nv{padding-inline:28px}
html body .hero.hv17{background:#0B0C0D!important}.hv17 h1{font-size:clamp(44px,5.6vw,92px)!important}
.hv-sw{position:absolute;inset:0;display:grid;grid-template-columns:repeat(4,1fr);width:min(1360px,calc(100% - 80px));margin:auto}
.hv-sw i{border-left:1px solid rgba(238,242,234,.06)}.hv-sw i:last-child{border-right:1px solid rgba(238,242,234,.06)}
html body .hero.hv18{background:linear-gradient(180deg,#0B0C0D 0%,#0D1811 45%,#173A1E 100%)!important}
.hv-big .ln:first-child{font-size:.4em;white-space:nowrap;letter-spacing:-.02em;margin-bottom:.25em}.hv19 h1.hv-big{font-size:clamp(64px,13vw,240px)!important;max-width:none!important;line-height:.9;letter-spacing:-.06em}
.hv-dg{position:absolute;inset:-30%;background:linear-gradient(115deg,transparent 40%,rgba(142,255,1,.10) 48%,rgba(142,255,1,.22) 50%,rgba(142,255,1,.10) 52%,transparent 60%);filter:blur(30px);animation:hvd 12s ease-in-out infinite alternate}
@keyframes hvd{from{transform:translateX(-20%)}to{transform:translateX(25%)}}
html body .hero.hv20{background:#0A0D0B!important}
.hv-ms{position:absolute;right:4%;top:14%;width:min(46vw,660px);display:grid;grid-template-columns:repeat(12,1fr);gap:6px;opacity:.9;-webkit-mask-image:radial-gradient(circle at 70% 40%,#000 30%,transparent 75%);mask-image:radial-gradient(circle at 70% 40%,#000 30%,transparent 75%)}
.hv-ms i{aspect-ratio:1;border-radius:6px;background:rgba(238,242,234,.04);transition:background 1.6s}.hv-ms i.on{background:rgba(142,255,1,.45)}.hv-ms i.on2{background:rgba(142,255,1,.16)}
html body .hero.hv21{background:#0B0E0C!important}
html.nr .hv-glow,html.nr .hv-au i,html.nr .hv-hz,html.nr .hv-pn,html.nr .hv-dg{filter:grayscale(1) brightness(.9)}
html.nr body .hero.hv18{background:linear-gradient(180deg,#0B0C0D,#1A1B1D)!important}
@media(max-width:860px){.hv10{min-height:auto!important;padding-top:130px!important}.hv10 .hero-in{row-gap:28px!important}.hv3 h1{font-size:50px!important}.hv3 .hero-in{min-height:calc(100svh - 200px)}.hv3 .hv-top{flex-direction:column;gap:20px}.hv-ix,.hv-bar{grid-template-columns:1fr}.hv-ix li+li{padding-left:0;border-left:0;border-top:1px solid rgba(238,242,234,.14);padding-top:16px}.hv-ix li{padding:16px 0 0}.hv-bar{gap:14px}.hv-ms{width:80vw;right:-10vw;top:10%}.hv15 .hv-cv{width:100vw;opacity:.6}.hv16 .hero-in{padding:0 8px 28px}.hv16 .nv{padding-inline:8px}.hv-sw{grid-template-columns:repeat(2,1fr);width:calc(100% - 40px)}.hv-big .ln:first-child{font-size:.42em;white-space:normal}.hv19 h1.hv-big{font-size:clamp(56px,17vw,120px)!important}}
@media(prefers-reduced-motion:reduce){.hv *{animation:none!important}}
'''
JS='''(function(){var mo=!matchMedia('(prefers-reduced-motion: reduce)').matches;
function vis(e){return e.offsetParent!==null&&e.closest('.alt.on')}
document.querySelectorAll('.hv-cv').forEach(function(cv){var cx=cv.getContext('2d'),fx=cv.dataset.fx,t0=performance.now(),P=[];
 if(fx==='sphere'){var n=700;for(var i=0;i<n;i++){var y=1-2*(i+.5)/n,r=Math.sqrt(1-y*y),th=i*2.39996;P.push([Math.cos(th)*r,y,Math.sin(th)*r])}}
 function fit(){var d=Math.min(devicePixelRatio||1,2);cv.width=cv.clientWidth*d;cv.height=cv.clientHeight*d;cx.setTransform(d,0,0,d,0,0)}
 function fr(t){requestAnimationFrame(fr);if(!vis(cv))return;if(cv.width!==Math.round(cv.clientWidth*Math.min(devicePixelRatio||1,2)))fit();var w=cv.clientWidth,h=cv.clientHeight,s=(t-t0)/1000*(mo?1:0);cx.clearRect(0,0,w,h);
  if(fx==='dots'){var g=26;for(var x=g/2;x<w;x+=g)for(var y=g/2;y<h;y+=g){var v=Math.sin(x*.012+s*.9)+Math.sin(y*.018-s*.7)+Math.sin((x+y)*.006+s*.5);v=(v+3)/6;var k=Math.pow(v,2)*Math.min(1,(x/w)*1.6)*Math.min(1,(y/h)*1.4);cx.fillStyle=k>.32?'rgba(142,255,1,'+(k*.9).toFixed(3)+')':'rgba(238,242,234,'+(.09+k*.35).toFixed(3)+')';cx.beginPath();cx.arc(x,y,1+k*1.8,0,6.283);cx.fill()}}
  else{var R=Math.min(w*.42,h*.42),ox=w*.55,oy=h*.5,a=s*.18,ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(.35),sb=Math.sin(.35);P.forEach(function(p,i){var x=p[0]*ca+p[2]*sa,z=-p[0]*sa+p[2]*ca,y=p[1]*cb-z*sb;z=p[1]*sb+z*cb;var d=(z+1)/2;var lit=(i*7919%97)<9&&Math.sin(s*1.3+i)>.2;cx.fillStyle=lit?'rgba(142,255,1,'+(.35+d*.6).toFixed(3)+')':'rgba(238,242,234,'+(.06+d*.4).toFixed(3)+')';cx.beginPath();cx.arc(ox+x*R,oy+y*R,.6+d*1.6,0,6.283);cx.fill()})}}
 fit();requestAnimationFrame(fr)});
document.querySelectorAll('.hv12').forEach(function(h){h.addEventListener('pointermove',function(e){var r=h.getBoundingClientRect();h.style.setProperty('--mx',(e.clientX-r.left)+'px');h.style.setProperty('--my',(e.clientY-r.top)+'px')})});
document.querySelectorAll('.hv-ms').forEach(function(m){var c=m.children;setInterval(function(){if(!vis(m))return;for(var k=0;k<5;k++){var e=c[Math.random()*c.length|0];e.className=Math.random()<.35?'on':(Math.random()<.6?'on2':'')}},mo?420:99999)});
})();

(function(){var mo=!matchMedia('(prefers-reduced-motion: reduce)').matches;
function act(){var l=document.querySelectorAll('.hv22');for(var i=0;i<l.length;i++)if(l[i].offsetParent)return l[i];return null}
/* testo digitato */
function type(){var h=act();if(!h)return;var e=h.querySelector('.hv-ty');if(!e||e._on)return;e._on=1;var t=e.dataset.t,k=0;e.textContent='';if(!mo){e.textContent=t;return}
 (function n(){e.textContent=t.slice(0,++k);if(k<t.length)setTimeout(n,90)})()}
/* cursore puntino + cerchio, solo con mouse */
if(matchMedia('(hover: hover) and (pointer: fine)').matches){var c=document.createElement('div');c.className='dmc';c.innerHTML='<i class="r"></i><i class="d"></i>';document.body.appendChild(c);
 var d=c.querySelector('.d'),r=c.querySelector('.r'),x=-100,y=-100,rx=-100,ry=-100;
 addEventListener('mousemove',function(e){x=e.clientX;y=e.clientY;c.classList.toggle('h',!!(e.target.closest&&e.target.closest('a,button')))},{passive:true});
 (function f(){var on=!!act();c.classList.toggle('on',on);document.documentElement.classList.toggle('dmc-on',on);
  rx+=(x-rx)*(mo?.16:1);ry+=(y-ry)*(mo?.16:1);d.style.transform='translate('+x+'px,'+y+'px)';r.style.transform='translate('+rx+'px,'+ry+'px)';requestAnimationFrame(f)})()}
setInterval(type,400)})();
'''
