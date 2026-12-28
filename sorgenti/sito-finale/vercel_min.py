# Riduce vercel-finale/index.html per il deploy: tiene solo l'alternativa attiva di ogni sezione e toglie il CSS non usato.
import re,sys,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','vercel-finale')
s=open(os.path.join(D,'index.html')).read()
s=re.sub(r'<meta name="claude:search"[^>]*>\n?','',s)
# tieni solo div.alt.on
def drop_alts(s):
    out=[];i=0
    while True:
        j=s.find('<div class="alt"',i)
        if j<0: out.append(s[i:]);break
        out.append(s[i:j]);k=j;depth=0
        for m in re.finditer(r'<div\b|</div>',s[j:]):
            depth+=1 if m.group()!='</div>' else -1
            if depth==0: k=j+m.end();break
        i=k
    return ''.join(out)
s=drop_alts(s)
css=re.findall(r'<style>(.*?)</style>',s,re.S)[0];js=re.findall(r'<script>(.*?)</script>',s,re.S)[-1]
body=s[s.index('<body'):]
cls=set(c for a in re.findall(r'class="([^"]*)"',body) for c in a.split())
cls|=set(re.findall(r'class=([\w-]+)',body))
cls|=set(re.findall(r'[\'"`]([a-z][\w-]*)[\'"`]',js))|{'vd','on','in','nt','sh','is-in','vis','go'}
ids=set(re.findall(r'id="([^"]+)"',body))
def keep_sel(sel):
    sel=re.sub(r':(not|is|where|has)\((?:[^()]|\([^()]*\))*\)',lambda m:'' if m.group(1) in('not',) else m.group(0),sel)
    for grp in re.findall(r':(?:is|where|has)\(((?:[^()]|\([^()]*\))*)\)',sel):
        if not any(keep_sel(x) for x in grp.split(',')): return False
    sel2=re.sub(r':(?:is|where|has)\((?:[^()]|\([^()]*\))*\)','',sel)
    sel2=re.sub(r'\[[^\]]*\]','',sel2)
    return all(c in cls for c in re.findall(r'\.([A-Za-z_][\w-]*)',sel2)) and all(i in ids for i in re.findall(r'#([A-Za-z_][\w-]*)',sel2))
def split_top(c):
    items=[];i=0;n=len(c)
    while i<n:
        j=c.find('{',i)
        if j<0: break
        pre=c[i:j];d=0;k=j
        while k<n:
            if c[k]=='{': d+=1
            elif c[k]=='}':
                d-=1
                if d==0: break
            k+=1
        items.append((pre.strip(),c[j+1:k]));i=k+1
    return items
def prune(c):
    out=[]
    for pre,inner in split_top(c):
        if pre.startswith('@media') or pre.startswith('@supports'):
            r=prune(inner)
            if r.strip(): out.append(pre+'{'+r+'}')
        elif pre.startswith('@'): out.append(pre+'{'+inner+'}')
        else:
            sels=[x for x in re.split(r',(?![^()]*\))',pre) if x.strip()]
            ks=[x.strip() for x in sels if keep_sel(x.strip())]
            if ks: out.append(','.join(ks)+'{'+inner.strip()+'}')
    return '\n'.join(out)
# @import / @charset at top (no braces) kept
head=''.join(re.findall(r'@import[^;]*;',css))
c2=head+prune(re.sub(r'@import[^;]*;','',re.sub(r'/\*.*?\*/','',css,flags=re.S)))
s=s.replace(css,c2)
s=re.sub(r'>\n+<','>\n<',s)
open(os.path.join(D,'site.html'),'w').write(s)
print(len(css),len(c2),len(s.encode()))

# Toglie la barra di scelta (HTML, CSS, JS): sul link Vercel non serve
s=open(os.path.join(D,'site.html')).read()
s=re.sub(r'<div class="sb" id="sb">.*?</textarea></div>\n?','',s,flags=re.S)
s=s.replace('.sb{display:none!important}</style>','</style>')
s='\n'.join(l for l in s.split('\n') if not re.match(r'(@media\(max-width:860px\)\{)?(body\.vd )?\.sb\b',l) and not l.startswith('.sb ') and l not in('.sb .op button{white-space:normal;padding:10px 8px}}','.sb .op{display:grid;grid-template-columns:repeat(3,1fr)}'))
a=s.index("const META=");b=s.index("})();\n}",a)+len("})();\n")
s=s[:a]+s[b:]
open(os.path.join(D,'site.html'),'w').write(s);print('slim',len(s.encode()))
