# Alternative dell'animazione AI Flow (Fabio, 2026-12-14: "non mi fa impazzire come ora"). Base: vercel-finale/site.html
# (sito pubblicato, card layout 2 + palette Filetto, loghi). Barra 1-6 con voti, db aiflow-alt-v1.
import os,re,json
D=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(D,'..','vercel-finale','site.html')).read()
i=s.index('<section class="sec night ic4s pal">');j=s.index('</section>',i)+len('</section>')
sec=s[i:j]
a=sec.index('aria-label="Dettagli su AI Flow"');k=sec.index('<div class="scr">',a);e=sec.index('</article>',k)
cur=sec[k:e]
def S(inner,cls): return f'<div class="scr af {cls}">{inner}</div>'
FOUND=[('Fattura 2291','Fornitore Alfa · 4.200 €','15 giorni'),('Fattura 2264','Beta Logistica · 1.850 €','18 giorni'),('Fattura 2240','Gamma Srl · 7.300 €','22 giorni')]
# 2 regola scritta
RULE='Quando una fattura passiva è scaduta da 15 giorni, avvisa l\'Amministrazione via email.'
v2=S('<p class="ah">Nuovo flow</p><div class="inp"><span class="typ" data-txt="%s"></span><i class="car"></i></div>'
 '<div class="rl"><div class="rb2 s1"><span>Quando</span><b>Fattura passiva scaduta da 15 giorni</b></div><div class="rb2 s2"><span>Allora</span><b>Avviso ad Amministrazione · email</b></div></div>'
 '<div class="act s3"><i class="tg3"></i><b>Flow attivo</b><em>controllo ogni mattina</em></div>'
 '<div class="res s4"><p class="fnd2">Primo controllo · 3 fatture trovate</p>%s</div>'%(RULE,''.join(f'<div class="fr2"><b>{x}</b><span>{y}</span></div>' for x,y,_ in FOUND)),'v2')
# 3 quando / allora tipografico
QA=[('una fattura supera i 15 giorni di ritardo','avvisa l\'Amministrazione e prepara il sollecito'),('un contratto scade entro 30 giorni','prepara la bozza di rinnovo per l\'ufficio legale'),('un cliente compare nelle notizie','invia una sintesi al responsabile commerciale')]
v3=S('<div class="qa"><p class="ql">Quando</p><div class="qs">'+''.join(f'<p class="qt" data-i="{n}">{q}</p>' for n,(q,_) in enumerate(QA))+'</div>'
 '<p class="ql al">Allora</p><div class="qs">'+''.join(f'<p class="qt an" data-i="{n}">{r}</p>' for n,(_,r) in enumerate(QA))+'</div></div>'
 '<div class="qf"><span class="dot"></span>3 flow attivi · ultimo controllo 07:00</div>','v3')
# 4 flusso di eventi
EV=[('ERP','Ordine 4821 registrato'),('Email','Conferma di consegna da Beta Logistica'),('Calendario','Riunione di budget spostata a giovedì'),('ERP','Fattura 2291 scaduta da 15 giorni',1),('CRM','Nuovo contatto da Gamma Srl'),('Email','Richiesta di preventivo da Delta Spa'),('ERP','Contratto Beta in scadenza tra 30 giorni',2),('CRM','Opportunità aggiornata: Epsilon')]
ACT={1:('Fatture scadute','Sollecito preparato · Amministrazione avvisata'),2:('Contratti in scadenza','Bozza di rinnovo inviata all\'ufficio legale')}
def ev(x):
    src,t=x[0],x[1];m=x[2] if len(x)>2 else 0
    hit=f'<div class="hit"><span class="pz">Flow · {ACT[m][0]}</span><span class="ok4">✓ {ACT[m][1]}</span></div>' if m else ''
    return f'<div class="ev4{" m" if m else ""}"><div class="eh"><span class="src">{src}</span><b>{t}</b></div>{hit}</div>'
v4=S('<p class="ah">In ascolto su ERP, email, CRM e calendari</p><div class="fd"><div class="fdi">'+''.join(ev(x) for x in EV*2)+'</div></div>','v4')
# 5 notifiche del mattino
NT=[('Fatture scadute','3 fatture oltre i 15 giorni','Solleciti pronti · Amministrazione avvisata'),('Contratti in scadenza','Contratto Beta scade tra 30 giorni','Bozza di rinnovo all\'ufficio legale'),('Notizie sui clienti','Gamma Srl apre una nuova sede a Torino','Sintesi inviata al commerciale')]
v5=S('<div class="ck"><span class="h5">07:00</span><span class="d5">Controlli del mattino</span></div><div class="nst">'+''.join(f'<div class="nt5" style="--o:{n}"><div class="nh"><span class="ni5">✓</span><b>{a}</b><em>ora</em></div><p>{b}</p><span class="na">{c}</span></div>' for n,(a,b,c) in enumerate(NT))+'</div>','v5')
# 6 sonde al lavoro
SN=[('Fatture scadute','Contabilità fornitori','3 trovate · avviso inviato',1),('Contratti in scadenza','Archivio contratti','1 trovato · bozza di rinnovo',1),('Notizie sui clienti','Fonti pubbliche','Nessuna novità',0),('Ordini in ritardo','ERP · logistica','Nessuna novità',0)]
v6=S('<div class="h6"><b>Controllo delle 07:00</b><span class="c6"><i>0</i>/4 completati</span></div>'+''.join(f'<div class="sn6{" hit" if h else ""}" style="--d:{n}"><div class="sh6"><div><b>{a}</b><span>{b}</span></div><em class="st6"><span class="run">In corso</span><span class="out">{c}</span></em></div><div class="pb6"><i></i></div></div>' for n,(a,b,c,h) in enumerate(SN)),'v6')
V=[('Attuale','Lista dei Flow, impostazione della sonda, zoom su «Attiva la sonda», risultati.',cur),
 ('Regola scritta','La regola si scrive in una frase; diventa Quando / Allora, si attiva e trova le prime fatture.',v2),
 ('Quando / Allora','Solo due frasi grandi che cambiano: l\'evento e l\'azione. Tre esempi a rotazione.',v3),
 ('Flusso di eventi','Gli eventi dei sistemi scorrono; quando uno corrisponde a un Flow si accende e parte l\'azione.',v4),
 ('Notifiche del mattino','Alle 07:00 arrivano i risultati dei Flow, uno sopra l\'altro, con l\'azione già fatta.',v5),
 ('Sonde al lavoro','Quattro sonde controllano in parallelo; a fine controllo ognuna mostra cosa ha trovato.',v6)]
secs=''.join(sec.replace(cur,body).replace('<section class="sec night ic4s pal">',f'<section class="sec night ic4s pal vr{" on" if n==1 else ""}" data-v="{n}">',1) for n,(_,_,body) in enumerate(V,1))
s=s[:i]+secs+s[j:]
css=open(os.path.join(D,'style.css')).read();js=open(os.path.join(D,'script.js')).read()
N=len(V);META=[[a,b] for a,b,_ in V]
bar=('<div class="pb" id="pb"><div class="top"><div class="nm"><b></b><small></small></div><div class="ac"><button type="button" data-vv="like">Mi piace</button><button type="button" data-vv="no">No</button><button type="button" class="ntb">Nota</button></div></div><div class="nums">%s</div><textarea rows="2" placeholder="Nota su questa animazione (facoltativa)"></textarea><div class="st"></div></div>'
 %''.join('<button type="button" data-n="%d">%d</button>'%(k,k) for k in range(1,N+1)))
js=js.replace('__META__',json.dumps(META,ensure_ascii=False))
s=s.replace('<title>Dmood · AI First</title>','<title>Dmood · Alternative di AI Flow</title><meta name="claude:search" content="Sei animazioni alternative per la card AI Flow di Dmood Intelligence nella homepage Dmood: attuale, regola scritta, Quando/Allora, flusso di eventi, notifiche del mattino, sonde al lavoro; si votano dalla barra in basso.">')
s=s.replace('</body></html>','<style>'+css+'</style>'+bar+'<script>'+js+'</script></body></html>')
open(os.path.join(D,'index.html'),'w').write(s);print(len(s),N,s.count('class="scr af'))
