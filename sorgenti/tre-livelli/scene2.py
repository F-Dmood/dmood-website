# Quattro scene per le modali dei blocchi AI First (giro 2 delle animazioni, Fabio 31/12 11:46). Sostituisce scene.py.
# Riusa i disegni di scene.py, ma i fotogrammi diventano dati (data-a) che lo script applica come attributi SVG:
# con le animazioni CSS il browser ingrandiva una copia già disegnata e le icone sgranavano.
# Lo stato base di ogni forma è quello finale: con «riduci movimento» la scena resta ferma e completa.
import json
import re
import scene as s1

RITORNO, FINE = 5.2, 5.8  # secondi: la scena si compone in 1-2 s, resta ferma, poi ricomincia


def sec(p):
    if p <= 80:
        return round(p * .025, 3)
    return round(RITORNO + (p - 86) / 14 * (FINE - RITORNO), 3)


def an(tappe, dur=None, prop=''):
    """Stessa firma di scene.an; restituisce data-a: m = movimento [t,x,y,gradi], f = colore [t,r,g,b]."""
    o = {'m': [], 'f': []}
    for p, css in tappe:
        if css.startswith('fill:'):
            e = css[5:].lstrip('#')
            if len(e) == 3:
                e = ''.join(x * 2 for x in e)
            o['f'].append([sec(p)] + [int(e[i:i + 2], 16) for i in (0, 2, 4)])
        else:
            x, y = re.search(r'translate\(([-\d.]+)px,([-\d.]+)px\)', css).groups()
            g = re.search(r'rotate\(([-\d.]+)deg', css)
            o['m'].append([sec(p), float(x), float(y), float(g.group(1)) if g else 0])
    return "data-a='" + json.dumps({k: v for k, v in o.items() if v}, separators=(',', ':')) + "'"


s1.an = an
SCENE = [s1.adozione(), s1.dipartimenti(), s1.conoscenza(), s1.controllo()]
