# 20 layout della sezione «Formazione e adozione» (Fabio, 2026-12-15 15:31). Si aggiungono come alternative 4-23 dello slot adozione
# (1-3 restano le vecchie, la 3 «Righe» è quella salvata). Classi av-*; sezioni scure .sec.night, tranne dove indicato.
LAB="Formazione e adozione"
H2="Formiamo le <br>competenze per un nuovo <br>modo di lavorare."
H2L="Formiamo le competenze per un nuovo modo di lavorare."
TX="L’introduzione dell’intelligenza artificiale cambia il modo di svolgere le attività, le competenze richieste e le dinamiche di collaborazione. Accompagniamo l’azienda in questo cambiamento attraverso un percorso formativo dedicato a ogni livello dell’organizzazione."
LV=[("01","Management","Comprendere e guidare il cambiamento.","Comprendere l’impatto dell’AI sull’organizzazione, riconoscere le opportunità di applicazione e acquisire le competenze per guidare l’adozione e misurarne i risultati.","gov"),
    ("02","IT","Governare ed estendere le capacità dell’AI.","Acquisire le competenze per gestire l’infrastruttura, governarne l’utilizzo e sviluppare in autonomia nuovi strumenti e automazioni.","mod"),
    ("03","Persone","Evolvere le proprie competenze.","Comprendere come cambia il proprio lavoro, imparare a collaborare con l’AI e integrarne le capacità nelle attività quotidiane, attraverso formazione e affiancamento operativo.","ag")]
NOTE='<b>Formazione finanziata.</b> Il percorso formativo può essere finanziato attraverso i fondi interprofessionali.'
def make(ico):
    HD=f'<div class="g hd hdl"><p class="lab c-12 rv">{LAB}</p><h2 class="c-7 rv">{H2}</h2><div class="c-side rv"><p class="txt">{TX}</p></div></div>'
    HC=f'<div class="av-hc"><p class="lab rv">{LAB}</p><h2 class="rv">{H2L}</h2><p class="txt rv">{TX}</p></div>'
    NT=f'<p class="anote rv">{NOTE}</p>'
    NP=f'<p class="av-pill rv"><i></i>{NOTE}</p>'
    def S(n,inner,cls='night'):return f'<section class="sec {cls} av av{n}"><div class="w">{inner}</div></section>'
    def each(f):return ''.join(f(*x) for x in LV)
    V=[]
    # 1 colonne con filetto
    V.append(('Tre colonne',S(1,HD+'<div class="av-c3 blk">'+each(lambda n,l,h,t,k:f'<div class="av-col rv"><p class="av-n">{n}</p><p class="av-l">{l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>'+NT)))
    # 2 card a filetto con icona
    V.append(('Card a filetto',S(2,HD+'<div class="av-c3 blk">'+each(lambda n,l,h,t,k:f'<div class="av-card rv">{ico(k)}<p class="av-l">{l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>'+NP)))
    # 3 card impilate
    V.append(('Card che si impilano',S(3,HD+'<div class="av-stk blk">'+each(lambda n,l,h,t,k:f'<div class="av-sc"><div><p class="av-n">{n}</p><p class="av-l">{l}</p></div><div><h3>{h}</h3><p class="txt s">{t}</p></div></div>')+'</div>'+NT)))
    # 4 schede
    tabs=''.join(f'<button type="button" class="av-tb{" on" if i==0 else ""}" data-i="{i}"><span>{n}</span>{l}</button>' for i,(n,l,h,t,k) in enumerate(LV))
    pans=''.join(f'<div class="av-tp{" on" if i==0 else ""}" data-i="{i}"><h3>{h}</h3><p class="txt">{t}</p></div>' for i,(n,l,h,t,k) in enumerate(LV))
    V.append(('Schede',S(4,HD+f'<div class="av-tabs blk rv" data-auto="1"><div class="av-tbl">{tabs}</div><div class="av-tpp">{pans}</div></div>'+NT)))
    # 5 righe che si aprono
    V.append(('Righe che si aprono',S(5,HD+'<div class="av-acc blk">'+''.join(f'<div class="av-ai rv{" on" if i==0 else ""}"><button type="button" class="av-ah"><span class="av-n">{n}</span><span class="av-l">{l}</span><b>{h}</b><i></i></button><div class="av-ab"><p class="txt s">{t}</p></div></div>' for i,(n,l,h,t,k) in enumerate(LV))+'</div>'+NT)))
    # 6 titolo fermo a sinistra
    V.append(('Titolo fermo a sinistra',S(6,f'<div class="av-spl"><div class="av-stick"><p class="lab rv">{LAB}</p><h2 class="rv">{H2}</h2><p class="txt rv">{TX}</p></div><div class="av-list">'+each(lambda n,l,h,t,k:f'<div class="av-li rv"><p class="av-n">{n} · {l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+f'{NP}</div></div>')))
    # 7 numeri giganti
    V.append(('Numeri giganti',S(7,HD+'<div class="blk">'+each(lambda n,l,h,t,k:f'<div class="av-big rv"><p class="av-gn">{n}</p><div><p class="av-l">{l}</p><h3>{h}</h3><p class="txt s">{t}</p></div></div>')+'</div>'+NT)))
    # 8 gradini
    V.append(('Gradini',S(8,HD+'<div class="av-steps blk">'+''.join(f'<div class="av-st rv" style="--s:{i}"><p class="av-n">{n}</p><p class="av-l">{l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>' for i,(n,l,h,t,k) in enumerate(LV))+'</div>'+NT)))
    # 9 percorso orizzontale
    V.append(('Percorso orizzontale',S(9,HD+'<div class="av-tl blk rv"><div class="av-tln"><s></s></div>'+each(lambda n,l,h,t,k:f'<div class="av-tlp"><i></i><p class="av-l">{l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>'+NT)))
    # 10 percorso verticale
    V.append(('Percorso verticale',S(10,HD+'<div class="av-vt blk">'+each(lambda n,l,h,t,k:f'<div class="av-vp rv"><i></i><p class="av-n">{n} · {l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>'+NT)))
    # 11 bento
    a,b,c=LV
    V.append(('Bento',S(11,HD+f'<div class="av-bento blk"><div class="av-card av-bm rv">{ico(a[4])}<p class="av-l">{a[1]}</p><h3>{a[2]}</h3><p class="txt">{a[3]}</p></div>'+''.join(f'<div class="av-card rv">{ico(x[4])}<p class="av-l">{x[1]}</p><h3>{x[2]}</h3><p class="txt s">{x[3]}</p></div>' for x in (b,c))+f'<div class="av-card av-bn rv"><p>{NOTE}</p></div></div>')))
    # 12 tabella
    V.append(('Tabella',S(12,HD+'<div class="av-tab blk rv"><div class="av-tr av-th"><span>Livello</span><span>Obiettivo</span><span>Competenze</span></div>'+each(lambda n,l,h,t,k:f'<div class="av-tr"><span class="av-l"><em>{n}</em>{l}</span><b>{h}</b><p class="txt s">{t}</p></div>')+'</div>'+NT)))
    # 13 livello a tutta larghezza
    V.append(('Livello in grande',S(13,HD+'<div class="blk">'+each(lambda n,l,h,t,k:f'<div class="av-xl rv"><p class="av-xn">{l}</p><div><h3>{h}</h3><p class="txt s">{t}</p></div></div>')+'</div>'+NT)))
    # 14 scorrimento orizzontale
    V.append(('Scorrimento orizzontale',S(14,HD+'<div class="av-hs blk rv">'+each(lambda n,l,h,t,k:f'<div class="av-card av-hc2">{ico(k)}<p class="av-n">{n}</p><p class="av-l">{l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+f'<div class="av-card av-hc2 av-hn"><p>{NOTE}</p></div></div>')))
    # 15 pannello unico
    V.append(('Pannello unico',S(15,HD+'<div class="av-pan blk rv"><div class="av-pc">'+each(lambda n,l,h,t,k:f'<div>{ico(k)}<p class="av-l">{l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+f'</div><div class="av-pf">{NOTE}</div></div>')))
    # 16 card con pillola "per chi"
    WHO={'Management':'Direzione e responsabili','IT':'Team tecnici','Persone':'Tutta l’organizzazione'}
    V.append(('Card con destinatari',S(16,HD+'<div class="av-c3 blk">'+each(lambda n,l,h,t,k:f'<div class="av-card rv"><p class="av-who">{WHO[l]}</p><p class="av-l av-l2">{l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>'+NP)))
    # 17 barre che crescono
    V.append(('Percorso che cresce',S(17,HD+'<div class="av-c3 blk">'+''.join(f'<div class="av-col rv"><div class="av-bar"><s style="--w:{(i+1)*33.34}%"></s></div><p class="av-n">{n} / 03</p><p class="av-l">{l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>' for i,(n,l,h,t,k) in enumerate(LV))+'</div>'+NT)))
    # 18 centrata
    V.append(('Centrata',S(18,HC+'<div class="av-c3 av-ctr blk">'+each(lambda n,l,h,t,k:f'<div class="rv">{ico(k)}<p class="av-l">{l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>'+NP)))
    # 19 frasi grandi
    V.append(('Frasi grandi',S(19,HD+'<div class="blk av-ph">'+each(lambda n,l,h,t,k:f'<div class="rv"><p class="av-n">{n} · {l}</p><p class="av-pt">{h}</p><p class="txt s">{t}</p></div>')+'</div>'+NT)))
    # 20 sezione chiara
    V.append(('Sezione chiara',S(20,HD+'<div class="av-c3 blk">'+each(lambda n,l,h,t,k:f'<div class="av-card rv">{ico(k)}<p class="av-l">{l}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>'+NT,cls='paper')))
    return V
CSS=r'''
/* 20 layout Formazione e adozione */
.av .blk{margin-top:clamp(48px,5vw,80px)}
.av .av-n{font-size:13px;font-weight:600;color:#93A396;letter-spacing:.04em;margin:0 0 10px;font-variant-numeric:tabular-nums}
.av .av-l{font-size:13px;font-weight:600;color:#8EFF01;letter-spacing:.04em;text-transform:uppercase;margin:0 0 14px}
.av h3{margin:0 0 12px}.av .txt.s{margin:0}
.av .anote,.av .av-pill{margin-top:clamp(36px,4vw,56px)}
.av-pill{display:inline-flex;align-items:center;gap:10px;padding:12px 18px;border-radius:999px;border:1px solid rgba(238,242,234,.16);font-size:14px;color:#C8D2C9}.av-pill i{width:7px;height:7px;border-radius:50%;background:#8EFF01;flex:none}.av-pill b{color:#EEF2EA;margin-right:2px}
.av-c3{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(20px,2.4vw,32px)}
.av-col{border-top:1px solid rgba(238,242,234,.16);padding-top:24px}
.av-card{border:1px solid rgba(238,242,234,.14);border-radius:24px;padding:clamp(24px,2.4vw,36px);display:flex;flex-direction:column}
.av-card .ic{margin-bottom:28px}
/* 3 impilate */
.av-stk{display:flex;flex-direction:column;gap:20px}
.av-sc{position:sticky;top:calc(96px + var(--k,0)*16px);display:grid;grid-template-columns:1fr 2fr;gap:32px;background:#0E1A12;border:1px solid rgba(238,242,234,.14);border-radius:24px;padding:clamp(28px,3vw,48px);min-height:240px}
.av-sc:nth-child(2){--k:1}.av-sc:nth-child(3){--k:2}
/* 4 schede */
.av-tabs{display:grid;grid-template-columns:4fr 8fr;gap:clamp(24px,4vw,64px);border-top:1px solid rgba(238,242,234,.16);padding-top:28px}
.av-tbl{display:flex;flex-direction:column;gap:6px}
.av-tb{font:inherit;text-align:left;background:none;border:0;color:#93A396;font-size:clamp(22px,2vw,30px);font-weight:600;letter-spacing:-.02em;padding:10px 0;cursor:pointer;display:flex;gap:16px;align-items:baseline;position:relative}
.av-tb span{font-size:13px;letter-spacing:.04em}.av-tb.on{color:#EEF2EA}.av-tb.on::before{content:"";position:absolute;left:-18px;top:50%;width:6px;height:6px;margin-top:-3px;border-radius:50%;background:#8EFF01}
.av-tpp{position:relative;min-height:200px}.av-tp{position:absolute;inset:0;opacity:0;transform:translateY(10px);transition:opacity .5s,transform .5s;pointer-events:none}.av-tp.on{opacity:1;transform:none;pointer-events:auto}
.av-tp h3{font-size:clamp(26px,2.6vw,40px)!important;letter-spacing:-.03em;margin-bottom:18px}
/* 5 righe che si aprono */
.av-ai{border-top:1px solid rgba(238,242,234,.16)}.av-ai:last-child{border-bottom:1px solid rgba(238,242,234,.16)}
.av-ah{width:100%;font:inherit;color:inherit;background:none;border:0;cursor:pointer;display:grid;grid-template-columns:60px 200px 1fr 40px;align-items:center;gap:16px;padding:26px 0;text-align:left}
.av-ah .av-n,.av-ah .av-l{margin:0}.av-ah b{font-size:clamp(20px,1.9vw,28px);font-weight:600;letter-spacing:-.02em}
.av-ah i{width:36px;height:36px;border-radius:50%;border:1px solid rgba(238,242,234,.2);position:relative;justify-self:end}.av-ah i::before,.av-ah i::after{content:"";position:absolute;left:50%;top:50%;width:12px;height:1.5px;margin:-.75px 0 0 -6px;background:#EEF2EA;transition:transform .3s}.av-ah i::after{transform:rotate(90deg)}.av-ai.on .av-ah i::after{transform:rotate(0)}
.av-ab{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s cubic-bezier(.2,.7,.2,1)}.av-ab>p{overflow:hidden;padding-left:276px;max-width:780px}.av-ai.on .av-ab{grid-template-rows:1fr}.av-ai.on .av-ab>p{padding-bottom:28px}
/* 6 titolo fermo */
.av-spl{display:grid;grid-template-columns:5fr 6fr;gap:clamp(32px,6vw,120px)}.av-stick{position:sticky;top:110px;align-self:start}.av-stick .txt{margin-top:24px}
.av-list{display:flex;flex-direction:column}.av-li{padding:36px 0;border-top:1px solid rgba(238,242,234,.16)}.av-li:first-child{border-top:0;padding-top:0}
/* 7 numeri giganti */
.av-big{display:grid;grid-template-columns:3fr 7fr;gap:32px;padding:36px 0;border-top:1px solid rgba(238,242,234,.16);align-items:start}
.av-gn{margin:0;font-size:clamp(80px,11vw,170px);font-weight:600;letter-spacing:-.06em;line-height:.85;color:transparent;-webkit-text-stroke:1.2px rgba(238,242,234,.35)}
/* 8 gradini */
.av-steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;align-items:end}
.av-st{border:1px solid rgba(238,242,234,.14);border-radius:24px 24px 0 0;border-bottom:0;padding:28px;min-height:calc(300px + var(--s)*90px);display:flex;flex-direction:column;justify-content:flex-end;background:linear-gradient(180deg,rgba(142,255,1,calc(.02 + var(--s)*.035)),transparent)}
/* 9 percorso orizzontale */
.av-tl{display:grid;grid-template-columns:repeat(3,1fr);gap:32px;position:relative;padding-top:40px}
.av-tln{position:absolute;left:0;right:0;top:5px;height:1px;background:rgba(238,242,234,.16)}.av-tln s{display:block;height:100%;width:0;background:#8EFF01;transition:width 1.8s cubic-bezier(.2,.7,.2,1)}.av-tl.in .av-tln s{width:100%}
.av-tlp{position:relative}.av-tlp>i{position:absolute;top:-41px;left:0;width:11px;height:11px;border-radius:50%;background:#0E1A12;border:2px solid #8EFF01}
/* 10 percorso verticale */
.av-vt{position:relative;padding-left:44px;max-width:820px;margin-left:auto}.av-vt::before{content:"";position:absolute;left:5px;top:8px;bottom:8px;width:1px;background:rgba(238,242,234,.16)}
.av-vp{position:relative;padding-bottom:44px}.av-vp:last-child{padding-bottom:0}.av-vp>i{position:absolute;left:-44px;top:3px;width:11px;height:11px;border-radius:50%;background:#8EFF01;box-shadow:0 0 0 5px rgba(142,255,1,.12)}
/* 11 bento */
.av-bento{display:grid;grid-template-columns:1.25fr 1fr;grid-template-rows:auto auto auto;gap:16px}.av-bm{grid-row:1/span 2}.av-bm h3{font-size:clamp(28px,2.8vw,42px)!important}.av-bn{grid-column:1/-1;flex-direction:row;align-items:center;padding:20px 28px}.av-bn p{margin:0;color:#C8D2C9}.av-bn b{color:#EEF2EA}
/* 12 tabella */
.av-tr{display:grid;grid-template-columns:2fr 4fr 6fr;gap:24px;padding:24px 0;border-top:1px solid rgba(238,242,234,.16);align-items:start}.av-tr:last-child{border-bottom:1px solid rgba(238,242,234,.16)}
.av-th{padding:0 0 14px;border-top:0;font-size:12px;font-weight:600;color:#93A396;letter-spacing:.06em;text-transform:uppercase}
.av-tr>b{font-size:clamp(18px,1.6vw,22px);font-weight:600;letter-spacing:-.02em;line-height:1.25}.av-tr .av-l{margin:0;display:flex;gap:10px}.av-tr .av-l em{font-style:normal;color:#93A396}
/* 13 livello in grande */
.av-xl{display:grid;grid-template-columns:6fr 5fr;gap:32px;padding:40px 0;border-top:1px solid rgba(238,242,234,.16);align-items:end}
.av-xn{margin:0;font-size:clamp(56px,8vw,128px);font-weight:600;letter-spacing:-.05em;line-height:.9;color:#EEF2EA}
.av-xl:hover .av-xn{color:#8EFF01}.av-xn{transition:color .4s}
/* 14 scorrimento orizzontale */
.av-hs{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:12px;scrollbar-width:thin;margin-right:calc(-1*var(--pad,40px));padding-right:var(--pad,40px)}
.av-hc2{flex:0 0 min(420px,80vw);scroll-snap-align:start;min-height:380px}.av-hn{justify-content:flex-end;background:rgba(142,255,1,.06)}.av-hn p{margin:0;font-size:18px;line-height:1.4;color:#C8D2C9}.av-hn b{color:#EEF2EA;display:block;font-size:22px;margin-bottom:8px}
/* 15 pannello unico */
.av-pan{border:1px solid rgba(238,242,234,.14);border-radius:28px;overflow:hidden}.av-pc{display:grid;grid-template-columns:repeat(3,1fr)}.av-pc>div{padding:clamp(28px,3vw,44px)}.av-pc>div+div{border-left:1px solid rgba(238,242,234,.14)}.av-pc .ic{margin-bottom:28px}
.av-pf{border-top:1px solid rgba(238,242,234,.14);padding:20px clamp(28px,3vw,44px);font-size:14px;color:#C8D2C9}.av-pf b{color:#EEF2EA;margin-right:4px}
/* 16 destinatari */
.av-who{align-self:flex-start;margin:0 0 40px;font-size:12px;font-weight:600;padding:7px 12px;border-radius:999px;background:rgba(142,255,1,.1);color:#C8F58A;border:1px solid rgba(142,255,1,.25)}.av-l2{color:#93A396!important}
/* 17 cresce */
.av-bar{height:4px;border-radius:2px;background:rgba(238,242,234,.1);margin-bottom:24px;overflow:hidden}.av-bar s{display:block;height:100%;width:0;background:#8EFF01;transition:width 1.4s cubic-bezier(.2,.7,.2,1) .2s}.av17 .rv.in .av-bar s{width:var(--w)}.av17 .av-col{border-top:0;padding-top:0}
/* 18 centrata */
.av-hc{text-align:center;max-width:860px;margin:0 auto}.av-hc .txt{margin:24px auto 0;max-width:640px}.av-ctr{text-align:center}.av-ctr .ic{margin:0 auto 24px}.av18 .av-pill{display:flex;width:max-content;max-width:100%;margin-left:auto;margin-right:auto}
/* 19 frasi grandi */
.av-ph{display:flex;flex-direction:column;gap:clamp(40px,5vw,72px);max-width:980px}.av-pt{margin:0 0 14px;font-size:clamp(32px,4vw,60px);font-weight:600;letter-spacing:-.04em;line-height:1.02;color:#EEF2EA}.av-ph .txt{max-width:620px}
/* 20 chiara */
.av20.paper{background:#F3F1EB!important;color:#121314}.av20 h2,.av20 h3{color:#121314!important}.av20 .txt{color:#5E605D!important}.av20 .lab{color:#8A8C88!important}
.av20 .av-card{background:#fff;border-color:rgba(18,19,20,.08)}.av20 .av-l{color:#121314}.av20 .anote{color:#5E605D}.av20 .anote b{color:#121314}
@media(max-width:860px){
.av-c3,.av-steps,.av-tl,.av-pc{grid-template-columns:1fr}.av-steps .av-st{min-height:0;border-radius:20px;border-bottom:1px solid rgba(238,242,234,.14)}
.av-sc{grid-template-columns:1fr;gap:12px;min-height:0;top:calc(80px + var(--k,0)*12px)}
.av-tabs{grid-template-columns:1fr}.av-tbl{flex-direction:row;gap:18px;overflow-x:auto}.av-tb{font-size:20px;white-space:nowrap}.av-tb.on::before{display:none}.av-tb.on{text-decoration:underline;text-decoration-color:#8EFF01;text-underline-offset:8px}.av-tpp{min-height:260px}
.av-ah{grid-template-columns:1fr 36px;gap:6px 12px}.av-ah .av-n{display:none}.av-ah .av-l{grid-column:1}.av-ah b{grid-column:1}.av-ah i{grid-column:2;grid-row:1/span 2}.av-ab>p{padding-left:0}
.av-spl{grid-template-columns:1fr}.av-stick{position:static}.av-list{margin-top:40px}
.av-big,.av-xl,.av-tr{grid-template-columns:1fr;gap:10px}.av-th{display:none}.av-gn{font-size:84px}
.av-tl{padding-top:0;padding-left:28px}.av-tln{left:5px;right:auto;top:0;bottom:0;width:1px;height:auto}.av-tln s{width:100%!important;height:0;transition:height 1.8s}.av-tl.in .av-tln s{height:100%}.av-tlp>i{top:4px;left:-28px}
.av-vt{padding-left:32px}.av-vp>i{left:-32px}
.av-bento{grid-template-columns:1fr}.av-bm{grid-row:auto}.av-bn{flex-direction:column;align-items:flex-start}
.av-pc>div+div{border-left:0;border-top:1px solid rgba(238,242,234,.14)}
.av-pill{border-radius:18px;align-items:flex-start}.av-pill i{margin-top:7px}
}
'''
JS=r'''(function(){
document.addEventListener('click',function(e){var b=e.target.closest('.av-tb');if(b){var w=b.closest('.av-tabs');w._u=1;sel(w,+b.dataset.i);return}
 var h=e.target.closest('.av-ah');if(h){var it=h.parentNode;it.classList.toggle('on')}});
function sel(w,i){w.querySelectorAll('.av-tb,.av-tp').forEach(function(x){x.classList.toggle('on',+x.dataset.i===i)})}
setInterval(function(){document.querySelectorAll('.av-tabs[data-auto]').forEach(function(w){if(w._u||!w.offsetParent)return;var r=w.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;var c=+(w.querySelector('.av-tb.on')||{dataset:{i:0}}).dataset.i;sel(w,(c+1)%3)})},4200);
})();
'''
# Sezione chiara (Fabio, 2026-12-15 16:13): tutte le versioni di Formazione e adozione su chiaro, un po' più scuro della sezione dopo (#F5F5F3)
LIGHT=r'''
.slot[data-s=adozione] .sec.paper{background:#EBEBE8!important}
.slot[data-s=adozione] :is(.av-col,.av-tabs,.av-ai,.av-li,.av-big,.av-tr,.av-xl,.av-pf,.arow,.arows){border-color:rgba(18,19,20,.12)!important}
.slot[data-s=adozione] :is(.av-card,.av-pan,.av-st,.av-sc){border-color:rgba(18,19,20,.08)!important;background:#F7F7F5!important}
.slot[data-s=adozione] .av-pc>div+div{border-color:rgba(18,19,20,.1)!important}
.slot[data-s=adozione] .av-tln,.slot[data-s=adozione] .av-vt::before,.slot[data-s=adozione] .av-bar{background:rgba(18,19,20,.12)!important}
.slot[data-s=adozione] .av-l{color:#121314!important}.slot[data-s=adozione] .av-n,.slot[data-s=adozione] .av-l2{color:#8A8C88!important}
.slot[data-s=adozione] .av-tb{color:#8A8C88}.slot[data-s=adozione] .av-tb.on{color:#121314}.slot[data-s=adozione] .av-tb.on::before{background:#121314}
.slot[data-s=adozione] :is(.av-xn,.av-pt,.av-ah b){color:#121314!important}.slot[data-s=adozione] .av-xl:hover .av-xn{color:#5E605D!important}
.slot[data-s=adozione] .av-gn{-webkit-text-stroke-color:rgba(18,19,20,.3)!important}
.slot[data-s=adozione] .av-tlp>i{background:#EBEBE8!important;border-color:#121314!important}.slot[data-s=adozione] .av-tln s,.slot[data-s=adozione] .av-bar s{background:#121314!important}
.slot[data-s=adozione] .av-vp>i{background:#121314!important;box-shadow:0 0 0 5px rgba(18,19,20,.08)!important}
.slot[data-s=adozione] .av-ah{color:#121314}.slot[data-s=adozione] .av-ah i{border-color:rgba(18,19,20,.2)!important}.slot[data-s=adozione] .av-ah i::before,.slot[data-s=adozione] .av-ah i::after{background:#121314!important}
.slot[data-s=adozione] .av-st{background:linear-gradient(180deg,rgba(18,19,20,calc(.02 + var(--s)*.03)),#F7F7F5)!important}
.slot[data-s=adozione] .av-who{background:#121314!important;color:#F5F5F3!important;border-color:#121314!important}
.slot[data-s=adozione] .av-pill{border-color:rgba(18,19,20,.14)!important;color:#5E605D!important}.slot[data-s=adozione] .av-pill i{background:#121314!important}.slot[data-s=adozione] .av-pill b,.slot[data-s=adozione] .av-pf b,.slot[data-s=adozione] .av-bn b,.slot[data-s=adozione] .av-hn b{color:#121314!important}
.slot[data-s=adozione] .av-pf,.slot[data-s=adozione] .av-bn p,.slot[data-s=adozione] .av-hn p{color:#5E605D!important}.slot[data-s=adozione] .av-hn{background:#F7F7F5!important}
'''
CSS+=LIGHT
