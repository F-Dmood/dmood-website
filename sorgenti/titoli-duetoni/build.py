# Titoli in due toni (Fabio, 2026-12-15): parte meno importante in trasparenza, parte importante a colore pieno.
# Configuratore (Fabio, 08:23): nelle Impostazioni ogni parola di ogni titolo si tocca per renderla piena o attenuata.
# Ogni parola diventa span.tww[data-i]; .tww.d = attenuata. Stato {chiave titolo: [indici attenuati]} in localStorage 'sf-tw' e db sito-finale/titoli.
# SPLIT = proposta iniziale: inizio del titolo -> testo attenuato (prefisso) o finale ('suf').
SPLIT=[
 ("Guidiamo le organizzazioni","Guidiamo le organizzazioni",'pre'),
 ("Il modello che estende","Il modello che estende i benefici dell'AI ",'pre'),
 ("Installiamo l'infrastruttura","Installiamo l'infrastrutturache porta l'AI ",'pre'),
 ("Perché non usiamo","Perché non usiamo direttamente ",'pre'),
 ("Formiamo le competenze","Formiamo le competenze per ",'pre'),
 ("Un team dedicato","Un team dedicato ",'pre'),
 ("L'AI nei processi reali"," delle aziende.",'suf'),
 ("Il primo passo verso","Il primo passo verso ",'pre'),
]
import json
CSS='''
.tww{transition:opacity .4s}
html.tw1 .tww.d{opacity:.78}html.tw2 .tww.d{opacity:.62}html.tw3 .tww.d{opacity:.48}
.st-tw{display:flex;flex-direction:column;gap:14px}
.st-tw .st-tt{display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:14px;border-radius:14px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08)}
.st-tw .st-tt button{font:inherit;font-size:17px;font-weight:600;letter-spacing:-.01em;padding:6px 10px;border-radius:9px;border:1px solid rgba(255,255,255,.18);background:#F1F1EF;color:#0B0C0D;cursor:pointer;transition:all .2s}
.st-tw .st-tt button.d{background:transparent;color:rgba(241,241,239,.45);border-style:dashed}
.st-tw .st-tt small{flex-basis:100%;font-size:12px;opacity:.55;margin-bottom:2px}
@media(max-width:700px){.st-tw .st-tt button{font-size:15px;padding:5px 8px}}
'''
JS='''(function(){var S=%s,ST={},STM={},DEF={},KEYS=[],TXT={},MQ=matchMedia('(max-width:860px)');
/* mobile (Fabio 2026-12-16): titoli in pieno colore di base, parole in alfa scelte a parte (sf-tw-m, statoMobile) */
function CS(){return MQ.matches?STM:ST}function CD(k){return MQ.matches?[]:(DEF[k]||[])}
var key=function(t){return t.replace(/\\s+/g,' ').trim().slice(0,40)};
function prep(h){if(h.dataset.tw)return;var tw=document.createTreeWalker(h,NodeFilter.SHOW_TEXT),ns=[];while(tw.nextNode())ns.push(tw.currentNode);
 var i=0,full='',pos=[];ns.forEach(function(n){if(n.parentNode.closest('.tww'))return;var parts=n.textContent.split(/(\\s+)/),f=document.createDocumentFragment();
  parts.forEach(function(p){if(!p)return;if(/^\\s+$/.test(p)){f.appendChild(document.createTextNode(p));full+=p;return}
   var s=document.createElement('span');s.className='tww';s.dataset.i=i;s.textContent=p;pos.push([full.length,full.length+p.length]);full+=p;i++;f.appendChild(s)});n.parentNode.replaceChild(f,n)});
 var k=key(h.textContent);h.dataset.tw=k;if(TXT[k])return;KEYS.push(k);TXT[k]=[].map.call(h.querySelectorAll('.tww'),function(x){return x.textContent});
 var t=h.textContent,d=[];S.forEach(function(s){if(t.indexOf(s[0])!==0)return;var a,b;if(s[2]==='pre'){if(t.indexOf(s[1])!==0)return;a=0;b=s[1].length}else{a=t.lastIndexOf(s[1]);b=t.length;if(a<0)return}
  pos.forEach(function(p,j){if(p[0]>=a&&p[1]<=b+1&&p[0]<b)d.push(j)})});DEF[k]=d}
function paint(){document.querySelectorAll('[data-tw]').forEach(function(h){var d=CS()[h.dataset.tw]||CD(h.dataset.tw);h.querySelectorAll('.tww').forEach(function(w){w.classList.toggle('d',d.indexOf(+w.dataset.i)>=0)})})}
function go(){document.querySelectorAll('main h1,main h2').forEach(prep);paint()}
try{ST=JSON.parse(localStorage.getItem('sf-tw')||'{}');STM=JSON.parse(localStorage.getItem('sf-tw-m')||'{}')}catch(e){}
MQ.addEventListener&&MQ.addEventListener('change',function(){paint();window.stRender&&stRender()});
go();setTimeout(go,600);setTimeout(go,2000);
var dbp=(async function(){try{return typeof claude!=='undefined'&&await claude.use('db')}catch(e){return null}})();
dbp.then(function(db){if(!db)return;db.doc('sito-finale/titoli').get().then(function(s){if(s&&s.exists&&s.data().stato){ST=s.data().stato;if(s.data().statoMobile)STM=s.data().statoMobile;paint();window.stRender&&stRender()}}).catch(function(){})});
window.TW={keys:function(){return KEYS},words:function(k){return TXT[k]||[]},dim:function(k){return CS()[k]||CD(k)},
 toggle:function(k,i){var C=CS(),d=(C[k]||CD(k)).slice(),j=d.indexOf(i);if(j<0)d.push(i);else d.splice(j,1);C[k]=d;try{localStorage.setItem(MQ.matches?'sf-tw-m':'sf-tw',JSON.stringify(C))}catch(e){}paint();clearTimeout(window._twS);window._twS=setTimeout(function(){window.TW&&TW.save()},900)},
 reset:function(){if(MQ.matches){STM={};try{localStorage.removeItem('sf-tw-m')}catch(e){}}else{ST={};try{localStorage.removeItem('sf-tw')}catch(e){}}paint()},
 save:function(){return dbp.then(function(db){if(!db)return false;var o={};KEYS.forEach(function(k){var w=TXT[k],d=ST[k]||DEF[k]||[];o[k]=w.map(function(x,i){return d.indexOf(i)>=0?'('+x+')':x}).join(' ')});
  return db.doc('sito-finale/titoli').set({stato:ST,statoMobile:STM,leggibile:o,aggiornato:new Date().toISOString()}).then(function(){return true})})}};
})();
''' % json.dumps(SPLIT,ensure_ascii=False)
