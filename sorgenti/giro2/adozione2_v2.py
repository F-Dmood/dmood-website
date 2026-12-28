# Formazione e adozione, giro 2 (Fabio 27/12 08:03): le prove di prima erano troppo simili al Supporto operativo (3 colonne con icone).
# 10 layout diversi da quella sezione, stile del sito; copy dei tre percorsi riscritto per dire che sono corsi di formazione e a cosa servono.
# Classi ad3-*. Alt 19-28. Il testo dell'intestazione e della formazione finanziabile resta quello di Fabio.
import re,json
def end(h,i):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[i:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0:return i+t.end()
LEAD='Tre percorsi, uno per ogni livello dell’organizzazione.'
P=[('Management','Formazione per il management','Per guidare il cambiamento.','Direzione e responsabili di funzione','Percorsi per comprendere l’impatto dell’AI sull’organizzazione, individuare le opportunità di applicazione e misurare i risultati dell’adozione.'),
   ('IT','Formazione per l’IT','Per governare ed estendere l’AI.','Team IT e sistemi informativi','Percorsi tecnici per gestire l’infrastruttura, governarne l’utilizzo e sviluppare in autonomia nuovi strumenti e automazioni.'),
   ('Persone','Formazione per le persone','Per lavorare con l’AI ogni giorno.','Tutte le persone dell’organizzazione','Percorsi e affiancamento operativo per comprendere come cambia il proprio lavoro, collaborare con l’AI e integrarla nelle attività quotidiane.')]
def apply_ad2(h):
    s=h.index('<div class="slot" data-s="adozione"');a=h.index('<div class="alt on" data-a="18"',s);b=end(h,a);src=h[a:b]
    lab=re.search(r'<p class="lab c-12 rv">(.*?)</p>',src).group(1)
    tit=re.search(r'<h2 class="c-7 rv">(.*?)</h2>',src).group(1)
    desc=re.search(r'<div class="c-side rv"><p class="txt">(.*?)</p>',src).group(1)
    IC=re.findall(r'<span class="ic ">(<svg.*?</svg>)</span>',src)
    pf=re.search(r'<div class="av-pf"><b>(.*?)</b>\s*(.*?)</div>',src);pft,pfd=pf.group(1),pf.group(2)
    CAP='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3 1.5 8.5 12 14l8.6-4.5V16h1.9V8.5L12 3Zm-6.5 8.9V15c0 2.3 2.9 4.2 6.5 4.2s6.5-1.9 6.5-4.2v-3.1L12 15.3l-6.5-3.4Z"/></svg>'
    ic=lambda k:f'<span class="ad3-ic">{IC[k] if k<3 else CAP}</span>'
    head=f'<div class="g hd hdl"><p class="lab c-12 rv">{lab}</p><h2 class="c-7 rv">{tit}</h2><div class="c-side rv"><p class="txt">{desc}</p></div></div>'
    lead=f'<p class="ad3-lead rv">{LEAD}</p>'
    pfline=f'<div class="ad3-pf rv">{ic(3)}<p><b>{pft}</b> {pfd}</p></div>'
    sec=lambda cls,body:f'<section class="sec paper av ad3 {cls}"><div class="w">{body}</div></section>'
    V=[]
    # 1 selettore verticale: a sinistra i tre percorsi, a destra il dettaglio di quello scelto
    tabs=''.join(f'<button type="button" class="ad3-tb{" on" if i==0 else ""}" data-i="{i}"><span>0{i+1}</span><b>{p[1]}</b></button>' for i,p in enumerate(P))
    pans=''.join(f'<div class="ad3-pn{" on" if i==0 else ""}" data-i="{i}">{ic(i)}<h3>{p[2]}</h3><p class="ad3-who">{p[3]}</p><p>{p[4]}</p></div>' for i,p in enumerate(P))
    V.append(('Selettore verticale',sec('ad3-1',head+lead+f'<div class="ad3-tabs rv" data-ad3t><div class="ad3-tl">{tabs}</div><div class="ad3-tp">{pans}</div></div>'+pfline)))
    # 2 scalini: i tre livelli rientrano verso destra
    st=''.join(f'<div class="ad3-sc" style="--s:{i}">{ic(i)}<div><p class="ad3-l">{p[1]}</p><h3>{p[2]}</h3><p>{p[4]}</p></div></div>' for i,p in enumerate(P))
    V.append(('Scalini',sec('ad3-2',head+lead+f'<div class="ad3-scs rv">{st}</div>'+pfline)))
    # 3 tabella: percorso, per chi, obiettivo
    tr=''.join(f'<tr><th>{ic(i)}<span>{p[1]}</span></th><td>{p[3]}</td><td><b>{p[2]}</b> {p[4]}</td></tr>' for i,p in enumerate(P))
    V.append(('Tabella',sec('ad3-3',head+lead+f'<div class="rv"><table class="ad3-tab"><thead><tr><th>Percorso</th><th>Per chi</th><th>Obiettivo</th></tr></thead><tbody>{tr}</tbody></table></div>'+pfline)))
    # 4 numeri grandi a tutta riga
    nr=''.join(f'<div class="ad3-nr"><span class="ad3-big">0{i+1}</span><div class="ad3-nh"><p class="ad3-l">{p[1]}</p><h3>{p[2]}</h3></div><p>{p[4]}</p></div>' for i,p in enumerate(P))
    V.append(('Numeri grandi',sec('ad3-4',head+lead+f'<div class="ad3-nrs rv">{nr}</div>'+pfline)))
    # 5 pannello grafite con i tre percorsi
    gr=''.join(f'<div class="ad3-gr">{ic(i)}<div><p class="ad3-l">{p[1]}</p><h3>{p[2]}</h3><p>{p[4]}</p></div></div>' for i,p in enumerate(P))
    V.append(('Pannello grafite',sec('ad3-5',head+f'<div class="ad3-dk rv"><p class="ad3-dl">{LEAD}</p>{gr}<div class="ad3-dpf">{ic(3)}<p><b>{pft}</b> {pfd}</p></div></div>')))
    # 6 fasce piene una sotto l'altra
    fs=''.join(f'<div class="ad3-fs"><div class="ad3-fl">{ic(i)}<p class="ad3-l">{p[1]}</p></div><h3>{p[2]}</h3><p>{p[4]}</p></div>' for i,p in enumerate(P))
    V.append(('Fasce',sec('ad3-6',head+lead+f'<div class="ad3-fss rv">{fs}</div>'+pfline)))
    # 7 per chi / per cosa
    pc=''.join(f'<div class="ad3-pc"><div class="ad3-pc1"><span class="ad3-k">Per chi</span><b>{p[3]}</b></div><div class="ad3-pc2"><span class="ad3-k">{p[1]}</span><h3>{p[2]}</h3><p>{p[4]}</p></div></div>' for i,p in enumerate(P))
    V.append(('Per chi e per cosa',sec('ad3-7',head+lead+f'<div class="ad3-pcs rv">{pc}</div>'+pfline)))
    # 8 fisarmonica: titolo visibile, dettaglio al tocco (il primo aperto)
    ac=''.join(f'<div class="ad3-ac{" op" if i==0 else ""}"><button type="button" class="ad3-ah">{ic(i)}<span><span class="ad3-l">{p[1]}</span><b>{p[2]}</b></span><i class="ad3-pl"></i></button><div class="ad3-ab"><div><p class="ad3-who">{p[3]}</p><p>{p[4]}</p></div></div></div>' for i,p in enumerate(P))
    V.append(('Fisarmonica',sec('ad3-8',head+lead+f'<div class="ad3-acs rv">{ac}</div>'+pfline)))
    # 9 selettore a pillole sopra un pannello
    pl=''.join(f'<button type="button" class="ad3-tb{" on" if i==0 else ""}" data-i="{i}">{p[0]}</button>' for i,p in enumerate(P))
    pp=''.join(f'<div class="ad3-pn{" on" if i==0 else ""}" data-i="{i}"><div><p class="ad3-l">{p[1]}</p><h3>{p[2]}</h3></div><div><p class="ad3-who">{p[3]}</p><p>{p[4]}</p></div></div>' for i,p in enumerate(P))
    V.append(('Selettore a pillole',sec('ad3-9',head+f'<div class="ad3-pls rv" data-ad3t><div class="ad3-plb"><span>{LEAD}</span><div class="ad3-seg">{pl}</div></div><div class="ad3-tp">{pp}</div></div>'+pfline)))
    # 10 righe a sinistra, finanziabile come colonna grafite a destra
    rr=''.join(f'<div class="ad3-rr">{ic(i)}<div><p class="ad3-l">{p[1]}</p><h3>{p[2]}</h3><p>{p[4]}</p></div></div>' for i,p in enumerate(P))
    V.append(('Righe e colonna finanziabile',sec('ad3-10',head+f'<div class="ad3-rc rv"><div><p class="ad3-lead">{LEAD}</p>{rr}</div><aside class="ad3-side">{ic(3)}<p class="ad3-l">Fondi interprofessionali</p><h3>{pft}</h3><p>{pfd}</p></aside></div>')))
    out=''.join(f'<div class="alt" data-a="{19+i}">{x}</div>' for i,(n,x) in enumerate(V))
    h=h[:b]+out+h[b:]
    i=h.index('META=')+5;d,k=json.JSONDecoder().raw_decode(h[i:])
    nm=d['adozione']['a'];nm+=['']*(18-len(nm));del nm[18:];nm+=[n for n,_ in V]
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+k:]
    return h.replace('</body>','<style>'+CSS+'</style><script>'+JS+'</script></body>',1)
JS=r'''document.addEventListener('click',function(e){var t=e.target.closest('.ad3 [data-ad3t] .ad3-tb');if(t){var w=t.closest('[data-ad3t]'),i=t.dataset.i;w.querySelectorAll('.ad3-tb').forEach(function(x){x.classList.toggle('on',x.dataset.i===i)});w.querySelectorAll('.ad3-pn').forEach(function(x){x.classList.toggle('on',x.dataset.i===i)});return}var a=e.target.closest('.ad3-ah');if(a){var c=a.parentNode,o=!c.classList.contains('op');c.parentNode.querySelectorAll('.ad3-ac').forEach(function(x){x.classList.remove('op')});if(o)c.classList.add('op')}});'''
CSS=r'''
.ad3 .ad3-ic{width:48px;height:48px;border-radius:14px;background:#E4E5E0;color:#4A4C49;display:grid;place-items:center;flex:none}.ad3 .ad3-ic svg{width:22px;height:22px}
.ad3 .ad3-l{margin:0 0 8px!important;font-size:12px!important;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:#8A8C88!important}
.ad3 h3{margin:0 0 10px;font-size:22px;line-height:1.2;letter-spacing:-.02em;font-weight:600;color:#121314}
.ad3 p{color:#5E605D}.ad3 .w p:not(.ad3-l):not(.lab):not(.txt){font-size:15.5px;line-height:1.55;margin:0}
.ad3 .ad3-who{font-size:13px!important;font-weight:600;color:#121314!important;margin:0 0 8px!important}
.ad3-lead{margin:56px 0 20px!important;font-size:17px!important;font-weight:600;color:#121314!important}
.ad3-pf{display:flex;align-items:center;gap:16px;margin-top:28px;padding-top:24px;border-top:1px solid rgba(18,19,20,.12)}.ad3-pf .ad3-ic{width:40px;height:40px;border-radius:12px}.ad3-pf b{color:#121314}
/* 1 */
.ad3-tabs{display:grid;grid-template-columns:4fr 8fr;gap:20px}
.ad3-tl{display:flex;flex-direction:column;gap:8px}
.ad3-tb{font:inherit;text-align:left;cursor:pointer;border:0;background:transparent;border-radius:18px;padding:20px 22px;display:flex;gap:16px;align-items:baseline;color:#8A8C88;transition:background .3s,color .3s}
.ad3-tb span{font-size:13px;font-weight:600}.ad3-tb b{font-size:18px;font-weight:600;letter-spacing:-.01em}
.ad3-tb.on,.ad3-tb:hover{background:#F4F4F2;color:#121314}
.ad3-tp{display:grid}.ad3-pn{grid-area:1/1;opacity:0;visibility:hidden;transition:opacity .45s}.ad3-pn.on{opacity:1;visibility:visible}
.ad3-1 .ad3-pn{background:#F4F4F2;border-radius:22px;padding:36px}.ad3-1 .ad3-pn .ad3-ic{margin-bottom:28px;background:#E4E5E0}.ad3-1 .ad3-pn h3{font-size:28px}
/* 2 */
.ad3-scs{display:flex;flex-direction:column;gap:12px}
.ad3-sc{margin-left:calc(var(--s)*16.66%);width:66.66%;display:grid;grid-template-columns:48px 1fr;gap:22px;background:#F4F4F2;border-radius:22px;padding:28px 32px}
/* 3 */
.ad3-tab{width:100%;border-collapse:collapse}
.ad3-tab th,.ad3-tab td{text-align:left;vertical-align:top;padding:24px 20px 24px 0;border-bottom:1px solid rgba(18,19,20,.12);font-size:15.5px;line-height:1.55;color:#5E605D}
.ad3-tab thead th{font-size:12px;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:#8A8C88;padding-top:0;padding-bottom:14px;border-bottom-color:#121314}
.ad3-tab tbody th{width:30%}.ad3-tab tbody th span{display:block;margin-top:14px;font-size:17px;font-weight:600;color:#121314}.ad3-tab td:nth-child(2){width:22%;color:#121314;font-weight:500}
.ad3-tab td b{display:block;color:#121314;font-size:18px;margin-bottom:4px}
/* 4 */
.ad3-nrs{border-top:1px solid rgba(18,19,20,.12)}
.ad3-nr{display:grid;grid-template-columns:2fr 4fr 6fr;gap:32px;align-items:baseline;padding:32px 0;border-bottom:1px solid rgba(18,19,20,.12)}
.ad3-big{font-size:64px;line-height:.9;font-weight:600;letter-spacing:-.05em;color:#D8D9D4}
/* 5 */
.ad3-dk{margin-top:56px;background:#121314;border-radius:28px;padding:44px 48px;display:grid;grid-template-columns:repeat(3,1fr);gap:0 40px}
.ad3-dl{grid-column:1/-1;margin:0 0 32px!important;font-size:17px!important;font-weight:600;color:#F2F4F0!important}
.ad3-gr{display:flex;flex-direction:column;gap:20px;padding-top:28px;border-top:1px solid rgba(242,244,240,.14)}
.ad3-dk .ad3-ic{background:#24262A;color:#C8CBC6}.ad3-dk h3{color:#F2F4F0}.ad3-dk p:not(.ad3-l){color:#A3A6A1!important}
.ad3-dpf{grid-column:1/-1;display:flex;align-items:center;gap:16px;margin-top:36px;padding-top:24px;border-top:1px solid rgba(242,244,240,.14)}.ad3-dpf b{color:#F2F4F0}.ad3-dpf .ad3-ic{width:40px;height:40px}
/* 6 */
.ad3-fss{display:flex;flex-direction:column;gap:8px}
.ad3-fs{display:grid;grid-template-columns:4fr 3fr 5fr;gap:32px;align-items:center;background:#F4F4F2;border-radius:20px;padding:24px 32px}
.ad3-fl{display:flex;align-items:center;gap:16px}.ad3-fl .ad3-l{margin:0!important;color:#121314!important}.ad3-fs h3{margin:0}
/* 7 */
.ad3-pcs{border-top:1px solid #121314}
.ad3-pc{display:grid;grid-template-columns:4fr 8fr;gap:32px;padding:32px 0;border-bottom:1px solid rgba(18,19,20,.12)}
.ad3-k{display:block;font-size:12px;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:#8A8C88;margin-bottom:10px}
.ad3-pc1 b{font-size:20px;font-weight:600;letter-spacing:-.01em;color:#121314;line-height:1.25;display:block;max-width:14em}
/* 8 */
.ad3-acs{border-top:1px solid rgba(18,19,20,.12)}
.ad3-ac{border-bottom:1px solid rgba(18,19,20,.12)}
.ad3-ah{font:inherit;width:100%;background:none;border:0;cursor:pointer;display:grid;grid-template-columns:48px 1fr 32px;gap:22px;align-items:center;padding:24px 0;text-align:left}
.ad3-ah b{display:block;font-size:22px;font-weight:600;letter-spacing:-.02em;color:#121314}.ad3-ah .ad3-l{display:block}
.ad3-pl{width:32px;height:32px;border-radius:50%;border:1px solid rgba(18,19,20,.2);position:relative}.ad3-pl::before,.ad3-pl::after{content:"";position:absolute;left:50%;top:50%;width:12px;height:1.6px;background:#121314;transform:translate(-50%,-50%);transition:transform .3s}.ad3-pl::after{transform:translate(-50%,-50%) rotate(90deg)}.ad3-ac.op .ad3-pl::after{transform:translate(-50%,-50%) rotate(0)}
.ad3-ab{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s ease}.ad3-ab>div{overflow:hidden;padding-left:70px;max-width:760px}.ad3-ac.op .ad3-ab{grid-template-rows:1fr}.ad3-ac.op .ad3-ab>div{padding-bottom:28px}
/* 9 */
.ad3-pls{margin-top:56px;background:#F4F4F2;border-radius:28px;padding:16px}
.ad3-plb{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:8px 8px 20px 20px}.ad3-plb>span{font-size:16px;font-weight:600;color:#121314}
.ad3-seg{display:flex;background:#E4E5E0;border-radius:99px;padding:4px}.ad3-seg .ad3-tb{padding:10px 18px;border-radius:99px;font-size:14px;font-weight:600;display:block}.ad3-seg .ad3-tb.on{background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.ad3-9 .ad3-pn{background:#fff;border-radius:20px;padding:36px;display:grid;grid-template-columns:5fr 7fr;gap:40px}.ad3-9 .ad3-pn h3{font-size:28px}
/* 10 */
.ad3-rc{display:grid;grid-template-columns:8fr 4fr;gap:20px;margin-top:56px;align-items:stretch}.ad3-rc .ad3-lead{margin-top:0!important}
.ad3-rr{display:grid;grid-template-columns:48px 1fr;gap:22px;padding:24px 0;border-top:1px solid rgba(18,19,20,.12)}
.ad3-side{background:#121314;border-radius:24px;padding:32px;display:flex;flex-direction:column}.ad3-side .ad3-ic{background:#24262A;color:#C8CBC6;margin-bottom:auto}.ad3-side .ad3-l{margin-top:40px!important;color:#8EFF01!important}.ad3-side h3{color:#F2F4F0}.ad3 .ad3-side p:not(.ad3-l){color:#A3A6A1}
@media(max-width:900px){
.ad3-lead{margin-top:36px!important}
.ad3-tabs,.ad3-rc,.ad3-9 .ad3-pn{grid-template-columns:1fr}
.ad3-tl{flex-direction:row;overflow-x:auto;gap:6px}.ad3-1 .ad3-tb{padding:12px 14px;flex:none}.ad3-1 .ad3-tb b{font-size:14px}.ad3-1 .ad3-pn{padding:24px}
.ad3-sc{margin-left:0;width:100%;grid-template-columns:40px 1fr;padding:22px;gap:16px}
.ad3-tab thead{display:none}.ad3-tab tr{display:block;padding:20px 0;border-bottom:1px solid rgba(18,19,20,.12)}.ad3-tab th,.ad3-tab td{display:block;width:auto!important;border:0;padding:4px 0}
.ad3-nr,.ad3-pc,.ad3-fs{grid-template-columns:1fr;gap:10px}.ad3-big{font-size:44px}
.ad3-dk{grid-template-columns:1fr;padding:28px 24px;gap:24px}
.ad3-fs{padding:22px}
.ad3-ab>div{padding-left:0}.ad3-ah{grid-template-columns:40px 1fr 32px;gap:14px}.ad3-ah b{font-size:19px}
.ad3-plb{flex-direction:column;align-items:flex-start;padding:8px 4px 16px}.ad3-9 .ad3-pn{padding:24px;gap:16px}
.ad3 h3{font-size:20px}
}
'''
