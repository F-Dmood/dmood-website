# 6 layout interni delle card di Dmood Intelligence (Fabio, 2026-12-14): palette 5 «Filetto», meno elementi per card.
# Base: vercel-finale/deployed.html. Barra 1-6 con voti, db intel-layout-v1.
import os,re,json
D=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(D,'..','vercel-finale','deployed.html')).read()
i=s.index('<section class="sec night ic4s">');j=s.index('</section>',i)+len('</section>')
sec=s[i:j]
C=[]
for a in re.findall(r'<article class="cd rv">(.*?)</article>',sec,re.S):
    C.append(dict(ic=re.search(r'(<span class="ic ">.*?</span>)',a).group(1),h=re.search(r'<h3>(.*?)</h3>',a).group(1),
      ld=re.search(r'<p class="ldl">(.*?)</p>',a).group(1),tx=re.search(r'<p class="txt s">(.*?)</p>',a).group(1),
      bl=re.findall(r'<li>(.*?)</li>',a),scr=a[a.index('<div class="scr">'):]))
ARR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
PLUS='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
def cards(f,cls=''):
    return '<div class="c2 blk ma lt dk2 %s">'%cls+''.join('<article class="cd rv">%s</article>'%f(c,k) for k,c in enumerate(C))+'</div>'
V=[
 ('Essenziale','Icona e nome, una frase, schermo. Dettagli in un tasto rotondo.',
  lambda c,k:f'<div class="cdh"><div class="cdn">{c["ic"]}<h3>{c["h"]}</h3></div><a class="rb" href="#" aria-label="Dettagli su {c["h"]}">{ARR}</a></div><p class="one">{c["ld"]}</p>{c["scr"]}','v1'),
 ('Nome e frase','Nome e frase sulla stessa riga, in due toni. Il resto è lo schermo.',
  lambda c,k:f'<div class="cdh"><p class="nl"><b>{c["h"]}.</b> {c["ld"]}</p><a class="rb" href="#" aria-label="Dettagli su {c["h"]}">{PLUS}</a></div>{c["scr"]}','v2'),
 ('Schermo sopra','Prima lo schermo, sotto nome, frase e «Scopri di più».',
  lambda c,k:f'{c["scr"]}<div class="foot2"><div class="cdn">{c["ic"]}<h3>{c["h"]}</h3></div><p class="one">{c["ld"]}</p><a class="tl" href="#">Scopri di più {ARR}</a></div>','v3'),
 ('Numero','Indice 01-04 al posto dell\'icona, nome grande, frase.',
  lambda c,k:f'<div class="cdh"><span class="idx">0{k+1}</span><a class="rb" href="#" aria-label="Dettagli su {c["h"]}">{ARR}</a></div><h3 class="big">{c["h"]}</h3><p class="one">{c["ld"]}</p>{c["scr"]}','v4'),
 ('Orizzontale','Una card per riga: testo a sinistra con tre punti brevi, schermo a destra.',
  lambda c,k:f'<div class="side">{c["ic"]}<h3>{c["h"]}</h3><p class="one">{c["ld"]}</p><ul class="pts">{"".join("<li>%s</li>"%b for b in c["bl"])}</ul><a class="tl" href="#">Scopri di più {ARR}</a></div>{c["scr"]}','v5'),
 ('Etichette','Nome, frase e tre etichette brevi al posto dell\'elenco puntato.',
  lambda c,k:f'<div class="cdh"><div class="cdn">{c["ic"]}<h3>{c["h"]}</h3></div><a class="rb" href="#" aria-label="Dettagli su {c["h"]}">{ARR}</a></div><p class="one">{c["ld"]}</p><div class="tags">{"".join("<span>%s</span>"%b for b in c["bl"])}</div>{c["scr"]}','v6'),
]
# etichette più corte per la 6
SHORT=[['AI Modules di base e su misura','Sistemi e dati aziendali','Ruoli e permessi'],['Monitoraggio continuo','Anomalie','Azioni concordate'],['Attività tra uffici','Dipendenze','Processi senza blocchi'],['Accessi per ruolo','Costi per reparto e provider','Regole sui dati']]
for k,c in enumerate(C): c['tags']=SHORT[k]
V[5]=(V[5][0],V[5][1],lambda c,k:f'<div class="cdh"><div class="cdn">{c["ic"]}<h3>{c["h"]}</h3></div><a class="rb" href="#" aria-label="Dettagli su {c["h"]}">{ARR}</a></div><p class="one">{c["ld"]}</p><div class="tags">{"".join("<span>%s</span>"%b for b in c["tags"])}</div>{c["scr"]}','v6')
c2=re.search(r'<div class="c2 blk ma lt dk2">.*</div>(?=</div></section>)',sec,re.S).group(0)
secs=''.join(sec.replace('<section class="sec night ic4s">','<section class="sec night ic4s pal vr%s" data-p="5" data-v="%d">'%(' on' if n==1 else '',n)).replace(c2,cards(f,cls)) for n,(nm,ds,f,cls) in enumerate(V,1))
s=s[:i]+secs+s[j:]
css='''
body.vd section.ic4s.pal{--sb:#0E1A12;--cb:#0E1A12;--cbd:rgba(238,242,234,.12);--sc:#12231A;--it:#18301F;--itb:#22402B;--ic:#18301F;background:var(--sb)!important}
body.vd section.ic4s.pal .dk2 .cd{background:var(--cb)!important;box-shadow:inset 0 0 0 1px var(--cbd)!important}
body.vd section.ic4s.pal .dk2 .scr{background:var(--sc)!important}
body.vd section.ic4s.pal .dk2 :is(.stp,.ev,.ho,.agm,.frow){background:var(--it)!important;border-color:var(--itb)!important}
body.vd section.ic4s.pal .dk2 :is(.ho u,.br div,.fh .nb){background:var(--itb)!important}
body.vd section.ic4s.pal .dk2 .cd .ic{background:var(--ic)!important}
body.vd section.ic4s.pal .dk2 .fp{border-color:var(--itb)}
.vr{display:none}.vr.on{display:block}
.rb{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;border:1px solid rgba(238,242,234,.2);flex:none}.rb svg{width:16px;height:16px}.rb:hover{border-color:var(--lime);color:var(--lime)}
.cd .one{margin:0 0 28px;font-size:clamp(19px,1.5vw,23px);font-weight:500;letter-spacing:-.02em;line-height:1.3;color:#A3B5A6;max-width:22em}
.tl{display:inline-flex;align-items:center;gap:8px;font-size:15px;font-weight:600}.tl svg{width:14px;height:14px}.tl:hover{color:var(--lime)}
.v2 .cdh{align-items:flex-start;margin-bottom:32px}
.v2 .nl{margin:0;font-size:clamp(24px,2.2vw,34px);font-weight:600;letter-spacing:-.035em;line-height:1.15;color:#A3B5A6;max-width:16em}.v2 .nl b{color:#EEF2EA;font-weight:600}
.v3 .cd{padding-top:clamp(20px,2vw,28px)}
.v3 .cd .scr{margin-top:0;border-radius:22px;order:0}
.v3 .foot2{padding:28px 0 clamp(28px,3vw,40px)}.v3 .foot2 .cdn{margin-bottom:12px}.v3 .foot2 .one{margin-bottom:18px}
.v4 .idx{font-size:15px;font-weight:600;color:#7E9C85;letter-spacing:.04em}
.v4 h3.big{font-size:clamp(36px,3.6vw,56px);letter-spacing:-.055em;margin:6px 0 14px}
.v5.c2{grid-template-columns:1fr}
.v5 .cd{display:grid;grid-template-columns:5fr 7fr;gap:clamp(28px,4vw,64px);min-height:520px!important;padding:clamp(28px,3vw,48px)}
.v5 .side{display:flex;flex-direction:column;align-items:flex-start}.v5 .side .ic{margin-bottom:24px}.v5 .side h3{font-size:clamp(30px,3vw,44px);letter-spacing:-.05em;margin-bottom:12px}
.pts{list-style:none;margin:0 0 28px;padding:0;display:flex;flex-direction:column;gap:8px;color:#A3B5A6;font-size:clamp(16px,1.15vw,18px)}.pts li{display:flex;gap:12px;align-items:baseline}.pts li::before{content:"";flex:none;width:7px;height:7px;border:1.5px solid currentColor;border-radius:50%;transform:translateY(-1px)}.v5 .side .tl{margin-top:auto}
.v5 .cd .scr{margin:0;border-radius:22px;width:100%;max-width:none}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin:-12px 0 28px}.tags span{font-size:13px;font-weight:600;padding:7px 12px;border-radius:99px;border:1px solid rgba(238,242,234,.14);color:#A3B5A6}
@media(max-width:860px){.v5 .cd{grid-template-columns:1fr;min-height:0!important}.v5 .cd .scr{min-height:430px}.v2 .nl{font-size:24px}.v4 h3.big{font-size:38px}}
.pb{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:90;width:min(860px,calc(100vw - 20px));background:rgba(11,12,13,.92);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:10px;display:flex;flex-direction:column;gap:8px;color:#F1F1EF;font:500 15px/1.3 "Hanken Grotesk",system-ui,sans-serif}
.pb .top{display:flex;gap:10px;align-items:center;justify-content:space-between}
.pb .nm{padding:0 6px;min-width:0}.pb .nm b{display:block}.pb .nm small{color:#9A9C99;font-size:13px}
.pb button{all:unset;cursor:pointer;border-radius:99px;padding:9px 13px;background:rgba(241,241,239,.08);font-weight:600;text-align:center;white-space:nowrap}
.pb button:focus-visible{outline:2px solid #8EFF01;outline-offset:2px}
.pb .nums{display:grid;grid-template-columns:repeat(6,1fr);gap:4px}.pb .nums button{padding:8px 0;position:relative}
.pb .nums button.on{background:#F1F1EF;color:#0B0C0D}
.pb .nums button.lk::after{content:"";position:absolute;top:4px;right:8px;width:6px;height:6px;border-radius:50%;background:#8EFF01}
.pb .nums button.no{opacity:.45}
.pb .ac{display:flex;gap:6px;flex:none}.pb .ac .on[data-vv=like]{background:#8EFF01;color:#0B0C0D}.pb .ac .on[data-vv=no]{background:#F1F1EF;color:#0B0C0D}
.pb textarea{display:none;background:rgba(241,241,239,.08);border:1px solid rgba(255,255,255,.14);border-radius:14px;color:#F1F1EF;font:inherit;font-size:16px;padding:10px 12px;resize:none}.pb.nt textarea{display:block}
.pb .st{font-size:12px;color:#9A9C99;padding:0 6px}
@media(max-width:700px){.pb .top{flex-wrap:wrap}.pb .ac{width:100%}.pb .ac button{flex:1}}
footer.foot{padding-bottom:220px}
'''
META=[[n,d] for n,d,f,c in V]
N=len(V)
bar='<div class="pb" id="pb"><div class="top"><div class="nm"><b></b><small></small></div><div class="ac"><button type="button" data-vv="like">Mi piace</button><button type="button" data-vv="no">No</button><button type="button" class="ntb">Nota</button></div></div><div class="nums">%s</div><textarea rows="2" placeholder="Nota su questo layout (facoltativa)"></textarea><div class="st"></div></div>'%''.join('<button type="button" data-n="%d">%d</button>'%(k,k) for k in range(1,N+1))
js='''<script>{const META=%s,N=META.length,COL='intel-layout-v1';const secs=[...document.querySelectorAll('section.vr')];
const pb=document.getElementById('pb'),nb=pb.querySelector('.nm b'),ns=pb.querySelector('.nm small'),ta=pb.querySelector('textarea'),st=pb.querySelector('.st');
const state={};let db=null,cur=1,busy=false;
const paint=()=>{const d=state['l'+cur];pb.querySelectorAll('[data-vv]').forEach(b=>b.classList.toggle('on',d?.verdetto===b.dataset.vv));
 pb.querySelectorAll('.nums button').forEach(b=>{const s=state['l'+b.dataset.n];b.classList.toggle('on',+b.dataset.n===cur);b.classList.toggle('lk',s?.verdetto==='like');b.classList.toggle('no',s?.verdetto==='no')});
 if(document.activeElement!==ta)ta.value=d?.nota||'';const v=Object.values(state),l=v.filter(x=>x.verdetto==='like').length,n=v.filter(x=>x.verdetto==='no').length;
 st.textContent=db?`${l} mi piace · ${n} no · ${N-l-n} da votare`:(st.dataset.msg||'Caricamento dei voti…')};
const go=n=>{cur=n;secs.forEach(x=>x.classList.toggle('on',+x.dataset.v===n));const s=secs[n-1];s.querySelectorAll('.rv').forEach(r=>r.classList.add('in'));
 nb.textContent=`${n} di ${N} · ${META[n-1][0]}`;ns.textContent=META[n-1][1];paint()};
pb.querySelectorAll('.nums button').forEach(b=>b.onclick=()=>{const y=secs[cur-1].getBoundingClientRect().top;go(+b.dataset.n);const y2=secs[cur-1].getBoundingClientRect().top;scrollBy(0,y2-y)});
pb.querySelector('.ntb').onclick=()=>{pb.classList.toggle('nt');if(pb.classList.contains('nt'))ta.focus()};
const save=async patch=>{if(!db){st.textContent='Apri la pagina da claude.ai, con il tuo account, per votare';return}if(busy)return;busy=true;const id='l'+cur;
 const next={...(state[id]||{}),...patch,nota:ta.value,numero:cur,nome:META[cur-1][0],aggiornato:new Date().toISOString()};
 try{await db.doc(COL+'/'+id).set(next);state[id]=next;paint()}catch(e){st.textContent='Non salvato, riprova'}finally{busy=false}};
pb.querySelectorAll('[data-vv]').forEach(b=>b.onclick=()=>save({verdetto:state['l'+cur]?.verdetto===b.dataset.vv?'':b.dataset.vv}));
ta.addEventListener('blur',()=>{if(ta.value!==(state['l'+cur]?.nota||''))save({})});
go(1);addEventListener('load',()=>setTimeout(()=>secs[0].scrollIntoView({behavior:'instant'}),300));
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(META.map((_,i)=>db.doc(COL+'/l'+(i+1)).get().catch(()=>null)));all.forEach((sn,i)=>{if(sn&&sn.exists)state['l'+(i+1)]=sn.data()});}catch(e){db=null;st.dataset.msg='Apri la pagina da claude.ai, con il tuo account, per votare'}paint()})();}</script>'''%json.dumps(META,ensure_ascii=False)
s=s.replace('<title>Dmood · AI First</title>','<title>Dmood · Layout delle card di Dmood Intelligence</title><meta name="claude:search" content="Sei layout interni per le card di Dmood Intelligence (My Agent, AI Flow, AI Connect, AI Governance) nella homepage Dmood, palette Filetto; si confrontano e si votano dalla barra in basso.">')
s=s.replace('</body></html>','<style>'+css+'</style>'+bar+js+'</body></html>')
open(os.path.join(D,'index.html'),'w').write(s);print(len(s),len(C))
