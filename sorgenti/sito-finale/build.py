# Sito finale Dmood: Home completa con, per ogni sezione ancora aperta, tre alternative
# da scegliere sul posto (barra in basso). Hero 1 e «Il modello AI First» v1 sono fissati.
# Riusa home-scura-intelligence/build.py come libreria (palette grafite+lime, alternanza scuro/chiaro).
import os,json
OUT=os.path.dirname(os.path.abspath(__file__))
LIB=os.path.join(OUT,'..','home-scura-intelligence','build.py')
g={'__file__':LIB,'__name__':'lib'}
exec(open(LIB).read(),g)
G=g['g'];css=g['css'];T=G['tools']
G['hdC']=G['hdA']  # intestazioni sempre a sinistra
css+=open(os.path.join(OUT,'..','home-scura-completa','build.py')).read().split("EXTRA=r'''")[1].split("'''")[0]
SLOTS=[
 ('intelligence','Dmood Intelligence',[('Tessere',lambda:T(G['I_tiles']('night'))),('Card impilate',lambda:T(G['I_stack']('night'))),('Pannello unico',lambda:T(G['I_panel']('night')))]),
 ('perche','Perché Dmood Intelligence',[('Fasce',lambda:G['P_band']('paper')),('Titolo fisso',lambda:G['P_sticky']('paper')),('Card',lambda:G['P_center']('paper'))]),
 ('adozione',"L'adozione",[('Card impilate',lambda:G['A_stack']('night')),('Scala',lambda:G['A_stair']('night')),('Righe',lambda:G['A_rows']('night'))]),
 ('operativo','Il modello operativo',[('Pannello',lambda:G['O_panel']('paper')),('Titolo fisso',lambda:G['O_statement']('paper')),('Colonne',lambda:G['O_cols']('paper'))]),
 ('clienti','Clienti e progetti',[('Nastro di loghi',lambda:G['C_marquee']('night')),('Griglia di loghi',lambda:G['C_grid']('night')),('Case study',lambda:G['C_cases']('night'))]),
 ('chiusura','Il primo passo',[('Scura con aloni',lambda:G['F_night']('night')),('Chiara divisa',lambda:G['F_split']('paper')),('Chiara centrata',lambda:G['F_center']('paper'))]),
]
def fixed(n,h): return f'<div class="slot fx" data-n="{n}">{h}</div>'
body=fixed('Hero',G['H_aurora']())+fixed('Il modello AI First',G['M_box']('paper'))
for k,n,alts in SLOTS:
    body+=f'<div class="slot" data-s="{k}" data-n="{n}">'+''.join(f'<div class="alt{" on" if i==0 else ""}" data-a="{i+1}">{f()}</div>' for i,(_,f) in enumerate(alts))+'</div>'
META=json.dumps({k:{'n':n,'a':[a for a,_ in alts]} for k,n,alts in SLOTS},ensure_ascii=False)
css+=r'''

/* Hero (Fabio, 2026-12-14, screenshot): gradiente leggero come la Home scura originale: grafite, alone verde spento in basso a destra, grana; pulsante lime */

/* Verdone (Fabio, 2026-12-14): le superfici nere diventano verde notte; interruttore Nero/Verdone nella barra */
body.vd .hero{background:#0B0C0D!important}body.vd .cls2{background:#0A140D!important}
body.vd .night,body.vd main,body.vd .foot,body.vd{background:#0E1A12!important}
body.vd .night :is(.lv,.nb,.ap,.stk,.st0,.st1,.st2,.tc,.wc2,.tl,.pcc,.oh,.case,.ipanel,.gc){background:#17291D!important}
body.vd .night .ic,body.vd .night .mq{--x:0}
body.vd .night .ic{background:#1F3526!important}
body.vd .night{--line:rgba(238,242,234,.14);--mute:#93A396}
body.vd .night .txt,body.vd .night .td,body.vd .night .src,body.vd .fgrid{color:#93A396}
body.vd .sb{background:rgba(10,20,13,.92)}
/* spazio tra le sezioni ridotto (Fabio, 2026-12-14): era clamp(96px,11vw,168px) */
:root{--sec:clamp(72px,7.5vw,120px)}
/* titolini di sezione tono su tono (Fabio, 2026-12-14): verde chiaro sullo scuro, grigio sul chiaro */
body.vd main .sec :is(.hd,.hdc,.hdl,.stick)>.lab,body.vd main .sec>.w>.lab,body.vd .pq .lab.c-12{color:#7E9C85!important}
main .paper :is(.hd,.hdc,.hdl,.stick)>.lab,main .paper>.w>.lab{color:#8A8C88!important}
.sb .vt{display:flex;gap:4px;background:rgba(241,241,239,.06);border-radius:99px;padding:3px}.sb .vt button{padding:7px 12px;font-size:14px;background:none}.sb .vt button.on{background:#F1F1EF;color:#0B0C0D}
.alt{display:none}.alt.on{display:block}
.cls3,.cls{border-radius:0}
.sb{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:90;width:min(880px,calc(100vw - 20px));background:rgba(11,12,13,.9);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:8px;display:grid;grid-template-columns:minmax(0,1fr) auto auto auto;gap:8px;align-items:center;color:#F1F1EF;font-size:15px}
.sb button{all:unset;cursor:pointer;border-radius:99px;padding:10px 14px;background:rgba(241,241,239,.08);font-weight:600;text-align:center;white-space:nowrap}
.sb button:focus-visible{outline:2px solid #8EFF01;outline-offset:2px}
.sb .op button.on{background:#F1F1EF;color:#0B0C0D}
.sb .ok.on{background:#8EFF01;color:#0B0C0D}
.sb .nm{padding:0 8px;line-height:1.25;overflow:hidden}.sb .nm b{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.sb .nm small{color:#9A9C99;font-size:13px}
.sb .op,.sb .ac{display:flex;gap:6px}
.sb.fxd .op,.sb.fxd .ac{display:none}
.sb textarea{grid-column:1/-1;display:none;background:rgba(241,241,239,.08);border:1px solid rgba(255,255,255,.14);border-radius:14px;color:#F1F1EF;font:inherit;font-size:16px;padding:10px 12px;resize:none}
.sb.nt textarea{display:block}
@media(max-width:860px){.sb{grid-template-columns:1fr}.sb .op{display:grid;grid-template-columns:repeat(3,1fr)}.sb .op button{white-space:normal;padding:10px 8px}}
'''
JS=r"""{
const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
document.querySelectorAll('.rv').forEach(r=>{const sib=[...r.parentElement.children].filter(x=>x.classList.contains('rv'));r.style.setProperty('--i',Math.min(sib.indexOf(r),4));motion?io.observe(r):r.classList.add('in')});
document.addEventListener('click',e=>{const b=e.target.closest('.more');if(!b)return;const o=b.parentElement.classList.toggle('open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Chiudi il dettaglio':'Apri il dettaglio')});
const META=__META__;
const slots=[...document.querySelectorAll('.slot')];const keys=Object.keys(META);
const sb=document.getElementById('sb'),nmB=sb.querySelector('.nm b'),nmS=sb.querySelector('.nm small'),op=sb.querySelector('.op'),ok=sb.querySelector('.ok'),ta=sb.querySelector('textarea');
const state={};let db=null,cur=null,busy=false;
const shown=k=>+document.querySelector(`.slot[data-s="${k}"] .alt.on`).dataset.a;
const show=(k,a)=>{const s=document.querySelector(`.slot[data-s="${k}"]`);const top=s.getBoundingClientRect().top;
 s.querySelectorAll('.alt').forEach(x=>x.classList.toggle('on',+x.dataset.a===a));
 s.querySelectorAll('.alt.on .rv').forEach(r=>r.classList.add('in'));
 const t2=s.getBoundingClientRect().top;if(top<0)scrollBy({top:t2-top,behavior:'instant'});paint()};
const done=()=>keys.filter(k=>state[k]?.scelta).length;
const paint=()=>{if(!cur)return;const s=cur;const k=s.dataset.s;
 sb.classList.toggle('fxd',!k);
 const i=slots.indexOf(s)+1;
 nmB.textContent=s.dataset.n+(k?'':' · fissata');
 nmS.textContent=db?`Sezione ${i} di ${slots.length} · ${done()} di ${keys.length} scelte`:(nmS.dataset.msg||`Sezione ${i} di ${slots.length}`);
 if(!k)return;const a=shown(k);
 op.innerHTML=META[k].a.map((n,j)=>`<button type="button" data-a="${j+1}" class="${a===j+1?'on':''}">${j+1} · ${n}</button>`).join('');
 const ch=state[k]?.scelta===a;ok.classList.toggle('on',ch);ok.textContent=ch?'✓ Scelta':'Scegli questa';
 if(document.activeElement!==ta)ta.value=state[k]?.nota||''};
const pick=()=>{const m=innerHeight*.45;const s=slots.find(x=>{const r=x.getBoundingClientRect();return r.top<=m&&r.bottom>m})||slots[0];if(s!==cur){cur=s;sb.classList.remove('nt');paint()}};
addEventListener('scroll',()=>requestAnimationFrame(pick),{passive:true});addEventListener('resize',pick);
op.addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(b&&cur.dataset.s)show(cur.dataset.s,+b.dataset.a)});
addEventListener('keydown',e=>{if(e.target===ta||!cur?.dataset.s)return;const n=+e.key;if(n>=1&&n<=3)show(cur.dataset.s,n)});
const save=async patch=>{const k=cur?.dataset.s;if(!k)return;if(!db){nmS.textContent='Apri la pagina da claude.ai, con il tuo account, per salvare';return}if(busy)return;busy=true;
 const next={...(state[k]||{}),...patch,nota:ta.value,sezione:META[k].n,aggiornato:new Date().toISOString()};
 next.nome=next.scelta?META[k].a[next.scelta-1]:'';
 try{await db.doc('sito-finale/'+k).set(next);state[k]=next;paint()}catch(e){nmS.textContent='Non salvato, riprova'}finally{busy=false}};
ok.onclick=()=>{const a=shown(cur.dataset.s);save({scelta:state[cur.dataset.s]?.scelta===a?0:a})};
sb.querySelector('.ntb').onclick=()=>{sb.classList.toggle('nt');if(sb.classList.contains('nt'))ta.focus()};
ta.addEventListener('blur',()=>{const k=cur?.dataset.s;if(k&&ta.value!==(state[k]?.nota||''))save({})});
sb.querySelectorAll('.vt button').forEach(b=>b.onclick=()=>{document.body.classList.toggle('vd',b.dataset.t==='vd');sb.querySelectorAll('.vt button').forEach(x=>x.classList.toggle('on',x===b))});
pick();
(async()=>{try{if(typeof claude==='undefined')throw 0;db=await claude.use('db');if(!db)throw 0;
 const all=await Promise.all(keys.map(k=>db.doc('sito-finale/'+k).get().catch(()=>null)));
 all.forEach((sn,i)=>{if(sn&&sn.exists){const d=sn.data();state[keys[i]]=d;if(d.scelta)show(keys[i],+d.scelta)}});
}catch(e){db=null;nmS.dataset.msg='Apri la pagina da claude.ai, con il tuo account, per salvare le scelte'}paint()})();
}""".replace('__META__',META)
html=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · Sito finale, scelta delle sezioni</title>
<meta name="claude:search" content="Homepage completa di Dmood in grafite e lime, dalla hero al footer. Hero e Il modello AI First sono fissati; per ogni altra sezione si confrontano sul posto tre layout e si sceglie quello da tenere, con la barra in basso.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{css}</style></head><body class="vd">
<main>{body}</main>
{G['FOOT']}
<div class="sb" id="sb"><div class="nm"><b></b><small></small></div><div class="vt"><button type="button" data-t="nero">Nero</button><button type="button" data-t="vd" class="on">Verdone</button></div><div class="op"></div><div class="ac"><button class="ok" type="button">Scegli questa</button><button class="ntb" type="button">Nota</button></div><textarea rows="2" placeholder="Nota su questa sezione (facoltativa)"></textarea></div>
<script>{JS}</script></body></html>'''
html=html.replace('Il modello che connette persone, dipartimenti e processi.','Il sistema che connette persone, dipartimenti e processi.')  # Fabio, 2026-12-14 (ultima)  # Fabio, 2026-12-14
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html),html.count('class="alt'))
