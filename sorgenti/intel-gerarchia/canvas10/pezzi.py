# 50 interni, 10 per componente (Fabio 28/12 19:00): diversi tra loro, stesso sistema di misure.
# Sistema: testo 15, testo grande 26, icone 22, riquadri raggio 14, margine 18, spazio 10. Su telefono tutto x1,15 (zoom del sito).
LI,TX,MU,TI,OFF,CA='#8EFF01','#F2F4F0','#B4B8B1','#26282B','#4A4D52','#121314'
I=dict(doc='<path d="M7 3.5h7l4 4v13H7z"/><path d="M10 12h5M10 15.5h5"/>',mail='<path d="M3.5 6h17v12h-17z"/><path d="M4 7l8 6 8-6"/>',bar='<path d="M6 19v-6M12 19V5M18 19v-9"/>',cal='<path d="M4.5 6h15v13.5h-15zM4.5 10h15M8.5 3.5V7M15.5 3.5V7"/>',sea='<circle cx="11" cy="11" r="6"/><path d="M15.5 15.5L20 20"/>',flow='<path d="M4 12h4l3-7 3 14 3-7h3"/>',shi='<path d="M12 3.5l7 2.7v5c0 4.4-3 7.5-7 9-4-1.5-7-4.6-7-9v-5z"/><path d="M9 12l2.2 2.2L15.2 10"/>',ok='<path d="M5 12.5l4.5 4.5L19 7.5"/>',arr='<path d="M5 12h14M13 6l6 6-6 6"/>',giu='<path d="M12 5v14M6 13l6 6 6-6"/>',su='<path d="M12 19V5M6 11l6-6 6 6"/>',user='<circle cx="12" cy="8" r="3.5"/><path d="M5 20c.8-4 3.5-6 7-6s6.2 2 7 6"/>',eur='<path d="M17.5 6.5A7 7 0 1 0 17.5 17.5M4 10.5h9M4 13.5h9"/>',box='<path d="M4.5 8L12 4l7.5 4v8L12 20l-7.5-4zM4.5 8L12 12l7.5-4M12 12v8"/>',lock='<path d="M5.5 11h13v9h-13zM8.5 11V8a3.5 3.5 0 0 1 7 0v3"/>',law='<path d="M12 4v16M7.5 20h9M5 7h14M5 7l-2.5 6h5zM19 7l-2.5 6h5z"/>',piu='<path d="M12 5v14M5 12h14"/>',db='<ellipse cx="12" cy="6" rx="7" ry="2.7"/><path d="M5 6v12c0 1.5 3.1 2.7 7 2.7s7-1.2 7-2.7V6M5 12c0 1.5 3.1 2.7 7 2.7s7-1.2 7-2.7"/>')
def st(k):return '; '.join(f"{a.strip('_').replace('_','-')}: {v}" for a,v in k.items())
class X:
    def __init__(s,sc=1,wide=False):s.s=sc;s.w=wide
    def z(s,n):
        v=round(n*s.s,1);return f'{v:g}px'
def el(h,**k):return f'<div style="{st(k)}">{h}</div>'
def ic(x,k,c=LI,n=22,w=1.7):return f'<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="width: {x.z(n)}; height: {x.z(n)}; flex: none; display: block">{I[k]}</svg>'
def T(x,s,c=TX,w=600,**k):return el(s,**{**dict(font_size=x.z(15),line_height='1.25',font_weight=w,letter_spacing='-.015em',color=c),**k})
def G(x,s,c=TX,**k):return el(s,**{**dict(font_size=x.z(26),line_height='1.15',font_weight=600,letter_spacing='-.035em',color=c),**k})
def L(x,s,**k):return T(x,s,MU,500,**k)
def tile(x,h,**k):return el(h,**{**dict(background=TI,border_radius=x.z(14),padding=x.z(18),box_sizing='border-box',min_width='0',min_height='0'),**k})
def full(x,h,**k):return tile(x,h,**{**dict(height='100%',display='flex',flex_direction='column',justify_content='space-between'),**k})
def griglia(x,L_,c=1,r=None,**k):
    r=r or -(-len(L_)//c);return el(''.join(L_),**{**dict(display='grid',height='100%',gap=x.z(10),grid_template_columns=f'repeat({c}, minmax(0, 1fr))',grid_template_rows=f'repeat({r}, minmax(0, 1fr))'),**k})
def fila(h,**k):return el(h,**{**dict(display='flex',align_items='center'),**k})
def riga(x,a,b=''):return tile(x,a+b,display='flex',align_items='center',justify_content='space-between',gap=x.z(12),padding=f'0 {x.z(18)}')
def tg(x,on):return el(el('',width=x.z(16),height=x.z(16),border_radius='50%',background=CA if on else MU),width=x.z(38),height=x.z(22),box_sizing='border-box',padding=x.z(3),border_radius='99px',background=LI if on else OFF,display='flex',justify_content='flex-end' if on else 'flex-start',flex='none')
def dot(x,c=LI,n=12,**k):return el('',**{**dict(width=x.z(n),height=x.z(n),border_radius='50%',background=c,flex='none'),**k})
def tondo(x,k,on=0,n=44,**s):return el(ic(x,k,'#0D0E0F' if on else TX),**{**dict(width=x.z(n),height=x.z(n),border_radius='50%',background=LI if on else '#3A3D41',display='flex',align_items='center',justify_content='center',flex='none',box_sizing='border-box'),**s})
def bolla(x,t,on=1,**k):return el(t,**{**dict(font_size=x.z(15),line_height='1.25',font_weight=600,letter_spacing='-.015em',color='#0D0E0F' if on else TX,background=LI if on else '#3A3D41',padding=f'{x.z(12)} {x.z(16)}',border_radius=f'{x.z(18)} {x.z(18)} {x.z(5)} {x.z(18)}' if on else f'{x.z(18)} {x.z(18)} {x.z(18)} {x.z(5)}',align_self='flex-end' if on else 'flex-start'),**k})
def pil(x,t,on=0):return el(t,font_size=x.z(15),line_height=x.z(34),font_weight=600,letter_spacing='-.015em',color='#0D0E0F' if on else TX,background=LI if on else '#3A3D41',padding=f'0 {x.z(14)}',border_radius='99px',white_space='nowrap')
def foglio(x,ev=(),w=74):
    R=[('h',55),(0,100),(0,72),(1,100),(0,100),(0,64),(1,82),(0,100)]
    return el(''.join(el('',height=x.z(5 if a=='h' else 3),width=f'{b}%',border_radius='3px',background='#0D0E0F' if a=='h' else ('#5FB000' if i in ev else '#C3C7C0')) for i,(a,b) in enumerate(R)),width=x.z(w),aspect_ratio='1 / 1.3',box_sizing='border-box',padding=x.z(10),background='#EEF2EA',border_radius=x.z(6),display='flex',flex_direction='column',justify_content='space-between',flex='none')
def svg(b,vb,**k):return f'<svg viewBox="{vb}" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="{st({**dict(display="block"),**k})}">{b}</svg>'
def barra(x,n,c=LI,h=10):return el(el('',width=f'{n}%',height='100%',border_radius='99px',background=c),height=x.z(h),border_radius='99px',background='#3A3D41')
def anello(x,n,d,inn):return el(svg(f'<circle cx="60" cy="60" r="52" stroke="#3A3D41" stroke-width="9"/><circle cx="60" cy="60" r="52" stroke="{LI}" stroke-width="9" pathLength="100" stroke-dasharray="{n} 100" transform="rotate(-90 60 60)"/>','0 0 120 120',width='100%',height='100%')+el(inn,position='absolute',inset='0',display='flex',flex_direction='column',align_items='center',justify_content='center'),position='relative',width=x.z(d),height=x.z(d),flex='none')
def due(x,a,b,mez=''):return el(''.join(tile(x,L(x,p)+T(x,q),display='flex',flex_direction='column',justify_content='space-between') for p,q in(a,b))+mez,display='grid',position='relative',height='100%',gap=x.z(10),grid_template_rows='repeat(2, minmax(0, 1fr))')
def passi(x,S,**k):
    n=len(S);o=[]
    for i,(t,c) in enumerate(S):
        g=el(('' if i==n-1 else el('',position='absolute',left='50%',top='50%',width='2px',margin_left='-1px',height=f'calc(100% + 2px)',background=LI if S[i+1][1] and c else OFF))+dot(x,LI if c else OFF,14,position='relative'),position='relative',width=x.z(14),align_self='stretch',display='flex',align_items='center',flex='none')
        o.append(fila(g+T(x,t,TX if c else MU),gap=x.z(14),align_items='center'))
    return el(''.join(o),**{**dict(display='grid',grid_template_rows=f'repeat({n}, minmax(0, 1fr))',flex='1',min_height='0'),**k})
def orari(x,S):return griglia(x,[riga(x,fila(L(x,a,width=x.z(46),font_variant_numeric='tabular-nums')+T(x,b),gap=x.z(8),min_width='0'),dot(x) if c else '') for a,b,c in S])

def agente(x):
    w=x.w;c={}
    off=lambda s:el(foglio(x)+el(T(x,'Offerta Gamma')+T(x,s,LI),display='flex',flex_direction='column',gap=x.z(4)),display='flex',align_items='flex-end',gap=x.z(16))
    c['Una richiesta, un documento']=full(x,bolla(x,'Prepara l’offerta Gamma')+off('Pronta'))
    c['Una conversazione']=full(x,bolla(x,'Prepara l’offerta Gamma')+bolla(x,'Pronta. Procedo con l’invio?',0)+bolla(x,'Sì, inviala'),gap=x.z(8))
    c['Le attività affidate']=griglia(x,[riga(x,T(x,'Offerta Gamma'),ic(x,'ok')),riga(x,T(x,'Report vendite'),ic(x,'ok')),riga(x,T(x,'Verbale riunione'),L(x,'In corso'))])
    c['Affidare un’attività']=full(x,fila(pil(x,'Offerta')+pil(x,'Report')+(pil(x,'Verbale') if w else ''),gap=x.z(8))+fila(L(x,'Affida un’attività')+tondo(x,'su',1,40),justify_content='space-between',background=CA,border_radius='99px',padding=f'{x.z(7)} {x.z(7)} {x.z(7)} {x.z(20)}'))
    c['Il risultato da approvare']=full(x,off('Da approvare')+fila(''.join(el(t,flex='1' if not w else '0 0 '+x.z(150),text_align='center',font_size=x.z(15),line_height=x.z(42),font_weight=600,letter_spacing='-.015em',border_radius='99px',background=b,color=f) for t,b,f in(('Approva',LI,'#0D0E0F'),('Modifica','#3A3D41',TX))),gap=x.z(8)))
    c['La giornata']=orari(x,[('09:00','Report vendite',0),('11:00','Offerta Gamma',1),('15:00','Riunione Delta',0)])
    c['L’avanzamento']=full(x,el(T(x,'Offerta Gamma')+L(x,'Revisione in corso'),display='flex',flex_direction='column',gap=x.z(4))+el(fila(G(x,'2 di 3'),margin_bottom=x.z(14))+fila(''.join(el('',flex='1',height=x.z(10),border_radius='99px',background=b) for b in(LI,LI,'#3A3D41')),gap=x.z(6))))
    cer=''.join(f'<circle cx="80" cy="80" r="{r}" stroke="{LI}" stroke-opacity="{o}" stroke-width="2"/>' for r,o in((30,.7),(50,.4),(70,.18)))+f'<circle cx="80" cy="80" r="13" fill="{LI}"/>'
    c['Sempre attivo']=full(x,svg(cer,'0 0 160 160',width=x.z(150),height=x.z(150),align_self='center',margin='0 auto')+fila(T(x,'Sempre attivo')+L(x,'24 ore su 24'),justify_content='space-between',gap=x.z(8)),padding=f'{x.z(14)} {x.z(18)} {x.z(18)}')
    lin=el('',position='absolute',left=x.z(22),right=x.z(22),top='50%',height='2px',margin_top='-1px',background=OFF)
    c['I sistemi collegati']=full(x,el(lin+fila(''.join(tondo(x,k,k=='user',position='relative') for k in(('mail','cal','user','doc','db') if w else ('mail','user','doc','db'))),justify_content='space-between',position='relative'),position='relative',margin=f'{x.z(38)} 0 0')+el(T(x,'Email, documenti, gestionale')+L(x,'Un solo assistente'),display='flex',flex_direction='column',gap=x.z(4)))
    A=[14,26,44,70,38,58,90,62,34,76,48,28,56,36,20]*(3 if w else 1)
    c['Una richiesta a voce']=full(x,fila(''.join(el('',flex='1',max_width=x.z(7),height=f'{a}%',border_radius='99px',background=LI if i<len(A)*.62 else OFF) for i,a in enumerate(A)),height=x.z(120),justify_content='space-between',gap=x.z(4))+el(T(x,'«Prepara l’offerta Gamma»')+L(x,'In ascolto'),display='flex',flex_direction='column',gap=x.z(4)))
    return c
def modulo(x):
    c={};q=lambda k,t:tile(x,ic(x,k)+T(x,t),display='flex',flex_direction='column',justify_content='space-between',padding=x.z(15))
    c['Quattro moduli']=griglia(x,[q('mail','Inbox'),q('bar','Report'),q('cal','Deadline'),q('sea','Search')],2)
    c['Di base e su misura']=due(x,('Di base','Smart Report'),('Su misura','Smart Tender'))
    c['Un compito, un risultato']=due(x,('Contratto','42 pagine'),('Smart Deadline','5 scadenze trovate'),tondo(x,'giu',1,42,position='absolute',right=x.z(18),top='50%',transform='translateY(-50%)',border=f'{x.z(5)} solid {CA}'))
    c['I dati estratti']=full(x,fila(foglio(x,(2,4,6),104)+el(''.join(el(L(x,a)+T(x,b)) for a,b in(('Importo','18.400 €'),('Scadenza','31 marzo'))),display='flex',flex_direction='column',gap=x.z(14)),gap=x.z(20),height='100%'),justify_content='center')
    P=[('mail',0),('bar',0),('cal',0),('sea',0),('piu',1),('',0)]
    c['Un catalogo che cresce']=griglia(x,[tile(x,ic(x,k,'#0D0E0F' if o else TX,26) if k else '',display='flex',align_items='center',justify_content='center',background=LI if o else (TI if k else 'transparent'),**({} if k else {'border':f'1.5px dashed {OFF}'})) for k,o in P],3)
    c['L’elenco dei moduli']=griglia(x,[tile(x,ic(x,k)+T(x,t),display='flex',align_items='center',gap=x.z(14),padding=f'0 {x.z(18)}') for k,t in(('mail','Smart Inbox'),('bar','Smart Report'),('cal','Smart Deadline'))])
    c['Smart Report']=full(x,fila(''.join(el('',flex='1',height=f'{a}%',border_radius=x.z(6),background=LI if i==5 else OFF) for i,a in enumerate((38,52,46,64,72,100))),align_items='flex-end',height=x.z(140),gap=x.z(8))+fila(T(x,'Smart Report')+T(x,'Pronto',LI),justify_content='space-between'))
    c['Smart Inbox']=griglia(x,[riga(x,fila(ic(x,'mail',MU)+T(x,a),gap=x.z(12)),dot(x) if o else '') for a,o in(('Ordine',1),('Reclamo',0),('Fattura',0))])
    c['Smart Search']=griglia(x,[tile(x,ic(x,'sea')+T(x,'Clausola di recesso'),display='flex',align_items='center',gap=x.z(12),border_radius='99px',padding=f'0 {x.z(20)}'),tile(x,T(x,'Contratto Gamma')+L(x,'Pagina 12, articolo 8')+el('',height=x.z(6),width='70%',border_radius='99px',background=LI,margin_top=x.z(8)),display='flex',flex_direction='column',justify_content='center',gap=x.z(4))],grid_template_rows='minmax(0, 1fr) minmax(0, 2fr)')
    c['Smart Deadline']=full(x,el(''.join(el('',background=LI if i in(9,18,24) else '#3A3D41',border_radius=x.z(5)) for i in range(28)),display='grid',grid_template_columns='repeat(7, minmax(0, 1fr))',grid_template_rows='repeat(4, minmax(0, 1fr))',gap=x.z(6),height=x.z(146))+fila(T(x,'Smart Deadline')+L(x,'3 scadenze'),justify_content='space-between'))
    return c
def flow(x):
    c={}
    c['Gli eventi monitorati']=griglia(x,[riga(x,T(x,a),tg(x,o)) for a,o in(('Fatture scadute',1),('Ordini in ritardo',1),('Nuovo dipendente',0))])
    c['Quando e allora']=due(x,('Quando','Una fattura scade'),('Allora','Prepara il sollecito'))
    c['La soglia superata']=full(x,svg(f'<path d="M0 40H300" stroke="{OFF}" stroke-width="2" stroke-dasharray="2 8"/><path d="M4 112C40 108 60 84 92 90S140 118 172 88 214 40 248 26" stroke="{TX}" stroke-width="3"/><circle cx="248" cy="26" r="9" fill="{LI}"/>','0 0 300 130',width='100%',height=x.z(140))+fila(T(x,'Ritardi di consegna')+T(x,'Avviso',LI),justify_content='space-between',gap=x.z(8)))
    c['Dall’evento all’azione']=full(x,passi(x,[('Ordine ricevuto',1),('Disponibilità verificata',1),('Conferma inviata',1)]),padding=f'{x.z(8)} {x.z(18)}')
    def pila(k,a,b):return el(el('',position='absolute',left='11%',right='11%',bottom='20%',height=x.z(90),border_radius=x.z(14),background='#1A1C1E')+el('',position='absolute',left='5.5%',right='5.5%',bottom='27%',height=x.z(90),border_radius=x.z(14),background='#202225')+tile(x,el(ic(x,k,'#0D0E0F',22,2),width=x.z(44),height=x.z(44),border_radius=x.z(12),background=LI,display='flex',align_items='center',justify_content='center',flex='none')+el(T(x,a)+L(x,b),display='flex',flex_direction='column',gap=x.z(3)),position='absolute',left='0',right='0',bottom='35%',height=x.z(92),display='flex',align_items='center',gap=x.z(14)),position='relative',height='100%')
    c['Un avviso']=pila('flow','Fattura scaduta','Sollecito preparato')
    R=''.join(f'<path d="M{150-r} 150A{r} {r} 0 0 1 {150+r} 150" stroke="{OFF}" stroke-width="2"/>' for r in(46,86,126))
    c['Il radar']=full(x,svg(R+f'<path d="M150 150L222 47" stroke="{LI}" stroke-width="2.5"/><circle cx="150" cy="150" r="5" fill="{TX}"/><circle cx="199" cy="80" r="8" fill="{LI}"/><circle cx="92" cy="86" r="6" fill="{MU}"/><circle cx="110" cy="128" r="6" fill="{MU}"/>','0 14 300 144',width='100%',height=x.z(158))+fila(T(x,'3 eventi rilevati'),justify_content='center'))
    c['Un’attività ricorrente']=full(x,el(''.join(el(L(x,g,text_align='center')+el(ic(x,'ok','#0D0E0F',20,2.2) if o else '',height=x.z(64),border_radius=x.z(10),background=LI if o else '#3A3D41',display='flex',align_items='center',justify_content='center'),display='grid',gap=x.z(8)) for g,o in zip('LMMGV',(1,0,0,0,0))),display='grid',grid_template_columns='repeat(5, minmax(0, 1fr))',gap=x.z(8))+el(T(x,'Report settimanale')+L(x,'Ogni lunedì'),display='flex',flex_direction='column',gap=x.z(4)))
    c['Il registro']=orari(x,[('08:12','Ordine ricevuto',0),('08:13','Scorte verificate',0),('08:14','Conferma inviata',1)])
    c['La regola scritta']=full(x,G(x,f'Se una fattura scade, <span style="color: {LI}">prepara il sollecito.</span>')+fila(T(x,'Flow attivo')+tg(x,1),justify_content='space-between'))
    c['Gli eventi di oggi']=full(x,el(G(x,'12')+T(x,'eventi rilevati oggi',margin_top=x.z(4)))+fila(''.join(el('',flex='1',height=f'{a}%',border_radius='99px',background=LI if a>80 else OFF) for a in(20,34,26,50,40,88,60,44,100,52,30,24)),align_items='flex-end',height=x.z(96),gap=x.z(6)))
    return c
def connect(x):
    c={};N=['HR','AMM','LEG','ACQ'];M=['x110','0x01','10x0','010x']
    c['La matrice']=el('<div></div>'+''.join(L(x,t,text_align='center',align_self='center') for t in N)+''.join(L(x,t,align_self='center')+''.join(el('',border_radius=x.z(9),background={'x':'transparent','1':LI,'0':TI}[v]) for v in r) for t,r in zip(N,M)),display='grid',height='100%',grid_template_columns=f'{x.z(36)} repeat(4, minmax(0, 1fr))',grid_template_rows=f'{x.z(20)} repeat(4, minmax(0, 1fr))',gap=x.z(8))
    c['Il passaggio di consegne']=due(x,('Acquisti','Ordine approvato'),('Amministrazione','Pagamento pianificato'),tondo(x,'giu',1,42,position='absolute',right=x.z(18),top='50%',transform='translateY(-50%)',border=f'{x.z(5)} solid {CA}'))
    q=lambda k,t:tile(x,ic(x,k)+T(x,t),display='flex',flex_direction='column',justify_content='space-between',padding=x.z(15))
    c['Quattro dipartimenti']=griglia(x,[q('user','HR'),q('eur','Finanza'),q('law','Legale'),q('box','Acquisti'),el('',position='absolute',left='50%',top='50%',width=x.z(42),height=x.z(42),box_sizing='border-box',transform='translate(-50%, -50%)',border_radius='50%',background=LI,border=f'{x.z(5)} solid {CA}')],2,2,position='relative')
    c['I collegamenti attivi']=griglia(x,[tile(x,T(x,a,width=x.z(66))+ic(x,'arr',LI,20)+T(x,b),display='flex',align_items='center',gap=x.z(12),padding=f'0 {x.z(18)}') for a,b in(('Acquisti','Legale'),('Legale','Finanza'),('HR','Finanza'))])
    c['L’area in comune']=full(x,svg(f'<circle cx="84" cy="66" r="58" stroke="{TX}" stroke-width="2.5"/><circle cx="156" cy="66" r="58" stroke="{TX}" stroke-width="2.5"/><path d="M120 20.5a58 58 0 0 1 0 91a58 58 0 0 1 0-91z" fill="{LI}"/>'.replace('20.5','20.5'),'22 4 196 124',width='100%',height=x.z(158))+fila(T(x,'Acquisti')+T(x,'Legale'),justify_content='space-between'))
    c['Una pratica che avanza']=full(x,passi(x,[('Acquisti',1),('Legale',1),('Amministrazione',0)]),padding=f'{x.z(8)} {x.z(18)}')
    c['Un’informazione condivisa']=el(tile(x,T(x,'Novità','#0D0E0F',500)+T(x,'Contratto firmato','#0D0E0F'),background=LI,display='flex',flex_direction='column',justify_content='space-between')+tile(x,L(x,'Condivisa con')+fila(pil(x,'Acquisti')+pil(x,'Legale')+(pil(x,'HR') if x.w else ''),gap=x.z(8)),display='flex',flex_direction='column',justify_content='space-between'),display='grid',height='100%',gap=x.z(10),grid_template_rows='repeat(2, minmax(0, 1fr))')
    P=[(14,16,'user'),(86,16,'law'),(14,84,'box'),(86,84,'eur')]
    c['La rete']=tile(x,svg(''.join(f'<path d="M50 50L{a} {b}" stroke="{OFF}" stroke-width="2" vector-effect="non-scaling-stroke"/>' for a,b,_ in P),'0 0 100 100',position='absolute',inset='0',width='100%',height='100%').replace('<svg ','<svg preserveAspectRatio="none" ')+''.join(tondo(x,k,0,46,position='absolute',left=f'{a}%',top=f'{b}%',transform='translate(-50%, -50%)') for a,b,k in P)+tondo(x,'flow',1,64,position='absolute',left='50%',top='50%',transform='translate(-50%, -50%)'),position='relative',height='100%')
    c['Le corsie di lavoro']=full(x,''.join(el(T(x,t)+el(el('',position='absolute',left=f'{a}%',width=f'{w}%',top='0',bottom='0',border_radius='99px',background=LI if o else MU),position='relative',height=x.z(12),border_radius='99px',background='#3A3D41'),display='grid',gap=x.z(12)) for t,a,w,o in(('Acquisti',0,42,0),('Legale',34,34,0),('Amministrazione',62,38,1))),padding=x.z(20))
    c['I dipartimenti allineati']=full(x,fila(''.join(tondo(x,k,i==3,56,margin_left='0' if i==0 else '-'+x.z(10),border=f'{x.z(4)} solid {TI}') for i,k in enumerate(('box','law','eur','ok'))))+el(T(x,'Nuovo fornitore')+L(x,'Tre dipartimenti allineati'),display='flex',flex_direction='column',gap=x.z(4)))
    return c
def governance(x):
    c={};q=lambda a,b:tile(x,L(x,a,white_space='nowrap')+G(x,b,white_space='nowrap',letter_spacing='-.045em'),display='flex',flex_direction='column',justify_content='space-between',padding=f'{x.z(15)} {x.z(12)}')
    c['Quattro indicatori']=griglia(x,[q('Adozione','78%'),q('Costo','1.760 €'),q('Modelli','3'),q('Protezione','100%')],2)
    c['Tre indicatori']=griglia(x,[riga(x,L(x,a),T(x,b)) for a,b in(('Adozione','78%'),('Costo per mese','1.760 €'),('Dati protetti','100%'))])
    c['Il budget']=full(x,el(L(x,'Costo per mese')+G(x,'1.760 €',margin_top=x.z(6)))+el(barra(x,62)+fila(T(x,'62% del budget'),margin_top=x.z(14))))
    c['Gli accessi']=griglia(x,[riga(x,T(x,a),ic(x,k,LI if k=='ok' else MU)) for a,k in(('Direzione','ok'),('Acquisti','ok'),('Consulenti','lock'))])
    c['Il registro']=orari(x,[('10:24','Report creato',0),('10:31','Accesso ai dati',0),('10:32','Uso verificato',1)])
    c['I modelli usati']=full(x,fila(''.join(el('',flex=f'{n} 1 0',height=x.z(64),border_radius=x.z(8),background=b) for n,b in((46,LI),(31,'#A9ADA4'),(23,'#6C7076'))),gap=x.z(5))+el(''.join(fila(fila(dot(x,b)+T(x,a),gap=x.z(10))+L(x,n),justify_content='space-between') for a,n,b in(('Interno','46%',LI),('Claude','31%','#A9ADA4'),('GPT','23%','#6C7076'))),display='grid',gap=x.z(12)))
    c['La protezione']=full(x,svg(f'<path d="M60 14l38 15v28c0 24-16 40-38 49-22-9-38-25-38-49V29z" stroke="{TX}" stroke-width="3"/><path d="M43 60l12 12 23-24" stroke="{LI}" stroke-width="4"/>','10 8 100 104',width='100%',height=x.z(152))+fila(T(x,'Dati protetti'),justify_content='center'))
    c['Il costo sotto il limite']=full(x,svg(f'<path d="M0 26H300" stroke="{LI}" stroke-width="2" stroke-dasharray="2 8"/><path d="M4 112C44 104 70 92 104 88S160 74 196 66 250 58 290 54" stroke="{TX}" stroke-width="3"/><circle cx="290" cy="54" r="8" fill="{TX}"/>','0 10 300 116',width='100%',height=x.z(130))+fila(T(x,'1.760 €')+T(x,'Limite 2.800 €',LI),justify_content='space-between',gap=x.z(8)))
    red=lambda w:f'<span style="display: inline-block; width: {x.z(w)}; height: {x.z(20)}; border-radius: {x.z(5)}; background: {LI}; vertical-align: -{x.z(3)}"></span>'
    c['I dati oscurati']=full(x,G(x,f'Contratto di {red(86)} per {red(110)}',line_height='1.45')+fila(ic(x,'lock')+T(x,'Dati sensibili oscurati'),gap=x.z(10)))
    c['L’adozione']=full(x,anello(x,78,168,G(x,'78%'))+T(x,'Adozione'),align_items='center',padding=f'{x.z(16)} {x.z(18)}')
    return c
COMP=[('My Agent',agente),('AI Module',modulo),('AI Flow',flow),('AI Connect',connect),('AI Governance',governance)]
def tutti(sc=1,wide=False):
    r=[]
    for i,(n,f) in enumerate(COMP):
        d=f(X(sc,wide));assert len(d)==10,(n,len(d));r.append((n,list(d.items())))
    return r
