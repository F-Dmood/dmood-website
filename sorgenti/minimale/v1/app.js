{
const fermo=matchMedia('(prefers-reduced-motion:reduce)').matches;
// Approfondimenti
const dlg=document.getElementById('dlg'),dc=document.getElementById('dlg-c');
document.addEventListener('click',e=>{const b=e.target.closest('[data-p]');if(!b)return;
  dc.replaceChildren(document.getElementById('p-'+b.dataset.p).content.cloneNode(true));dlg.showModal();dlg.scrollTop=0});
dlg.addEventListener('click',e=>{if(e.target===dlg||e.target.closest('.x'))dlg.close()});
// Comparsa con lo scroll
if(!fermo&&'IntersectionObserver' in window){
  document.documentElement.classList.add('anim');
  const io=new IntersectionObserver(v=>v.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{rootMargin:'0px 0px 8% 0px'});
  document.querySelectorAll('section:not(.hero) h2,.pan,.princ,.tile,.sei,.righe,.tre').forEach(el=>{el.classList.add('rv');io.observe(el)});
}
// Hero: punti sparsi (iniziative isolate) che si compongono in un'unica organizzazione, poi l'adozione si estende dal centro
const c=document.getElementById('punti'),g=c.getContext('2d'),N=560,A=Math.PI*(3-Math.sqrt(5));
let s=7;const rnd=()=>(s=s*16807%2147483647)/2147483647;
const P=Array.from({length:N},(_,i)=>({r:Math.sqrt((i+.5)/N),a:i*A,x:rnd(),y:rnd(),d:rnd()*.35}));
let W,H,R,cx,cy,vis=true;
function misura(){const k=Math.min(devicePixelRatio||1,2);W=c.clientWidth;H=c.clientHeight;c.width=W*k;c.height=H*k;g.setTransform(k,0,0,k,0,0);
  if(matchMedia('(max-width:700px),(max-width:1000px) and (orientation:portrait)').matches){R=Math.min(W*.4,(H-(W>700?480:400))*.5);cx=W/2;cy=72+R}else{R=Math.min(H*.37,W*.215);cx=W-Math.max(48,(W-1180)/2)-R;cy=H*.52}}
const ease=t=>t<0?0:t>1?1:1-Math.pow(1-t,4);
function disegna(t){g.clearRect(0,0,W,H);
  const giro=t*.018,on=Math.min(1,Math.max(0,(t-2.2)/7)),resp=Math.sin(t*.5)*.03;
  for(const p of P){const e=ease((t/2.6-p.d)/.65),a=p.a+giro,X=cx+Math.cos(a)*p.r*R,Y=cy+Math.sin(a)*p.r*R;
    const x=p.x*W+(X-p.x*W)*e,y=p.y*H+(Y-p.y*H)*e,l=Math.min(1,Math.max(0,(on*(.8+resp)-p.r)*7));
    g.globalAlpha=(.22+.2*e)*(1-l)+l;g.fillStyle=l>.5?'#8EFF01':'#fff';
    g.beginPath();g.arc(x,y,(R/118)*(1+.75*l),0,7);g.fill()}
  g.globalAlpha=1}
const t0=performance.now();
function giro(){if(vis)disegna((performance.now()-t0)/1000);requestAnimationFrame(giro)}
misura();addEventListener('resize',()=>{misura();if(fermo)disegna(60)});
if(fermo)disegna(60);else{new IntersectionObserver(v=>vis=v[0].isIntersecting).observe(c);giro()}
}
