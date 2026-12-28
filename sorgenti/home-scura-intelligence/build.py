# Home scura (grafite+lime) con i layout scelti: hero 1, «Il modello» v1 con card,
# poi le 10 prove di Dmood Intelligence. Riusa home-dieci/int10.py e ricolora il CSS.
import os,re
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','home-dieci')
OUT=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(H,'int10.py')).read()
src=src.replace("D=os.path.dirname(os.path.abspath(__file__))",f"D={H!r}")
src=src[:src.index("os.makedirs('/home/user/int10'")]
g={'__file__':os.path.join(H,'int10.py')}
exec(src,g)
css=g['css'];html=g['html']
def a(m):
    v=float(m.group(1));return f'rgba(241,241,239,{min(1,v*.75):.2f})'
css=css.replace('color:var(--k)','color:var(--ink)').replace('background:var(--k)','background:var(--sunk)')
css=re.sub(r'rgba\(14,26,18,(\.?[0-9.]+)\)',a,css)
css=css.replace('rgba(238,242,234','rgba(241,241,239')
MAP={'#0E1A12':'#0B0C0D','#EEF2EA':'#F1F1EF','#ECE9E2':'#121314','#93A396':'#9A9C99','#E0DCD3':'#18191B',
'#F9F8F5':'#202225','#D5DECB':'#26292C','#17291D':'#0B0C0D','#1F3526':'#2E3134','#2B4A33':'#2E3134',
'#0A140D':'#0B0C0D','#07100A':'#0B0C0D','#24603A':'#2C4A2E','#3C7A2A':'#3A3F42','#2E6B45':'#2C4A2E','#6A6A66':'#6A6C69'}
for k,v in MAP.items(): css=re.sub(re.escape(k),v,css,flags=re.I)
css=re.sub(r'background:#fff\b','background:#202225',css)
css=css.replace('rgba(80,170,90,.7)','rgba(70,120,60,.6)').replace('rgba(142,255,1,.16)','rgba(142,255,1,.08)')
DARK=r"""
:root{--sunk:#0B0C0D;--line:rgba(241,241,239,.12)}
body{background:#121314;color:var(--ink)}
.hero{background:#0B0C0D}
.paper{background:#121314}.night,.s-dp,.s-lp{background:#18191B;--line:rgba(241,241,239,.12)}
.paper .lv.lt,.lv.lt,.stk.lt,.st0{background:#202225}
.lv.dk,.stk.dk,.st2,.dkc,.tc,.wc2,.ipanel,.lv.dk2,.ly3,.dk{box-shadow:inset 0 0 0 1px rgba(241,241,239,.1)}
.txt,.td,.src{color:var(--mute)}.lv .txt,.tc .txt{opacity:1}
.btn,.vb button.on{background:var(--lime);color:#0B0C0D}
.glass{background:rgba(18,19,20,.4);border-color:rgba(255,255,255,.12)}
.more{border-color:rgba(241,241,239,.35)}
.foot,main{background:#121314}
.shot img{border-color:rgba(241,241,239,.12)}
/* accenti lime sotto la hero (Fabio, 2026-12-13): eyebrow di sezione, glifi delle icone, + aperto */
.hd>.lab,.hdc>.lab,.hdl>.lab,.stick>.lab{color:var(--lime)}
main .sec .ic{color:var(--lime)}
.more:hover,.open>.more{border-color:var(--lime);color:var(--lime);opacity:1}
"""
css+=DARK
# Fabio (2026-12-13): titoli un po' più piccoli; box tutti uguali (un solo colore) in ogni sezione
UNI=r'''
:root{--t-d:clamp(44px,6vw,96px);--t-2:clamp(36px,4.3vw,64px)}
.vb{background:rgba(11,12,13,.9)!important}
.lv,.lv.lt,.lv.dk,.lv.sgc,.lv.sg2,.lv.dk2,.paper .lv.dk2,.s-dp .lv.dk2,.night .lv.dk,.nb,.ap,.stk,.stk.lt,.stk.dk,.stk.sg,.night .stk.lt,.st0,.st1,.st2,.tc,.s-dp .tc,.paper .tc,.wc2,.tl,.ly0,.ly1,.ly2,.ly3,.pcc,.pcc.sgc,.wc,.dkc,.oh,.oh.lt,.oh.dk,.case,.night .case{background:#1E2022!important;color:var(--ink)!important;box-shadow:none!important;outline:0!important}
.ipanel,.night .ipanel{background:#1E2022!important;box-shadow:none!important}
.ic,main .sec .ic{background:#2E3134!important;color:var(--lime)}
'''
css+=UNI
# Fabio (2026-12-13): alternare sezioni scure (quasi nero + lime) e chiare (bianco/grigio chiarissimo).
# Hero scura -> Il modello chiara -> Dmood Intelligence scura. Lime solo su fondo scuro (icone scure con glifo lime).
LIGHT=r'''
.paper{--ink:#121314;--mute:#5E605D;--line:rgba(18,19,20,.12);background:#F5F5F3!important;color:#121314}
.paper :is(.lv,.nb,.ap,.stk,.st0,.st1,.st2,.tc,.wc2,.tl,.pcc,.oh,.case,.sgb2){background:#FFFFFF!important;color:#121314!important;box-shadow:0 0 0 1px rgba(18,19,20,.07)!important}
.paper .ic{background:#121314!important;color:var(--lime)}
.paper .hd>.lab,.paper .hdc>.lab,.paper .hdl>.lab,.paper .stick>.lab{color:#121314}
.paper .txt,.paper .src{color:#5E605D}
.paper .more{border-color:rgba(18,19,20,.3)}.paper .more:hover,.paper .open>.more{border-color:#121314;color:#121314}
.night,.s-dp,.s-lp{background:#121314!important}
'''
css+=LIGHT
if __name__=='__main__':
    html=re.sub(r'<style>.*?</style>',lambda m:'<style>'+css+'</style>',html,count=1,flags=re.S)
    html=html.replace('intelligence-v3/','intelligence-scura/').replace('Dmood Intelligence, 10 alternative','Home scura · Dmood Intelligence, 10 alternative')
    html=html.replace('Dieci alternative della sezione Dmood Intelligence dopo hero e Il modello AI First scelti, da votare.','Home scura grafite e lime: hero 1, Il modello AI First v1 e dieci alternative della sezione Dmood Intelligence da votare.')
    open(os.path.join(OUT,'index.html'),'w').write(html)
    print(len(html),html.count('intelligence-scura/'),html.count('class="vr'))
