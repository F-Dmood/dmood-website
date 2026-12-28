import json,html
HERO=('Guidiamo le organizzazioni verso il modello <em>AI First.</em>',
 "Installiamo l'infrastruttura di intelligenza artificiale, formiamo le persone a usarla e restiamo accanto all'azienda quando il modello è a regime.")
LAB='1 · Il modello'
V=[]
def pts(items,cls='pts'):
    return f'<div class="{cls}">'+''.join(f'<div class="pt"><h3>{a}</h3><p>{b}</p></div>' for a,b in items)+'</div>'
# 1
V.append(("Definizione diretta","Asciutta, alla Apple: una definizione con verbo, tre punti brevi, un raccordo verso i benefici.",
 "AI First significa usare l'AI in ogni processo dell'azienda.",
 "Il primo passo è chiarire il modello verso cui guidiamo le organizzazioni. L'AI lavora nelle attività di ogni ruolo e nei passaggi tra le funzioni, compresi i processi critici.",
 pts([("In ogni attività.","Ogni ruolo lavora con un assistente che conosce documenti, regole e attività dell'azienda."),
      ("Tra le funzioni.","L'AI collega dipartimenti e unit e porta avanti i passaggi tra loro."),
      ("Con regole chiare.","Dati protetti, accessi governati e modelli scelti dall'azienda: per questo l'AI può entrare anche nei processi critici.")]),
 "Su questi due livelli, le attività e i passaggi tra le funzioni, si misurano i benefici."))
# 2
V.append(("Domanda e risposta","Il lettore fa le domande di un executive e il copy risponde. Tono più vicino a una conversazione.",
 "Che cosa significa, in concreto, essere AI First?",
 "Significa che l'intelligenza artificiale diventa parte stabile del modo in cui l'azienda lavora. Entra in ogni processo, compresi quelli critici, e affianca ogni ruolo.",
 '<div class="qa">'+''.join(f'<div class="q"><h3>{a}</h3><p>{b}</p></div>' for a,b in [
  ("Dove interviene?","In due punti: nelle attività di ogni persona e nei passaggi tra le funzioni, dove si concentra il lavoro di coordinamento."),
  ("Anche nei processi critici?","Sì, perché i dati restano all'azienda, gli accessi sono governati e i modelli si scelgono processo per processo."),
  ("Chi guida il cambiamento?","Le persone. L'AI svolge il lavoro operativo e di raccordo, l'organizzazione decide dove e come usarla.")])+'</div>',
 "La domanda successiva è che cosa ottiene l'organizzazione."))
# 3
V.append(("Da… a…","Racconta il modello come un passaggio: da dove parte oggi l'azienda e dove arriva. Tre righe di confronto.",
 "Dall'AI come strumento all'AI come modo di lavorare.",
 "In molte aziende l'AI è già presente, in modo sparso: alcune persone, alcuni strumenti. Il modello AI First la porta in ogni processo, con regole comuni a tutta l'organizzazione.",
 '<div class="da"><div class="dh"><span>Oggi</span><span>Con il modello AI First</span></div>'+''.join(f'<div class="dr"><p class="o">{a}</p><p class="n">{b}</p></div>' for a,b in [
  ("Uso individuale, affidato all'iniziativa di ciascuno.","Uso in ogni ruolo e in ogni reparto."),
  ("Singole attività più veloci.","Processi collegati tra le funzioni."),
  ("Strumenti scelti persona per persona.","Un'infrastruttura governata dall'azienda.")])+'</div>',
 "Questo passaggio cambia i risultati su due livelli."))
# 4
V.append(("Esempio concreto","Spiega il modello con un caso: una richiesta che attraversa tre funzioni. Il lettore vede l'AI al lavoro prima della definizione.",
 "AI First è un'azienda in cui l'AI lavora in ogni processo.",
 "Un esempio rende l'idea. Un cliente chiede una modifica al proprio contratto, e la richiesta attraversa tre funzioni.",
 '<ol class="ex">'+''.join(f'<li><span>{a}</span><p>{b}</p></li>' for a,b in [
  ("Commerciale","L'AI legge la richiesta, la classifica e prepara una prima risposta per il referente."),
  ("Legale","L'AI prepara il passaggio con documenti e storico del cliente, e lo segue fino alla chiusura."),
  ("Direzione","L'AI aggiorna gestionale e report: lo stato della richiesta è sempre visibile.")])+'</ol><p class="cl">In ogni passaggio le persone decidono. L\'AI svolge il lavoro operativo e tiene insieme le funzioni: questo è il modello AI First.</p>',
 "Da qui nascono i benefici, nelle attività e tra i dipartimenti."))
# 5
V.append(("Tre principi","Tono più istituzionale: il modello definito da tre principi numerati, come un piccolo manifesto sobrio.",
 "Il modello AI First si regge su tre principi.",
 "Per guidare un'organizzazione verso il modello, prima serve definirlo. Lo facciamo con tre principi.",
 '<div class="pr">'+''.join(f'<div class="p"><span>0{i+1}</span><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate([
  ("L'AI è in ogni processo.","Dalle attività del singolo ruolo ai passaggi tra i dipartimenti, compresi i processi critici."),
  ("Le persone guidano.","L'AI svolge il lavoro operativo e di raccordo; le persone decidono, verificano e migliorano."),
  ("L'azienda governa.","Dati, regole e modelli restano sotto il controllo dell'azienda, qualunque sia il provider.")]))+'</div>',
 "Applicati insieme, i tre principi producono benefici su due livelli."))
META=[[n,d] for n,d,*_ in V]
secs=''.join(f'<div class="vr{" on" if i==0 else ""}"><section class="s2"><p class="lab">{LAB}</p><h2>{t}</h2><p class="lead">{l}</p>{b}<p class="rac"><span>Raccordo</span>{r}</p></section></div>' for i,(n,d,t,l,b,r) in enumerate(V))
CSS=r"""
*{box-sizing:border-box}body{margin:0;background:#F4F4F2;color:#141414;font:400 18px/1.55 "Hanken Grotesk",system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased;padding-bottom:220px}
.wf{font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#8A8A86}
.w{max-width:1120px;margin:0 auto;padding:0 clamp(20px,5vw,64px)}
.top{display:flex;justify-content:space-between;align-items:center;padding:18px 0}
.hero{background:#2B2B2B;color:#F2F2F0;padding:clamp(40px,8vw,110px) 0 clamp(56px,9vw,130px)}
.hero .ph{display:flex;gap:10px;align-items:center;margin-bottom:clamp(48px,8vw,110px)}.hero .ph i{width:96px;height:14px;border-radius:4px;background:#555}.hero .ph b{flex:1}.hero .ph i.s{width:60px}
h1{font-size:clamp(38px,6vw,76px);line-height:1.02;letter-spacing:-.045em;font-weight:600;margin:0 0 24px;max-width:13em}
h1 em,h2 em{font-style:normal;text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:6px}
.hero p{font-size:clamp(18px,1.6vw,22px);max-width:34em;color:#CFCFCB;margin:0 0 36px}
.btn{display:inline-block;background:#E4E4E0;color:#141414;border-radius:99px;padding:14px 22px;font-weight:600;font-size:16px}
.s2{background:#fff;margin:clamp(20px,3vw,32px) auto 0;max-width:1120px;border-radius:24px;padding:clamp(32px,6vw,88px) clamp(20px,5vw,64px)}
.lab{font-size:14px;font-weight:600;color:#6E6E6A;margin:0 0 16px}
h2{font-size:clamp(32px,4.4vw,60px);line-height:1.05;letter-spacing:-.04em;font-weight:600;margin:0 0 22px;max-width:15em}
.lead{font-size:clamp(19px,1.7vw,23px);max-width:36em;margin:0 0 clamp(36px,5vw,60px);color:#333}
h3{font-size:clamp(21px,1.9vw,26px);line-height:1.15;letter-spacing:-.02em;font-weight:600;margin:0 0 8px}
.pts,.pr{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.pt,.p{border-top:2px solid #141414;padding-top:20px}.pt p,.p p,.q p{margin:0;color:#444}
.p span{display:block;font-size:clamp(40px,4vw,56px);font-weight:600;letter-spacing:-.05em;line-height:1;margin-bottom:18px;color:#BDBDB8}
.qa .q{display:grid;grid-template-columns:1fr 1.6fr;gap:24px;border-top:1px solid #DDD;padding:22px 0}.qa .q:last-child{border-bottom:1px solid #DDD}
.da .dh,.da .dr{display:grid;grid-template-columns:1fr 1fr;gap:24px}.da .dh{font-size:14px;font-weight:600;color:#6E6E6A;padding-bottom:12px}.da .dr{border-top:1px solid #DDD;padding:20px 0}.da .dr:last-child{border-bottom:1px solid #DDD}.da .o{margin:0;color:#8A8A86}.da .n{margin:0;font-size:clamp(20px,1.8vw,24px);font-weight:600;letter-spacing:-.02em;line-height:1.2}
.ex{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;counter-reset:e}.ex li{background:#F4F4F2;border-radius:18px;padding:24px;counter-increment:e}.ex li:before{content:counter(e);display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#141414;color:#fff;font-size:14px;font-weight:600;margin-bottom:28px}.ex span{display:block;font-weight:600;font-size:15px;color:#6E6E6A;margin-bottom:6px}.ex p{margin:0}
.cl{font-size:clamp(20px,1.8vw,24px);font-weight:600;letter-spacing:-.02em;line-height:1.3;max-width:30em;margin:36px 0 0}
.rac{margin:clamp(40px,6vw,72px) 0 0;padding:18px 20px;border:1.5px dashed #C9C9C4;border-radius:16px;color:#333}.rac span{display:block;font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#8A8A86;margin-bottom:4px}
.next{max-width:1120px;margin:20px auto 0;border-radius:24px;border:1.5px dashed #C9C9C4;padding:32px clamp(20px,5vw,64px);color:#8A8A86}.next b{display:block;color:#6E6E6A;font-size:14px;margin-bottom:6px}
.vr{display:none}.vr.on{display:block}
.vb{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:80;width:min(760px,calc(100vw - 20px));background:rgba(20,20,20,.92);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border-radius:22px;color:#F2F2F0;font-size:15px;padding:10px;display:grid;grid-template-columns:auto 1fr auto;gap:8px;align-items:center;box-shadow:0 14px 40px rgba(0,0,0,.3)}
.vb button{all:unset;cursor:pointer;border-radius:99px;padding:10px 14px;background:rgba(255,255,255,.1);font-weight:600;font-size:15px;text-align:center;white-space:nowrap}
.vb button.on{background:#8EFF01;color:#0E1A12}.vb .nm{padding:0 6px;line-height:1.25;overflow:hidden}.vb .nm b{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.vb .nm small{color:#A8A8A4;font-size:13px}
.vb .ar,.vb .vt{display:flex;gap:6px}.vb .ds{grid-column:1/-1;font-size:13px;color:#BDBDB8;margin:0;padding:0 6px}
.vb textarea{grid-column:1/-1;display:none;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:14px;color:#fff;font:inherit;padding:10px 12px;resize:none}.vb.nt textarea{display:block}
@media(max-width:820px){.pts,.pr,.ex,.qa .q,.da .dh,.da .dr{grid-template-columns:1fr}.qa .q,.da .dr{gap:6px}.da .dh{display:none}.da .o:before{content:"Oggi · ";font-weight:600}.vb{grid-template-columns:auto 1fr}.vb .vt{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr 1fr}.s2{border-radius:18px;margin-left:10px;margin-right:10px}.next{margin-left:10px;margin-right:10px}}
"""
JS=r"""
const META=__META__;const vrs=[...document.querySelectorAll('.vr')];let cur=1,db=null,busy=false;const state={};
const vb=document.getElementById('vb'),nm=vb.querySelector('.nm b'),st=vb.querySelector('small'),ds=vb.querySelector('.ds'),ta=vb.querySelector('textarea');
const paint=()=>{const d=state['h'+cur];vb.querySelectorAll('[data-vv]').forEach(b=>b.classList.toggle('on',d?.verdetto===b.dataset.vv));ta.value=d?.nota||'';
 const v=Object.values(state),l=v.filter(x=>x.verdetto==='like').length,n=v.filter(x=>x.verdetto==='no').length;
 st.textContent=db?`${cur} di ${META.length} · ${l} mi piace · ${n} no`:(st.dataset.msg||`${cur} di ${META.length}`)};
const go=i=>{cur=(i+META.length-1)%META.length+1;vrs.forEach((v,k)=>v.classList.toggle('on',k===cur-1));nm.textContent=cur+'. '+META[cur-1][0];ds.textContent=META[cur-1][1];paint()};
vb.querySelector('.pv').onclick=()=>{go(cur-1);document.getElementById('s2').scrollIntoView({behavior:'instant'})};
vb.querySelector('.nx').onclick=()=>{go(cur+1);document.getElementById('s2').scrollIntoView({behavior:'instant'})};
vb.querySelector('.ntb').onclick=()=>{vb.classList.toggle('nt');if(vb.classList.contains('nt'))ta.focus()};
const save=async patch=>{if(!db){st.textContent='Apri la pagina da claude.ai, con il tuo account, per votare';return}if(busy)return;busy=true;const id='h'+cur;
 const next={...(state[id]||{}),...patch,nota:ta.value,numero:cur,nome:META[cur-1][0],aggiornato:new Date().toISOString()};
 try{await db.doc('copy-modello-v1/'+id).set(next);state[id]=next;paint()}catch(e){st.textContent='Non salvato, riprova'}finally{busy=false}};
vb.querySelectorAll('[data-vv]').forEach(b=>b.onclick=()=>save({verdetto:state['h'+cur]?.verdetto===b.dataset.vv?'':b.dataset.vv}));
ta.addEventListener('blur',()=>{if(ta.value!==(state['h'+cur]?.nota||''))save({})});
go(1);
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(META.map((_,i)=>db.doc('copy-modello-v1/h'+(i+1)).get().catch(()=>null)));all.forEach((sn,i)=>{if(sn&&sn.exists)state['h'+(i+1)]=sn.data()});}catch(e){db=null;st.dataset.msg='Apri la pagina da claude.ai, con il tuo account, per votare'}paint()})();
""".replace('__META__',json.dumps(META,ensure_ascii=False))
page=f'''<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dmood · copy della sezione Il modello, cinque versioni</title>
<meta name="claude:search" content="Pagina di lettura in stile wireframe: cinque versioni del copy della sezione Il modello AI First, dopo la hero, con barra per votare.">
<style>{CSS}</style></head><body>
<header class="hero"><div class="w"><div class="ph"><i></i><b></b><i class="s"></i><i class="s"></i><i class="s"></i></div><p class="wf">Hero</p><h1>{HERO[0]}</h1><p>{HERO[1]}</p><span class="btn">Prenota l'assessment</span></div></header>
<main id="s2">{secs}<div class="next"><b>2 · I benefici</b>Sezione successiva, da scrivere nello stile scelto.</div></main>
<div class="vb" id="vb"><div class="ar"><button class="pv" type="button" aria-label="Versione precedente">←</button><button class="nx" type="button" aria-label="Versione successiva">→</button></div><div class="nm"><b></b><small></small></div><div class="vt"><button type="button" data-vv="like">👍</button><button type="button" data-vv="no">👎</button><button class="ntb" type="button">Nota</button></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>
<script>{{{JS}}}</script></body></html>'''
open('/home/user/copy2/index.html','w').write(page);print(len(page))
