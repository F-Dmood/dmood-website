# Hero: 10 varianti di colore dalle versioni precedenti (Fabio, 2026-12-14). Stesso layout e testi della Hero 1.
import os,json,re
OUT=os.path.dirname(os.path.abspath(__file__))
IC=os.path.join(OUT,'..','intelligence-card','build.py')
g={'__file__':IC,'__name__':'lib'}
exec(open(IC).read(),g)
G=g['G'];css=g['css']
P=[# nome, descrizione, sfondo, alone1, op1, alone2, op2, accento, pulsante(bg,fg), testo
("Verdone con verdi","La versione attuale: verdone pieno, lime e verde medio in basso a destra.",'#12291A','#8EFF01',.45,'#2E7D3A',.6,'#8EFF01',('#F2F0EA','#0B0C0D'),'#F1F1EF'),
("Nero, lime e blu","La prova «Nero con colore sfocato»: nero, lime e blu sfocati.",'#0B0B0B','#8EFF01',.55,'#3B5BFF',.5,'#8EFF01',('#F2F0EA','#0B0C0D'),'#F1F1EF'),
("Verde notte","Il verde notte delle prime Home, con aloni verde bosco.",'#0E1A12','#24603A',.7,'#3C7A2A',.55,'#8EFF01',('#8EFF01','#0E1A12'),'#EEF2EA'),
("Abisso","Verde quasi nero, un solo alone lime molto tenue.",'#0A140D','#8EFF01',.18,'#1F3526',.8,'#8EFF01',('#8EFF01','#0A140D'),'#EEF2EA'),
("Grafite","La Home scura grafite: aloni verde spento e grigio.",'#0B0C0D','#2C4A2E',.6,'#3A3F42',.5,'#8EFF01',('#8EFF01','#0B0C0D'),'#F1F1EF'),
("Petrolio","Dalla direzione Petrolio: blu-verde profondo con acquamarina.",'#061214','#7FE3C9',.35,'#1F3A3D',.9,'#7FE3C9',('#7FE3C9','#061214'),'#EEF4F2'),
("Notte blu","Dalla direzione Notte blu: il blu del pittogramma Dmood con lilla.",'#0C0A24','#311DBA',.85,'#A99FFF',.35,'#8EFF01',('#8EFF01','#0C0A24'),'#F2F1FA'),
("Viola editoriale","Dalla direzione Editoriale viola: prugna scuro, viola e lavanda.",'#1A1622','#7B6BFF',.55,'#C9C3FF',.28,'#C9C3FF',('#F2F0EA','#1A1622'),'#F2F0F6'),
("Lime monumentale","Dalla direzione Monumentale: nero caldo e un grande bagliore lime-giallo.",'#0B0C0A','#C6F432',.5,'#8EFF01',.25,'#C6F432',('#C6F432','#0B0C0A'),'#EEF0EA'),
("Tutto lime","Dalla prova «Tutto lime»: fondo lime pieno, testo e pulsante neri.",'#8EFF01','#D8FF7A',.9,'#3DBA2A',.45,'#0B0B0B',('#0B0B0B','#F2F0EA'),'#0B0B0B')]
X=''
for i,(n,d,bg,a1,o1,a2,o2,ac,(bb,bf),tx) in enumerate(P):
    s=f'.hv{i+1}'
    X+=f'''body.vd {s} .hero{{background:{bg}!important;color:{tx}}}{s} .hero .b1{{background:{a1};opacity:{o1}}}{s} .hero .b2{{background:{a2};opacity:{o2}}}
{s} .hero h1,{s} .hero .brand svg{{color:{tx}}}{s} .hero h1 em.lime{{color:{ac}}}{s} .hero .acts .btn{{background:{bb};color:{bf}}}{s} .hero .glass .btn{{background:{bb};color:{bf}}}
{s} .hero .lead{{color:{tx};opacity:.72}}{s} .hero .glass{{color:{tx}}}
'''
X+='.hv10 .hero .glass{background:rgba(255,255,255,.3);border-color:rgba(0,0,0,.1)}\n'
css+=X
HERO=G['H_aurora']()
REST=G['M_box']('paper')
VARS=''.join(f'<div class="vr hv{i+1}{" on" if i==0 else ""}" data-v="{i+1}">{HERO}</div>' for i in range(len(P)))
META=json.dumps([[p[0],p[1]] for p in P],ensure_ascii=False)
js=g['js'].replace('intel-card-v1/','hero-colori-v1/').replace(g['META'],META)
js=js.replace("const top=()=>{const s=document.querySelector('.tgt');if(s)s.scrollIntoView({behavior:'instant'})};","const top=()=>scrollTo({top:0,behavior:'instant'});")
html=g['html']
html=re.sub(r'<style>.*?</style>',lambda m:'<style>'+css+'</style>',html,count=1,flags=re.S)
html=re.sub(r'<main>.*?</main>',lambda m:f'<main>{VARS}<div>{REST}</div></main>',html,count=1,flags=re.S)
html=re.sub(r'<script>.*?</script>',lambda m:'<script>'+js+'</script>',html,count=1,flags=re.S)
html=html.replace('Dmood · Dmood Intelligence a card, 6 alternative','Dmood · Hero, 10 colori')
html=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Dieci varianti di colore della hero della homepage Dmood, con lo stesso layout e gli stessi testi: verdone, nero con lime e blu, verde notte, abisso, grafite, petrolio, notte blu, viola, lime monumentale, tutto lime. Si votano dalla barra in basso.">',html,count=1)
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html),html.count('class="vr'))
