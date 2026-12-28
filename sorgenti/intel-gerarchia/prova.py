# Pagina di prova: sito online + alternative per AI Connect (1-6) e AI Governance (1-2) + descrizioni con/senza.
# Uso: python3 -I prova.py pagina [html di partenza]
import re,sys,pathlib
QUI=pathlib.Path(__file__).parent;sys.path.insert(0,str(QUI/'approvata'));import descrizioni as D
h=D.rimetti((pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else QUI.parent/'sito-pulito/index.html').read_text())
if 'id="griglia"' not in h:raise SystemExit('prova.py: il sito non contiene la griglia')
_s=lambda d:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
FR=_s('<path d="M5 12h14M13 6l6 6-6 6"/>');OK=_s('<path d="M5 12.5l4.5 4.5L19 7.5"/>')
IC={'HR':_s('<circle cx="12" cy="8" r="3.4"/><path d="M5 19.5c.8-3.6 3.5-5.4 7-5.4s6.200 1.800 7 5.400"/>'),'Finanza':_s('<path d="M6 3.500h12v17l-3-2-3 2-3-2-3 2z"/><path d="M9.500 8.500h5M9.500 12h5"/>'),'Legale':_s('<path d="M12 4v16M7 20h10M5 7h14M5 7l-2.500 6h5zM19 7l-2.500 6h5z"/>'),'Acquisti':_s('<path d="M5 8h14l-1 12H6z"/><path d="M9 8V7a3 3 0 0 1 6 0v1"/>')}
riga=lambda a,b:f'<div class="cx-b cx-r"><b>{a}</b>{FR}<b>{b}</b></div>'
CX=[('Un passaggio tra due dipartimenti',f'<div class="cx-2"><div class="cx-b"><span>Acquisti</span><b>Ordine approvato</b></div><i class="cx-n">{_s("<path d=\'M12 5v14M6 13l6 6 6-6\'/>")}</i><div class="cx-b"><span>Amministrazione</span><b>Pagamento pianificato</b></div></div>'),
('Quattro dipartimenti, un punto comune','<div class="cx-4">'+''.join(f'<div class="cx-b">{v}<b>{k}</b></div>' for k,v in IC.items())+'<i class="cx-n"></i></div>'),
('I collegamenti attivi','<div class="cx-3">'+riga('HR','Legale')+riga('Acquisti','Legale')+riga('Legale','Amministrazione')+'</div>'),
('Una pratica che avanza','<div class="cx-b cx-p"><b class="cx-h">Nuovo fornitore</b><ol>'+''.join(f'<li class="{c}"><i></i><span>{t}</span></li>' for t,c in(('Acquisti','ok'),('Legale','ok'),('Amministrazione','')))+'</ol></div>'),
('Un’informazione, chi la riceve','<div class="cx-2"><div class="cx-b cx-l"><span>Novità</span><b>Contratto firmato</b></div><div class="cx-b"><span>Condivisa con</span><p class="cx-c"><b>Acquisti</b><b>Legale</b><b>HR</b></p></div></div>'),
('Matrice compatta','<div class="cx-b cx-m"><div>'+'<s></s>'+''.join(f'<span>{t}</span>' for t in('HR','AMM','LEG','ACQ'))+''.join(f'<span>{t}</span>'+''.join('<i class="%s"></i>'%{'o':'on','x':'x','-':''}[c] for c in r) for t,r in(('HR','xoo-'),('AMM','-x-o'),('LEG','o-x-'),('ACQ','-o-x')))+'</div></div>')]
GV=[('Righe a tutta larghezza','<div class="cx-3">'+''.join(f'<div class="cx-b cx-r"><span>{a}</span><b>{b}</b></div>' for a,b in(('Adozione','78%'),('Costo per mese','1.760 €'),('Dati protetti','100%')))+'</div>'),
('Due box larghi','<div class="cx-2"><div class="cx-b"><span>Costo per mese</span><b class="cx-k">1.760 €</b></div><div class="cx-b"><span>Modelli usati</span><div><p class="cx-s"><i style="flex:46"></i><i style="flex:31"></i><i style="flex:23"></i></p><small>Interno · Claude · GPT</small></div></div></div>')]
def metti(h,cls,k,S):
    i=h.index(f'<div class="scr mn {cls}">',h.index('data-s="intelligence"'));j=h.index('</article>',i)
    return h[:j]+''.join(f'<div class="scr cx" data-{k}="{n}">{x}</div>' for n,(_,x) in enumerate(S,1))+h[j:]
h=metti(h,'mn2','c',CX);h=metti(h,'mn3','v',GV)
Z='html:root:root body:not(#_):not(#__) main .slot[data-s=intelligence] .hx.hx '
mostra=''.join(f'html[data-{a}="{n}"]:root:root body:not(#_):not(#__) main .slot[data-s=intelligence] .hx.hx .scr.{o}{{display:none!important}}html[data-{a}="{n}"]:root:root body:not(#_):not(#__) main .slot[data-s=intelligence] .hx.hx .scr.cx[data-{k}="{n}"]{{display:block!important}}\n' for a,k,o,N in(('cn','c','mn2',6),('gv','v','mn3',2)) for n in range(1,N+1))
CSS='''Z.scr.cx{display:none!important;height:calc(var(--u)*2 + var(--g))!important;min-height:0!important;background:none!important;border:0!important;padding:0!important;border-radius:0!important;overflow:visible!important;position:relative;box-shadow:none!important;outline:0!important}
Z.scr.cx::before,Z.scr.cx::after{display:none!important}
Z.cx *{box-sizing:border-box;margin:0}
Z.cx>div{height:100%}
Z.cx .cx-b{background:var(--c2);border-radius:14px;padding:16px;min-width:0;min-height:0}
Z.cx b{font-weight:600;color:#F2F4F0;font-size:15px;line-height:1.25;letter-spacing:-.01em}
Z.cx span,Z.cx small{color:#B4B8B1;font-size:13px;line-height:1.3;font-weight:500}
Z.cx svg{width:18px;height:18px;color:#8EFF01;flex:none}
Z.cx-2{display:grid;grid-template-rows:1fr 1fr;gap:var(--g);position:relative}
Z.cx-2>.cx-b{display:flex;flex-direction:column;justify-content:space-between;padding:16px 18px}
Z.cx-2>.cx-b>b{font-size:19px;letter-spacing:-.02em}
Z.cx .cx-n{position:absolute;left:50%;top:50%;width:40px;height:40px;transform:translate(-50%,-50%);border-radius:50%;background:#8EFF01;border:5px solid var(--c0);display:grid;place-items:center}
Z.cx .cx-n svg{color:#0D0E0F;width:16px;height:16px}
Z.cx-2>.cx-n{left:auto;right:18px;transform:translateY(-50%)}
Z.cx-4{display:grid;grid-template:1fr 1fr/1fr 1fr;gap:var(--g);position:relative}
Z.cx-4>.cx-b{display:flex;flex-direction:column;justify-content:space-between;padding:14px}
Z.cx-4 b{font-size:14px}
Z.cx-3{display:grid;grid-template-rows:repeat(3,1fr);gap:var(--g)}
Z.cx .cx-r{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:0 18px}
Z.cx .cx-r>b:first-child{width:72px}Z.cx .cx-r>svg{margin-right:auto}Z.cx .cx-r{justify-content:flex-start}Z.cx .cx-r>span{margin-right:auto;font-size:15px}Z.cx .cx-r>span+b{font-size:19px;letter-spacing:-.02em}
Z.cx>.cx-p{display:flex;flex-direction:column;justify-content:space-between;padding:20px}
Z.cx .cx-h{font-size:19px;letter-spacing:-.02em}
Z.cx ol{list-style:none;padding:0;display:grid;gap:16px}Z.cx li{display:flex;align-items:center;gap:12px;padding:0;border:0}Z.cx li::before{display:none}
Z.cx li i{width:12px;height:12px;border-radius:50%;background:var(--c3);flex:none}Z.cx li.ok i{background:#8EFF01}Z.cx li span{font-size:15px}Z.cx li.ok span{color:#F2F4F0}
Z.cx .cx-l{background:#8EFF01}Z.cx .cx-l :is(b,span){color:#0D0E0F}
Z.cx .cx-c{display:flex;gap:6px}Z.cx .cx-c b{font-size:13px;line-height:28px;padding:0 11px;border-radius:99px;background:var(--c3);white-space:nowrap}
Z.cx>.cx-m{display:grid;place-items:center;padding:16px 18px}
Z.cx-m>div{display:grid;grid-template-columns:36px repeat(4,1fr);width:100%;height:100%;align-items:center;justify-items:center}
Z.cx-m span:nth-child(5n+1){justify-self:start}
Z.cx-m i{width:16px;height:16px;border-radius:50%;background:var(--c3)}Z.cx-m i.on{background:#8EFF01}Z.cx-m i.x{background:none}
Z.cx .cx-k{font-size:28px!important;letter-spacing:-.03em!important}
Z.cx .cx-s{display:flex;gap:3px;height:8px;margin-bottom:8px}Z.cx .cx-s i{border-radius:3px;background:#8EFF01}Z.cx .cx-s i+i{background:#A9ADA4}Z.cx .cx-s i+i+i{background:#6C7076}
@media(max-width:700px){Z.cx b{font-size:16px}Z.cx :is(span,small){font-size:14px}Z.cx-4 b{font-size:14.5px;letter-spacing:-.03em}Z.cx-4>.cx-b{padding:12px}Z.cx .cx-c b{font-size:14px}Z.cx .cx-r>span{font-size:16px}Z.cx li span{font-size:16px}}
@media(max-width:700px){Z.cx-3 .cx-r{padding:0 16px;gap:8px}}
@media(max-width:380px){Z.cx-4 b{font-size:13.5px;letter-spacing:-.035em}Z.cx-4>.cx-b{padding:11px 10px}}
@media(min-width:701px) and (max-width:1200px){Z.cx-4 b{font-size:13.5px;letter-spacing:-.02em}Z.cx-4>.cx-b{padding:12px}}
'''.replace('Z.','Z .').replace('Z .scr.cx','Z.scr.cx').replace('Z ','Z').replace('Z',Z)
bt=lambda k,S:''.join(f'<button type="button" data-{k}="{n}" title="{t}">{n or "Attuale"}</button>' for n,t in enumerate(['Come sul sito']+[t for t,_ in S]))
X='<style>'+CSS+mostra+'''
html[data-ds="0"] body main :is(.t3-h .t3-d,.slot[data-s=intelligence] .hd>.c-side,.slot[data-s=perche] .pq-tx,.slot[data-s=adozione] .hd>.c-side,.slot[data-s=operativo] .hd>.c-side){display:none!important}
html[data-ds="0"] body main :is(.t3 .t3-g,.slot[data-s=intelligence] .lab.blk.ccl,.slot[data-s=perche] .g.p3.blk,.slot[data-s=adozione] .fc,.slot[data-s=operativo] .tm-pan.blk){margin-top:clamp(40px,4.4vw,64px)!important}
.pv{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:9000;display:grid;gap:2px;padding:6px 8px;border-radius:20px;background:#0B0C0D;border:1px solid rgba(255,255,255,.18);font:600 13px/34px 'Hanken Grotesk',system-ui,sans-serif;color:#C9CCC6;white-space:nowrap}
.pv>div{display:flex;align-items:center;gap:1px}.pv>div>span{width:80px;padding-left:8px}
.pv button{all:unset;box-sizing:border-box;cursor:pointer;min-width:29px;height:34px;padding:0 9px;text-align:center;border-radius:99px;color:#C9CCC6}.pv button:focus-visible{outline:2px solid #8EFF01}
.pv [aria-pressed=true]{background:#EEF2EA;color:#0B0C0D}.pv [role=switch]{display:flex;align-items:center;gap:8px;margin-left:auto}
.pv i{width:30px;height:18px;border-radius:9px;background:#4A4D4F;position:relative}.pv i::after{content:'';position:absolute;left:2px;top:2px;width:14px;height:14px;border-radius:50%;background:#EEF2EA;transition:transform .2s}
.pv [aria-checked=true] i{background:#8EFF01}.pv [aria-checked=true] i::after{transform:translateX(12px);background:#0B0C0D}
@media(max-width:600px){.pv{font-size:12px;padding:5px 6px}.pv>div>span{width:70px;padding-left:6px}.pv button{padding:0 6px;min-width:26px}}
</style><div class="pv" role="group" aria-label="Alternative della prova"><div><span>Connect</span>'''+bt('cn',CX)+'</div><div><span>Governance</span>'+bt('gv',GV)+'''<button type="button" role="switch">Descrizioni<i></i></button></div></div>
<script>(function(){var R=document.documentElement,P=document.querySelector('.pv'),W=P.querySelector('[role=switch]');function g(k,d){try{return localStorage.getItem(k)||d}catch(e){return d}}function p(k,v){try{localStorage.setItem(k,v)}catch(e){}}
function set(a,v,mv){R.setAttribute('data-'+a,v);p('dm-pv2-'+a,v);P.querySelectorAll('[data-'+a+']').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-'+a)===v)});
if(mv){var c=document.querySelector('.hx .hx-c:has(.scr.'+(a==='cn'?'mn2':'mn3')+')'),r=c.getBoundingClientRect();if(r.top<0||r.bottom>innerHeight-90)c.scrollIntoView({block:'center',behavior:'instant'})}}
function ds(v){R.setAttribute('data-ds',v);p('dm-pv-d',v);W.setAttribute('aria-checked',v==='1');window.dispatchEvent(new Event('resize'))}
set('cn',g('dm-pv2-cn','1'));set('gv',g('dm-pv2-gv','2'));ds(g('dm-pv-d','0'));P.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;if(b===W)return ds(R.getAttribute('data-ds')==='1'?'0':'1');b.hasAttribute('data-cn')?set('cn',b.getAttribute('data-cn'),1):set('gv',b.getAttribute('data-gv'),1)})})()</script>'''
k=h.rindex('</body>');h=h[:k]+X+h[k:]
(pathlib.Path(sys.argv[1])/'index.html').write_text(h)
