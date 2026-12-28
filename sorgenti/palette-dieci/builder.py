# Dieci palette sulla sequenza completa del sito (vercel-prova/clean.html). Cambiano solo i colori.
import re, json, sys
src = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/sito-ai-first/vercel-prova/clean.html'
out = sys.argv[2] if len(sys.argv) > 2 else '/mnt/project-files/sito-ai-first/palette-dieci/index.html'
s = open(src).read()
i = s.find('<style>') + 7; j = s.find('</style>')
css = s[i:j]
css = css.replace('--k:#0E1A12;--ink:#EEF2EA;--paper:#ECE9E2;--lime:#8EFF01;--mute:#93A396;--line:rgba(14,26,18,.16);', '--line:rgba(14,26,18,.16);')
def mix(var):
    return lambda m: f'color-mix(in srgb,var({var}) {round(float(m.group(1))*100)}%,transparent)'
css = re.sub(r'rgba\(14,26,18,([.\d]+)\)', mix('--k'), css)
css = re.sub(r'rgba\(238,242,234,([.\d]+)\)', mix('--ink'), css)
for a, b in [('#0A140D','--k2'),('#24603A','--b1'),('#1A5A54','--b2'),('#F2F0EA','--ink'),('#D5DECB','--t'),('#1F3526','--k4'),
             ('#17291D','--k3'),('#3FA066','--g1'),('#8EFF01','--lime'),('#1F6F68','--g2'),('#1E3426','--k5'),('#6A6A66','--leg'),
             ('#D9D5CC','--p4'),('#F4F2EE','--p3'),('#EEF2EA','--ink'),('#E0DCD3','--p2'),('#F7F5F1','--p1'),('#F9F8F5','--p1')]:
    css = css.replace(a, f'var({b})')
css = re.sub(r'#fff\b', 'var(--wh)', css)
css = css.replace('.btn{display:inline-flex;align-items:center;gap:10px;background:var(--lime);color:var(--k)', '.btn{display:inline-flex;align-items:center;gap:10px;background:var(--lime);color:var(--on)')
css = css.replace('.vb button.on{background:var(--lime);color:var(--k)}', '.vb button.on{background:var(--lime);color:var(--on)}')
left = set(re.findall(r'#[0-9A-Fa-f]{3,6}\b|rgba?\((?!0,0,0|255,255,255)[^)]*\)', css))
assert not left, left

KEYS = 'k k2 k3 k4 k5 ink mute paper p1 p2 p3 p4 t wh lime on b1 b2 g1 g2 leg'.split()
P = [
 dict(n='Verde notte · Lime', a='Attuale · analoga', d='La palette di oggi: verde notte, salvia, carta e lime.',
  c='#0E1A12 #0A140D #17291D #1F3526 #1E3426 #EEF2EA #93A396 #ECE9E2 #F9F8F5 #E0DCD3 #F4F2EE #D9D5CC #D5DECB #FFFFFF #8EFF01 #0E1A12 #24603A #1A5A54 #3FA066 #1F6F68 #6A6A66'),
 dict(n='Blu notte · Lime', a='Complementare', d='Il blu profondo delle piattaforme enterprise, con un lime più morbido.',
  c='#0B1424 #070E1A #132038 #1C2C4A #16243D #EEF1F6 #8E9AB0 #EDEEF0 #F8F9FA #DFE2E7 #F2F4F7 #D3D8E0 #D6DEEA #FFFFFF #C6F432 #0B1424 #1F3F8F #2C5C8C #3D6BD9 #2A8C9E #6B7385'),
 dict(n='Grafite · Lime', a='Neutra + un accento', d='Grigi caldi quasi neutri: il lime resta l\'unico colore.',
  c='#121314 #0B0C0D #1C1E20 #26292C #1F2123 #F1F1EF #9A9C99 #ECECE9 #F8F8F6 #DEDEDA #F3F3F1 #D4D4D0 #DCDDD6 #FFFFFF #8EFF01 #121314 #2E3A24 #2A2D31 #5A6B4A #3A3F45 #6A6A66'),
 dict(n='Verde notte · Lime · Lavanda', a='Triade', d='Il verde di oggi con la lavanda come tono intermedio al posto della salvia.',
  c='#0E1A12 #0A140D #17291D #1F3526 #1E3426 #EEF2EA #98A39B #ECEAEF #F9F8FB #DFDCE6 #F3F2F6 #D6D2E0 #DCD6F2 #FFFFFF #8EFF01 #0E1A12 #24603A #4B3F8A #8F7FE0 #3FA066 #6A6A70'),
 dict(n='Indaco · Corallo', a='Complementare', d='Parte dal blu storico del pittogramma, scaldato dal corallo.',
  c='#0F0D2B #090820 #191641 #241F57 #1C1846 #F0EFF7 #9C98BE #EEEDF3 #F9F8FC #E0DEEA #F3F2F8 #D5D2E3 #DCD8F3 #FFFFFF #FF6F4F #0F0D2B #311DBA #5B3FD9 #6A55F0 #FF8A6B #6C6A80'),
 dict(n='Crepuscolo · Ambra', a='Complementare', d='Viola notte (Future Dusk, WGSN) con un ambra caldo e misurato.',
  c='#1A1224 #110B18 #241A31 #30233F #261C33 #F3EFF5 #A397AE #EFECEE #FAF8F9 #E3DDE2 #F5F2F4 #DAD2D9 #E5DCEB #FFFFFF #FFB547 #1A1224 #4A2D7A #7A3B6E #8A5CC8 #FF9F5A #6F6874'),
 dict(n='Inchiostro · Blu elettrico', a='Monocromatica', d='Tutto nella famiglia del blu: il registro più istituzionale dell\'IT.',
  c='#0A0D14 #06080D #121826 #1B2336 #151C2B #F0F2F7 #8F97A8 #EEEFF2 #F9FAFB #E0E3EA #F3F5F8 #D4D9E2 #D9E0F7 #FFFFFF #4D7CFF #FFFFFF #1E3BB8 #2B2F8F #5B7BFF #1E2E80 #6A7080'),
 dict(n='Abisso · Acqua', a='Analoga fredda', d='Acqua su fondo abisso: richiama Aqua Splash (Pantone 2027) e Transformative Teal (WGSN 2026).',
  c='#071A1F #041217 #0E252C #16323A #102A31 #EDF4F4 #8FA7AA #ECEEEC #F8FAF9 #DDE3E2 #F2F5F4 #D0DAD9 #CFE7E6 #FFFFFF #4FE3E0 #071A1F #0F5F66 #1B4A7A #2BB8B8 #2A6FA8 #657578'),
 dict(n='Moka · Lime acido', a='Terrosa + acido', d='Bruni caldi e un lime acido: il contrasto materico più usato ora nel tech.',
  c='#1A1411 #120D0B #251C17 #31251F #2A201A #F4EFEA #A8998E #EEE8E1 #FAF7F3 #E2D9CF #F5F0EA #D9CEC2 #E6D9CB #FFFFFF #D4FF3A #1A1411 #5C3A26 #3E4A1E #A0704C #6B7A2A #75695F'),
 dict(n='Ossidiana · Oro', a='Monocromatica calda', d='Nero caldo e oro chiaro: il registro più executive.',
  c='#0F0F10 #09090A #1A1918 #262421 #1E1D1B #F3F1EC #A29C90 #EFECE5 #FAF9F6 #E3DED3 #F5F3EE #D8D2C5 #E8E0CF #FFFFFF #E2C27A #0F0F10 #4A3B1E #2A2620 #B8955A #6E5A36 #6E6A62'),
]
pcss = ''
meta = []
for n, p in enumerate(P, 1):
    v = dict(zip(KEYS, p['c'].split())); assert len(v) == len(KEYS)
    pcss += f'html[data-p="{n}"]{{' + ';'.join(f'--{k}:{v[k]}' for k in KEYS) + '}\n'
    meta.append([p['n'], p['a'], p['d'], [['Fondo', v['k']], ['Tinta', v['t']], ['Carta', v['paper']], ['Accento', v['lime']], ['Atmosfera', v['b1']]]])
bar_css = '''
html{transition:none}
.vb .sw{grid-column:1/-1;display:flex;gap:6px;overflow-x:auto;padding:2px 4px 2px;scrollbar-width:none}.vb .sw::-webkit-scrollbar{display:none}
.vb .sw span{flex:none;display:inline-flex;align-items:center;gap:7px;font-size:12px;padding:5px 10px 5px 5px;border-radius:99px;background:color-mix(in srgb,var(--ink) 8%,transparent);font-variant-numeric:tabular-nums;white-space:nowrap}
.vb .sw i{width:18px;height:18px;border-radius:50%;border:1px solid rgba(255,255,255,.25)}
.vb .sw small{color:var(--mute);font-size:12px}
.vb .nm small{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb{grid-template-columns:auto 1fr auto}.vb .vt2{grid-column:auto}
@media(max-width:860px){.vb .vt2{grid-column:1/-1;display:grid;grid-template-columns:repeat(4,1fr)}}
'''
# zoom desktop: tutto tranne la barra
script = r'''<script>
{const META=__META__;const N=META.length;const R=document.documentElement;
const vb=document.getElementById('vb'),nm=vb.querySelector('.nm b'),st=vb.querySelector('.nm small'),ds=vb.querySelector('.ds'),ta=vb.querySelector('textarea'),sw=vb.querySelector('.sw');
let cur=1;try{cur=Math.min(N,Math.max(1,+localStorage.getItem('dmood-pal')||1))}catch(e){}
const state={};let db=null;
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const paint=()=>{const d=state['p'+cur];vb.querySelectorAll('[data-vv]').forEach(b=>b.classList.toggle('on',d?.verdetto===b.dataset.vv));ta.value=d?.nota||'';
 const v=Object.values(state),l=v.filter(x=>x.verdetto==='like').length,n=v.filter(x=>x.verdetto==='no').length;
 st.textContent=META[cur-1][1]+' · '+(db?`${l} sì · ${n} no · ${N-l-n} da votare`:(st.dataset.msg||'caricamento voti…'))};
const go=n=>{cur=(n+N-1)%N+1;R.dataset.p=cur;try{localStorage.setItem('dmood-pal',cur)}catch(e){}
 nm.textContent=`${cur} di ${N} · ${META[cur-1][0]}`;ds.textContent=META[cur-1][2];
 sw.innerHTML=META[cur-1][3].map(([k,h])=>`<span><i style="background:${esc(h)}"></i>${esc(h)} <small>${esc(k)}</small></span>`).join('');paint()};
vb.querySelector('.pv').onclick=()=>go(cur-1);vb.querySelector('.nx').onclick=()=>go(cur+1);
addEventListener('keydown',e=>{if(e.target===ta)return;if(e.key==='ArrowLeft')go(cur-1);if(e.key==='ArrowRight')go(cur+1)});
vb.querySelector('.ntb').onclick=()=>{vb.classList.toggle('nt');if(vb.classList.contains('nt'))ta.focus()};
let busy=false;
const save=async patch=>{if(!db){st.textContent='Apri la pagina da claude.ai per votare';return}if(busy)return;busy=true;const id='p'+cur;
 const next={...(state[id]||{}),...patch,nota:ta.value,numero:cur,nome:META[cur-1][0],aggiornato:new Date().toISOString()};
 try{await db.doc('palette-v1/'+id).set(next);state[id]=next;paint()}catch(e){st.textContent='Non salvato, riprova'}finally{busy=false}};
vb.querySelectorAll('[data-vv]').forEach(b=>b.onclick=()=>save({verdetto:state['p'+cur]?.verdetto===b.dataset.vv?'':b.dataset.vv}));
ta.addEventListener('blur',()=>{if(ta.value!==(state['p'+cur]?.nota||''))save({})});
go(cur);
(()=>{const sty=document.querySelector('style'),orig=sty.textContent;let on=false;const bt=vb.querySelector('.dkb');
const conv=t=>t.replace(/(-?\d*\.?\d+)(svh|dvh|lvh|vw|vh)\b/g,(m,n,u)=>(parseFloat(n)*(u=='vw'?14.4:9)).toFixed(2)+'px').replace(/@media\s*\(max-width:\s*\d+px\)/g,'@media (max-width:1px)');
const vbcss=(()=>{let t='.vb{width:min(760px,calc(100vw - 20px))!important;bottom:14px!important}';for(const sh of document.styleSheets){let rs;try{rs=sh.cssRules}catch(e){continue}for(const r of rs){if(r.media&&/max-width:\s*860/.test(r.media.mediaText)){let inner='';for(const x of r.cssRules)if(x.selectorText&&/\.vb/.test(x.selectorText))inner+=x.cssText;if(inner)t+='@media '+r.media.mediaText+'{'+inner+'}'}}}return t})();
const fx=document.createElement('style');document.head.appendChild(fx);
const fit=()=>{const z=innerWidth/1440;document.querySelectorAll('main,.foot').forEach(e=>e.style.zoom=on?z:'')};
bt.addEventListener('click',()=>{on=!on;sty.textContent=on?conv(orig):orig;fx.textContent=on?vbcss:'';bt.textContent=on?'Telefono':'Desktop';bt.classList.toggle('on',on);fit();scrollTo({top:0,behavior:'instant'})});
addEventListener('resize',fit);})();
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(META.map((_,i)=>db.doc('palette-v1/p'+(i+1)).get().catch(()=>null)));all.forEach((sn,i)=>{if(sn&&sn.exists)state['p'+(i+1)]=sn.data()});}catch(e){db=null;st.dataset.msg='apri da claude.ai per votare'}paint()})();
}
</script>'''.replace('__META__', json.dumps(META := meta, ensure_ascii=False))
bar = '<div class="vb" id="vb"><div class="ar"><button class="pv" type="button" aria-label="Palette precedente">←</button><button class="nx" type="button" aria-label="Palette successiva">→</button></div><div class="nm"><b></b><small></small></div><div class="vt2"><button type="button" data-vv="like" aria-label="Mi piace">👍</button><button type="button" data-vv="no" aria-label="Non mi piace">👎</button><button class="ntb" type="button">Nota</button><button class="dkb" type="button">Desktop</button></div><div class="sw"></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>'
head = s[:i]
head = re.sub(r'<title>.*?</title>', '<title>Dmood · dieci palette del sito</title>', head)
head = re.sub(r'<meta name="claude:search"[^>]*>', '<meta name="claude:search" content="La sequenza completa della Home Dmood in dieci palette di colori diverse, con layout e testi invariati. Ogni palette mostra nome, armonia e codici dei colori; si sfoglia e si vota dalla barra in basso, anche in vista desktop dal telefono.">', head)
head = head.replace('<html lang="it">', '<html lang="it" data-p="1">')
html = head + css + pcss + bar_css + s[j:]
html = html.replace('</footer>', '</footer>\n' + bar, 1)
html = html.replace('</body>', script + '</body>')
html = html.replace('</style><script>', '</style><script>')
open(out, 'w').write(html)
print(len(html))
