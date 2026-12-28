# Pagina di prova: sito online + le 50 alternative del canvas (canvas10/pezzi.py) da combinare, un selettore su ogni componente.
# Uso: python3 combina.py <cartella> [html di partenza]. Gli interni stanno in shadow DOM: il CSS del sito non li tocca.
import sys,pathlib,json
QUI=pathlib.Path(__file__).parent;sys.path[:0]=[str(QUI/'approvata'),str(QUI/'canvas10')]
import descrizioni as D,pezzi as P
h=D.rimetti((pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else QUI.parent/'sito-pulito/index.html').read_text())
S=P.tutti(1);W=P.tutti(1,True)[0][1];CONS=[1,1,2,8,3]
p=h.index('data-s="intelligence"')
for c,(n,d) in enumerate(S):
    p=h.index('<article class="hx-c',p);j=h.index('</article>',p)
    x=''.join(f'<div class="k5" data-n="{i}"><template shadowrootmode="open">'+(f'<style>.d{{display:none}}@media(min-width:1000px){{.d{{display:block}}.t{{display:none}}}}.d,.t{{height:100%}}</style><div class="t">{s}</div><div class="d">{W[i-1][1]}</div>' if c==0 else s)+'</template></div>' for i,(t,s) in enumerate(d,1))
    x+=f'<div class="k5-s" role="group" aria-label="Alternative di {n}"><button type="button" aria-label="Precedente">‹</button><output></output><button type="button" aria-label="Successiva">›</button></div>'
    h=h[:j]+x+h[j:];p=j+len(x)
Z='html:root:root:root body:not(#_):not(#__) main .slot[data-s=intelligence] .hx.hx '
X='<style>'+f'''{Z}.hx-c{{position:relative;overflow:visible!important}}
{Z}.k5{{display:none;flex:none;height:calc(var(--u)*2 + var(--g));font-family:'Hanken Grotesk',system-ui,sans-serif}}
{Z}.hx-c[data-k]:not([data-k="0"])>.scr{{display:none!important}}
'''+','.join(f'{Z}.hx-c[data-k="{i}"]>.k5[data-n="{i}"]' for i in range(1,11))+'''{display:block}
.k5-s{position:absolute;left:50%;bottom:-17px;transform:translateX(-50%);z-index:5;display:flex;align-items:center;height:34px;border-radius:99px;background:#EEF2EA;color:#0B0C0D;font:600 13px/34px 'Hanken Grotesk',system-ui,sans-serif;white-space:nowrap;box-shadow:0 2px 10px rgba(0,0,0,.5)}
.k5-s output{min-width:62px;text-align:center}.k5-s button{all:unset;box-sizing:border-box;cursor:pointer;width:40px;height:34px;text-align:center;font-size:20px;line-height:30px}.k5-s button:focus-visible,.pv button:focus-visible{outline:2px solid #8EFF01;border-radius:99px}
@media(max-width:1000px){.slot[data-s=intelligence] .hx.hx{row-gap:30px!important}}
html[data-ds="0"] body main :is(.t3-h .t3-d,.slot[data-s=intelligence] .hd>.c-side,.slot[data-s=perche] .pq-tx,.slot[data-s=adozione] .hd>.c-side,.slot[data-s=operativo] .hd>.c-side){display:none!important}
html[data-ds="0"] body main :is(.t3 .t3-g,.slot[data-s=intelligence] .lab.blk.ccl,.slot[data-s=perche] .g.p3.blk,.slot[data-s=adozione] .fc,.slot[data-s=operativo] .tm-pan.blk){margin-top:clamp(40px,4.4vw,64px)!important}
.pv{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:9000;display:flex;align-items:center;gap:2px;padding:5px;border-radius:99px;background:#0B0C0D;border:1px solid rgba(255,255,255,.18);font:600 13px/34px 'Hanken Grotesk',system-ui,sans-serif;white-space:nowrap}
.pv button{all:unset;box-sizing:border-box;cursor:pointer;height:34px;padding:0 13px;border-radius:99px;color:#C9CCC6}.pv [aria-pressed=true]{background:#EEF2EA;color:#0B0C0D}
@media(max-width:600px){.pv{font-size:12px}.pv button{padding:0 9px}}
</style><div class="pv" role="group" aria-label="Prova"><button type="button" data-a="0">Attuale</button><button type="button" data-a="1">Consigliata</button><button type="button" data-a="2">La mia</button><button type="button" data-a="d">Descrizioni</button></div>
<script>(function(){var R=document.documentElement,C=[].slice.call(document.querySelectorAll('.slot[data-s=intelligence] .hx-c')).filter(function(c){return c.querySelector('.k5')}),B=document.querySelector('.pv');
document.querySelectorAll('.k5>template').forEach(function(t){var r=t.parentNode.attachShadow({mode:'open'});r.appendChild(t.content);t.remove()});
function g(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}}function s(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var CO='''+json.dumps(CONS)+''',mia=g('dm-k5',CO.slice()),m=g('dm-k5m',1),ds=g('dm-k5d',1);
function v(){var a=m===0?[0,0,0,0,0]:m===1?CO:mia;C.forEach(function(c,i){c.setAttribute('data-k',a[i]);c.querySelector('output').textContent=a[i]?a[i]+' di 10':'Attuale'});R.setAttribute('data-ds',ds===2?'0':'1');
B.querySelectorAll('button').forEach(function(b){var k=b.dataset.a;b.setAttribute('aria-pressed',k==='d'?ds!==2:+k===m)});return a}
C.forEach(function(c,i){var b=c.querySelectorAll('.k5-s button');[-1,1].forEach(function(d,j){b[j].addEventListener('click',function(e){e.stopPropagation();var a=v().slice();a[i]=(a[i]+d+11)%11;mia=a;m=2;s('dm-k5',mia);s('dm-k5m',m);v()})})});
B.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;if(b.dataset.a==='d'){ds=ds===2?1:2;s('dm-k5d',ds)}else{m=+b.dataset.a;s('dm-k5m',m)}v();window.dispatchEvent(new Event('resize'))});v()})()</script>'''
k=h.rindex('</body>');(pathlib.Path(sys.argv[1])/'index.html').write_text(h[:k]+X+h[k:])
