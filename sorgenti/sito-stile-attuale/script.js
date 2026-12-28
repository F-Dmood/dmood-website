const nv=document.getElementById('nv');
const onS=()=>nv.classList.toggle('on',window.scrollY>window.innerHeight*.6);
addEventListener('scroll',onS,{passive:true});onS();
const io=new IntersectionObserver(es=>{for(const e of es){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}},{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv').forEach((el,i)=>{const sib=[...el.parentElement.children].filter(c=>c.classList.contains('rv'));el.style.transitionDelay=Math.min(sib.indexOf(el),4)*90+'ms';io.observe(el)});
document.querySelectorAll('.tg').forEach(b=>b.addEventListener('click',()=>{const t=b.closest('.tool');const o=t.classList.toggle('open');b.setAttribute('aria-expanded',o)}));
