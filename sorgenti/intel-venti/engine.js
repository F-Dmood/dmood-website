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
  clearTimeout(tm);if(auto&&motion&&T.offsetParent!==null)tm=setTimeout(()=>T._set((i+1)%PD.length),PD[k])};
 T._go=()=>{i=-1;T._set(0)};
 bs.forEach(b=>b.addEventListener('click',()=>{if(T.classList.contains('L9')&&+b.dataset.k===i){i=-1;bs.forEach(x=>x.classList.remove('on'));ps.forEach(p=>p.classList.remove('on'));return}T._set(+b.dataset.k,true)}));
 T._set(0)});
/* 4: lo schermo segue il testo in vista */
document.querySelectorAll('.L4').forEach(T=>{const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){T._set(+e.target.dataset.k);T.querySelectorAll('.st4').forEach(x=>x.classList.toggle('on',x===e.target))}}),{rootMargin:'-45% 0px -45% 0px'});T.querySelectorAll('.st4').forEach(x=>io.observe(x))});
/* 6: frecce del carosello */
document.querySelectorAll('.L6').forEach(T=>{const tr=T.querySelector('.trk');T.querySelectorAll('.ar6').forEach(b=>b.onclick=()=>tr.scrollBy({left:+b.dataset.d*(tr.querySelector('.cd').offsetWidth+20),behavior:'smooth'}))});
/* 16: scorrimento orizzontale fissato */
const h16=()=>[...document.querySelectorAll('.L16')].filter(T=>T.offsetParent!==null).forEach(T=>{if(innerWidth<=860)return;const r=T.getBoundingClientRect(),tr=T.querySelector('.trk16');
 const p=Math.min(1,Math.max(0,-r.top/(r.height-innerHeight)));const max=tr.scrollWidth-T.querySelector('.pin').clientWidth+parseFloat(getComputedStyle(T.querySelector('.pin')).paddingLeft)*2;
 tr.style.transform=`translateX(${-p*Math.max(0,max)}px)`;T.querySelector('.pg16').style.setProperty('--p',(p*100)+'%')});
addEventListener('scroll',h16,{passive:true});addEventListener('resize',h16);
/* 19: il + apre il dettaglio dentro la card */
document.querySelectorAll('.c19').forEach(c=>{const b=c.querySelector('.x19');const setTop=()=>c.style.setProperty('--top',(c.querySelector('.cdh').offsetTop+c.querySelector('.cdh').offsetHeight+4)+'px');
 b.onclick=e=>{e.preventDefault();setTop();const o=c.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
document.querySelectorAll('a[href="#"]').forEach(a=>a.addEventListener('click',e=>e.preventDefault()));
window.ivShow=el=>{el.querySelectorAll('[data-tabs]').forEach(T=>T._go&&T._go());restart(el);h16()};
}
