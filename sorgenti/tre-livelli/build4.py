# Giro 4 (Fabio, 2026-12-31 11:35): titolo online invariato, descrizione sua, quattro blocchi (titoli dal suo screenshot) con dettaglio in modale.
# I testi delle modali sono quelli scritti da Fabio il 31/12 10:47 per la slide di posizionamento del company profile. «Come operiamo» tolta (Fabio, 31/12 11:38).
# Modale: quella già usata in «Perché Dmood Intelligence?» (window.PQopen).
# Uso: python3 build4.py <index.html online> <cartella out nuova>. Per pubblicare: applica(h) sull'HTML finale.
import pathlib, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build import IC
S = pathlib.Path(__file__).resolve().parent.parent
D = 'Superiamo la frammentazione delle iniziative individuali, integrando l’intelligenza artificiale in un modello operativo condiviso, in cui i benefici delle singole applicazioni si estendono all’intera organizzazione.'
BL = [
 (IC[0], 'Portiamo l’adozione individuale a&nbsp;livello aziendale.', 'Le persone beneficiano di strumenti, integrazioni e funzionalità condivise, evitando di sviluppare soluzioni isolate.'),
 (IC[1], 'Connettiamo il lavoro dei diversi dipartimenti.', 'Facilitiamo lo scambio di informazioni e il coordinamento delle attività, riducendo i colli di bottiglia tra le funzioni aziendali.'),
 ('<path d="M4 4h6v16H6a2 2 0 0 1-2-2z"/><path d="M12 4h3a6 6 0 0 1 6 6v4a6 6 0 0 1-6 6h-3z"/>', 'Rendiamo la conoscenza aziendale riutilizzabile.', 'Organizziamo informazioni, competenze e procedure affinché possano essere utilizzate trasversalmente da persone e applicazioni.'),
 ('<path d="M12 2.5 4 5.5v6c0 4.8 3.4 8.6 8 10 4.6-1.4 8-5.2 8-10v-6z"/>', 'Diamo al management il controllo dell’adozione.', 'Centralizziamo la governance, monitorando modalità di utilizzo, costi, rischi e impatto sulle performance.'),
]
R = 'html:root:root body:not(#_) main '
CSS = f'''<style id="quattro-blocchi">
{R}section.t3 .t3-g.b4{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;border:0;border-radius:0;overflow:visible;background:none}}
{R}.b4-k{{appearance:none;font:inherit;color:#121314;text-align:left;cursor:pointer;display:grid;grid-template-columns:1fr auto;align-items:start;align-content:start;row-gap:28px;width:100%;background:#fff;border:1px solid rgba(18,19,20,.09);border-radius:24px;padding:clamp(28px,2.6vw,40px);transition:border-color .35s,transform .35s cubic-bezier(.2,.7,.2,1)}}
{R}.b4-k:hover{{border-color:rgba(18,19,20,.24)}}{R}.b4-k:active{{transform:scale(.99)}}
{R}.b4-k:focus-visible{{outline:2px solid #121314;outline-offset:3px}}
{R}.b4-k .ic{{margin:0}}
{R}.b4-k h3{{grid-column:1/-1;margin:0!important;max-width:13.4em;text-wrap:wrap}}
{R}.b4-k .pq-x{{display:none}}
.b4-p{{width:36px;height:36px;border-radius:50%;border:1px solid rgba(18,19,20,.16);position:relative;transition:border-color .35s}}
.b4-p::before,.b4-p::after{{content:"";position:absolute;left:50%;top:50%;width:12px;height:1.5px;margin:-.75px 0 0 -6px;background:#121314;border-radius:2px}}
.b4-p::after{{transform:rotate(90deg)}}.b4-k:hover .b4-p{{border-color:rgba(18,19,20,.45)}}
/* modale chiara, solo per questi blocchi (Fabio, 31/12 11:39); quella di «Perché Dmood Intelligence?» resta scura */
html:root:root body:not(#_) .pq-mo.b4-l .pq-pn{{background:#fff!important;color:#121314!important;border-color:rgba(18,19,20,.09)!important;box-shadow:0 30px 80px rgba(18,19,20,.22)!important}}
html:root:root body:not(#_) .pq-mo.b4-l .pq-bd{{background:rgba(18,19,20,.32)!important}}
html:root:root body:not(#_) .pq-mo.b4-l h3{{color:#121314!important}}
html:root:root body:not(#_) .pq-mo.b4-l .pq-c p{{color:#5E605D!important}}
html:root:root body:not(#_) .pq-mo.b4-l .ic{{background:#E6E7E2!important;color:#4A4C49!important;border-color:transparent!important;box-shadow:none!important}}
html:root:root body:not(#_) .pq-mo.b4-l .pq-cl{{color:#121314!important;border-color:rgba(18,19,20,.16)!important}}
html:root:root body:not(#_) .pq-mo.b4-l .pq-cl:hover{{background:rgba(18,19,20,.06)!important}}
@media(max-width:599px){{{R}section.t3 .t3-g.b4{{grid-template-columns:minmax(0,1fr);gap:16px}}{R}.b4-k{{row-gap:22px}}}}
</style><script id="quattro-blocchi-js">document.addEventListener('click',function(e){{if(!e.target.closest)return;var k=e.target.closest('.b4-k'),d=e.target.closest('.pq-k');if(k&&window.PQopen)window.PQopen(k);var m=document.querySelector('.pq-mo');if(m&&(k||d))m.classList.toggle('b4-l',!!k)}});</script>'''


def applica(h):
    a = h.index('<div class="t3-b"><div class="t3-h rv"><p class="lab">Cos’è il modello AI First?')
    b = h.index('<div class="t3-b">', a + 10)
    s = h[a:b]
    i = s.index('<p class="t3-d">') + len('<p class="t3-d">')
    j = s.index('</p>', i)
    g = s.index('<div class="t3-g', j)
    blocchi = ''.join(f'<button type="button" class="b4-k" aria-haspopup="dialog"><span class="ic"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{ic}</svg></span><span class="b4-p" aria-hidden="true"></span><h3>{t}</h3><p class="pq-x">{x}</p></button>' for ic, t, x in BL)
    n = s[:i] + D + s[j:g] + f'<div class="t3-g b4 rv">{blocchi}</div></div>'
    assert n.count('<div') - n.count('</div') == s.count('<div') - s.count('</div') == 0
    fine = h.index('</section>', b)
    coda = '</div>' * (h[b:fine].count('</div') - h[b:fine].count('<div'))  # chiude il contenitore della sezione
    h = h[:a] + n + coda + h[fine:]
    k = h.rindex('</body>')
    return h[:k] + CSS + h[k:]


if __name__ == '__main__':
    src, O = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    O.mkdir(parents=True, exist_ok=True)
    h = src.read_text()
    ante = lambda x: x.replace('</head>', '<style>#ck{display:none!important}</style></head>', 1)  # cookie nascosti solo in anteprima
    (O / 'sito-online.html').write_text(ante(h))
    (O / 'sito-blocchi.html').write_text(ante(applica(h)))
    shutil.copytree(src.parent / 'loghi', O / 'loghi', dirs_exist_ok=True)
    w = (S / 'switcher/index.html').read_text()
    for x, y in [
        ('<button type="button" data-v="sito.html">Senza descrizioni</button><button type="button" data-v="sito-descrizioni.html">Con descrizioni</button>',
         '<button type="button" data-v="sito-blocchi.html">Quattro blocchi</button><button type="button" data-v="sito-online.html">Online</button>'),
        ("K='nv-dmood'", "K='nv-giro4'"), ("||'sito.html'", "||'sito-blocchi.html'"), ('src="sito.html"', 'src="sito-blocchi.html"'),
        ("if(F.getAttribute('src')!=v)F.src=v;mark()", "F.onload=function(){setTimeout(function(){go('chisiamo')},500)};F.src=v;mark()"),
        ('<title>Dmood · anteprima</title>',
         '<title>Dmood · tre livelli di intervento</title><meta name="claude:search" content="Anteprima del sito Dmood: la sezione «Cos’è il modello AI First?» con quattro blocchi che aprono il dettaglio in una finestra. Dalla barra in basso si confronta con il sito online; a destra il selettore dei dispositivi.">'),
    ]:
        assert x in w, x
        w = w.replace(x, y)
    (O / 'index.html').write_text(w)
    print('ok')
