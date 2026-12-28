# Secondo giro di chiusura (Fabio 2026-12-24 08:00): solo il sito attuale nella barra + nuove prove da qui in avanti.
import re,json
KEEP={'hero':[31],'chisiamo':[11],'modello':[10],'intelligence':[3],'perche':[1],'adozione':[18],'operativo':[14],'clienti':[1],'chiusura':[17]}
def blocks(h,start):
    """Return end index of the <div ...> element starting at start (balanced)."""
    d=0;i=start
    for m in re.compile(r'<div\b|</div>').finditer(h,start):
        d+=1 if m.group(0)=='<div' else -1
        if d==0:return m.end()
    raise ValueError
def slot_span(h,k):
    s=h.index(f'<div class="slot" data-s="{k}"');n=h.find('<div class="slot" data-s=',s+10)
    return s,(n if n>0 else blocks(h,s))
def alts(h,s,e):
    out=[];inner=h.index('>',s)+1;i=inner
    while True:
        m=re.compile(r'<div class="alt[^"]*" data-a="(\d+)"').search(h,i,e)
        if not m:break
        m2=re.compile(r'<div class="alt[^"]*" data-a="(\d+)"').search(h,m.end(),e)
        ae=m2.start() if m2 else h.rindex('</div>',s,e)
        out.append((int(m.group(1)),m.start(),ae));i=ae
    return out
def new_alts(h):
    """Prove nuove: Dmood Intelligence come moduli in sequenza e con schermate più basse (copie dell'alternativa 3)."""
    s,e=slot_span(h,'intelligence');a=[x for x in alts(h,s,e) if x[0]==3][0];src=h[a[1]:a[2]]
    def cp(n,cls):return src.replace('class="alt on" data-a="3"',f'class="alt" data-a="{n}"',1).replace('class="alt" data-a="3"',f'class="alt" data-a="{n}"',1).replace('<section class="sec night ic4s pal"',f'<section class="sec night ic4s pal {cls}"',1)
    return [(8,'Moduli in sequenza',cp(8,'ixq'))]
ENTR=r"""
/* entrate a cascata dentro i blocchi */
@media(prefers-reduced-motion:no-preference){
.t3-h.rv>*,.t3-g.rv>div,.kp.rv>div,.st30 .lab{opacity:0;transform:translateY(28px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1)}
.t3-h.rv.in>*,.t3-g.rv.in>div,.kp.rv.in>div{opacity:1;transform:none}
.t3-h.rv>:nth-child(2){transition-delay:.1s}.t3-h.rv>:nth-child(3){transition-delay:.22s}
.t3-g.rv>div:nth-child(1){transition-delay:.15s}.t3-g.rv>div:nth-child(2){transition-delay:.27s}.t3-g.rv>div:nth-child(3){transition-delay:.39s}.t3-g.rv>div:nth-child(4){transition-delay:.51s}
.t3-h.rv,.t3-g.rv{transform:none!important;opacity:1!important}
.st30 .lab{opacity:1;transform:none}
.st30 .stw{display:inline-block;transform:translateY(.25em);transition:color .5s ease,transform .7s cubic-bezier(.2,.7,.2,1)}.st30 .stw.on{transform:none}
}
"""
def apply(h):
    add=new_alts(h)
    h=h.replace('<section class="sec night ic4s pal">','<section class="sec night ic4s pal ixs">',1)
    C3={};exec(open('/mnt/project-files/sito-ai-first/giro2/chisiamo3.py').read(),C3)
    for k,keep in KEEP.items():
        s,e=slot_span(h,k);parts=alts(h,s,e)
        if k=='chisiamo' and not any(n==16 for n,_,_ in C3['ALTS']):
            ms,me=slot_span(h,'modello');ps=h.index('<div class="mq-p',ms);pe=blocks(h,ps);cards=h[ps:pe]
            for (o,nw) in zip(re.findall(r'<h3>(.*?)</h3>',cards)[:2],[b[0] for b in C3['BLK15']]):cards=cards.replace(f'<h3>{o}</h3>',f'<h3>{nw}</h3>',1)
            ds=re.findall(r'<p class="txt s[^"]*">(.*?)</p>',cards)[:2]
            for (o,nw) in zip(ds,[b[1] for b in C3['BLK15']]):cards=cards.replace(o,nw,1)
            cards=re.sub(r'<p class="txt s[^"]*">',r'<p class="txt s pq-x">',cards)
            cards=re.sub(r'class="mq-h(?: sy-k)?"',r'class="mq-h sy-k"',cards)
            cards=re.sub(r'(<ul class="mq-l">.*?</ul>)(?!<span class="sy-pl")',r'\1<span class="sy-pl" aria-hidden="true"></span>',cards)
            C3['ALTS'].append((16,'Prova · tre righe guidate',C3['alt16'](cards)))
            C3['ALTS'].append((17,'Prova · in una schermata',C3['alt17'](cards.replace(' sy-k"','"'))))
            K10={};exec(open('/mnt/project-files/sito-ai-first/giro2/chisiamo10.py').read(),K10);C3['ALTS']+=K10['ALTS10'];C3['CSS']+=K10['CSS10']
        extra=''.join(x[2] for x in add) if k=='intelligence' else ''.join(f'<div class="alt" data-a="{n}">{x}</div>' for n,_,x in C3['ALTS']) if k=='chisiamo' else ''
        body=''.join(h[a:b] for n,a,b in parts if n in keep)+extra
        body=re.sub(r'<div class="alt on" data-a=',r'<div class="alt" data-a=',body)
        body=body.replace(f'<div class="alt" data-a="{keep[0]}"',f'<div class="alt on" data-a="{keep[0]}"',1)
        head=h[s:h.index('>',s)+1]
        tail=h[parts[-1][2]:e]
        h=h[:s]+head+body+tail+h[e:]
    h=h.replace('"modello": {"n": "Cos\'è l\'AI First?"','"modello": {"n": "Chi siamo, schema"',1)
    # modello: sottotitolo e principi per le prove 12-14
    i=h.index('<div class="slot" data-s="modello"');j=h.index('<div class="mq-p',i);h=h[:j]+C3['SUB']+h[j:]
    j=h.index('</section>',i);j=h.rindex('</div>',i,j);h=h[:j]+C3['PRI']+h[j:]
    m=re.search(r'"chisiamo": \{"n": "[^"]*", "a": \[([^\]]*)\]\}',h);nm=json.loads('['+m.group(1)+']')[:11]+[n for _,n,_ in C3['ALTS']]
    h=h[:m.start(1)]+json.dumps(nm,ensure_ascii=False)[1:-1]+h[m.end(1):]
    h=h.replace('</body>','<style>'+C3['CSS']+'</style><script>'+C3['JS15']+'</script></body>',1)
    # entrate: al cambio/caricamento rivela solo ciò che è già in vista, il resto entra allo scroll
    _o="s.querySelectorAll('.alt.on .rv').forEach(r=>r.classList.add('in'));"
    if _o in h:
        h=h.replace(_o,"(function(){var io=window.__rvio||(window.__rvio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');window.__rvio.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'}));s.querySelectorAll('.alt.on .rv').forEach(function(r){var b=r.getBoundingClientRect();if(b.top<innerHeight*.94&&b.bottom>0||b.bottom<0)r.classList.add('in');else{r.classList.remove('in');io.observe(r)}})})();")
    h=h.replace('</body>','<style>'+ENTR+'</style></body>',1)
    CP={};exec(open('/mnt/project-files/sito-ai-first/giro2/copy.py').read(),CP);h=CP['apply_copy'](h)
    PO={};exec(open('/mnt/project-files/sito-ai-first/giro2/polish.py').read(),PO);h=h.replace('</body>','<style>'+PO['CSS']+'</style><script>'+PO.get('JS_AF','')+'</script></body>',1)
    FZ={};exec(open('/mnt/project-files/sito-ai-first/giro2/footer5.py').read(),FZ);h=FZ['apply_ft'](h);CK={'__name__':'ck'};exec(open('/mnt/project-files/sito-ai-first/giro2/cookie.py').read(),CK);F6={'__name__':'f6'};exec(open('/mnt/project-files/sito-ai-first/giro2/footer6.py').read(),F6);h=F6['apply_f6'](h);HN={'__name__':'hn'};exec(open('/mnt/project-files/sito-ai-first/giro2/herocta.py').read(),HN);h=HN['apply_hn'](h);PZ={'__name__':'pz'};exec(open('/mnt/project-files/sito-ai-first/giro2/pulizia.py').read(),PZ);h=PZ['apply_pulizia'](h);A2={'__name__':'a2'};exec(open('/mnt/project-files/sito-ai-first/giro2/adozione2.py').read(),A2);h=A2['apply_ad2'](h);OP2={'__name__':'op2'};exec(open('/mnt/project-files/sito-ai-first/giro2/operativo2.py').read(),OP2);h=OP2['apply_op2'](h);IX2={'__name__':'ix2'};exec(open('/mnt/project-files/sito-ai-first/giro2/intel2.py').read(),IX2);h=IX2['apply_intel2'](h);AP={'__name__':'ap'};exec(open('/mnt/project-files/sito-ai-first/giro2/approccio.py').read(),AP);h=AP['apply_ap'](h);MN={'__name__':'mn'};exec(open('/mnt/project-files/sito-ai-first/giro2/minimal8.py').read(),MN);h=MN['apply_mn'](h);HR3={'__name__':'hr3'};exec(open('/mnt/project-files/sito-ai-first/giro2/herorot.py').read(),HR3);h=HR3['apply_herorot'](h);CO={'__name__':'co'};exec(open('/mnt/project-files/sito-ai-first/giro2/coerenza.py').read(),CO);h=CO['apply_co'](h);DZ={'__name__':'dz'};exec(open('/mnt/project-files/sito-ai-first/giro2/dissolvenze.py').read(),DZ);h=DZ['apply_dis'](h);h=CK['apply_ck'](h)
    # nomi delle prove nuove nel META
    m=re.search(r'"intelligence": \{"n": "[^"]*", "a": \[([^\]]*)\]\}',h)
    names=json.loads('['+m.group(1)+']')
    while len(names)<7:names.append('')
    names=names[:7]+[n for _,n,_ in add]
    h=h[:m.start(1)]+json.dumps(names,ensure_ascii=False)[1:-1]+h[m.end(1):]
    # barra: elenca solo le alternative presenti, numerate in sequenza
    a1="const many=META[k].a.length>3;op.classList.toggle('many',many);if(many)nmB.textContent=s.dataset.n+' · '+a+' '+META[k].a[a-1];op.innerHTML=META[k].a.map((n,j)=>`<button type=\"button\" data-a=\"${j+1}\" class=\"${a===j+1?'on':''}\">${many?j+1:(j+1)+' · '+n}</button>`).join('');"
    assert a1 in h,'bar'
    h=h.replace(a1,"const av=[...s.querySelectorAll(':scope>.alt')].map(x=>+x.dataset.a);const many=av.length>3;op.classList.toggle('many',many);const ix=av.indexOf(a)+1;nmB.textContent=s.dataset.n+(av.length>1?' · '+ix+' '+(ix===1?'Attuale':META[k].a[a-1]):'');op.innerHTML=av.length>1?av.map((x,j)=>`<button type=\"button\" data-a=\"${x}\" class=\"${a===x?'on':''}\">${many?j+1:(j+1)+' · '+(j===0?'Attuale':META[k].a[x-1])}</button>`).join(''):'';",1)
    a2="const show=(k,a)=>{const s=document.querySelector(`.slot[data-s=\"${k}\"]`);"
    assert a2 in h,'show'
    h=h.replace(a2,a2+"if(!s||!s.querySelector(`:scope>.alt[data-a=\"${a}\"]`))return;",1)
    a3="if(n>=1&&n<=META[cur.dataset.s].a.length)show(cur.dataset.s,n)"
    if a3 in h:h=h.replace(a3,"{const av=[...cur.querySelectorAll(':scope>.alt')].map(x=>+x.dataset.a);if(n>=1&&n<=av.length)show(cur.dataset.s,av[n-1])}",1)

    b1="ls.innerHTML=m.a.map(function(x,i){return '<button type=\"button\" data-v=\"'+(i+1)+'\" class=\"'+(a===i+1?'on ':'')+(sv===i+1?'sv':'')+'\"><i>'+(i+1)+'</i>'+x+'</button>'}).join('');"
    assert b1 in h,'mb'
    h=h.replace(b1,"var av=(mo||ag)?null:[].map.call(document.querySelectorAll('.slot[data-s=\"'+k+'\"]>.alt'),function(e){return +e.dataset.a});ls.innerHTML=m.a.map(function(x,i){if(av&&av.indexOf(i+1)<0)return '';var j=av?av.indexOf(i+1)+1:i+1;return '<button type=\"button\" data-v=\"'+(i+1)+'\" class=\"'+(a===i+1?'on ':'')+(sv===i+1?'sv':'')+'\"><i>'+j+'</i>'+(av&&j===1?'Attuale':x)+'</button>'}).join('');",1)
    b2="var m=s.META[cur];n=Math.max(1,Math.min(m.a.length,n));"
    assert b2 in h,'go'
    h=h.replace(b2,"var m=s.META[cur];var av=[].map.call(document.querySelectorAll('.slot[data-s=\"'+cur+'\"]>.alt'),function(e){return +e.dataset.a}),ca=s.shown(cur);if(av.indexOf(n)<0){var ii=av.indexOf(ca)+(n>ca?1:-1);n=av[Math.max(0,Math.min(av.length-1,ii))]}",1)
    h=h.replace("return '__mob'","void 0")
    # AI Connect e AI Governance nella barra (Fabio 24/12): quando lo schermo è al centro, la barra mostra le sue alternative; tocca il nome per passare dall'uno all'altro
    RP=[("function agEl(){","function acEl(){return [].find.call(document.querySelectorAll('.scr.acx'),function(e){return e.offsetParent})}var FOC='ac',ACS=0;agdb.then(function(d){if(!d)return;d.doc('sito-finale/aiconnect').get().then(function(x){if(x&&x.exists){ACS=+x.data().scelta||0;if(ACS&&window.ACV&&ACS<=ACV.length&&window.acSet)acSet(ACS);render(true)}}).catch(function(){})});document.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('.scr.acx,.scr.agx');if(t){FOC=t.classList.contains('acx')?'ac':'ag';render(true)}});function agEl(){"),
     ("var g=agEl();if(g&&window.AGV){var gr=g.getBoundingClientRect();if(gr.top<=innerHeight*.62&&gr.bottom>=innerHeight*.38)return '__ag'}","var vis=function(e){if(!e)return false;var r=e.getBoundingClientRect();return r.top<=innerHeight*.62&&r.bottom>=innerHeight*.38},ga=window.AGV&&vis(agEl()),ca=window.ACV&&vis(acEl());if(ga&&ca)return FOC==='ag'?'__ag':'__ac';if(ca)return '__ac';if(ga)return '__ag';"),
     ("ag=k==='__ag',","ag=k==='__ag'||k==='__ac',X=k==='__ac'?{V:window.ACV,el:acEl,n:'AI Connect',S:ACS}:{V:window.AGV,el:agEl,n:'AI Governance',S:AGS},"),
     ("{n:'AI Governance',a:AGV.map(","{n:X.n,a:X.V.map("),
     ("ag?+(agEl().getAttribute('data-v')||1):s.shown(k)","ag?+(X.el().getAttribute('data-v')||1):s.shown(k)"),
     ("ag?AGS:","ag?X.S:"),
     ("if(cur==='__ag'){n=Math.max(1,Math.min(AGV.length,n));agSet(n);","if(cur==='__ag'||cur==='__ac'){var V=cur==='__ac'?ACV:AGV;n=Math.max(1,Math.min(V.length,n));(cur==='__ac'?acSet:agSet)(n);"),
     ("cur==='__ag'?+(agEl().getAttribute('data-v')||1)","cur==='__ag'?+(agEl().getAttribute('data-v')||1):cur==='__ac'?+(acEl().getAttribute('data-v')||1)"),
     ("if(cur==='__ag'){var a=sh();","if(cur==='__ac'){var a=sh();ACS=ACS===a?0:a;render(true);agdb.then(function(d){if(d)d.doc('sito-finale/aiconnect').set({scelta:ACS,nome:ACS?ACV[ACS-1].n:'',aggiornato:new Date().toISOString()}).catch(function(){})});return}if(cur==='__ag'){var a=sh();"),
     ("lb.textContent=m.n;","lb.innerHTML=ag?m.n+' <span class=\"mb-sw\">⇄ '+(k==='__ac'?'AI Governance':'AI Connect')+'</span>':m.n;"),
    ]
    RP.append(("if(r.top<=y&&r.bottom>=y)best=k});return best}","if(r.top<=y&&r.bottom>=y)best=k});var cz=document.querySelector('.slot[data-s=chiusura]');if(!best&&s.META.chiusura&&cz&&cz.getBoundingClientRect().top<y)best='chiusura';var fz6=document.querySelector('.slot[data-s=footer]');if(s.META.footer&&fz6&&fz6.getBoundingClientRect().top<innerHeight*.82)best='footer';return best}"))
    # pulizia 25/12: niente selettori AI Connect / AI Governance (scelte 12 e 2)
    RP.append(('ca=window.ACV&&vis(acEl())','ca=false'));RP.append(('ga=window.AGV&&vis(agEl())','ga=false'))
    for a,b in RP:
        assert a in h,a[:40]
        h=h.replace(a,b,1)
    h=h.replace("ls.addEventListener('click',","lb.addEventListener('click',function(e){if(e.target.closest('.mb-sw')){FOC=cur==='__ac'?'ag':'ac';render(true)}});ls.addEventListener('click',",1)
    h=h.replace('</body>','<style>'+CSS+'</style><script>'+JS+'</script></body>',1)
    return h
CSS=r'''
#acb{display:none!important}
#mb .mb-sw{margin-left:8px;font-size:.82em;font-weight:500;opacity:.6;cursor:pointer;white-space:nowrap}#mb .mb-sw:hover{opacity:1}
/* Chi siamo: schema leggero, dettaglio nella scheda che si apre */
html body main .slot[data-s=modello] .mq-h .pq-x,html body main .slot[data-s=modello] .mq-h .mq-al,html body main .slot[data-s=modello] .mq-h .mq-l{display:none!important}
html body main .slot[data-s=modello] .mq-h{cursor:pointer;position:relative}
html body main .slot[data-s=modello] .mq-h h3{padding-right:52px;margin-bottom:0}
html body main .slot[data-s=modello] .mq-h .sy-pl{display:grid!important;opacity:1!important}
.pq-mo .pq-amb{margin:22px 0 0;padding:0;list-style:none;border-top:1px solid rgba(18,19,20,.14)}
.pq-mo .pq-amb li{padding:12px 0;border-bottom:1px solid rgba(18,19,20,.1);font-size:16px}
.pq-mo .pq-al{margin:28px 0 0;font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#5E605D}
/* Formazione: tre righe a filetto */
html.dms body main section.av .av-pan.av-pan.av-pan{background:transparent!important;box-shadow:none!important;border:0!important;padding:0!important;border-radius:0!important}
html.dms body main section.av .av-pc.av-pc{display:flex!important;flex-direction:column;gap:0!important;border-top:1px solid #121314}
html.dms body main section.av .av-pc>.sy-k{display:grid!important;grid-template-columns:3fr 4fr 5fr;gap:clamp(20px,3vw,48px);align-items:start;padding:32px 0!important;border:0!important;border-bottom:1px solid rgba(18,19,20,.16)!important;background:transparent!important;box-shadow:none!important;border-radius:0!important;cursor:default}
html.dms body main section.av .av-pc>.sy-k .ic{grid-row:1;grid-column:1}
html.dms body main section.av .av-pc>.sy-k .av-l{grid-row:1;grid-column:1;margin:8px 0 0 52px!important}
html.dms body main section.av .av-pc>.sy-k h3{grid-row:1;grid-column:2;margin:0!important;padding:0!important}
html.dms body main section.av .av-pc>.sy-k .pq-x{grid-row:1;grid-column:3;display:block!important;margin:0!important}
html.dms body main section.av .av-pc>.sy-k .sy-pl{display:none!important}
html.dms body main section.av .av-pf{border:0!important;padding:24px 0 0!important;background:transparent!important}
@media(max-width:860px){html.dms body main section.av .av-pc>.sy-k{grid-template-columns:1fr;gap:12px}html.dms body main section.av .av-pc>.sy-k>*{grid-column:1!important;grid-row:auto!important}html.dms body main section.av .av-pc>.sy-k .av-l{margin:0!important}}
/* Chiusura: titolo pieno */
html body section.cm.cm17 .cn17g{color:inherit!important}
/* Dmood Intelligence, prova «Moduli in sequenza» */
html body section.ixq .ma.ma{display:block!important;position:relative;min-height:clamp(460px,40vw,580px)}
html body section.ixq article.cd.cd{width:38%;background:transparent!important;box-shadow:none!important;border-radius:0!important;padding:0!important;border-top:1px solid rgba(238,242,234,.16);position:static;min-height:0!important;opacity:1!important;transform:none!important}
html body section.ixq article.cd.cd:last-child{border-bottom:1px solid rgba(238,242,234,.16)}
html body section.ixq .cdh{position:relative;padding:26px 56px 26px 0;cursor:pointer;margin:0!important}
html body section.ixq .cdh .nl{margin:0;font-size:20px;line-height:1.35;color:rgba(238,242,234,.5);transition:color .3s}
html body section.ixq .cdh .nl b{color:inherit}
html body section.ixq .cd.op .cdh .nl{color:#EEF2EA}
html body section.ixq .cdh .rb{display:none}
html body section.ixq .cdh::after{content:"";position:absolute;left:0;bottom:-1px;height:2px;width:0;background:#8EFF01}
html body section.ixq .cd.op .cdh::after{animation:ixbar var(--ixd,7s) linear forwards}
html body section.ixq.ixp .cd.op .cdh::after{animation-play-state:paused}
@keyframes ixbar{to{width:100%}}
html body section.ixq .cd .scr{position:absolute!important;right:0;top:0;width:58%!important;height:100%!important;margin:0!important;border-radius:24px!important;opacity:0;visibility:hidden;transition:opacity .5s ease,visibility 0s .5s;box-shadow:inset 0 0 0 1px rgba(238,242,234,.14)!important;background:#0D0E0F!important}
html body section.ixq .cd.op .scr{opacity:1;visibility:visible;transition:opacity .5s ease}
@media(max-width:860px){html body section.ixq .ma.ma{min-height:0}html body section.ixq article.cd.cd{width:100%}html body section.ixq .cd .scr{position:relative!important;width:100%!important;height:auto!important;min-height:340px;display:none!important;margin:0 0 24px!important}html body section.ixq .cd.op .scr{display:flex!important}}
/* Dmood Intelligence, prova «Schermate più basse» */
html body section.ixs article.cd.cd{min-height:0!important}
html body section.ixs .cd .scr{max-height:230px!important;min-height:0!important;overflow:hidden!important;-webkit-mask-image:linear-gradient(#000 72%,transparent);mask-image:linear-gradient(#000 72%,transparent)}
'''
JS=r'''(function(){
document.addEventListener('click',function(e){var k=e.target.closest('.slot[data-s=modello] .mq-h, .c6 .mq-h');if(k&&k.closest('.c7'))return;if(!k)return;setTimeout(function(){var c=document.querySelector('.pq-mo .pq-c');var l=k.querySelector('.mq-l');if(c&&l&&!c.querySelector('.pq-amb'))c.insertAdjacentHTML('beforeend','<p class="pq-al">Ambiti di applicazione</p><ul class="pq-amb">'+l.innerHTML+'</ul>')},0)});
document.querySelectorAll('section.ixq').forEach(function(sec){var cs=[].slice.call(sec.querySelectorAll('article.cd')),i=0,t=null,vis=false,D=7000;sec.style.setProperty('--ixd',D+'ms');
 function go(n,user){i=(n+cs.length)%cs.length;cs.forEach(function(c,j){c.classList.toggle('op',j===i)});var c=cs[i];var q=c.querySelector('.seq');if(q&&q._r)q._r();
  var b=c.querySelector('.cdh');b.style.setProperty('--r',Math.random());c.classList.remove('op');void c.offsetWidth;c.classList.add('op');clearTimeout(t);if(vis)t=setTimeout(function(){go(i+1)},D)}
 cs.forEach(function(c,j){c.querySelector('.cdh').addEventListener('click',function(e){e.preventDefault();go(j,true)})});
 new IntersectionObserver(function(es){es.forEach(function(e){vis=e.isIntersecting;sec.classList.toggle('ixp',!vis);if(vis)go(i);else clearTimeout(t)})},{threshold:.3}).observe(sec);go(0)});
})();'''
