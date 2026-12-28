# Alternative mobile (Fabio, 2026-12-15 15:36: "renderlo assolutamente in linea con gli standard mobile web").
# 1 Attuale; 2-6 partono tutte dalla base standard (classe html.mos): zoom consentito, menu a tendina, aree di tocco >=44px,
# intestazione che resta visibile, rispetto di safe area e riduzione del movimento. Scelta salvata in sito-finale/mobile {scelta,nome}.
NAMES=['Attuale','Standard','Compatto','App con barra in basso','Arioso','Indice delle sezioni']
SEC=[('modello','Il modello'),('intelligence','Piattaforma'),('perche','Perché'),('adozione','Formazione'),('operativo','Team'),('clienti','Clienti')]
CSS=r'''
.mo-bt,.mo-sh,.mo-ab,.mo-ix{display:none}
@media(max-width:860px){
/* base standard */
html.mos{touch-action:manipulation!important;-webkit-text-size-adjust:100%}
html.mos body{-webkit-tap-highlight-color:transparent}
html.mos .mo-bt{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;border:1px solid rgba(238,242,234,.22);background:rgba(11,12,13,.35);color:#EEF2EA;cursor:pointer;flex:none;margin-left:8px;padding:0}
html.mos .mo-bt i,html.mos .mo-bt i::before,html.mos .mo-bt i::after{display:block;width:16px;height:1.6px;background:currentColor;border-radius:1px;position:relative;transition:transform .3s}
html.mos .mo-bt i::before,html.mos .mo-bt i::after{content:"";position:absolute;left:0}html.mos .mo-bt i::before{top:-5px}html.mos .mo-bt i::after{top:5px}
html.mos.mo-open .mo-bt i{background:transparent}html.mos.mo-open .mo-bt i::before{transform:translateY(5px) rotate(45deg)}html.mos.mo-open .mo-bt i::after{transform:translateY(-5px) rotate(-45deg)}
html.mos .nv nav .btn{min-height:44px;display:inline-flex;align-items:center}
html.mos .mo-top{position:fixed;left:0;right:0;top:0;z-index:90;padding:calc(10px + env(safe-area-inset-top)) 20px 10px;display:flex;align-items:center;justify-content:space-between;background:rgba(11,12,13,.78);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-bottom:1px solid rgba(238,242,234,.08);transform:translateY(-110%);transition:transform .35s cubic-bezier(.2,.7,.2,1)}
html.mos .mo-top.on,html.mos.mo-open .mo-top{transform:none}html.mos.mo-open .mo-top{z-index:97;background:#0B0C0D;display:flex!important}html.mos.mo-open .mo-top .btn{visibility:hidden}html.mos .mo-top svg{width:94px;height:13px;color:#EEF2EA;display:block}
html.mos .mo-top .r{display:flex;align-items:center}html.mos .mo-top .btn{min-height:44px;padding:0 18px!important;font-size:14px;display:inline-flex;align-items:center}
html.mos .mo-sh{display:flex;position:fixed;inset:0;z-index:95;flex-direction:column;justify-content:space-between;padding:calc(88px + env(safe-area-inset-top)) 24px calc(28px + env(safe-area-inset-bottom));background:#0B0C0D;opacity:0;visibility:hidden;transition:opacity .3s,visibility .3s}
html.mos.mo-open .mo-sh{opacity:1;visibility:visible}html.mos.mo-open{overflow:hidden}
html.mos .mo-sh nav{display:flex;flex-direction:column}
html.mos .mo-sh nav a{display:flex;align-items:center;justify-content:space-between;min-height:60px;font-size:30px;font-weight:600;letter-spacing:-.03em;color:#EEF2EA;text-decoration:none;border-bottom:1px solid rgba(238,242,234,.1);transform:translateY(14px);opacity:0;transition:transform .45s cubic-bezier(.2,.7,.2,1),opacity .45s}
html.mos .mo-sh nav a::after{content:"→";font-size:20px;color:#8EFF01}
html.mos.mo-open .mo-sh nav a{transform:none;opacity:1}html.mos.mo-open .mo-sh nav a:nth-child(2){transition-delay:.04s}html.mos.mo-open .mo-sh nav a:nth-child(3){transition-delay:.08s}html.mos.mo-open .mo-sh nav a:nth-child(4){transition-delay:.12s}html.mos.mo-open .mo-sh nav a:nth-child(5){transition-delay:.16s}html.mos.mo-open .mo-sh nav a:nth-child(6){transition-delay:.2s}
html.mos .mo-sh .btn{min-height:56px;justify-content:center;display:flex;align-items:center;font-size:16px}
html.mos .mo-sh .mo-x{display:flex;flex-direction:column;gap:16px}html.mos .mo-sh small{color:#93A396;font-size:13px;text-align:center}
html.mos .cd .rb,html.mos .ma .rb,html.mos [aria-label^="Dettagli"]{min-width:44px!important;min-height:44px!important;width:44px!important;height:44px!important}
html.mos .slot{scroll-margin-top:72px}
@media(prefers-reduced-motion:reduce){html.mos *{animation-duration:.01ms!important;transition-duration:.01ms!important}}
/* 3 compatto */
html.mo3 .sec{padding-top:56px!important;padding-bottom:56px!important}
html.mo3 .slot h2{font-size:34px!important}
html.mo3 .ma .cd,html.mo3 .cd{min-height:0!important}
html.mo3 .scr{max-height:340px;overflow:hidden}
html.mo3 .blk{margin-top:36px!important}
html.mo3 .txt.s{font-size:15px}
/* 4 app con barra in basso */
html.mo4 .mo-ab{display:flex;position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:89;gap:8px;padding:8px;border-radius:22px;background:rgba(11,12,13,.86);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);border:1px solid rgba(238,242,234,.12);box-shadow:0 18px 40px -16px rgba(0,0,0,.7);transform:translateY(140%);transition:transform .4s cubic-bezier(.2,.7,.2,1)}
html.mo4 .mo-ab.on{transform:none}html.mo4 .mo-ab .btn{flex:1;min-height:48px;display:flex;align-items:center;justify-content:center;font-size:15px}
html.mo4 .mo-ab .mo-bt{width:48px;height:48px;margin:0;border-radius:14px}
html.mo4 .mo-top{display:none}html.mo4 #mb{bottom:86px}
html.mo4 .foot,html.mo4 footer{padding-bottom:100px}
/* 5 arioso */
html.mo5 .sec{padding-top:96px!important;padding-bottom:96px!important}
html.mo5 .txt{font-size:17px!important;line-height:1.6!important}html.mo5 .txt.s{font-size:16px!important}
html.mo5 .w{padding-inline:24px}
html.mo5 .slot h2{font-size:40px!important;line-height:1.04!important}
/* 6 indice delle sezioni */
html.mo6 .mo-ix{display:flex;position:fixed;left:0;right:0;top:calc(64px + env(safe-area-inset-top));z-index:88;gap:6px;padding:8px 16px;overflow-x:auto;scrollbar-width:none;background:rgba(11,12,13,.78);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-bottom:1px solid rgba(238,242,234,.08);transform:translateY(-200%);transition:transform .35s cubic-bezier(.2,.7,.2,1)}
html.mo6 .mo-ix::-webkit-scrollbar{display:none}html.mo6 .mo-ix.on{transform:none}
html.mo6 .mo-ix a{flex:none;min-height:36px;padding:0 14px;display:inline-flex;align-items:center;border-radius:999px;font-size:14px;font-weight:500;color:#C8D2C9;text-decoration:none;border:1px solid rgba(238,242,234,.12)}
html.mo6 .mo-ix a.on{background:#EEF2EA;color:#0B0C0D;border-color:#EEF2EA}
html.mo6 .slot{scroll-margin-top:124px}
}
'''
JS=r'''(function(){var N=%s,SEC=%s,mq=matchMedia('(max-width:860px)'),H=document.documentElement,cur=1;
var LP=(document.querySelector('.nv .brand svg')||{}).outerHTML||'';
function el(h){var d=document.createElement('div');d.innerHTML=h;return d.firstElementChild}
function goSec(k){var s=document.querySelector('.slot[data-s="'+k+'"]');H.classList.remove('mo-open');if(s)s.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}
var links=SEC.map(function(x){return '<a href="#'+x[0]+'" data-go="'+x[0]+'">'+x[1]+'</a>'}).join('');
var top=el('<div class="mo-top"><a href="#" data-top="1" aria-label="Dmood, torna su">'+LP+'</a><div class="r"><a class="btn" href="#">Prenota</a><button type="button" class="mo-bt" aria-label="Apri il menu" aria-expanded="false"><i></i></button></div></div>');
var sh=el('<div class="mo-sh" role="dialog" aria-label="Menu"><nav>'+links+'</nav><div class="mo-x"><a class="btn" href="#">Prenota un assessment</a><small>Dmood S.r.l. · AI Business Engineering</small></div></div>');
var ab=el('<div class="mo-ab"><a class="btn" href="#">Prenota un assessment</a><button type="button" class="mo-bt" aria-label="Apri il menu" aria-expanded="false"><i></i></button></div>');
var ix=el('<nav class="mo-ix" aria-label="Sezioni">'+SEC.map(function(x){return '<a href="#'+x[0]+'" data-go="'+x[0]+'">'+x[1]+'</a>'}).join('')+'</nav>');
document.body.appendChild(top);document.body.appendChild(sh);document.body.appendChild(ab);document.body.appendChild(ix);
document.querySelectorAll('.nv .nvi').forEach(function(n){var b=el('<button type="button" class="mo-bt" aria-label="Apri il menu" aria-expanded="false"><i></i></button>');(n.querySelector('nav')||n).appendChild(b)});
document.addEventListener('click',function(e){var b=e.target.closest('.mo-bt');if(b){var o=!H.classList.contains('mo-open');H.classList.toggle('mo-open',o);document.querySelectorAll('.mo-bt').forEach(function(x){x.setAttribute('aria-expanded',o);x.setAttribute('aria-label',o?'Chiudi il menu':'Apri il menu')});return}
 var g=e.target.closest('[data-go]');if(g&&H.classList.contains('mos')){e.preventDefault();goSec(g.dataset.go);return}
 if(e.target.closest('[data-top]')){e.preventDefault();scrollTo({top:0,behavior:'smooth'})}});
addEventListener('keydown',function(e){if(e.key==='Escape')H.classList.remove('mo-open')});
var ly=0;function onS(){var y=scrollY,hero=innerHeight*.8,down=y>ly+4,up=y<ly-4;
 if(y<hero){top.classList.remove('on');ab.classList.remove('on');ix.classList.remove('on')}
 else{if(cur===4){ab.classList.add('on')}else{if(up)top.classList.add('on');if(down&&cur!==6)top.classList.remove('on');if(cur===6)top.classList.add('on')}ix.classList.toggle('on',cur===6)}
 if(Math.abs(y-ly)>4)ly=y;
 if(cur===6){var yy=innerHeight*.4,act=null;SEC.forEach(function(x){var s=document.querySelector('.slot[data-s="'+x[0]+'"]');if(s){var r=s.getBoundingClientRect();if(r.top<=yy&&r.bottom>=yy)act=x[0]}});ix.querySelectorAll('a').forEach(function(a){var on=a.dataset.go===act;if(on&&!a.classList.contains('on'))ix.scrollTo({left:a.offsetLeft-16,behavior:'smooth'});a.classList.toggle('on',on)})}}
addEventListener('scroll',onS,{passive:true});
var vp=document.querySelector('meta[name=viewport]'),VP0=vp?vp.content:'';
function set(n){cur=n=Math.max(1,Math.min(N.length,n));for(var k=2;k<=N.length;k++)H.classList.toggle('mo'+k,n===k);H.classList.toggle('mos',n>1);H.classList.remove('mo-open');
 if(vp)vp.content=n>1?'width=device-width,initial-scale=1,viewport-fit=cover':VP0;try{localStorage.setItem('sf-mobile',n)}catch(e){}onS()}
window.MOB={names:N,get:function(){return cur},set:set};
var s0=1;try{s0=+localStorage.getItem('sf-mobile')||1}catch(e){}set(s0);
})();
''' % (__import__('json').dumps(NAMES,ensure_ascii=False),__import__('json').dumps(SEC,ensure_ascii=False))
