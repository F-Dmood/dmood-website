# Supporto operativo, 10 layout (Fabio 27/12 08:58): troppo simile alla Formazione (tre box affiancati).
# Messaggio: un team specializzato che supporta l'operatività dell'azienda e si integra con essa.
# Testi di Fabio (titolo, descrizione, tre voci) invariati; frase di raccordo ed etichette brevi scritte da me, da confermare.
# Classi op2-*. Alt 15-24, dopo la 14. Stesse misure delle altre sezioni: h3 24/640, testo 18,7, tessera 48, pannello a filetto r28.
import re,json
def end(h,i):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[i:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0:return i+t.end()
FR='Un team specializzato che lavora accanto all’organizzazione e si integra nella sua operatività.'
GAR=['Aggiornamento tecnologico','Sviluppo di nuove applicazioni','Continuità operativa']
def apply_op2(h):
    s=h.index('<div class="slot" data-s="operativo"');a=h.index('<div class="alt on" data-a="14"',s);b=end(h,a);src=h[a:b]
    lab=re.search(r'<p class="lab c-12 rv">(.*?)</p>',src).group(1)
    tit=re.search(r'<h2 class="c-7 rv">(.*?)</h2>',src).group(1)
    desc=re.search(r'<div class="c-side rv"><p class="txt">(.*?)</p>',src).group(1)
    IT=re.findall(r'<span class="ic ">(<svg.*?</svg>)</span><h3>(.*?)</h3><p class="txt s">(.*?)</p>',src)
    ic=lambda k:f'<span class="op2-ic">{IT[k][0]}</span>'
    head=f'<div class="g hd hdl"><p class="lab c-12 rv">{lab}</p><h2 class="c-7 rv">{tit}</h2><div class="c-side rv"><p class="txt">{desc}</p></div></div>'
    sec=lambda n,body:f'<section class="sec paper tm op2 op2-{n}"><div class="w">{body}</div></section>'
    V=[]
    # 1 titolo a sinistra, voci a destra
    r=''.join(f'<div class="op2-r">{ic(i)}<div><h3>{t}</h3><p>{d}</p></div></div>' for i,(_,t,d) in enumerate(IT))
    V.append(('Titolo a sinistra',sec(1,f'<div class="op2-split"><div class="op2-sh rv"><p class="lab">{lab}</p><h2>{tit}</h2><p class="txt">{desc}</p></div><div class="op2-lst rv">{r}</div></div>')))
    # 2 due fasce: l'organizzazione sopra, il team Dmood sotto, allineati
    org=''.join(f'<span>{x}</span>' for x in ['Management','IT','Persone e dipartimenti'])
    dm=''.join(f'<div class="op2-bc">{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i,(_,t,d) in enumerate(IT))
    V.append(('Due fasce',sec(2,head+f'<div class="op2-bands rv"><div class="op2-band op2-org"><p class="op2-k">L’organizzazione</p><div class="op2-chips">{org}</div></div><div class="op2-join"><span></span><p>{FR}</p><span></span></div><div class="op2-band op2-dm"><p class="op2-k">Il team Dmood</p><div class="op2-bcs">{dm}</div></div></div>')))
    # 3 righe a filetto
    r=''.join(f'<div class="op2-row"><h3>{t}</h3><p>{d}</p></div>' for _,t,d in IT)
    V.append(('Righe a filetto',sec(3,head+f'<div class="op2-rows rv">{r}</div>')))
    # 4 elenco in pannello
    r=''.join(f'<div class="op2-pr">{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i,(_,t,d) in enumerate(IT))
    V.append(('Elenco in pannello',sec(4,head+f'<div class="op2-pan rv">{r}</div>')))
    # 5 tabella: servizio, cosa garantisce, descrizione
    r=''.join(f'<div class="op2-tr"><div class="op2-t1">{ic(i)}<h3>{t}</h3></div><p class="op2-g">{GAR[i]}</p><p>{d}</p></div>' for i,(_,t,d) in enumerate(IT))
    V.append(('Tabella',sec(5,head+f'<div class="op2-tab rv"><div class="op2-tr op2-th"><span>Servizio</span><span>Cosa garantisce</span><span>In pratica</span></div>{r}</div>')))
    # 6 righe numerate
    r=''.join(f'<div class="op2-nr"><span class="op2-n">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i,(_,t,d) in enumerate(IT))
    V.append(('Righe numerate',sec(6,head+f'<div class="op2-nrs rv">{r}</div>')))
    # 7 pannello con colonna introduttiva
    r=''.join(f'<div class="op2-pr">{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i,(_,t,d) in enumerate(IT))
    V.append(('Pannello con introduzione',sec(7,head+f'<div class="op2-pan op2-pi rv"><div class="op2-intro"><p class="op2-k">Il team Dmood</p><h3>{FR}</h3></div><div>{r}</div></div>')))
    # 8 griglia due per due con la frase nella prima cella
    r=''.join(f'<div class="op2-q">{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i,(_,t,d) in enumerate(IT))
    V.append(('Griglia due per due',sec(8,head+f'<div class="op2-pan op2-quad rv"><div class="op2-q op2-qi"><p class="op2-k">Il team Dmood</p><h3 class="op2-big">{FR}</h3></div>{r}</div>')))
    # 9 frase in evidenza e voci compatte
    r=''.join(f'<div class="op2-cr">{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i,(_,t,d) in enumerate(IT))
    V.append(('Frase e voci compatte',sec(9,head+f'<div class="rv"><p class="op2-st">{FR}</p><div class="op2-crs">{r}</div></div>')))
    # 10 intestazione dentro il pannello
    r=''.join(f'<div class="op2-pr">{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i,(_,t,d) in enumerate(IT))
    V.append(('Tutto in un pannello',sec(10,f'<div class="op2-pan op2-all rv"><div class="op2-ah"><p class="lab">{lab}</p><h2>{tit}</h2><p class="txt">{desc}</p></div><div>{r}</div></div>')))
    out=''.join(f'<div class="alt" data-a="{15+i}">{x}</div>' for i,(n,x) in enumerate(V))
    h=h[:b]+out+h[b:]
    i=h.index('META=')+5;d,k=json.JSONDecoder().raw_decode(h[i:])
    nm=d['operativo']['a'];nm+=['']*(14-len(nm));del nm[14:];nm+=[n for n,_ in V]
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+k:]
    return h.replace('</body>','<style>'+CSS+'</style></body>',1)
CSS=r'''
.op2{--ln:rgba(18,19,20,.12);--mu:#5E605D;--ink:#121314}
.op2 .op2-ic{width:48px;height:48px;border-radius:14px;background:#E6E6E3;color:#4A4C49;display:grid;place-items:center;flex:none}.op2 .op2-ic svg{width:22px;height:22px}
.op2 h3{margin:0 0 12px;font-size:24px;line-height:1.2;font-weight:640;letter-spacing:-.02em;color:var(--ink)}
.op2 .w p:not(.lab):not(.txt):not(.op2-k):not(.op2-st){margin:0;font-size:18.72px;line-height:1.5;color:var(--mu)}
.op2 .op2-k{margin:0 0 16px;font-size:12px;line-height:1.3;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#888A87}
.op2 .g.hd{margin-bottom:56px}
.op2-pan{border:1px solid var(--ln);border-radius:28px;overflow:hidden}
/* 1 */
.op2-split{display:grid;grid-template-columns:repeat(12,1fr);gap:20px}
.op2-sh{grid-column:span 5}.op2-sh .lab{margin-bottom:24px}.op2-sh h2{margin:0 0 24px}
.op2-1 .op2-lst{grid-column:7/span 6;border-top:1px solid var(--ink)}
.op2-r{display:grid;grid-template-columns:48px 1fr;gap:24px;padding:28px 0;border-bottom:1px solid var(--ln)}
/* 2 */
.op2-band{border:1px solid var(--ln);border-radius:28px;padding:28px 36px}
.op2-org{display:flex;align-items:center;justify-content:space-between;gap:20px}.op2-org .op2-k{margin:0}
.op2-chips{display:flex;gap:8px}.op2-chips span{padding:10px 18px;border-radius:99px;background:#E6E6E3;font-size:15px;font-weight:600;color:var(--ink)}
.op2-join{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:20px;padding:20px 0}.op2-join span{height:1px;background:var(--ln)}
.op2 .w .op2-join p{font-size:16px;font-weight:600;color:var(--ink);text-align:center;max-width:44em}
.op2-dm{padding:32px 36px 36px}.op2-bcs{display:grid;grid-template-columns:repeat(3,1fr);gap:40px}.op2-bc .op2-ic{margin-bottom:24px}
/* 3 */
.op2-rows{border-top:1px solid var(--ink)}
.op2-row{display:grid;grid-template-columns:repeat(12,1fr);gap:20px;padding:32px 0;border-bottom:1px solid var(--ln)}
.op2-row h3{grid-column:span 5;margin:0}.op2-row p{grid-column:7/span 6}
/* 4 7 10 */
.op2-pr{display:grid;grid-template-columns:48px 4fr 7fr;gap:24px 32px;align-items:start;padding:32px 36px;border-top:1px solid var(--ln)}.op2-pr:first-child{border-top:0}
.op2-pr h3{margin:10px 0 0}.op2-pr p{padding-top:8px}
/* 5 */
.op2-tab{border-top:1px solid var(--ink)}
.op2-tr{display:grid;grid-template-columns:repeat(12,1fr);gap:20px;padding:28px 0;border-bottom:1px solid var(--ln);align-items:start}
.op2-tr>:nth-child(1){grid-column:span 4}.op2-tr>:nth-child(2){grid-column:span 3}.op2-tr>:nth-child(3){grid-column:span 5}
.op2-th{padding:14px 0}.op2-th span{font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#888A87}
.op2-t1{display:flex;align-items:center;gap:16px}.op2-t1 h3{margin:0}
.op2 .w .op2-g{color:var(--ink)!important;font-weight:600;padding-top:10px}.op2-tr>p:last-child{padding-top:10px}
/* 6 */
.op2-nrs{border-top:1px solid var(--ink)}
.op2-nr{display:grid;grid-template-columns:repeat(12,1fr);gap:20px;padding:32px 0;border-bottom:1px solid var(--ln);align-items:baseline}
.op2-n{grid-column:span 1;font-size:24px;font-weight:640;color:#B9BBB6;letter-spacing:-.02em}.op2-nr h3{grid-column:span 5;margin:0}.op2-nr p{grid-column:7/span 6}
/* 7 */
.op2-pi{display:grid;grid-template-columns:4fr 8fr}
.op2-intro{background:#fff;padding:36px;border-right:1px solid var(--ln)}.op2-intro h3{font-size:24px}
.op2-pi .op2-pr{grid-template-columns:48px 1fr;gap:12px 24px}.op2-pi .op2-pr p{grid-column:2;padding:0}.op2-pi .op2-pr h3{margin:10px 0 0}
/* 8 */
.op2-quad{display:grid;grid-template-columns:1fr 1fr}
.op2-q{padding:36px;border-top:1px solid var(--ln)}.op2-q:nth-child(-n+2){border-top:0}.op2-q:nth-child(even){border-left:1px solid var(--ln)}
.op2-q .op2-ic{margin-bottom:28px}.op2-qi{background:#fff}.op2 .op2-big{font-size:28px;line-height:1.2;letter-spacing:-.03em}
/* 9 */
.op2 .op2-st{margin:0 0 32px;font-size:28px;line-height:1.25;font-weight:640;letter-spacing:-.03em;color:var(--ink);max-width:60%}
.op2-crs{border-top:1px solid var(--ink)}
.op2-cr{display:grid;grid-template-columns:48px 3fr 8fr;gap:24px;align-items:center;padding:22px 0;border-bottom:1px solid var(--ln)}.op2-cr h3{margin:0;font-size:20px}
.op2 .w .op2-cr p{font-size:16px}
/* 10 */
.op2-all{display:grid;grid-template-columns:5fr 7fr}
.op2-ah{padding:40px;border-right:1px solid var(--ln);background:#fff}.op2-ah .lab{margin-bottom:24px}.op2-ah h2{margin:0 0 24px}
.op2-all .op2-pr{grid-template-columns:48px 1fr;gap:12px 24px}.op2-all .op2-pr p{grid-column:2;padding:0}
@media(max-width:900px){
.op2 .g.hd{margin-bottom:36px}.op2 h3{font-size:20px;margin-bottom:10px}.op2 .w p:not(.lab):not(.txt):not(.op2-k):not(.op2-st){font-size:16px}
.op2-split,.op2-row,.op2-tr,.op2-nr,.op2-pi,.op2-quad,.op2-all,.op2-bcs{grid-template-columns:1fr;gap:12px}
.op2-split>*,.op2-row>*,.op2-tr>*,.op2-nr>*{grid-column:1/-1!important}
.op2-sh{margin-bottom:24px}.op2-r{gap:16px}
.op2-org{flex-direction:column;align-items:flex-start}.op2-chips{flex-wrap:wrap}.op2-band,.op2-dm{padding:24px}.op2-bcs{gap:28px}
.op2-pr{grid-template-columns:48px 1fr;gap:12px 16px;padding:24px}.op2-pr p{grid-column:1/-1;padding:0}
.op2-th{display:none}.op2 .w .op2-g,.op2-tr>p:last-child{padding-top:0}
.op2-intro,.op2-ah{border-right:0;border-bottom:1px solid var(--ln);padding:24px}
.op2-q{border-left:0!important;border-top:1px solid var(--ln)!important;padding:24px}.op2-q:first-child{border-top:0!important}
.op2 .op2-st{max-width:none;font-size:22px}.op2-cr{grid-template-columns:48px 1fr;gap:12px 16px}.op2-cr p{grid-column:1/-1}
}
'''
CSS+=r'''@media(max-width:900px){.op2 .op2-pi .op2-pr p,.op2 .op2-all .op2-pr p{grid-column:1/-1!important}}'''
