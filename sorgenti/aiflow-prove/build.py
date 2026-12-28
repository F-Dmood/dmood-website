# AI Flow, prove di animazione (Fabio, 2026-12-14): pagina iniziale con Sonde e Automazioni, zoom sul mouse che
# clicca una sonda, schermata di impostazione, sonda attiva. Processo ripreso dai Flow della piattaforma
# (lista "I miei Flow" con schede Sonde/Automazioni, "Da vedere", campi Cosa guardo / Quando ti avviso / Cosa faccio / Per chi).
import os,json,re
OUT=os.path.dirname(os.path.abspath(__file__))
SQ=os.path.join(OUT,'..','myagent-sequenza','build.py')
g={'__file__':SQ,'__name__':'lib'}
exec(open(SQ).read(),g)
css=g['css'];M=g['g'];C=M['C'];SCR=M['SCR'];G=M['G'];ico=G['ico'];hdA=G['hdA'];AR=M['AR']
CUR='<svg class="cur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3l14 8-6 1.6L10 19z" fill="#EEF2EA" stroke="#0E1A12" stroke-width="1.4" stroke-linejoin="round"/></svg>'
def lst():
    rows=[('Notizie sui clienti','Ogni mattina',1,''),('Fatture scadute','Da impostare',0,' tg2'),('Contratti in scadenza','Ogni settimana',1,'')]
    r=''.join(f'<div class="frow{c}"><div><b>{n}</b><span class="s1">{m}</span>{"<span class=s2>Dopo 15 giorni · attiva</span>" if c else ""}</div><i class="tg{" on" if o else ""}"></i></div>' for n,m,o,c in rows)
    return f'<div class="fs fs-list"><div class="fh"><b>I miei Flow</b><span class="nb">+ Nuovo flow</span></div><div class="ftabs"><span class="on">Sonde</span><span>Automazioni</span></div><div class="falert"><i></i>Da vedere · Fattura 2291 scaduta</div>{r}</div>'
def cfg():
    return ('<div class="fs fs-cfg"><span class="bk">← I miei Flow</span><b class="ct">Fatture scadute</b>'
     '<div class="fp"><span>Cosa guardo</span><em>Le fatture passive</em></div>'
     '<div class="fp"><span>Quando ti avviso</span><div class="chips"><u>Il giorno dopo</u><u class="pick" style="--t:.8s">Dopo 15 giorni</u><u>Dopo 30 giorni</u></div></div>'
     '<div class="fp"><span>Cosa faccio</span><div class="chips"><u class="pick" style="--t:1.8s">Segnalo qui</u><u class="pick" style="--t:2.4s">Anche email</u></div></div>'
     '<div class="fp"><span>Per chi</span><em>Amministrazione</em></div><u class="go">Attiva la sonda</u></div>')
def cfgchat():
    return ('<div class="fs fs-cfg cc2"><span class="bk">← I miei Flow</span><b class="ct">Fatture scadute</b>'
     '<div class="agm b" style="--t:.2s">Guardo le fatture passive. Quando ti avviso?</div>'
     '<div class="chips b" style="--t:.6s"><u>Il giorno dopo</u><u class="pick" style="--t:1.2s">Dopo 15 giorni</u><u>Dopo 30 giorni</u></div>'
     '<div class="agm b" style="--t:1.8s">Ti segnalo qui o anche via email?</div>'
     '<div class="chips b" style="--t:2.2s"><u class="pick" style="--t:2.8s">Anche email</u><u>Solo qui</u></div><u class="go">Attiva la sonda</u></div>')
FOUND=[('Fattura 2291','Fornitore Alfa · 4.200 €','15 giorni'),('Fattura 2264','Beta Logistica · 1.850 €','18 giorni'),('Fattura 2240','Gamma Srl · 7.300 €','22 giorni')]
def done(): return ('<div class="fs fs-on"><div class="onh"><span class="okc">✓</span><div><b>Fatture scadute</b><span>Sonda attiva · controllo ogni mattina</span></div></div>'
  '<p class="fnd r" style="--t:.6s">Ha trovato · 3 fatture</p>'+''.join(f'<div class="frow r" style="--t:{1.1+j*.5}s"><div><b>{a}</b><span>{b}</span></div><em class="late">scaduta da {c}</em></div>' for j,(a,b,c) in enumerate(FOUND))+
  '<div class="sent r" style="--t:2.8s">✓ Segnalate qui e via email ad Amministrazione</div></div>')
def FW(v,c): return f'<div class="sh"><i></i>AI Flow · sonde e automazioni</div><div class="fw {v}" data-s="0"><div class="cam">{lst()}{c}{done()}</div>{CUR}</div>'
V=[("Campi e zoom sull'attivazione","La lista dei Flow; il cursore apre «Fatture scadute», i campi si compilano, lo zoom stringe sul clic di «Attiva la sonda», poi la pagina della sonda attiva con quello che ha trovato.",lambda:FW('vz',cfg())),
("Pannello e zoom sull'attivazione","Come la 1, ma l'impostazione entra da destra come un pannello e le altre righe si spengono al clic.",lambda:FW('vh',cfg())),
("Domande e zoom sull'attivazione","L'impostazione è a domande con risposte a chip, come nella piattaforma; poi zoom sul clic di attivazione e risultati.",lambda:FW('vz vc',cfgchat()))]
EXTRA=r'''
.fw{position:relative;flex:1;min-height:390px;overflow:hidden;border-radius:12px}
.cam{position:absolute;inset:0;transform-origin:var(--ox,50%) var(--oy,50%);transition:transform 1s var(--ease)}
.fw[data-s="5"] .cam{transform:scale(1.7)}
.fs{position:absolute;inset:0;display:flex;flex-direction:column;gap:9px;opacity:0;pointer-events:none;transition:opacity .45s var(--ease),transform .6s var(--ease)}
.fw:is([data-s="0"],[data-s="1"],[data-s="2"]) .fs-list{opacity:1}
.fw:is([data-s="3"],[data-s="4"],[data-s="5"]) .fs-cfg{opacity:1}
.fw[data-s="6"] .fs-on{opacity:1;transition:opacity .8s var(--ease) .1s}
.fw[data-s="6"] .cam{transition:none}.fw[data-s="6"] .fs-cfg{transition:none;opacity:0!important}
.fh{display:flex;justify-content:space-between;align-items:center}.fh b{font-size:17px}.nb{font-size:12px;font-weight:600;padding:6px 12px;border-radius:99px;background:#1F3526}
.ftabs{display:flex;gap:6px}.ftabs span{font-size:13px;font-weight:600;padding:7px 14px;border-radius:99px;color:#93A396}.ftabs .on{background:#EEF2EA;color:#0E1A12}
.falert{display:flex;align-items:center;gap:10px;font-size:13px;font-weight:600;padding:10px 12px;border-radius:12px;background:rgba(142,255,1,.1);color:#C9F59A}.falert i{width:8px;height:8px;border-radius:50%;background:#8EFF01}
.frow{display:flex;justify-content:space-between;align-items:center;gap:12px;background:#1A3022;border-radius:12px;padding:12px 14px;transition:opacity .4s,box-shadow .4s}
.frow b{display:block;font-size:15px}.frow span{font-size:12px;color:#93A396}.frow .s2{display:none;color:#C9F59A}
.tg{width:34px;height:20px;border-radius:99px;background:#2F4D37;position:relative;flex:none;transition:background .4s}.tg::after{content:"";position:absolute;left:3px;top:3px;width:14px;height:14px;border-radius:50%;background:#EEF2EA;transition:transform .4s var(--ease)}
.tg.on{background:#8EFF01}.tg.on::after{transform:translateX(14px);background:#0E1A12}
.fw[data-s="6"] .tg2 .tg{background:#8EFF01}.fw[data-s="6"] .tg2 .tg::after{transform:translateX(14px);background:#0E1A12}
.fw[data-s="6"] .tg2 .s1{display:none}.fw[data-s="6"] .tg2 .s2{display:block}.fw[data-s="6"] .tg2{box-shadow:0 0 0 1px rgba(142,255,1,.5)}
.fw.vh:is([data-s="2"]) .frow:not(.tg2){opacity:.3}.fw.vh[data-s="2"] .tg2{box-shadow:0 0 0 2px #8EFF01}
.fw.vh .fs-cfg{transform:translateX(100%);opacity:1}.fw.vh:is([data-s="3"],[data-s="4"],[data-s="5"]) .fs-cfg{transform:none}.fw.vh .fs-cfg{background:#0E1A12;padding:2px}
.bk{font-size:12px;font-weight:600;color:#93A396}.ct{font-size:20px;letter-spacing:-.02em;margin-bottom:4px}
.fp{display:flex;flex-direction:column;gap:6px;padding:10px 0;border-top:1px solid #1F3526}.fp>span{font-size:12px;font-weight:600;color:#93A396}.fp em{font-style:normal;font-weight:500}
.chips{display:flex;flex-wrap:wrap;gap:6px}.chips u{text-decoration:none;font-size:13px;font-weight:600;padding:7px 12px;border-radius:99px;border:1px solid #2F4D37;transition:background .3s,color .3s,border-color .3s}
.fw:is([data-s="3"],[data-s="4"],[data-s="5"]) .pick{background:#8EFF01;color:#0E1A12;border-color:#8EFF01;transition-delay:var(--t)}
.go{align-self:flex-start;margin-top:auto;text-decoration:none;font-size:14px;font-weight:600;padding:10px 18px;border-radius:99px;background:#EEF2EA;color:#0E1A12;transition:transform .15s,background .3s}
.fw.press .go{transform:scale(.92);background:#8EFF01}
.cc2 .b{opacity:0;transform:translateY(8px);transition:opacity .5s var(--ease),transform .5s var(--ease)}.fw:is([data-s="3"],[data-s="4"],[data-s="5"]) .cc2 .b{opacity:1;transform:none;transition-delay:var(--t)}
.onh{display:flex;align-items:center;gap:14px;margin-bottom:6px}.onh b{display:block;font-size:19px;letter-spacing:-.02em}.onh span{font-size:13px;color:#C9F59A;font-weight:600}
.fnd{margin:6px 0 0;font-size:12px;font-weight:600;color:#93A396}.late{font-style:normal;font-size:12px;font-weight:600;padding:4px 10px;border-radius:99px;background:rgba(255,120,90,.16);color:#FFB4A2;white-space:nowrap}
.sent{font-size:13px;font-weight:600;color:#C9F59A;margin-top:4px}
.fs-on .r{opacity:0;transform:translateY(8px);transition:opacity .5s var(--ease),transform .5s var(--ease)}.fw[data-s="6"] .fs-on .r{opacity:1;transform:none;transition-delay:var(--t)}
.okc{width:44px;height:44px;flex:none;border-radius:50%;background:#8EFF01;color:#0E1A12;display:grid;place-items:center;font-size:30px;font-weight:700;transform:scale(.6);transition:transform .6s var(--ease)}
.fw[data-s="6"] .okc{transform:none}
.cur{position:absolute;left:var(--cx,85%);top:var(--cy,90%);width:26px;height:26px;z-index:5;transition:left 1s var(--ease),top 1s var(--ease),opacity .3s;filter:drop-shadow(0 4px 8px rgba(0,0,0,.4))}
.fw:is([data-s="3"],[data-s="6"]) .cur{opacity:0}
.fw.clk .cur{animation:ck2 .35s ease}@keyframes ck2{50%{transform:scale(.8)}}
.fw::after{content:"";position:absolute;left:var(--cx);top:var(--cy);width:40px;height:40px;margin:-14px 0 0 -14px;border-radius:50%;border:2px solid #8EFF01;opacity:0;pointer-events:none;z-index:4}
.fw.clk::after{animation:rp2 .6s ease-out}@keyframes rp2{0%{opacity:1;transform:scale(.3)}100%{opacity:0;transform:scale(1.4)}}
@media(prefers-reduced-motion:reduce){.fw .fs-list{opacity:1}.cur{display:none}}
'''
css+=EXTRA
def page(f):
    cards=''
    for i in range(4):
        n,k,t,d,bl=C[i]
        scr=f'<div class="scr">{g["V1"]()}</div>' if i==0 else (f'<div class="scr">{f()}</div>' if i==1 else SCR[k]())
        cards+=f'''<article class="cd rv"><div class="cdh"><div class="cdn">{ico(k)}<h3>{n}</h3></div><a class="pill" href="#">Dettagli {AR}</a></div><p class="ldl">{t}</p><p class="txt s">{d}</p><ul class="bl">{''.join(f"<li>{x}</li>" for x in bl)}</ul>{scr}</article>'''
    return f'<section class="sec night ic4s"><div class="w">{hdA(G["I_LAB"],G["I_TIT"],G["I_TX"])}<div class="c2 blk ma lt">{cards}</div></div></section>'
VARS=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{page(f)}</div>' for i,(_,_,f) in enumerate(V))
META=json.dumps([[n,d] for n,d,_ in V],ensure_ascii=False)
js=g['js'].replace('myagent-seq-v1/','aiflow-v1/').replace(g['META'],META)
js+=r"""
{const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const ST=[1300,1100,700,3600,1000,1400,5200];
const pos=(fw,el)=>{const a=fw.getBoundingClientRect(),b=el.getBoundingClientRect();return [b.left-a.left+b.width*.55,b.top-a.top+b.height*.5]};
const run=fw=>{let s=0;const step=()=>{fw.dataset.s=s;fw.classList.remove('clk','press');
 if(s===0){fw.style.setProperty('--cx','88%');fw.style.setProperty('--cy','92%')}
 if(s===1){const [x,y]=pos(fw,fw.querySelector('.tg2'));fw.style.setProperty('--cx',x+'px');fw.style.setProperty('--cy',y+'px')}
 if(s===2){void fw.offsetWidth;fw.classList.add('clk')}
 if(s===4){const go=fw.querySelector('.go');const [x,y]=pos(fw,go);fw.style.setProperty('--cx',x+'px');fw.style.setProperty('--cy',y+'px');fw.style.setProperty('--ox',x+'px');fw.style.setProperty('--oy',y+'px')}
 if(s===5){setTimeout(()=>{fw.classList.add('clk','press')},700)}
 if(s===6){fw.classList.remove('clk','press')}
 const d=ST[s];s=(s+1)%ST.length;setTimeout(step,d)};step()};
if(motion)document.querySelectorAll('.fw').forEach(run);}
"""
html=open(os.path.join(OUT,'..','myagent-sequenza','index.html')).read()
html=re.sub(r'<style>.*?</style>',lambda m:'<style>'+css+'</style>',html,count=1,flags=re.S)
html=re.sub(r'<main>.*?</main>',lambda m:f'<main><div>{M["TOP"]}</div><div class="tgt"></div>{VARS}<div>{M["REST"]}</div></main>',html,count=1,flags=re.S)
html=re.sub(r'<script>.*?</script>',lambda m:'<script>'+js+'</script>',html,count=1,flags=re.S)
html=html.replace('Dmood · My Agent, sequenza chat e notte','Dmood · AI Flow, prove di animazione')
html=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Prove di animazione della card AI Flow nella homepage Dmood: la lista di sonde e automazioni, il cursore che clicca una sonda con uno zoom, la schermata di impostazione che si compila e la sonda attiva. Tre varianti da votare dalla barra in basso.">',html,count=1)
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html),html.count('class="vr'))
