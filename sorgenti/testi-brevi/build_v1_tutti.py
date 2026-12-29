# Testi brevi su telefono (Fabio, 2026-12-29): su desktop i testi lunghi, fino a 600 px una versione di massimo due righe, in periodi italiani completi.
import json,pathlib,shutil
Q=pathlib.Path(__file__).parent;S=Q.parent
B={
'<b>Siamo una software house specializzata in AI Business Engineering.</b>':'<b>Software house specializzata in AI Business Engineering.</b>',
'Presidiamo le attività che rischiano di rimanere senza coordinamento':'Presidiamo le attività di coordinamento',
'Sicurezza, controllo e tracciabilità fin dalla progettazione.':'Sicurezza e controllo fin dalla progettazione.',
'<b>My Agent.</b> Affianca':'<b>My Agent.</b> Affianca le persone ogni giorno.',
'<b>AI Module.</b> Esegue':'<b>AI Module.</b> Esegue compiti specifici.',
'<b>AI Flow.</b> Monitora':'<b>AI Flow.</b> Automatizza le attività operative.',
'<b>AI Connect.</b> Facilita':'<b>AI Connect.</b> Coordina i dipartimenti.',
'<b>AI Governance.</b> Garantisce':'<b>AI Governance.</b> Controlla l’uso dell’AI.',
'Comprendere l’impatto':'Guidare l’adozione dell’AI nel business.',
'Acquisire le competenze':'Gestire l’infrastruttura e le automazioni.',
'Imparare a utilizzare':'Usare l’AI nel lavoro di ogni giorno.',
'<b>Formazione finanziabile attraverso':'<b>Formazione finanziabile con i fondi interprofessionali.</b>',
"L'infrastruttura evolve":'L’infrastruttura evolve insieme ai modelli di AI.',
'Nuovi strumenti e automazioni per':'Nuovi strumenti per le esigenze che emergono.',
'Il supporto continuativo di specialisti':'Specialisti AI al fianco di IT e management.',
}
h=(S/'sito-pulito/index.html').read_text()
for t,i,fs,w in json.load(open(Q/'ih.json')):
    k=next(k for k in B if i.startswith(k))
    import re
    parts=re.split(r'(<script\b.*?</script>)',h,flags=re.S);n=0
    for j in range(0,len(parts),2):
        n+=parts[j].count(i);parts[j]=parts[j].replace(i,f'<span class="tb-l">{i}</span><span class="tb-s">{B[k]}</span>')
    h=''.join(parts)
    if n==0:
        q='"'+i;assert h.count(q)==1,k;h=h.replace(q,'"'+f"<span class='tb-l'>{i}</span><span class='tb-s'>{B[k]}</span>").replace("<span class='tb-l'><b>Siamo","<span class='tb-l'><b>Siamo",1)
css='<style id="testi-brevi">.tb-s{display:none}@media (max-width:600px){html body .tb-l{display:none!important}html body .tb-s{display:inline!important}}</style>'
h=h.replace('</head>',css+'</head>',1)
O=Q/'out';O.mkdir(exist_ok=True);(O/'sito-brevi.html').write_text(h);shutil.copy(S/'sito-pulito/index.html',O/'sito.html')
for d in ('loghi','manifesto'):shutil.copytree(S/'sito-pulito'/d,O/d,dirs_exist_ok=True)
w=(S/'switcher/index.html').read_text()
w=w.replace('<button type="button" data-v="sito.html">Senza descrizioni</button><button type="button" data-v="sito-descrizioni.html">Con descrizioni</button>','<button type="button" data-v="sito-brevi.html">Testi brevi</button><button type="button" data-v="sito.html">Attuale</button>')
w=w.replace("K='nv-dmood'","K='nv-brevi'").replace("||'sito.html'","||'sito-brevi.html'").replace('src="sito.html"','src="sito-brevi.html"').replace('<title>Dmood · anteprima</title>','<title>Dmood · testi brevi su telefono</title>')
(O/'index.html').write_text(w);print('ok',len(B))
