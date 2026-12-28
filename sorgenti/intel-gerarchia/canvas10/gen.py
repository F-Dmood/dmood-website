# Canvas «dieci proposte per i componenti» (Fabio 28/12 18:53). Uso: python3 gen.py <cartella uscita>
# Regola comune: dentro i componenti una sola misura di testo, stessa altezza, stesso margine, stesso raggio.
import json,sys,pathlib,datetime
OUT=pathlib.Path(sys.argv[1])/'project';OUT.mkdir(parents=True,exist_ok=True)
LI,TX,MU,TI,OFF,CA='#8EFF01','#F2F4F0','#B4B8B1','#26282B','#4A4D52','#121314'
C=[('My Agent.','Affianca le persone nello svolgimento delle attività quotidiane.'),('AI Module.','Esegue compiti specifici, con moduli di base e su misura.'),('AI Flow.','Monitora gli eventi e automatizza le attività operative.'),('AI Connect.','Facilita lo scambio di informazioni e il coordinamento tra dipartimenti.'),('AI Governance.','Garantisce il controllo e la tracciabilità dell’utilizzo dell’AI.')]
I=dict(doc='<path d="M7 3.500h7l4 4v13H7z"/><path d="M10 12h5M10 15.500h5"/>',mail='<path d="M3.5 6h17v12h-17z"/><path d="M4 7l8 6 8-6"/>',bar='<path d="M6 19v-6M12 19V5M18 19v-9"/>',cal='<path d="M4.5 6h15v13.500h-15zM4.5 10h15M8.5 3.500V7M15.5 3.500V7"/>',sea='<circle cx="11" cy="11" r="6"/><path d="M15.5 15.500L20 20"/>',flow='<path d="M4 12h4l3-7 3 14 3-7h3"/>',link='<circle cx="6" cy="12" r="2.8"/><circle cx="18" cy="12" r="2.8"/><path d="M8.8 12h6.4"/>',shi='<path d="M12 3.500l7 2.700v5c0 4.4-3 7.5-7 9-4-1.5-7-4.6-7-9v-5z"/><path d="M9 12l2.2 2.200L15.2 10"/>',ok='<path d="M5 12.500l4.5 4.500L19 7.5"/>',arr='<path d="M5 12h14M13 6l6 6-6 6"/>',user='<circle cx="12" cy="8" r="3.5"/><path d="M5 20c.8-4 3.5-6 7-6s6.2 2 7 6"/>',eur='<path d="M17.5 6.500A7 7 0 1 0 17.5 17.500M4 10.500h9M4 13.500h9"/>',bell='<path d="M6.5 16V11a5.5 5.5 0 0 1 11 0v5l1.5 2H5zM10 20.500h4"/>',box='<path d="M4.5 8L12 4l7.5 4v8L12 20l-7.5-4zM4.5 8L12 12l7.5-4M12 12v8"/>',lock='<path d="M5.5 11h13v9h-13zM8.5 11V8a3.5 3.5 0 0 1 7 0v3"/>',law='<path d="M12 4v16M7.5 20h9M5 7h14M5 7l-2.5 6h5zM19 7l-2.5 6h5z"/>')
def ic(k,s=22,c=LI,w=1.7):return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex: none; display: block">{I[k]}</svg>'
def st(**k):return '; '.join(f"{a.replace('_','-')}: {v}" for a,v in k.items())
def el(x,**k):return f'<div style="{st(**k)}">{x}</div>'
class X:
    def __init__(s,ph):s.ph=ph;s.t=17 if ph else 15;s.H=240 if ph else 258;s.g=10;s.p=18;s.r=14;s.k=44
def T(x,s,c=TX,w=600,**k):return f'<div style="{st(font_size=str(x.t)+"px",line_height="1.25",font_weight=w,letter_spacing="-.015em",color=c,**k)}">{s}</div>'
def tile(x,h,**k):
    d=dict(background=TI,border_radius=f'{x.r}px',padding=f'{x.p}px',box_sizing='border-box',display='flex',min_width='0');d.update(k);return el(h,**d)
def col(x,L,cols=1,**k):
    n=-(-len(L)//cols);return el(''.join(L),display='grid',height=f'{x.H}px',gap=f'{x.g}px',grid_template_columns=f'repeat({cols}, minmax(0, 1fr))',grid_template_rows=f'repeat({n}, minmax(0, 1fr))',**k)
def riga(x,a,b):return tile(x,a+b,align_items='center',justify_content='space-between',gap='12px',padding=f'0 {x.p}px')
def tg(on):return el(el('',width='18px',height='18px',border_radius='50%',background=CA if on else '#B4B8B1'),width='42px',height='24px',box_sizing='border-box',padding='3px',border_radius='99px',background=LI if on else OFF,display='flex',justify_content='flex-end' if on else 'flex-start',flex='none')
def dot(on):return el('',width='12px',height='12px',border_radius='50%',background=LI if on else OFF,flex='none')
def p1(x):
    D=[('doc','Offerta Gamma','Pronta'),('bar','Smart Report','Attivo'),('flow','Fatture scadute','3 trovate'),('link','Acquisti e Legale','Allineati'),('shi','Dati aziendali','Protetti')]
    return [tile(x,ic(i,30)+el(T(x,a)+T(x,b,LI),display='flex',justify_content='space-between',gap='12px'),height=f'{x.H}px',flex_direction='column',justify_content='space-between',padding='22px') for i,a,b in D]
def p2(x):
    r=lambda L:col(x,[riga(x,T(x,a),b) for a,b in L]);v=lambda s,c=MU:T(x,s,c)
    return [r([('Offerta Gamma',ic('ok')),('Report vendite',ic('ok')),('Verbale riunione',dot(0))]),r([('Smart Inbox',ic('mail')),('Smart Report',ic('bar')),('Smart Deadline',ic('cal'))]),r([('Fatture scadute',tg(1)),('Ordini in ritardo',tg(1)),('Nuovo dipendente',tg(0))]),r([('Acquisti',dot(1)),('Legale',dot(1)),('Risorse umane',dot(0))]),r([('Adozione',v('78%',TX)),('Costo per mese',v('1.760 €',TX)),('Dati protetti',v('100%',TX))])]
def p3(x):
    q=lambda L:col(x,[tile(x,ic(i)+T(x,a),flex_direction='column',justify_content='space-between',padding='16px') for i,a in L],2)
    return [q([('doc','Offerte'),('bar','Report'),('cal','Riunioni'),('mail','Risposte')]),q([('mail','Inbox'),('bar','Report'),('cal','Deadline'),('sea','Search')]),q([('eur','Fatture'),('box','Ordini'),('cal','Scadenze'),('bell','Avvisi')]),q([('user','HR'),('law','Legale'),('box','Acquisti'),('eur','Finanza')]),q([('user','Accessi'),('eur','Costi'),('lock','Dati'),('shi','Controlli')])]
def p4(x):
    q=lambda L:col(x,[tile(x,T(x,a,MU,500)+T(x,b),flex_direction='column',justify_content='space-between') for a,b in L])
    return [q([('Richiesta','Prepara l’offerta per Gamma'),('Risultato','Offerta Gamma, pronta')]),q([('Modulo di base','Smart Report'),('Modulo su misura','Smart Tender')]),q([('Evento','Fattura scaduta'),('Azione','Sollecito preparato')]),q([('Acquisti','Ordine approvato'),('Amministrazione','Pagamento pianificato')]),q([('Costo per mese','1.760 €'),('Dati protetti','100%')])]
def p5(x):
    def q(L):return el(''.join(el(T(x,a,TX if o else '#8E918C')+(dot(1) if o else ''),display='flex',align_items='center',justify_content='space-between',border_top='1px solid rgba(255,255,255,.14)') for a,o in L),display='grid',grid_template_rows=f'repeat({len(L)}, minmax(0, 1fr))',height=f'{x.H}px')
    return [q([('Offerta Gamma',1),('Report vendite',0),('Verbale riunione',0),('Agenda di domani',0)]),q([('Smart Inbox',0),('Smart Report',1),('Smart Deadline',0),('Smart Search',0)]),q([('Fatture scadute',1),('Ordini in ritardo',0),('Contratti in scadenza',0),('Nuovo dipendente',0)]),q([('Acquisti',0),('Legale',0),('Amministrazione',1),('Risorse umane',0)]),q([('Accessi',0),('Costi',0),('Modelli usati',0),('Dati protetti',1)])]
def p6(x):
    D=[('3','attività concluse'),('4','moduli attivi'),('12','eventi rilevati'),('5','dipartimenti collegati'),('100%','dati protetti')]
    return [tile(x,f'<div style="{st(font_size="76px",line_height="1",font_weight=600,letter_spacing="-.05em",color=LI)}">{a}</div>'+T(x,b),height=f'{x.H}px',flex_direction='column',justify_content='space-between',padding='22px') for a,b in D]
def p7(x):
    S=['<path d="M22 30h76v44H52L34 90V74H22z"/><path d="M42 52l12 12 24-24" stroke="#8EFF01"/>','<path d="M24 24h32v32H24zM64 64h32v32H64zM24 64h32v32H24z"/><path d="M64 24h32v32H64z" stroke="#8EFF01"/>','<path d="M16 60h22l12-32 20 64 12-32h22"/><circle cx="60" cy="60" r="5" fill="#8EFF01" stroke="none"/>'.replace('<path d="M16','<path d="M16'),'<circle cx="44" cy="60" r="27"/><circle cx="76" cy="60" r="27"/><path d="M60 38.300a27 27 0 0 1 0 43.400a27 27 0 0 1 0-43.400z" stroke="#8EFF01"/>','<path d="M60 18l36 14v26c0 22-15 37-36 45-21-8-36-23-36-45V32z"/><path d="M44 60l12 12 22-23" stroke="#8EFF01"/>']
    return [tile(x,f'<svg width="150" height="150" viewBox="0 0 120 120" fill="none" stroke="#F2F4F0" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{s}</svg>',height=f'{x.H}px',align_items='center',justify_content='center') for s in S]
def p8(x):
    def q(n,on):
        W=780 if n>7 else (294 if x.ph else 344);pw=(W-22)/(n-1);ph=(x.H-22)/4
        return f'<svg width="{W}" height="{x.H}" viewBox="0 0 {W} {x.H}" aria-hidden="true" style="display: block">'+''.join(f'<circle cx="{11+c*pw:.1f}" cy="{11+r*ph:.1f}" r="{11}" fill="{LI if (c,r) in on else "#2B2E32"}"/>' for r in range(5) for c in range(n))+'</svg>'
    n=7 if x.ph else 16
    chk={(1,2),(2,3),(3,2),(4,1),(5,0)} if x.ph else {(5,2),(6,3),(7,4),(8,3),(9,2),(10,1),(11,0)}
    return [q(n,chk),q(7,{(c,r) for c in(1,2,4,5) for r in(0,1,3,4)}),q(7,{(0,3),(1,2),(2,1),(3,2),(4,3),(5,2),(6,1)}),q(7,{(0,1),(0,2),(0,3),(6,1),(6,2),(6,3)}|{(c,2) for c in range(7)}),q(7,{(c,r) for c in range(7) for r in range(5) if c in(0,6) or r in(0,4)}|{(3,2)})]
def p9(x):
    D=[('doc','Offerta Gamma','Pronta da rivedere'),('bar','Smart Report','Report pronto'),('flow','Fattura scaduta','Sollecito preparato'),('link','Contratto firmato','Condiviso con Acquisti'),('shi','Controllo concluso','Accessi verificati')]
    def q(i,a,b):
        b0=lambda y,m,c:el('',position='absolute',left=f'{m}px',right=f'{m}px',top=f'{y}px',height='96px',border_radius='18px',background=c)
        y=(x.H-136)//2
        return el(b0(y+40,36,'#1A1C1E')+b0(y+20,18,'#202225')+el(el(ic(i,22,'#0D0E0F',2),width='48px',height='48px',border_radius='13px',background=LI,display='flex',align_items='center',justify_content='center',flex='none')+el(T(x,a)+T(x,b,MU,500),display='flex',flex_direction='column',gap='4px',min_width='0'),position='absolute',left='0',right='0',top=f'{y}px',height='96px',box_sizing='border-box',padding='0 18px',border_radius='18px',background='#2B2E32',display='flex',align_items='center',gap='14px'),position='relative',height=f'{x.H}px')
    return [q(*d) for d in D]
def p10(x):
    def q(L):return el(''.join(el(el(T(x,a)+T(x,f'{n}%',MU),display='flex',justify_content='space-between')+el(el('',width=f'{n}%',height='100%',border_radius='99px',background=LI if j==0 else '#A9ADA4'),height='10px',border_radius='99px',background='#2B2E32'),display='flex',flex_direction='column',gap='14px') for j,(a,n) in enumerate(L)),display='flex',flex_direction='column',justify_content='space-between',height=f'{x.H}px')
    return [q([('Offerta Gamma',100),('Report vendite',60),('Verbale riunione',30)]),q([('Smart Inbox',82),('Smart Report',64),('Smart Search',45)]),q([('Fatture',90),('Ordini',70),('Scadenze',50)]),q([('Acquisti',85),('Legale',66),('Risorse umane',48)]),q([('Dati protetti',100),('Adozione',78),('Budget usato',62)])]
P=[('Un solo riquadro',p1),('Tre righe',p2),('Quattro riquadri',p3),('Due riquadri',p4),('Elenco a filetti',p5),('Una cifra',p6),('Un segno',p7),('Punti',p8),('Notifica',p9),('Barre',p10)]
HF='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400..800&amp;display=swap">'
def card(c,inn,ph,span=None):
    a,b=c;f=23 if ph else 22
    return el(f'<h2 style="{st(margin="0",font_size=f"{f}px",line_height="1.18",letter_spacing="-.03em",font_weight=600,color="#ADAEB0",min_height="0" if ph else "78px")}"><span style="display: block; color: #F2F4F0; font-weight: 700">{a}</span>{b}</h2>'+inn,box_sizing='border-box',background=CA,border='1px solid rgba(255,255,255,.1)',border_radius='24px',padding='24px' if ph else '34px',display='flex',flex_direction='column',justify_content='space-between',gap='24px',min_width='0',**({'grid-column':f'span {span}'} if span else {}))
def pagina(t,body,w,h):
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>{t}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{HF}
<style>
body{{margin:0}}
a{{color:#8EFF01}}a:hover{{color:#A9FF45}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
DW,DH,PW,PH=1362,976,390,int(sys.argv[2]) if len(sys.argv)>2 else 2150
F="'Hanken Grotesk', system-ui, sans-serif"
boards={};order=[];notes={}
for n,(t,f) in enumerate(P,1):
    x0=((n-1)%5)*(DW+PW+80+200);y0=((n-1)//5)*(PH+420)
    for ph in(0,1):
        x=X(ph);S=f(x);w,h=(PW,PH) if ph else (DW,DH)
        g=''.join(card(C[i],S[i],ph,None if ph else (8 if i==0 else 4)) for i in range(5))
        body=el(g,width=f'{w}px',height=f'{h}px',box_sizing='border-box',padding='24px' if ph else '40px',background='#000',font_family=F,display='grid' if not ph else 'flex',**({'grid_template_columns':'repeat(12, minmax(0, 1fr))','grid_template_rows':'repeat(2, minmax(0, 1fr))','gap':'20px'} if not ph else {'flex_direction':'column','gap':'14px'}))
        name='Main.dc.html' if n==1 and not ph else f'{n:02d}-{"telefono" if ph else "desktop"}.dc.html'
        ti=f'{n} · {t}, {"telefono" if ph else "desktop"}'
        (OUT/name).write_text(pagina(ti,body,w,h));boards[name]=dict(x=x0+(DW+80 if ph else 0),y=y0,w=w,h=h,title=ti);order.append(name)
    notes[f't{n}']=dict(x=x0,y=y0-240,text=f'{n}. {t}',kind='title1',maxW=DW)
json.dump({'v':3,'createdOnFiles':{'v':1,'at':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')},'title':'Dmood Intelligence, dieci proposte per i componenti','launch':{'view':'canvas'},'pages':[],'boards':boards,'order':order,'notes':notes,'designSystems':[]},open(OUT/'canvas.json','w'),ensure_ascii=False,indent=1)
