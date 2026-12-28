# Chiusura: 5 alternative del footer finale (sede, contatti, link) sotto la chiusura 17 invariata (Fabio 24/12 15:22: «un po' vuota, strutturala meglio»).
# Copie della chiusura 17 (titolo + clienti invariati); cambia solo ciò che segue i loghi, footer compreso.
import re,json
ARR='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M7 17 17 7M9 7h8v8"/></svg>'
MAIL='info@developermood.com';SEDE='The Social Hub, Via dello Scalo San Lorenzo 10, Roma';LEG='Dmood S.r.l. · P.IVA 17789571001'
NAV='<a href="#">Il modello</a><a href="#">Piattaforma</a><a href="#">Clienti</a><a href="#manifesto" class="mf-open">Manifesto</a>'
def apply_ft(h):
    s=h.index('<div class="slot" data-s="chiusura"') if '<div class="slot" data-s="chiusura"' in h else h.index('data-s="chiusura"')
    a=h.index('<div class="alt on" data-a="17"',s)
    # fine dell'alt 17
    d=0
    for t in re.finditer(r'<div\b|</div>',h[a:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0: b=a+t.end();break
    src=h[a:b]
    i=src.index('<div class="w"><div class="cn17c">');j=src.index('</section>',i)
    btns='<div class="cm-act cn17a two"><a class="btn btn-p" href="#">Parliamone</a><a class="btn mf-open btn-dk" href="#manifesto">Leggi il manifesto</a></div>'
    fi=h.index('<footer class="foot');br=re.search(r'<span class="cm-br">.*?</span>(?=<nav|<div|<a)',h[fi:]).group(0)
    bar=f'<div class="fz-bar"><span>{LEG}</span><span class="fz-leg"><span>Privacy</span><span>Cookie</span></span></div>'
    cols=f'<div class="fz-cols"><div><b>Sede</b><span>{SEDE}</span></div><div><b>Contatti</b><a href="mailto:{MAIL}">{MAIL}</a></div><div><b>Esplora</b><nav>{NAV}</nav></div></div>'
    brand=f'<div class="fz-br">{br}<p>AI Business Engineering</p></div>'
    mailc=f'<a href="mailto:{MAIL}">{MAIL}</a>'
    leg2='<nav><a href="#">Privacy</a><a href="#">Cookie</a></nav>'
    V=[]
    V.append(('Footer a colonne',f'<div class="w fz fz18"><div class="fz-ft">{brand}{cols}</div>{bar}</div>'))
    V.append(('Footer con email grande',f'<div class="w fz fz19"><div class="fz-em"><span class="fz-k">Contatti</span><a class="fz-mail" href="mailto:{MAIL}">{MAIL}</a></div><div class="fz-ft">{brand}<div class="fz-cols"><div><b>Sede</b><span>{SEDE}</span></div><div><b>Esplora</b><nav>{NAV}</nav></div><div><b>Legale</b>{leg2}</div></div></div><div class="fz-bar"><span>{LEG}</span><span>© 2026 Dmood</span></div></div>'))
    V.append(('Footer in pannello',f'<div class="w fz fz20"><div class="fz-box"><div class="fz-ft">{brand}{cols}</div>{bar}</div></div>'))
    V.append(('Footer centrato',f'<div class="w fz fz21"><div class="fz-c">{br}<p class="fz-pay">AI Business Engineering</p><nav class="fz-nav">{NAV}</nav><p>{SEDE} · {mailc}</p></div>{bar}</div>'))
    V.append(('Footer con logo grande',f'<div class="w fz fz22"><div class="fz-ft fz-ftn"><div class="fz-cols fz-c4"><div><b>Sede</b><span>{SEDE}</span></div><div><b>Contatti</b>{mailc}</div><div><b>Esplora</b><nav>{NAV}</nav></div><div><b>Legale</b>{leg2}</div></div></div><div class="fz-giant">{br}</div>{bar}</div>'))
    out=''
    for n,(nm,bot) in enumerate(V,18):
        x=src.replace('<div class="alt on" data-a="17"',f'<div class="alt" data-a="{n}"',1)
        x=x.replace('</section>','</section><footer class="fzw">'+bot+'</footer>',1)
        out+=x
    h=h[:b]+out+h[b:]
    m=re.search(r'("chiusura": \{"n": "[^"]*", "a": \[)([^\]]*)\]',h);arr=json.loads('['+m.group(2)+']')
    arr=arr[:17]+[nm for nm,_ in V]
    h=h[:m.start(2)]+json.dumps(arr,ensure_ascii=False)[1:-1]+h[m.end(2):]
    sel=','.join(f'html:has(.slot[data-s=chiusura] .alt.on[data-a="{n}"]) footer.foot' for n in range(18,23))
    h=h.replace('</body>','<style>'+sel+'{display:none!important}'+CSS+'</style></body>',1)
    return h
CSS=r'''
.fzw{background:#000;position:relative;z-index:2}
.fz{padding-top:clamp(40px,4vw,64px);padding-bottom:28px;color:#EEF2EA}
.fz .fz-ft:first-child{margin-top:0}
.fz-em{padding:0 0 8px}
.fz-box{border:1px solid rgba(238,242,234,.14);border-radius:24px;background:#0B0C0D;padding:0 40px 24px}.fz-box .fz-ft{margin-top:0;border-top:0}
.fz-c{display:flex;flex-direction:column;align-items:center;text-align:center;gap:18px;padding:48px 0 56px;border-top:1px solid rgba(238,242,234,.12)}
.fz-c .cm-br{margin:0;transform:scale(1.4)}.fz-c .fz-pay{margin:6px 0 10px;font-size:13px;color:#8E918C;letter-spacing:.06em;text-transform:uppercase}.fz-c p{margin:0;font-size:15px;color:#A7AAA5}.fz-c p a{color:#A7AAA5}
.fz-c .fz-nav{justify-content:center}
.fz .fz-ftn{grid-template-columns:1fr;padding-bottom:8px}.fz .fz-c4{grid-template-columns:1.4fr 1fr .8fr .6fr}
.fz-giant{padding:24px 0 36px}.fz-giant .cm-br{display:block;margin:0;color:#EEF2EA}.fz-giant .cm-br svg{width:100%;height:auto;display:block}
@media(max-width:860px){.fz-box{padding:0 22px 20px}.fz .fz-c4{grid-template-columns:1fr 1fr}}

.fz .fz-k{display:flex;align-items:center;gap:10px;font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#8E918C;margin-bottom:18px}.fz .fz-k::before{content:"";width:8px;height:8px;background:#8EFF01}
.fz-ft{display:grid;grid-template-columns:1.2fr 2fr;gap:40px;padding:56px 0 48px;margin-top:clamp(56px,6vw,96px);border-top:1px solid rgba(238,242,234,.12)}
.fz-br p{margin:14px 0 0;font-size:13px;color:#8E918C;letter-spacing:.06em;text-transform:uppercase}
.fz-cols{display:grid;grid-template-columns:1.3fr 1fr .8fr;gap:32px}
.fz-cols b{display:block;font-size:14px;font-weight:600;margin-bottom:14px;color:#EEF2EA}
.fz-cols span,.fz-cols a,.fz-cols nav a{display:block;font-size:15px;line-height:1.6;color:#A7AAA5;text-decoration:none}
.fz-cols nav a{margin-bottom:4px}.fz a:hover{color:#fff}
.fz-ft2 .fz-cols{grid-template-columns:1.3fr 1fr}
.fz-ft3{grid-template-columns:1fr auto;align-items:center;padding:40px 0}
.fz-nav{display:flex;gap:28px;flex-wrap:wrap}.fz-nav a{font-size:15px;color:#A7AAA5;text-decoration:none}
.fz-bar{display:flex;justify-content:space-between;gap:20px;padding-top:22px;border-top:1px solid rgba(238,242,234,.12);font-size:13px;color:#8E918C}
.fz-leg{display:flex;gap:20px}
/* 18 */
.fz-cards{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.fz-cd{position:relative;display:flex;flex-direction:column;min-height:260px;padding:34px;border-radius:24px;border:1px solid rgba(238,242,234,.14);background:#0B0C0D;color:#EEF2EA;text-decoration:none;transition:transform .5s cubic-bezier(.16,1,.3,1),border-color .4s}
.fz-cd:hover{transform:translateY(-3px);border-color:rgba(238,242,234,.3)}
.fz-cd b{font-size:clamp(26px,2.4vw,36px);font-weight:640;letter-spacing:-.04em;margin-top:auto}
.fz-cd p{margin:10px 0 0;max-width:34ch;font-size:16px;line-height:1.5;color:#A7AAA5}
.fz-cd i{position:absolute;top:28px;right:28px;display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:#8EFF01;color:#000;transition:transform .4s}.fz-cd:hover i{transform:rotate(45deg)}
.fz-cd.fz-lm{background:#8EFF01;border-color:#8EFF01;color:#000}.fz-cd.fz-lm p{color:rgba(0,0,0,.66)}.fz-cd.fz-lm i{background:#000;color:#8EFF01}.fz-cd.fz-lm .fz-k{color:rgba(0,0,0,.6)}.fz-cd.fz-lm .fz-k::before{background:#000}
/* 19 */
.fz-row{display:flex;align-items:center;justify-content:space-between;gap:32px;padding:36px 40px;border-radius:24px;border:1px solid rgba(238,242,234,.14);background:#0B0C0D}
.fz-row b{display:block;max-width:24ch;font-size:clamp(22px,2vw,30px);font-weight:600;letter-spacing:-.03em;line-height:1.2}.fz-row .fz-k{margin-bottom:12px}
.fz .cn17a{margin:0!important;justify-content:flex-start!important;flex-wrap:wrap}
/* 20 */
.fz-ix{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid rgba(238,242,234,.2)}
.fz-ix a{position:relative;display:flex;flex-direction:column;gap:8px;padding:30px 60px 30px 0;color:#EEF2EA;text-decoration:none;border-bottom:1px solid rgba(238,242,234,.12)}
.fz-ix a+a{padding-left:28px;border-left:1px solid rgba(238,242,234,.12)}
.fz-ix span{font-size:13px;font-weight:600;color:#8EFF01}.fz-ix b{font-size:clamp(24px,2.2vw,32px);font-weight:640;letter-spacing:-.04em}.fz-ix p{margin:0;font-size:15px;color:#A7AAA5}
.fz-ix i{position:absolute;right:20px;top:30px;color:#8E918C;transition:color .3s,transform .4s}.fz-ix a:hover i{color:#8EFF01;transform:rotate(45deg)}
/* 21 */
.fz-big{display:flex;align-items:flex-end;justify-content:space-between;gap:40px;flex-wrap:wrap}
.fz-mail{display:block;font-size:clamp(30px,4.2vw,60px);font-weight:640;letter-spacing:-.05em;line-height:1.05;color:#EEF2EA;text-decoration:none}.fz-mail:hover{color:#8EFF01!important}
.fz-big p{margin:14px 0 0;font-size:15px;color:#A7AAA5}
/* 22 */
.fz-pan{display:grid;grid-template-columns:1.4fr 1fr;border-radius:24px;border:1px solid rgba(238,242,234,.14);background:#0B0C0D;overflow:hidden}
.fz-pl{padding:44px}.fz-pl b{display:block;font-size:clamp(26px,2.6vw,40px);font-weight:640;letter-spacing:-.045em;line-height:1.1;max-width:16ch}
.fz-pl p{margin:14px 0 28px;max-width:40ch;font-size:16px;line-height:1.5;color:#A7AAA5}
.fz-pr{display:flex;flex-direction:column;border-left:1px solid rgba(238,242,234,.12)}
.fz-pr>div{flex:1;padding:26px 32px;border-bottom:1px solid rgba(238,242,234,.12)}.fz-pr>div:last-child{border-bottom:0}
.fz-pr b{display:block;font-size:13px;font-weight:600;color:#8E918C;margin-bottom:8px}.fz-pr a,.fz-pr span{font-size:15px;color:#EEF2EA;text-decoration:none;line-height:1.5}
.fz-pr nav{display:flex;flex-wrap:wrap;gap:6px 18px}
@media(max-width:860px){
.fz-ft,.fz-ft3{grid-template-columns:1fr;gap:32px;padding:40px 0 32px}.fz-cols,.fz-ft2 .fz-cols{grid-template-columns:1fr 1fr}.fz-cols>div:first-child{grid-column:1/-1}
.fz-cards,.fz-ix,.fz-pan{grid-template-columns:1fr}.fz-cd{min-height:200px;padding:26px}
.fz-row{flex-direction:column;align-items:flex-start;padding:28px 24px}
.fz-ix a+a{padding-left:0;border-left:0}.fz-pl{padding:28px 24px}.fz-pr{border-left:0;border-top:1px solid rgba(238,242,234,.12)}.fz-pr>div{padding:20px 24px}
.fz-bar{flex-direction:column;gap:10px}
}
'''
