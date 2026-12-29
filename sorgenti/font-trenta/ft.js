(function(){var T=window.FT,F=document.getElementById('mqs-f'),N=document.getElementById('nv'),L=document.getElementById('fl'),K='ft30-dmood',i=+(localStorage.getItem(K)||0);if(!(i>=0&&i<T.length))i=0;
N.innerHTML='<button type="button" class="ar" data-a="-1" aria-label="Precedente">‹</button><button type="button" class="nm"></button><button type="button" class="ar" data-a="1" aria-label="Successivo">›</button><i class="sp"></i><button type="button" class="vt" data-v="like" aria-label="Mi piace">👍</button><button type="button" class="vt" data-v="no" aria-label="Non mi piace">👎</button>';
var V={},db=null;
T.forEach(function(t,k){var b=document.createElement('button');b.type='button';b.dataset.k=k;b.innerHTML='<b>'+(k?k:'0')+'</b>'+t.n+'<small>'+t.g+'</small>';b.appendChild(document.createElement('em'));L.appendChild(b)});
var P='html:root:root:root:root body:not(#_a):not(#_b):not(#_c):not(#_d) ';function css(t){var h=t.h+',system-ui,sans-serif',b=t.b+',system-ui,sans-serif',v=t.hv?'font-variation-settings:'+t.hv+'!important;':'';
var H=':is(h1,h2,h3,h4,.hx-t>b,.hx-t b,b.mn-k,.fc-c h3,.cm-t,em)',HS=':is(h1,h2,h3,h4)';
return P+'*,html body{font-family:'+b+'!important}'+P+H+','+P+HS+' *{font-family:'+h+'!important;letter-spacing:'+t.hl+'!important;'+v+'}'+P+':is(h1,h2,h3,h4,.hx-t>b,.hx-t b),'+P+HS+' *{font-weight:'+t.hw+'!important}'+P+'em{font-style:normal!important}'}
function apply(){var d;try{d=F.contentDocument}catch(e){return}if(!d||!d.head)return;var t=T[i];
var l=d.getElementById('ft-l');if(!l){l=d.createElement('link');l.id='ft-l';l.rel='stylesheet';d.head.appendChild(l)}l.href=t.q?'https://fonts.googleapis.com/css2?family='+t.q+'&display=swap':'';
var s=d.getElementById('ft-s');if(!s){s=d.createElement('style');s.id='ft-s';d.head.appendChild(s)}s.textContent=i?css(t):'';
N.querySelector('.nm').innerHTML=(i?i+'/'+(T.length-1)+' · ':'')+t.n+'<small>'+t.g+'</small>';[].forEach.call(L.children,function(b){var k=+b.dataset.k;b.classList.toggle('on',k==i);b.querySelector('em').textContent=V['f'+k]?(V['f'+k].v=='like'?'👍':'👎'):''});var c=V['f'+i];[].forEach.call(N.querySelectorAll('.vt'),function(b){b.classList.toggle('on',!!c&&c.v==b.dataset.v);b.disabled=!db})}
function go(k){i=(k+T.length)%T.length;localStorage.setItem(K,i);apply()}
N.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;if(b.dataset.v){vote(b.dataset.v);return}if(b.dataset.a)go(i+ +b.dataset.a);else L.classList.toggle('on')});
L.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;go(+b.dataset.k);L.classList.remove('on')});
addEventListener('keydown',function(e){if(e.key=='ArrowRight')go(i+1);if(e.key=='ArrowLeft')go(i-1)});
var busy=false;function vote(v){if(!db||busy)return;var id='f'+i,c=V[id],nx={v:(c&&c.v==v)?'':v,font:T[i].n};busy=true;db.doc('font-trenta/'+id).set(nx).then(function(){V[id]=nx;if(!nx.v)delete V[id];apply()}).catch(function(){}).then(function(){busy=false})}
F.addEventListener('load',apply);apply();
(async function(){try{if(typeof claude==='undefined')return;db=await claude.use('db');if(!db)return;var s=await db.collection('font-trenta').get();s.docs.forEach(function(d){var x=d.data();if(x&&x.v)V[d.id]=x})}catch(e){}apply()})()})();
