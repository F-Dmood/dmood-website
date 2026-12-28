{const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const T=[];const later=(f,d)=>{const t=setTimeout(f,d);T.push(t);return t};
const stopAll=()=>{T.forEach(clearTimeout);T.length=0};
const R={
 v2(el){const ty=el.querySelector('.typ'),txt=ty.dataset.txt;const run=()=>{el.className=el.className.replace(/\b(t\d|t3b|out|ty)\b/g,'').trim();ty.textContent='';let n=0;
  const k=()=>{ty.textContent=txt.slice(0,++n);if(n<txt.length)later(k,38);else{el.classList.add('ty');later(()=>el.classList.add('t1'),500);later(()=>el.classList.add('t2'),1000);later(()=>el.classList.add('t3'),1700);later(()=>el.classList.add('t3b'),2300);later(()=>el.classList.add('t4'),3000);later(()=>el.classList.add('out'),8000);later(run,8700)}};later(k,700)};run()},
 v3(el){const a=[...el.querySelectorAll('.qt:not(.an)')],b=[...el.querySelectorAll('.qt.an')];let i=0;const go=()=>{[a,b].forEach(L=>L.forEach((q,j)=>{q.classList.toggle('off',q.classList.contains('on')&&j!==i);q.classList.toggle('on',j===i)}));i=(i+1)%a.length;later(go,5200)};go()},
 v4(el){const box=el.querySelector('.fdi');if(!el._tpl)el._tpl=[...box.children].slice(0,8).map(x=>x.outerHTML);box.innerHTML='';let i=0;
  const add=()=>{box.insertAdjacentHTML('afterbegin',el._tpl[i%el._tpl.length]);while(box.children.length>8)box.lastElementChild.remove();const m=box.firstElementChild.classList.contains('m');i++;later(add,m?3400:1300)};add()},
 v5(el){const n=[...el.querySelectorAll('.nt5')];const run=()=>{el.classList.remove('out');n.forEach(x=>x.classList.remove('in'));n.forEach((x,j)=>later(()=>x.classList.add('in'),900+j*1700));later(()=>el.classList.add('out'),900+n.length*1700+4200);later(run,900+n.length*1700+5000)};run()},
 v6(el){const s=[...el.querySelectorAll('.sn6')],c=el.querySelector('.c6 i'),D=[2600,3800,3100,4400];const run=()=>{el.classList.remove('go','out');s.forEach((x,j)=>{x.classList.remove('done');x.style.setProperty('--t',D[j]+'ms')});c.textContent='0';void el.offsetWidth;
  later(()=>{el.classList.add('go');let d=0;s.forEach((x,j)=>later(()=>{x.classList.add('done');c.textContent=++d},D[j]))},500);later(()=>el.classList.add('out'),500+Math.max(...D)+4500);later(run,500+Math.max(...D)+5200)};run()}};
const start=sec=>{stopAll();if(!motion)return;sec.querySelectorAll('.scr.af').forEach(el=>{for(const k in R)if(el.classList.contains(k))R[k](el)})};

const META=__META__,N=META.length,COL='aiflow-alt-v1';const secs=[...document.querySelectorAll('section.vr')];
const pb=document.getElementById('pb'),nb=pb.querySelector('.nm b'),ns=pb.querySelector('.nm small'),ta=pb.querySelector('textarea'),st=pb.querySelector('.st');
const state={};let db=null,cur=1,busy=false;
const paint=()=>{const d=state['l'+cur];pb.querySelectorAll('[data-vv]').forEach(b=>b.classList.toggle('on',d?.verdetto===b.dataset.vv));
 pb.querySelectorAll('.nums button').forEach(b=>{const s=state['l'+b.dataset.n];b.classList.toggle('on',+b.dataset.n===cur);b.classList.toggle('lk',s?.verdetto==='like');b.classList.toggle('no',s?.verdetto==='no')});
 if(document.activeElement!==ta)ta.value=d?.nota||'';const v=Object.values(state),l=v.filter(x=>x.verdetto==='like').length,n=v.filter(x=>x.verdetto==='no').length;
 st.textContent=db?`${l} mi piace · ${n} no · ${N-l-n} da votare`:(st.dataset.msg||'Caricamento dei voti…')};
const go=n=>{cur=n;secs.forEach(x=>x.classList.toggle('on',+x.dataset.v===n));const s=secs[n-1];s.querySelectorAll('.rv').forEach(r=>r.classList.add('in'));start(s);
 nb.textContent=`${n} di ${N} · ${META[n-1][0]}`;ns.textContent=META[n-1][1];paint()};
pb.querySelectorAll('.nums button').forEach(b=>b.onclick=()=>{const y=secs[cur-1].getBoundingClientRect().top;go(+b.dataset.n);const y2=secs[cur-1].getBoundingClientRect().top;scrollBy(0,y2-y)});
pb.querySelector('.ntb').onclick=()=>{pb.classList.toggle('nt');if(pb.classList.contains('nt'))ta.focus()};
const save=async patch=>{if(!db){st.textContent='Apri la pagina da claude.ai, con il tuo account, per votare';return}if(busy)return;busy=true;const id='l'+cur;
 const next={...(state[id]||{}),...patch,nota:ta.value,numero:cur,nome:META[cur-1][0],aggiornato:new Date().toISOString()};
 try{await db.doc(COL+'/'+id).set(next);state[id]=next;paint()}catch(e){st.textContent='Non salvato, riprova'}finally{busy=false}};
pb.querySelectorAll('[data-vv]').forEach(b=>b.onclick=()=>save({verdetto:state['l'+cur]?.verdetto===b.dataset.vv?'':b.dataset.vv}));
ta.addEventListener('blur',()=>{if(ta.value!==(state['l'+cur]?.nota||''))save({})});
const h=+(location.hash.match(/^#(\d+)$/)||[])[1];go(h>=1&&h<=N?h:1);
addEventListener('load',()=>setTimeout(()=>secs[cur-1].scrollIntoView({behavior:'instant'}),300));
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(META.map((_,i)=>db.doc(COL+'/l'+(i+1)).get().catch(()=>null)));all.forEach((sn,i)=>{if(sn&&sn.exists)state['l'+(i+1)]=sn.data()});}catch(e){db=null;st.dataset.msg='Apri la pagina da claude.ai, con il tuo account, per votare'}paint()})();}
