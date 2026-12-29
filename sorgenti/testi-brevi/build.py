# Descrizioni brevi su telefono (Fabio, 2026-12-29 09:00): SOLO le descrizioni sotto i titoli di sezione. Desktop: testo lungo; fino a 600 px: frase breve, al massimo due righe. Titoli e altri testi invariati.
# Prima versione (tutti i testi) in build_v1_tutti.py.
import pathlib,shutil
Q=pathlib.Path(__file__).parent;S=Q.parent
B={
'Perché il potenziamento delle capacità individuali':'Interveniamo su due livelli: le persone e l’organizzazione.',
'Rendere un’organizzazione AI First significa':'Mettiamo le persone al centro dell’adozione dell’AI.',
'Una tecnologia in continua evoluzione che estende':'Una tecnologia che porta l’AI oltre il singolo utente.',
'La conoscenza, le integrazioni e le logiche operative':'La conoscenza resta all’azienda, con qualsiasi modello AI.',
'Partiamo dai processi e dalle esigenze':'Formazione e affiancamento sul campo, a partire dai processi.',
'Affianchiamo l’organizzazione nel tempo, garantendo':'Affianchiamo l’organizzazione nel tempo, con nuove applicazioni.',
}
import sys;sys.path.insert(0,str(S/'intel-gerarchia/approvata'));import descrizioni as D
h=(S/'sito-pulito-descrizioni/index.html').read_text()
for _,_,d in D.TESTI:
    a=d.index('>',d.rindex('<p'))+1;b=d.rindex('</p>');t=d[a:b]
    k=next(k for k in B if t.startswith(k));assert h.count(d)==1,k
    h=h.replace(d,d[:a]+f'<span class="tb-l">{t}</span><span class="tb-s">{B[k]}</span>'+d[b:])
h=h.replace('</head>','<style id="testi-brevi">.tb-s{display:none}@media (max-width:600px){html body .tb-l{display:none!important}html body .tb-s{display:inline!important}}</style></head>',1)
import json
js='<script id="testi-brevi-js">(function(){var B='+json.dumps(B,ensure_ascii=False).replace('<','\\u003c')+';function f(){document.querySelectorAll("main .c-side .txt, main .pq-tx, main .t3-d").forEach(function(p){if(p.querySelector(".tb-s"))return;var t=p.textContent.trim();for(var k in B){if(t.indexOf(k)===0){var l=document.createElement("span");l.className="tb-l";l.textContent=t;var s=document.createElement("span");s.className="tb-s";s.textContent=B[k];p.textContent="";p.appendChild(l);p.appendChild(s);break}}})}f();document.addEventListener("DOMContentLoaded",f);addEventListener("load",function(){f();setTimeout(f,300)})})();</script>'
h=h[:h.rindex('</body>')]+js+h[h.rindex('</body>'):]
O=Q/'out';shutil.rmtree(O,ignore_errors=True);O.mkdir()
(O/'sito-brevi.html').write_text(h);shutil.copy(S/'sito-pulito-descrizioni/index.html',O/'sito-descrizioni.html');shutil.copy(S/'sito-pulito/index.html',O/'sito.html')
for d in ('loghi','manifesto'):shutil.copytree(S/'sito-pulito'/d,O/d)
w=(S/'switcher/index.html').read_text()
w=w.replace('<button type="button" data-v="sito.html">Senza descrizioni</button><button type="button" data-v="sito-descrizioni.html">Con descrizioni</button>','<button type="button" data-v="sito-brevi.html">Brevi su telefono</button><button type="button" data-v="sito-descrizioni.html">Sempre lunghe</button><button type="button" data-v="sito.html">Senza (online)</button>')
w=w.replace("K='nv-dmood'","K='nv-brevi2'").replace("||'sito.html'","||'sito-brevi.html'").replace('src="sito.html"','src="sito-brevi.html"').replace('<title>Dmood · anteprima</title>','<title>Dmood · descrizioni brevi su telefono</title>')
(O/'index.html').write_text(w);print('ok')
