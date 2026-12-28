# Fascia del Manifesto, alternative 11-16 (Fabio, 2026-12-23: «layout identico, troppo uguale alla sezione prima»).
# Stessi testi del modulo chiusura-manifesto (CM): nessuna informazione nuova. Footer: variante 2 (minimale).
def build(CM):
    LAB,H,T,TIT,btn,dl,S=CM['LAB'],CM['H'],CM['T'],CM['TIT'],CM['btn'],CM['dl'],CM['S']
    A=[]
    A.append(('Chiara',S(11,f'<div class="cn11"><div><p class="cm-lab">{LAB}</p><h2>{H}</h2></div><div><p class="cm-t">{T}</p><div class="cm-act">{btn()}{dl()}</div></div></div>','cmx cmx-l')))
    li=''.join(f'<li><b>{i+1:02d}</b><span>{t}</span></li>' for i,t in enumerate(TIT))
    A.append(('Indice dei nove principi',S(12,f'<div class="cn12"><div><p class="cm-lab">{LAB}</p><h2>{H}</h2><div class="cm-act">{btn()}{dl()}</div></div><ol>{li}</ol></div>','cmx cmx-g')))
    A.append(('Nove grande',S(13,f'<div class="cn13"><p class="cn13-n" aria-hidden="true">9</p><div><p class="cm-lab">{LAB}</p><h2>{H}</h2><p class="cm-t">{T}</p><div class="cm-act">{btn()}{dl()}</div></div></div>','cmx cmx-g')))
    A.append(('Divisa chiaro e scuro',f'<section class="cm cm14 cmx"><div class="cn14"><div class="cn14-a"><p class="cm-lab">{LAB}</p><h2>{H}</h2></div><div class="cn14-b"><p class="cm-t">{T}</p><div class="cm-act">{btn()}{dl()}</div></div></div></section>'))
    gr=''.join(f'<div><b>{i+1:02d}</b><span>{t}</span></div>' for i,t in enumerate(TIT))
    A.append(('Griglia dei principi',S(15,f'<div class="cn15h"><div><p class="cm-lab">{LAB}</p><h2>{H}</h2></div><div class="cm-act">{btn()}{dl()}</div></div><div class="cn15">{gr}</div>','cmx cmx-g')))
    A.append(('Riga chiara',S(16,f'<a class="cn16 mf-open" href="#manifesto"><span class="cm-lab">{LAB}</span><h2 class="cn16-t">{H}</h2><span class="cn16-go" aria-hidden="true">↗</span></a>','cmx cmx-l')))
    # 17 (Fabio, 2026-12-23): Clienti + Manifesto in un'unica sezione, come la sezione contatti di developermood.com
    L=[('siae','SIAE'),('mic','Ministero della Cultura'),('eiis','EIIS'),('danjohn','Dan John'),('pe-learning','Pe-Learning'),('ales','ALES'),('comunico','Comunico'),('samnium','Samnium Innovation Hub')]
    pill=lambda k,a:f'<span class="cp"><img src="loghi/{k}.png" alt="{a}" loading="lazy"></span>'
    r1=''.join(pill(*x) for x in L[:5]);r2=''.join(pill(*x) for x in L[5:]+L[:2])
    # Testi identici alla sezione contatti di developermood.com (Fabio, 2026-12-23 10:11), con due pulsanti vicini
    A.append(('Come developermood.com',S(17,f'<div class="cn17h"><div><p class="cm-lab">Contattaci</p><h2><span class="cn17g">Il tuo progetto,</span><br>il nostro prossimo successo.</h2></div><p class="cm-t cn17s">Ogni grande collaborazione inizia con una conversazione. Raccontaci la tua sfida, scopriamo insieme come l&#39;AI può trasformare il tuo business.</p></div></div>'
      f'<div class="cn17m" aria-label="Clienti"><div class="cn17r"><div>{r1*4}</div></div><div class="cn17r cn17rv"><div>{r2*4}</div></div></div>'
      f'<div class="w"><div class="cn17c"><p class="cn17q">Non vediamo l’ora di ascoltare la tua sfida.<br>Prenota una call e iniziamo a progettare il futuro della tua azienda.</p><div class="cm-act cn17a"><a class="btn btn-p" href="#">Let&#39;s Talk</a><a class="btn mf-open btn-dk" href="#manifesto">Leggi il manifesto</a></div></div>','cmx cm17')))
    return A
CSS=r'''
html.dms body main section.cm.cmx.cm17,html body section.cm.cm17{background:#000!important}
.cn17h{display:flex;justify-content:space-between;align-items:end;gap:40px}.cn17h h2{font-size:clamp(36px,4vw,64px)!important}
.cn17m{margin:clamp(48px,5vw,80px) 0;display:grid;gap:18px;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.cn17r>div{display:flex;gap:18px;width:max-content;animation:cn17 48s linear infinite}
.cn17rv>div{animation-direction:reverse;animation-duration:56s}
@keyframes cn17{to{transform:translate3d(-50%,0,0)}}
.cn17m:hover .cn17r>div{animation-play-state:paused}
.cp{display:grid;place-items:center;height:84px;padding:0 40px;border-radius:999px;border:1px solid rgba(238,242,234,.16);flex:none}
.cp img{height:30px;width:auto;max-width:170px;object-fit:contain;filter:brightness(0) invert(1);opacity:.9}
.cn17g{color:#8E918C}.cn17s{max-width:46ch;margin:0;font-size:18px;line-height:1.55}.cn17h{align-items:center}.cn17h>div{flex:1 1 auto}.cn17h h2{max-width:none!important;white-space:nowrap}@media(max-width:860px){.cn17h{flex-direction:column;align-items:flex-start;gap:20px}.cn17h h2{white-space:normal}}
.cn17q{font-size:clamp(22px,2vw,30px);font-weight:500;line-height:1.35;letter-spacing:-.01em;color:#EEF2EA;margin:0;text-wrap:balance}
.cn17c{text-align:center;max-width:860px;margin:0 auto;display:flex;flex-direction:column;align-items:center}
.cn17c h2{font-size:clamp(32px,3.4vw,52px)!important;margin-top:4px;text-wrap:balance}.cn17c .cm-lab{justify-content:center}
.cn17c .cm-t{margin:16px 0 0}.cn17c .cm-act{justify-content:center;margin-top:32px}
html[data-cm="17"] .slot[data-s=clienti]{display:none!important}
@media(max-width:860px){.cp{height:64px;padding:0 26px}.cp img{height:22px}.cn17m{gap:12px}.cn17r>div{gap:12px}}
@media(prefers-reduced-motion:reduce){.cn17r>div{animation:none}}
html body section.cm.cmx{padding:var(--sec) 0!important;box-shadow:none!important}
html.dms body main section.cm.cmx.cmx-l,html body section.cm.cmx-l{background:#F5F5F3!important;color:#121314}
html.dms body main section.cm.cmx.cmx-g,html body section.cm.cmx-g{background:#16171A!important;color:#EEF2EA}
html body .cmx-l .cm-lab{color:#121314!important}html body .cmx-l .cm-lab::before{background:#121314!important}
html body .cmx-l .cm-t{color:#5E605D!important}html body .cmx-l .cm-dl{color:#121314!important}
html.dms body section.cmx-l .btn.mf-open:not(.z1):not(.z2),html body section.cmx-l .btn.mf-open{background:#121314!important;color:#F5F5F3!important}
html.dms body section.cmx-l .btn.mf-open:not(.z1):not(.z2)::after{background:#8EFF01!important;color:#121314!important}
.cmx h2{margin:0}.cmx .cm-act{display:flex;align-items:center;gap:20px;flex-wrap:wrap;margin-top:28px}
.cn11{display:grid;grid-template-columns:7fr 5fr;gap:40px;align-items:end}.cn11 h2{font-size:clamp(40px,4.6vw,72px)!important;line-height:1.02}
.cn12{display:grid;grid-template-columns:5fr 7fr;gap:clamp(32px,6vw,96px);align-items:start}
.cn12 ol{list-style:none;margin:0;padding:0;border-top:1px solid rgba(238,242,234,.14)}
.cn12 li{display:grid;grid-template-columns:48px 1fr;gap:12px;padding:16px 0;border-bottom:1px solid rgba(238,242,234,.1);font-size:17px;line-height:1.35}
.cn12 li b{font-weight:500;font-size:13px;color:#8EFF01;padding-top:3px}
.cn13{display:grid;grid-template-columns:auto 1fr;gap:clamp(32px,6vw,96px);align-items:center}
.cn13-n{margin:0;font-size:clamp(200px,26vw,380px);line-height:.78;font-weight:500;letter-spacing:-.06em;color:#EEF2EA}
.cn13 h2{font-size:clamp(32px,3.4vw,52px)!important}.cn13 .cm-t{margin:16px 0 0;max-width:36ch}
html.dms body main section.cm.cmx.cm14,html body section.cm.cm14{padding:0!important;background:#000!important}
.cn14{display:grid;grid-template-columns:1fr 1fr;min-height:420px}
.cn14>div{padding:var(--sec) clamp(24px,5vw,80px);display:flex;flex-direction:column;justify-content:center}
.cn14-a{background:#F5F5F3;color:#121314}.cn14-a .cm-lab{color:#121314!important}.cn14-a .cm-lab::before{background:#121314!important}
.cn14-a h2{font-size:clamp(36px,3.8vw,60px)!important;color:#121314}
.cn14-b{background:#000}.cn14-b .cm-t{max-width:34ch;margin:0}
.cn15h{display:flex;justify-content:space-between;align-items:end;gap:32px;flex-wrap:wrap;margin-bottom:clamp(32px,4vw,56px)}.cn15h .cm-act{margin:0}
.cn15{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:rgba(238,242,234,.12);border:1px solid rgba(238,242,234,.12);border-radius:20px;overflow:hidden}
.cn15>div{background:#16171A;padding:24px;display:grid;gap:14px;align-content:start;min-height:150px;font-size:17px;line-height:1.35}
.cn15 b{font-weight:500;font-size:13px;color:#8EFF01}
.cn16{display:grid;grid-template-columns:auto 1fr auto;gap:32px;align-items:center;color:inherit;text-decoration:none;padding:28px 0;border-top:1px solid rgba(18,19,20,.16);border-bottom:1px solid rgba(18,19,20,.16)}
.cn16-t{font-size:clamp(26px,2.6vw,40px);font-weight:640;letter-spacing:-.03em}
.cn16-go{width:56px;height:56px;border-radius:50%;background:#121314;color:#8EFF01;display:grid;place-items:center;font-size:20px;transition:transform .35s}
.cn16:hover .cn16-go{transform:rotate(45deg)}
@media(max-width:860px){.cn11,.cn12,.cn13,.cn14{grid-template-columns:1fr}.cn13{gap:8px}.cn13-n{font-size:180px}
 .cn14>div{padding:56px 22px}.cn15{grid-template-columns:1fr}.cn15>div{min-height:0}.cn16{grid-template-columns:1fr auto;gap:12px}.cn16 .cm-lab{grid-column:1/-1}}
'''
