# Testi della sezione adozione (Fabio, 2026-12-14 21:44)
R=[("L'adozione","Formazione e adozione"),
 ("Un percorso di adozione progettato intorno alle persone e al loro lavoro.","Formiamo le competenze per un nuovo modo di lavorare."),
 ("L'introduzione di Dmood Intelligence parte dall'analisi delle attività aziendali e prosegue con formazione e affiancamento su tre livelli, ciascuno con obiettivi e casi d'uso dedicati.","L’introduzione dell’intelligenza artificiale cambia il modo di svolgere le attività, le competenze richieste e le dinamiche di collaborazione. Accompagniamo l’azienda in questo cambiamento attraverso un percorso formativo dedicato a ogni livello dell’organizzazione."),
 ("Guidare il cambiamento.","Comprendere e guidare il cambiamento."),
 ("Individuare le opportunità, definire le priorità e misurare l'impatto sulle performance aziendali.","Comprendere l’impatto dell’AI sull’organizzazione, riconoscere le opportunità di applicazione e acquisire le competenze per guidare l’adozione e misurarne i risultati."),
 ("Governare l'infrastruttura.","Governare ed estendere le capacità dell’AI."),
 ("Acquisire le competenze per configurare, gestire ed estendere gli strumenti in autonomia.","Acquisire le competenze per gestire l’infrastruttura, governarne l’utilizzo e sviluppare in autonomia nuovi strumenti e automazioni."),
 ("Lavorare con l'AI.","Evolvere le proprie competenze."),
 ("Integrare gli strumenti nelle attività quotidiane attraverso esercitazioni e affiancamento sui casi reali.","Comprendere come cambia il proprio lavoro, imparare a collaborare con l’AI e integrarne le capacità nelle attività quotidiane, attraverso formazione e affiancamento operativo.")]
NOTE_OLD="Percorsi di formazione finanziabili attraverso i fondi interprofessionali, ove applicabile."
NOTE_NEW='<b>Formazione finanziata.</b> Il percorso formativo può essere finanziato attraverso i fondi interprofessionali.'
def apply(body):
    i=body.index('<div class="slot" data-s="adozione"');j=body.index('<div class="slot',i+10)
    s=body[i:j]
    for a,b in R:
        for tag in ('p','h2','h3'):
            s=__import__('re').sub(r'(<%s[^>]*>)%s(</%s>)'%(tag,__import__('re').escape(a),tag),lambda m:m.group(1)+b+m.group(2),s)
    s=s.replace(NOTE_OLD,NOTE_NEW)
    # Fabio 2026-12-15 11:26: titolo su tre righe, paragrafo a destra in tutti i layout
    s=s.replace('>Formiamo le competenze per un nuovo modo di lavorare.</h2>','>Formiamo le <br>competenze per un nuovo <br>modo di lavorare.</h2>')
    s=__import__('re').sub(r'<div class="g hdl"><p class="lab c-12 rv">(.*?)</p><h2 class="c-9 rv">(.*?)</h2><p class="txt c-5 c-off rv">(.*?)</p></div>',lambda m:f'<div class="g hd hdl"><p class="lab c-12 rv">{m.group(1)}</p><h2 class="c-7 rv">{m.group(2)}</h2><div class="c-side rv"><p class="txt">{m.group(3)}</p></div></div>',s)
    return body[:i]+s+body[j:]
import json
INJECT='<style>.anote b{font-weight:700;margin-right:4px}</style>\n<script>(function f(n){var s=document.querySelector(\'.slot[data-s="adozione"]\');if(!s||!s.querySelector(\'.anote\'))return n<300&&setTimeout(function(){f(n+1)},30);var R='+json.dumps(R,ensure_ascii=False)+';[].forEach.call(s.querySelectorAll("p,h2,h3"),function(e){R.forEach(function(r){if(e.textContent==r[0])e.textContent=r[1]})});[].forEach.call(s.querySelectorAll(".anote"),function(e){if(e.textContent=='+json.dumps(NOTE_OLD,ensure_ascii=False)+')e.innerHTML='+json.dumps(NOTE_NEW,ensure_ascii=False)+'});s.setAttribute("data-n","Formazione e adozione")})(0)</script>\n'
