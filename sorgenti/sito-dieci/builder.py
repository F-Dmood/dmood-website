#!/usr/bin/env python3
# Dieci versioni complete della Home Dmood: combinazioni armoniche di layout per sezione.
# Uso: python3 builder.py  -> scrive index.html accanto a questo file.
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(D, 'assets.json')))
COLL = 'sito-v1'

def ico(k, cls='ic'): return f'<span class="{cls}">{A[k]}</span>'
LOGO = A['logo'].replace('style="width:163px;height:22px"', '')
PROV = ''.join(f'<span>{sv}<b>{n}</b></span>' for n, sv in A['prov'])

# ---------------- copy ----------------
H1 = 'Guidiamo le organizzazioni verso il modello <em class="lime">AI First.</em>'
LEAD = "AI First è un modo di lavorare: l'intelligenza artificiale diventa parte di ogni processo, con le persone al centro."
CTA = '<a class="btn" href="#">Prenota l\'assessment →</a>'
OFFER = [("Assessment", "Dove l'AI crea valore, processo per processo."),
         ("Dmood Intelligence", "La piattaforma che porta l'AI nei processi."),
         ("Formazione", "Tre livelli, fino all'adozione reale.")]

AIF_LAB = "Definizione"
AIF_T = "L'AI come parte del <em>modo di lavorare</em>."
AIF_S = "Le attività delle persone e i processi tra le funzioni usano l'AI in modo stabile, sicuro e governato."
AIF_LIT = "L'AI diventa parte del modo di lavorare: nelle attività delle persone e nei processi tra le funzioni, in modo stabile, sicuro e governato."
MI = ("mi", "Nelle attività", "Lavoro più rapido e più preciso.", "L'organizzazione ottiene più risultati da ogni attività, con le stesse persone.", ["Efficienza", "Precisione", "Capacità"])
MA = ("ma", "Tra i dipartimenti", "Dipartimenti collegati in automatico.", "L'AI svolge il lavoro di raccordo tra unit e funzioni: informazioni sempre aggiornate e passaggi immediati.", ["Continuità", "Coerenza", "Conoscenza condivisa"])
NUMS = [("60%", "del tempo di lavoro va nel coordinamento: è lo spazio in cui l'AI interviene tra le funzioni.", "Asana, Anatomy of Work Index"),
        ("+25%", "di risultati di business per le aziende AI First, entro il 2028.", "Gartner, 2025")]

PQ = "Perché non usare <em>direttamente</em> i provider?"
PA = "I provider offrono i modelli. Un'azienda ha bisogno di un sistema che li governi."
PR = [("multi", "Multimodello", "Il modello giusto per ogni attività.", "Un AI gateway sceglie tra i modelli in base a qualità, costo e riservatezza.", "Un modello per tutte le attività."),
      ("dat", "Dati", "I dati restano all'azienda.", "Un unico data layer collega i sistemi aziendali e passa ai modelli solo il contesto utile.", "Il contesto va ricostruito a ogni richiesta."),
      ("gov", "Governance", "Regole e costi in un unico punto.", "Accessi, policy e consumi si gestiscono centralmente, per tutti i modelli.", "Regole e costi separati per ogni fornitore.")]

INT_LAB = "Dmood Intelligence"
INT_T = "Quattro componenti, <em>una</em> piattaforma."
INT_S = "Dal lavoro di ogni ruolo ai processi tra dipartimenti."
IQ = "Con quali strumenti <em>si inizia</em>?"
IA = "Dmood Intelligence: quattro componenti in un'unica piattaforma, sopra i sistemi già in uso."
COMP = [("mi", "My Agent", "Un assistente per ogni ruolo.", "Conosce documenti, regole e attività di chi lo usa."),
        ("mod", "AI Modules", "Moduli per ogni funzione.", "Strumenti verticali per le attività di ciascun reparto."),
        ("fl", "AI Flows", "Processi ripetitivi, automatici.", "Report e aggiornamenti si generano da soli, con la supervisione delle persone."),
        ("con", "AI Connect", "Processi che non si interrompono.", "Segue dati, eventi, calendari ed email, prepara i passaggi tra dipartimenti e pianifica le attività in base a ciò che accade.")]
PLAT = [("dat", "Integrata", "Si integra nei sistemi già in uso.", "Gestionali, CRM e archivi restano al loro posto: la piattaforma lavora sopra di loro."),
        ("gov", "AI governance", "Adozione e uso dell'AI, sempre visibili.", "La governance mappa come l'organizzazione usa l'AI, anche tra provider diversi.")]
INT_LNK = '<a class="lnk" href="#">Scopri Dmood Intelligence →</a>'

PC_LAB = "Il percorso"
PC_T = "Una formazione per <em>adottare</em> il modello."
PC_S = "Tre livelli, ognuno accompagnato sui propri casi d'uso. Insieme agli strumenti, evolve il modello organizzativo dell'azienda."
METHOD = [("Formazione", "sugli strumenti della piattaforma"), ("Affiancamento", "sui casi d'uso di ogni livello"), ("Adozione", "nel modello organizzativo")]
LEV = [("gov", "Management", "Il modello organizzativo evolve.", "Casi d'uso della direzione: dove introdurre l'AI, come cambiano ruoli e processi, come leggere adozione e risultati.", ["AI governance", "AI Connect"]),
       ("dat", "IT", "La piattaforma entra nei sistemi.", "Casi d'uso dell'IT: integrazione con i sistemi esistenti, sicurezza, gestione dei modelli e configurazione dei flussi.", ["Integrazione", "AI Flows"]),
       ("mi", "Persone", "L'AI entra nel lavoro di ogni reparto.", "Casi d'uso di ogni reparto: formazione e affiancamento su My Agent e sui moduli dedicati, finché l'uso diventa abitudine.", ["My Agent", "AI Modules"])]
PC_LNK = '<a class="lnk" href="#">Prenota l\'assessment →</a>'

# ---------------- pezzi comuni ----------------
def head(lab, t, side, cls=''):
    return (f'<div class="g hd {cls}"><p class="lab c-12 rv">{lab}</p><h2 class="c-7 rv">{t}</h2>'
            f'<div class="c-side rv"><p class="txt">{side}</p></div></div>')
def tags(t): return '<p class="tg">' + ''.join(f'<span>{x}</span>' for x in t) + '</p>'
def chips(t): return '<p class="tg">' + ''.join(f'<span>{x}</span>' for x in t) + '</p>'
def box(b, cls):
    k, l, t, d, tg = b
    return f'<div class="lv {cls} rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p>{tags(tg)}</div>'
def sec(cls, inner, extra=''):
    return f'<section class="sec {cls}"{extra}><div class="w">{inner}</div></section>'

NAV = (f'<header class="nv"><div class="w nvi"><span class="brand">{LOGO}<small>AI Business Engineering</small></span>'
       '<nav class="glass" aria-label="Principale"><a href="#">Il modello</a><a href="#">Piattaforma</a><a href="#">Formazione</a><a href="#">Contatti</a></nav></div></header>')
def h1lines(a, b):
    return f'<h1><span class="ln"><span style="--i:0">{a}</span></span><span class="ln"><span style="--i:1">{b}</span></span></h1>'

# ---------------- HERO (sempre scura, un solo pulsante lime) ----------------
def hero(kind):
    grain = '<div class="grain"></div>'
    if kind == 'HA':
        return (f'<section class="hero ha">{NAV}<div class="bl b1"></div><div class="bl b2"></div>{grain}'
                f'<div class="w g hero-in"><div class="c-10">{h1lines("Guidiamo le organizzazioni", "verso il modello <em class=\"lime\">AI First.</em>")}</div>'
                f'<p class="lead c-6 fi">{LEAD}</p><div class="acts c-r fi">{CTA}</div></div></section>')
    if kind == 'HB':
        return (f'<section class="hero hb">{NAV}<div class="aur"></div>{grain}'
                f'<div class="w hero-in hb-in"><div>{h1lines("Guidiamo le organizzazioni", "verso il modello <em class=\"lime\">AI First.</em>")}</div>'
                f'<div class="hb-row fi"><p class="lead">{LEAD}</p>{CTA}</div></div></section>')
    if kind == 'HC':
        words = ['la direzione', "l'IT", 'le persone', 'le organizzazioni']
        rot = '<span class="rot">' + ''.join(f'<em style="--k:{i}">{w}</em>' for i, w in enumerate(words)) + '</span>'
        return (f'<section class="hero hc">{NAV}<div class="bl b1"></div><div class="bl b3"></div>{grain}'
                f'<div class="w g hero-in"><h1 class="c-12 hc-t fi">Guidiamo {rot}<br>verso il modello <em class="lime">AI First.</em></h1>'
                f'<p class="lead c-6 fi">{LEAD}</p><div class="acts c-r fi">{CTA}</div></div></section>')
    if kind == 'HD':
        strip = '<div class="hd-strip fi">' + ''.join(f'<div><p class="lab">{a}</p><p>{b}</p></div>' for a, b in OFFER) + '</div>'
        return (f'<section class="hero hd2">{NAV}<div class="bl b1"></div><div class="bl b2"></div>{grain}'
                f'<div class="w g hero-in"><div class="c-10">{h1lines("Guidiamo le organizzazioni", "verso il modello <em class=\"lime\">AI First.</em>")}</div>'
                f'<p class="lead c-6 fi">{LEAD}</p><div class="acts c-r fi">{CTA}</div><div class="c-12">{strip}</div></div></section>')
    if kind == 'HE':
        return (f'<section class="hero he">{NAV}<div class="bl b2"></div><div class="bl b3"></div>{grain}'
                f'<div class="w hero-in"><h1 class="he-t">{"<span class=\"ln\"><span style=\"--i:0\">Guidiamo le organizzazioni</span></span><span class=\"ln\"><span style=\"--i:1\">verso il modello <em class=\"lime\">AI First.</em></span></span>"}</h1>'
                f'<div class="he-row fi"><p class="lead">{LEAD}</p><p class="proof">Certificata ISO 9001<br>Formazione finanziabile</p>{CTA}</div></div></section>')

# ---------------- AI FIRST ----------------
def nums(cls='g blk nums'):
    return (f'<div class="{cls}"><p class="lab c-12">I numeri</p>' + ''.join(
        f'<div class="c-6h rv"><p class="num">{a}</p><p class="txt s">{b}</p><p class="src">Fonte: {s}</p></div>' for a, b, s in NUMS) + '</div>')
def lit(text):
    ws = text.split(' ')
    out = []
    for w in ws:
        out.append(f'<span class="wd">{w}</span>')
    return ' '.join(out)
def aif(kind, bg):
    two = f'<div class="g blk two">{box(MI, "lt")}{box(MA, "dk")}</div>'
    if kind == 'A1':
        inner = head(AIF_LAB, AIF_T, AIF_S) + two + nums()
    elif kind == 'A2':
        side = '<div class="a2n">' + '<p class="lab">I numeri</p>' + ''.join(
            f'<div class="rv"><p class="num">{a}</p><p class="txt s">{b}</p><p class="src">Fonte: {s}</p></div>' for a, b, s in NUMS) + '</div>'
        inner = head(AIF_LAB, AIF_T, AIF_S) + f'<div class="blk a2">{box(MI, "lt")}{box(MA, "dk")}{side}</div>'
    elif kind == 'A3':
        inner = (f'<p class="lab rv">{AIF_LAB}</p><p class="lit">{lit(AIF_LIT)}</p>' + two + nums())
    elif kind == 'A4':
        inner = head(AIF_LAB, AIF_T, AIF_S) + nums('g blk nums top') + two
    return sec(f'aif {bg}', inner)

# ---------------- PROVIDER ----------------
def qa(q=PQ, a=PA, logos=True):
    lg = f'<div class="pl">{PROV}</div>' if logos else ''
    return (f'<div class="g hd"><p class="lab c-12 rv">Perché un\'infrastruttura</p><h2 class="c-7 rv">{q}</h2>'
            f'<div class="c-side rv"><p class="txt">{a}</p>{lg}</div></div>')
def prov(kind, bg):
    if kind == 'P1':
        inner = qa() + '<div class="blk rows">' + ''.join(
            f'<div class="g row rv"><p class="lab c-4 il">{ico(k)}{l}</p><h3 class="c-4">{t}</h3><p class="txt s c-4">{d}</p></div>' for k, l, t, d, x in PR) + '</div>'
    elif kind == 'P2':
        inner = qa() + ('<div class="blk cmp"><div class="g row th"><span class="c-4"></span><p class="lab c-4">Un provider</p><p class="lab c-4 on">Con l\'infrastruttura</p></div>' + ''.join(
            f'<div class="g row rv"><p class="lab c-4 il">{ico(k)}{l}</p><p class="txt s c-4 mut" data-h="Un provider">{x}</p><div class="c-4" data-h="Con l\'infrastruttura"><h3>{t}</h3><p class="txt s">{d}</p></div></div>' for k, l, t, d, x in PR) + '</div>')
    elif kind == 'P3':
        inner = (f'<div class="ctr"><p class="lab rv">Perché un\'infrastruttura</p><h2 class="rv">{PQ}</h2><p class="txt rv">{PA}</p><div class="pl c rv">{PROV}</div></div>'
                 + '<div class="g blk c3">' + ''.join(f'<div class="c-4h rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for k, l, t, d, x in PR) + '</div>')
    elif kind == 'P4':
        inner = ('<div class="pin"><div class="pin-l"><p class="lab">Perché un\'infrastruttura</p>'
                 f'<h2>{PQ}</h2><p class="txt">{PA}</p><div class="pl">{PROV}</div></div><div class="pin-r">' + ''.join(
                     f'<div class="pin-i rv">{ico(k)}<p class="lab">{l}</p><h3 class="xl">{t}</h3><p class="txt s">{d}</p></div>' for k, l, t, d, x in PR) + '</div></div>')
    elif kind == 'P5':
        inner = ('<div class="g hd"><p class="lab c-12 rv">Perché un\'infrastruttura</p>'
                 f'<h2 class="c-9 rv">{PQ}</h2></div><div class="blk one">' + ''.join(
                     f'<div class="g rv">{ico(k, "ic c-1i")}<p class="big c-8">{t}</p><p class="lab c-3 il2">{l}</p></div>' for k, l, t, d, x in PR)
                 + f'</div><div class="one-f"><p class="txt">{PA}</p><div class="pl">{PROV}</div></div>')
    elif kind == 'P6':
        inner = qa() + '<div class="blk stk">' + ''.join(
            f'<div class="sc c{i}" style="--i:{i}">{ico(k)}<div class="g"><div class="c-6"><p class="lab">{l}</p><h3 class="xl">{t}</h3></div><p class="txt s c-r2">{d}</p></div></div>' for i, (k, l, t, d, x) in enumerate(PR)) + '</div>'
    elif kind == 'P7':
        inner = (f'<p class="lab rv">Perché un\'infrastruttura</p><p class="q2 rv">Perché non usare direttamente i provider?</p>'
                 f'<p class="lit">{lit("I provider offrono i modelli. Dmood Intelligence li fa lavorare insieme, con i dati e le regole dell’azienda.")}</p>'
                 f'<div class="pl">{PROV}</div><div class="g blk c3">' + ''.join(
                     f'<div class="c-4h rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for k, l, t, d, x in PR) + '</div>')
    return sec(f'prv {bg}', inner)

# ---------------- DMOOD INTELLIGENCE (quattro box uguali) ----------------
def platf(style):
    lab = '<p class="lab pfl rv">La piattaforma</p>'
    if style == 'cols':
        return '<div class="pf">' + lab + '<div class="g">' + ''.join(
            f'<div class="c-6h pfi rv">{ico(k)}<div><p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div></div>' for k, l, t, d in PLAT) + '</div></div>'
    return '<div class="pf">' + lab + '<div class="g">' + ''.join(
        f'<div class="c-6h card {style} rv">{ico(k)}<p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div>' for k, l, t, d in PLAT) + '</div></div>'
def comp_card(c, cls):
    k, l, t, d = c
    return f'<div class="card {cls} rv">{ico(k)}<div><p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p></div></div>'
def intel(kind, bg):
    hd_ = head(INT_LAB, INT_T, INT_S)
    lnk = f'<div class="more rv">{INT_LNK}</div>'
    if kind == 'I1':
        body = '<div class="blk g22">' + ''.join(comp_card(c, 'cd') for c in COMP) + '</div>' + platf('cols')
    elif kind == 'I2':
        tone = 'wh' if bg == 'night' else 'cd'
        body = '<div class="blk t4">' + ''.join(comp_card(c, 'sg') for c in COMP) + '</div>' + platf(tone if bg == 'night' else 'wh')
    elif kind == 'I3':
        body = '<div class="blk stk">' + ''.join(
            f'<div class="sc cd" style="--i:{i}">{ico(k)}<div class="g"><div class="c-6"><p class="lab">{l}</p><h3 class="xl">{t}</h3></div><p class="txt s c-r2">{d}</p></div></div>' for i, (k, l, t, d) in enumerate(COMP)) + '</div>' + platf('cols')
    elif kind == 'I4':
        right = ('<div class="bnr rv"><p class="lab">La piattaforma</p>' + ''.join(
            f'<div class="bnr-i">{ico(k)}<h3>{t}</h3><p class="txt s">{d}</p></div>' for k, l, t, d in PLAT) + '</div>')
        body = '<div class="blk bn"><div class="bnl">' + ''.join(comp_card(c, 'wh') for c in COMP) + '</div>' + right + '</div>'
    elif kind == 'I5':
        hd_ = (f'<div class="g hd"><p class="lab c-12 rv">{INT_LAB}</p><h2 class="c-7 rv">{IQ}</h2>'
               f'<div class="c-side rv"><p class="txt">{IA}</p></div></div>')
        body = '<div class="blk rows">' + ''.join(
            f'<div class="g row rv"><p class="lab c-4 il">{ico(k)}{l}</p><h3 class="c-4">{t}</h3><p class="txt s c-4">{d}</p></div>' for k, l, t, d in COMP) + '</div>' + platf('cols')
    return sec(f'int {bg}', hd_ + body + lnk)

# ---------------- PERCORSO ----------------
def method():
    return ('<div class="met rv"><p class="lab">Per ogni livello</p><ol>' + ''.join(
        f'<li><b>{a}</b><span>{b}</span></li>' for a, b in METHOD) + '</ol></div>')
def fin():
    return ('<div class="fin rv"><div><p class="lab">Formazione finanziata</p><p class="txt s">Il percorso può essere coperto dai fondi per la formazione.</p></div>'
            '<div><p class="lab">ISO 9001 · EA 37</p><p class="txt s">Dmood è certificata per l\'erogazione di formazione.</p></div>'
            '<div class="free"><p class="lab">Con la formazione finanziata</p><p class="txt s">Il primo anno di piattaforma e l\'installazione sono gratuiti.</p></div></div>')
def lev_card(i, cls):
    k, l, t, d, c = LEV[i]
    return f'<div class="card lvc {cls} rv">{ico(k)}<div><p class="lab">{l}</p><h3>{t}</h3><p class="txt s">{d}</p>{chips(c)}</div></div>'
def perc(kind, bg):
    hd_ = head(PC_LAB, PC_T, PC_S)
    lnk = f'<div class="more rv">{PC_LNK}</div>'
    if kind == 'R1':
        inner = hd_ + method() + '<div class="blk g3">' + lev_card(0, 'wh') + lev_card(1, 'sg') + lev_card(2, 'dk') + '</div>' + fin() + lnk
    elif kind == 'R2':
        cls = ['wh', 'sg', 'dk']
        inner = hd_ + method() + '<div class="blk stk">' + ''.join(
            f'<div class="sc {cls[i]}" style="--i:{i}">{ico(k)}<div class="g"><div class="c-6"><p class="lab">{l}</p><h3 class="xl">{t}</h3></div><div class="c-r2"><p class="txt s">{d}</p>{chips(c)}</div></div></div>' for i, (k, l, t, d, c) in enumerate(LEV)) + '</div>' + fin() + lnk
    elif kind == 'R3':
        inner = hd_ + method() + '<div class="blk g3">' + lev_card(0, 'cd') + lev_card(1, 'cd2') + lev_card(2, 'sg') + '</div>' + fin() + lnk
    elif kind == 'R4':
        inner = ('<div class="pin"><div class="pin-l"><p class="lab">' + PC_LAB + f'</p><h2>{PC_T}</h2><p class="txt">{PC_S}</p>{method()}</div>'
                 '<div class="pin-r">' + lev_card(0, 'wh') + lev_card(1, 'sg') + lev_card(2, 'dk') + '</div></div>' + fin() + lnk)
    return sec(f'pcs {bg}', inner)

# ---------------- FOOTER ----------------
FCOLS = (f'<div class="g fgrid"><div class="fb"><span class="brand">{LOGO}<small>AI Business Engineering</small></span></div>'
         '<div><b>Sede</b>The Social Hub<br>Via dello Scalo San Lorenzo 10, Roma</div><div><b>Contatti</b>info@developermood.com</div>'
         '<div><b>Esplora</b>Il modello<br>Piattaforma<br>Formazione</div></div>'
         '<div class="legal"><span>Dmood S.r.l. · P.IVA 17789571001</span><span>Privacy · Cookie</span></div>')
def foot(kind):
    if kind == 'F2':
        top = ('<div class="fcta"><h2>Il primo passo è <em>l\'assessment</em>.</h2><div><p class="txt">Un\'analisi dei processi indica dove l\'AI crea valore e da dove iniziare.</p>'
               f'{CTA}</div></div>')
        return f'<footer class="foot f2"><div class="w">{top}{FCOLS}</div></footer>'
    if kind == 'F3':
        return f'<footer class="foot f3"><div class="fglow"></div><div class="w">{FCOLS}</div></footer>'
    return f'<footer class="foot f1"><div class="w">{FCOLS}</div></footer>'

# ---------------- le dieci versioni ----------------
V = [
 ("Classica", "Hero con titolo in basso. AI First con i due box e i numeri sotto; provider a domanda e risposta in righe, sulla stessa carta con una linea; Dmood Intelligence in griglia 2×2 su verde scuro; percorso con il colore che cresce.",
  'HA', ('A1', 'paper'), ('P1', 'paper sln'), ('I1', 'night'), ('R1', 'paper'), 'F1'),
 ("Cosa si compra, subito", "La hero mostra in basso le tre cose che Dmood offre. Numeri a lato dei box; provider a confronto su carta chiara; tessere salvia su verde scuro; percorso a card impilate su carta scura; chiusura con l'assessment.",
  'HD', ('A2', 'paper'), ('P2', 'plt'), ('I2', 'night'), ('R2', 'pd'), 'F2'),
 ("Domanda fissa", "Hero ad aurora. La domanda sui provider resta ferma mentre le tre risposte scorrono; Dmood Intelligence a card impilate su verde scuro; percorso con il colore che cresce.",
  'HB', ('A1', 'paper'), ('P4', 'plt'), ('I3', 'night'), ('R1', 'paper'), 'F3'),
 ("Definizione che si accende", "Il nome che cambia in hero anticipa i tre livelli. La definizione si accende con lo scroll; provider in tre frasi su verde scuro; tessere salvia su carta chiara; percorso con il titolo fisso.",
  'HC', ('A3', 'paper'), ('P5', 'night'), ('I2', 'plt'), ('R4', 'pd'), 'F1'),
 ("Centrata", "Hero con il titolo a tutta larghezza. Numeri in apertura di AI First; provider centrati su carta chiara; griglia 2×2 su verde scuro; percorso a card impilate su carta scura; chiusura con l'assessment.",
  'HE', ('A4', 'paper'), ('P3', 'plt'), ('I1', 'night'), ('R2', 'pd'), 'F2'),
 ("Risposta che si accende", "Hero con titolo in basso. Numeri a lato dei box; la risposta sui provider si accende su verde scuro; tessere salvia su carta chiara; percorso su verde scuro con il colore che si schiarisce.",
  'HA', ('A2', 'paper'), ('P7', 'night'), ('I2', 'plt'), ('R3', 'night'), 'F3'),
 ("Card impilate", "Hero con le tre offerte. Provider a card impilate su verde scuro; Dmood Intelligence a bento su carta scura con la piattaforma a lato; percorso con il colore che cresce.",
  'HD', ('A1', 'paper'), ('P6', 'night'), ('I4', 'pd'), ('R1', 'paper'), 'F1'),
 ("Domanda e risposta", "Hero ad aurora. Il tono a domanda e risposta continua: provider in righe sulla stessa carta, Dmood Intelligence come risposta su verde scuro; percorso a card impilate; chiusura con l'assessment.",
  'HB', ('A4', 'paper'), ('P1', 'paper sln'), ('I5', 'night'), ('R2', 'pd'), 'F2'),
 ("Confronto", "Il nome che cambia in hero. Definizione che si accende; provider a confronto su carta chiara; Dmood Intelligence a card impilate su verde scuro; percorso con il colore che cresce.",
  'HC', ('A3', 'paper'), ('P2', 'plt'), ('I3', 'night'), ('R1', 'paper'), 'F3'),
 ("Essenziale", "Hero con il titolo a tutta larghezza. Numeri a lato; provider in tre frasi su verde scuro; Dmood Intelligence come risposta su carta chiara; percorso su verde scuro.",
  'HE', ('A2', 'paper'), ('P5', 'night'), ('I5', 'plt'), ('R3', 'night'), 'F1'),
]

def page_of(v):
    n, d, h, a, p, i, r, f = v
    main = hero(h) + aif(*a) + prov(*p) + intel(*i) + perc(*r)
    # stesso sfondo consecutivo: spazio dimezzato e linea
    return main, foot(f)

CSS = open(os.path.join(D, 'style.css')).read()
JS = open(os.path.join(D, 'script.js')).read()
vers = []
for idx, v in enumerate(V):
    m, f = page_of(v)
    vers.append(f'<div class="vr{" on" if idx == 0 else ""}" data-v="{idx+1}"><main>{m}</main>{f}</div>')
META = json.dumps([[v[0], v[1]] for v in V], ensure_ascii=False)
html = f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dmood · dieci versioni del sito</title>
<meta name="claude:search" content="Dieci versioni complete della Home Dmood: hero scura, il modello AI First, perché un'infrastruttura sopra i provider, Dmood Intelligence, il percorso di formazione e il footer. Ogni versione combina layout diversi ma armonici per le sezioni. Si votano dalla barra in basso, con una vista desktop anche da telefono.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
{''.join(vers)}
<div class="vb" id="vb"><div class="ar"><button class="pv" type="button" aria-label="Versione precedente">←</button><button class="nx" type="button" aria-label="Versione successiva">→</button></div><div class="nm"><b></b><small>Caricamento dei voti…</small></div><div class="vt2"><button type="button" data-vv="like">👍</button><button type="button" data-vv="no">👎</button><button class="ntb" type="button">Nota</button></div><p class="ds"></p><textarea rows="2" placeholder="Perché? (facoltativo)"></textarea></div>
<script>{JS.replace("__META__", META).replace("__COLL__", COLL)}</script></body></html>'''
open(os.path.join(D, 'index.html'), 'w').write(html)
print(len(html))
