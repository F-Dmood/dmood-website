# Dmood Intelligence (Fabio, 2026-12-14 21:47): titolo «Installiamo l'infrastruttura che porta l'AI oltre la dimensione individuale.»
# e titolino «Cosa comprende» sopra i moduli.
OLD="L'infrastruttura che<br>porta l'AI oltre la<br>dimensione individuale."
NEW="Installiamo l'infrastruttura<br>che porta l'AI oltre la<br>dimensione individuale."
LAB='<p class="lab blk rv ccl">Cosa comprende</p>'
CSS="\n.ic4s .ccl{color:#7E9C85;margin-bottom:24px}\n.ic4s .ccl+.blk{margin-top:0!important}\nhtml.nr .ic4s .ccl{color:#8A8C88}\n"
import re
def apply(body):
    i=body.index('<div class="slot" data-s="intelligence"');j=body.index('<div class="slot',i+10)
    s=body[i:j]; n=s.count(OLD); assert n>=7,n
    s=s.replace(OLD,NEW)
    s,k=re.subn(r'(<section class="sec night ic4s pal"><div class="w"><div class="g hd">.*?</h2>(?:<div class="c-side rv"><p class="txt">[^<]*</p></div>)?</div>)',lambda m:m.group(1)+LAB,s)
    assert k>=7,k
    return body[:i]+s+body[j:]
INJECT='<style>'+CSS+'</style>\n<script>(function f(n){var s=document.querySelector(\'.slot[data-s="intelligence"]\')||document.querySelector(\'.ic4s\');var h=s&&[].filter.call(document.querySelectorAll(\'.ic4s h2\'),function(e){return e.textContent.indexOf("L\'infrastruttura che")==0});if(!h||!h.length)return n<300&&setTimeout(function(){f(n+1)},30);h.forEach(function(e){e.innerHTML="'+NEW.replace('"','\\"')+'";var hd=e.closest(".hd");if(hd&&!(hd.nextElementSibling&&hd.nextElementSibling.classList.contains("ccl"))){var p=document.createElement("p");p.className="lab blk ccl";p.textContent="Cosa comprende";hd.parentNode.insertBefore(p,hd.nextSibling)}})})(0)</script>\n'
