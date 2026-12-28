# Fabio 28/12 09:27/09:31: nella hero l'etichetta sopra il titolo ruota: prima «AI Ready.», poi «AI System Integration.», infine «AI First.» (e lì resta).
def apply_herorot(h):
    # Fabio 09:31: non la parola del titolo ma l'etichetta sopra il titolo (testo digitato): AI READY, AI SYSTEM INTEGRATION, poi AI FIRST e lì resta
    s=h.index('<div class="slot" data-s="hero"');a=h.index('class="alt on"',s)
    old='<span class="hv-ty" data-t="AI FIRST"></span>'
    i=h.index(old,a)
    h=h[:i]+'<span class="hr3-ty" data-rot="AI READY|AI SYSTEM INTEGRATION|AI FIRST">AI FIRST</span>'+h[i+len(old):]
    js=r"""<script>(function(){var e=document.querySelector('.slot[data-s=hero] .hr3-ty');if(!e||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var L=e.dataset.rot.split('|'),k=0,n=0;e.textContent='';
function ty(){var t=L[k];if(n<t.length){e.textContent=t.slice(0,++n);setTimeout(ty,70)}else if(k<L.length-1){setTimeout(de,1400)}}
function de(){if(n>0){e.textContent=L[k].slice(0,--n);setTimeout(de,35)}else{k++;setTimeout(ty,250)}}
setTimeout(ty,500)})();</script>"""
    return h.replace('</body>',js+'</body>',1)
# Fabio 28/12 09:30: sulle sezioni chiare il cursore (puntino + cerchio) restava bianco e spariva: lì diventa scuro.
_hr=apply_herorot
def apply_herorot(h):
    h=_hr(h)
    css='<style>.dmc.dmc-lt .d{background:#121314}.dmc.dmc-lt .r{border-color:rgba(18,19,20,.7)}.dmc.dmc-lt.h .r{border-color:#121314;background:rgba(142,255,1,.35)}</style>'
    js=r'''<script>addEventListener('mousemove',function(e){var c=document.querySelector('.dmc');if(!c)return;var t=e.target;var s=t.closest&&t.closest('section,footer,.ck,.mb');var lt=false;if(s){var b=getComputedStyle(s).backgroundColor.match(/\d+(\.\d+)?/g);if(b){var a=b.length>3?+b[3]:1;lt=a>0.3&&(0.299*b[0]+0.587*b[1]+0.114*b[2])>150}else lt=false;if(!b||a<=0.3){lt=s.classList.contains('paper')}}c.classList.toggle('dmc-lt',lt)},{passive:true});</script>'''
    return h.replace('</body>',css+js+'</body>',1)
