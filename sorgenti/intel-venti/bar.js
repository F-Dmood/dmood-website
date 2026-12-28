{const restart=el=>el.querySelectorAll('.seq,.fw').forEach(x=>x._r&&x._r());const h16=()=>{};
/* barra voti */
const META=__META__,N=META.length,COL='intel-venti-v1';const secs=[...document.querySelectorAll('section.vr')];
const pb=document.getElementById('pb'),nb=pb.querySelector('.nm b'),ns=pb.querySelector('.nm small'),ta=pb.querySelector('textarea'),st=pb.querySelector('.st');
const state={};let db=null,cur=1,busy=false;
const paint=()=>{const d=state['l'+cur];pb.querySelectorAll('[data-vv]').forEach(b=>b.classList.toggle('on',d?.verdetto===b.dataset.vv));
 pb.querySelectorAll('.nums button').forEach(b=>{const s=state['l'+b.dataset.n];b.classList.toggle('on',+b.dataset.n===cur);b.classList.toggle('lk',s?.verdetto==='like');b.classList.toggle('no',s?.verdetto==='no')});
 if(document.activeElement!==ta)ta.value=d?.nota||'';const v=Object.values(state),l=v.filter(x=>x.verdetto==='like').length,n=v.filter(x=>x.verdetto==='no').length;
 st.textContent=db?`${l} mi piace · ${n} no · ${N-l-n} da votare`:(st.dataset.msg||'Caricamento dei voti…')};
const go=n=>{cur=n;secs.forEach(x=>x.classList.toggle('on',+x.dataset.v===n));const s=secs[n-1];s.querySelectorAll('.rv').forEach(r=>r.classList.add('in'));
 ivShow(s);
 nb.textContent=`${n} di ${N} · ${META[n-1][0]}`;ns.textContent=META[n-1][1];paint()};
pb.querySelectorAll('.nums button').forEach(b=>b.onclick=()=>{go(+b.dataset.n);secs[cur-1].scrollIntoView({behavior:'instant'})});
pb.querySelector('.ntb').onclick=()=>{pb.classList.toggle('nt');if(pb.classList.contains('nt'))ta.focus()};
const save=async patch=>{if(!db){st.textContent='Apri la pagina da claude.ai, con il tuo account, per votare';return}if(busy)return;busy=true;const id='l'+cur;
 const next={...(state[id]||{}),...patch,nota:ta.value,numero:cur,nome:META[cur-1][0],aggiornato:new Date().toISOString()};
 try{await db.doc(COL+'/'+id).set(next);state[id]=next;paint()}catch(e){st.textContent='Non salvato, riprova'}finally{busy=false}};
pb.querySelectorAll('[data-vv]').forEach(b=>b.onclick=()=>save({verdetto:state['l'+cur]?.verdetto===b.dataset.vv?'':b.dataset.vv}));
ta.addEventListener('blur',()=>{if(ta.value!==(state['l'+cur]?.nota||''))save({})});
const h=+(location.hash.match(/^#(\d+)$/)||[])[1];go(h>=1&&h<=N?h:1);
addEventListener('load',()=>setTimeout(()=>{if(!h)return;secs[cur-1].scrollIntoView({behavior:'instant'})},300));
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(META.map((_,i)=>db.doc(COL+'/l'+(i+1)).get().catch(()=>null)));all.forEach((sn,i)=>{if(sn&&sn.exists)state['l'+(i+1)]=sn.data()});}catch(e){db=null;st.dataset.msg='Apri la pagina da claude.ai, con il tuo account, per votare'}paint()})();}
