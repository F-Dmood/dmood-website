# 20 layout della sezione Dmood Intelligence (Fabio, 2026-12-14): palette 5 «Filetto», stesse misure di testo del sito.
# Base: vercel-finale/deployed.html (sito pubblicato). Barra 1-20 con voti, db intel-venti-v1.
import os,re,json
D=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(D,'..','vercel-finale','deployed.html')).read()
s=re.sub(r'<div class="sh"><i></i>[^<]*</div>','',s)
i=s.index('<section class="sec night ic4s pal">');j=s.index('</section>',i)+len('</section>')
sec=s[i:j]
hd=re.search(r'<div class="g hd">.*?</div></div>',sec,re.S).group(0)
c2=sec[sec.index('<div class="c2 blk ma lt dk2">'):sec.rindex('</div></div></section>')]
SCR=[a[a.index('<div class="scr">'):] for a in re.findall(r'<article class="cd rv">(.*?)</article>',sec,re.S)]
src=open(os.path.join(D,'..','aiflow-prove','index.html')).read();src=src[src.index('data-v="1"'):]
C=[]
for k,a in enumerate(re.findall(r'<article class="cd rv">(.*?)</article>',src,re.S)[:4]):
    C.append(dict(h=re.search(r'<h3>(.*?)</h3>',a).group(1),ld=re.search(r'<p class="ldl">(.*?)</p>',a).group(1),
      tx=re.search(r'<p class="txt s">(.*?)</p>',a).group(1),bl=re.findall(r'<li>(.*?)</li>',a),
      ic=re.search(r'(<span class="ic ">.*?</span>)',a).group(1),scr=SCR[k],n=k))
PLUS='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
ARR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
W='blk ma lt dk2'
def nl(c,tag='p'): return f'<{tag} class="nl"><b>{c["h"]}.</b> {c["ld"]}</{tag}>'
def rb(c): return f'<a class="rb" href="#" aria-label="Dettagli su {c["h"]}">{PLUS}</a>'
def scr(c,cls=''): return f'<div class="cd bare {cls}">{c["scr"]}</div>'
def card2(c,cls=''): return f'<article class="cd rv {cls}"><div class="cdh">{nl(c)}{rb(c)}</div>{c["scr"]}</article>'
def pts(c): return '<ul class="pts">'+''.join(f'<li>{b}</li>' for b in c['bl'])+'</ul>'
def more(): return f'<a class="tlk" href="#">Scopri di più {ARR}</a>'
def nm(c,cls='nm3'): return f'<h3 class="{cls}">{c["h"]}</h3>'
def lead(c): return f'<p class="ld3">{c["ld"]}</p>'
def tx(c): return f'<p class="txt s">{c["tx"]}</p>'
def stack(f): return '<div class="pst">'+''.join(f'<div class="pane" data-p="{c["n"]}">{f(c)}</div>' for c in C)+'</div>'
L=[]
# 1
L.append(('Attuale','Due per riga, nome e frase, schermo animato.',c2))
# 2
L.append(('Schede in alto','Quattro schede con avanzamento automatico; sotto testo a sinistra e schermo grande.',
 f'<div class="{W} L2" data-tabs><div class="tbs">'+''.join(f'<button type="button" class="tb" data-k="{c["n"]}"><span>{c["h"]}</span><i class="bar"></i></button>' for c in C)+'</div>'
 +stack(lambda c:f'<div class="ptx">{nl(c)}{tx(c)}{pts(c)}{more()}</div>{scr(c)}')+'</div>'))
# 3
L.append(('Elenco e schermo','Elenco dei quattro moduli a sinistra: quello attivo si apre. Schermo a destra.',
 f'<div class="{W} L3" data-tabs><div class="lst">'+''.join(f'<button type="button" class="li3" data-k="{c["n"]}"><span class="nm3">{c["h"]}</span><span class="ex"><span>{c["ld"]} {c["tx"]}</span></span><i class="bar"></i></button>' for c in C)+'</div>'
 +stack(lambda c:scr(c))+'</div>'))
# 4
L.append(('Schermo fisso, testi che scorrono','Lo schermo resta fermo a destra e cambia mentre i testi scorrono a sinistra.',
 f'<div class="{W} L4" data-tabs="manual"><div class="txs">'+''.join(f'<div class="st4" data-k="{c["n"]}"><span class="num4">0{c["n"]+1}</span>{nm(c,"nm3")}{lead(c)}{tx(c)}{pts(c)}</div>' for c in C)+'</div>'
 +'<div class="stk4">'+stack(lambda c:scr(c))+'</div></div>'))
# 5
L.append(('Card impilate','Una card per modulo, larga, testo e schermo affiancati; le card si sovrappongono allo scorrimento.',
 f'<div class="{W} L5">'+''.join(f'<article class="cd c5" style="--n:{c["n"]}"><div class="ptx"><span class="num4">0{c["n"]+1}</span>{nm(c)}{lead(c)}{tx(c)}{more()}</div>{scr(c)}</article>' for c in C)+'</div>'))
# 6
L.append(('Carosello','Card in fila che escono dal margine destro; si scorrono con le frecce o col dito.',
 f'<div class="{W} L6"><div class="arw"><button type="button" class="ar6" data-d="-1" aria-label="Precedente">{ARR}</button><button type="button" class="ar6" data-d="1" aria-label="Successivo">{ARR}</button></div><div class="trk">'+''.join(card2(c) for c in C)+'</div></div>'))
# 7
L.append(('Bento asimmetrico','Larghezze alternate: card larga e stretta, poi stretta e larga.',
 f'<div class="{W} L7">'+''.join(card2(c,'k%d'%c['n']) for c in C)+'</div>'))
# 8
L.append(('Righe alternate','Una card larga per modulo, testo e schermo che si alternano a destra e a sinistra.',
 f'<div class="{W} L8">'+''.join(f'<article class="cd rv c8{" rev" if c["n"]%2 else ""}"><div class="ptx">{c["ic"]}{nm(c)}{lead(c)}{tx(c)}{pts(c)}</div>{scr(c)}</article>' for c in C)+'</div>'))
# 9
L.append(('Indice che si apre','Quattro righe numerate con nome grande; un clic apre testo e schermo.',
 f'<div class="{W} L9" data-tabs="manual">'+''.join(f'<div class="r9"><button type="button" class="h9" data-k="{c["n"]}"><span class="num4">0{c["n"]+1}</span><span class="nm9">{c["h"]}</span><span class="ld9">{c["ld"]}</span><span class="pl9">{PLUS}</span></button><div class="pane" data-p="{c["n"]}"><div class="in9"><div class="ptx">{tx(c)}{pts(c)}{more()}</div>{scr(c)}</div></div></div>' for c in C)+'</div>'))
# 10
L.append(('My Agent in evidenza','My Agent su tutta la larghezza; sotto gli altri tre moduli in tre colonne.',
 f'<div class="{W} L10"><article class="cd rv c10"><div class="ptx">{nm(C[0])}{lead(C[0])}{tx(C[0])}{more()}</div>{scr(C[0])}</article><div class="g10">'+''.join(card2(c) for c in C[1:])+'</div></div>'))
# 11
L.append(('Finestra della piattaforma','Un\'unica finestra con i moduli nella barra laterale; la vista cambia da sola.',
 f'<div class="{W} L11" data-tabs><div class="win"><div class="sbar"><p class="wt">Dmood Intelligence</p>'+''.join(f'<button type="button" class="sb11" data-k="{c["n"]}">{c["ic"]}<span>{c["h"]}</span><i class="bar"></i></button>' for c in C)+'</div>'
 +stack(lambda c:f'<div class="wh">{nl(c)}</div>{scr(c)}')+'</div></div>'))
# 12
L.append(('Quattro colonne','I quattro moduli affiancati, stessa altezza, schermo in basso.',
 f'<div class="{W} L12">'+''.join(f'<article class="cd rv c12">{c["ic"]}{nm(c,"nm12")}{lead(c)}{c["scr"]}</article>' for c in C)+'</div>'))
# 13
L.append(('Pannelli a fisarmonica','Quattro pannelli verticali: quello attivo si allarga e mostra lo schermo.',
 f'<div class="{W} L13" data-tabs>'+''.join(f'<div class="p13" data-k="{c["n"]}"><div class="v13"><span class="num4">0{c["n"]+1}</span><span class="vn">{c["h"]}</span></div><div class="pane o13" data-p="{c["n"]}"><div class="ptx">{nl(c)}</div>{scr(c)}</div></div>' for c in C)+'</div>'))
# 14
L.append(('Selettore centrato','Selettore a pillola al centro, schermo grande e frase sotto, tutto centrato.',
 f'<div class="{W} L14" data-tabs><div class="seg">'+''.join(f'<button type="button" data-k="{c["n"]}">{c["h"]}</button>' for c in C)+'</div>'
 +stack(lambda c:f'{scr(c)}<p class="cap">{nl(c,"span")}</p>')+'</div>'))
# 15
L.append(('Senza card','Schermi liberi su due colonne, nome e frase sotto, divisi da un filetto.',
 f'<div class="{W} L15">'+''.join(f'<div class="rv c15">{scr(c)}<div class="t15">{nl(c)}{rb(c)}</div></div>' for c in C)+'</div>'))
# 16
L.append(('Scorrimento orizzontale','La sezione si ferma e le card scorrono in orizzontale mentre si scende.',
 f'<div class="{W} L16"><div class="pin"><div class="trk16">'+''.join(f'<article class="cd c16"><div class="ptx"><span class="num4">0{c["n"]+1}</span>{nm(c)}{lead(c)}{tx(c)}</div>{scr(c)}</article>' for c in C)+'</div><div class="pg16"><i></i></div></div></div>'))
# 17
L.append(('Schermo sopra, colonne sotto','Uno schermo largo che cambia; sotto i quattro moduli in colonna, quello attivo si accende.',
 f'<div class="{W} L17" data-tabs>'+stack(lambda c:scr(c))+'<div class="cols17">'+''.join(f'<button type="button" class="c17" data-k="{c["n"]}"><i class="bar"></i><span class="nm17">{c["h"]}</span><span class="ld17">{c["ld"]}</span></button>' for c in C)+'</div></div>'))
# 18 (Fabio: il testo nello spazio sopra AI Flow, per chiudere il vuoto e tenere il ritmo bento)
SIDE=re.search(r'<div class="c-side rv"><p class="txt">(.*?)</p></div>',hd).group(1)
L.append(('Colonne sfalsate','Due colonne sfalsate; il testo della sezione sta nello spazio sopra AI Flow.',
 '@NOSIDE@'+f'<div class="{W} L18"><div class="col18">'+card2(C[0])+card2(C[2])+f'</div><div class="col18 off"><p class="txt t18 rv">{SIDE}</p>'+card2(C[1])+card2(C[3])+'</div></div>'))
# 19
L.append(('Dettaglio nella card','Come l\'attuale, ma il + apre dentro la card descrizione e punti, sopra lo schermo.',
 f'<div class="{W} L19 c2">'+''.join(f'<article class="cd rv c19"><div class="cdh">{nl(c)}<button type="button" class="rb x19" aria-label="Dettagli su {c["h"]}">{PLUS}</button></div>{c["scr"]}<div class="dr19"><div>{tx(c)}{pts(c)}{more()}</div></div></article>' for c in C)+'</div>'))
# 20
L.append(('Righe editoriali','Righe divise da filetti: nome grande e testo a sinistra, schermo a destra, senza card.',
 f'<div class="{W} L20">'+''.join(f'<div class="rv r20"><div class="ptx"><span class="num4">0{c["n"]+1}</span>{nm(c)}{lead(c)}{tx(c)}{more()}</div>{scr(c)}</div>' for c in C)+'</div>'))

HDN=re.sub(r'<div class="c-side rv">.*?</div>','',hd,count=1,flags=re.S)
def full(body): return (HDN+body[8:]) if body.startswith('@NOSIDE@') else hd+body
secs=''.join(f'<section class="sec night ic4s pal vr{" on" if n==1 else ""}" data-v="{n}"><div class="w">{full(body)}</div></section>' for n,(nm_,ds,body) in enumerate(L,1))
s=s[:i]+secs+s[j:]
css=open(os.path.join(D,'engine.css')).read()+open(os.path.join(D,'bar.css')).read()
N=len(L);META=[[a,b] for a,b,_ in L]
bar=('<div class="pb" id="pb"><div class="top"><div class="nm"><b></b><small></small></div><div class="ac"><button type="button" data-vv="like">Mi piace</button><button type="button" data-vv="no">No</button><button type="button" class="ntb">Nota</button></div></div><div class="nums">%s</div><textarea rows="2" placeholder="Nota su questo layout (facoltativa)"></textarea><div class="st"></div></div>'
 %''.join('<button type="button" data-n="%d">%d</button>'%(k,k) for k in range(1,N+1)))
js=open(os.path.join(D,'engine.js')).read()+open(os.path.join(D,'bar.js')).read().replace('__META__',json.dumps(META,ensure_ascii=False))
# tolgo i vecchi motori My Agent/AI Flow: script.js li riscrive con il riavvio
sc=re.findall(r'<script>(.*?)</script>',s,re.S)[-1]
k=sc.index("{const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;\nconst D=[")
s=s.replace(sc,sc[:k])
s=s.replace('<title>Dmood · AI First</title>','<title>Dmood · Venti layout per Dmood Intelligence</title><meta name="claude:search" content="Venti layout per la sezione Dmood Intelligence della homepage Dmood (My Agent, AI Flow, AI Connect, AI Governance): schede, elenchi, card impilate, carosello, bento, fisarmonica, scorrimento orizzontale e altri; si confrontano e si votano dalla barra in basso.">')
s=s.replace('</body></html>','<style>'+css+'</style>'+bar+'<script>'+js+'</script></body></html>')
open(os.path.join(D,'index.html'),'w').write(s);print(len(s),N)
