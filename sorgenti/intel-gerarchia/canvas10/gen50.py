# Canvas: 10 alternative per ognuno dei 5 componenti, pagine Telefono e Desktop. Uso: python3 gen50.py <cartella>
import sys,json,pathlib,datetime,shutil;sys.path.insert(0,str(pathlib.Path(__file__).parent))
import pezzi as P;from pezzi import el
OUT=pathlib.Path(sys.argv[1])/'project';shutil.rmtree(OUT,ignore_errors=True);OUT.mkdir(parents=True)
FR=['Affianca le persone nello svolgimento delle attività quotidiane.','Esegue compiti specifici, con moduli di base e su misura.','Monitora gli eventi e automatizza le attività operative.','Facilita lo scambio di informazioni e il coordinamento tra dipartimenti.','Garantisce il controllo e la tracciabilità dell’utilizzo dell’AI.']
F="'Hanken Grotesk', system-ui, sans-serif"
def card(i,n,inn,ph,w,h):
    return el(f'<h2 style="margin: 0; font-size: {23 if ph else 22}px; line-height: 1.18; letter-spacing: -.03em; font-weight: 600; color: #ADAEB0"><span style="display: block; color: #F2F4F0; font-weight: 700">{n}.</span>{FR[i]}</h2>'+el(inn,height='253px' if ph else '258px'),width=f'{w}px',height=f'{h}px',box_sizing='border-box',background='#121314',padding='28px' if ph else '34px',display='flex',flex_direction='column',justify_content='space-between',font_family=F)
def pagina(t,b,w,h):return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>{t}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400..800&amp;display=swap">
<style>
body{{margin:0}}
a{{color:#8EFF01}}a:hover{{color:#A9FF45}}
</style>
</helmet>
{b}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
B={};O=[];N={}
for ph,pg in((1,'telefono'),(0,'desktop')):
    R=P.tutti(1.15) if ph else P.tutti(1);W=P.tutti(1,True);y=0
    for i,(n,d) in enumerate(R):
        if i==0 and not ph:d=W[0][1]
        w=342 if ph else (848 if i==0 else 414);h=472 if ph else 438;c=5 if w==848 else 10
        N[f'{pg}{i}']=dict(x=0,y=y,text=n,kind='title1',maxW=10*w if c==10 else 4600,page=pg);y+=250
        for j,(t,s) in enumerate(d):
            nome='Main.dc.html' if ph and i==j==0 else f'{pg}-{n.lower().replace(" ","-")}-{j+1:02d}.dc.html'
            ti=f'{n} {j+1} · {t}';(OUT/nome).write_text(pagina(ti,card(i,n,s,ph,w,h),w,h))
            B[nome]=dict(x=(j%c)*(w+80),y=y+(j//c)*(h+100),w=w,h=h,title=ti,page=pg,radius=24);O.append(nome)
        y+=(h+100)*(2 if c==5 else 1)+140
json.dump({'v':3,'createdOnFiles':{'v':1,'at':'2026-12-28T17:56:00Z'},'title':'Dmood Intelligence, dieci alternative per ogni componente','launch':{'view':'canvas','page':'telefono'},'pages':[{'id':'telefono','name':'Telefono'},{'id':'desktop','name':'Desktop'}],'boards':B,'order':O,'notes':N,'designSystems':[]},open(OUT/'canvas.json','w'),ensure_ascii=False,indent=1)
