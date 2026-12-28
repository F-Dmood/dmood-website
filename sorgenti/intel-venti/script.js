{const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
/* My Agent: sequenza chat/notte/chat, riavviabile */
const D=[3300,7000,8500];
document.querySelectorAll('.seq').forEach(sq=>{const ph=[...sq.querySelectorAll('.ph3')];let i=0,t;
 const go=()=>{ph.forEach((p,j)=>p.classList.toggle('on',j===i));const d=D[i];i=(i+1)%ph.length;t=setTimeout(go,d)};
 sq._r=()=>{clearTimeout(t);ph.forEach(p=>p.classList.remove('on'));void sq.offsetWidth;i=0;if(motion)go();else ph[0].classList.add('on')};
 if(motion)go()});
/* AI Flow: lista, impostazione, zoom su «Attiva la sonda», risultati; riavviabile */
const ST=[1300,1100,700,3600,1000,1400,5200];
const pos=(fw,el)=>{const a=fw.getBoundingClientRect(),b=el.getBoundingClientRect();return [b.left-a.left+b.width*.55,b.top-a.top+b.height*.5]};
document.querySelectorAll('.fw').forEach(fw=>{let s=0,t;const step=()=>{fw.dataset.s=s;fw.classList.remove('clk','press');
 if(s===0){fw.style.setProperty('--cx','88%');fw.style.setProperty('--cy','92%')}
 if(s===1){const [x,y]=pos(fw,fw.querySelector('.tg2'));fw.style.setProperty('--cx',x+'px');fw.style.setProperty('--cy',y+'px')}
 if(s===2){void fw.offsetWidth;fw.classList.add('clk')}
 if(s===4){const go=fw.querySelector('.go');const [x,y]=pos(fw,go);fw.style.setProperty('--cx',x+'px');fw.style.setProperty('--cy',y+'px');fw.style.setProperty('--ox',x+'px');fw.style.setProperty('--oy',y+'px')}
 if(s===5){setTimeout(()=>{fw.classList.add('clk','press')},700)}
 if(s===6){fw.classList.remove('clk','press')}
 const d=ST[s];s=(s+1)%ST.length;t=setTimeout(step,d)};
 fw._r=()=>{clearTimeout(t);s=0;if(motion)step()};if(motion)step()});
const restart=el=>el.querySelectorAll('.seq,.fw').forEach(x=>x._r&&x._r());
/* schede generiche: [data-tabs] con pulsanti [data-k] e pannelli [data-p]; durata per modulo */
const PD=[19000,14500,9000,9000];
document.querySelectorAll('[data-tabs]').forEach(T=>{const bs=[...T.querySelectorAll('[data-k]')],ps=[...T.querySelectorAll('[data-p]')];
 const auto=T.dataset.tabs!=='manual';let i=-1,tm;
 T._set=(k,user)=>{if(k===i&&!user)return;const same=k===i;i=k;
  bs.forEach(b=>{b.classList.remove('on')});void T.offsetWidth;
  bs.forEach(b=>b.classList.toggle('on',+b.dataset.k===k));ps.forEach(p=>p.classList.toggle('on',+p.dataset.p===k));
  T.style.setProperty('--pd',PD[k]+'ms');if(!same)ps.filter(p=>+p.dataset.p===k).forEach(restart);
  clearTimeout(tm);if(auto&&motion&&T.closest('.vr.on'))tm=setTimeout(()=>T._set((i+1)%PD.length),PD[k])};
 T._go=()=>{i=-1;T._set(0)};
 bs.forEach(b=>b.addEventListener('click',()=>{if(T.classList.contains('L9')&&+b.dataset.k===i){i=-1;bs.forEach(x=>x.classList.remove('on'));ps.forEach(p=>p.classList.remove('on'));return}T._set(+b.dataset.k,true)}));
 T._set(0)});
/* 4: lo schermo segue il testo in vista */
document.querySelectorAll('.L4').forEach(T=>{const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){T._set(+e.target.dataset.k);T.querySelectorAll('.st4').forEach(x=>x.classList.toggle('on',x===e.target))}}),{rootMargin:'-45% 0px -45% 0px'});T.querySelectorAll('.st4').forEach(x=>io.observe(x))});
/* 6: frecce del carosello */
document.querySelectorAll('.L6').forEach(T=>{const tr=T.querySelector('.trk');T.querySelectorAll('.ar6').forEach(b=>b.onclick=()=>tr.scrollBy({left:+b.dataset.d*(tr.querySelector('.cd').offsetWidth+20),behavior:'smooth'}))});
/* 16: scorrimento orizzontale fissato */
const h16=()=>document.querySelectorAll('.vr.on .L16').forEach(T=>{if(innerWidth<=860)return;const r=T.getBoundingClientRect(),tr=T.querySelector('.trk16');
 const p=Math.min(1,Math.max(0,-r.top/(r.height-innerHeight)));const max=tr.scrollWidth-T.querySelector('.pin').clientWidth+parseFloat(getComputedStyle(T.querySelector('.pin')).paddingLeft)*2;
 tr.style.transform=`translateX(${-p*Math.max(0,max)}px)`;T.querySelector('.pg16').style.setProperty('--p',(p*100)+'%')});
addEventListener('scroll',h16,{passive:true});addEventListener('resize',h16);
/* 19: il + apre il dettaglio dentro la card */
document.querySelectorAll('.c19').forEach(c=>{const b=c.querySelector('.x19');const setTop=()=>c.style.setProperty('--top',(c.querySelector('.cdh').offsetTop+c.querySelector('.cdh').offsetHeight+4)+'px');
 b.onclick=e=>{e.preventDefault();setTop();const o=c.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
document.querySelectorAll('a[href="#"]').forEach(a=>a.addEventListener('click',e=>e.preventDefault()));

/* barra voti */
const META=__META__,N=META.length,COL='intel-venti-v1';const secs=[...document.querySelectorAll('section.vr')];
const pb=document.getElementById('pb'),nb=pb.querySelector('.nm b'),ns=pb.querySelector('.nm small'),ta=pb.querySelector('textarea'),st=pb.querySelector('.st');
const state={};let db=null,cur=1,busy=false;
const paint=()=>{const d=state['l'+cur];pb.querySelectorAll('[data-vv]').forEach(b=>b.classList.toggle('on',d?.verdetto===b.dataset.vv));
 pb.querySelectorAll('.nums button').forEach(b=>{const s=state['l'+b.dataset.n];b.classList.toggle('on',+b.dataset.n===cur);b.classList.toggle('lk',s?.verdetto==='like');b.classList.toggle('no',s?.verdetto==='no')});
 if(document.activeElement!==ta)ta.value=d?.nota||'';const v=Object.values(state),l=v.filter(x=>x.verdetto==='like').length,n=v.filter(x=>x.verdetto==='no').length;
 st.textContent=db?`${l} mi piace · ${n} no · ${N-l-n} da votare`:(st.dataset.msg||'Caricamento dei voti…')};
const go=n=>{cur=n;secs.forEach(x=>x.classList.toggle('on',+x.dataset.v===n));const s=secs[n-1];s.querySelectorAll('.rv').forEach(r=>r.classList.add('in'));
 s.querySelectorAll('[data-tabs]').forEach(T=>T._go&&T._go());restart(s);h16();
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
