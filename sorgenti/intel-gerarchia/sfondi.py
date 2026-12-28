# Prova (Fabio 28/12 16:41): componenti di Dmood Intelligence con sfondo grigio scuro invece che nero. Parte dal sito attuale (sezione già approvata) e aggiunge una barra. Uso: python3 sfondi.py <cartella di uscita>
import re,sys,shutil,pathlib
QUI=pathlib.Path(__file__).parent;SRC=QUI.parent/'sito-pulito';OUT=pathlib.Path(sys.argv[1]);OUT.mkdir(parents=True,exist_ok=True)
b=(QUI/'approvata/build.py').read_text();h=(SRC/'index.html').read_text();assert 'class="hx"' in h
V=['Nero, come online','Grigio scuro, contenuto dello stesso colore','Grigio scuro, contenuto nero']
CSS='''html[data-hx="1"] body .hx.hx .hx-c,html[data-hx="2"] body .hx.hx .hx-c{background:#121314;border-color:rgba(238,239,235,.1)}
html[data-hx="2"] body main .slot[data-s=intelligence] section.ic4s.pal .hx.hx .hx-c .scr.mn{background:#000!important}
'''+b[b.index('#ck{display:none'):b.index("'''+(QUI/'barra.css')")]+(QUI/'barra.css').read_text()
JS=b[b.index("JS='''")+6:b.index("})();'''",b.index("JS='''"))+5]
JS=JS[:JS.index("(function(){var c=document.querySelectorAll('.slot[data-s=perche]")]+JS[JS.index("if(!location.hash)"):]
JS=JS.replace('dm-gerarchia5','dm-sfondi1')
BAR='<div class="hxb" role="group" aria-label="Alternative per lo sfondo"><p aria-live="polite"></p>'+''.join(f'<button type="button" data-v="{n}" title="{t}">{n or "Attuale"}</button>' for n,t in enumerate(V))+'</div>'
q='#mb,.mqs-tab,.mqs-menu,.mqs-m,[class^="mqs-"],#sb';assert q in h;h=h.replace(q,'#mb,#sb',1)
k=h.rindex('</body>');h=h[:k]+'<style>'+CSS+'</style>'+BAR+'<script>'+JS+'</script>'+h[k:]
h=re.sub(r'<title>.*?</title>','<title>Dmood · Gerarchia di Dmood Intelligence</title><meta name="claude:search" content="Prova del sito Dmood con lo sfondo dei componenti di Dmood Intelligence in nero o in grigio scuro, da confrontare dalla barra in basso.">',h,count=1,flags=re.S)
(OUT/'index.html').write_text(h)
for d in('loghi','manifesto'):shutil.copytree(SRC/d,OUT/d,dirs_exist_ok=True)
