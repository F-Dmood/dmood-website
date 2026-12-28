# 20 stili del sito Dmood: un solo index.html con barra in basso. Fabio, 2026-12-15.
import re,os
D=os.path.dirname(os.path.abspath(__file__))
r=lambda f:open(os.path.join(D,f),encoding='utf-8').read()
paths=re.findall(r'<path d="([^"]+)"',open('/mnt/project-files/brand/Logo_Dmood.svg').read())
logo='<svg viewBox="0 0 260 35" fill="currentColor" role="img" aria-label="Dmood">'+''.join(f'<path d="{p}"/>' for p in paths)+'</svg>'
L=[('siae','SIAE'),('mic','MiC'),('eiis','EIIS'),('danjohn','Dan John'),('pe-learning','Pe-Learning'),('ales','ALES'),('comunico','Comunico'),('samnium','Samnium Innovation Hub')]
logos=''.join(f'<img src="loghi/{f}.png" alt="{a}">' for f,a in L)
body=r('base.html').replace('{LOGO}',logo).replace('{LOGOS}',logos)
html=f'''<!DOCTYPE html>
<html lang="it" data-s="1"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · 20 stili</title>
<meta name="claude:search" content="Il sito Dmood AI First in venti stili visivi diversi, dallo stile Apple a Linear, Stripe, Vercel, svizzero, bento, glassmorphism, neo-brutalismo, terminale, Palantir, IBM Carbon e altri. Stessi testi e stessa struttura, layout, font sans e animazioni diversi. Si passa da una versione all'altra con la barra minimale in basso o con le frecce della tastiera.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<style>{r('core.css')}
{r('styles.css')}</style></head><body>
{body}
<script>{r('app.js')}</script>
</body></html>'''
open(os.path.join(D,'index.html'),'w',encoding='utf-8').write(html)
print(len(html))
