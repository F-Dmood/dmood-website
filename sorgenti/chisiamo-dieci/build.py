# Chi siamo, 10 alternative (Fabio, 2026-12-23 16:21: «più integrata con esperienza e design system»).
# Testo di developermood.com, diviso solo nelle sue tre frasi; competenze e qualità sono parole del testo stesso.
S1='Siamo una Software House specializzata in [AI Business Engineering].'
S2='Miglioriamo i processi aziendali, integrando intelligenza artificiale solo dove serve.'
S3='Uniamo competenze di ingegneria del software, design dei processi e governance dell’AI per costruire soluzioni durature, misurabili, integrate.'
ALL=S1+' '+S2+' '+S3
COMP=['Ingegneria del software','Design dei processi','Governance dell’AI']
QUAL=['Durature','Misurabili','Integrate']
def W(t):
    o=[];hl=False
    for w in t.split(' '):
        if w.startswith('['):hl=True;w=w[1:]
        e=']' in w;w=w.replace(']','')
        o.append(f'<span class="chw{" chw-l" if hl else ""}{" chw-l1" if (hl and not e) else ""}">{w}</span> ')
        if e:hl=False
    return ''.join(o).strip()
P=lambda t:t.replace('[','').replace(']','')
LAB='<p class="cs-lab"><i></i>Chi siamo</p>'
def sec(cls,inner):return f'<section class="chs {cls}"><div class="w">{inner}</div></section>'
A=[]
A.append(('Testo che si accende, chiaro',sec('cs-lt',f'<p class="chx cs-big">{W(ALL)}</p>')))
A.append(('Etichetta e testo, scuro',sec('cs-dk',f'<div class="cs-g48 cs-rule">{LAB}<p class="chx cs-big">{W(ALL)}</p></div>')))
A.append(('Tre frasi numerate',sec('cs-lt',f'{LAB}<p class="cs-h">{P(S1)}</p><div class="cs-3">'+''.join(f'<div><b>0{i+1}</b><p>{t}</p></div>' for i,t in enumerate([S2,S3]))+'</div>')))
A.append(('Pannello grafite',sec('cs-dk',f'<div class="cs-pn">{LAB}<p class="chx cs-big">{W(ALL)}</p></div>')))
A.append(('Centrato',sec('cs-lt cs-ctr',f'{LAB}<p class="chx cs-big">{W(ALL)}</p>')))
A.append(('Parola chiave grande',sec('cs-dk',f'{LAB}<p class="cs-kw">AI Business<br><span>Engineering</span></p><div class="cs-g48 cs-rule2"><p class="cs-t">{P(S1)}</p><p class="cs-t">{S2} {S3}</p></div>')))
A.append(('Testo e competenze in pillole',sec('cs-lt',f'<p class="chx cs-big">{W(ALL)}</p><div class="cs-pills">'+''.join(f'<span>{c}</span>' for c in COMP)+'</div>')))
A.append(('Frase grande e paragrafo',sec('cs-dk',f'<div class="cs-g66">{LAB}<div><p class="chx cs-big">{W(S1)}</p><p class="cs-t cs-t2">{S2} {S3}</p></div></div>')))
A.append(('Testo e tabella delle competenze',sec('cs-lt',f'<div class="cs-g66"><p class="chx cs-mid">{W(ALL)}</p><div><ol class="cs-tb">'+''.join(f'<li><b>0{i+1}</b>{c}</li>' for i,c in enumerate(COMP))+'</ol><ol class="cs-tb cs-tq">'+''.join(f'<li>{q}</li>' for q in QUAL)+'</ol></div></div>')))
tk=''.join(f'<span>{c}</span><i></i>' for c in COMP+QUAL)
A.append(('Nastro delle competenze',f'<section class="chs cs-dk cs-nt"><div class="cs-mq" aria-hidden="true"><div>{tk*3}</div></div><div class="w"><p class="chx cs-big">{W(ALL)}</p></div></section>'))
CSS=r'''
html body section.chs{padding:calc(var(--sec) * 1.15) 0!important;position:relative;overflow:hidden}
html body section.chs.cs-lt{background:#fff!important;color:#121314}
html body section.chs.cs-dk{background:#000!important;color:#EEF2EA}
.cs-lab{display:flex;align-items:center;margin:0 0 24px;font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase}
.cs-lab i{width:8px;height:8px;margin-right:10px;background:#8EFF01}.cs-lt .cs-lab{color:#121314}.cs-lt .cs-lab i{background:#121314}
.cs-big{margin:0;max-width:24em;font-size:clamp(28px,3.2vw,48px);line-height:1.18;font-weight:500;letter-spacing:-.03em}
.cs-mid{margin:0;font-size:clamp(24px,2.3vw,34px);line-height:1.25;font-weight:500;letter-spacing:-.025em}
.chw{transition:color .35s ease,background-color .35s ease}
.cs-lt .chw{color:rgba(18,19,20,.14)}.cs-lt .chw.on{color:#121314}.cs-lt .chw-l.on{background:rgba(142,255,1,.28)}
.cs-dk .chw{color:rgba(238,242,234,.18)}.cs-dk .chw.on{color:#EEF2EA}.cs-dk .chw-l.on{color:#8EFF01}
.cs-g48{display:grid;grid-template-columns:4fr 8fr;gap:40px;align-items:start}.cs-g48 .cs-lab{margin-top:12px}
.cs-g66{display:grid;grid-template-columns:5fr 7fr;gap:clamp(32px,5vw,80px);align-items:start}.cs-g66 .cs-lab{margin-top:12px}
.cs-rule{border-top:1px solid rgba(238,242,234,.2);padding-top:48px}
.cs-h{margin:0 0 clamp(40px,5vw,72px);font-size:clamp(32px,3.6vw,56px);line-height:1.1;font-weight:640;letter-spacing:-.035em;max-width:18em}
.cs-3{display:grid;grid-template-columns:repeat(2,1fr);gap:0;border-top:1px solid rgba(18,19,20,.16)}
.cs-3>div{padding:28px 32px 0 0;display:grid;gap:12px}.cs-3>div+div{padding-left:32px;border-left:1px solid rgba(18,19,20,.16)}
.cs-3 b{font-size:13px;font-weight:500;color:#5E605D}.cs-3 p{margin:0;font-size:clamp(19px,1.5vw,23px);line-height:1.4;color:#121314}
.cs-pn{background:#16171A;border-radius:28px;padding:clamp(32px,5vw,80px);box-shadow:inset 0 0 0 1px rgba(238,242,234,.1)}
.cs-ctr .w{display:flex;flex-direction:column;align-items:center;text-align:center}.cs-ctr .cs-big{max-width:22em}
.cs-kw{margin:0 0 clamp(40px,5vw,72px);font-size:clamp(64px,9.5vw,152px);line-height:.92;font-weight:640;letter-spacing:-.05em;color:#EEF2EA}
.cs-kw span{color:#8EFF01}
.cs-rule2{border-top:1px solid rgba(238,242,234,.2);padding-top:32px;grid-template-columns:1fr 1fr}
.cs-t{margin:0;font-size:clamp(18px,1.4vw,21px);line-height:1.5;color:rgba(238,242,234,.72)}.cs-rule2 .cs-t:first-child{color:#EEF2EA}
.cs-t2{margin-top:28px;max-width:40em}
.cs-pills{display:flex;flex-wrap:wrap;gap:12px;margin-top:clamp(36px,4vw,56px)}
.cs-pills span{display:inline-flex;align-items:center;height:52px;padding:0 24px;border-radius:999px;border:1px solid rgba(18,19,20,.22);font-size:16px;font-weight:500}
.cs-tb{list-style:none;margin:0;padding:0;border-top:1px solid rgba(18,19,20,.2)}
.cs-tb li{display:flex;gap:16px;align-items:baseline;padding:18px 0;border-bottom:1px solid rgba(18,19,20,.12);font-size:20px;font-weight:500;letter-spacing:-.01em}
.cs-tb b{font-size:13px;font-weight:500;color:#5E605D;width:24px}
.cs-tq{display:flex;border-top:0;margin-top:20px;gap:10px}.cs-tq li{border:1px solid rgba(18,19,20,.2);border-radius:999px;padding:8px 16px;font-size:14px;color:#5E605D}
.cs-nt{padding-top:calc(var(--sec) * .8)!important}
.cs-mq{overflow:hidden;margin-bottom:clamp(48px,5vw,80px);border-top:1px solid rgba(238,242,234,.16);border-bottom:1px solid rgba(238,242,234,.16);padding:22px 0}
.cs-mq>div{display:flex;align-items:center;gap:28px;width:max-content;animation:csmq 60s linear infinite;font-size:clamp(22px,2vw,30px);font-weight:500;letter-spacing:-.02em;color:rgba(238,242,234,.55);white-space:nowrap}
.cs-mq i{width:8px;height:8px;background:#8EFF01;flex:none}
@keyframes csmq{to{transform:translate3d(-33.333%,0,0)}}
@media(max-width:860px){.cs-g48,.cs-g66,.cs-rule2,.cs-3{grid-template-columns:1fr;gap:20px}.cs-3>div+div{padding-left:0;border-left:0;border-top:1px solid rgba(18,19,20,.16);padding-top:20px}
 .cs-big{font-size:27px;line-height:1.25}.cs-kw{font-size:56px}.cs-pills span{height:44px;font-size:14px;padding:0 18px}.cs-pn{border-radius:22px;padding:28px}.cs-tq{flex-wrap:wrap}}
@media(prefers-reduced-motion:reduce){.cs-lt .chw{color:#121314}.cs-dk .chw{color:#EEF2EA}.cs-mq>div{animation:none}}
'''
JS=r'''(function(){var last=null;function f(){var a=document.querySelector('.slot[data-s=chisiamo] .alt.on');if(!a)return;[].forEach.call(a.querySelectorAll('.chx'),function(s){var w=s.querySelectorAll('.chw'),n=w.length,r=s.getBoundingClientRect(),h=innerHeight,p=(h*.85-r.top)/(r.height*.9+h*.25);p=Math.max(0,Math.min(1,p));var k=Math.round(p*n);for(var i=0;i<n;i++)w[i].classList.toggle('on',i<k)})}
addEventListener('scroll',f,{passive:true});addEventListener('resize',f);var sl=document.querySelector('.slot[data-s=chisiamo]');if(sl)new MutationObserver(f).observe(sl,{subtree:true,attributes:true,attributeFilter:['class']});f()})();'''
def slot():return '<div class="slot" data-s="chisiamo" data-n="Chi siamo">'+''.join(f'<div class="alt{" on" if k==0 else ""}" data-a="{k+1}">{h}</div>' for k,(_,h) in enumerate(A))+'</div>'
NAMES=[n for n,_ in A]
