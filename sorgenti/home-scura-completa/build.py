# Home completa, palette scura grafite+lime alternata a sezioni chiare.
# Copy: home-dieci/testi.py (copy definitivo di Fabio). Layout: quelli votati.
# hero 1 · Il modello v1 (box + numeri) · Intelligence 1 Tessere (piaciuta, con card strumenti nome grande + dettaglio dal +)
# · Perché: fasce modelli→Intelligence→sistemi (versioni 4 e 8) · Adozione: card impilate (versione 3 e percorso-v1)
# · Modello operativo: pannello (4 e 8) · Clienti: nastro di loghi (4 e 8) · Chiusura scura con aloni (5).
import os,sys,re
OUT=os.path.dirname(os.path.abspath(__file__))
LIB=os.path.join(OUT,'..','home-scura-intelligence','build.py')
g={'__file__':LIB,'__name__':'lib'}
exec(open(LIB).read(),g)
G=g['g'];css=g['css']
EXTRA=r'''
.paper .panel{background:#FFFFFF!important;color:#121314;box-shadow:0 0 0 1px rgba(18,19,20,.07)}
.paper .bd1{border-color:rgba(18,19,20,.2)}.paper .bd2{background:#121314!important;color:#F1F1EF}.paper .bd2 svg{color:#F1F1EF}.paper .bd3{border-color:rgba(18,19,20,.14);color:#5E605D}
.paper .pv3 span{color:#5E605D}
.anote{background:rgba(241,241,239,.08);color:var(--ink)}
.night .mq span,.mqi span{color:var(--mute)}
.cls2{background:#0B0C0D!important}
.stk{min-height:min(40vh,320px)}.stk h3{font-size:var(--t-3)!important}.stk .txt{font-size:clamp(17px,1.3vw,20px)}
'''
css+=EXTRA
G['hdC']=G['hdA']  # intestazioni sempre allineate a sinistra, come nelle altre sezioni
parts=[G['H_aurora'](),G['M_box']('paper'),G['tools'](G['I_tiles']('night')),G['P_band']('paper'),G['A_stack']('night'),G['O_panel']('paper'),G['C_marquee']('night'),G['F_night']('night')]
JS=r"""{
const motion=!matchMedia('(prefers-reduced-motion: reduce)').matches;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
document.querySelectorAll('.rv').forEach(r=>{const sib=[...r.parentElement.children].filter(x=>x.classList.contains('rv'));r.style.setProperty('--i',Math.min(sib.indexOf(r),4));motion?io.observe(r):r.classList.add('in')});
document.addEventListener('click',e=>{const b=e.target.closest('.more');if(!b)return;const o=b.parentElement.classList.toggle('open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Chiudi il dettaglio':'Apri il dettaglio')});
}"""
html=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · Home completa</title>
<meta name="claude:search" content="Homepage completa di Dmood in grafite e lime, con sezioni scure e chiare alternate: hero, il modello AI First, Dmood Intelligence, perché Dmood Intelligence, adozione, modello operativo, clienti e primo passo. Si legge scorrendo come il sito finale.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<main>{''.join(parts)}</main>
{G['FOOT']}
<script>{JS}</script></body></html>'''
open(os.path.join(OUT,'index.html'),'w').write(html)
print(len(html))
