# Dmood Intelligence a card (Fabio, 2026-12-14): 4 componenti My Agent, AI Flow, AI Connect, AI Governance.
# Stile dal suo riferimento: card grandi arrotondate, icona + titolo, pillola in alto a destra, descrizione,
# elenco puntato, micro schermata animata in basso tagliata dal bordo. 6 alternative di impaginazione.
import os,json
OUT=os.path.dirname(os.path.abspath(__file__))
PD=os.path.join(OUT,'..','perche-dieci','build.py')
g3={'__file__':PD,'__name__':'lib'}
exec(open(PD).read(),g3)
G=g3['G'];css=g3['css'];ico=G['ico'];hdA=G['hdA'];LP=G['LP']
I_LAB=G['I_LAB'];I_TIT=G['I_TIT'];I_TX=G['I_TX']
AR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
def r(cls,t,i): return f'<div class="{cls}" style="--d:{i}">{t}</div>'
SCR={
'ag':lambda:'<div class="scr"><div class="sh"><i></i>My Agent · attivo</div>'+r('msg','Prepara il riepilogo dei contratti in scadenza a marzo.',0)+r('stp','<b>✓</b> 38 contratti letti dal gestionale',1)+r('stp','<b>✓</b> Modulo Smart Report applicato',2)+r('stp','<b>✓</b> Riepilogo inviato all\'ufficio acquisti',3)+'</div>',
'fl':lambda:'<div class="scr"><div class="sh"><i></i>AI Flow · monitoraggio</div>'+r('ev','<span>Fattura 2291 · importo fuori soglia</span><em>Segnalata</em>',0)+r('ev','<span>Ordine 48 · consegna in ritardo</span><em>Sollecito inviato</em>',1)+r('ev','<span>Certificazione · scade tra 7 giorni</span><em>Promemoria creato</em>',2)+'</div>',
'con':lambda:'<div class="scr"><div class="sh"><i></i>AI Connect · attività condivise</div>'+r('ho','<u>Commerciale</u><span>Offerta approvata</span>',0)+r('ho','<u>Legale</u><span>Contratto pronto per la firma</span>',1)+r('ho','<u>Amministrazione</u><span>Anagrafica cliente creata</span>',2)+r('ok','Nessun blocco nel processo',3)+'</div>',
'gov':lambda:'<div class="scr"><div class="sh"><i></i>AI Governance · adozione</div>'+''.join(f'<div class="br"><span>{n}</span><div><s style="--w:{w}%"></s></div><b>{w}%</b></div>' for n,w in [('Commerciale',82),('Operations',64),('Amministrazione',57),('Risorse umane',41)])+'<div class="pv">ChatGPT 46% · Claude 38% · Gemini 16%</div></div>',
}
C=[('My Agent','ag',"Un agente autonomo per ogni persona.","Connesso e sempre attivo, agisce per conto della persona a cui è affidato.",["Usa gli AI Modules di base e quelli sviluppati su misura","Lavora sui sistemi e sui dati aziendali","Opera nel perimetro del ruolo e dei permessi"]),
   ('AI Flow','fl',"Monitoraggio e automazione.","Segue dati, eventi e scadenze e attiva le azioni previste nei sistemi aziendali.",["Monitora i processi in modo continuo","Intercetta le anomalie","Avvia le azioni concordate"]),
   ('AI Connect','con',"Il coordinamento tra dipartimenti.","Mette in comunicazione gli agenti per far avanzare le attività condivise, con la supervisione delle persone.",["Segue le attività tra uffici","Gestisce le dipendenze","Previene i blocchi nei processi"]),
   ('AI Governance','gov',"Il controllo dell'AI in azienda.","Mappa adozione e utilizzo dell'intelligenza artificiale nell'organizzazione, anche tra provider diversi.",["Accessi e permessi per ruolo","Utilizzo e costi per reparto e provider","Regole comuni sui dati"])]
def card(i,c='',scr=True,pill=True):
    n,k,t,d,bl=C[i]
    p=f'<a class="pill" href="#">Dettagli {AR}</a>' if pill else ''
    return f'''<article class="cd {c} rv"><div class="cdh"><div class="cdn">{ico(k)}<h3>{n}</h3></div>{p}</div><p class="ldl">{t}</p><p class="txt s">{d}</p><ul class="bl">{''.join(f"<li>{x}</li>" for x in bl)}</ul>{SCR[k]() if scr else ''}</article>'''
def S(inner,c=''): return f'<section class="sec night ic4s {c}"><div class="w">{hdA(I_LAB,I_TIT,I_TX)}{inner}</div></section>'
def V1(): return S('<div class="c2 blk">'+''.join(card(i) for i in range(4))+'</div>')
def V2(): return S('<div class="c2 blk">'+''.join(card(i,f't{i}') for i in range(4))+'</div>')
def V3(): return S('<div class="c3 blk">'+card(0,'wide')+''.join(card(i,'sm') for i in range(1,4))+'</div>')
def V4(): return S('<div class="car blk" tabindex="0">'+''.join(card(i,'cw') for i in range(4))+'</div><div class="carn"><button type="button" class="cpv" aria-label="Precedente">←</button><button type="button" class="cnx" aria-label="Successiva">→</button></div>')
def V5(): return S('<div class="c2 blk lt">'+''.join(card(i) for i in range(4))+'</div>')
def V6():
    tabs=''.join(f'<button type="button" class="ctb{" on" if i==0 else ""}" data-i="{i}">{ico(C[i][1])}{C[i][0]}</button>' for i in range(4))
    return S(f'<div class="ctabs blk rv"><div class="ctl">{tabs}</div><div class="cst">'+''.join(card(i,'big'+(' on' if i==0 else ''),pill=False) for i in range(4))+'</div></div>')
V=[("Griglia 2×2","Quattro card grandi uguali, come nel riferimento: icona e nome, pillola Dettagli, descrizione, elenco e micro schermata animata che esce dal bordo.",V1),
("Griglia 2×2 tono su tono","Come la 1, ma ogni card ha un verde leggermente diverso, come le due tinte del riferimento.",V2),
("My Agent in evidenza","My Agent a tutta larghezza con la schermata a destra; sotto, gli altri tre in fila.",V3),
("Carosello","Le quattro card in fila orizzontale, si scorrono con le frecce o con il trackpad.",V4),
("Card chiare sul verde","Card chiare su sezione verdone, come la card lavanda del riferimento; schermate scure.",V5),
("Schede","I quattro nomi come schede; sotto una sola card grande che cambia, e scorre da sola.",V6)]
EXTRA=r'''
/* card componenti */
.c2{display:grid;grid-template-columns:1fr 1fr;gap:var(--gut)}
.cd{position:relative;overflow:hidden;border-radius:36px;padding:clamp(28px,3vw,48px) clamp(28px,3vw,48px) 0;display:flex;flex-direction:column;min-height:640px;background:#17291D}
body.vd .night .cd{background:#17291D!important}
.cdh{display:flex;justify-content:space-between;align-items:center;gap:20px;margin-bottom:26px}
.cdn{display:flex;align-items:center;gap:16px}.cdn .ic{margin:0}.cdn h3{font-size:clamp(28px,2.8vw,42px);letter-spacing:-.05em;line-height:1}
.pill{display:inline-flex;align-items:center;gap:8px;padding:12px 18px;border-radius:99px;border:1px solid rgba(238,242,234,.28);font-size:15px;font-weight:600;white-space:nowrap}.pill svg{width:14px;height:14px}.pill:hover{border-color:var(--lime);color:var(--lime)}
.ldl{margin:0 0 6px;font-size:clamp(19px,1.5vw,23px);font-weight:600;letter-spacing:-.02em}
.cd .txt.s{margin:0 0 18px;max-width:30em}
.bl{list-style:none;margin:0 0 36px;padding:0;display:flex;flex-direction:column;gap:8px;color:#A3B5A6;font-size:clamp(16px,1.15vw,18px)}
.bl li{display:flex;gap:12px;align-items:baseline}.bl li::before{content:"";flex:none;width:7px;height:7px;border:1.5px solid currentColor;border-radius:50%;transform:translateY(-1px)}
/* micro schermata */
.scr{margin-top:auto;align-self:center;width:min(100%,520px);background:#EEF2EA;color:#0E1A12;border-radius:22px 22px 0 0;padding:20px 20px 26px;display:flex;flex-direction:column;gap:10px;font-size:14px;box-shadow:0 -20px 60px -30px rgba(0,0,0,.6);min-height:250px}
.sh{display:flex;align-items:center;gap:8px;font-size:12px;font-weight:600;color:#5E6B60;margin-bottom:4px}.sh i{width:8px;height:8px;border-radius:50%;background:#3DBA2A;box-shadow:0 0 0 4px rgba(61,186,42,.18);animation:pu 2s ease-in-out infinite}
@keyframes pu{50%{box-shadow:0 0 0 7px rgba(61,186,42,0)}}
.scr>[style*="--d"]{animation:ap 10s var(--ease) infinite both;animation-delay:calc(var(--d)*1.1s)}
@keyframes ap{0%,4%{opacity:0;transform:translateY(10px)}10%,86%{opacity:1;transform:none}94%,100%{opacity:0;transform:none}}
.msg{align-self:flex-end;background:#0E1A12;color:#EEF2EA;padding:10px 14px;border-radius:14px 14px 4px 14px;max-width:85%;font-weight:500}
.stp{background:#fff;border-radius:12px;padding:10px 14px;font-weight:500}.stp b{color:#2E9B1F;margin-right:6px}
.ev{display:flex;justify-content:space-between;gap:12px;align-items:center;background:#fff;border-radius:12px;padding:12px 14px}.ev span{font-weight:500}.ev em{font-style:normal;font-size:12px;font-weight:600;padding:4px 10px;border-radius:99px;background:#DFF7C2;color:#1F5C12;white-space:nowrap}
.ho{display:grid;grid-template-columns:130px 1fr;gap:10px;align-items:center;background:#fff;border-radius:12px;padding:10px 14px}.ho u{text-decoration:none;font-size:12px;font-weight:600;padding:4px 10px;border-radius:99px;background:#E3E9E1;justify-self:start}.ho span{font-weight:500}
.ok{align-self:flex-start;font-size:12px;font-weight:600;padding:6px 12px;border-radius:99px;background:#8EFF01;color:#0E1A12}
.br{display:grid;grid-template-columns:120px 1fr 40px;gap:10px;align-items:center;font-weight:500}.br div{height:10px;border-radius:9px;background:#DDE4DA;overflow:hidden}.br s{display:block;height:100%;width:var(--w);background:#1F5C12;border-radius:9px;animation:gw 10s var(--ease) infinite}.br b{font-size:13px;text-align:right}
@keyframes gw{0%,6%{width:0}24%,90%{width:var(--w)}100%{width:0}}
.pv{margin-top:6px;font-size:12px;font-weight:600;color:#5E6B60}
/* 2 tono su tono */
body.vd .night .cd.t1{background:#1C3323!important}body.vd .night .cd.t2{background:#213C29!important}body.vd .night .cd.t3{background:#13241A!important}
/* 3 evidenza */
.c3{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gut)}
.cd.wide{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr;column-gap:48px;min-height:0;padding-bottom:0}.cd.wide>*:not(.scr){grid-column:1}.cd.wide .scr{grid-column:2;grid-row:1/span 5;align-self:end;margin-top:40px}
.cd.wide .bl{margin-bottom:48px}
.cd.sm{min-height:600px}.cd.sm .cdh{flex-direction:column;align-items:flex-start}.cd.sm .scr{font-size:13px}.cd.sm .ho{grid-template-columns:1fr}.cd.sm .br{grid-template-columns:90px 1fr 34px}
/* 4 carosello */
.car{display:flex;gap:var(--gut);overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;padding-bottom:4px;margin-right:calc(var(--side)*-1)}.car::-webkit-scrollbar{display:none}
.cd.cw{flex:0 0 min(46%,640px);scroll-snap-align:start}.car:focus-visible{outline:2px solid var(--lime)}
.carn{display:flex;gap:10px;margin-top:24px}.carn button{all:unset;cursor:pointer;width:48px;height:48px;border-radius:50%;border:1px solid rgba(238,242,234,.3);display:grid;place-items:center;font-size:18px}.carn button:hover{border-color:var(--lime);color:var(--lime)}
/* 5 chiare */
body.vd .night .lt .cd{background:#EEF2EA!important;color:#0E1A12!important}
.lt .cd .txt,.lt .cd .bl{color:#4E5C51!important}.lt .cd .ic{background:#0E1A12!important;color:var(--lime)!important}.lt .pill{border-color:rgba(14,26,18,.25)}.lt .pill:hover{border-color:#0E1A12;color:#0E1A12}
.lt .scr{background:#0E1A12;color:#EEF2EA}.lt .stp,.lt .ev,.lt .ho{background:#1A3022}.lt .msg{background:#8EFF01;color:#0E1A12}.lt .sh,.lt .pv{color:#93A396}.lt .ho u{background:#27402E;color:#EEF2EA}.lt .br div{background:#27402E}.lt .br s{background:#8EFF01}.lt .ev em{background:#27402E;color:#C9F59A}.lt .stp b{color:#8EFF01}
/* 6 schede */
.ctl{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:var(--gut)}
.ctb{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:12px;padding:8px 20px 8px 8px;border-radius:99px;border:1px solid rgba(238,242,234,.2);font-weight:600;font-size:clamp(16px,1.2vw,19px);opacity:.6;transition:opacity .3s,background .3s}.ctb .ic{margin:0;width:40px;height:40px;border-radius:99px}.ctb.on{opacity:1;background:#17291D;border-color:transparent}.ctb:focus-visible{outline:2px solid var(--lime)}
.cst{display:grid}.cd.big{grid-area:1/1;display:grid;grid-template-columns:1fr 1fr;column-gap:56px;min-height:560px;opacity:0;visibility:hidden;transition:opacity .6s}.cd.big.on{opacity:1;visibility:visible}
.cd.big>*:not(.scr){grid-column:1}.cd.big .scr{grid-column:2;grid-row:1/span 5;align-self:end}
@media(max-width:860px){.c2,.c3{grid-template-columns:1fr}.cd{min-height:0}.cd.wide,.cd.big{grid-template-columns:1fr}.cd.wide .scr,.cd.big .scr{grid-column:1;grid-row:auto}.cd.cw{flex-basis:86%}.cdh{flex-wrap:wrap}.ho{grid-template-columns:1fr}.br{grid-template-columns:90px 1fr 34px}}
'''
css+=EXTRA
TOP=G['H_aurora']()+G['M_box']('paper')
REST=g3['V1']()+G['A_stack']('night')+G['O_panel']('paper')+G['C_marquee']('night')+G['F_night']('night')
VARS=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{f()}</div>' for i,(_,_,f) in enumerate(V))
META=json.dumps([[n,d] for n,d,_ in V],ensure_ascii=False)
HD=os.path.join(OUT,'..','home-dieci')
js=open(os.path.join(HD,'script.js')).read().replace('__META__',META).replace("home-v1/","intel-card-v1/")
js=js.replace("const top=()=>scrollTo({top:0,behavior:'instant'});","const top=()=>{const s=document.querySelector('.tgt');if(s)s.scrollIntoView({behavior:'instant'})};")
js+=r"""
{const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const io2=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io2.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('main>:not(.vr) .rv').forEach(r=>motion?io2.observe(r):r.classList.add('in'));
document.querySelectorAll('.cd.big').forEach(c=>c.classList.add('in'));
const sel=(w,i)=>{w.querySelectorAll('.ctb').forEach(x=>x.classList.toggle('on',+x.dataset.i===i));w.querySelectorAll('.cd.big').forEach((x,j)=>x.classList.toggle('on',j===i))};
document.addEventListener('click',e=>{const t=e.target.closest('.ctb');if(t){const w=t.closest('.ctabs');sel(w,+t.dataset.i);w.dataset.hold=1}
 const p=e.target.closest('.pill');if(p)e.preventDefault();
 const b=e.target.closest('.cpv,.cnx');if(b){const c=b.closest('.w').querySelector('.car');const step=c.querySelector('.cd').offsetWidth+20;c.scrollBy({left:b.classList.contains('cnx')?step:-step,behavior:motion?'smooth':'instant'})}
 const m=e.target.closest('.more');if(m){const o=m.parentElement.classList.toggle('open');m.setAttribute('aria-expanded',o)}
 const tb=e.target.closest('.tb');if(tb){const w=tb.closest('.tabs');w.querySelectorAll('.tb').forEach(x=>x.classList.toggle('on',x===tb));w.querySelectorAll('.tp').forEach(x=>x.classList.toggle('on',x.dataset.i===tb.dataset.i))}});
document.querySelectorAll('.car').forEach(c=>c.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();const step=c.querySelector('.cd').offsetWidth+20;c.scrollBy({left:e.key==='ArrowRight'?step:-step,behavior:'smooth'})}}));
if(motion)setInterval(()=>document.querySelectorAll('.vr.on .ctabs:not([data-hold])').forEach(w=>{const c=+w.querySelector('.ctb.on').dataset.i;sel(w,(c+1)%4)}),10000);}
"""
html=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · Dmood Intelligence a card, 6 alternative</title>
<meta name="claude:search" content="Sei alternative della sezione Dmood Intelligence della homepage Dmood: quattro card grandi (My Agent, AI Flow, AI Connect, AI Governance) con icona, titolo, descrizione, elenco e una piccola schermata animata. Si scorrono e si votano dalla barra in basso.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{css}</style></head><body class="vd">
<main><div>{TOP}</div><div class="tgt"></div>{VARS}<div>{REST}</div></main>
{G['FOOT']}
<div class="vb" id="vb"><div class="ar"><button class="pv" type="button" aria-label="Versione precedente">←</button><button class="nx" type="button" aria-label="Versione successiva">→</button></div><div class="nm"><b></b><small>Caricamento dei voti…</small></div><div class="vt2"><button type="button" data-vv="like">👍</button><button type="button" data-vv="no">👎</button><button class="ntb" type="button">Nota</button></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>
<script>{js}</script></body></html>'''
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html),html.count('class="vr'))
