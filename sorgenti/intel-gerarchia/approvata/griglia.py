# Dmood Intelligence definitiva (Fabio 28/12 17:33): My Agent 1, griglia a misura unica, AI Module a quattro moduli, Grigio A, scala unica dei testi.
# apply_griglia(h) va applicata una volta sull'HTML finale, dopo apply_gerarchia e togli. File generato da ../fai_finale.py: per modifiche rigenerare.
import re,pathlib
A1='<div class="scr mn a-s a1"><div class="mn-v on" data-k="0"><div class="a-c"><div class="mn-q mn-in" style="--d:0.10s">Prepara l’offerta per Gamma.</div><div class="a-dc mn-in" style="--d:0.46s"><div class="a-pg mn-in" style="--d:0.10s"><i class="h"></i><i class=""></i><i class="s"></i><i class=""></i><i class="t"></i><i class=""></i><i class="s"></i><i class=""></i><i class="t"></i><i class=""></i><i class="s"></i></div><div class="a-nm"><b>Offerta Gamma 2027</b><span>Pronta</span></div></div></div></div></div>'
def _uno(p,r,h):
    h,n=re.subn(p,lambda m:r,h,count=1,flags=re.S)
    if n!=1:raise SystemExit('griglia.py: blocco non trovato: '+p[:60])
    return h
def apply_griglia(h):
    if 'id="griglia"' in h:return h
    i=h.index('<article class="hx-c hx-at">');k=h.index('</article>',i);p=h.index('</p>',i)+4;h=h[:p]+A1+h[k:]
    for m in('Writer','Extract'):h=_uno(r'<div class="mn-in" style="--d:[\d.]+s"><svg(?:(?!</div>).)*?<b>Smart<br>'+m+'</b></div>','',h)
    for m in('Inbox','Report','Deadline','Search'):h=_uno('Smart<br>'+m,'Smart '+m,h)
    h=_uno(r'<div class="mn-bars sm">(?:<i[^>]*></i>)+</div>','',h)
    c=(pathlib.Path('/mnt/project-files/sito-ai-first/intel-gerarchia/approvata')/'griglia.css').read_text();k=h.rindex('</body>')
    return h[:k]+'<style id="griglia">'+c+'</style>'+h[k:]
