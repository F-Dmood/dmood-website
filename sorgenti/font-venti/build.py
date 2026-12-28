# 20 abbinamenti di font sul sito finale Dmood (copia di vercel-finale/deployed.html). Fabio, 2026-12-14.
import os,json
D=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(D,'..','vercel-finale','deployed.html')).read()
# n, nome, carattere, [css titoli, nome titoli, peso, spaziatura display, spaziatura h3, scala, stretch], [css testo, nome testo], [em famiglia, stile, peso], etichette (o ''), url
F=[
 ("Tecnico minimale","Il font di Vercel: rigoroso, molto leggibile, con le etichette in mono.","Geist",600,"-.045em","-.03em",1,"normal","Geist",["Geist","normal",600],"'Geist Mono',monospace","Geist:wght@400;500;600&family=Geist+Mono:wght@500"),
 ("Svizzero neutro","La versione stretta di Inter sui titoli, Inter nel testo: lo standard dei prodotti digitali.","Inter Tight",600,"-.045em","-.03em",1,"normal","Inter",["Inter Tight","normal",600],"","Inter+Tight:wght@500;600&family=Inter:wght@400;500;600"),
 ("Morbido contemporaneo","Google Sans Flex: forme arrotondate e calde, molto attuale.","Google Sans Flex",600,"-.04em","-.025em",1,"normal","Google Sans Flex",["Google Sans Flex","normal",600],"","Google+Sans+Flex:wght@400;500;600"),
 ("Editoriale leggero","Titoli serif sottili e alti, testo grottesco pulito: il pairing delle riviste digitali.","Instrument Serif",400,"-.015em","-.01em",1.2,"normal","Figtree",["Instrument Serif","italic",400],"","Instrument+Serif:ital@0;1&family=Figtree:wght@400;500;600"),
 ("Serif morbido","Fraunces sui titoli, con curve piene; Manrope nel testo, geometrico e ordinato.","Fraunces",500,"-.035em","-.02em",1,"normal","Manrope",["Fraunces","italic",500],"","Fraunces:ital,opsz,wght@0,9..144,400..600;1,9..144,400..600&family=Manrope:wght@400;500;600"),
 ("Quotidiano autorevole","Newsreader, serif da testata; Inter Tight nel testo per restare tecnico.","Newsreader",500,"-.03em","-.015em",1.05,"normal","Inter Tight",["Newsreader","italic",500],"","Newsreader:ital,opsz,wght@0,6..72,400..600;1,6..72,400..600&family=Inter+Tight:wght@400;500;600"),
 ("Dmood di oggi","Space Grotesk e Instrument Sans, la coppia del sito developermood.com attuale.","Space Grotesk",500,"-.045em","-.03em",.96,"normal","Instrument Sans",["Space Grotesk","normal",500],"","Space+Grotesk:wght@500;600&family=Instrument+Sans:wght@400;500;600"),
 ("Avanguardia","Syne, grottesco largo e particolare; Work Sans nel testo per bilanciare.","Syne",700,"-.035em","-.02em",.9,"normal","Work Sans",["Syne","normal",700],"","Syne:wght@600;700&family=Work+Sans:wght@400;500;600"),
 ("Largo geometrico","Unbounded, molto esteso e d'impatto; Onest nel testo, compatto e neutro.","Unbounded",500,"-.04em","-.02em",.74,"normal","Onest",["Unbounded","normal",500],"","Unbounded:wght@500;600&family=Onest:wght@400;500;600"),
 ("Stretto e deciso","Mona Sans compresso e pesante sui titoli, larghezza normale nel testo.","Mona Sans",800,"-.02em","-.015em",1.12,"75%","Mona Sans",["Mona Sans","normal",800],"","Mona+Sans:wdth,wght@75..125,400..800"),
 ("Funnel","Funnel Display e Funnel Sans: famiglia unica, dettagli tagliati, uscita nel 2024.","Funnel Display",600,"-.04em","-.025em",1,"normal","Funnel Sans",["Funnel Display","normal",600],"","Funnel+Display:wght@500;600&family=Funnel+Sans:wght@400;500;600"),
 ("Grottesco essenziale","Host Grotesk su titoli e testo: geometria pulita, tono istituzionale.","Host Grotesk",600,"-.045em","-.03em",1,"normal","Host Grotesk",["Host Grotesk","normal",600],"","Host+Grotesk:wght@400;500;600"),
 ("Corporate tecnico","IBM Plex Sans con le etichette in Plex Mono: rigore da grande azienda tech.","IBM Plex Sans",500,"-.035em","-.02em",.97,"normal","IBM Plex Sans",["IBM Plex Sans","normal",500],"'IBM Plex Mono',monospace","IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@500"),
 ("Serif di contrasto","DM Serif Display, contrastato ed elegante; DM Sans nel testo.","DM Serif Display",400,"-.025em","-.01em",1.02,"normal","DM Sans",["DM Serif Display","italic",400],"","DM+Serif+Display:ital@0;1&family=DM+Sans:wght@400;500;600"),
 ("Enterprise","Red Hat Display e Red Hat Text: la coppia pensata per un'azienda enterprise.","Red Hat Display",700,"-.04em","-.025em",.98,"normal","Red Hat Text",["Red Hat Display","normal",700],"","Red+Hat+Display:wght@600;700&family=Red+Hat+Text:wght@400;500;600"),
 ("Geometrico tech","Sora, geometrico e un po' futurista; Rethink Sans nel testo.","Sora",600,"-.05em","-.03em",.9,"normal","Rethink Sans",["Sora","normal",600],"","Sora:wght@500;600&family=Rethink+Sans:wght@400;500;600"),
 ("Grottesco e serif","Titoli Schibsted Grotesk pesanti, testo in Source Serif: pairing rovesciato, da saggio.","Schibsted Grotesk",700,"-.045em","-.03em",.98,"normal","Source Serif 4",["Schibsted Grotesk","normal",700],"'Schibsted Grotesk',sans-serif","Schibsted+Grotesk:wght@500;600;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,500;8..60,600"),
 ("Moderno pieno","Plus Jakarta Sans su titoli e testo: forme aperte, peso pieno.","Plus Jakarta Sans",700,"-.05em","-.03em",.95,"normal","Plus Jakarta Sans",["Plus Jakarta Sans","normal",700],"","Plus+Jakarta+Sans:wght@400;500;600;700"),
 ("Lusso istituzionale","Bodoni Moda, forte contrasto da maison; Inter nel testo.","Bodoni Moda",500,"-.03em","-.015em",1.04,"normal","Inter",["Bodoni Moda","italic",500],"","Bodoni+Moda:ital,opsz,wght@0,6..96,500;1,6..96,500&family=Inter:wght@400;500;600"),
 ("Espanso 2025","Zalando Sans Expanded sui titoli, Zalando Sans nel testo: famiglia uscita nel 2025.","Zalando Sans Expanded",600,"-.035em","-.02em",.78,"normal","Zalando Sans",["Zalando Sans Expanded","normal",600],"","Zalando+Sans+Expanded:wght@500;600&family=Zalando+Sans:wght@400;500;600"),
]
META=[{"n":a,"d":b,"h":c,"hw":d,"l1":e,"l3":f,"sc":g,"st":h,"b":i,"em":j,"lab":k,"u":l} for a,b,c,d,e,f,g,h,i,j,k,l in F]
assert len(META)==20

H='h1,h2,h3,.num,.nin,.mqi span,.ldl,.nl b,.clk span,.clk3 span,.nn3,.ct,.onh b,.cls2 h2'
CSS='''
.fb{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:120;width:min(820px,calc(100vw - 20px));background:rgba(10,20,13,.93);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:8px;display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:8px;align-items:center;color:#F1F1EF;font:15px/1.3 system-ui,-apple-system,sans-serif;letter-spacing:0}
.fb *{font-family:system-ui,-apple-system,sans-serif!important;letter-spacing:0!important}
.fb button{all:unset;cursor:pointer;border-radius:99px;padding:10px 14px;background:rgba(241,241,239,.09);font-weight:600;text-align:center;white-space:nowrap;min-height:24px}
.fb button:focus-visible{outline:2px solid #8EFF01;outline-offset:2px}
.fb button.on{background:#8EFF01;color:#0B0C0D}
.fb .ar,.fb .vt{display:flex;gap:6px}
.fb .nm{padding:0 6px;overflow:hidden}.fb .nm b{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.fb .nm small{color:#A3B5A6;font-size:13px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fb .ch{grid-column:1/-1;display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;padding:2px}
.fb .ch::-webkit-scrollbar{display:none}
.fb .ch button{flex:none;min-width:34px;padding:8px 6px;font-size:13px;position:relative}
.fb .ch button.lk::after,.fb .ch button.no::after{content:"";position:absolute;top:3px;right:5px;width:6px;height:6px;border-radius:50%;background:#8EFF01}
.fb .ch button.no::after{background:#FF6B5E}
.fb .ch button.on::after{background:#0B0C0D}
.fb .ds{grid-column:1/-1;margin:0;padding:0 6px;font-size:13px;color:#A3B5A6}
.fb textarea{grid-column:1/-1;display:none;background:rgba(241,241,239,.08);border:1px solid rgba(255,255,255,.14);border-radius:14px;color:#F1F1EF;font:16px system-ui,sans-serif;padding:10px 12px;resize:none}
.fb.nt textarea{display:block}
@media(max-width:640px){.fb{grid-template-columns:auto minmax(0,1fr)}.fb .vt{grid-column:1/-1;display:grid;grid-template-columns:repeat(3,1fr)}}
footer{padding-bottom:200px!important}
'''
BAR='''<div class="fb" id="fb"><div class="ar"><button class="pv" type="button" aria-label="Abbinamento precedente">←</button><button class="nx" type="button" aria-label="Abbinamento successivo">→</button></div><div class="nm"><b></b><small>Caricamento dei voti…</small></div><div class="vt"><button type="button" data-vv="like" aria-label="Mi piace">👍</button><button type="button" data-vv="no" aria-label="Non mi piace">👎</button><button class="ntb" type="button">Nota</button></div><div class="ch" role="tablist"></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>'''
JS='''<script>{
const M=%s,H=%s;
const fx=document.getElementById('fx'),fb=document.getElementById('fb'),ch=fb.querySelector('.ch'),nm=fb.querySelector('.nm b'),st=fb.querySelector('.nm small'),ds=fb.querySelector('.ds'),ta=fb.querySelector('textarea');
const loaded={};
const load=i=>{if(i<1||loaded[i])return;loaded[i]=1;const l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family='+M[i-1].u+'&display=swap';document.head.appendChild(l)};
const rule=m=>{const q=s=>"'"+s+"'";const sc=m.sc;
return `body{font-family:${q(m.b)},system-ui,sans-serif}
${H}{font-family:${q(m.h)},system-ui,sans-serif;font-weight:${m.hw};font-stretch:${m.st}}
h1,h2,.num,.cls2 h2,.mqi span{letter-spacing:${m.l1}}
h3,.nin,.ldl,.nl b,.ct,.onh b,.nn3,.clk span,.clk3 span{letter-spacing:${m.l3}}
h1{font-size:calc(var(--t-d)*${sc})}h2{font-size:calc(var(--t-2)*${sc})}.cls2 h2{font-size:calc(clamp(44px,6vw,96px)*${sc})}.num{font-size:calc(clamp(60px,7vw,108px)*${sc})}
em{font-family:${q(m.em[0])},Georgia,serif;font-style:${m.em[1]};font-weight:${m.em[2]};font-stretch:${m.st};letter-spacing:${m.em[1]=='italic'?'-.01em':m.l1}}
${m.lab?`.lab{font-family:${m.lab};letter-spacing:0}`:''}`};
ch.innerHTML='<button type="button" data-i="0">Attuale</button>'+M.map((_,i)=>`<button type="button" data-i="${i+1}">${i+1}</button>`).join('');
const state={};let db=null,cur=1;
const paint=()=>{const d=state['f'+cur];fb.querySelectorAll('[data-vv]').forEach(b=>b.classList.toggle('on',cur>0&&d?.verdetto===b.dataset.vv));ta.value=d?.nota||'';
 ch.querySelectorAll('button').forEach(b=>{const i=+b.dataset.i,v=state['f'+i]?.verdetto;b.classList.toggle('on',i===cur);b.classList.toggle('lk',v==='like');b.classList.toggle('no',v==='no')});
 const v=Object.values(state),l=v.filter(x=>x.verdetto==='like').length,n=v.filter(x=>x.verdetto==='no').length;
 st.textContent=db?`${l} mi piace · ${n} no · ${M.length-l-n} da votare`:(st.dataset.msg||'Caricamento dei voti…')};
const go=n=>{cur=(n+21)%%21;
 if(cur===0){fx.textContent='';nm.textContent='Attuale · Hanken Grotesk';ds.textContent='Il sito come è oggi: Hanken Grotesk ovunque, accento in Instrument Serif corsivo.'}
 else{const m=M[cur-1];load(cur);load(cur%%20+1);fx.textContent=rule(m);nm.textContent=`${cur} · ${m.n} · ${m.h} + ${m.b}`;ds.textContent=m.d}
 const b=ch.querySelector(`[data-i="${cur}"]`);if(b)b.scrollIntoView({block:'nearest',inline:'center'});
 fb.querySelectorAll('.vt button').forEach(b=>b.style.visibility=cur===0?'hidden':'');paint()};
fb.querySelector('.pv').onclick=()=>go(cur-1);fb.querySelector('.nx').onclick=()=>go(cur+1);
ch.onclick=e=>{const b=e.target.closest('button');if(b)go(+b.dataset.i)};
addEventListener('keydown',e=>{if(e.target===ta)return;if(e.key==='ArrowRight')go(cur+1);if(e.key==='ArrowLeft')go(cur-1)});
fb.querySelector('.ntb').onclick=()=>{fb.classList.toggle('nt');if(fb.classList.contains('nt'))ta.focus()};
let busy=false;
const save=async patch=>{if(cur===0)return;if(!db){st.textContent='Apri la pagina da claude.ai, con il tuo account, per votare';return}if(busy)return;busy=true;const id='f'+cur,m=M[cur-1];
 const next={...(state[id]||{}),...patch,nota:ta.value,numero:cur,nome:m.n,titoli:m.h,testo:m.b,aggiornato:new Date().toISOString()};
 try{await db.doc('font-v1/'+id).set(next);state[id]=next;paint()}catch(e){st.textContent='Non salvato, riprova'}finally{busy=false}};
fb.querySelectorAll('[data-vv]').forEach(b=>b.onclick=()=>save({verdetto:state['f'+cur]?.verdetto===b.dataset.vv?'':b.dataset.vv}));
ta.addEventListener('blur',()=>{if(cur&&ta.value!==(state['f'+cur]?.nota||''))save({})});
const hn=+((location.hash.match(/^#f(\\d+)$/)||[])[1]||1);go(hn);
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(M.map((_,i)=>db.doc('font-v1/f'+(i+1)).get().catch(()=>null)));all.forEach((sn,i)=>{if(sn&&sn.exists)state['f'+(i+1)]=sn.data()});}catch(e){db=null;st.dataset.msg='Apri la pagina da claude.ai, con il tuo account, per votare'}paint()})();
}</script>'''%(json.dumps(META,ensure_ascii=False),json.dumps(H))
h=src.replace('"/loghi/','"loghi/')
h=h.replace('<title>Dmood · AI First</title>','<title>Dmood · 20 font a confronto</title>\n<meta name="claude:search" content="Il sito Dmood completo con 20 abbinamenti di font per titoli e testo, da scorrere con i numeri nella barra in basso e votare con mi piace o no e una nota. Prova tipografica su pagina reale, scura con accento lime.">',1)
i=h.rfind('</head>');h=h[:i]+'<style>'+CSS+'</style>'+h[i:]
i=h.rfind('</body>');h=h[:i]+'<style id="fx"></style>'+BAR+JS+h[i:]
open(os.path.join(D,'index.html'),'w').write(h)
print(len(h))
