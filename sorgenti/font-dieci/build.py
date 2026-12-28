# Quarto giro (2026-12-18): 10 font sull'ultima versione del sito; n.1 = font di Beretta (da definire) di font sul sito finale Dmood (copia di vercel-finale/deployed.html). Fabio, 2026-12-14.
import os,json
D=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(D,'..','vercel-finale','index.html')).read()
# n, nome, carattere, [css titoli, nome titoli, peso, spaziatura display, spaziatura h3, scala, stretch], [css testo, nome testo], [em famiglia, stile, peso], etichette (o ''), url
exec(open(os.path.join(D,'f4.py')).read())
META=[{"n":a,"d":b,"h":c,"hw":d,"l1":e,"l3":f,"sc":g,"st":h,"b":i,"em":j,"lab":k,"u":l} for a,b,c,d,e,f,g,h,i,j,k,l in F]
assert len(META)==10

H='h1,h2,h3,.num,.nin,.mqi span,.ldl,.nl b,.clk span,.clk3 span,.nn3,.ct,.onh b,.cls2 h2'
CSS='''
.fb{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:120;width:min(820px,calc(100vw - 20px));background:rgba(10,20,13,.93);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:8px;display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:8px;align-items:center;color:#F1F1EF;font:15px/1.3 system-ui,-apple-system,sans-serif;letter-spacing:0}
.fb *{font-family:system-ui,-apple-system,sans-serif!important;letter-spacing:0!important}
.fb button{all:unset;cursor:pointer;border-radius:99px;padding:10px 14px;background:rgba(241,241,239,.09);font-weight:600;text-align:center;white-space:nowrap;min-height:24px}
.fb button:focus-visible{outline:2px solid #8EFF01;outline-offset:2px}
.fb button.on{background:#8EFF01;color:#0B0C0D}
.fb .f-ar,.fb .f-vt{display:flex;gap:6px}
.fb .f-nm{padding:0 6px;overflow:hidden}.fb .f-nm b{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.fb .f-nm small{color:#A3B5A6;font-size:13px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fb .f-ch{grid-column:1/-1;display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;padding:2px}
.fb .f-ch::-webkit-scrollbar{display:none}
.fb .f-ch button{flex:none;min-width:34px;padding:8px 6px;font-size:13px;position:relative}
.fb .f-ch button.lk::after,.fb .f-ch button.no::after{content:"";position:absolute;top:3px;right:5px;width:6px;height:6px;border-radius:50%;background:#8EFF01}
.fb .f-ch button.no::after{background:#FF6B5E}
.fb .f-ch button.on::after{background:#0B0C0D}
.fb .f-ds{grid-column:1/-1;margin:0;padding:0 6px;font-size:13px;color:#A3B5A6}
.fb textarea{grid-column:1/-1;display:none;background:rgba(241,241,239,.08);border:1px solid rgba(255,255,255,.14);border-radius:14px;color:#F1F1EF;font:16px system-ui,sans-serif;padding:10px 12px;resize:none}
.fb.nt textarea{display:block}
@media(max-width:640px){.fb{grid-template-columns:auto minmax(0,1fr)}.fb .f-vt{grid-column:1/-1;display:grid;grid-template-columns:repeat(3,1fr)}}
footer{padding-bottom:200px!important}
.mb,.mbt,.pvf,.pvq,.stf,.st,.vb,.sb{display:none!important}
@media(min-width:1100px){.fb{left:auto;right:14px;transform:none;width:600px}}
'''
BAR='''<div class="fb" id="fb"><div class="f-ar"><button class="f-pv" type="button" aria-label="Abbinamento precedente">←</button><button class="f-nx" type="button" aria-label="Abbinamento successivo">→</button></div><div class="f-nm"><b></b><small>Caricamento dei voti…</small></div><div class="f-vt"><button type="button" data-vv="like" aria-label="Mi piace">👍</button><button type="button" data-vv="no" aria-label="Non mi piace">👎</button><button class="f-ntb" type="button">Nota</button></div><div class="f-ch" role="tablist"></div><p class="f-ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>'''
JS='''<script>{
const M=%s,H=%s;
const fx=document.getElementById('fx'),fb=document.getElementById('fb'),ch=fb.querySelector('.f-ch'),nm=fb.querySelector('.f-nm b'),st=fb.querySelector('.f-nm small'),ds=fb.querySelector('.f-ds'),ta=fb.querySelector('textarea');
const loaded={};
const load=i=>{if(i<1||loaded[i]||!M[i-1].u)return;loaded[i]=1;const l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family='+M[i-1].u+'&display=swap';document.head.appendChild(l)};
const rule=m=>{const q=s=>"'"+s+"'";const sc=m.sc;
return `body{font-family:${q(m.b)},system-ui,sans-serif}
${H}{font-family:${q(m.h)},system-ui,sans-serif;font-weight:${m.hw};font-stretch:${m.st}}
h1,h2,.num,.cls2 h2,.mqi span{letter-spacing:${m.l1}}
h3,.nin,.ldl,.nl b,.ct,.onh b,.nn3,.clk span,.clk3 span{letter-spacing:${m.l3}}
h1{font-size:calc(var(--t-d)*${sc})}h2{font-size:calc(var(--t-2)*${sc})}.cls2 h2{font-size:calc(clamp(44px,6vw,96px)*${sc})}.num{font-size:calc(clamp(60px,7vw,108px)*${sc})}
em{font-family:${q(m.em[0])},Georgia,serif;font-style:${m.em[1]};font-weight:${m.em[2]};font-stretch:${m.st};letter-spacing:${m.em[1]=='italic'?'-.01em':m.l1}}
${m.lab?`.lab{font-family:${m.lab};letter-spacing:0}`:''}`};
ch.innerHTML='<button type="button" data-i="0">Attuale</button>'+M.map((_,i)=>`<button type="button" data-i="${i+1}">${i+1}</button>`).join('');
const state={};let db=null,cur=1;
const paint=()=>{const d=state['f'+cur];fb.querySelectorAll('[data-vv]').forEach(b=>b.classList.toggle('on',cur>0&&d?.verdetto===b.dataset.vv));ta.value=d?.nota||'';
 ch.querySelectorAll('button').forEach(b=>{const i=+b.dataset.i,v=state['f'+i]?.verdetto;b.classList.toggle('on',i===cur);b.classList.toggle('lk',v==='like');b.classList.toggle('no',v==='no')});
 const v=Object.values(state),l=v.filter(x=>x.verdetto==='like').length,n=v.filter(x=>x.verdetto==='no').length;
 st.textContent=db?`${l} mi piace · ${n} no · ${M.length-l-n} da votare`:(st.dataset.msg||'Caricamento dei voti…')};
const go=n=>{cur=(n+11)%%11;
 if(cur===0){fx.textContent='';nm.textContent='Attuale · Hanken Grotesk';ds.textContent='Il sito come è oggi: Hanken Grotesk ovunque, accento in Instrument Serif corsivo.'}
 else if(!M[cur-1].h){fx.textContent='';nm.textContent='1 · '+M[0].n;ds.textContent=M[0].d}
 else{const m=M[cur-1];load(cur);load(cur%%10+1);fx.textContent=rule(m);nm.textContent=`${cur} · ${m.n} · ${m.h} + ${m.b}`;ds.textContent=m.d}
 const b=ch.querySelector(`[data-i="${cur}"]`);if(b)b.scrollIntoView({block:'nearest',inline:'center'});
 fb.querySelectorAll('.f-vt button').forEach(b=>b.style.visibility=cur===0?'hidden':'');paint()};
fb.querySelector('.f-pv').onclick=()=>go(cur-1);fb.querySelector('.f-nx').onclick=()=>go(cur+1);
ch.onclick=e=>{const b=e.target.closest('button');if(b)go(+b.dataset.i)};
addEventListener('keydown',e=>{if(e.target===ta)return;if(e.key==='ArrowRight')go(cur+1);if(e.key==='ArrowLeft')go(cur-1)});
fb.querySelector('.f-ntb').onclick=()=>{fb.classList.toggle('nt');if(fb.classList.contains('nt'))ta.focus()};
let busy=false;
const save=async patch=>{if(cur===0)return;if(!db){st.textContent='Apri la pagina da claude.ai, con il tuo account, per votare';return}if(busy)return;busy=true;const id='f'+cur,m=M[cur-1];
 const next={...(state[id]||{}),...patch,nota:ta.value,numero:cur,nome:m.n,titoli:m.h,testo:m.b,aggiornato:new Date().toISOString()};
 try{await db.doc('font-dieci/'+id).set(next);state[id]=next;paint()}catch(e){st.textContent='Non salvato, riprova'}finally{busy=false}};
fb.querySelectorAll('[data-vv]').forEach(b=>b.onclick=()=>save({verdetto:state['f'+cur]?.verdetto===b.dataset.vv?'':b.dataset.vv}));
ta.addEventListener('blur',()=>{if(cur&&ta.value!==(state['f'+cur]?.nota||''))save({})});
const hn=+((location.hash.match(/^#f(\\d+)$/)||[])[1]||1);go(hn);
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(M.map((_,i)=>db.doc('font-dieci/f'+(i+1)).get().catch(()=>null)));all.forEach((sn,i)=>{if(sn&&sn.exists)state['f'+(i+1)]=sn.data()});}catch(e){db=null;st.dataset.msg='Apri la pagina da claude.ai, con il tuo account, per votare'}paint()})();
}</script>'''%(json.dumps(META,ensure_ascii=False),json.dumps(H))
h=src.replace('"loghi/','"loghi/')
h=h.replace('<title>Dmood · AI First</title>','<title>Dmood · 10 font sul sito</title>\n<meta name="claude:search" content="Il sito Dmood completo con 10 font diversi per titoli e testo, da scorrere con i numeri nella barra in basso e votare con mi piace o no e una nota. Prova tipografica su pagina reale, scura con accento lime.">',1)
i=h.rfind('</head>');h=h[:i]+'<style>'+CSS+'</style>'+h[i:]
i=h.rfind('</body>');h=h[:i]+'<style id="fx"></style>'+BAR+JS+h[i:]
open(os.path.join(D,'index.html'),'w').write(h)
print(len(h))
