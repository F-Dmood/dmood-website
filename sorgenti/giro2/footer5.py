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
    navi=f'<nav class="fz-in">{NAV}</nav>'
    legn='<nav class="fz-in"><a href="#">Privacy</a><a href="#">Cookie</a></nav>'
    def lab(t):return f'<span class="fz-lb">{t}</span>'
    V=[]
    # 18 griglia del sito: logo a sinistra, quattro colonne con etichetta
    V.append(('Griglia a quattro colonne',f'<div class="w fz fq fq1"><div class="fq-g"><div class="fq-b">{br}</div><div>{lab("Sede")}<p>The Social Hub<br>Via dello Scalo San Lorenzo 10, Roma</p></div><div>{lab("Contatti")}<p>{mailc}</p></div><div>{lab("Esplora")}<nav class="fz-v">{NAV}</nav></div><div>{lab("Legale")}<nav class="fz-v"><a href="#" class="ck-open">Gestisci cookie</a></nav></div></div><div class="fq-bar"><span>{LEG}</span><span>© 2026</span></div></div>'))
    # 19 righe a filetto: etichetta a sinistra, contenuto a destra
    V.append(('Righe con etichetta',f'<div class="w fz fq fq2"><div class="fq-r"><div>{lab("Sede")}</div><p>{SEDE}</p></div><div class="fq-r"><div>{lab("Contatti")}</div><p>{mailc}</p></div><div class="fq-r"><div>{lab("Esplora")}</div>{navi}</div><div class="fq-bar"><span class="fq-bl">{br}<span>{LEG}</span></span>{legn}</div></div>'))
    # 20 due livelli: logo e menu in riga, sotto tre colonne
    V.append(('Due livelli',f'<div class="w fz fq fq3"><div class="fq-top">{br}{navi}</div><div class="fq-3"><div>{lab("Sede")}<p>{SEDE}</p></div><div>{lab("Contatti")}<p>{mailc}</p></div><div>{lab("Società")}<p>{LEG}</p></div></div><div class="fq-bar"><span>© 2026 Dmood</span>{legn}</div></div>'))
    # 21 compatto: una riga sola più la riga legale
    V.append(('Compatto',f'<div class="w fz fq fq4"><div class="fq-top">{br}{navi}<span class="fq-m">{mailc}</span></div><div class="fq-bar"><span>{LEG} · {SEDE}</span>{legn}</div></div>'))
    # 22 colonne con logo in basso
    V.append(('Logo in basso',f'<div class="w fz fq fq5"><div class="fq-4"><div>{lab("Sede")}<p>The Social Hub<br>Via dello Scalo San Lorenzo 10, Roma</p></div><div>{lab("Contatti")}<p>{mailc}</p></div><div>{lab("Esplora")}<nav class="fz-v">{NAV}</nav></div><div>{lab("Legale")}<nav class="fz-v"><a href="#" class="ck-open">Gestisci cookie</a></nav></div></div><div class="fq-bar fq-end"><span class="fq-bl">{br}</span><span>{LEG} · © 2026</span></div></div>'))
    # SCELTA di Fabio (24/12 16:20): footer 2 «Griglia a quattro colonne», solo in basso; la chiusura 17 resta identica
    nm,bot=V[0]
    x=src.replace('</section>','</section><footer class="fzw">'+bot+'</footer>',1)
    h=h[:a]+x+h[b:]
    h=h.replace('</body>','<style>footer.foot{display:none!important}'+CSS+'</style></body>',1)
    return h
CSS=r'''
.fzw{background:#000;position:relative;z-index:2}
.fq{padding-top:0;padding-bottom:32px;color:#EEF2EA;font-size:15px}
.fq a{color:#A7AAA5;text-decoration:none;transition:color .25s}.fq a:hover{color:#fff}
.fq p{margin:0;line-height:1.6;color:#A7AAA5}
.fz-lb{display:flex;align-items:center;gap:9px;margin-bottom:16px;font-size:11.5px;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:#8E918C}.fz-lb::before{content:"";width:6px;height:6px;background:#8EFF01}
.fz-v a{display:block;line-height:1.9}
.fz-in{display:flex;flex-wrap:wrap;gap:8px 28px}
.fq .cm-br{margin:0}
.fq-g,.fq-3,.fq-4,.fq-top,.fq-r{border-top:1px solid rgba(238,242,234,.12)}
.fq-g{display:grid;grid-template-columns:3fr 3fr 3fr 2fr 2fr;gap:32px;padding:56px 0}
.fq-bar{display:flex;justify-content:space-between;align-items:center;gap:20px;padding-top:22px;border-top:1px solid rgba(238,242,234,.12);font-size:13px;color:#8E918C}
.fq-bar .fz-in a{font-size:13px}
.fq-bl{display:flex;align-items:center;gap:20px}
.fq-r{display:grid;grid-template-columns:3fr 9fr;gap:32px;padding:26px 0;align-items:baseline}.fq-r .fz-lb{margin:0}
.fq2 .fq-bar{margin-top:0;padding-top:30px}
.fq-top{display:flex;align-items:center;justify-content:space-between;gap:28px;padding:40px 0}
.fq-3{display:grid;grid-template-columns:repeat(3,1fr);gap:32px;padding:40px 0 48px}
.fq4 .fq-top{padding:36px 0}.fq-m a{color:#EEF2EA}
.fq-4{display:grid;grid-template-columns:repeat(4,1fr);gap:32px;padding:56px 0 64px}
.fq-end{padding-top:28px}.fq-end .cm-br{transform:scale(1.15);transform-origin:left center}
@media(max-width:860px){
.fq-g,.fq-4{grid-template-columns:1fr 1fr;gap:32px 20px;padding:40px 0}.fq-g>.fq-b{grid-column:1/-1}
.fq-r{grid-template-columns:1fr;gap:12px;padding:22px 0}
.fq-top{flex-direction:column;align-items:flex-start;padding:32px 0}
.fq-3{grid-template-columns:1fr;gap:24px;padding:28px 0 36px}
.fq-bar{flex-direction:column;align-items:flex-start;gap:12px}
}
'''
