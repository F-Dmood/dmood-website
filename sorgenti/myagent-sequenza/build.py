# My Agent, sequenza in tre schermate con dissolvenza (Fabio, 2026-12-14):
# 1 chat: la persona chiede, l'agente "Ci lavoro stanotte." · 2 notte: orario grande che cambia, contatore,
# attività svolte · 3 di nuovo la chat: l'agente mostra il report e la conversazione continua.
import os,json,re
OUT=os.path.dirname(os.path.abspath(__file__))
MA=os.path.join(OUT,'..','myagent-dieci','build.py')
g={'__file__':MA,'__name__':'lib'}
exec(open(MA).read(),g)
css=g['css'];page=g['page']
def t(cls,x,d): return f'<div class="{cls}" data-t style="--t:{d}s">{x}</div>'
ME1="Per domattina mi servono gli ordini in ritardo e le bozze dei solleciti."
AG1="Ci lavoro stanotte."
def S1(): return '<div class="ph3 on" data-s="0"><p class="tm">18:40</p>'+t('msg',ME1,.4)+t('agm',AG1,1.8)+'</div>'
def S2(): return ('<div class="ph3 nt3" data-s="1"><div class="clk3">'+''.join(f'<span style="--j:{j}">{h}</span>' for j,h in enumerate(['19:00','23:00','03:00','07:00']))+
  '</div><div class="cnt"><b class="nn3"></b><span>attività completate</span></div>'+''.join(t('stp',f'<b>✓</b> {x}',1+j*1.4) for j,x in enumerate(["212 ordini verificati nell'ERP","6 ritardi individuati","6 bozze di sollecito preparate"]))+'</div>')
REP='<p class="rt">Ordini in ritardo · 6</p>'+''.join(f'<div class="rr"><span>{a}</span><em>{b}</em></div>' for a,b in [('Fornitore Alfa · ordine 4821','5 giorni'),('Beta Logistica · ordine 4790','3 giorni'),('Gamma Srl · ordine 4802','2 giorni')])+'<p class="rm">+ altri 3 · 6 solleciti pronti</p>'
DOC='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 2h8l6 6v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2z" fill="currentColor"/><path d="M14 2v6h6" fill="#0E1A12" opacity=".35"/></svg>'
ATT='<div class="dp"><i class="h"></i>'+''.join(f'<i style="--w:{w}%"></i>' for w in [90,80,86,60])+'<i class="tb2"></i>'+''.join(f'<i style="--w:{w}%"></i>' for w in [84,72])+'</div><div class="dn"><b>Report ordini in ritardo.pdf</b><span>PDF · 2 pagine</span></div>'  # Fabio: documento verticale piccolo
def S3(): return ('<div class="ph3" data-s="2"><div class="old"><div class="msg">'+ME1+'</div><div class="agm">'+AG1+'</div></div><p class="tm c">07:55</p>'+
  t('agm','Buongiorno, ecco il report.',.5)+t('att',ATT,1.3)+t('msg','Perfetto, invia i solleciti.',3)+t('agm','Inviati. Segnalo le risposte appena arrivano.',4.2)+'</div>')
def V1(): return '<div class="sh"><i></i>My Agent · sempre attivo</div><div class="seq">'+S1()+S2()+S3()+'</div>'
V=[("Chat, notte, chat · card chiare","Chat della sera; dissolvenza sulla notte con orario, contatore e attività; dissolvenza di nuovo sulla chat, dove l'agente mostra il report e la conversazione continua.",V1)]
EXTRA=r'''
.ma .cd{min-height:560px}
.ma .cd .scr{min-height:0}
.seq{position:relative;flex:1;min-height:430px;overflow:hidden}  /* Fabio: card meno alte */
.ph3[data-s="2"]{justify-content:flex-end}
.ph3{position:absolute;inset:0;display:flex;flex-direction:column;gap:12px;opacity:0;transition:opacity .9s var(--ease)}.ph3.on{opacity:1}
.ph3 [data-t]{opacity:0;transform:translateY(10px);transition:opacity .6s var(--ease),transform .6s var(--ease)}
.ph3.on [data-t]{opacity:1;transform:none;transition-delay:var(--t)}
.scr .ph3 [style*="--d"]{animation:none!important}
.agm{align-self:flex-start;background:#1A3022;color:#EEF2EA;padding:10px 14px;border-radius:14px 14px 14px 4px;max-width:85%;font-weight:500;border:1px solid #2F4D37}
.tm.c{align-self:center;margin:4px 0}
.old{display:flex;flex-direction:column;gap:10px;opacity:.45}
.clk3{position:relative;height:80px}.clk3 span{position:absolute;left:0;top:0;font-size:68px;font-weight:600;letter-spacing:-.05em;line-height:1;opacity:0}
.ph3.on .clk3 span{animation:k3 1.5s var(--ease) both;animation-delay:calc(var(--j)*1.5s)}.ph3.on .clk3 span[style*="--j:3"]{animation-name:k3l}
@keyframes k3{0%{opacity:0;transform:translateY(24px)}20%,80%{opacity:1;transform:none}100%{opacity:0;transform:translateY(-24px)}}
@keyframes k3l{0%{opacity:0;transform:translateY(24px)}20%,100%{opacity:1;transform:none}}
.nn3{--n:0;counter-reset:n var(--n);font-size:40px;font-weight:600;color:#8EFF01;letter-spacing:-.04em}.nn3::after{content:counter(n)}
.ph3.on .nn3{animation:c4 5.4s linear both}@keyframes c4{to{--n:14}}
.rep{background:#1A3022;border:1px solid #2F4D37;border-radius:14px;padding:14px 16px;display:flex;flex-direction:column;gap:8px;max-width:92%}
.rt{margin:0 0 2px;font-weight:600}.rr{display:flex;justify-content:space-between;gap:12px;font-size:14px;padding-top:8px;border-top:1px solid #2F4D37}.rr em{font-style:normal;color:#C9F59A;font-weight:600;white-space:nowrap}.rm{margin:2px 0 0;font-size:13px;color:#93A396}

.att{align-self:flex-start;display:flex;align-items:flex-end;gap:12px;background:none!important;border:0!important;padding:0}
.dp{width:86px;height:116px;flex:none;background:#EEF2EA;border-radius:6px;padding:10px 9px;display:flex;flex-direction:column;gap:5px;box-shadow:0 8px 20px -8px rgba(0,0,0,.6)}
.dp i{display:block;height:4px;border-radius:3px;background:#C9D3C6;width:var(--w)}.dp i.h{height:7px;width:62%;background:#0E1A12;margin-bottom:3px}.dp i.tb2{height:18px;width:100%;background:#DDE6D9;margin:3px 0}
.dn b{display:block;font-size:13px}.dn span{font-size:12px;color:#93A396}
.atf{display:flex;gap:12px;align-items:center;padding:12px 14px}.atf svg{width:34px;height:34px;color:#8EFF01;flex:none}.atf b{display:block;font-size:14px}.atf span{font-size:12px;color:#93A396}
.atp{background:#EEF2EA;margin:0 14px 14px;border-radius:8px;padding:12px;display:flex;flex-direction:column;gap:7px}.atp i{display:block;height:6px;border-radius:4px;background:#C9D3C6;width:var(--w)}.atp i:first-child{height:9px;background:#0E1A12;width:50%}
/* card scure su livelli di verde (Fabio, 2026-12-14) */
body.vd .night .dk1 .cd,body.vd .night .dk2 .cd{background:#17291D!important;color:#EEF2EA!important}
.dk1 .cd .txt,.dk1 .cd .bl,.dk2 .cd .txt,.dk2 .cd .bl{color:#A3B5A6!important}
.dk1 .cd .ic,.dk2 .cd .ic{background:#24402D!important;color:var(--lime)!important}
.dk1 .pill,.dk2 .pill{border-color:rgba(238,242,234,.25)}.dk1 .pill:hover,.dk2 .pill:hover{border-color:var(--lime);color:var(--lime)}
.dk1 .scr{background:#0A140D;box-shadow:inset 0 0 0 1px rgba(238,242,234,.06)}
.dk1 :is(.stp,.ev,.ho,.agm,.rep){background:#1F3526!important;border-color:#2F4D37}
.dk2 .scr{background:#213B29;box-shadow:none}
.dk2 :is(.stp,.ev,.ho,.agm){background:#2C4A34!important;border-color:#3A5C42!important}.dk2 .msg{background:#8EFF01;color:#0E1A12}
.dk2 .br div{background:#2C4A34}.dk2 .ho u{background:#3A5C42}.dk2 .ev em{background:#3A5C42}
.dk2 .sh,.dk2 .tm,.dk2 .pv,.dk2 .cnt span{color:#A3B5A6}
@media(prefers-reduced-motion:reduce){.ph3{opacity:0}.ph3[data-s="2"]{opacity:1}.ph3[data-s="2"] [data-t]{opacity:1;transform:none}}
'''
css+=EXTRA
V+=[("Card scure · schermo più scuro","Card verde scuro sul verdone; schermata ancora più scura; messaggi e righe su un verde intermedio.",V1),
("Card scure · schermo più chiaro","Card verde scuro sul verdone; schermata un tono più chiara della card; messaggi su un verde più chiaro ancora.",V1)]
VC=['lt','lt dk1','lt dk2']
VARS=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">{page(f).replace("c2 blk lt ma","c2 blk ma "+VC[i])}</div>' for i,(_,_,f) in enumerate(V))
META=json.dumps([[n,d] for n,d,_ in V],ensure_ascii=False)
js=g['js'].replace('myagent-v1/','myagent-seq-v1/').replace(g['META'],META)
js+=r"""
{const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const D=[3300,7000,8500];  // Fabio: pausa più breve dopo la risposta alla prima chat
document.querySelectorAll('.seq').forEach(sq=>{if(!motion)return;const ph=[...sq.querySelectorAll('.ph3')];let i=0;
 const go=()=>{ph.forEach((p,j)=>p.classList.toggle('on',j===i));const d=D[i];i=(i+1)%ph.length;setTimeout(go,d)};go()});}
"""
html=open(os.path.join(OUT,'..','myagent-dieci','index.html')).read()
html=re.sub(r'<style>.*?</style>',lambda m:'<style>'+css+'</style>',html,count=1,flags=re.S)
html=re.sub(r'<main>.*?</main>',lambda m:f'<main><div>{g["TOP"]}</div><div class="tgt"></div>{VARS}<div>{g["REST"]}</div></main>',html,count=1,flags=re.S)
html=re.sub(r'<script>.*?</script>',lambda m:'<script>'+js+'</script>',html,count=1,flags=re.S)
html=html.replace('Dmood · My Agent, 10 animazioni','Dmood · My Agent, sequenza chat e notte')
html=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Animazione di My Agent nella homepage Dmood in tre schermate con dissolvenza: la sera la persona chiede all\'agente, di notte l\'orario corre e le attività si completano, al mattino l\'agente mostra il report nella stessa chat e la conversazione continua.">',html,count=1)
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html))
