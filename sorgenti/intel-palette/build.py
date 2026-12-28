# 10 palette per la sezione Dmood Intelligence (Fabio, 2026-12-14). Base: vercel-finale/deployed.html (sito pulito).
# Barra in basso: 1-10 per cambiare palette, Mi piace / No / Nota salvati nel db (collection intel-palette-v1).
import os,json
D=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(D,'..','vercel-finale','deployed.html')).read()
P=[ # nome, descrizione, variabili: sezione, card, filetto card, schermo, righe, filetto righe, icona, extra css
 ('Attuale','Verdone, card #12231A, schermi incassati più scuri.',dict(sb='#0E1A12',cb='#12231A',cbd='transparent',sc='#0B1610',it='#162A1E',itb='#203828',ic='#1B3123'),''),
 ('Abisso','Fondo verde quasi nero, card verdone, schermi neri.',dict(sb='#07100A',cb='#0E1A12',cbd='rgba(238,242,234,.06)',sc='#050B07',it='#12221A',itb='#1B3123',ic='#15281C'),''),
 ('Nero e verdone','Fondo grafite come la hero, card verdone.',dict(sb='#0B0C0D',cb='#12231A',cbd='transparent',sc='#0A140D',it='#162A1E',itb='#203828',ic='#1B3123'),''),
 ('Grafite','Tutto grafite neutro, il verde resta solo nel lime.',dict(sb='#121314',cb='#1A1C1E',cbd='transparent',sc='#0E0F10',it='#222427',itb='#2C2F32',ic='#26292C'),''),
 ('Filetto','Card dello stesso verdone del fondo, separate solo da un filetto.',dict(sb='#0E1A12',cb='#0E1A12',cbd='rgba(238,242,234,.12)',sc='#12231A',it='#18301F',itb='#22402B',ic='#18301F'),''),
 ('Inverso','Fondo verdone più chiaro, card più scure del fondo.',dict(sb='#163021',cb='#0C1A11',cbd='transparent',sc='#12271A',it='#1A3524',itb='#24452F',ic='#163021'),''),
 ('Bosco','Verdi più saturi e profondi.',dict(sb='#0A1F12',cb='#0F2D1A',cbd='transparent',sc='#07170D',it='#123822',itb='#1A4A2C',ic='#14402A'),''),
 ('Sfumato','Fondo che scurisce verso il basso, card con leggero gradiente.',dict(sb='linear-gradient(#12291A,#060E09)',cb='linear-gradient(160deg,#16301F,#0C1A11)',cbd='transparent',sc='#08120C',it='#152A1D',itb='#1F3A28',ic='#1C3826'),''),
 ('Luce lime','Card scure con un bagliore lime appena accennato nell\'angolo.',dict(sb='#0B0C0D',cb='radial-gradient(120% 80% at 100% 0%,rgba(142,255,1,.10),transparent 55%),#111412',cbd='rgba(142,255,1,.10)',sc='#0A0C0B',it='#171B18',itb='#232925',ic='#1A1F1B'),''),
 ('Aurora','Verdone con un alone verde-lime dietro le card.',dict(sb='#0B140E',cb='rgba(18,35,26,.92)',cbd='rgba(238,242,234,.07)',sc='#08110B',it='#162A1E',itb='#203828',ic='#1B3123'),
  'body.vd section.ic4s.pal[data-p="10"]{overflow:hidden}body.vd section.ic4s.pal[data-p="10"]::before{content:"";position:absolute;width:70vw;height:70vw;left:15vw;top:30%;border-radius:50%;background:radial-gradient(circle,rgba(142,255,1,.16),rgba(46,125,58,.22) 40%,transparent 70%);filter:blur(80px);pointer-events:none}body.vd section.ic4s.pal[data-p="10"]>.w{position:relative;z-index:1}'),
]
css='''
body.vd section.ic4s.pal{background:var(--sb)!important}
body.vd section.ic4s.pal .dk2 .cd{background:var(--cb)!important;box-shadow:inset 0 0 0 1px var(--cbd)!important}
body.vd section.ic4s.pal .dk2 .scr{background:var(--sc)!important}
body.vd section.ic4s.pal .dk2 :is(.stp,.ev,.ho,.agm,.frow){background:var(--it)!important;border-color:var(--itb)!important}
body.vd section.ic4s.pal .dk2 :is(.ho u,.br div,.fh .nb){background:var(--itb)!important}
body.vd section.ic4s.pal .dk2 .cd .ic,body.vd section.ic4s.pal .hd .ic{background:var(--ic)!important}
body.vd section.ic4s.pal .dk2 .fp{border-color:var(--itb)}
'''
for i,(n,d,v,x) in enumerate(P,1):
    css+='body.vd section.ic4s.pal[data-p="%d"]{%s}'%(i,';'.join('--%s:%s'%kv for kv in v.items()))+x+'\n'
css+='''
.pb{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:90;width:min(900px,calc(100vw - 20px));background:rgba(11,12,13,.92);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:10px;display:flex;flex-direction:column;gap:8px;color:#F1F1EF;font:500 15px/1.3 "Hanken Grotesk",system-ui,sans-serif}
.pb .top{display:flex;gap:10px;align-items:center;justify-content:space-between}
.pb .nm{padding:0 6px;min-width:0}.pb .nm b{display:block}.pb .nm small{color:#9A9C99;font-size:13px}
.pb button{all:unset;cursor:pointer;border-radius:99px;padding:9px 13px;background:rgba(241,241,239,.08);font-weight:600;text-align:center;white-space:nowrap}
.pb button:focus-visible{outline:2px solid #8EFF01;outline-offset:2px}
.pb .nums{display:grid;grid-template-columns:repeat(10,1fr);gap:4px}.pb .nums button{padding:8px 0;position:relative}
.pb .nums button.on{background:#F1F1EF;color:#0B0C0D}
.pb .nums button.lk::after{content:"";position:absolute;top:4px;right:6px;width:6px;height:6px;border-radius:50%;background:#8EFF01}
.pb .nums button.no{opacity:.45}
.pb .ac{display:flex;gap:6px;flex:none}.pb .ac .on[data-vv=like]{background:#8EFF01;color:#0B0C0D}.pb .ac .on[data-vv=no]{background:#F1F1EF;color:#0B0C0D}
.pb textarea{display:none;background:rgba(241,241,239,.08);border:1px solid rgba(255,255,255,.14);border-radius:14px;color:#F1F1EF;font:inherit;font-size:16px;padding:10px 12px;resize:none}.pb.nt textarea{display:block}
.pb .st{font-size:12px;color:#9A9C99;padding:0 6px}
@media(max-width:700px){.pb .top{flex-wrap:wrap}.pb .ac{width:100%}.pb .ac button{flex:1}}
footer.foot{padding-bottom:220px}
'''
META=[[n,d] for n,d,v,x in P]
bar='''<div class="pb" id="pb"><div class="top"><div class="nm"><b></b><small></small></div><div class="ac"><button type="button" data-vv="like">Mi piace</button><button type="button" data-vv="no">No</button><button type="button" class="ntb">Nota</button></div></div><div class="nums">%s</div><textarea rows="2" placeholder="Nota su questa palette (facoltativa)"></textarea><div class="st"></div></div>'''%''.join('<button type="button" data-n="%d">%d</button>'%(i,i) for i in range(1,11))
js='''<script>{const META=%s;const sec=document.querySelector('section.ic4s');sec.classList.add('pal');
const pb=document.getElementById('pb'),nb=pb.querySelector('.nm b'),ns=pb.querySelector('.nm small'),ta=pb.querySelector('textarea'),st=pb.querySelector('.st');
const state={};let db=null,cur=1,busy=false;
const paint=()=>{const d=state['p'+cur];pb.querySelectorAll('[data-vv]').forEach(b=>b.classList.toggle('on',d?.verdetto===b.dataset.vv));
 pb.querySelectorAll('.nums button').forEach(b=>{const s=state['p'+b.dataset.n];b.classList.toggle('on',+b.dataset.n===cur);b.classList.toggle('lk',s?.verdetto==='like');b.classList.toggle('no',s?.verdetto==='no')});
 if(document.activeElement!==ta)ta.value=d?.nota||'';const v=Object.values(state),l=v.filter(x=>x.verdetto==='like').length,n=v.filter(x=>x.verdetto==='no').length;
 st.textContent=db?`${l} mi piace · ${n} no · ${META.length-l-n} da votare`:(st.dataset.msg||'Caricamento dei voti…')};
const go=n=>{cur=n;sec.dataset.p=n;nb.textContent=`${n} di 10 · ${META[n-1][0]}`;ns.textContent=META[n-1][1];paint()};
pb.querySelectorAll('.nums button').forEach(b=>b.onclick=()=>go(+b.dataset.n));
addEventListener('keydown',e=>{if(e.target===ta)return;if(e.key==='ArrowRight')go(cur%%10+1);if(e.key==='ArrowLeft')go((cur+8)%%10+1)});
pb.querySelector('.ntb').onclick=()=>{pb.classList.toggle('nt');if(pb.classList.contains('nt'))ta.focus()};
const save=async patch=>{if(!db){st.textContent='Apri la pagina da claude.ai, con il tuo account, per votare';return}if(busy)return;busy=true;const id='p'+cur;
 const next={...(state[id]||{}),...patch,nota:ta.value,numero:cur,nome:META[cur-1][0],aggiornato:new Date().toISOString()};
 try{await db.doc('intel-palette-v1/'+id).set(next);state[id]=next;paint()}catch(e){st.textContent='Non salvato, riprova'}finally{busy=false}};
pb.querySelectorAll('[data-vv]').forEach(b=>b.onclick=()=>save({verdetto:state['p'+cur]?.verdetto===b.dataset.vv?'':b.dataset.vv}));
ta.addEventListener('blur',()=>{if(ta.value!==(state['p'+cur]?.nota||''))save({})});
go(1);
addEventListener('load',()=>setTimeout(()=>{sec.querySelectorAll('.rv').forEach(r=>r.classList.add('in'));sec.scrollIntoView({behavior:'instant'})},300));
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(META.map((_,i)=>db.doc('intel-palette-v1/p'+(i+1)).get().catch(()=>null)));all.forEach((sn,i)=>{if(sn&&sn.exists)state['p'+(i+1)]=sn.data()});}catch(e){db=null;st.dataset.msg='Apri la pagina da claude.ai, con il tuo account, per votare'}paint()})();}</script>'''%json.dumps(META,ensure_ascii=False)
s=s.replace('<title>Dmood · AI First</title>','<title>Dmood · 10 palette per Dmood Intelligence</title><meta name="claude:search" content="Dieci palette di colore per la sezione Dmood Intelligence della homepage Dmood, dentro il sito completo; si cambiano e si votano dalla barra in basso.">')
s=s.replace('</body></html>','<style>'+css+'</style>'+bar+js+'</body></html>')
open(os.path.join(D,'index.html'),'w').write(s);print(len(s))
