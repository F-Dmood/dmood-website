# Congela la prova scelta (My Agent 1, Grigio A, AI Module a quattro) in approvata/griglia.css e griglia.py per il sito. Uso: python3 fai_finale.py
import re,sys,pathlib,tempfile
QUI=pathlib.Path(__file__).parent;GR='1'
sys.argv=['agente.py',tempfile.mkdtemp()];ns={'__file__':str(QUI/'agente.py')};exec((QUI/'agente.py').read_text(),ns)
c=ns['CSS'];t=ns['CSS'].index('html{--f-h1');base=c[:c.index('.hxb .hxg{flex-basis')];testi=c[t:]
testi=testi[:testi.index('.hxb{flex-wrap')] if '.hxb{flex-wrap' in testi else testi
testi=testi[:testi.index('/* footer su telefono')]
css=base+testi
css=re.sub(r'html\[data-ds="0"\][^{]*\{[^}]*\}\n?','',css)
v=re.search(r'html\[data-gr="%s"\](\{[^}]*\})'%GR,css).group(1);css=re.sub(r'html\[data-gr="\d"\]\{[^}]*\}\n?','',css)
css=css.replace(':is(html[data-gr="1"],html[data-gr="2"],html[data-gr="3"])','html:root').replace('html[data-hx]:not([data-hx="0"])','html:root:root')
css=re.sub(r'html\[data-hx(="\d")?\][^{]*\{display:(none|block)!important\}\n?','',css)
css=re.sub(r'/\*.*?\*/\n?','',css,flags=re.S)
VIA=re.compile(r'\.a-(ls|st|kp|in|tt|bt|file)\b|\.a[2-6]\b|nth-child\((2|4)\)\{|\.mn-bars')
def potare(m):
    s,d=m.group(1),m.group(2)
    if ':is(' in s:return m.group(0)
    p=[x for x in s.split(',') if not VIA.search(x+'{')]
    return ','.join(p)+d if p else ''
css=re.sub(r'(?<=[}{\n])([^{}@\n]+)(\{[^{}]*\})',potare,css);css=re.sub(r'@media[^{]*\{\s*\}\n?','',css);css=re.sub(r'\n+','\n',css)
css='html:root'+v+'\n'+css.strip()
assert 'data-hx' not in css and 'data-gr' not in css and 'data-ds' not in css and 'hxb' not in css and css.count('{')==css.count('}')
(QUI/'approvata/griglia.css').write_text(css)
a1=re.search(r'<div class="scr mn a-s a1">.*?(?=<div class="scr mn a-s a2">)',ns['h'],re.S).group(0)
(QUI/'approvata/griglia.py').write_text('''# Dmood Intelligence definitiva (Fabio 28/12 17:33): My Agent 1, griglia a misura unica, AI Module a quattro moduli, Grigio A, scala unica dei testi.
# apply_griglia(h) va applicata una volta sull'HTML finale, dopo apply_gerarchia e togli. File generato da ../fai_finale.py: per modifiche rigenerare.
import re,pathlib
A1='''+repr(a1)+'''
def _uno(p,r,h):
    h,n=re.subn(p,lambda m:r,h,count=1,flags=re.S)
    if n!=1:raise SystemExit('griglia.py: blocco non trovato: '+p[:60])
    return h
def apply_griglia(h):
    if 'id="griglia"' in h:return h
    i=h.index('<article class="hx-c hx-at">');k=h.index('</article>',i);p=h.index('</p>',i)+4;h=h[:p]+A1+h[k:]
    for m in('Writer','Extract'):h=_uno(r'<div class="mn-in" style="--d:[\\d.]+s"><svg(?:(?!</div>).)*?<b>Smart<br>'+m+'</b></div>','',h)
    for m in('Inbox','Report','Deadline','Search'):h=_uno('Smart<br>'+m,'Smart '+m,h)
    h=_uno(r'<div class="mn-bars sm">(?:<i[^>]*></i>)+</div>','',h)
    c=(pathlib.Path('/mnt/project-files/sito-ai-first/intel-gerarchia/approvata')/'griglia.css').read_text();k=h.rindex('</body>')
    return h[:k]+'<style id="griglia">'+c+'</style>'+h[k:]
''')
