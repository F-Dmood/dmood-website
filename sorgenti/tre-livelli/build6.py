# Giro 6 (Fabio, 2026-12-31 11:46): modale che si apre senza stirarsi, animazioni più rapide, icone nitide.
# Testi e card come build5.py; cambiano finestra (modale.js) e scene (scene2.py).
# Uso: python3 build6.py <index.html online> <cartella out>. Per pubblicare: applica(h) sull'HTML finale.
import json
import pathlib
import re
import sys

Q = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(Q))
import build4 as g
from build5 import TESTI
from scene2 import SCENE, FINE

M = 'html:root:root body:not(#_) .pq-mo.b4-mo '
CSS = f'''<style id="blocchi-modale">
{M}.pq-pn{{background:#fff!important;color:#121314!important;border-color:rgba(18,19,20,.09)!important;box-shadow:0 30px 80px rgba(18,19,20,.22)!important;padding:0!important;width:min(600px,100%);overflow:hidden}}
{M}.pq-bd{{background:rgba(18,19,20,.45)!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;transition:none!important;opacity:1}}
{M}:is(.pq-pn,.pq-c h3,.pq-c p,.pq-cl){{opacity:1;transform:none;transition:none!important}}
{M}.pq-c{{max-height:calc(100vh - 40px);max-height:calc(100dvh - 40px);overflow-y:auto;overscroll-behavior:contain;padding-bottom:clamp(28px,3vw,40px)}}
{M}.b4-sc{{background:#F1F1EE;margin:0;padding:clamp(12px,2vw,20px)}}{M}.b4-sc svg{{display:block;width:100%;height:auto;shape-rendering:geometricPrecision}}
{M}.pq-c h3{{color:#121314!important;margin:clamp(24px,2.6vw,32px) clamp(24px,3vw,40px) 0!important;max-width:none!important;text-wrap:balance}}
{M}.pq-c p{{color:#5E605D!important;margin:14px clamp(24px,3vw,40px) 0!important}}
{M}.pq-cl{{color:#121314!important;background:#fff!important;border-color:rgba(18,19,20,.12)!important;z-index:2}}
{M}.pq-cl:hover{{background:#F4F4F2!important}}
/* su telefono il sito ha zoom 1.15, le altezze in vh vanno divise */
@media(max-width:599px){{{M}.b4-sc{{padding:44px 14px 8px}}{M}.pq-c h3{{text-wrap:wrap}}{M}.pq-c{{max-height:calc((100vh - 24px)/1.16);max-height:calc((100dvh - 24px)/1.16)}}}}
@media(max-height:560px){{{M}.b4-sc svg{{height:96px}}}}
</style>'''


def applica(h):
    h = g.applica(h)
    h, n = re.subn(r'/\* modale chiara.*?(?=@media\(max-width:599px\))', '', h, flags=re.S)  # stile della modale di build4
    assert n == 1
    for (_, _, x0), (_, x) in zip(g.BL, TESTI):  # testo nascosto della card allineato alla modale
        assert h.count(x0) == 1
        h = h.replace(x0, x)
    i = iter(range(4))
    h = re.sub(r'<button(?=[^>]*class="b4-k")', lambda m: f'<button data-b="{next(i)}"', h)  # ogni card dichiara la sua modale
    assert next(i, None) is None
    # titolo della modale = titolo della card (Fabio 31/12 12:35: «aprono modali diverse»); titoli estesi in build5.TESTI
    dati = json.dumps([[s, b[1].replace(chr(38) + "nbsp;", chr(160)), x] for s, b, (_, x) in zip(SCENE, g.BL, TESTI)], ensure_ascii=False).replace('</', '<\\/')
    js = (Q / 'modale.js').read_text().replace('__DATI__', dati).replace('__FINE__', str(FINE))
    a = h.index('<script id="quattro-blocchi-js">')
    b = h.index('</script>', a) + 9
    return h[:a] + CSS + '<script id="quattro-blocchi-js">' + js + '</script>' + h[b:]


if __name__ == '__main__':
    O = pathlib.Path(sys.argv[2])
    O.mkdir(parents=True, exist_ok=True)
    h = applica(pathlib.Path(sys.argv[1]).read_text())
    (O / 'sito-blocchi.html').write_text(h.replace('</head>', '<style>#ck{display:none!important}</style></head>', 1))
    print('ok')
