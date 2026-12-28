# Media query switcher (skill di Fabio, 2026-12-21): linguetta sul bordo destro -> Questo schermo / iPhone / iPhone Duo / Tablet / Desktop,
# con orientamento; la pagina gira in un iframe di sé stessa (?sfdev=1) con le misure del dispositivo, così le media query reagiscono davvero.
HTML='''<button type="button" class="mqs-tab" aria-label="Scegli il dispositivo" title="Dispositivo"><svg viewBox="0 0 16 16" aria-hidden="true"><rect x="4.5" y="1.5" width="7" height="13" rx="1.8" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M7 12.2h2" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg></button>
<div class="mqs-menu" hidden><p>Dispositivo</p>
<button type="button" data-m="screen">Questo schermo</button>
<button type="button" data-m="iphone">iPhone <small>390 × 844</small></button>
<button type="button" data-m="duo">iPhone Duo aperto <small>720 × 820</small></button>
<button type="button" data-m="tablet">Tablet <small>820 × 1180</small></button>
<button type="button" data-m="desktop">Desktop <small>1440 × 900</small></button></div>'''
CSS=r'''
.mqs-tab{position:fixed;right:0;top:50%;transform:translateY(-50%);z-index:10001;width:30px;height:44px;display:grid;place-items:center;border:1px solid rgba(255,255,255,.14);border-right:0;border-radius:12px 0 0 12px;background:rgba(11,12,13,.86);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);color:#EEF2EA;cursor:pointer;padding:0;opacity:.75;transition:opacity .2s,width .2s}
.mqs-tab:hover,.mqs-tab.on{opacity:1;width:36px}.mqs-tab svg{width:16px;height:16px}
.mqs-menu{position:fixed;right:44px;top:50%;transform:translateY(-50%);z-index:10001;min-width:230px;padding:8px;border-radius:14px;background:rgba(11,12,13,.94);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.14);box-shadow:0 18px 40px -16px rgba(0,0,0,.7);font:500 13px/1.2 'Hanken Grotesk',system-ui,sans-serif;color:#EEF2EA}
.mqs-menu[hidden]{display:none}
.mqs-menu p{margin:4px 8px 8px;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:#8A8C88}
.mqs-menu button{display:flex;justify-content:space-between;gap:16px;width:100%;font:inherit;color:inherit;text-align:left;background:transparent;border:0;border-radius:9px;padding:10px;cursor:pointer;min-height:40px;align-items:center}
.mqs-menu button small{color:#8A8C88;font-size:12px}.mqs-menu button:hover{background:rgba(255,255,255,.07)}
.mqs-menu button.on{background:#EEF2EA;color:#0B0C0D}.mqs-menu button.on small{color:#5E605D}
html.mqs-on,html.mqs-on body{overflow:hidden!important}
html.mqs-on body>*:not(.mqs-st):not(.mqs-tab):not(.mqs-menu){visibility:hidden!important}
.mqs-st{position:fixed;inset:0;z-index:10000;background:#1A1B1D;display:flex;flex-direction:column;align-items:center;font:500 13px/1 'Hanken Grotesk',system-ui,sans-serif;color:#EEF2EA}
.mqs-bar{display:flex;align-items:center;gap:12px;height:52px;flex:none}
.mqs-bar b{font-weight:600}.mqs-bar span{color:#8A8C88}
.mqs-or{display:flex;gap:4px;margin-left:8px}.mqs-or button{font:inherit;font-size:12px;color:#C9CCC6;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);border-radius:8px;height:30px;padding:0 10px;cursor:pointer}
.mqs-or button.on{background:#EEF2EA;color:#0B0C0D;border-color:#EEF2EA}
.mqs-area{flex:1;width:100%;position:relative}
.mqs-dev{position:absolute;left:50%;top:50%;transform-origin:center center;background:#000;border-radius:44px;padding:12px;box-shadow:0 0 0 1px rgba(255,255,255,.14),0 40px 100px -30px rgba(0,0,0,.8)}
.mqs-dev.desktop{border-radius:14px;padding:0;overflow:hidden;box-shadow:0 0 0 1px rgba(255,255,255,.16),0 40px 100px -30px rgba(0,0,0,.8)}
.mqs-dev.desktop::before{content:"";display:block;height:28px;background:#2A2B2E;border-bottom:1px solid rgba(255,255,255,.08)}
.mqs-dev.tablet{border-radius:30px;padding:16px}
.mqs-dev iframe{display:block;border:0;background:#0B0C0D;border-radius:32px}
.mqs-dev.tablet iframe{border-radius:16px}.mqs-dev.desktop iframe{border-radius:0}
.mqs-hinge{position:absolute;pointer-events:none;background:linear-gradient(90deg,transparent,rgba(255,255,255,.08),rgba(0,0,0,.25),rgba(255,255,255,.08),transparent)}
'''
JS=r'''(function(){
var Q=new URLSearchParams(location.search);if(Q.get('sfdev')){var t=document.querySelector('.mqs-tab'),m=document.querySelector('.mqs-menu');t&&t.remove();m&&m.remove();return}
var D={iphone:{n:'iPhone',o:{v:[390,844,'Verticale'],h:[844,390,'Orizzontale']}},duo:{n:'iPhone Duo',o:{v:[720,820,'Aperto verticale'],h:[820,720,'Aperto orizzontale'],c:[360,820,'Chiuso']}},
 tablet:{n:'Tablet',o:{v:[820,1180,'Verticale'],h:[1180,820,'Orizzontale']}},desktop:{n:'Desktop',o:{d:[1440,900,'']}}};
var S={m:'screen',o:{}};try{S=Object.assign(S,JSON.parse(localStorage.getItem('mqs')||'{}'))}catch(e){}
var H=document.documentElement,tab=document.querySelector('.mqs-tab'),menu=document.querySelector('.mqs-menu'),st=null,fr=null;
function save(){try{localStorage.setItem('mqs',JSON.stringify(S))}catch(e){}}
function src(){var u=location.href.split('#')[0];return u+(u.indexOf('?')<0?'?':'&')+'sfdev=1'}
function ori(m){var o=S.o[m];return D[m].o[o]?o:Object.keys(D[m].o)[0]}
function fit(){if(!st)return;var m=S.m,d=D[m].o[ori(m)],dev=st.querySelector('.mqs-dev'),a=st.querySelector('.mqs-area');
 var pad=m==='desktop'?0:(m==='tablet'?32:24),ex=m==='desktop'?28:0,W=d[0]+pad,Hh=d[1]+pad+ex;
 var sc=Math.min(1,(a.clientWidth-32)/W,(a.clientHeight-24)/Hh);
 dev.style.transform='translate(-50%,-50%) scale('+sc+')';st.querySelector('.mqs-sc').textContent=d[0]+' × '+d[1]+' · '+Math.round(sc*100)+'%'}
function build(){var m=S.m;if(m==='screen'){if(st){st.remove();st=null;fr=null}H.classList.remove('mqs-on');return}
 var o=ori(m),d=D[m].o[o];H.classList.add('mqs-on');
 if(!st){st=document.createElement('div');st.className='mqs-st';document.body.appendChild(st)}
 var ors=Object.keys(D[m].o).filter(function(k){return D[m].o[k][2]}).map(function(k){return '<button type="button" data-o="'+k+'" class="'+(k===o?'on':'')+'">'+D[m].o[k][2]+'</button>'}).join('');
 st.innerHTML='<div class="mqs-bar"><b>'+D[m].n+'</b><span class="mqs-sc"></span>'+(ors?'<div class="mqs-or">'+ors+'</div>':'')+'</div><div class="mqs-area"><div class="mqs-dev '+m+'"></div></div>';
 var dev=st.querySelector('.mqs-dev');if(!fr){fr=document.createElement('iframe');fr.title='Anteprima del sito';fr.src=src()}
 fr.style.width=d[0]+'px';fr.style.height=d[1]+'px';dev.appendChild(fr);
 if(m==='duo'&&o!=='c'){var hg=document.createElement('i');hg.className='mqs-hinge';if(o==='v'){hg.style.cssText='left:calc(50% - 6px);top:12px;bottom:12px;width:12px'}else{hg.style.cssText='top:calc(50% - 6px);left:12px;right:12px;height:12px;background:linear-gradient(180deg,transparent,rgba(255,255,255,.08),rgba(0,0,0,.25),rgba(255,255,255,.08),transparent)'}dev.appendChild(hg)}
 st.querySelectorAll('[data-o]').forEach(function(b){b.onclick=function(){S.o[m]=b.dataset.o;save();build()}});
 requestAnimationFrame(fit)}
function mark(){menu.querySelectorAll('[data-m]').forEach(function(b){b.classList.toggle('on',b.dataset.m===S.m)})}
tab.onclick=function(e){e.stopPropagation();menu.hidden=!menu.hidden;tab.classList.toggle('on',!menu.hidden);mark()};
menu.addEventListener('click',function(e){var b=e.target.closest('[data-m]');if(!b)return;if(S.m!==b.dataset.m){S.m=b.dataset.m;save();if(st){st.remove();st=null;fr=null}build()}menu.hidden=true;tab.classList.remove('on')});
document.addEventListener('click',function(e){if(!menu.hidden&&!e.target.closest('.mqs-menu')){menu.hidden=true;tab.classList.remove('on')}});
addEventListener('resize',fit);build();
})();
'''
