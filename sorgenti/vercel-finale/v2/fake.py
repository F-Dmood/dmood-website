import json,re
D={
 'sito-finale/adozione':{"nome":"Righe","scelta":3},
 'sito-finale/hero':{"nome":"Barra in basso","scelta":10},
 'sito-finale/intelligence':{"nome":"Bento","scelta":3},
 'sito-finale/modello':{"nome":"Pannello unico","scelta":10},
 'sito-finale/operativo':{"nome":"Colonne","scelta":3},
 'sito-finale/premium':{"attivi":[2,3,4,5,6,8,9,11,17,19]},
 'sito-finale/tema':{"colore":"nr","icone":11,"scuro":0,"titoli":3},
 'sito-finale/titoli':{"stato":{"Due ambiti di intervento che estendono i":[0,1,2,3,4],"Formiamo le competenze per un nuovo modo":[0,1],"Il modello che estende i benefici dell'A":[0,1,2,3],"Installiamo l'infrastrutturache porta l'":[0,1],"Perché non usiamo direttamente i provide":[0,1,2]}},
}
h=open('stripped.html').read()
js="<script>(function(){var D=%s;var db={doc:function(p){return{get:function(){return Promise.resolve({exists:!!D[p],data:function(){return D[p]}})},set:function(){return Promise.resolve()}}}};window.claude={use:function(n){return Promise.resolve(n==='db'?db:null)}};try{localStorage.removeItem('sf-tw')}catch(e){}})();</script>"%json.dumps(D,ensure_ascii=False)
css="<style>#mb,#mbt,.stf,.pvf,#pvq{display:none!important}html.ld main{opacity:0}html main{transition:opacity .35s}</style>"
h=h.replace('<head>','<head>'+js+css,1)
h=h.replace('<html','<html class="ld"',1) if 'class=' not in h[:h.index('>',h.index('<html'))] else h
h=h.replace('</body>','<script>setTimeout(function(){document.documentElement.classList.remove("ld")},450)</script></body>')
h=re.sub(r'<title>.*?</title>','<title>Dmood · AI Business Engineering</title>',h,1)
open('static.html','w').write(h);print(len(h.encode()), h[:300])
