# Barra piccola in basso (Fabio, 2026-12-15 11:21): sostituisce il pannello Impostazioni e il pulsante Premium.
# Mostra la sezione che si sta guardando e le sue versioni in una fila scorrevole; ‹ › per passare, «Scegli» salva in sito-finale/<sezione>.
CSS='''
.stf,.pvf,#pvq{display:none!important}
.mb{position:fixed;left:50%;bottom:12px;transform:translateX(-50%);z-index:96;width:min(760px,calc(100% - 16px));display:flex;align-items:center;gap:6px;padding:6px;border-radius:16px;background:rgba(11,12,13,.88);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.14);box-shadow:0 14px 36px -14px rgba(0,0,0,.7);font:600 13px/1 'Hanken Grotesk',system-ui,sans-serif;color:#EEF2EA}
.mb b{flex:none;padding:0 8px;max-width:150px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#8EFF01;font-weight:600}
.mb button{font:inherit;color:inherit;background:rgba(255,255,255,.07);border:0;border-radius:10px;height:34px;padding:0 11px;cursor:pointer;white-space:nowrap;flex:none}
.mb .mb-l{flex:1;min-width:0;display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;scroll-behavior:smooth;-webkit-mask-image:linear-gradient(90deg,transparent,#000 12px,#000 calc(100% - 12px),transparent);mask-image:linear-gradient(90deg,transparent,#000 12px,#000 calc(100% - 12px),transparent);padding:0 8px}
.mb .mb-l::-webkit-scrollbar{display:none}
.mb .mb-l button{background:transparent;color:rgba(238,242,234,.62);font-weight:500}
.mb .mb-l button i{font-style:normal;opacity:.55;margin-right:5px}
.mb .mb-l button.on{background:#EEF2EA;color:#0B0C0D;font-weight:600}
.mb .mb-l button.sv::after{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:#8EFF01;margin-left:6px;vertical-align:middle}
.mb .mb-ok.on{background:#8EFF01;color:#0B0C0D}
.mb[hidden],.mbt[hidden]{display:none}
.mb .mb-m{display:grid;place-items:center;width:34px;padding:0}.mb .mb-m.on,.mb .mb-t.on{background:#EEF2EA;color:#0B0C0D}
.mbt{position:fixed;left:50%;bottom:62px;transform:translateX(-50%);z-index:97;width:min(760px,calc(100% - 16px));max-height:min(60vh,520px);overflow:auto;padding:16px;border-radius:16px;background:rgba(11,12,13,.94);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.14);box-shadow:0 14px 36px -14px rgba(0,0,0,.7);font:500 13px/1.3 'Hanken Grotesk',system-ui,sans-serif;color:#EEF2EA}
.mbt-h{display:flex;flex-direction:column;gap:4px;margin-bottom:12px}.mbt-h span{font-weight:600;color:#8EFF01}.mbt-h small{font-size:12px;opacity:.6}
.mbt-b{display:flex;flex-direction:column;gap:10px}
.mbt-t{display:flex;flex-wrap:wrap;gap:6px;padding:12px;border-radius:12px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08)}
.mbt-t button{font:600 16px/1.2 'Hanken Grotesk',system-ui,sans-serif;letter-spacing:-.01em;padding:6px 10px;border-radius:9px;border:1px solid rgba(255,255,255,.18);background:#F1F1EF;color:#0B0C0D;cursor:pointer}
.mbt-t button.d{background:transparent;color:rgba(241,241,239,.45);border-style:dashed}
.mbt-e{opacity:.6;font-size:13px}
.mbt-f{display:flex;gap:6px;justify-content:flex-end;margin-top:12px}
.mbt-f button{font:600 13px/1 'Hanken Grotesk',system-ui,sans-serif;height:34px;padding:0 14px;border-radius:10px;border:0;cursor:pointer;background:rgba(255,255,255,.08);color:#EEF2EA}
.mbt-f .mbt-s{background:#8EFF01;color:#0B0C0D}
/* Fabio 2026-12-18: su desktop le versioni vanno a capo (prima quelle oltre la seconda finivano fuori vista); la barra si chiude e si riapre */
@media(min-width:701px){.mb{flex-wrap:wrap;align-items:flex-start;width:min(1180px,calc(100% - 24px))}.mb .mb-l{flex-wrap:wrap;overflow:hidden auto;max-height:118px;overscroll-behavior:contain;-webkit-mask-image:none;mask-image:none;padding:0 4px;row-gap:4px}.mb .mb-p,.mb .mb-n{display:none}}
.mb .mb-x{width:34px;padding:0;position:relative;background:transparent}.mb .mb-x::before,.mb .mb-x::after{content:"";position:absolute;left:50%;top:50%;width:12px;height:1.5px;margin:-.75px 0 0 -6px;background:currentColor;transform:rotate(45deg)}.mb .mb-x::after{transform:rotate(-45deg)}.mb .mb-x:hover{background:rgba(255,255,255,.07)}
.mb-re{position:fixed;right:12px;bottom:12px;z-index:96;display:none;font:600 13px/1 'Hanken Grotesk',system-ui,sans-serif;color:#EEF2EA;background:rgba(11,12,13,.88);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.14);border-radius:999px;height:40px;padding:0 16px;cursor:pointer;box-shadow:0 14px 36px -14px rgba(0,0,0,.7)}
html.mb-off .mb,html.mb-off .mbt{display:none!important}html.mb-off .mb-re{display:block}
@media(max-width:700px){.mbt{bottom:104px}.mbt-t button{font-size:14px;padding:5px 8px}}
@media(max-width:700px){.mb{bottom:8px;border-radius:14px;flex-wrap:wrap}.mb b{order:0;flex:1;max-width:none}.mb .mb-ok{order:1}.mb .mb-x{order:1}.mb .mb-p{order:2}.mb .mb-l{order:3;flex-basis:100%;order:2;flex-wrap:wrap;overflow:hidden auto;max-height:104px;-webkit-mask-image:none;mask-image:none;row-gap:2px;padding:0 2px;overscroll-behavior:contain}.mb .mb-l button{height:32px;padding:0 9px}.mb .mb-n{order:4}.mb .mb-p,.mb .mb-n{display:none}}
'''
HTML='<div class="mb" id="mb" hidden><b></b><button type="button" class="mb-p" aria-label="Versione precedente">‹</button><div class="mb-l"></div><button type="button" class="mb-n" aria-label="Versione successiva">›</button><button type="button" class="mb-m" aria-label="Versioni mobile" title="Versioni mobile"><svg width="12" height="18" viewBox="0 0 12 18" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="1" y="1" width="10" height="16" rx="2.5"/><path d="M4.5 14h3"/></svg></button><button type="button" class="mb-t" aria-label="Parole dei titoli" title="Parole dei titoli">Aa</button><button type="button" class="mb-ok">Scegli</button><button type="button" class="mb-x" aria-label="Chiudi la barra" title="Chiudi la barra"></button></div><button type="button" class="mb-re" aria-label="Mostra la barra delle versioni">Versioni</button><div class="mbt" id="mbt" hidden><div class="mbt-h"><span>Titoli della sezione</span><small>Tocca una parola per passarla da piena ad attenuata.</small></div><div class="mbt-b"></div><div class="mbt-f"><button type="button" class="mbt-s">Salva</button><button type="button" class="mbt-x">Chiudi</button></div></div>'
JS='''(function(){var bar=document.getElementById('mb');if(!bar)return;var lb=bar.querySelector('b'),ls=bar.querySelector('.mb-l'),ok=bar.querySelector('.mb-ok'),cur=null,last='';
function S(){return window.SF}
var AGS=0,agdb=(async function(){try{return typeof claude!=='undefined'&&await claude.use('db')}catch(e){return null}})();agdb.then(function(d){if(!d)return;d.doc('sito-finale/aigov').get().then(function(x){if(x&&x.exists){AGS=+x.data().scelta||0;if(AGS&&window.AGV&&AGS<=AGV.length&&window.agSet)agSet(AGS);render(true)}}).catch(function(){})});
var MOBM=false,MOS=0;agdb.then(function(d){if(!d)return;d.doc('sito-finale/mobile').get().then(function(x){if(x&&x.exists){MOS=+x.data().scelta||0;render(true)}}).catch(function(){})});
function agEl(){return [].find.call(document.querySelectorAll('.scr.agx'),function(e){return e.offsetParent})}
function pick(){var s=S();if(!s)return null;var y=innerHeight*.45,best=null;if(MOBM&&window.MOB)return '__mob';var g=agEl();if(g&&window.AGV){var gr=g.getBoundingClientRect();if(gr.top<=innerHeight*.62&&gr.bottom>=innerHeight*.38)return '__ag'}document.querySelectorAll('.slot[data-s]').forEach(function(e){var k=e.dataset.s;if(!s.META[k])return;var r=e.getBoundingClientRect();if(r.top<=y&&r.bottom>=y)best=k});return best}
function render(force){var s=S();if(!s)return;var k=pick();if(!k){bar.hidden=true;cur=null;return}bar.hidden=false;var mo=k==='__mob',ag=k==='__ag',m=mo?{n:'Versione mobile',a:MOB.names}:ag?{n:'AI Governance',a:AGV.map(function(x){return x.n})}:s.META[k],a=mo?MOB.get():ag?+(agEl().getAttribute('data-v')||1):s.shown(k),sv=mo?MOS:ag?AGS:+((s.state[k]||{}).scelta||0),key=k+'|'+a+'|'+sv;if(key===last&&!force)return;last=key;cur=k;
 lb.textContent=m.n;ls.innerHTML=m.a.map(function(x,i){return '<button type="button" data-v="'+(i+1)+'" class="'+(a===i+1?'on ':'')+(sv===i+1?'sv':'')+'"><i>'+(i+1)+'</i>'+x+'</button>'}).join('');
 ok.textContent=sv===a?'✓ Scelta':'Scegli';ok.classList.toggle('on',sv===a);var on=ls.querySelector('.on');if(on)ls.scrollLeft=on.offsetLeft-ls.clientWidth/2+on.offsetWidth/2}
function go(n){var s=S();if(!cur)return;if(cur==='__mob'){MOB.set(n);render(true);return}if(cur==='__ag'){n=Math.max(1,Math.min(AGV.length,n));agSet(n);render(true);return}var m=s.META[cur];n=Math.max(1,Math.min(m.a.length,n));var el=document.querySelector('.slot[data-s="'+cur+'"]'),t=el.getBoundingClientRect().top;s.show(cur,n);var d=el.getBoundingClientRect().top-t;if(d)scrollBy(0,d);render(true)}
ls.addEventListener('click',function(e){var b=e.target.closest('[data-v]');if(b)go(+b.dataset.v)});
function sh(){return cur==='__mob'?MOB.get():cur==='__ag'?+(agEl().getAttribute('data-v')||1):S().shown(cur)}bar.querySelector('.mb-p').onclick=function(){go(sh()-1)};bar.querySelector('.mb-n').onclick=function(){go(sh()+1)};
ok.onclick=function(){var s=S();if(!cur)return;if(cur==='__mob'){var a=MOB.get();MOS=MOS===a?0:a;render(true);agdb.then(function(d){if(d)d.doc('sito-finale/mobile').set({scelta:MOS,nome:MOS?MOB.names[MOS-1]:'',aggiornato:new Date().toISOString()}).catch(function(){})});return}if(cur==='__ag'){var a=sh();AGS=AGS===a?0:a;render(true);agdb.then(function(d){if(d)d.doc('sito-finale/aigov').set({scelta:AGS,nome:AGS?AGV[AGS-1].n:'',aggiornato:new Date().toISOString()}).catch(function(){})});return}var a=s.shown(cur),sv=+((s.state[cur]||{}).scelta||0);Promise.resolve(s.save(cur,{scelta:sv===a?0:a})).then(function(){render(true)})};
addEventListener('scroll',function(){render()},{passive:true});addEventListener('resize',function(){render(true)});
var tp=document.getElementById('mbt'),tb=bar.querySelector('.mb-t'),tbody=tp.querySelector('.mbt-b'),tsec=null;
function secAt(){var y=innerHeight*.45,best=null;document.querySelectorAll('main section,main header,body>header').forEach(function(e){if(!e.offsetParent&&getComputedStyle(e).position!=='fixed')return;var r=e.getBoundingClientRect();if(r.height&&r.top<=y&&r.bottom>=y)best=e});return best}
function trender(){if(tp.hidden||!window.TW)return;var sec=secAt();tsec=sec;var hs=sec?[].filter.call(sec.querySelectorAll('[data-tw]'),function(h){return h.offsetParent||h.getClientRects().length}):[];
 tbody.innerHTML=hs.length?hs.map(function(h){var k=h.dataset.tw,d=TW.dim(k);return '<div class="mbt-t" data-k="'+k.replace(/"/g,'&quot;')+'">'+TW.words(k).map(function(w,i){return '<button type="button" data-i="'+i+'" class="'+(d.indexOf(i)>=0?'d':'')+'">'+w+'</button>'}).join('')+'</div>'}).join(''):'<p class="mbt-e">In questa sezione non ci sono titoli da configurare.</p>'}
bar.querySelector('.mb-m').onclick=function(){MOBM=!MOBM;this.classList.toggle('on',MOBM);render(true)};
tb.onclick=function(){tp.hidden=!tp.hidden;tb.classList.toggle('on',!tp.hidden);trender()};
tp.querySelector('.mbt-x').onclick=function(){tp.hidden=true;tb.classList.remove('on')};
tbody.addEventListener('click',function(e){var b=e.target.closest('[data-i]');if(!b)return;var k=b.parentNode.dataset.k;TW.toggle(k,+b.dataset.i);b.classList.toggle('d');var sv=tp.querySelector('.mbt-s');sv.textContent='Salva'});
tp.querySelector('.mbt-s').onclick=function(){var b=this;b.textContent='Salvo…';Promise.resolve(TW.save()).then(function(r){b.textContent=r===false?'Salvato solo qui':'✓ Salvato'})};
var tlast=null;addEventListener('scroll',function(){if(tp.hidden)return;var s=secAt();if(s!==tlast){tlast=s;trender()}},{passive:true});
var tries=0;(function w(){if(S())render(true);else if(tries++<100)setTimeout(w,100)})();setInterval(function(){render()},1500);
})();

(function(){var H=document.documentElement;try{if(localStorage.getItem('mb-off')==='1')H.classList.add('mb-off')}catch(e){}
document.addEventListener('click',function(e){if(e.target.closest('.mb-x')){H.classList.add('mb-off');try{localStorage.setItem('mb-off','1')}catch(_){}}
 else if(e.target.closest('.mb-re')){H.classList.remove('mb-off');try{localStorage.removeItem('mb-off')}catch(_){}}})})();
'''
