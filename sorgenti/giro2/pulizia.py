# Pulizia (Fabio 25/12 18:10): «rimuovi tutte le precedenti prove e lasciamo questo per iterare da qui».
# Resta solo la versione mostrata di ogni sezione; spariscono i selettori AI Connect / AI Governance e il controllo AI First lime/bianco.
# Le prove nuove vanno aggiunte DOPO questa funzione in build.py.
import re
def end(h,i):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[i:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0:return i+t.end()
SCELTE={'chisiamo':[29],'footer':[1,2,5]}  # il resto: l'alt «on»; chisiamo 29 è quella mostrata a runtime
def apply_pulizia(h):
    pos=0;n=0
    while True:
        s=h.find('<div class="slot" data-s="',pos)
        if s<0:break
        key=h[s+len('<div class="slot" data-s="'):h.index('"',s+26)];keep=SCELTE.get(key)
        e=end(h,s);inner_start=h.index('>',s)+1;seg=h[inner_start:e-6]
        out='';i=0
        while True:
            a=seg.find('<div class="alt',i)
            if a<0:break
            b=end(seg,a);alt=seg[a:b]
            num=int(re.search(r'data-a="(\d+)"',alt).group(1))
            if keep:
                if num in keep:
                    alt=re.sub(r'^<div class="alt(?: on)?"','<div class="alt on"' if num==keep[0] else '<div class="alt"',alt,count=1);out+=alt
                else:n+=1
            elif alt.startswith('<div class="alt on"'):out+=alt
            else:n+=1
            i=b
        h=h[:inner_start]+out+h[e-6:];pos=inner_start+len(out)
    print('pulizia: alt tolte',n)
    return h
