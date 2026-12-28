# Sezione Dmood Intelligence approvata da Fabio (28/12 16:37, «ok pubblica questo»): My Agent, AI Module, AI Flow, AI Connect, AI Governance.
# Uso: from sezione import apply_gerarchia; h=apply_gerarchia(h)  (come ultimo passo, dopo effetti4). Prende da build.py la proposta 1 (Fabio 28/12 16:43) e i CSS che le servono.
import re,pathlib
QUI=pathlib.Path(__file__).parent;PROPOSTA=1
def _regole(css):
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S);out=[];i=0
    while i<len(css):
        a=css.find('{',i)
        if a<0:break
        n=1;b=a+1
        while n:n+={'{':1,'}':-1}.get(css[b],0);b+=1
        out.append((css[i:a].strip(),css[a+1:b-1]));i=b
    return out
def _virgole(s):
    r=[];n=0;c=''
    for x in s:
        n+=(x in '([')-(x in ')]')
        if x==',' and not n:r.append(c);c=''
        else:c+=x
    return r+[c]
def _usate(css,cl):
    o=''
    for s,c in _regole(css):
        if s.startswith('@media'):
            d=_usate(c,cl);o+=f'{s}{{{d}}}\n' if d else '';continue
        if any(x in s for x in('danjohn','fz-v','data-s=perche] .rv','h1 em.lime','.dmc','#ck','.hxb')):continue
        k=[x.strip() for x in _virgole(s) if all(y in cl for y in re.findall(r'\.((?:hx|m)(?:-?[\w-]*))',re.sub(r':has\(.*?\)','',x)) if re.match(r'hx|m-|m\d$|mo$|mnm$|mnf$',y))]
        if k:o+=','.join(k)+'{'+c+'}\n'
    return o
def apply_gerarchia(h):
    src=(QUI/'build.py').read_text()
    i=h.index('<div class="slot" data-s="intelligence"');j=h.index('<div class="slot" data-s="perche"');sec=h[i:j]
    g={'__file__':str(QUI/'build.py'),'sec':sec,'re':re,'pathlib':pathlib}
    exec(src[src.index('def scr(k):'):src.index("HX=''.join(")],g)      # contenuti
    blocco='<div class="hx">'+g['V'][PROPOSTA-1][1]+'</div>'
    base=src[src.index("CSS=PRE+'''")+11:src.index("'''+(QUI/'giro2.css')")].replace('.hx{display:none;','.hx{display:grid;')
    css=base+''.join((QUI/f'giro{n}.css').read_text() for n in(2,3,4,5))
    cl=set(' '.join(re.findall(r'class="([^"]*)"',blocco)).split())
    css=_usate(css,cl).replace('html[data-hx]','html:root')
    f=sec.rindex('</article></div>')+len('</article></div>');assert sec[f:].startswith('</div></section>')
    a=sec.rindex('<div',0,sec.index('<article class="cd'));assert 'ma' in sec[a:sec.index('>',a)]
    h=h[:i]+sec[:a]+blocco+sec[f:]+h[j:]
    assert 'Hanken+Grotesk:wght@400..' in h;h=re.sub(r'Hanken\+Grotesk:wght@400\.\.700','Hanken+Grotesk:wght@400..800',h)
    k=h.rindex('</body>');return h[:k]+'<style>/* Dmood Intelligence: gerarchia dei componenti e pesi dei titoli (Fabio 28/12) */\n'+css+'</style>'+h[k:]
