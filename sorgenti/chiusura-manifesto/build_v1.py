# Chiusura del sito (Fabio, 2026-12-18 18:45): dopo il Team la fascia del Manifesto, poi solo il footer che si svela da sotto.
# Niente più call to action «Prenota un assessment» (la CTA diventa «Parliamone»), niente logo gigante.
# 10 alternative nello slot "chiusura": alternativa N = fascia N + footer N (1 = fascia lime, le altre scure). Classi cm-*.
import re
PDF='manifesto/Dmood-Manifesto.pdf'
DL='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2v8m0 0L4.5 6.5M8 10l3.5-3.5M3 13h10" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
AR='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10m0 0L9 4m4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TIT=["Diventare AI First non è una scelta. Governare il cambiamento lo è.","La competitività dell’azienda è un interesse condiviso.","La produttività individuale non coincide con quella aziendale.",
"Il maggiore potenziale dell’AI risiede nello spazio tra i processi.","L’AI aziendale è un problema di conoscenza prima ancora che di tecnologia.","La conoscenza si costruisce attraverso uno scambio di valore.",
"L’adozione non si impone. Si progetta.","L’autonomia dell’AI non deve tradursi nella perdita di controllo delle persone.","L’intelligenza di un’azienda non può dipendere da un modello AI."]
LAB='Il Manifesto Dmood';H="La nostra visione di azienda AI First.";T="Nove principi su persone, conoscenza, tecnologia e processi aziendali."
def btn(cls=''):return f'<a class="btn mf-open {cls}" href="#manifesto">Leggi il manifesto</a>'
def dl(cls='cm-dl'):return f'<a class="{cls}" href="{PDF}" download="Dmood-Manifesto.pdf">{DL}Scarica PDF</a>'
def S(n,inner,extra=''):return f'<section class="cm cm{n} {extra}"><div class="w">{inner}</div></section>'
NAMES=["Fascia lime","Scura divisa","Scura centrata","Parola grande","Pannello","Principi che scorrono","Citazione","Anteprima dei principi","Riga unica","Copertina del documento"]
def bands():
    B=[]
    B.append(S(1,f'<div class="cm-sp"><div><p class="cm-lab">{LAB}</p><h2>{H}</h2></div><div><p class="cm-t">{T}</p><div class="cm-act">{btn("cm-bk")}{dl()}</div></div></div>','cm-lime'))
    B.append(S(2,f'<div class="cm-sp"><div><p class="cm-lab">{LAB}</p><h2>{H}</h2></div><div><p class="cm-t">{T}</p><div class="cm-act">{btn()}{dl()}</div></div></div>'))
    B.append(S(3,f'<div class="cm-c"><p class="cm-lab">{LAB}</p><h2>{H}</h2><p class="cm-t">{T}</p><div class="cm-act">{btn()}{dl()}</div></div>'))
    B.append(S(4,f'<p class="cm-big" aria-hidden="true">Manifesto</p><div class="cm-sp cm-sp2"><div><p class="cm-lab">{LAB}</p><h2>{H}</h2></div><div class="cm-act">{btn()}{dl()}</div></div>'))
    B.append(S(5,f'<div class="cm-pn"><div><p class="cm-lab">{LAB}</p><h2>{H}</h2><p class="cm-t">{T}</p></div><div class="cm-act">{btn()}{dl()}</div></div>'))
    tk=''.join(f'<span><b>{i+1:02d}</b>{t}</span>' for i,t in enumerate(TIT))
    B.append(S(6,f'<div class="cm-sp"><div><p class="cm-lab">{LAB}</p><h2>{H}</h2></div><div class="cm-act">{btn()}{dl()}</div></div></div><div class="cm-tk" aria-hidden="true"><div>{tk}{tk}</div></div><div class="w">'))
    B.append(S(7,f'<p class="cm-lab">{LAB} · 09</p><blockquote class="cm-q">“L’intelligenza costruita dall’azienda deve appartenere all’azienda.”</blockquote><div class="cm-sp cm-sp3"><p class="cm-t">{H} {T}</p><div class="cm-act">{btn()}{dl()}</div></div>'))
    pv=''.join(f'<li><b>{i+1:02d}</b><span>{t}</span></li>' for i,t in enumerate(TIT[:3]))
    B.append(S(8,f'<div class="cm-sp"><div><p class="cm-lab">{LAB}</p><h2>{H}</h2><div class="cm-act">{btn()}{dl()}</div></div><ol class="cm-pv">{pv}<li class="cm-more"><b>+6</b><span>altri principi nel manifesto</span></li></ol></div>'))
    B.append(S(9,f'<a class="cm-row mf-open" href="#manifesto"><span class="cm-lab">{LAB}</span><span class="cm-rt">{H}</span><span class="cm-go">{AR}</span></a><div class="cm-act cm-act9">{dl()}</div>'))
    B.append(S(10,f'<div class="cm-doc"><a class="cm-cv mf-open" href="#manifesto" aria-label="Apri il manifesto"><span class="cm-cv-e">AI Business Engineering</span><span class="cm-cv-t">Il Manifesto<br>Dmood</span><span class="cm-cv-s">La nostra visione di azienda AI First.</span><span class="cm-cv-m">Dmood S.r.l. · Dicembre 2026</span></a><div><p class="cm-lab">{LAB}</p><h2>{H}</h2><p class="cm-t">{T}</p><div class="cm-act">{btn()}{dl()}</div></div></div>'))
    return B
ADDR='The Social Hub, Via dello Scalo San Lorenzo 10, Roma';MAIL='info@developermood.com';PIVA='Dmood S.r.l. · P.IVA 17789571001'
NAV=[('Il modello','#'),('Piattaforma','#'),('Clienti','#'),('Manifesto','#manifesto')]
def links(cls='cm-fl'):return f'<nav class="{cls}">'+''.join(f'<a href="{h}"{" class=\"mf-open\"" if h=="#manifesto" else ""}>{t}</a>' for t,h in NAV)+'</nav>'
LEG='<span>Privacy</span><span>Cookie</span>'
def footers(logo):
    br=f'<span class="cm-br">{logo}</span>'
    F=[]
    F.append(f'<div class="cm-f1"><div class="cm-ft">{br}{links()}</div><div class="cm-fb"><span>{PIVA}</span><span>{MAIL}</span><span class="cm-leg">{LEG}</span></div></div>')
    F.append(f'<div class="cm-f2"><div class="cm-ft">{br}<div class="cm-cols"><div><b>Sede</b><span>The Social Hub<br>Via dello Scalo San Lorenzo 10, Roma</span></div><div><b>Contatti</b><a href="mailto:{MAIL}">{MAIL}</a></div><div><b>Esplora</b>{links("cm-fl cm-flv")}</div></div></div><div class="cm-fb"><span>{PIVA}</span><span class="cm-leg">{LEG}</span></div></div>')
    F.append(f'<div class="cm-f3"><div class="cm-fc">{br}{links()}<p>{ADDR} · <a href="mailto:{MAIL}">{MAIL}</a></p><p class="cm-sm">{PIVA} · Privacy · Cookie</p></div></div>')
    F.append(f'<div class="cm-f4"><div class="cm-ft">{br}<a class="cm-mail" href="mailto:{MAIL}">{MAIL}</a></div><div class="cm-fb"><span>{PIVA}</span>{links()}<span class="cm-leg">{LEG}</span></div></div>')
    F.append(f'<div class="cm-f5"><div class="cm-fb cm-one">{br}<span>{PIVA}</span><span>{ADDR}</span><span class="cm-leg">{LEG}</span></div></div>')
    F.append(f'<div class="cm-f2 cm-f6"><div class="cm-ft">{br}<div class="cm-cols"><div><b>Sede</b><span>The Social Hub<br>Via dello Scalo San Lorenzo 10, Roma</span></div><div><b>Contatti</b><a href="mailto:{MAIL}">{MAIL}</a></div><div><b>Esplora</b>{links("cm-fl cm-flv")}</div></div></div><div class="cm-fb"><span>{PIVA}</span><span class="cm-leg">{LEG}</span></div></div>')
    F.append(f'<div class="cm-f7"><div class="cm-ft"><div>{br}<p class="cm-sm">AI Business Engineering</p></div>{links()}</div><div class="cm-fb"><span>{PIVA}</span><span>{ADDR}</span><a href="mailto:{MAIL}">{MAIL}</a></div></div>')
    F.append(f'<div class="cm-f1 cm-f8"><div class="cm-ft">{br}{links()}</div><div class="cm-fb"><span>{PIVA}</span><span>{MAIL}</span><span class="cm-leg">{LEG}</span></div></div>')
    F.append(f'<div class="cm-f3 cm-f9"><div class="cm-fc">{br}{links()}<p class="cm-sm">{PIVA} · {MAIL} · Privacy · Cookie</p></div></div>')
    F.append(f'<div class="cm-f2 cm-f10"><div class="cm-ft">{br}<div class="cm-cols"><div><b>Sede</b><span>The Social Hub<br>Via dello Scalo San Lorenzo 10, Roma</span></div><div><b>Contatti</b><a href="mailto:{MAIL}">{MAIL}</a></div><div><b>Esplora</b>{links("cm-fl cm-flv")}</div></div></div><div class="cm-fb"><span>{PIVA}</span><span class="cm-leg">{LEG}</span></div></div>')
    return '<footer class="foot cmf">'+''.join(f'<div class="w cm-fv" data-f="{i+1}">{f}</div>' for i,f in enumerate(F))+'</footer>'
CSS=r'''
/* chiusura manifesto + footer (cm-) */
html body .cm{padding:clamp(80px,9vw,140px) 0!important;background:#141517!important;color:#EEF2EA;position:relative;overflow:hidden}
.cm h2{margin:0;font-size:clamp(36px,4.3vw,64px)!important;line-height:1.02;letter-spacing:-.04em;font-weight:600;color:inherit}
.cm .cm-lab{margin:0 0 20px;font-size:14px;font-weight:600;color:#8A8C88;letter-spacing:.01em}
.cm .cm-t{margin:0 0 28px;font-size:clamp(17px,1.3vw,19px);line-height:1.55;color:#A3A6A1;max-width:28em}
.cm-act{display:flex;align-items:center;gap:24px;flex-wrap:wrap}
.cm-dl{display:inline-flex;align-items:center;gap:8px;color:#A3A6A1;text-decoration:none;font-size:15px;font-weight:500;min-height:44px;transition:color .3s}.cm-dl:hover{color:#EEF2EA}.cm-dl svg{width:16px;height:16px}
.cm-sp{display:grid;grid-template-columns:7fr 5fr;gap:clamp(32px,5vw,96px);align-items:end}
/* 1 lime */
html body .cm.cm-lime{background:#000!important;color:#EEF2EA;box-shadow:inset 0 1px 0 rgba(238,242,234,.12)}
.cm-lime .cm-lab{color:rgba(238,242,234,.6)}.cm-lime .cm-t{color:rgba(238,242,234,.62)}.cm-lime .cm-dl{color:rgba(238,242,234,.7)}.cm-lime .cm-dl:hover{color:#EEF2EA}
html body .cm-lime .btn.cm-bk{background:#8EFF01!important;color:#0B0C0D!important}
/* 3 centrata */
.cm-c{text-align:center;max-width:820px;margin:0 auto}.cm-c .cm-t{margin:24px auto 32px}.cm-c .cm-act{justify-content:center}
/* 4 parola grande */
.cm-big{margin:0 0 clamp(32px,4vw,56px);font-size:clamp(80px,15vw,240px);line-height:.8;letter-spacing:-.06em;font-weight:600;color:transparent;-webkit-text-stroke:1.2px rgba(238,242,234,.22)}
.cm-sp2{align-items:end}
/* 5 pannello */
.cm-pn{display:grid;grid-template-columns:1fr auto;gap:40px;align-items:end;border:1px solid rgba(238,242,234,.12);border-radius:28px;padding:clamp(32px,4vw,64px)}.cm-pn .cm-t{margin:20px 0 0}
/* 6 ticker */
.cm-tk{margin-top:clamp(48px,6vw,88px);border-top:1px solid rgba(238,242,234,.1);border-bottom:1px solid rgba(238,242,234,.1);overflow:hidden;padding:22px 0}
.cm-tk>div{display:flex;width:max-content;animation:cmtk 70s linear infinite}.cm-tk:hover>div{animation-play-state:paused}
.cm-tk span{display:inline-flex;gap:14px;align-items:baseline;padding-right:72px;font-size:clamp(20px,1.8vw,26px);font-weight:500;letter-spacing:-.02em;color:#C9CCC6;white-space:nowrap}.cm-tk b{font-size:13px;color:#8EFF01;font-weight:600}
@keyframes cmtk{to{transform:translateX(-50%)}}
/* 7 citazione */
.cm-q{margin:0 0 clamp(40px,5vw,72px);font-size:clamp(34px,4.6vw,72px);line-height:1.02;letter-spacing:-.045em;font-weight:600;max-width:16em}
.cm-sp3{align-items:center;grid-template-columns:1fr auto;border-top:1px solid rgba(238,242,234,.12);padding-top:32px}.cm-sp3 .cm-t{margin:0}
/* 8 anteprima */
.cm8 .cm-act{margin-top:32px}.cm-sp:has(.cm-pv){align-items:start}
.cm-pv{list-style:none;margin:0;padding:0;border-top:1px solid rgba(238,242,234,.12)}
.cm-pv li{display:grid;grid-template-columns:48px 1fr;gap:12px;padding:20px 0;border-bottom:1px solid rgba(238,242,234,.12);font-size:clamp(17px,1.4vw,21px);font-weight:500;letter-spacing:-.01em;line-height:1.3}
.cm-pv b{font-size:13px;color:#8EFF01;font-weight:600;padding-top:4px}.cm-pv .cm-more{color:#8A8C88;border-bottom:0}.cm-pv .cm-more b{color:#8A8C88}
/* 9 riga unica */
.cm-row{display:grid;grid-template-columns:auto 1fr auto;gap:clamp(20px,3vw,48px);align-items:center;text-decoration:none;color:#EEF2EA;border-top:1px solid rgba(238,242,234,.14);border-bottom:1px solid rgba(238,242,234,.14);padding:clamp(28px,3vw,44px) 0}
.cm-row .cm-lab{margin:0}.cm-rt{font-size:clamp(28px,3.4vw,52px);font-weight:600;letter-spacing:-.04em;line-height:1.05;transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.cm-go{width:64px;height:64px;border-radius:50%;border:1px solid rgba(238,242,234,.2);display:grid;place-items:center;transition:background .4s,color .4s,transform .6s cubic-bezier(.2,.7,.2,1)}.cm-go svg{width:20px;height:20px}
.cm-row:hover .cm-go{background:#8EFF01;border-color:#8EFF01;color:#0B0C0D;transform:rotate(-45deg)}.cm-row:hover .cm-rt{transform:translateX(8px)}
.cm-act9{margin-top:16px;justify-content:flex-end}
/* 10 copertina */
.cm-doc{display:grid;grid-template-columns:4fr 7fr;gap:clamp(40px,6vw,112px);align-items:center}.cm-doc .cm-t{margin:20px 0 28px}
.cm-cv{aspect-ratio:210/297;background:#0B0C0D;border:1px solid rgba(238,242,234,.12);border-radius:6px;padding:clamp(20px,2vw,32px);display:flex;flex-direction:column;text-decoration:none;color:#EEF2EA;box-shadow:0 40px 90px -40px rgba(0,0,0,.8);transform:rotate(-3deg);transition:transform .7s cubic-bezier(.2,.7,.2,1)}
.cm-cv:hover{transform:rotate(0) translateY(-6px)}
.cm-cv-e{font-size:9px;letter-spacing:.1em;text-transform:uppercase;color:#8EFF01;font-weight:600}.cm-cv-t{margin-top:auto;font-size:clamp(30px,3vw,46px);line-height:.95;letter-spacing:-.05em;font-weight:600}
.cm-cv-s{margin-top:12px;font-size:13px;color:#A3A6A1}.cm-cv-m{margin-top:24px;font-size:10px;color:#6F726E}
/* footer */
html body footer.foot.cmf{background:#0B0C0D!important;padding:clamp(56px,6vw,88px) 0 40px!important;color:#A3A6A1;font-size:15px}
.cmf .cm-fv{display:none}html:not([data-cm]) .cmf .cm-fv[data-f="1"],html[data-cm="1"] .cmf .cm-fv[data-f="1"],html[data-cm="2"] .cmf .cm-fv[data-f="2"],html[data-cm="3"] .cmf .cm-fv[data-f="3"],html[data-cm="4"] .cmf .cm-fv[data-f="4"],html[data-cm="5"] .cmf .cm-fv[data-f="5"],html[data-cm="6"] .cmf .cm-fv[data-f="6"],html[data-cm="7"] .cmf .cm-fv[data-f="7"],html[data-cm="8"] .cmf .cm-fv[data-f="8"],html[data-cm="9"] .cmf .cm-fv[data-f="9"],html[data-cm="10"] .cmf .cm-fv[data-f="10"]{display:block}
.cmf a{color:inherit;text-decoration:none;transition:color .3s}.cmf a:hover{color:#EEF2EA}
.cm-br{display:inline-flex;color:#EEF2EA}.cm-br svg{width:110px;height:15px;display:block}
.cm-ft{display:flex;justify-content:space-between;align-items:flex-start;gap:40px;flex-wrap:wrap}
.cm-fl{display:flex;gap:28px;flex-wrap:wrap}.cm-flv{flex-direction:column;gap:6px}
.cm-fb{display:flex;gap:28px;flex-wrap:wrap;align-items:center;margin-top:clamp(40px,5vw,72px);padding-top:24px;border-top:1px solid rgba(238,242,234,.08);font-size:13px;color:#6F726E}
.cm-leg{margin-left:auto;display:flex;gap:20px}
.cm-cols{display:grid;grid-template-columns:repeat(3,minmax(140px,auto));gap:clamp(32px,5vw,88px)}.cm-cols b{display:block;color:#EEF2EA;font-weight:600;margin-bottom:10px;font-size:14px}.cm-cols span{line-height:1.6}
.cm-fc{display:flex;flex-direction:column;align-items:center;text-align:center;gap:28px}.cm-fc p{margin:0}.cm-sm{font-size:13px;color:#6F726E;margin:0}
.cm-mail{font-size:clamp(28px,3.4vw,52px);font-weight:600;letter-spacing:-.04em;color:#EEF2EA!important;line-height:1}
.cm-one{margin-top:0;border-top:0;padding-top:0}.cm-one .cm-br{margin-right:12px}
.cm-f7 .cm-sm{margin-top:10px}
.cm-f8 .cm-ft{align-items:center}.cm-f8 .cm-fb{border-top:0;margin-top:40px;padding-top:0}
.cm-f10 .cm-ft{flex-direction:column}.cm-f10 .cm-cols{width:100%;grid-template-columns:repeat(3,1fr);margin-top:20px}
html body .slot[data-s=chiusura] .cm h2{color:inherit}
@media(max-width:860px){
.cm-sp,.cm-doc,.cm-pn,.cm-sp3{grid-template-columns:1fr;align-items:start}.cm-doc .cm-cv{max-width:220px}
.cm-row{grid-template-columns:1fr auto}.cm-row .cm-lab{grid-column:1/-1}.cm-go{width:52px;height:52px}
.cm-cols,.cm-f10 .cm-cols{grid-template-columns:1fr}.cm-leg{margin-left:0}.cm-ft{flex-direction:column}.cm-fl{gap:18px}
html body .slot[data-s=chiusura] .cm h2{font-size:35px!important}
}
'''
JS=r'''(function(){function up(){var a=document.querySelector('.slot[data-s=chiusura] .alt.on');document.documentElement.dataset.cm=a?a.dataset.a:'1'}
var s=document.querySelector('.slot[data-s=chiusura]');if(!s)return;new MutationObserver(up).observe(s,{subtree:true,attributes:true,attributeFilter:['class']});up()})();
'''
def apply(html,meta_old):
    m=re.search(r'<footer class="foot">.*?</footer>',html,re.S);old=m.group(0)
    logo=re.search(r'<svg viewBox="0 0 260 35".*?</svg>',old,re.S).group(0)
    html=html.replace(old,footers(logo),1)
    a=html.index('<div class="slot" data-s="chiusura"');b=html.index('</main>',a)
    slot='<div class="slot" data-s="chiusura" data-n="Manifesto e footer">'+''.join(f'<div class="alt{" on" if i==0 else ""}" data-a="{i+1}">{h}</div>' for i,h in enumerate(bands()))+'</div>'
    html=html[:a]+slot+html[b:]
    assert html.count(meta_old)>=1
    html=html.replace(meta_old,'"chiusura": {"n": "Manifesto e footer", "a": '+__import__('json').dumps(NAMES,ensure_ascii=False)+'}')
    return html
