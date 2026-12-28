# Pagina di prova: sito online + grigio degli interni A/B/C + descrizioni con/senza. Uso: python3 -I prova.py pagina
import re,sys,pathlib
QUI=pathlib.Path(__file__).parent;sys.path.insert(0,str(QUI/'approvata'));import descrizioni as D
h=D.rimetti((pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else QUI.parent/'sito-pulito/index.html').read_text())
if 'id="griglia"' not in h:raise SystemExit('prova.py: il sito non contiene la griglia')
X='''<style>
html[data-gr="B"]:root:root{--c0:#121314;--c1:#232528;--c2:#303338;--c3:#474B51}
html[data-gr="C"]:root:root{--c0:#1B1C1E;--c1:#27292C;--c2:#34373B;--c3:#4B4F55}
html[data-ds="0"] body main :is(.t3-h .t3-d,.slot[data-s=intelligence] .hd>.c-side,.slot[data-s=perche] .pq-tx,.slot[data-s=adozione] .hd>.c-side,.slot[data-s=operativo] .hd>.c-side){display:none!important}
html[data-ds="0"] body main :is(.t3 .t3-g,.slot[data-s=intelligence] .lab.blk.ccl,.slot[data-s=perche] .g.p3.blk,.slot[data-s=adozione] .fc,.slot[data-s=operativo] .tm-pan.blk){margin-top:clamp(40px,4.4vw,64px)!important}
.pv{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:9000;display:flex;align-items:center;gap:2px;padding:5px 6px 5px 16px;border-radius:99px;background:rgba(11,12,13,.94);border:1px solid rgba(255,255,255,.18);font:600 13px/36px 'Hanken Grotesk',system-ui,sans-serif;color:#C9CCC6;white-space:nowrap}
.pv button{all:unset;box-sizing:border-box;cursor:pointer;min-width:36px;height:36px;padding:0 10px;text-align:center;border-radius:99px}.pv button:focus-visible{outline:2px solid #8EFF01}
.pv [aria-pressed=true]{background:#EEF2EA;color:#0B0C0D}.pv [role=switch]{display:flex;align-items:center;gap:8px;margin-left:6px}
.pv i{width:30px;height:18px;border-radius:9px;background:#4A4D4F;position:relative}.pv i::after{content:'';position:absolute;left:2px;top:2px;width:14px;height:14px;border-radius:50%;background:#EEF2EA;transition:transform .2s}
.pv [aria-checked=true] i{background:#8EFF01}.pv [aria-checked=true] i::after{transform:translateX(12px);background:#0B0C0D}
</style><div class="pv" role="group" aria-label="Opzioni della prova"><span style="margin-right:8px">Grigio</span><button type="button" data-g="A">A</button><button type="button" data-g="B">B</button><button type="button" data-g="C">C</button><button type="button" role="switch">Descrizioni<i></i></button></div>
<script>(function(){var R=document.documentElement,P=document.querySelector('.pv'),W=P.querySelector('[role=switch]');function g(k,d){try{return localStorage.getItem(k)||d}catch(e){return d}}function p(k,v){try{localStorage.setItem(k,v)}catch(e){}}
function gr(v){R.setAttribute('data-gr',v);p('dm-pv-g',v);P.querySelectorAll('[data-g]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.g===v)})}
function ds(v){R.setAttribute('data-ds',v);p('dm-pv-d',v);W.setAttribute('aria-checked',v==='1');window.dispatchEvent(new Event('resize'))}
gr(g('dm-pv-g','A'));ds(g('dm-pv-d','0'));P.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;b===W?ds(R.getAttribute('data-ds')==='1'?'0':'1'):gr(b.dataset.g)})})()</script>'''
k=h.rindex('</body>');h=h[:k]+X+h[k:]
(pathlib.Path(sys.argv[1])/'index.html').write_text(h)
