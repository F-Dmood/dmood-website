// Illustrazioni a punti: ogni scena dice quanto è grande il punto in (x,y); un valore oltre 2 usa il colore d'accento.
{const calma=matchMedia('(prefers-reduced-motion:reduce)').matches,TAU=Math.PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),es=u=>{u=cl(u);return u*u*(3-2*u)};
const seg=(x,y,a,b,c,d)=>{const X=c-a,Y=d-b,q=cl(((x-a)*X+(y-b)*Y)/(X*X+Y*Y||1));return[Math.hypot(x-a-X*q,y-b-Y*q),q]};
const caso=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s)};
const lin=(d,s)=>d<s?1:d<s*1.9?.4:0, box=(x,y,cx,cy,a,b)=>Math.abs(x-cx)<a&&Math.abs(y-cy)<b;
const S={
oo:(w,h)=>{const r=Math.min(h*.42,w*.27),a=w/2-r*.68,b=w/2+r*.68,c=h/2,s=Math.max(4,r*.055);return(x,y,t)=>{const da=Math.hypot(x-a,y-c),db=Math.hypot(x-b,y-c);
 if(da<r-s&&db<r-s){return 2+.55+.35*Math.sin(x*.05+y*.04-t*2)}
 const A=Math.atan2(y-c,x-a),B=Math.atan2(y-c,x-b);let v=0;if(Math.abs(da-r)<s)v=.55+.45*Math.sin(A*2-t*1.4);if(Math.abs(db-r)<s)v=Math.max(v,.55+.45*Math.sin(B*2+t*1.4));return Math.max(v,.12*(da<r||db<r))}},
micro:(w,h)=>{const u=Math.min(h,w*.6)/10,px=w*.27,py=h*.5,dx=w*.68,dy=h*.5,W=u*2.9,H=u*3.7;return(x,y,t,k,m)=>{let v=0;
 if(Math.hypot(x-px,y-(py-u*1.5))<u*1.25)v=1;const by=py+u*2.6;if(y<by&&Math.hypot((x-px)/1.1,y-by)<u*2.2&&y>py-.1*u)v=1;
 if(box(x,y,dx,dy,W,H)){const lx=(x-dx+W)/(2*W),ly=(y-dy+H)/(2*H),bordo=!box(x,y,dx,dy,W-u*.36,H-u*.36);if(bordo)v=1;else{const r=Math.floor(ly*8),in_=(ly*8)%1;if(r>0&&r<7&&in_>.3&&in_<.75&&lx>.14){const len=[0,.8,.62,.74,.5,.7,.42][r],p=es((t*.45%3.2)*2.6-r*.55);if(lx<.14+(len)*Math.max(m*p,(1-m)*(r===1?.3:0)))v=.95}
  if(m>.6&&seg(x,y,dx+u*.3,dy+u*2.2,dx+u*1,dy+u*2.9)[0]<u*.32||m>.6&&seg(x,y,dx+u*1,dy+u*2.9,dx+u*2.4,dy+u*1.2)[0]<u*.32)return 2+m}}
 const g=x-px,sp=dx-W-px-u*2.2;if(!v&&g>u*2.2&&x<dx-W-u*.3){if(m>.5){if(Math.abs(y-py)<u*.3)v=.35+.65*(((x*.02-t*1.4)%1+1)%1>.65)}else{const c=caso(Math.round(x/u*1.2),Math.round(y/u*1.2)+Math.floor(t*1.6));if(Math.abs(y-py)<u*3.2&&c>.86)v=.8*(1-m)}}return v}},
macro:(w,h)=>{const u=Math.min(h,w*.6)/10,c=[w/2,h/2],N=[[-.33,-.27],[0,-.33],[.33,-.25],[-.36,.24],[-.02,.33],[.34,.26]].map(n=>[w/2+n[0]*w,h/2+n[1]*h*.98]);return(x,y,t,k,m)=>{let v=0;
 N.forEach((n,i)=>{const j=(1-m)*u*.35,nx=n[0]+Math.sin(t*1.3+i*2)*j,ny=n[1]+Math.cos(t*1.1+i)*j;if(box(x,y,nx,ny,u*1.05,u*1.05))v=box(x,y,nx,ny,u*.5,u*.5)?.25:1;
  else if(m>.05){const[d,q]=seg(x,y,c[0],c[1],nx,ny);if(d<u*.22&&q<m){v=Math.max(v,.45)}const z=((t*.42+i*.37)%1),g=i%2?z:1-z;if(m>.7&&Math.hypot(x-(c[0]+(nx-c[0])*g),y-(c[1]+(ny-c[1])*g))<u*.42&&v<1)v=2.95}});
 const d=Math.hypot(x-c[0],y-c[1]);if(d<u*1.5*m)return 2.95;if(m<.5&&v<1){const s=caso(Math.round(x/u),Math.round(y/u)+Math.floor(t*1.5)*7);if(s>.95)v=.55}return v}},
p1:(w,h)=>(x,y,t)=>{const c=w*.5+Math.sin(y*.018+t*.8)*w*.2,q=1-Math.abs(x-c)/(w*.42);const f=((y+t*46)%h)/h;return cl(q)*(.35+.65*Math.sin(f*Math.PI*6)**2)},
p2:(w,h)=>{const r=Math.min(h*.27,w*.2),s=r*.26,A=w/2-r*1.12,B=w/2+r*1.12;return(x,y,t)=>{let v=0;for(const[i,c]of[A,B].entries()){const d=Math.hypot(x-c,y-h/2),a=((Math.atan2(y-h/2,x-c)/TAU+(i?.5:0)+(i?1:-1)*t*.16)%1+1)%1;if(Math.abs(d-r)<s)v=Math.max(v,.12+.88*a);if(d<r*.36)return i?2.95:.9}return v}},
p3:(w,h)=>{const s=w/5;return(x,y,t)=>{const i=Math.floor(x/s),j=Math.floor(y/s),fx=x/s-i,fy=y/s-j;if(fx<.16||fx>.84||fy<.16||fy>.84)return .1;const on=Math.sin(j*.9+i*.5-t*1.2);return on>.55?2.95:.55+.3*on}},
p4:(w,h)=>(x,y,t)=>{const b=Math.floor(x/(w/4)),H=h*(.28+.16*b)+Math.sin(t*.9+b)*h*.04,d=(h-y)/H;if(x%(w/4)<w*.03)return 0;return d>1?.05:d>.93?2.95:.35+.6*(1-d)},
agent:(w,h)=>{const r=Math.min(h*.41,w*.3),cx=w/2,cy=h*.52,s=Math.max(5,r*.06);return(x,y,t)=>{const X=x-cx,Y=y-cy,d=Math.hypot(X,Y),a=((Math.atan2(X,-Y)/TAU)+1)%1,p=(t*.11)%1,A=((a-7/12)+1)%1;
 const g=Math.floor(t*.11)%1===0?cl(p*1.25):1;if(Math.abs(d-r)<s)return A<g?2.98:.4;if(d<r-s*2.2){const tk=Math.abs(((a*12+.5)%1)-.5)<.09;if(tk&&d>r*.76)return .8;const ho=((7/12+g)%1)*TAU,mi=(g*12)%1*TAU;if(seg(x,y,cx,cy,cx+Math.sin(ho)*r*.5,cy-Math.cos(ho)*r*.5)[0]<s*.75)return 1;if(seg(x,y,cx,cy,cx+Math.sin(mi)*r*.7,cy-Math.cos(mi)*r*.7)[0]<s*.45)return 1;if(d<s*1.3)return 1}
 const st=caso(Math.floor(x/26),Math.floor(y/26));if(d>r*1.2&&st>.88&&Math.abs(x%26-13)<4&&Math.abs(y%26-13)<4)return .4+.5*Math.sin(t*2+st*60);return 0}},
flow:(w,h)=>{const u=Math.min(h*.13,w*.075),Y=h*.5,A=w*.17,B=w*.48,C=w*.8,y1=h*.26,y2=h*.74;return(x,y,t)=>{const p=(t*.34)%1.5,on=q=>p>q&&p<q+.75;let v=0;
 if(Math.hypot(x-A,y-Y)<u)return on(0)?2.98:.9;if(Math.abs(x-B)+Math.abs(y-Y)<u*1.35)return on(.36)?2.98:.9;
 for(const[i,q]of[y1,y2].entries())if(box(x,y,C,q,u*1.05,u*.85))return on(.75+i*.12)?2.98:.9;
 const L=[[A,Y,B,Y,0,.36],[B,Y,C-u*2.2,y1,.36,.75],[B,Y,C-u*2.2,y2,.36,.87],[C-u*2.2,y1,C,y1,.7,.75],[C-u*2.2,y2,C,y2,.8,.87]];for(const l of L){const[d,q]=seg(x,y,l[0],l[1],l[2],l[3]);if(d<u*.2)v=Math.max(v,p>l[4]+(l[5]-l[4])*q?.95:.3)}return v}},
connect:(w,h)=>{const u=Math.min(h*.1,w*.06),L=[w*.18,h*.5],R=[w*.82,h*.5];return(x,y,t)=>{for(const[c,z]of[[L,0],[R,1]]){const dx=x-c[0],dy=y-c[1];if(Math.abs(dx)<u*2.4&&Math.abs(dy)<u*2.4){const i=Math.floor((dx+u*2.4)/(u*1.6)),j=Math.floor((dy+u*2.4)/(u*1.6)),f=(dx+u*2.4)%(u*1.6),g=(dy+u*2.4)%(u*1.6);if(f<u*1.25&&g<u*1.25)return .45+.55*(Math.sin(t*1.5+i*2+j*3+z*2)>.1)}}
 let v=0;const x0=L[0]+u*2.8,x1=R[0]-u*2.8;if(x>x0&&x<x1){const q=(x-x0)/(x1-x0);for(let i=0;i<3;i++){const yy=h/2+Math.sin(q*Math.PI)*(i-1)*h*.28,z=(t*.28+i*.33)%1,g=i===1?1-z:z,d=Math.abs(y-yy);if(Math.abs(q-g)<u*.75/(x1-x0)&&Math.abs(y-(h/2+Math.sin(g*Math.PI)*(i-1)*h*.28))<u*.75)return 2.98;if(d<u*.2)v=.4}}return v}},
gov:(w,h)=>{const n=12,X=w*.09,W=w*.82,B=h*.86;return(x,y,t)=>{const q=(x-X)/W;if(q<0||q>1||y>B)return 0;const i=Math.floor(q*n),f=q*n-i,c=h*(.62-.5*es(q*1.05))+h*.06+Math.sin(q*9+t)*h*.012;if(Math.abs(y-c)<h*.028)return 2.98;const H=h*(.16+.045*i*.62+.05*Math.sin(i*2.1+t*.7));return f<.66&&y>B-H?.8:0}},
...Object.fromEntries([2,1.35,.85].map((k,i)=>['ang'+(i+1),(w,h)=>(x,y,t)=>{const d=Math.hypot((w-x)/w,y/(w*.95));const c=caso(Math.round(x),Math.round(y));return c>d*k+.06*Math.sin(t*1.4+x*.05)?(caso(Math.round(y),Math.round(x)+5)>.8?2.95:.95):0}])),
cresce:(w,h)=>{const n=w<600?7:12;return(x,y,t)=>{const q=x/w*n,i=Math.floor(q),f=q-i;if(f<.035)return 0;const H=h*(.12+.78*Math.pow((i+1)/n,1.5)),d=(h-y)/H;return d<1.05&&caso(Math.round(x),Math.round(y))>Math.pow(cl(d+.05*Math.sin(t*1.2+i)),1.6)?1:0}}
};
const P=[...document.querySelectorAll('canvas[data-s]')].map(c=>({c,x:c.getContext('2d'),n:c.dataset.s,m:1,to:1,v:false}));
const mis=o=>{const r=o.c.getBoundingClientRect(),q=Math.min(devicePixelRatio||1,2),s=getComputedStyle(o.c);if(!r.width||o.c.offsetWidth<2)return false;o.w=o.c.offsetWidth;o.h=o.c.offsetHeight;o.c.width=o.w*q;o.c.height=o.h*q;o.q=q;o.f=S[o.n](o.w,o.h);o.p=s.getPropertyValue('--punto').trim()||'#fff';o.a=s.getPropertyValue('--acc').trim()||o.p;return true};
const dis=(o,t)=>{if(!o.w&&!mis(o))return;o.m+=(o.to-o.m)*(calma?1:.1);const{x:g,w,h,f}=o,sq=o.n==='cresce'||o.n.startsWith('ang'),st=sq?(w<500?6:7):o.n[0]==='p'&&o.n.length===2?6:w<420?6:7.4,R=st/2,zero=sq?0:o.n==='oo'?0:.035;g.setTransform(o.q,0,0,o.q,0,0);g.clearRect(0,0,w,h);const A=[];g.fillStyle=o.p;g.beginPath();
 for(let y=R;y<h;y+=st)for(let x=R;x<w;x+=st){let v=f(x,y,t,0,o.m);if(v>=2){A.push(x,y,v-2);continue}v=Math.max(zero,Math.min(1,v));if(!v)continue;const r=R*.96*Math.sqrt(v);if(sq)g.rect(x-r*.86,y-r*.86,r*1.72,r*1.72);else{g.moveTo(x+r,y);g.arc(x,y,r,0,TAU)}}g.fill();
 g.fillStyle=o.a;g.beginPath();for(let i=0;i<A.length;i+=3){const r=R*.96*Math.sqrt(cl(A[i+2]));if(sq){g.rect(A[i]-r*.86,A[i+1]-r*.86,r*1.72,r*1.72);continue}g.moveTo(A[i]+r,A[i+1]);g.arc(A[i],A[i+1],r,0,TAU)}g.fill()};
const io=new IntersectionObserver(e=>e.forEach(z=>{P.find(o=>o.c===z.target).v=z.isIntersecting}),{rootMargin:'80px'});P.forEach(o=>{io.observe(o.c);dis(o,2)});

// "AI FIRST": i punti partono sparsi e si uniscono nella parola
const K=document.getElementById('parola'),G=K.getContext('2d');let D=[],kw,kh,kq,t0=0,pas=8,mx=-999,my=-999;
const comp=()=>{kq=Math.min(devicePixelRatio||1,2);kw=K.offsetWidth;kh=K.offsetHeight;if(!kw)return;K.width=kw*kq;K.height=kh*kq;const m=document.createElement('canvas');m.width=kw;m.height=kh;const c=m.getContext('2d',{willReadFrequently:true}),R=kw<640?['AI','FIRST']:['AI FIRST'],fo=s=>`800 ${s}px "Hanken Grotesk",Arial,sans-serif`;let s=kh/R.length*1.18;c.font=fo(s);const L=Math.max(...R.map(r=>c.measureText(r).width));if(L>kw*.97)s*=kw*.97/L;c.font=fo(s);c.textAlign='center';c.textBaseline='middle';R.forEach((r,i)=>c.fillText(r,kw/2,kh/2+(i-(R.length-1)/2)*s*.86+s*.04));
 const d=c.getImageData(0,0,kw,kh).data;pas=kw<640?6:8;D=[];for(let y=pas/2;y<kh;y+=pas)for(let x=pas/2;x<kw;x+=pas)if(d[((y|0)*kw+(x|0))*4+3]>120)D.push({x,y,a:caso(x,y)*kw,b:caso(y,x)*kh,r:caso(x+3,y+7)})};
const par=t=>{G.setTransform(kq,0,0,kq,0,0);G.clearRect(0,0,kw,kh);const T=calma?9:t-t0,lime=[];G.fillStyle='#fff';G.beginPath();for(const p of D){const u=es((T-p.r*.7)/1.5),x=p.a+(p.x-p.a)*u,y=p.b+(p.y-p.b)*u,o=Math.sin(p.x*.011+p.y*.006-t*1.1),q=Math.hypot(x-mx,y-my),n=q<90?1-q/90:0;const r=pas*.5*(.66+.2*cl(o)+.14*n)*(.55+.45*u);if(p.r>.955&&u>.98){lime.push(x,y,r*1.15);continue}G.moveTo(x+r,y);G.arc(x,y,r,0,TAU)}G.fill();G.fillStyle='#8EFF01';G.beginPath();for(let i=0;i<lime.length;i+=3){G.moveTo(lime[i]+lime[i+2],lime[i+1]);G.arc(lime[i],lime[i+1],lime[i+2],0,TAU)}G.fill()};
K.addEventListener('pointermove',e=>{const r=K.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top});K.addEventListener('pointerleave',()=>mx=-999);
let kv=true;new IntersectionObserver(e=>kv=e[0].isIntersecting).observe(K);comp();t0=performance.now()/1000;par(t0);
document.fonts.load('800 100px "Hanken Grotesk"').then(()=>{comp();par(performance.now()/1000)}).catch(()=>{});
let ul=0;const giro=n=>{if(n-ul>32&&!document.hidden){ul=n;const t=n/1000;if(kv&&kw)par(t);P.forEach(o=>{if(o.v)dis(o,t)})}requestAnimationFrame(giro)};if(!calma)requestAnimationFrame(giro);
let at;addEventListener('resize',()=>{clearTimeout(at);at=setTimeout(rimis,140)});
const rimis=()=>{comp();if(kw)par(performance.now()/1000);P.forEach(o=>{o.w=0;dis(o,2)})};
window.PUNTI={rimis,modo(m){P.forEach(o=>{if('tg'in o.c.dataset){o.to=m;if(calma)dis(o,2)}})}}}
