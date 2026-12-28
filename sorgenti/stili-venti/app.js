{
const S=[
{n:'Pro',r:'Pagine prodotto Apple',f:'Inter+Tight:wght@400;500;600;700',L:'H-c T-c M-stk Li-cols',rv:'blur',fx:['orb','split']},
{n:'Linear',r:'linear.app',f:'Manrope:wght@400;500;600;700',L:'H-l T-2 M-bento Li-cols',rv:'blur',fx:['grid']},
{n:'Mesh',r:'stripe.com',f:'Plus+Jakarta+Sans:wght@400;500;600;700;800',L:'H-s T-l M-tabs Li-cols',rv:'up',fx:['mesh','tilt','heroscr']},
{n:'Geist',r:'vercel.com',f:'Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500',L:'H-c T-c M-g2 Li-cols',rv:'fade',fx:['dots']},
{n:'Svizzero',r:'Stile tipografico internazionale',f:'Archivo:wdth,wght@62..125,400..800',L:'H-m T-st M-alt Li-rows',rv:'clip',fx:['cols','split','progress']},
{n:'Bento',r:'Keynote Apple e Framer',f:'Figtree:wght@400;500;600;700;800',L:'H-c T-c M-bento Li-cols',rv:'scale',fx:['tilt']},
{n:'Aurora',r:'Glassmorphism, trend 2024-26',f:'Outfit:wght@300;400;500;600',L:'H-c T-c M-hs Li-cols',rv:'blur',fx:['aurora','grain']},
{n:'Neo-brutale',r:'Gumroad e Figma Config',f:'Space+Grotesk:wght@400;500;700&family=Space+Mono:wght@400;700',L:'H-s T-l M-g2 Li-cols',rv:'up',fx:['magnet','heroscr']},
{n:'Terminale',r:'Warp e Raycast',f:'JetBrains+Mono:wght@400;500;600;700&family=Rethink+Sans:wght@400;500;600',L:'H-l T-l M-tabs Li-rows',rv:'fade',fx:['scan','scramble']},
{n:'Palantir',r:'palantir.com',f:'Sora:wght@200;300;400;500;600',L:'H-l T-st M-alt Li-cols',rv:'up',fx:['lines','progress']},
{n:'Spoons',r:'bendingspoons.com',f:'Instrument+Sans:wdth,wght@75..100,400..700&family=Fragment+Mono',L:'H-c T-c M-g2 Li-big',rv:'up',fx:['split','cursor']},
{n:'Accenture',r:'accenture.com',f:'Schibsted+Grotesk:wght@400;500;600;700;800',L:'H-l T-l M-row Li-cols',rv:'left',fx:['chev','magnet']},
{n:'Celonis',r:'celonis.com',f:'Poppins:wght@400;500;600',L:'H-l T-2 M-g2 Li-rows',rv:'up',fx:['bicolor']},
{n:'Cinetico',r:'Tipografia cinetica',f:'Unbounded:wght@400;500;600;700&family=Onest:wght@400;500;600',L:'H-m T-l M-hs Li-big',rv:'up',fx:['band']},
{n:'Morbido',r:'Arc e Notion',f:'Gabarito:wght@400;500;600;700&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600',L:'H-c T-c M-g2 Li-cols',rv:'scale',fx:['pblobs','tilt']},
{n:'Esteso',r:'Automotive di lusso',f:'Hubot+Sans:wdth,wght@75..125,500..800&family=Mona+Sans:wght@400;500;600',L:'H-m T-2 M-alt Li-rows',rv:'clip',fx:['streak','ring','progress']},
{n:'Editoriale',r:'Magazine in sans',f:'Familjen+Grotesk:wght@400;500;600;700',L:'H-l T-2 M-g2 Li-cols',rv:'fade',fx:['split','progress']},
{n:'Carbon',r:'IBM Carbon',f:'IBM+Plex+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500',L:'H-l T-2 M-g2 Li-cols',rv:'up',fx:['progress']},
{n:'Strumento',r:'Teenage Engineering',f:'Chivo:wght@300;400;500;600;700&family=Chivo+Mono:wght@400;500',L:'H-s T-l M-row Li-cols',rv:'fade',fx:['dial']},
{n:'Monolite',r:'Color block Dmood',f:'Funnel+Display:wght@400;500;600;700;800&family=Funnel+Sans:wght@400;500;600',L:'H-l T-l M-stk Li-big',rv:'up',fx:['split','grain','magnet']}
];
const H=document.documentElement,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const hero=$('.hero'),hbg=$('.hero-bg'),hart=$('.hero-art'),fxl=$('#fx'),nv=$('.nv');
let cur=-1;

/* split words */
function split(el){let i=0;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const parts=c.textContent.split(/(\s+)/);const fr=document.createDocumentFragment();parts.forEach(p=>{if(!p)return;if(/^\s+$/.test(p)){fr.append(' ');return}const w=document.createElement('span');w.className='wd';const s=document.createElement('span');s.style.setProperty('--d',i++);s.textContent=p;w.append(s);fr.append(w)});c.replaceWith(fr)}else if(c.nodeType===1)walk(c)})};walk(el);const ws=$$('.wd',el);if(el.tagName==='H2'){const cut=Math.ceil(ws.length*.42);ws.forEach((w,j)=>{if(j>=cut)w.classList.add('gr')})}}
$$('.h1,.sh h2,.end-w h2,.nt').forEach(split);

/* fonts */
const gf=document.createElement('link');gf.rel='stylesheet';document.head.append(gf);
const pre=new Set();function preload(i){if(pre.has(i))return;pre.add(i);const l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family='+S[i].f+'&display=swap';l.media='print';l.onload=()=>{l.media='all'};document.head.append(l)}

/* module screens */
const scrs=new Set();
const vis=new IntersectionObserver(es=>es.forEach(e=>{e.target._v=e.isIntersecting}),{threshold:.2});
function typeIt(el){if(!el)return;const t=el.dataset.text;let i=0;el.textContent='';el.classList.add('typing');clearInterval(el._ti);el._ti=setInterval(()=>{i+=2;el.textContent=t.slice(0,i);if(i>=t.length){clearInterval(el._ti);el.classList.remove('typing')}},28)}
function setK(sc,k){sc._k=k;$$('[data-on]',sc).forEach(e=>{const on=k>=+e.dataset.on;if(on&&!e.classList.contains('on')){e.classList.add('on');const ty=e.querySelector('.ty');if(ty)typeIt(ty)}else if(!on)e.classList.remove('on')});const c=$('.clk',sc);if(c){const ts=c.dataset.times.split(',');c.textContent=ts[Math.max(0,Math.min(ts.length-1,k-(+c.dataset.from)))]}}
function reg(sc){sc._t=-1800;sc._v=false;scrs.add(sc);vis.observe(sc);setK(sc,+sc.dataset.i||1);$$('.ty',sc).forEach(t=>t.textContent=t.dataset.text)}
function unreg(sc){scrs.delete(sc);vis.unobserve(sc)}
$$('.mods .scr').forEach(reg);
setInterval(()=>{scrs.forEach(sc=>{if(!sc._v)return;if(H.classList.contains('M-tabs')&&sc.closest('.mods')&&!sc.closest('.m.act')&&innerWidth>900)return;sc._t+=100;if(sc._t>=(+sc.dataset.t)){sc._t=0;const n=sc._k+1;setK(sc,n>+sc.dataset.n?0:n)}})},100);

/* tabs */
const ms=$$('.mods .m');let tabT;
function act(i){ms.forEach((m,j)=>m.classList.toggle('act',i===j));const sc=$('.scr',ms[i]);sc._t=0;setK(sc,1);clearTimeout(tabT);if(H.classList.contains('M-tabs'))tabT=setTimeout(()=>act((i+1)%ms.length),Math.max(7000,(+sc.dataset.n)*(+sc.dataset.t)))}
ms.forEach((m,i)=>$('.mh',m).addEventListener('click',()=>act(i)));

/* reveal + counters */
function count(b){const v=+b.dataset.v,p=b.dataset.p,u=b.dataset.u,t0=performance.now();const f=t=>{const x=Math.min(1,(t-t0)/1600),e=1-Math.pow(1-x,4);b.textContent=p+Math.round(v*e)+u;if(x<1)requestAnimationFrame(f)};requestAnimationFrame(f)}
const SCR='!<>-_/[]{}=+*^?#01';
function scramble(el){const t=el.dataset.o||(el.dataset.o=el.textContent);let f=0;clearInterval(el._sc);el._sc=setInterval(()=>{f++;el.textContent=t.split('').map((ch,i)=>i<f*1.4||ch===' '?ch:SCR[(Math.random()*SCR.length)|0]).join('');if(f*1.4>=t.length){clearInterval(el._sc);el.textContent=t}},30)}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const t=e.target;t.classList.add('vis');io.unobserve(t);$$('.cnt',t).forEach(count);if(H.classList.contains('fx-scramble'))$$('.eb,.sub,.k,.mi',t).concat(t.matches('.sub')?[t]:[]).forEach(scramble)}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
const RS=$$('[data-r]');
function rearm(){RS.forEach(r=>{r.classList.remove('vis');io.unobserve(r);io.observe(r)});hero.classList.remove('vis');setTimeout(()=>hero.classList.add('vis'),80)}

/* scroll vars */
let tk=false;function onScroll(){if(tk)return;tk=true;requestAnimationFrame(()=>{tk=false;const y=scrollY,h=innerHeight;H.style.setProperty('--sy',Math.min(y/h,2).toFixed(3));H.style.setProperty('--sp',(y/Math.max(1,document.body.scrollHeight-h)).toFixed(4));nv.classList.toggle('sc',y>30)})}
addEventListener('scroll',onScroll,{passive:true});

/* pointer effects */
let curEl=null,cx=0,cy=0,tx=0,ty=0;
addEventListener('pointermove',e=>{tx=e.clientX;ty=e.clientY;const card=e.target.closest&&e.target.closest('.it,.m,.n');if(card){const r=card.getBoundingClientRect();card.style.setProperty('--mx',(e.clientX-r.left)+'px');card.style.setProperty('--my',(e.clientY-r.top)+'px');if(H.classList.contains('fx-tilt')&&!card.closest('.M-stk')){const px=(e.clientX-r.left)/r.width-.5,py=(e.clientY-r.top)/r.height-.5;card.style.setProperty('--rx',(-py*5).toFixed(2)+'deg');card.style.setProperty('--ry',(px*6).toFixed(2)+'deg')}}
 if(H.classList.contains('fx-dots')){const r=hero.getBoundingClientRect();hero.style.setProperty('--hx',(e.clientX-r.left)+'px');hero.style.setProperty('--hy',(e.clientY-r.top)+'px')}
 if(H.classList.contains('fx-heroscr')){hero.style.setProperty('--hmx',((e.clientX/innerWidth-.5)*-14)+'px');hero.style.setProperty('--hmy',((e.clientY/innerHeight-.5)*-14)+'px')}
 if(H.classList.contains('fx-magnet')){const b=e.target.closest&&e.target.closest('.btn');$$('.btn').forEach(x=>{if(x!==b)x.style.translate=''});if(b){const r=b.getBoundingClientRect();b.style.translate=((e.clientX-r.left-r.width/2)*.25)+'px '+((e.clientY-r.top-r.height/2)*.35)+'px'}}
 if(curEl)curEl.classList.toggle('big',!!(e.target.closest&&e.target.closest('a,button,.m,.it')))
},{passive:true});
addEventListener('pointerout',e=>{const card=e.target.closest&&e.target.closest('.it,.m,.n');if(card&&!card.contains(e.relatedTarget)){card.style.setProperty('--rx','0deg');card.style.setProperty('--ry','0deg')}},{passive:true});
(function loop(){if(curEl){cx+=(tx-cx)*.2;cy+=(ty-cy)*.2;curEl.style.transform='translate('+cx+'px,'+cy+'px)'}requestAnimationFrame(loop)})();

/* style-specific layers */
const scrClone=()=>{const c=$('.mods .scr').cloneNode(true);$$('.on',c).forEach(x=>x.classList.remove('on'));hart.append(c);reg(c);c._v=true};
const linesSvg=()=>{let p='';const R=(a,b)=>a+((Math.sin(a*12.9898+b*78.233)*43758.5453)%1+1)%1*b;for(let i=0;i<9;i++){const y=120+i*80;const x1=1440,x2=1100-i*40,x3=820-i*30,y2=y+(i%2?60:-40),y3=y2+(i%3?90:-70);p+=`<path d="M${x1} ${y} L${x2} ${y} L${x3} ${y2} L${x3-260} ${y3} L${x3-500} ${y3}"/>`;if(i%2===0)p+=`<circle cx="${x3}" cy="${y2}" r="3"/>`}return `<svg class="lines" viewBox="0 0 1440 900" preserveAspectRatio="xMaxYMid slice">${p}</svg>`};
const dialSvg=()=>{let t='';for(let i=0;i<60;i++){const a=i*6*Math.PI/180,r1=i%5?176:168,r2=186;t+=`<line x1="${200+r1*Math.sin(a)}" y1="${200-r1*Math.cos(a)}" x2="${200+r2*Math.sin(a)}" y2="${200-r2*Math.cos(a)}" stroke="#111" stroke-width="${i%5?1:2}"/>`}return `<svg viewBox="0 0 400 400">${t}<circle cx="200" cy="200" r="150" fill="#F2F2EF"/><circle cx="200" cy="200" r="150" fill="none" stroke="rgba(0,0,0,.08)" stroke-width="10"/><g class="dial"><circle cx="200" cy="200" r="118" fill="#1A1A1A"/><circle cx="200" cy="200" r="104" fill="#222"/><rect x="196" y="98" width="8" height="40" rx="4" fill="#FF4F00"/></g><circle cx="200" cy="200" r="6" fill="#FF4F00"/></svg>`};
const FX={
 orb:()=>{hbg.innerHTML='<div class="orb"></div>'},
 grid:()=>{hbg.innerHTML='<div class="grid"></div><div class="glow"></div>'},
 mesh:()=>{hbg.innerHTML='<div class="mesh"><i></i><i></i><i></i><i></i></div>'},
 dots:()=>{hbg.innerHTML='<div class="dots"></div>'},
 cols:()=>{hbg.innerHTML='<div class="cols"></div>'},
 aurora:()=>{fxl.insertAdjacentHTML('beforeend','<div class="au"><i></i><i></i><i></i></div>')},
 grain:()=>{fxl.insertAdjacentHTML('beforeend','<div class="grain"></div>')},
 scan:()=>{fxl.insertAdjacentHTML('beforeend','<div class="scan"></div><div class="vig"></div>')},
 lines:()=>{hbg.innerHTML=linesSvg()},
 chev:()=>{hbg.innerHTML='<svg class="chev" viewBox="0 0 420 600"><defs><linearGradient id="cg" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#8EFF01"/><stop offset=".55" stop-color="#2E7D3A"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient></defs><path d="M0 0H110L410 300L110 600H0L300 300Z"/></svg>'},
 pblobs:()=>{hbg.innerHTML='<div class="pb"><i></i><i></i><i></i></div>'},
 streak:()=>{hbg.innerHTML='<div class="streak"></div><div class="streak"></div>'},
 dial:()=>{hart.innerHTML=dialSvg()},
 heroscr:scrClone,
 band:()=>{const s='<span>AI First.</span><span>Dmood Intelligence</span>'.repeat(8);hero.insertAdjacentHTML('afterend','<div class="band" aria-hidden="true"><div>'+s+'</div></div>')},
 progress:()=>{document.body.insertAdjacentHTML('beforeend','<div id="prog"></div>')},
 cursor:()=>{document.body.insertAdjacentHTML('beforeend','<div id="cur"></div>');curEl=$('#cur')},
 ring:()=>{document.body.insertAdjacentHTML('beforeend','<div id="cur" class="ring"></div>');curEl=$('#cur')}
};
function clean(){hbg.innerHTML='';fxl.innerHTML='';$$('.scr',hart).forEach(unreg);hart.innerHTML='';['#prog','#cur','.band'].forEach(s=>{const e=$(s);if(e)e.remove()});curEl=null;$$('.btn').forEach(x=>x.style.translate='');clearTimeout(tabT)}

/* switch */
const swn=$('#swn'),swt=$('#swt'),swl=$('#swl'),swc=$('#swc');
swl.innerHTML=S.map((s,i)=>`<button data-i="${i}" title="${s.r}"><span>${String(i+1).padStart(2,'0')}</span>${s.n}</button>`).join('');
function anchorSec(){let a=null;$$('main>section,main>.band').forEach(s=>{if(s.getBoundingClientRect().top<innerHeight*.35)a=s});return a}
function go(i,keep){i=(i+S.length)%S.length;if(i===cur)return;const a=keep?anchorSec():null;const s=S[i];cur=i;clean();
 gf.href='https://fonts.googleapis.com/css2?family='+s.f+'&display=swap';
 H.className=s.L+' '+s.fx.map(f=>'fx-'+f).join(' ');H.dataset.s=i+1;H.dataset.rv=s.rv;
 s.fx.forEach(f=>FX[f]&&FX[f]());
 if(H.classList.contains('M-tabs'))act(0);else ms.forEach((m,j)=>m.classList.toggle('act',j===0));
 $$('.mods .m').forEach((m,j)=>m.style.setProperty('--i',j));
 swn.textContent=String(i+1).padStart(2,'0');swt.textContent=s.n;swc.title=s.r;
 $$('button',swl).forEach((b,j)=>b.classList.toggle('cur',j===i));
 try{localStorage.setItem('dm20',i)}catch(e){}
 if(location.hash!=='#v'+(i+1))history.replaceState(null,'','#v'+(i+1));
 rearm();
 if(a&&a!==hero){requestAnimationFrame(()=>{const t=a.classList.contains('band')?hero:a;const y=t.getBoundingClientRect().top+scrollY-(t===hero?0:70);window.scrollTo({top:y,behavior:'instant'});onScroll()})}else{onScroll()}
 preload((i+1)%S.length);preload((i+S.length-1)%S.length)}
$('#swp').onclick=()=>go(cur-1,true);$('#swx').onclick=()=>go(cur+1,true);
swc.onclick=()=>{const o=swl.hidden;swl.hidden=!o;swc.setAttribute('aria-expanded',o)};
swl.onclick=e=>{const b=e.target.closest('button');if(!b)return;go(+b.dataset.i,true);swl.hidden=true;swc.setAttribute('aria-expanded','false')};
addEventListener('keydown',e=>{if(e.target.closest('input,textarea'))return;if(e.key==='ArrowRight')go(cur+1,true);if(e.key==='ArrowLeft')go(cur-1,true);if(e.key==='Escape'){swl.hidden=true}});
addEventListener('click',e=>{if(!e.target.closest('#sw'))swl.hidden=true});
addEventListener('hashchange',()=>{const m=/^#v(\d+)$/.exec(location.hash);if(m)go(+m[1]-1,true)});
const m0=/^#v(\d+)$/.exec(location.hash);let st=0;if(m0)st=+m0[1]-1;else{try{st=+(localStorage.getItem('dm20')||0)}catch(e){}}
go(Math.min(19,Math.max(0,st||0)),false);
}
