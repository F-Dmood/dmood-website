# Prova «tre livelli di intervento» (Fabio, 2026-12-30): in «Cos'è il modello AI First?» le due card diventano tre.
# Uso: python3 build.py <index.html online> <cartella out>. Per pubblicare: applica(h) sull'HTML finale.
import pathlib,re,shutil,sys
S=pathlib.Path(__file__).resolve().parent.parent
IC=['<circle cx="12" cy="7.5" r="4.5"/><path d="M4 21a8 8 0 0 1 16 0z"/>',
'<circle cx="8.5" cy="8" r="4"/><path d="M1.5 20.5a7 7 0 0 1 14 0z"/><circle cx="17.3" cy="9" r="3"/><path d="M17.3 13.4a5.6 5.6 0 0 1 5.4 7.1h-5.1a9 9 0 0 0-3-6.4 5.6 5.6 0 0 1 2.7-.7z"/>',
'<circle cx="12" cy="5.5" r="3.5"/><circle cx="5.5" cy="18" r="3.5"/><circle cx="18.5" cy="18" r="3.5"/><path d="M11 8h2v3h4.5a2 2 0 0 1 2 2v3h-2v-3h-11v3h-2v-3a2 2 0 0 1 2-2H11z"/>']
TX=[('01 · Livello individuale','Amplifichiamo le capacità.','Strumenti a supporto delle attività quotidiane, delle analisi e delle decisioni.'),
('02 · Livello organizzativo','Facilitiamo la collaborazione.','Strumenti per lo scambio di informazioni e il coordinamento delle attività tra dipartimenti.'),
('03 · Livello tecnologico','Connettiamo i sistemi.','Strumenti per monitorare eventi, elaborare informazioni e automatizzare le interazioni tra applicazioni.')]
CSS='''<style id="tre-livelli">
html:root:root body:not(#_) main .slot .alt.on section .t3-g.tl3{grid-template-columns:repeat(3,minmax(0,1fr))!important}
html:root:root body:not(#_) main .t3-g.tl3>.amf-b{grid-row:span 4;padding-bottom:clamp(28px,2.6vw,40px)}
html:root:root body:not(#_) main .t3-g.tl3 .tl-n{margin:28px 0 0;font-size:12px;line-height:1.4;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#5E605D}
html:root:root body:not(#_) main .t3-g.tl3 .tl-n+h3{margin:12px 0 0!important}
html:root:root body:not(#_) main .t3-g.tl3 .kd{margin:12px 0 0}
html body .t3 .t3-g.tl3{grid-template-rows:repeat(4,auto)}
@media(max-width:860px){html:root:root body:not(#_) main .slot .alt.on section .t3-g.tl3{grid-template-columns:minmax(0,1fr)!important;grid-template-rows:none}}
@media(min-width:600px) and (max-width:860px){html:root:root body:not(#_) main .t3-g.tl3>.amf-b{display:grid;grid-template-columns:auto 1fr;grid-template-rows:auto auto auto;column-gap:28px;grid-row:auto}
html:root:root body:not(#_) main .t3-g.tl3 .ic{grid-row:1/4}html:root:root body:not(#_) main .t3-g.tl3 :is(.tl-n,h3,.kd){grid-column:2}html:root:root body:not(#_) main .t3-g.tl3 .tl-n{margin-top:0}}
</style>'''
def applica(h):
    a=h.index('<div class="t3-g t3-2 amf rv">');b=h.index('<div class="t3-b">',a)
    vecchio=h[a:b];assert vecchio.count('amf-b')==2 and vecchio.endswith('</div></div></div>')
    card=''.join(f'<div class="amf-b"><span class="ic"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{i}</svg></span><p class="tl-n">{n}</p><h3>{t}</h3><p class="kd">{d}</p></div>' for i,(n,t,d) in zip(IC,TX))
    h=h[:a]+'<div class="t3-g t3-2 amf tl3 rv">'+card+'</div></div>'+h[b:]
    k='interveniamo su due livelli complementari.';assert h.count(k)==1
    h=h.replace(k,k.replace('due','tre'))
    i=h.rindex('</body>');return h[:i]+CSS+h[i:]
if __name__=='__main__':
    src=pathlib.Path(sys.argv[1]);O=pathlib.Path(sys.argv[2]);O.mkdir(parents=True,exist_ok=True)
    h=src.read_text();
    # solo nell'anteprima: il riquadro dei cookie coprirebbe la sezione
    av=lambda x:x.replace('</head>','<style>#ck{display:none!important}</style></head>',1)
    (O/'sito-online.html').write_text(av(h));(O/'sito-tre-livelli.html').write_text(av(applica(h)))
    for d in ('loghi','manifesto'):shutil.copytree(src.parent/d,O/d,dirs_exist_ok=True)
    w=(S/'switcher/index.html').read_text()
    def r(x,y):
        global w;assert x in w,x;w=w.replace(x,y)
    r('<button type="button" data-v="sito.html">Senza descrizioni</button><button type="button" data-v="sito-descrizioni.html">Con descrizioni</button>','<button type="button" data-v="sito-tre-livelli.html">Tre livelli</button><button type="button" data-v="sito-online.html">Online</button>')
    r("K='nv-dmood'","K='nv-trelivelli'");r("||'sito.html'","||'sito-tre-livelli.html'");r('src="sito.html"','src="sito-tre-livelli.html"')
    r('<title>Dmood · anteprima</title>','<title>Dmood · tre livelli di intervento</title><meta name="claude:search" content="Anteprima del sito Dmood con la sezione «Cos’è il modello AI First?» su tre livelli: individuale, organizzativo, tecnologico. Dalla barra in basso si confronta con la versione online; a destra il selettore dei dispositivi.">')
    # apre direttamente sulla sezione modificata
    r("if(F.getAttribute('src')!=v)F.src=v;mark()","F.onload=function(){setTimeout(function(){go('chisiamo')},500)};F.src=v;mark()")
    (O/'index.html').write_text(w);print('ok')
