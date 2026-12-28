# Fabio 25/12 18:07: quando le animazioni dei componenti cambiano pagina o ripartono da zero, dissolvenza (niente stacchi).
def apply_dis(h):
    # AI Flow: prima di ripartire dal passo 0 lo schermo sfuma, si azzera e ricompare
    a="const d=ST[s];s=(s+1)%ST.length;t=setTimeout(step,d)"
    assert a in h
    h=h.replace(a,"const d=ST[s];s=(s+1)%ST.length;if(s===0&&motion){t=setTimeout(()=>{fw.classList.add('dz-out');t=setTimeout(()=>{fw.classList.add('dz-cut');step();void fw.offsetWidth;fw.classList.remove('dz-cut','dz-out')},600)},Math.max(0,d-600))}else t=setTimeout(step,d)",1)
    css='''<style>
/* My Agent: le pagine si incrociano in dissolvenza (la pagina 3 non resta più sempre visibile sotto) */
.seq .ph3{transition:opacity .7s ease!important}.seq .ph3:not(.on){opacity:0!important}.seq .ph3.on{opacity:1!important}
/* AI Flow */
.fw{transition:opacity .55s ease}.fw.dz-out{opacity:0}.fw.dz-cut,.fw.dz-cut *{transition:none!important}
/* AI Connect / AI Governance: lo schermo intero sfuma prima di ripartire e ricompare piano */
.scr.acx,.scr.agx{transition:opacity .6s ease}.scr.acx.out,.scr.agx.out{opacity:0}
</style>'''
    return h.replace('</body>',css+'</body>',1)
