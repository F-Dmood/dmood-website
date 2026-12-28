# Home Dmood nello stile del sito attuale (nero/bianco, lime, Space Grotesk + Instrument Sans), senza card.
# Copy: testi.py (file di Fabio). Layout: hero 1 scura a sinistra, Il modello AI First v1 con numeri.
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,D)
from testi import *  # noqa
A=json.load(open(os.path.join(D,'assets.json')))
LP=A['LP'];PROV=A['prov']
IC={'mi':'<path d="M3 6h9a6 6 0 0 1 6 6 6 6 0 0 1-6 6H3z"/>',
'ma':'<rect x="3" y="3" width="8" height="8" rx="3"/><rect x="13" y="3" width="8" height="8" rx="4"/><rect x="3" y="13" width="8" height="8" rx="4"/><rect x="13" y="13" width="8" height="8" rx="3"/>',
'mod':'<rect x="3" y="4" width="7" height="16" rx="3"/><rect x="12" y="4" width="9" height="4.6" rx="2.3"/><rect x="12" y="9.7" width="9" height="4.6" rx="2.3"/><rect x="12" y="15.4" width="9" height="4.6" rx="2.3"/>',
'dat':'<path d="M4 4h6v16H6a2 2 0 0 1-2-2z"/><path d="M12 4h3a6 6 0 0 1 6 6v4a6 6 0 0 1-6 6h-3z"/>',
'gov':'<rect x="3" y="10" width="5" height="10" rx="2"/><rect x="10" y="6" width="5" height="14" rx="2"/><path d="M17 3h1a3 3 0 0 1 3 3v14h-4z"/>',
'fl':'<rect x="3" y="3.5" width="11" height="5" rx="2.5"/><rect x="7" y="9.5" width="11" height="5" rx="2.5"/><rect x="10" y="15.5" width="11" height="5" rx="2.5"/>',
'con':'<path d="M3 6h5a6 6 0 0 1 0 12H3z"/><path d="M21 6h-5a6 6 0 0 0 0 12h5z"/>',
'ag':'<circle cx="12" cy="7.5" r="4.5"/><path d="M4 21a8 8 0 0 1 16 0z"/>',
'sh':'<path d="M12 2.5l8.5 3.2v6.1c0 5.2-3.6 8.6-8.5 9.7-4.9-1.1-8.5-4.5-8.5-9.7V5.7z"/>'}
def ico(k): return f'<span class="ic"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{IC[k]}</svg></span>'
NUMS=[('+25%','di risultati di business per le aziende AI First entro il 2028.','Gartner, 2025'),
      ('60%',"del tempo di lavoro va nel coordinamento: è lo spazio in cui interviene l'AI.",'Asana, Anatomy of Work Index')]
NIN="Un'azienda AI First può ottenere grandi risultati."
LOGO=lambda c='': f'<svg class="logo {c}" viewBox="0 0 260 35" aria-label="Dmood" fill="currentColor">{LP}</svg>'
BTN=f'<a class="btn" href="#contatti">{CTA}<span aria-hidden="true">→</span></a>'

def hd(l,t,x,i=''):
    return f'<div class="g hd"><p class="lab c12 rv">{l}</p><h2 class="c7 rv">{t}</h2><p class="txt cx rv">{x}</p></div>'
def sec(bg,inner,id_='',c=''):
    return f'<section class="sec {bg} {c}" id="{id_}"><div class="w">{inner}</div></section>'

NAV=f'''<header class="nv" id="nv"><div class="w nvi"><a href="#top" class="nb">{LOGO()}</a>
<nav aria-label="Principale"><a href="#modello">Il modello</a><a href="#intelligence">Dmood Intelligence</a><a href="#adozione">Adozione</a><a href="#clienti">Clienti</a><a href="#contatti" class="nc">Contatti</a></nav></div></header>'''

HERO=f'''<section class="hero" id="top"><div class="glow"></div><div class="grain"></div>
<div class="w hi"><h1 class="rv"><span>{HERO_T1}</span> <span>{HERO_T2}</span></h1>
<div class="g hb"><p class="lead c6 rv">{HERO_TX}</p><div class="c-end rv">{BTN}</div></div></div></section>'''

def benefit(it):
    l,t,x,k=it
    return f'<div class="bf rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{x}</p></div>'
nums=''.join(f'<div class="c4 nm rv"><p class="num">{n}</p><p class="txt s">{t}</p><p class="src">Fonte: {f}</p></div>' for n,t,f in NUMS)
MOD=sec('wh',hd(M_LAB,M_TIT,M_TX)+
  f'<div class="blk"><p class="lab rv">{M_BLAB}</p><div class="two">{benefit(M_MI)}{benefit(M_MA)}</div></div>'+
  f'<div class="g nums"><div class="c4 rv"><p class="lab">I numeri</p><p class="nin">{NIN}</p></div>{nums}</div>','modello')

tools=''.join(f'''<div class="tool rv">{ico(k)}<h3>{n}</h3><p class="ds">{h}</p>
<button class="tg" aria-expanded="false" aria-label="Dettagli {n}"><span></span></button>
<div class="more"><div><p class="txt s">{x}</p></div></div></div>''' for n,h,x,k in I_IT)
INT=sec('bk',hd(I_LAB,I_TIT,I_TX)+f'<div class="four blk">{tools}</div>','intelligence')

prov=''.join(f'<span class="pv">{s}<b>{n}</b></span>' for n,s in PROV)
reasons=''.join(f'<div class="rs rv">{ico(k)}<h3>{t}</h3><p class="txt s">{x}</p></div>' for t,x,k in P_IT)
PER=sec('wh',hd(P_LAB,P_TIT,P_TX)+
  f'<div class="models rv"><p class="lab">I modelli</p><div class="pvs">{prov}</div><p class="lab ar">Dmood Intelligence <span aria-hidden="true">→</span> sistemi aziendali</p></div>'+
  f'<div class="three">{reasons}</div>','perche')

levels=''.join(f'<div class="g lvr rv"><h3 class="c3">{n}</h3><p class="lt c4">{h}</p><p class="txt s c5">{x}</p></div>' for n,h,x,k in A_IT)
ADO=sec('bk',hd(A_LAB,A_TIT,A_TX)+f'<div class="rows blk">{levels}</div><p class="note rv">{A_NOTE}</p>','adozione')

ops=''.join(f'<div class="op rv">{ico(k)}<div><h3>{t}</h3><p class="txt s">{x}</p></div></div>' for t,x,k in O_IT)
OPE=sec('wh',f'''<div class="g split"><div class="c5 stick"><p class="lab rv">{O_LAB}</p><h2 class="rv">{O_TIT}</h2><p class="txt rv">{O_TX}</p></div>
<div class="c6 off1 ops">{ops}</div></div>''','operativo')

cells=''.join('<div class="cl"><span>Logo cliente</span></div>' for _ in range(8))
CLI=sec('bk',hd(C_LAB,C_TIT,C_TX)+f'<div class="wall blk rv">{cells}</div><p class="note ph rv">Spazio per loghi autorizzati e case study, distinguendo progetti operativi e in corso.</p>','clienti')

CTA_S=f'''<section class="sec wh cta" id="contatti"><div class="w g"><div class="c8"><p class="lab rv">Il primo passo</p><h2 class="big rv">{F_TIT}</h2></div>
<div class="c-side rv"><p class="txt">{F_TX}</p>{BTN}</div></div></section>'''

FOOT=f'''<footer class="ft"><div class="glow g2"></div><div class="w"><div class="g fti">
<div class="c5"><a href="#top" class="fb">{LOGO()}<small>AI Business Engineering</small></a></div>
<div class="c3 off1"><p class="lab">Sede</p><p>The Social Hub<br>Via dello Scalo San Lorenzo 10<br>Roma</p></div>
<div class="c3"><p class="lab">Contatti</p><p><a href="mailto:info@developermood.com">info@developermood.com</a></p><p class="mt"><a href="#modello">Il modello</a><br><a href="#intelligence">Dmood Intelligence</a><br><a href="#adozione">Adozione</a></p></div></div>
<div class="legal"><span>Dmood S.r.l. · P.IVA 17789571001</span><span>Certificata ISO 9001 EA37</span></div></div></footer>'''

CSS=open(os.path.join(D,'style.css')).read()
JS=open(os.path.join(D,'script.js')).read()
html=f'''<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · Home nello stile attuale</title>
<meta name="claude:search" content="Homepage del sito Dmood ridisegnata nello stile del sito attuale: fondi neri e bianchi alternati, accento lime, tipografia grottesca, layout pulito a linee sottili senza card. Sezioni: hero, il modello AI First, Dmood Intelligence, perché Dmood Intelligence, adozione, modello operativo, clienti, contatti.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Space+Grotesk:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{NAV}<main>{HERO}{MOD}{INT}{PER}{ADO}{OPE}{CLI}{CTA_S}</main>{FOOT}<script>{{{JS}}}</script></body></html>'''
open(os.path.join(D,'index.html'),'w').write(html)
print('ok',len(html))
