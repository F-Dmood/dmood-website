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
}
