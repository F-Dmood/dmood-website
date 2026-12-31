# Quattro animazioni per le modali dei blocchi AI First, con le forme piene delle icone (persona, team, conoscenza, scudo, «D»).
# Lo stato base di ogni forma è quello finale: con «riduci movimento» la scena resta ferma e completa.
K, G, L, W = '#121314', '#C9CBC4', '#8EFF01', '#fff'
P = '<circle cx="12" cy="7.5" r="4.5"/><path d="M4 21a8 8 0 0 1 16 0z"/>'
T = '<circle cx="8.5" cy="8" r="4"/><path d="M1.5 20.5a7 7 0 0 1 14 0z"/><circle cx="17.3" cy="9" r="3"/><path d="M17.3 13.4a5.6 5.6 0 0 1 5.4 7.1h-5.1a9 9 0 0 0-3-6.4 5.6 5.6 0 0 1 2.7-.7z"/>'
D = '<path d="M4 0h11a13 13 0 0 1 0 26H4a4 4 0 0 1-4-4V4a4 4 0 0 1 4-4z"/>'
EASE = 'cubic-bezier(.6,0,.2,1)'
css, n = [], 0


def an(tappe, dur=6.5, prop=''):
    """tappe = [(percentuale, 'css')]; restituisce l'attributo class dell'elemento animato"""
    global n
    n += 1
    css.append(f'@keyframes q{n}{{' + ''.join(f'{p}%{{{c}}}' for p, c in tappe) + '}' + f'.q{n}{{animation:q{n} {dur}s {EASE} .35s infinite both;{prop}}}')
    return f'class="q{n}"'


def tr(x, y=0, e=''):
    return f'transform:translate({x}px,{y}px){e}'


def svg(c):
    return f'<svg viewBox="0 0 480 200" aria-hidden="true">{c}</svg>'


def adozione():
    o = ''
    for i, cx in enumerate((80, 160, 320, 400)):
        v = 0 if cx in (160, 320) else 5  # le persone più lontane ricevono il modulo dopo
        a = an([(0, tr(240 - cx)), (12 + v, tr(240 - cx)), (36 + v, tr(0)), (86, tr(0)), (100, tr(240 - cx))])
        f = an([(0, f'fill:{G}'), (28 + v, f'fill:{G}'), (38 + v, f'fill:{K}'), (86, f'fill:{K}'), (95, f'fill:{G}'), (100, f'fill:{G}')])
        o += f'<g transform="translate({cx - 28} 92) scale(2.35)" fill="{K}"><g {f}>{P}</g></g><g transform="translate({cx - 14} 58)" fill="{K}"><g {a}>{D}</g></g>'
    return svg(o + f'<g transform="translate(212 92) scale(2.35)" fill="{K}">{P}</g><g transform="translate(226 58)" fill="{L}">{D}</g>')


def dipartimenti():
    o = ''
    for i, x in enumerate((76, 196, 316)):
        s = (24, 0, -24)[i]
        on = (0, 30, 56)[i]
        m = an([(0, tr(-s)), (66, tr(-s)), (76, tr(0)), (88, tr(0)), (100, tr(-s))])
        if i:
            f = an([(0, 'fill:#DDDED8'), (on - 8, 'fill:#DDDED8'), (on, f'fill:{K}'), (90, f'fill:{K}'), (98, 'fill:#DDDED8'), (100, 'fill:#DDDED8')])
            g = an([(0, 'fill:#8D908A'), (on - 8, 'fill:#8D908A'), (on, f'fill:{W}'), (90, f'fill:{W}'), (98, 'fill:#8D908A'), (100, 'fill:#8D908A')])
        else:
            f = g = ''
        o += f'<g transform="translate({x + s} 58)"><g {m}><rect width="88" height="88" rx="22" fill="{K}" {f}/><g transform="translate(20 20) scale(2)" fill="{W}"><g {g}>{T}</g></g></g></g>'
    c = an([(0, tr(-216)), (12, tr(-216)), (30, tr(-96)), (38, tr(-96)), (56, tr(24)), (66, tr(24)), (76, tr(0)), (88, tr(0)), (100, tr(-216))])
    doc = f'<path d="M6 0h16a12 12 0 0 1 12 12v22a6 6 0 0 1-6 6H6a6 6 0 0 1-6-6V6a6 6 0 0 1 6-6z" fill="{L}"/><rect x="8" y="16" width="18" height="4" rx="2" fill="{K}"/><rect x="8" y="25" width="12" height="4" rx="2" fill="{K}"/>'
    return svg(o + f'<g transform="translate(356 36)"><g {c}>{doc}</g></g>')


def conoscenza():
    o = '<defs><clipPath id="b4d"><path d="M230 52h30a36 36 0 0 1 36 36v24a36 36 0 0 1-36 36h-30z"/></clipPath></defs>'
    sc = [(-58, -22, -14), (-34, 22, 10), (-66, 18, -8), (44, -28, 12), (62, 14, -10), (30, 26, 8)]
    for i, (dx, dy, r) in enumerate(sc):
        x, w = (186, 36) if i < 3 else (230, 66)
        y = 52 + 34 * (i % 3)
        fine = L if i == 4 else K
        d = i * 1.5
        a = an([(0, tr(dx, dy, f' rotate({r}deg)')), (8 + d, tr(dx, dy, f' rotate({r}deg)')), (32 + d, tr(0, 0, ' rotate(0deg)')), (86, tr(0, 0, ' rotate(0deg)')), (100, tr(dx, dy, f' rotate({r}deg)'))], prop='transform-box:fill-box;transform-origin:center')
        f = an([(0, f'fill:{G}'), (22 + d, f'fill:{G}'), (34 + d, f'fill:{fine}'), (86, f'fill:{fine}'), (96, f'fill:{G}'), (100, f'fill:{G}')])
        clip = ' clip-path="url(#b4d)"' if i > 2 else ''
        o += f'<g {a}><g{clip}><rect x="{x}" y="{y}" width="{w}" height="28" rx="{6 if i < 3 else 0}" fill="{fine}" {f}/></g></g>'
    f = [(0, f'fill:{G}'), (44, f'fill:{G}'), (54, f'fill:{K}'), (86, f'fill:{K}'), (96, f'fill:{G}'), (100, f'fill:{G}')]
    app = ''.join(f'<path transform="translate({x} {y})" d="M2 0h4a4 4 0 0 1 0 8H2a2 2 0 0 1-2-2V2a2 2 0 0 1 2-2z"/>' for x in (2, 13) for y in (2.5, 13))
    return svg(o + f'<g transform="translate(36 70) scale(2.35)" fill="{K}"><g {an(f)}>{P}</g></g><g transform="translate(390 70) scale(2.35)" fill="{K}"><g {an(f)}>{app}</g></g>')


def controllo():
    o = '<defs><clipPath id="b4c"><rect x="190" y="30" width="240" height="120"/></clipPath></defs><g clip-path="url(#b4c)">'
    for i, h in enumerate((46, 70, 56, 98, 80)):
        x = 206 + i * 44
        a = an([(0, tr(0, h - 18)), (4 + 2 * i, tr(0, h - 18)), (24 + 2 * i, tr(0)), (88, tr(0)), (100, tr(0, h - 18))])
        t = 34 + 7 * i
        if i == 3:  # la colonna su cui si ferma l'attenzione
            f = [(0, f'fill:{G}'), (t + 7, f'fill:{G}'), (t + 14, f'fill:{L}'), (88, f'fill:{L}'), (97, f'fill:{G}'), (100, f'fill:{G}')]
        else:
            t += 7 if i == 4 else 0
            f = [(0, f'fill:{G}'), (t, f'fill:{G}'), (t + 6, f'fill:{K}'), (88, f'fill:{K}'), (97, f'fill:{G}'), (100, f'fill:{G}')]
        o += f'<g {a}><rect x="{x}" y="{150 - h}" width="30" height="{h + 12}" rx="9" fill="{L if i == 3 else K}" {an(f)}/></g>'
    return svg(o + f'</g><g transform="translate(46 42) scale(4.7)" fill="{K}"><path d="M12 2.5 4 5.5v6c0 4.8 3.4 8.6 8 10 4.6-1.4 8-5.2 8-10v-6z"/></g>')


SCENE = [adozione(), dipartimenti(), conoscenza(), controllo()]
CSS = ''.join(css) + '@media(prefers-reduced-motion:reduce){.b4-sc *{animation:none!important}}'
