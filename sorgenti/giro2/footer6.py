# Footer finale come sezione a sé nella barra (Fabio 25/12 16:10: «rivedere meglio l'ultimo pezzo del footer, menu contatti ecc»).
# La chiusura 17 resta identica; il footer esce dalla chiusura e diventa lo slot «footer»: 1 = attuale (griglia a quattro colonne), 2-5 nuove.
import re,json
MAIL='info@developermood.com';LEG='Dmood S.r.l. · P.IVA 17789571001'
NAV=[('Il modello','#'),('Piattaforma','#'),('Clienti','#'),('Manifesto','#manifesto')]
ARR='<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M7 17 17 7M9 7h8v8"/></svg>'
def nav(cls='fz-v'):return f'<nav class="{cls}">'+''.join(f'<a href="{u}"{" class=mf-open" if "manifesto" in u else ""}>{t}</a>' for t,u in NAV)+'</nav>'
lab=lambda t:f'<span class="fz-lb">{t}</span>'
SEDE='<p>The Social Hub<br>Via dello Scalo San Lorenzo 10<br>00185 Roma</p>'.replace('<br>00185 Roma','<br>Roma')
CK='<a href="#" class="ck-open">Gestisci cookie</a>'
def bar(extra=''):return f'<div class="fr-bar"><span>{LEG}</span><span class="fr-bl">{CK}<span>© 2026</span></span></div>'
def end(h,i):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[i:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0:return i+t.end()
def apply_f6(h):
    m=re.search(r'<footer class="fzw">.*?</footer>',h,re.S);cur=m.group(0);h=h[:m.start()]+h[m.end():]
    br=re.search(r'<span class="cm-br">.*?</span>(?=<)',cur).group(0)
    PAY='Guidiamo le organizzazioni verso il modello AI First.'
    V=[('Attuale',cur)]
    # 2 griglia con frase: logo + frase a sinistra, tre colonne a destra, barra legale con cookie
    V.append(('Griglia con frase',f'<footer class="fzw"><div class="w fr fr2"><div class="fr-g"><div class="fr-b">{br}<p class="fr-pay">{PAY}</p></div><div>{lab("Esplora")}{nav()}</div><div class="fr-ct">{lab("Contatti")}<p><a href="mailto:{MAIL}">{MAIL}</a></p></div><div>{lab("Sede")}{SEDE}</div></div>{bar()}</div></footer>'))
    # 3 email in evidenza: riga grande con l'indirizzo, sotto le colonne
    V.append(('Email in evidenza',f'<footer class="fzw"><div class="w fr fr3"><a class="fr-mail" href="mailto:{MAIL}"><span>{lab("Scrivici")}<b>{MAIL}</b></span><i>{ARR}</i></a><div class="fr-g fr-g3"><div class="fr-b">{br}<p class="fr-pay">AI Business Engineering</p></div><div>{lab("Esplora")}{nav()}</div><div>{lab("Sede")}{SEDE}</div></div>{bar()}</div></footer>'))
    # 4 menu grande a sinistra, informazioni a destra
    V.append(('Menu grande',f'<footer class="fzw"><div class="w fr fr4"><div class="fr-2c">{nav("fr-big")}<div class="fr-info"><div class="fr-ct">{lab("Contatti")}<p><a href="mailto:{MAIL}">{MAIL}</a></p></div><div>{lab("Sede")}{SEDE}</div></div></div><div class="fr-bar fr-bar4"><span class="fr-bb">{br}<span>{LEG}</span></span><span class="fr-bl">{CK}<span>© 2026</span></span></div></div></footer>'))
    # 5 pannello: lo stesso contenuto dentro un pannello grafite, come le card del sito
    V.append(('Pannello',f'<footer class="fzw"><div class="w fr fr5"><div class="fr-pn"><div class="fr-g"><div class="fr-b">{br}<p class="fr-pay">{PAY}</p></div><div>{lab("Esplora")}{nav()}</div><div class="fr-ct">{lab("Contatti")}<p><a href="mailto:{MAIL}">{MAIL}</a></p></div><div>{lab("Sede")}{SEDE}</div></div></div>{bar()}</div></footer>'))
    s=h.index('<div class="slot" data-s="chiusura"');e=end(h,s)
    slot='<div class="slot" data-s="footer">'+''.join(f'<div class="alt{" on" if i==0 else ""}" data-a="{i+1}">{x}</div>' for i,(n,x) in enumerate(V))+'</div>'
    h=h[:e]+slot+h[e:]
    m=re.search(r'"chiusura": \{"n": "[^"]*", "a": \[[^\]]*\]\}',h)
    h=h[:m.end()]+', '+json.dumps({'footer':{'n':'Footer','a':[n for n,_ in V]}},ensure_ascii=False)[1:-1]+h[m.end():]
    # Loghi che scattano su iPhone (Fabio 25/12 16:28): niente mask-image sul nastro animato (iOS ridisegna ogni frame),
    # sfumature con pseudo-elementi sopra, immagini caricate subito, livello GPU dedicato.
    h=re.sub(r'(<div class="cn17r(?: cn17rv)?"><div>)(.*?)(</div></div>)',lambda m:m.group(1)+m.group(2).replace(' loading="lazy"',' decoding="sync"')+m.group(3),h,flags=re.S)
    return h.replace('</body>','<style>'+CSS+MQ+'</style></body>',1)
MQ=r'''
html body .cn17m{-webkit-mask-image:none!important;mask-image:none!important;position:relative;isolation:isolate}
html body .cn17m::before,html body .cn17m::after{content:"";position:absolute;top:0;bottom:0;width:8%;z-index:2;pointer-events:none}
html body .cn17m::before{left:0;background:linear-gradient(90deg,#000,rgba(0,0,0,0))}
html body .cn17m::after{right:0;background:linear-gradient(270deg,#000,rgba(0,0,0,0))}
'''

CSS=r'''
.slot[data-s=footer]{background:#000}
.fr{padding-bottom:32px;color:#EEF2EA;font-size:15px}
.fr a{color:#A7AAA5;text-decoration:none;transition:color .25s}.fr a:hover{color:#fff}
.fr p{margin:0;line-height:1.6;color:#A7AAA5}.fr .cm-br{margin:0}
.fr-g{display:grid;grid-template-columns:4fr 2fr 3fr 3fr;gap:32px;padding:56px 0;border-top:1px solid rgba(238,242,234,.12)}
.fr-pay{margin-top:18px!important;max-width:16em;font-size:16px;color:#EEF2EA!important;line-height:1.45!important}
.fr-bar{display:flex;justify-content:space-between;align-items:center;gap:20px;padding-top:22px;border-top:1px solid rgba(238,242,234,.12);font-size:13px;color:#8E918C}
.fr-bar a{font-size:13px}.fr-bl{display:flex;gap:28px;align-items:center}
.fr-mail{display:flex;justify-content:space-between;align-items:center;gap:24px;padding:48px 0;border-top:1px solid rgba(238,242,234,.12)}
.fr-mail b{display:block;font-size:clamp(28px,3.4vw,48px);font-weight:600;letter-spacing:-.03em;color:#EEF2EA;line-height:1.05}
.fr-mail .fz-lb{margin-bottom:14px}
.fr-mail i{flex:none;width:56px;height:56px;border-radius:50%;background:#8EFF01;color:#121314;display:grid;place-items:center;transition:transform .3s}.fr-mail:hover i{transform:rotate(45deg)}
.fr-g3{grid-template-columns:6fr 3fr 3fr}
.fr-2c{display:grid;grid-template-columns:7fr 5fr;gap:32px;padding:56px 0;border-top:1px solid rgba(238,242,234,.12)}
.fr-big{display:flex;flex-direction:column;gap:6px}.fr-big a{font-size:clamp(28px,3vw,42px);font-weight:600;letter-spacing:-.03em;color:#EEF2EA;line-height:1.15}.fr-big a:hover{color:#8EFF01}
.fr-info{display:flex;flex-direction:column;gap:36px}
.fr-bb{display:flex;align-items:center;gap:24px}
.fr-pn{background:#111214;border:1px solid rgba(238,242,234,.08);border-radius:28px;padding:8px 40px;margin-bottom:24px}.fr-pn .fr-g{border-top:0}
.fr5 .fr-bar{border-top:0;padding-top:0}
@media(max-width:860px){
.fr2 .fr-g,.fr5 .fr-g{display:flex!important;flex-direction:column;gap:0!important;padding:32px 0 12px!important}
.fr2 .fr-g>div,.fr5 .fr-g>div{display:grid;grid-template-columns:92px 1fr;gap:12px;align-items:baseline;padding:16px 0;border-top:1px solid rgba(238,242,234,.1);order:0!important}
.fr2 .fr-g>.fr-b,.fr5 .fr-g>.fr-b{display:block;border-top:0;padding:0 0 22px}
.fr2 .fr-pay,.fr5 .fr-pay{font-size:15px;margin-top:14px!important}
.fr2 .fz-lb,.fr5 .fz-lb{margin:0;font-size:10.5px}
.fr2 .fz-v,.fr5 .fz-v{display:flex;flex-wrap:wrap;gap:4px 18px}.fr2 .fz-v a,.fr5 .fz-v a{line-height:1.6}
.fr2 .fr-g p,.fr5 .fr-g p{font-size:14.5px;line-height:1.5}
.fr2 .fr-bar,.fr5 .fr-bar{flex-direction:row!important;flex-wrap:wrap;justify-content:space-between;gap:8px 16px;font-size:12px;padding-top:16px}
.fr2 .fr-bar>span:first-child,.fr5 .fr-bar>span:first-child{flex-basis:100%}
.fr2 .fr-bl,.fr5 .fr-bl{width:100%;justify-content:space-between}
.fr5 .fr-pn{padding:22px 20px 6px!important;margin-bottom:18px}.fr5 .fr-g{padding-top:0!important}.fr5 .fr-bar{padding-top:0}
.fr-g,.fr-g3{grid-template-columns:1fr 1fr;gap:32px 20px;padding:40px 0}.fr-g>.fr-b,.fr-g>.fr-ct{grid-column:1/-1}.fr-g>.fr-ct{order:3}
.fr-2c{grid-template-columns:1fr;gap:36px;padding:40px 0}
.fr-mail{padding:36px 0}.fr-mail b{font-size:26px}.fr-mail i{width:44px;height:44px}
.fr-bar,.fr-bb{flex-direction:column;align-items:flex-start;gap:12px}
.fr-pn{padding:4px 22px;border-radius:22px}
}
'''
