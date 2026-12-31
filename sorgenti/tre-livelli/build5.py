# Giro 5 (Fabio, 2026-12-31 11:42): testi lunghi nelle modali (suoi, parola per parola) e una piccola animazione per blocco (scene.py).
# Card invariate (titoli brevi); la modale mostra il titolo esteso. Uso: python3 build5.py <index.html online> <cartella out>. Per pubblicare: applica(h).
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build4 as g
from scene import SCENE, CSS as KF
TESTI = [
 ('Rendiamo l’adozione individuale parte di un sistema aziendale.', 'Le persone utilizzano strumenti integrati con i dati, i sistemi e le regole dell’organizzazione. Le funzionalità sviluppate per una specifica esigenza possono essere condivise e riutilizzate, estendendo i benefici dell’adozione individuale ed evitando la duplicazione degli investimenti.'),
 ('Connettiamo il lavoro dei diversi dipartimenti.', 'Estendiamo l’utilizzo dell’intelligenza artificiale alle attività che coinvolgono più funzioni aziendali. Facilitiamo lo scambio di informazioni, la gestione delle richieste e il coordinamento dei processi, riducendo i colli di bottiglia che limitano l’efficienza complessiva dell’organizzazione.'),
 ('Rendiamo la conoscenza aziendale accessibile e riutilizzabile.', 'Organizziamo informazioni, procedure e competenze affinché possano essere utilizzate da persone e applicazioni, nel rispetto delle autorizzazioni definite. La conoscenza non rimane circoscritta ai singoli utenti o dipartimenti, ma diventa un patrimonio condiviso che migliora la qualità e l’affidabilità dei risultati.'),
 ('Diamo al management visibilità e controllo sull’adozione.', 'Centralizziamo la governance dell’intelligenza artificiale, rendendo visibili le modalità di utilizzo, i costi e le applicazioni nei diversi ambiti aziendali. Il management può individuare nuove opportunità di integrazione, definire le priorità e valutare l’impatto dell’adozione sulle performance dell’organizzazione.'),
]
M = 'html.b4-l:root:root body:not(#_) .pq-mo '
CSS = f'''<style id="blocchi-modale">
{M}.pq-pn{{background:#fff!important;color:#121314!important;border-color:rgba(18,19,20,.09)!important;box-shadow:0 30px 80px rgba(18,19,20,.22)!important;padding:0!important;width:min(600px,100%);overflow:hidden}}
{M}.pq-bd{{background:rgba(18,19,20,.32)!important}}
{M}.pq-c{{max-height:calc(100vh - 40px);max-height:calc(100dvh - 40px);overflow-y:auto;overscroll-behavior:contain;padding-bottom:clamp(28px,3vw,40px)}}
{M}.b4-sc{{background:#F1F1EE;margin:0;padding:clamp(12px,2vw,20px)}}{M}.b4-sc svg{{display:block;width:100%;height:auto}}
{M}.pq-c h3{{color:#121314!important;margin:clamp(24px,2.6vw,32px) clamp(24px,3vw,40px) 0!important;max-width:none!important;text-wrap:balance}}
{M}.pq-c p{{color:#5E605D!important;margin:14px clamp(24px,3vw,40px) 0!important}}
{M}.pq-cl{{color:#121314!important;background:#fff!important;border-color:rgba(18,19,20,.12)!important;z-index:2}}
{M}.pq-cl:hover{{background:#F4F4F2!important}}
@media(max-width:599px){{{M}.b4-sc{{padding:44px 14px 8px}}{M}.pq-c h3{{text-wrap:wrap}}{M}.pq-c{{max-height:calc((100vh - 24px)/1.16);max-height:calc((100dvh - 24px)/1.16)}}}}
/* su telefono il sito ha zoom 1.15, le altezze in vh vanno divise */
@media(max-height:560px){{{M}.b4-sc svg{{height:96px}}}}
{KF}</style>'''


def applica(h):
    h = g.applica(h)
    # la modale chiara di build4 è sostituita da questa
    h, n = re.subn(r"/\* modale chiara.*?(?=@media\(max-width:599px\))", '', h, flags=re.S)
    assert n == 1
    a = h.index('<script id="quattro-blocchi-js">')
    b = h.index('</script>', a) + 9
    dati = json.dumps([[s, t, x] for s, (t, x) in zip(SCENE, TESTI)], ensure_ascii=False).replace('</', '<\\/')
    js = '''<script id="quattro-blocchi-js">(function(){var B=%s,H=document.documentElement;
document.addEventListener('click',function(e){if(!e.target.closest)return;var k=e.target.closest('.b4-k');
 if(!k){if(e.target.closest('.pq-k'))H.classList.remove('b4-l');return}
 if(!window.PQopen)return;H.classList.add('b4-l');
 var d=B[[].indexOf.call(k.parentNode.children,k)],m={'.ic':{outerHTML:'<div class="b4-sc">'+d[0]+'</div>'},h3:{innerHTML:d[1]},'.pq-x':{textContent:d[2]}};
 /* alla modale del sito si passano scena, titolo esteso e testo; posizione e fuoco restano quelli della card */
 window.PQopen({querySelector:function(s){return m[s]},getBoundingClientRect:function(){return k.getBoundingClientRect()},style:k.style,focus:function(o){k.focus(o)}});
 var c=document.querySelector('.pq-mo .pq-c');if(c)c.scrollTop=0},true)})();</script>''' % dati
    for (t0, _, x0), (_, x) in zip([(b_[1], 0, b_[2]) for b_ in g.BL], TESTI):  # testo nascosto della card allineato alla modale
        assert h.count(x0) == 1
        h = h.replace(x0, x)
    a = h.index('<script id="quattro-blocchi-js">')
    b = h.index('</script>', a) + 9
    return h[:a] + CSS + js + h[b:]


if __name__ == '__main__':
    O = pathlib.Path(sys.argv[2])
    O.mkdir(parents=True, exist_ok=True)
    h = applica(pathlib.Path(sys.argv[1]).read_text())
    (O / 'sito-blocchi.html').write_text(h.replace('</head>', '<style>#ck{display:none!important}</style></head>', 1))
    print('ok')
