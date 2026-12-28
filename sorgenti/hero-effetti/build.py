# Hero: 10 varianti con stesso layout, gradienti ed effetti diversi, sempre sui verdi del design system (Fabio, 2026-12-14).
import os,json,re
OUT=os.path.dirname(os.path.abspath(__file__))
HC=os.path.join(OUT,'..','hero-colori','build.py')
g={'__file__':HC,'__name__':'lib'}
exec(open(HC).read(),g)
G=g['G'];css=open(os.path.join(OUT,'..','hero-colori','index.html')).read().split('<style>')[1].split('</style>')[0]
HERO=G['H_aurora']()
V=[("Aloni verdi","La versione attuale: lime e verde medio sfocati in basso a destra.",''),
("Mesh che respira","Gradiente a maglia di quattro verdi che si sposta lentamente su tutto il fondo.",'<div class="mesh"></div>'),
("Aurora","Fasce di luce lime e verde, sfocate e inclinate, che scorrono piano in basso.",'<div class="aur"><i></i><i></i><i></i></div>'),
("Luce che segue il cursore","Fondo verdone con griglia di punti; un alone lime segue il mouse.",'<div class="dots2"></div><div class="spot"></div>'),
("Onde di linee","Linee sottili lime che ondeggiano in basso, come un tracciato.",'<svg class="waves" viewBox="0 0 1440 400" preserveAspectRatio="none">'+''.join(f'<path style="--i:{i}" d="M0 {200+i*14} C 360 {120+i*10}, 720 {300+i*6}, 1080 {180+i*12} S 1440 {220+i*10}, 1440 {220+i*10}"/>' for i in range(14))+'</svg>'),
("Orizzonte","Un grande arco di luce lime che sorge dal fondo, come un'eclissi.",'<div class="hz"></div>'),
("Luce radente","Gradiente diagonale dal verdone al verde, con un taglio di luce lime e grana.",'<div class="rad"></div>'),
("Particelle","Punti di luce lime che salgono lentamente su un gradiente verde.",'<canvas class="pt"></canvas>'),
("Griglia prospettica","Un piano a griglia lime in prospettiva che scorre verso l'orizzonte.",'<div class="persp"><div></div></div>'),
("Vetro scanalato","Aloni verdi dietro un vetro a lamelle verticali.",'<div class="flute"></div>')]
X=r'''
.hx .hero .grain{display:none}
.hx .hero .fx{position:absolute;inset:0;z-index:1;pointer-events:none;overflow:hidden}
.hx2 .hero .bl,.hx3 .hero .bl,.hx4 .hero .bl,.hx5 .hero .b2,.hx6 .hero .bl,.hx7 .hero .bl,.hx8 .hero .b2,.hx9 .hero .bl{display:none}
.mesh{position:absolute;inset:-20%;background:radial-gradient(at 80% 85%,#8EFF01 0,transparent 35%),radial-gradient(at 60% 100%,#2E7D3A 0,transparent 45%),radial-gradient(at 100% 40%,#24603A 0,transparent 40%),radial-gradient(at 10% 0%,#1F3526 0,transparent 50%),#12291A;filter:blur(60px);opacity:.9;animation:ms 20s ease-in-out infinite alternate}
@keyframes ms{50%{transform:translate(-6%,-4%) scale(1.1) rotate(4deg)}100%{transform:translate(4%,-2%) scale(1.05) rotate(-3deg)}}
.aur{position:absolute;left:-20%;right:-20%;bottom:-10%;height:70%;filter:blur(50px)}
.aur i{position:absolute;left:0;right:0;height:26%;border-radius:50%;transform:skewY(-8deg);opacity:.55;animation:au 16s ease-in-out infinite alternate}
.aur i:nth-child(1){bottom:10%;background:linear-gradient(90deg,transparent,#8EFF01,#2E7D3A,transparent)}
.aur i:nth-child(2){bottom:28%;background:linear-gradient(90deg,transparent,#24603A,#C6F432 60%,transparent);animation-duration:22s;opacity:.4}
.aur i:nth-child(3){bottom:-4%;background:linear-gradient(90deg,transparent,#2E7D3A,#8EFF01 70%,transparent);animation-duration:19s}
@keyframes au{to{transform:skewY(-4deg) translateX(14%)}}
.dots2{position:absolute;inset:0;background-image:radial-gradient(rgba(238,242,234,.22) 1.2px,transparent 1.5px);background-size:26px 26px}
.spot{position:absolute;left:var(--x,75%);top:var(--y,75%);width:60vw;height:60vw;margin:-30vw 0 0 -30vw;border-radius:50%;background:radial-gradient(circle,rgba(142,255,1,.35),rgba(46,125,58,.25) 35%,transparent 65%);transition:left .6s var(--ease),top .6s var(--ease)}
.waves{position:absolute;left:0;bottom:0;width:100%;height:60%}.waves path{fill:none;stroke:#8EFF01;stroke-width:1;opacity:calc(.08 + var(--i)*.03);animation:wv 10s ease-in-out infinite alternate;animation-delay:calc(var(--i)*-.6s)}
@keyframes wv{to{transform:translateY(-30px)}}
.hz{position:absolute;left:50%;bottom:-150vw;width:180vw;height:180vw;margin-left:-90vw;border-radius:50%;background:#0A1A0F;box-shadow:0 -2px 0 rgba(198,244,50,.9),0 -20px 80px 10px rgba(142,255,1,.55),0 -80px 240px 60px rgba(46,125,58,.5);animation:hzz 12s ease-in-out infinite alternate}
@keyframes hzz{to{transform:translateY(-3vw)}}
.rad{position:absolute;inset:0;background:linear-gradient(125deg,#0E1A12 0%,#12291A 45%,#1F4A2A 72%,#2E7D3A 100%)}
.rad::before{content:"";position:absolute;right:-10%;bottom:-30%;width:90%;height:70%;background:linear-gradient(110deg,transparent 40%,rgba(142,255,1,.5) 50%,transparent 60%);filter:blur(40px);animation:rd 14s ease-in-out infinite alternate}
.rad::after{content:"";position:absolute;inset:0;opacity:.18;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
@keyframes rd{to{transform:translateX(-12%)}}
.hx8 .hero{background:linear-gradient(180deg,#0E1A12,#12291A 60%,#1F4A2A)!important}.pt{position:absolute;inset:0;width:100%;height:100%}
.persp{position:absolute;left:-50%;right:-50%;bottom:0;height:55%;perspective:400px;-webkit-mask-image:linear-gradient(transparent,#000 60%);mask-image:linear-gradient(transparent,#000 60%)}
.persp div{position:absolute;inset:-100% 0 0;transform:rotateX(62deg);transform-origin:bottom;background-image:linear-gradient(rgba(142,255,1,.35) 1px,transparent 1px),linear-gradient(90deg,rgba(142,255,1,.35) 1px,transparent 1px);background-size:64px 64px;animation:gr2 6s linear infinite}
@keyframes gr2{to{background-position:0 64px}}
.persp::after{content:"";position:absolute;left:30%;right:30%;top:0;height:40%;background:radial-gradient(ellipse at center,rgba(142,255,1,.35),transparent 70%);filter:blur(30px)}
.flute{position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.05) 0,rgba(255,255,255,0) 18px,rgba(0,0,0,.12) 36px);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px)}
.hx10 .hero .b1{opacity:.75}.hx10 .hero .b2{opacity:.8}
@media(prefers-reduced-motion:reduce){.pt{display:none}}
'''
css+=X
def hero(i,fx):
    h=HERO.replace('<div class="grain"></div>',f'<div class="grain"></div><div class="fx">{fx}</div>',1)
    return h
VARS=''.join(f'<div class="vr hx hx{i+1}{" on" if i==0 else ""}" data-v="{i+1}">{hero(i,fx)}</div>' for i,(_,_,fx) in enumerate(V))
META=json.dumps([[n,d] for n,d,_ in V],ensure_ascii=False)
js=g['js'].replace('hero-colori-v1/','hero-effetti-v1/').replace(g['META'],META)
js+=r"""
{const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
addEventListener('pointermove',e=>{const h=document.querySelector('.vr.on.hx4 .hero');if(!h)return;const r=h.getBoundingClientRect();const s=h.querySelector('.spot');s.style.setProperty('--x',(e.clientX-r.left)+'px');s.style.setProperty('--y',(e.clientY-r.top)+'px')});
const cv=document.querySelector('.pt');if(cv&&motion){const c=cv.getContext('2d');let P=[];
const size=()=>{cv.width=cv.clientWidth;cv.height=cv.clientHeight;P=Array.from({length:90},()=>({x:Math.random()*cv.width,y:Math.random()*cv.height,r:Math.random()*2+.5,v:Math.random()*.4+.15,a:Math.random()*.6+.2}))};
const ro=new ResizeObserver(size);ro.observe(cv);
const draw=()=>{if(cv.closest('.vr.on')){c.clearRect(0,0,cv.width,cv.height);for(const p of P){p.y-=p.v;if(p.y<-5){p.y=cv.height+5;p.x=Math.random()*cv.width}c.beginPath();c.arc(p.x,p.y,p.r,0,7);c.fillStyle=`rgba(142,255,1,${p.a*(p.y/cv.height)})`;c.fill()}}requestAnimationFrame(draw)};draw()}}
"""
html=open(os.path.join(OUT,'..','hero-colori','index.html')).read()
html=re.sub(r'<style>.*?</style>',lambda m:'<style>'+css+'</style>',html,count=1,flags=re.S)
html=re.sub(r'<main>.*?</main>',lambda m:f'<main>{VARS}<div>{G["M_box"]("paper")}</div></main>',html,count=1,flags=re.S)
html=re.sub(r'<script>.*?</script>',lambda m:'<script>'+js+'</script>',html,count=1,flags=re.S)
html=html.replace('Dmood · Hero, 10 colori','Dmood · Hero, 10 effetti sul verde')
html=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Dieci varianti della hero della homepage Dmood con lo stesso layout e testi, tutte sui verdi del design system: aloni, mesh, aurora, luce che segue il cursore, onde di linee, orizzonte, luce radente, particelle, griglia prospettica, vetro scanalato. Si votano dalla barra in basso.">',html,count=1)
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html),html.count('class="vr'),'hero-effetti-v1' in html)
