# Sito Dmood in stile wearemarketers.net: page.html + punti.js + app.js -> out/ (index.html, js, loghi)
import re,os,sys,shutil
H=os.path.dirname(os.path.abspath(__file__)); B=os.environ.get('DM','/mnt/project-files/sito-ai-first'); O=sys.argv[1] if len(sys.argv)>1 else H+'/out'
ns={};exec(open(B+'/manifesto/testi.py').read(),ns); mq={};exec(open(B+'/mq-switcher/build.py').read(),mq)
s=open(H+'/page.html').read()
svg=open(B+'/../brand/Logo_Dmood.svg').read(); svg='<svg viewBox="0 0 260 35" aria-hidden="true">'+''.join(f'<path d="{d}"/>' for d in re.findall(r'<path[^>]*?\sd="([^"]+)"',svg))+'</svg>'
L=[('siae','SIAE'),('mic','Ministero della Cultura'),('ales','ALES'),('eiis','EIIS'),('danjohn','Dan John'),('pe-learning','Pe-Learning'),('comunico','Comunico'),('samnium','Samnium Innovation Hub')]
p=lambda a:''.join(f'<p class="p">{x}</p>' for x in a)
D=''.join(f'<li><span class="n">{i+1}</span><h3>{t}</h3><div><p class="p">{c[0]}</p><details><summary>Continua a leggere</summary>{p(c[1:])}</details></div></li>' for i,(t,c) in enumerate(ns['P']))
for k,v in {'LOGO':svg,'LOGHI':''.join('<ul'+(' aria-hidden="true"' if z else '')+'>'+''.join(f'<li'+(' aria-hidden="true"' if k else '')+f'><img src="loghi/{f}.png" alt="{n}"></li>' for k in range(4) for f,n in (L if z==0 else [L[i] for i in(5,2,7,0,3,6,1,4)]))+'</ul>' for z in(0,1)),'MH':ns['INTRO_H'],'MI':p(ns['INTRO']),'DIECI':D,'FH':ns['IMP_H'],'FI':p(ns['IMP']),
 'MQH':'<style>'+mq['CSS']+'</style>'+mq['HTML'],'MQJ':mq['JS'].replace("'mqs'","'mqs-wm'")}.items(): s=s.replace('@@'+k+'@@',v)
assert '@@' not in s
os.makedirs(O+'/loghi',exist_ok=True); open(O+'/index.html','w').write(s)
for f in('punti.js','app.js'): shutil.copyfile(f'{H}/{f}',f'{O}/{f}')
for f,_ in L: shutil.copyfile(f'{B}/sito-finale/loghi/{f}.png',f'{O}/loghi/{f}.png')
