# AI Flow = alternativa 2 «Regola scritta» (Fabio, 2026-12-14). Riserva: alternativa 3 «Quando / Allora» in aiflow-alt.
# Classi prefissate rw- per non collidere con .res/.inp/.car/.t1.. del sito. Produce: MARKUP, CSS, JS (runner) e inject.js (Vercel: sostituisce lo schermo .fw nel DOM).
import os,json
D=os.path.dirname(os.path.abspath(__file__))
RULE="Quando una fattura passiva è scaduta da 15 giorni, avvisa l'Amministrazione via email."
FOUND=[('Fattura 2291','Fornitore Alfa · 4.200 €'),('Fattura 2264','Beta Logistica · 1.850 €'),('Fattura 2240','Gamma Srl · 7.300 €')]
INNER=('<p class="rw-h">Nuovo flow</p><div class="rw-in"><span class="rw-typ" data-txt="%s"></span><i class="rw-car"></i></div>'
 '<div class="rw-rl"><div class="rw-b rw1"><span>Quando</span><b>Fattura passiva scaduta da 15 giorni</b></div><div class="rw-b rw2"><span>Allora</span><b>Avviso ad Amministrazione · email</b></div></div>'
 '<div class="rw-act rw3"><i class="rw-tg"></i><b>Flow attivo</b><span>controllo ogni mattina</span></div>'
 '<div class="rw-res rw4"><p>Primo controllo · 3 fatture trovate</p>%s</div>')%(RULE,''.join(f'<div class="rw-r"><b>{x}</b><span>{y}</span></div>' for x,y in FOUND))
MARKUP='<div class="scr rwf">'+INNER+'</div>'
CSS='''.scr.rwf{display:flex;flex-direction:column;gap:12px;overflow:hidden;position:relative;justify-content:flex-start}
.rwf .rw-h{margin:0;font-size:12px;font-weight:600;color:#93A396;letter-spacing:.01em}
.rwf .rw-in{background:#0E1A12;border:1px solid #22402B;border-radius:16px;padding:16px 18px;font-size:17px;line-height:1.45;font-weight:500;color:#EEF2EA;min-height:96px}
.rwf .rw-car{display:inline-block;width:2px;height:1.1em;background:#8EFF01;vertical-align:-3px;margin-left:2px;animation:rwbl 1s steps(1) infinite}@keyframes rwbl{50%{opacity:0}}
.rwf.rw-ty .rw-car{animation:none;opacity:0}
.rwf .rw-rl{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.rwf .rw-b{background:#18301F;border:1px solid #22402B;border-radius:14px;padding:12px 14px;display:flex;flex-direction:column;gap:4px}
.rwf .rw-b span{font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#8EFF01}.rwf .rw-b b{font-size:14px;font-weight:600;line-height:1.3;color:#EEF2EA}
.rwf :is(.rw1,.rw2,.rw3,.rw4){opacity:0;transform:translateY(10px);transition:opacity .6s cubic-bezier(.2,.7,.2,1),transform .6s cubic-bezier(.2,.7,.2,1)}
.rwf.rw-o1 .rw1,.rwf.rw-o2 .rw2,.rwf.rw-o3 .rw3,.rwf.rw-o4 .rw4{opacity:1;transform:none}
.rwf .rw-act{display:flex;align-items:center;gap:12px;padding:4px 2px}.rwf .rw-act b{font-size:15px;color:#EEF2EA}.rwf .rw-act span{font-size:12px;color:#93A396}
.rwf .rw-tg{width:38px;height:22px;border-radius:99px;background:#2F4D37;position:relative;flex:none;transition:background .4s}.rwf .rw-tg::after{content:"";position:absolute;left:3px;top:3px;width:16px;height:16px;border-radius:50%;background:#EEF2EA;transition:transform .4s cubic-bezier(.2,.7,.2,1)}
.rwf.rw-on .rw-tg{background:#8EFF01}.rwf.rw-on .rw-tg::after{transform:translateX(16px);background:#0E1A12}
.rwf .rw-res{display:flex;flex-direction:column;gap:6px}.rwf .rw-res p{margin:0 0 2px;font-size:12px;font-weight:600;color:#C9F59A}
.rwf .rw-r{display:flex;justify-content:space-between;gap:10px;background:#18301F;border-radius:10px;padding:9px 12px;font-size:13px;color:#EEF2EA}.rwf .rw-r span{color:#93A396;text-align:right}
.rwf.rw-out>*{opacity:0!important;transition:opacity .5s!important}
@media(max-width:700px){.rwf .rw-rl{grid-template-columns:1fr}.rwf .rw-in{font-size:16px;min-height:0}}
'''
JS='''(function(){var mo=!matchMedia('(prefers-reduced-motion: reduce)').matches;
function rw(el){if(el._rwd)return;el._rwd=1;var ty=el.querySelector('.rw-typ'),txt=ty.getAttribute('data-txt'),T=[];
function L(f,d){T.push(setTimeout(f,d))}
function run(){T.forEach(clearTimeout);T=[];el.className=el.className.replace(/\\s*rw-(o\\d|on|out|ty)\\b/g,'');ty.textContent='';
 if(!mo){ty.textContent=txt;el.classList.add('rw-ty','rw-o1','rw-o2','rw-o3','rw-on','rw-o4');return}
 var n=0;function k(){ty.textContent=txt.slice(0,++n);if(n<txt.length)L(k,38);else{el.classList.add('rw-ty');L(function(){el.classList.add('rw-o1')},500);L(function(){el.classList.add('rw-o2')},1000);L(function(){el.classList.add('rw-o3')},1700);L(function(){el.classList.add('rw-on')},2300);L(function(){el.classList.add('rw-o4')},3000);L(function(){el.classList.add('rw-out')},8000);L(run,8700)}}L(k,700)}
el._r=run;run()}
window.rwInit=function(){document.querySelectorAll('.scr.rwf').forEach(rw)};rwInit()})();
'''
INJECT='''(function f(){var w=document.querySelectorAll('.fw');if(!w.length)return setTimeout(f,30);
w.forEach(function(x){var s=x.closest('.scr');if(s){s.className='scr rwf';s.innerHTML=%s}});%s})();'''%(json.dumps(INNER,ensure_ascii=False),JS)
if __name__=='__main__':
    open(os.path.join(D,'inject.js'),'w').write(INJECT);open(os.path.join(D,'rw.css'),'w').write(CSS);print(len(INJECT),len(CSS))
