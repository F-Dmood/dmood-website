# Impostazioni del sito finale (Fabio, 2026-12-14 19:57):
# 1) Nero = tutti i verdi diventano neri/grigi scuri (CSS generato in automatico da quello del sito, classe html.nr)
# 2) Dark totale (html.dkt): anche le sezioni chiare diventano scure
# 3) Pannello a tutto schermo con gruppi (Tema, Sezioni, AI Connect, Interventi premium) al posto della barra in basso
import re

def _hx(h):
    h=h[1:]
    if len(h) in (3,4): h=''.join(c*2 for c in h)
    r,g,b=int(h[0:2],16),int(h[2:4],16),int(h[4:6],16)
    a=h[6:8] if len(h)==8 else ''
    return r,g,b,a
def _green(r,g,b):
    if g>=200 and g-b>=60: return False      # lime e lime chiaro: restano
    return g-r>=6 and g-b>=4
def _neu(r,g,b):
    L=.3*r+.59*g+.11*b
    return [max(0,min(255,round(L+d))) for d in (-1,0,2)]
def conv(val):
    hit=[False]
    def fh(m):
        r,g,b,a=_hx(m.group(0))
        if not _green(r,g,b): return m.group(0)
        hit[0]=True; n=_neu(r,g,b); return '#%02X%02X%02X%s'%(n[0],n[1],n[2],a)
    def fr(m):
        r,g,b=float(m.group(2)),float(m.group(3)),float(m.group(4))
        if not _green(r,g,b): return m.group(0)
        hit[0]=True; n=_neu(r,g,b); return '%s(%d,%d,%d%s)'%(m.group(1),n[0],n[1],n[2],m.group(5) or '')
    v=re.sub(r'#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b',fh,val)
    v=re.sub(r'(rgba?)\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(,\s*[\d.]+\s*)?\)',fr,v)
    return v,hit[0]
def _split(sel):
    out,d,cur=[],0,''
    for ch in sel:
        if ch=='(':d+=1
        if ch==')':d-=1
        if ch==',' and d==0: out.append(cur);cur=''
        else: cur+=ch
    out.append(cur); return [s.strip() for s in out if s.strip()]
def _pref(s):
    if 'body.vd' in s or 'html.nr' in s: return None
    if s.startswith(':root'): return 'html.nr'+s[5:]
    if s.startswith('html'): return 'html.nr'+s[4:]
    if re.match(r'\.pz\d',s): return 'html.nr'+s
    return 'html.nr '+s
def _rules(css):
    # restituisce lista (prelude, body) al primo livello
    i,n,out=0,len(css),[]
    while i<n:
        j=css.find('{',i)
        if j<0: break
        pre=css[i:j].strip(); d=1; k=j+1
        while k<n and d:
            if css[k]=='{':d+=1
            elif css[k]=='}':d-=1
            k+=1
        out.append((pre,css[j+1:k-1])); i=k
    return out
def nero_css(css):
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
    res=[]
    for pre,body in _rules(css):
        pre=re.sub(r'^[;}\s]+','',pre)
        if pre.startswith('@media') or pre.startswith('@supports'):
            inner=nero_css(body)
            if inner.strip(): res.append(pre+'{'+inner+'}')
            continue
        if pre.startswith('@'): continue
        decl=[]
        for dcl in re.split(r';(?![^(]*\))',body):
            if ':' not in dcl: continue
            p,v=dcl.split(':',1); p=p.strip()
            if p.startswith('--') or p in('color','background','background-color','background-image','border','border-color','border-top','border-bottom','border-left','border-right','border-top-color','box-shadow','fill','stroke','outline','outline-color','text-decoration-color','accent-color','caret-color','filter') or p.startswith('border'):
                nv,h=conv(v)
                if h: decl.append(p+':'+nv.strip())
        if not decl: continue
        sels=[x for x in (_pref(s) for s in _split(pre)) if x]
        if not sels: continue
        res.append(','.join(sels)+'{'+';'.join(decl)+'}')
    return '\n'.join(res)

DARK="""
/* titolini tono su tono anche in Nero */
html.nr main :is(.hd>.lab,.w>.lab,.stick>.lab,.lab.blk){color:#8A8C88!important}
/* ===== Dark totale (html.dkt) ===== */
body{--dkb:#0E1A12;--dkc:#1B3123;--dkl:rgba(238,242,234,.12)}
html.nr body{--dkb:#121314;--dkc:#26292C}
html.dkt :is(.sec.paper,.mp.mpl,.sec.mp){background:var(--dkb)!important;color:#EEF2EA!important;--ink:#EEF2EA;--mute:#9A9C99;--ml:#8A8C88;--mi:var(--dkc);--line:var(--dkl);--paper:var(--dkb)}
html.dkt :is(.sec.paper,.mp.mpl) :is(h1,h2,h3,h4,.num,b,strong){color:#EEF2EA!important}
html.dkt :is(.sec.paper,.mp.mpl) :is(.txt,.src,small,.mute){color:#9A9C99!important}
html.dkt :is(.sec.paper,.mp.mpl) .lab{color:#8A8C88!important}
html.dkt .paper .panel{background:transparent!important;color:#EEF2EA!important;box-shadow:inset 0 0 0 1px var(--dkl)!important}
html.dkt [data-s=modello] .mp :is(.lv,.nb.sgb2),html.dkt .paper :is(.lv,.nb){background:transparent!important;color:#EEF2EA!important;box-shadow:inset 0 0 0 1px var(--dkl)!important}
html.dkt :is(.sec.paper,.mp.mpl) .ic{background:var(--dkc)!important;color:#8EFF01!important}
html.dkt :is(.sec.paper,.mp.mpl) :is(hr,.ln,.nb .ni){border-color:var(--dkl)!important}
html.dkt :is(.sec.paper,.mp.mpl) .btn{background:#8EFF01!important;color:#0B0C0D!important}
"""

CSS="""
/* ===== Pannello impostazioni a tutto schermo ===== */
.sb{display:none!important}
.stf{position:fixed;right:16px;bottom:16px;z-index:95;display:flex;align-items:center;gap:10px;height:52px;padding:0 20px 0 16px;border-radius:99px;background:rgba(11,12,13,.86);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.16);color:#EEF2EA;font:600 14px/1 'Hanken Grotesk',system-ui,sans-serif;cursor:pointer;box-shadow:0 12px 30px -12px rgba(0,0,0,.6)}
.stf svg{width:20px;height:20px}
.stf i{font-style:normal;font-variant-numeric:tabular-nums;color:#8EFF01}
@media(max-width:860px){.stf span{display:none}.stf{width:52px;padding:0;justify-content:center}.stf i{display:none}}
.st{position:fixed;inset:0;z-index:100;background:#0B0C0D;color:#EEF2EA;font-family:'Hanken Grotesk',system-ui,sans-serif;display:none;overflow:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain}
.st.op{display:block;animation:stin .35s cubic-bezier(.2,.7,.2,1)}
@keyframes stin{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
html.stl,html.stl body{overflow:hidden!important}
.st *{box-sizing:border-box}
.st em{font-family:inherit;font-style:normal}
.st-top{position:sticky;top:0;z-index:2;background:rgba(11,12,13,.9);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-bottom:1px solid rgba(255,255,255,.08)}
.st-tb{max-width:1180px;margin:0 auto;padding:18px clamp(16px,4vw,40px);display:flex;align-items:center;gap:16px}
.st-tb h2{margin:0;font-size:22px;font-weight:600;letter-spacing:-.02em}
.st-tb p{margin:2px 0 0;font-size:13px;color:#9A9C99}
.st-tb .sp{flex:1}
.st-x{display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 20px;border-radius:99px;background:#EEF2EA;color:#0B0C0D;border:0;font:600 15px/1 inherit;font-family:inherit;cursor:pointer}
.st-nav{max-width:1180px;margin:0 auto;padding:0 clamp(16px,4vw,40px) 12px;display:flex;gap:6px;overflow-x:auto;scrollbar-width:none}
.st-nav a{flex:none;padding:8px 14px;border-radius:99px;font-size:13px;font-weight:600;color:#C9CCC7;background:rgba(255,255,255,.06);text-decoration:none}
.st-nav a:hover{background:rgba(255,255,255,.12)}
.st-in{max-width:1180px;margin:0 auto;padding:28px clamp(16px,4vw,40px) 120px}
.st-g{padding:28px 0 12px;scroll-margin-top:130px}
.st-g>h3{margin:0 0 4px;font-size:clamp(24px,2.4vw,32px);font-weight:600;letter-spacing:-.03em}
.st-g>p{margin:0 0 20px;font-size:15px;color:#9A9C99;max-width:46em}
.st-cards{display:grid;gap:12px}
.st-c{background:#141516;border:1px solid rgba(255,255,255,.08);border-radius:20px;padding:20px}
.st-ch{display:flex;align-items:flex-start;gap:12px;margin-bottom:14px}
.st-ch h4{margin:0;font-size:17px;font-weight:600;letter-spacing:-.01em}
.st-ch small{display:block;margin-top:3px;font-size:13px;color:#9A9C99}
.st-ch .sp{flex:1}
.st-tag{flex:none;font-size:12px;font-weight:600;padding:5px 10px;border-radius:99px;background:rgba(255,255,255,.07);color:#C9CCC7;white-space:nowrap}
.st-tag.ok{background:rgba(142,255,1,.14);color:#C9F59A}
.st-seg{display:flex;flex-wrap:wrap;gap:6px}
.st-seg button{display:flex;align-items:center;gap:8px;min-height:44px;padding:8px 14px;border-radius:12px;border:1px solid rgba(255,255,255,.1);background:transparent;color:#EEF2EA;font:500 14px/1.25 inherit;font-family:inherit;cursor:pointer;text-align:left}
.st-seg button:hover{background:rgba(255,255,255,.06)}
.st-seg button b{display:grid;place-items:center;flex:none;width:24px;height:24px;border-radius:7px;background:rgba(255,255,255,.08);font-size:12px;font-weight:700}
.st-seg button.on{background:#EEF2EA;color:#0B0C0D;border-color:#EEF2EA}
.st-seg button.on b{background:#0B0C0D;color:#EEF2EA}
.st-seg button.sv::after{content:"";width:7px;height:7px;border-radius:50%;background:#8EFF01;flex:none}
.st-seg.big button{flex:1 1 200px;flex-direction:column;align-items:flex-start;gap:4px;padding:14px 16px;min-height:72px}
.st-seg.big button small{font-size:12px;font-weight:400;opacity:.7}
.st-row{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;align-items:center}
.st-b{height:38px;padding:0 14px;border-radius:99px;border:1px solid rgba(255,255,255,.14);background:transparent;color:#EEF2EA;font:600 13px/1 inherit;font-family:inherit;cursor:pointer}
.st-b:hover{background:rgba(255,255,255,.08)}
.st-b.pr{background:#8EFF01;color:#0B0C0D;border-color:#8EFF01}
.st-b.pr.on{background:transparent;color:#C9F59A;border-color:rgba(142,255,1,.4)}
.st-note{width:100%;margin-top:12px;min-height:44px;border-radius:12px;border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.03);color:#EEF2EA;font:14px/1.4 inherit;font-family:inherit;padding:10px 12px;resize:vertical}
.st-pz{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:8px}
.st-pz label{display:grid;grid-template-columns:1fr auto;gap:3px 14px;align-items:center;padding:14px 16px;border-radius:14px;background:rgba(255,255,255,.035);cursor:pointer}
.st-pz label:hover{background:rgba(255,255,255,.07)}
.st-pz label b{font-size:14px;font-weight:600}.st-pz label small{grid-column:1;font-size:12.5px;color:#9A9C99;line-height:1.4}
.st-pz input{position:absolute;opacity:0;pointer-events:none}
.st-sw{grid-row:1/3;grid-column:2;width:40px;height:24px;border-radius:99px;background:#2F3134;position:relative;transition:background .25s}
.st-sw::after{content:"";position:absolute;left:3px;top:3px;width:18px;height:18px;border-radius:50%;background:#EEF2EA;transition:transform .25s cubic-bezier(.2,.7,.2,1)}
.st-pz input:checked+.st-sw{background:#8EFF01}.st-pz input:checked+.st-sw::after{transform:translateX(16px);background:#0B0C0D}
.st-pz label.sv b::after{content:"salvato";margin-left:8px;font-size:11px;font-weight:600;color:#C9F59A}
.st-sub{margin:18px 0 8px;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#8A8C88}
.st-msg{font-size:13px;color:#9A9C99}
.st-bot{position:fixed;left:0;right:0;bottom:0;z-index:3;padding:14px;display:flex;justify-content:center;background:linear-gradient(transparent,#0B0C0D 40%);pointer-events:none}
.st-bot .st-x{pointer-events:auto;height:52px;padding:0 28px;font-size:16px}
@media(max-width:860px){.st-tb h2{font-size:19px}.st-tb .st-x{display:none}.st-seg button{flex:1 1 100%}}
"""

HTML="""<button type="button" class="stf" id="stf" aria-label="Apri le impostazioni"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/></svg><span>Impostazioni</span><i></i></button>
<div class="st" id="st" role="dialog" aria-modal="true" aria-label="Impostazioni del sito"><div class="st-top"><div class="st-tb"><div><h2>Impostazioni del sito</h2><p id="st-sum"></p></div><div class="sp"></div><button type="button" class="st-x" data-close>Torna al sito</button></div><nav class="st-nav"><a href="#stg-tema">Tema</a><a href="#stg-sez">Sezioni</a><a href="#stg-tw">Titoli</a><a href="#stg-ac">AI Connect</a><a href="#stg-ag">AI Governance</a><a href="#stg-pz">Interventi premium</a></nav></div><div class="st-in" id="st-in"></div><div class="st-bot"><button type="button" class="st-x" data-close>Torna al sito</button></div></div>"""

JS=r"""
(()=>{const S=window.SF;if(!S)return;const H=document.documentElement,B=document.body,st=document.getElementById('st'),inn=document.getElementById('st-in'),fab=document.getElementById('stf');
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let db=null;const dbp=(async()=>{try{db=typeof claude!=='undefined'&&await claude.use('db')}catch(e){db=null}return db})();
/* tema */
const T={c:'vd',d:0,t:2,i:13};try{const j=JSON.parse(localStorage.getItem('sf-tema')||'{}');if(j.c)T.c=j.c;if(j.d)T.d=1;if(j.t!=null)T.t=+j.t;if(j.i)T.i=+j.i}catch(e){}
const applyT=()=>{[1,2,3].forEach(i=>H.classList.toggle('tw'+i,T.t===i));B.classList.toggle('vd',T.c==='vd');H.classList.toggle('nr',T.c==='nr');H.classList.toggle('dkt',!!T.d);try{localStorage.setItem('sf-tema',JSON.stringify(T))}catch(e){}};
applyT();dbp.then(d=>{if(!d)return;d.doc('sito-finale/tema').get().then(s=>{if(s&&s.exists){const x=s.data();if(x.colore)T.c=x.colore;T.d=x.scuro?1:0;if(x.titoli!=null)T.t=+x.titoli;if(x.icone)T.i=+x.icone;applyT();render()}}).catch(()=>{})});
const saveT=()=>{applyT();dbp.then(d=>d&&d.doc('sito-finale/tema').set({colore:T.c,scuro:T.d,titoli:T.t,icone:T.i,nomi:(T.c==='vd'?'Verdone':'Nero')+' · '+(T.d?'Tutto scuro':'Chiaro e scuro alternati'),aggiornato:new Date().toISOString()}).catch(()=>{}))};
/* ai connect */
let acV=+(document.querySelector('.scr.acx')?.dataset.v||1),acS=0;dbp.then(d=>{if(!d)return;d.doc('sito-finale/aiconnect').get().then(s=>{if(s&&s.exists){acS=+s.data().scelta||0;if(acS){acV=acS;window.acSet&&acSet(acV)}render()}}).catch(()=>{})});
let agV=+(document.querySelector('.scr.agx')?.dataset.v||1),agS=0;dbp.then(d=>{if(!d)return;d.doc('sito-finale/aigov').get().then(s=>{if(s&&s.exists){agS=+s.data().scelta||0;if(agS&&agS<=(window.AGV||[]).length){agV=agS;window.agSet&&agSet(agV)}else agS=0;render()}}).catch(()=>{})});
const PZG=[['Icone e testo',[1,2,3,4,5]],['Superfici',[8,14,18]],['Movimento',[6,7,9,10,11,17,19]],['Interazione',[12,13,15,16,20]]];
const seg=(items,cur,savedv,attr,big)=>`<div class="st-seg${big?' big':''}">`+items.map((x,i)=>`<button type="button" ${attr}="${i+1}" class="${cur===i+1?'on':''} ${savedv===i+1?'sv':''}">${big?`<span>${esc(x[0])}</span><small>${esc(x[1]||'')}</small>`:`<b>${i+1}</b><span>${esc(x)}</span>`}</button>`).join('')+`</div>`;
window.stRender=()=>{if(st.classList.contains('op'))render()};function render(){const y=st.scrollTop;const st8=S.state;const nk=S.keys.length,nd=S.keys.filter(k=>st8[k]?.scelta).length;
 document.getElementById('st-sum').textContent=`${nd} di ${nk} sezioni scelte`+(db?'':' · apri da claude.ai per salvare');fab.querySelector('i').textContent=nd+'/'+nk;
 let h=`<section class="st-g" id="stg-tema"><h3>Tema</h3><p>Colori delle parti scure e alternanza tra sezioni chiare e scure. Si applicano subito a tutto il sito.</p><div class="st-cards">`;
 h+=`<div class="st-c"><div class="st-ch"><div><h4>Parti scure</h4><small>Verdone oppure neri e grigi scuri, senza verde.</small></div></div>${seg([['Verdone','Verde molto scuro, come ora'],['Nero','Neri e grigi scuri, solo il lime come accento']],T.c==='vd'?1:2,0,'data-tc',1)}</div>`;
 h+=`<div class="st-c"><div class="st-ch"><div><h4>Sezioni chiare</h4><small>Alternanza attuale oppure tutto il sito scuro.</small></div></div>${seg([['Chiaro e scuro alternati','«Cos\'è l\'AI First?» e «Il modello operativo» restano chiare'],['Tutto scuro','Anche le sezioni chiare diventano scure']],T.d?2:1,0,'data-td',1)}</div>`;
 h+=`<div class="st-c"><div class="st-ch"><div><h4>Titoli in due toni</h4><small>La parte meno importante del titolo in trasparenza, quella importante a colore pieno.</small></div></div>${seg([['Pieni','Tutto il titolo a colore pieno'],['Leggero','Parte secondaria al 78%'],['Medio','Parte secondaria al 62%'],['Marcato','Parte secondaria al 48%']],T.t+1,0,'data-tt',1)}</div>`;
 h+=`</div></section><section class="st-g" id="stg-sez"><h3>Sezioni</h3><p>Per ogni sezione: scegli il layout da vedere, poi segnalo come scelto. «Vedi nel sito» chiude il pannello e porta alla sezione.</p><div class="st-cards">`;
 S.keys.forEach(k=>{const m=S.META[k],a=S.shown(k),sv=+(st8[k]?.scelta||0);h+=`<div class="st-c" data-k="${k}"><div class="st-ch"><div><h4>${esc(m.n)}</h4><small>${m.a.length} alternative</small></div><div class="sp"></div><span class="st-tag ${sv?'ok':''}">${sv?'Scelta: '+sv+' · '+esc(m.a[sv-1]):'Da scegliere'}</span></div>${seg(m.a,a,sv,'data-a')}<div class="st-row"><button type="button" class="st-b pr ${sv===a?'on':''}" data-pick>${sv===a?'✓ Scelta':'Scegli la '+a}</button><button type="button" class="st-b" data-go>Vedi nel sito ↗</button></div><textarea class="st-note" rows="1" placeholder="Nota su questa sezione (facoltativa)" data-note>${esc(st8[k]?.nota||'')}</textarea></div>`});
 h+=`</div></section>`;
 if(window.TW){const TW=window.TW;h+=`<section class="st-g" id="stg-tw"><h3>Titoli</h3><p>Tocca una parola per passarla da piena a trasparente e viceversa. Le parole tratteggiate sono quelle in trasparenza; il livello di trasparenza si sceglie in Tema.</p><div class="st-c st-tw">`+TW.keys().map(k=>{const d=TW.dim(k);return `<div class="st-tt">`+TW.words(k).map((w,i)=>`<button type="button" data-tw="${esc(k)}" data-twi="${i}" class="${d.includes(i)?'d':''}">${esc(w)}</button>`).join('')+`</div>`}).join('')+`<div class="st-row"><button type="button" class="st-b" data-twreset>Torna alla proposta</button><button type="button" class="st-b pr" data-twsave>Salva titoli</button><span class="st-twok" style="opacity:.6;font-size:13px;align-self:center"></span></div></div></section>`}
 if(window.ACV){h+=`<section class="st-g" id="stg-ac"><h3>AI Connect</h3><p>Animazione dello schermo di AI Connect nella sezione Dmood Intelligence.</p><div class="st-c"><div class="st-ch"><div><h4>Animazione</h4><small>${ACV.length} alternative</small></div><div class="sp"></div><span class="st-tag ${acS?'ok':''}">${acS?'Scelta: '+acS+' · '+esc(ACV[acS-1].n):'Da scegliere'}</span></div>${seg(ACV.map(x=>x.n),acV,acS,'data-ac')}<div class="st-row"><button type="button" class="st-b pr ${acS===acV?'on':''}" data-acpick>${acS===acV?'✓ Scelta':'Scegli la '+acV}</button><button type="button" class="st-b" data-acgo>Vedi nel sito ↗</button></div></div></section>`}
 if(window.AGV){h+=`<section class="st-g" id="stg-ag"><h3>AI Governance</h3><p>Animazione dello schermo di AI Governance nella sezione Dmood Intelligence. La prima è quella attuale.</p><div class="st-c"><div class="st-ch"><div><h4>Animazione</h4><small>${AGV.length} alternative</small></div><div class="sp"></div><span class="st-tag ${agS?'ok':''}">${agS?'Scelta: '+agS+' · '+esc(AGV[agS-1].n):'Da scegliere'}</span></div>${seg(AGV.map(x=>x.n),agV,agS,'data-ag')}<div class="st-row"><button type="button" class="st-b pr ${agS===agV?'on':''}" data-agpick>${agS===agV?'✓ Scelta':'Scegli la '+agV}</button><button type="button" class="st-b" data-aggo>Vedi nel sito ↗</button></div></div></section>`}
 const P=window.PZ;if(P){h+=`<section class="st-g" id="stg-pz"><h3>Interventi premium</h3><p>Dettagli di design e microinterazioni. Accendili, torna al sito per vederli, poi salva la selezione.</p><div class="st-c"><div class="st-ch"><div><h4>${P.on.size} attivi su 20</h4><small>${P.saved().size?'Salvati: '+[...P.saved()].sort((a,b)=>a-b).join(', '):'Nessuna selezione salvata'}</small></div></div>`;
  PZG.forEach(([g,ns])=>{h+=`<p class="st-sub">${g}</p><div class="st-pz">`+ns.map(n=>`<label class="${P.saved().has(n)?'sv':''}"><b>${n}. ${esc(P.L[n-1][0])}</b><input type="checkbox" data-pz="${n}" ${P.on.has(n)?'checked':''}><span class="st-sw"></span><small>${esc(P.L[n-1][1])}</small></label>`).join('')+`</div>`});
  h+=`<div class="st-row"><button type="button" class="st-b" data-pzall>Tutti</button><button type="button" class="st-b" data-pznone>Nessuno</button><button type="button" class="st-b" data-pzsaved>Solo i salvati</button><button type="button" class="st-b pr" data-pzsave>Salva selezione</button></div></div></section>`}
 inn.innerHTML=h;st.scrollTop=y}
const open=()=>{render();st.classList.add('op');H.classList.add('stl');st.scrollTop=0};
const close=()=>{st.classList.remove('op');H.classList.remove('stl')};
const go=sel=>{close();const el=document.querySelector(sel);if(el)setTimeout(()=>el.scrollIntoView({behavior:'instant',block:'start'}),30)};
fab.onclick=open;st.addEventListener('click',async e=>{const t=e.target.closest('button,a');if(!t)return;
 if(t.matches('[data-close]'))return close();
 if(t.closest('.st-nav')){e.preventDefault();const g=document.querySelector(t.getAttribute('href'));if(g)st.scrollTo({top:g.offsetTop-120,behavior:'smooth'});return}
 if(t.dataset.tc){T.c=t.dataset.tc==='1'?'vd':'nr';saveT();return render()}
 if(t.dataset.ti){T.i=+t.dataset.ti;saveT();return render()}
 if(t.dataset.tt){T.t=+t.dataset.tt-1;saveT();return render()}
 if(t.dataset.td){T.d=t.dataset.td==='2'?1:0;saveT();return render()}
 const c=t.closest('[data-k]');
 if(c&&t.dataset.a){S.show(c.dataset.k,+t.dataset.a);return render()}
 if(c&&t.matches('[data-pick]')){const k=c.dataset.k,a=S.shown(k);await S.save(k,{scelta:S.state[k]?.scelta===a?0:a,nota:c.querySelector('[data-note]').value});return render()}
 if(c&&t.matches('[data-go]'))return go(`.slot[data-s="${c.dataset.k}"]`);
 if(t.dataset.tw!=null&&t.dataset.twi!=null){window.TW.toggle(t.dataset.tw,+t.dataset.twi);t.classList.toggle('d');return}
 if(t.matches('[data-twreset]')){window.TW.reset();return render()}
 if(t.matches('[data-twsave]')){const ok=await window.TW.save();const m=st.querySelector('.st-twok');if(m)m.textContent=ok?'✓ Salvati':'Apri da claude.ai per salvare';return}
 if(t.dataset.ac){acV=+t.dataset.ac;window.acSet&&acSet(acV);return render()}
 if(t.matches('[data-acpick]')){acS=acS===acV?0:acV;render();const d=await dbp;if(d)d.doc('sito-finale/aiconnect').set({scelta:acS,nome:acS?ACV[acS-1].n:'',aggiornato:new Date().toISOString()}).catch(()=>{});return}
 if(t.matches('[data-acgo]'))return go('.scr.acx');
 if(t.dataset.ag){agV=+t.dataset.ag;window.agSet&&agSet(agV);return render()}
 if(t.matches('[data-agpick]')){agS=agS===agV?0:agV;render();const d=await dbp;if(d)d.doc('sito-finale/aigov').set({scelta:agS,nome:agS?AGV[agS-1].n:'',aggiornato:new Date().toISOString()}).catch(()=>{});return}
 if(t.matches('[data-aggo]'))return go('.scr.agx');
 const P=window.PZ;if(!P)return;
 if(t.matches('[data-pzall]')){for(let i=1;i<=20;i++)P.set(i,1);return render()}
 if(t.matches('[data-pznone]')){for(let i=1;i<=20;i++)P.set(i,0);return render()}
 if(t.matches('[data-pzsaved]')){for(let i=1;i<=20;i++)P.set(i,P.saved().has(i)?1:0);return render()}
 if(t.matches('[data-pzsave]')){await P.save();return render()}
});
st.addEventListener('change',e=>{const n=+e.target.dataset.pz;if(n&&window.PZ){PZ.set(n,e.target.checked?1:0);render()}});
st.addEventListener('focusout',e=>{const ta=e.target.closest('[data-note]');if(!ta)return;const k=ta.closest('[data-k]').dataset.k;if(ta.value!==(S.state[k]?.nota||''))S.save(k,{nota:ta.value})});
addEventListener('keydown',e=>{if(e.key==='Escape'&&st.classList.contains('op'))close()});
setTimeout(render,1500);render()})();
"""
