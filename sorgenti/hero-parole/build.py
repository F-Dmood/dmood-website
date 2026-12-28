# Parola che ruota nel titolo della hero (Fabio, 2026-12-15 11:39): "Guidiamo [le organizzazioni] verso il modello AI First."
WORDS=["le organizzazioni","i dipartimenti","le persone"]
import json
def apply(body):
    return body.replace('Guidiamo le organizzazioni','Guidiamo <span class="rw"><span class="rw-i">le organizzazioni</span></span>')
CSS='''
.rw{display:inline-block;overflow:hidden;vertical-align:bottom;padding-bottom:.08em;margin-bottom:-.08em}
.rw-i{display:inline-block;opacity:1!important;color:var(--ink,#EEF2EA);transition:transform .45s cubic-bezier(.6,0,.3,1),opacity .45s}
.rw-i .tww{opacity:1!important}
html body .hero h1 .tww,html body .hero h1 .tww.d{opacity:1!important}
.rw-i.out{transform:translateY(-105%);opacity:0!important}.rw-i.pre{transform:translateY(105%);opacity:0!important;transition:none}
@media(prefers-reduced-motion:reduce){.rw-i{transition:none}}
'''
JS='''(function(){var W=%s,i=0,mo=!matchMedia('(prefers-reduced-motion: reduce)').matches;if(!mo)return;
setInterval(function(){var els=[].filter.call(document.querySelectorAll('.rw-i'),function(e){return e.offsetParent});if(!els.length)return;i=(i+1)%%W.length;
 els.forEach(function(e){e.classList.add('out');setTimeout(function(){e.textContent=W[i];e.classList.remove('out');e.classList.add('pre');e.offsetWidth;e.classList.remove('pre')},460)})},2800)})();
''' % json.dumps(WORDS,ensure_ascii=False)
