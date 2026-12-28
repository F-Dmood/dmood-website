import re,json,os
exec(open('/tmp/mkp10.py').read())
base=VV[4]
OPTS=[("Performante e connessa","I due benefici detti come caratteristiche dell'organizzazione: più performante, più connessa.",
  ("Nelle attività","Un'organizzazione più performante.","Ogni attività richiede meno tempo e produce risultati più precisi: l'azienda fa di più con le stesse persone."),
  ("Tra i dipartimenti","Un'organizzazione connessa.","Il lavoro di raccordo tra dipartimenti e unit si automatizza: report, aggiornamenti e passaggi di consegne arrivano a chi serve.")),
 ("Cosa ottiene l'azienda","I benefici detti come risultato concreto per l'azienda.",
  ("Nelle attività","Lavoro più rapido e più preciso.","L'organizzazione ottiene più risultati da ogni attività, con le stesse persone."),
  ("Tra i dipartimenti","Dipartimenti collegati in automatico.","L'AI svolge il lavoro di raccordo tra unit e funzioni: informazioni sempre aggiornate e passaggi immediati.")),
 ("Performance e raccordo","I due benefici con un'etichetta di una parola e il raccordo nominato esplicitamente.",
  ("Performance","Più valore da ogni attività.","Analisi, documenti e controlli richiedono meno tempo: l'azienda aumenta capacità e precisione."),
  ("Connessione","Il raccordo tra dipartimenti, automatizzato.","Report, aggiornamenti e passaggi tra unit procedono da soli: l'organizzazione lavora come un sistema unico."))]
VF=[]
for n,d,mi,ma in OPTS:
    v=dict(base);v.update(name=n,desc=d,mi=mi,ma=ma);VF.append(v)
pages=''.join(f'<div class="vr{" on" if i==0 else ""}" data-v="{i+1}">'+hero(v['h'][0],v['h'][1],v['lead'])+aif(v)+prov(v)+intel(v)+'</div>' for i,v in enumerate(VF))
a=pg.index('<div id="infra">');b=pg.index('</main>')
pg=pg[:a]+f'<div id="infra">{pages}</div>'+pg[b:]
pg=pg.replace(json.dumps(META3,ensure_ascii=False),json.dumps([[v['name'],v['desc']] for v in VF],ensure_ascii=False)).replace("pagina-v1/","benefici-v1/")
pg=pg.replace("</style>",":root{--t-d:clamp(50px,7vw,112px);--t-2:clamp(40px,5.2vw,80px);--t-3x:clamp(32px,3.8vw,56px)}.hero h1{grid-column:1/-1}.aif .lv h3{font-size:clamp(26px,2.6vw,38px);line-height:1.08}</style>",1)
pg=re.sub(r'<title>[^<]*</title>','<title>Dmood · pagina Definizione, benefici per l\'organizzazione</title>',pg)
pg=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="La versione Definizione della pagina con titoli più grandi e tre formulazioni dei due benefici per l\'organizzazione. Si vota dalla barra in basso.">',pg)
os.makedirs('/home/user/fin',exist_ok=True);open('/home/user/fin/index.html','w').write(pg);print(len(pg),pg.count('class="vr'),pg.count('diventano'))
