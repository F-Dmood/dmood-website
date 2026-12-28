# Nuove proposte per la sezione Team / Il modello operativo (Fabio, 2026-12-16 15:40): alternative 4-15 dello slot operativo.
# Testi invariati; sezione chiara come la attuale (#F5F5F3), niente lime sul chiaro (tessere icone nere con glifo lime). Classi tm-*.
LAB="Il modello operativo"
H2="Un team dedicato all'evoluzione continua della tua azienda."
TX="Anche a regime, il team Dmood affianca l'IT e il management con le competenze specialistiche necessarie a far evolvere l'utilizzo dell'intelligenza artificiale, mantenendo il controllo dell'infrastruttura in azienda."
IT=[("01","Aggiornamento continuo","L'infrastruttura evolve con i modelli e le opportunità offerte dal mercato dell'AI.","fl"),
    ("02","Nuove applicazioni","Strumenti e automazioni per rispondere alle esigenze che emergono nel tempo.","mod"),
    ("03","Competenze dedicate","Il supporto di specialisti AI, senza la necessità di costruire internamente un intero team dedicato.","ag")]
def make(ico):
    HD=f'<div class="g hd"><p class="lab c-12 rv">{LAB}</p><h2 class="c-7 rv">{H2}</h2><div class="c-side rv"><p class="txt">{TX}</p></div></div>'
    HC=f'<div class="tm-hc"><p class="lab rv">{LAB}</p><h2 class="rv">{H2}</h2><p class="txt rv">{TX}</p></div>'
    def S(n,inner):return f'<section class="sec paper tm tm{n}"><div class="w">{inner}</div></section>'
    def each(f):return ''.join(f(*x) for x in IT)
    V=[]
    V.append(('Righe numerate',S(1,HD+'<div class="blk">'+each(lambda n,h,t,k:f'<div class="tm-row rv"><p class="tm-n">{n}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>')))
    V.append(('Card bianche',S(2,HD+'<div class="tm-c3 blk">'+each(lambda n,h,t,k:f'<div class="tm-card rv">{ico(k)}<h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>')))
    V.append(('Titolo fermo a sinistra',S(3,f'<div class="tm-spl"><div class="tm-stick"><p class="lab rv">{LAB}</p><h2 class="rv">{H2}</h2><p class="txt rv">{TX}</p></div><div>'+each(lambda n,h,t,k:f'<div class="tm-li rv">{ico(k)}<div><h3>{h}</h3><p class="txt s">{t}</p></div></div>')+'</div></div>')))
    V.append(('Pannello scuro',S(4,HD+'<div class="tm-dark blk rv">'+each(lambda n,h,t,k:f'<div>{ico(k)}<h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>')))
    V.append(('Frasi grandi',S(5,HD+'<div class="tm-ph blk">'+each(lambda n,h,t,k:f'<div class="rv"><p class="tm-n">{n}</p><p class="tm-pt">{h}.</p><p class="txt s">{t}</p></div>')+'</div>')))
    a,b,c=IT
    V.append(('Bento',S(6,HD+f'<div class="tm-bento blk"><div class="tm-card tm-bm rv">{ico(a[3])}<h3>{a[1]}</h3><p class="txt">{a[2]}</p></div>'+''.join(f'<div class="tm-card rv">{ico(x[3])}<h3>{x[1]}</h3><p class="txt s">{x[2]}</p></div>' for x in (b,c))+'</div>')))
    V.append(('Numeri giganti',S(7,HD+'<div class="tm-c3 blk">'+each(lambda n,h,t,k:f'<div class="tm-col rv"><p class="tm-gn">{n}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>')))
    V.append(('Centrata',S(8,HC+'<div class="tm-c3 tm-ctr blk">'+each(lambda n,h,t,k:f'<div class="rv">{ico(k)}<h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>')))
    tabs=''.join(f'<button type="button" class="tm-tb{" on" if i==0 else ""}" data-i="{i}"><span>{n}</span>{h}</button>' for i,(n,h,t,k) in enumerate(IT))
    pans=''.join(f'<div class="tm-tp{" on" if i==0 else ""}" data-i="{i}">{ico(k)}<p class="tm-pt">{t}</p></div>' for i,(n,h,t,k) in enumerate(IT))
    V.append(('Schede',S(9,HD+f'<div class="tm-tabs blk rv" data-auto="1"><div class="tm-tbl">{tabs}</div><div class="tm-tpp">{pans}</div></div>')))
    V.append(('Righe che si aprono',S(10,HD+'<div class="tm-acc blk">'+''.join(f'<div class="tm-ai rv{" on" if i==0 else ""}"><button type="button" class="tm-ah"><span class="tm-n">{n}</span><b>{h}</b><i></i></button><div class="tm-ab"><p class="txt s">{t}</p></div></div>' for i,(n,h,t,k) in enumerate(IT))+'</div>')))
    V.append(('Pannello unico',S(11,HD+'<div class="tm-pan blk rv">'+each(lambda n,h,t,k:f'<div>{ico(k)}<h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>')))
    V.append(('Colonne con barra',S(12,HD+'<div class="tm-c3 blk">'+each(lambda n,h,t,k:f'<div class="tm-col tm-cb rv"><p class="tm-n">{n}</p><h3>{h}</h3><p class="txt s">{t}</p></div>')+'</div>')))
    return V
CSS=r'''
/* proposte Team (tm-) */
.tm .blk{margin-top:clamp(48px,5vw,80px)}
.tm h3{margin:0 0 12px}.tm .txt.s{margin:0}
.tm .tm-n{font-size:13px;font-weight:600;color:#8A8C88;letter-spacing:.04em;margin:0 0 10px;font-variant-numeric:tabular-nums}
.tm-c3{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(20px,2.4vw,32px)}
.tm-card{background:#fff;border:1px solid rgba(18,19,20,.07);border-radius:24px;padding:clamp(24px,2.4vw,36px);display:flex;flex-direction:column}.tm-card .ic{margin-bottom:28px}
.tm-row{display:grid;grid-template-columns:1fr 4fr 6fr;gap:24px;align-items:baseline;padding:28px 0;border-top:1px solid rgba(18,19,20,.12)}.tm-row:last-child{border-bottom:1px solid rgba(18,19,20,.12)}.tm-row .tm-n,.tm-row h3{margin:0}
.tm-spl{display:grid;grid-template-columns:5fr 6fr;gap:clamp(32px,6vw,120px)}.tm-stick{position:sticky;top:110px;align-self:start}.tm-stick .txt{margin-top:24px}
.tm-li{display:grid;grid-template-columns:auto 1fr;gap:24px;padding:32px 0;border-top:1px solid rgba(18,19,20,.12)}.tm-li:first-child{border-top:0;padding-top:0}
.tm-dark{display:grid;grid-template-columns:repeat(3,1fr);background:#121314;border-radius:28px;overflow:hidden}.tm-dark>div{padding:clamp(28px,3vw,44px)}.tm-dark>div+div{border-left:1px solid rgba(238,242,234,.1)}
.tm-dark h3{color:#EEF2EA!important}.tm-dark .txt{color:#A3A6A1!important}.tm-dark .ic{margin-bottom:28px}
.tm-ph{display:flex;flex-direction:column;gap:clamp(40px,5vw,72px);max-width:980px}.tm-pt{margin:0 0 14px;font-size:clamp(30px,3.6vw,54px);font-weight:600;letter-spacing:-.04em;line-height:1.04;color:#121314}.tm-ph .txt{max-width:620px}
.tm-bento{display:grid;grid-template-columns:1.25fr 1fr;gap:16px}.tm-bm{grid-row:1/span 2;justify-content:flex-end}.tm-bm h3{font-size:clamp(28px,2.8vw,42px)!important}.tm-bm .ic{margin-bottom:auto}
.tm-col{border-top:1px solid rgba(18,19,20,.14);padding-top:24px}
.tm-gn{margin:0 0 20px;font-size:clamp(72px,8vw,128px);font-weight:600;letter-spacing:-.06em;line-height:.85;color:transparent;-webkit-text-stroke:1.2px rgba(18,19,20,.3)}
.tm-hc{text-align:center;max-width:860px;margin:0 auto}.tm-hc .txt{margin:24px auto 0;max-width:640px}.tm-ctr{text-align:center}.tm-ctr .ic{margin:0 auto 24px}
.tm-tabs{display:grid;grid-template-columns:5fr 7fr;gap:clamp(24px,4vw,64px);border-top:1px solid rgba(18,19,20,.14);padding-top:28px}
.tm-tbl{display:flex;flex-direction:column;gap:4px}.tm-tb{font:inherit;text-align:left;background:none;border:0;color:#8A8C88;font-size:clamp(22px,2vw,30px);font-weight:600;letter-spacing:-.02em;padding:10px 0;cursor:pointer;display:flex;gap:16px;align-items:baseline;min-height:44px}
.tm-tb span{font-size:13px;letter-spacing:.04em}.tm-tb.on{color:#121314}
.tm-tpp{position:relative;min-height:220px}.tm-tp{position:absolute;inset:0;opacity:0;transform:translateY(10px);transition:opacity .5s,transform .5s;pointer-events:none}.tm-tp.on{opacity:1;transform:none;pointer-events:auto}.tm-tp .ic{margin-bottom:24px}.tm-tp .tm-pt{font-size:clamp(24px,2.4vw,36px)}
.tm-ai{border-top:1px solid rgba(18,19,20,.12)}.tm-ai:last-child{border-bottom:1px solid rgba(18,19,20,.12)}
.tm-ah{width:100%;font:inherit;color:#121314;background:none;border:0;cursor:pointer;display:grid;grid-template-columns:60px 1fr 44px;align-items:center;gap:16px;padding:24px 0;text-align:left}.tm-ah .tm-n{margin:0}.tm-ah b{font-size:clamp(22px,2vw,30px);font-weight:600;letter-spacing:-.02em}
.tm-ah i{width:44px;height:44px;border-radius:50%;border:1px solid rgba(18,19,20,.18);position:relative}.tm-ah i::before,.tm-ah i::after{content:"";position:absolute;left:50%;top:50%;width:12px;height:1.5px;margin:-.75px 0 0 -6px;background:#121314;transition:transform .3s}.tm-ah i::after{transform:rotate(90deg)}.tm-ai.on .tm-ah i::after{transform:rotate(0)}
.tm-ab{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s cubic-bezier(.2,.7,.2,1)}.tm-ab>p{overflow:hidden;padding-left:76px;max-width:760px}.tm-ai.on .tm-ab{grid-template-rows:1fr}.tm-ai.on .tm-ab>p{padding-bottom:26px}
.tm-pan{display:grid;grid-template-columns:repeat(3,1fr);background:#fff;border:1px solid rgba(18,19,20,.07);border-radius:28px;overflow:hidden}.tm-pan>div{padding:clamp(28px,3vw,44px)}.tm-pan>div+div{border-left:1px solid rgba(18,19,20,.08)}.tm-pan .ic{margin-bottom:28px}
.tm-cb{border-top:3px solid #121314}
/* Fabio 2026-12-16 15:56: pannello unico con lo stesso sfondo della sezione, a filetto come la sezione 1 */
.tm11 .tm-pan{background:transparent;border-color:rgba(18,19,20,.14)}.tm11 .tm-pan>div+div{border-left-color:rgba(18,19,20,.14)}
@media(max-width:860px){.tm11 .tm-pan>div+div{border-top-color:rgba(18,19,20,.14)}}
@media(max-width:860px){
.tm-c3,.tm-dark,.tm-pan,.tm-bento,.tm-spl,.tm-tabs{grid-template-columns:1fr}.tm-bm{grid-row:auto}
.tm-row{grid-template-columns:1fr;gap:8px}.tm-stick{position:static}.tm-spl>div+div{margin-top:40px}
.tm-dark>div+div,.tm-pan>div+div{border-left:0;border-top:1px solid rgba(128,128,128,.18)}
.tm-tbl{flex-direction:row;overflow-x:auto;gap:18px}.tm-tb{font-size:19px;white-space:nowrap}.tm-tb.on{text-decoration:underline;text-underline-offset:8px}.tm-tpp{min-height:260px}
.tm-ah{grid-template-columns:1fr 44px}.tm-ah .tm-n{display:none}.tm-ab>p{padding-left:0}
}
'''
JS=r'''(function(){
document.addEventListener('click',function(e){var b=e.target.closest('.tm-tb');if(b){var w=b.closest('.tm-tabs');w._u=1;sel(w,+b.dataset.i);return}
 var h=e.target.closest('.tm-ah');if(h)h.parentNode.classList.toggle('on')});
function sel(w,i){w.querySelectorAll('.tm-tb,.tm-tp').forEach(function(x){x.classList.toggle('on',+x.dataset.i===i)})}
setInterval(function(){document.querySelectorAll('.tm-tabs[data-auto]').forEach(function(w){if(w._u||!w.offsetParent)return;var r=w.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;var c=+(w.querySelector('.tm-tb.on')||{dataset:{i:0}}).dataset.i;sel(w,(c+1)%3)})},4200);
})();
'''
