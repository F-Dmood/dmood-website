# AI Connect, 10 nuove alternative (Fabio, 2026-12-24) dal disegno di AI Connect nel progetto SR Intelligence:
# chiedi a un collega -> agente parla con agente -> il collega dà l'ok -> arriva il risultato -> una volta o sempre -> mappa.
# Esegue aiconnect-dieci come libreria (stesso motore .acx) e sostituisce ACV con [Attuale] + 10 nuove.
exec(open('/mnt/project-files/sito-ai-first/aiconnect-dieci/build.py').read())
_ATT=dict(ACV[0]);_ATT['n']='Attuale'
N=[]
AV=lambda t,c='':f'<span class="c-av {c}">{t}</span>'
NET='<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="5" r="2.2"/><circle cx="5" cy="18" r="2.2"/><circle cx="19" cy="18" r="2.2"/><path d="M11 7 6 16M13 7l5 9M7.2 18h9.6"/></svg>'
def chip(k,a,b):return K(k,f'<span>{a}</span><b>{b}</b>','c-ch')
def fil(k,nm,sub,ext='PDF'):return K(k,f'<i class="c-fi">{ext}</i><div><b>{nm}</b><span>{sub}</span></div>','c-file')
# 1 chiedi a un collega
N.append(('Chiedi a un collega','Una frase basta: l’agente capisce formato, scadenza e destinatario.',[500,3300,3900,4400,4900,5700,6800],
 '<p class="a-tm">Risorse umane · 9:40</p>'+TY(1,'Mi serve la verifica di un’assunzione sul budget, in PDF, entro venerdì.')
 +H(2,'L’agente ha preparato la richiesta')
 +'<div class="c-cg">'+chip(3,'Formato','PDF')+chip(4,'Scadenza','Venerdì')+chip(5,'A','Controllo di gestione')+'</div>'
 +K(6,AV('HR','me')+'<i class="c-ln"><i></i></i>'+AV('CG')+'<span>Inviata all’agente di Controllo di gestione</span>','c-snd')
 +K(7,'Richiesta partita in pochi secondi','a-ok')))
# 2 da agente ad agente
N.append(('Da agente ad agente','L’agente di chi chiede parla con l’agente del collega.',[500,1400,2600,3800,4900,6000],
 K(1,AV('HR','me')+'<i class="c-ln on"><i></i></i>'+AV('CG'),'c-pair')
 +K(2,'<small>Agente di Risorse umane</small>Serve la verifica dell’assunzione sul budget 2027.','a-ag c-l')
 +K(3,'<small>Agente di Controllo di gestione</small>Dati trovati. Chiedo l’ok al responsabile.','a-ag c-r')
 +K(4,'✓ Il collega ha approvato','c-pill')
 +fil(5,'Verifica_assunzione.pdf','Da Controllo di gestione')
 +K(6,'Consegnata due giorni prima della scadenza','a-ok')))
# 3 il collega dà l'ok
N.append(('Il collega dà l’ok','La richiesta arriva con il lavoro già impostato: parte dopo l’approvazione.',[500,1300,2000,2700,3400,4600,5600],
 K(1,'<span>Richiesta da Risorse umane</span><b>Verifica di un’assunzione sul budget</b><em>PDF · entro venerdì</em>','c-req')
 +H(2,'Lavoro impostato dal tuo agente')
 +row(2,'1','Costo della posizione',6,('','✓'))
 +row(3,'2','Confronto con i minimi',6,('','✓'))
 +row(4,'3','Documento di verifica',6,('','✓'))
 +K(5,'<span class="c-b">Modifica</span><span class="c-b c-ap" data-on="5">Approva</span>','c-bts')
 +K(7,'Avviata dopo l’ok del responsabile','a-ok')))
# 4 il risultato in chat (come in SR)
N.append(('Il risultato in chat','Ogni consegna arriva in chat, con il file e la data della prossima.',[400,1100,1900,2700,3500,6000],
 K(1,f'<i class="c-ic">{NET}</i><div><b>Neoassunti, mansioni e cessati</b><span>A Salute e sicurezza · ogni lunedì</span></div>','c-top')
 +K(2,'21 dic · 8:05','a-tm',tag='p')
 +K(2,'Ho consegnato a Salute e sicurezza neoassunti, mansioni e cessati.','a-ag')
 +fil(3,'Neoassunti_mansioni_cessati.xlsx','Excel','XLS')
 +K(4,'<span>✓</span>Prossima consegna: 28 dicembre','c-nx')
 +TY(5,'Aggiungi anche i trasferimenti.','a-msg a-sm')
 +K(6,'Fatto: da lunedì sono inclusi.','a-ag')))
# 5 una volta o sempre
N.append(('Una volta o sempre','Una richiesta ricorrente diventa una connessione che arriva da sola.',[400,2700,3500,4300,5000,5500,6000,6500,7500],
 TY(1,'Mi servono i neoassunti per mansione.')
 +K(2,'<span>Una volta</span><span data-on="3">Ogni settimana</span><span>Ogni mese</span>','c-seg')
 +K(4,f'<i class="c-ic">{NET}</i><div><b>Nuova connessione</b><span>A Salute e sicurezza · ogni lunedì</span></div>','c-top c-new')
 +H(5,'Prossime consegne')
 +'<div class="c-dts">'+K(5,'4 gen')+K(6,'11 gen')+K(7,'18 gen')+K(8,'25 gen')+'</div>'
 +K(9,'Arriva ogni lunedì, finché resta attiva','a-ok')))
# 6 mappa delle connessioni
_D=[('Controllo di gestione',1,1),('Ufficio legale',1,1),('Compliance',1,0),('Amministrazione',0,1),('Salute e sicurezza',0,1),('Qualità',0,1)]
def _map(cx=58,x0=238,pw=156,vw=400,cls='c-map'):
    s=f'<svg class="{cls}" viewBox="0 0 {vw} 250" role="img" aria-label="Mappa delle connessioni">'
    for i,(n,da,a) in enumerate(_D):
        y=20+i*42;p=f'M{cx+26},125 C{(cx+26+x0)//2},125 {(cx+26+x0)//2},{y} {x0},{y}'
        s+=f'<g data-k="{i+2}"><path d="{p}" class="c-pt"/>'
        if a:s+=f'<circle r="3.2" class="c-ds"><animateMotion dur="{2.6+i*.3:.1f}s" repeatCount="indefinite" path="{p}"/></circle>'
        if da:s+=f'<circle r="3.2" class="c-dr"><animateMotion dur="{3.1+i*.25:.2f}s" repeatCount="indefinite" keyPoints="1;0" keyTimes="0;1" calcMode="linear" path="{p}"/></circle>'
        s+=f'<rect x="{x0}" y="{y-14}" width="{pw}" height="28" rx="14" class="c-nd"/><text x="{x0+14}" y="{y+4}" class="c-tx">{n}</text></g>'
    s+=f'<g data-k="1"><circle cx="{cx}" cy="125" r="28" class="c-me"/><text x="{cx}" y="130" text-anchor="middle" class="c-mt">HR</text></g></svg>'
    return s
N.append(('La mappa delle connessioni','Chi manda cosa e a chi, reparto per reparto.',[300,900,1300,1700,2100,2500,2900,4000],
 K(1,'<span><b>4</b> da colleghi</span><span><b>7</b> a colleghi</span>','c-cnt')+_map()+_map(30,112,186,300,'c-map c-mm')
 +K(8,'<span><i class="c-ds"></i>Mandi</span><span><i class="c-dr"></i>Ricevi</span>','c-leg')))
# 7 le mie connessioni
def cr(k,io,t,sub,d,on=None):return K(k,f'<i class="c-io {io}">{"↗" if io=="a" else "↙"}</i><div><b>{t}</b><span>{sub}</span></div><em>{d}</em>','c-cr',on=on)
N.append(('Le mie connessioni','Ogni scambio tra reparti in un unico elenco, con il suo stato.',[400,1100,1700,2300,2900,4000,5000],
 K(1,'<span>Le mie connessioni</span><span class="g-lv"><i></i>4 attive</span>','c-hd')
 +cr(2,'a','Neoassunti, mansioni e cessati','A Salute e sicurezza · ogni lunedì','21 dic',on=6)
 +cr(3,'d','Assunzioni su budget e minimi','Da Controllo di gestione','20 dic')
 +cr(4,'a','Stipendi e proposte di pagamento','A Amministrazione','18 dic')
 +cr(5,'a','Dati del rapporto di lavoro','A Ufficio legale','15 dic')
 +K(6,'<span>✓</span>Consegnata oggi alle 8:05','c-nx')
 +K(7,'Ogni scambio tra reparti tracciato','a-ok')))
# 8 la settimana delle consegne
def tl(k,g,t,sub,on):return K(k,f'<span class="c-dy">{g}</span><div><b>{t}</b><span>{sub}</span></div><em class="a-st c-s"><span class="w"></span><span class="d">✓</span></em>','c-tr',on=on)
N.append(('La settimana delle consegne','Le connessioni ricorrenti scandiscono la settimana, una consegna dopo l’altra.',[400,900,1400,1900,2900,3900,4900,5900,7000],
 K(1,'<span>Settimana del 28 dicembre</span><span>4 consegne</span>','c-hd')
 +'<div class="c-tl"><i class="c-fl"></i>'+tl(1,'Lun','Neoassunti, mansioni e cessati','A Salute e sicurezza',5)+tl(2,'Mer','Assunzioni su budget','Da Controllo di gestione',6)
 +tl(3,'Gio','Stipendi e pagamenti','A Amministrazione',7)+tl(4,'Ven','Rapporti di lavoro','A Ufficio legale',8)+'</div>'
 +K(9,'Ogni consegna arriva nei tempi','a-ok')))
# 9 reparti e scambi
def dp(k,n,da,a,on=None):return K(k,f'<b>{n}</b><span class="c-k"><i class="c-dr"></i>{da}<i class="c-ds"></i>{a}</span>','c-dp',on=on)
N.append(('Reparti e scambi','Per ogni reparto, quanto riceve e quanto manda. Le nuove richieste emergono subito.',[400,900,1200,1500,1800,2100,2400,3600,4800],
 K(1,'<span><b class="c-q">0</b> richieste da gestire</span><span><b>4</b> da colleghi</span><span><b>7</b> a colleghi</span>','c-cnt')
 +'<div class="c-dg">'+dp(2,'Controllo di gestione',1,1,on=8)+dp(3,'Ufficio legale',1,1)+dp(4,'Compliance',1,1)+dp(5,'Amministrazione',0,1)+dp(6,'Salute e sicurezza',0,1)+dp(7,'Qualità',0,1)+'</div>'
 +K(8,'<span class="a-wn">1</span><div><b>Nuova richiesta da Controllo di gestione</b><span>Organico previsto per il 2027</span></div>','a-al')
 +K(9,'Ogni reparto vede i propri scambi','a-ok')))
# 10 quattro tempi
def fr(k,x,ill,t,d):return K(k,f'<div class="c-ill">{ill}</div><b>{t}</b><span>{d}</span>','c-fr',x=x)
N.append(('In quattro tempi','Chiedi, il collega approva, arriva il risultato, e se serve si ripete.',[300,2800,5300,7800,10300],
 '<div class="c-st">'
 +fr(1,2,AV('HR','me')+'<i class="c-ln on"><i></i></i>'+AV('CG'),'Chiedi a un collega','L’agente di chi chiede parla con l’agente del collega.')
 +fr(2,3,'<span class="c-pl">✓ Il collega ha approvato</span>','Il collega dà l’ok','Il lavoro parte dopo la sua approvazione.')
 +fr(3,4,'<span class="c-pl"><i class="c-fi">PDF</i>Verifica_assunzione.pdf</span>','Arriva il risultato','Un file, una risposta o un via libera, in chat.')
 +fr(4,None,'<span class="c-seg c-sm"><span>Una volta</span><span class="sel">Ogni settimana</span><span>Ogni mese</span></span>','Una volta o sempre','La richiesta ricorrente diventa una connessione.')
 +'</div><div class="c-dots"><i data-on="1"></i><i data-on="2"></i><i data-on="3"></i><i data-on="4"></i></div>'))
CSS+='''
.acx .a-tm{margin:0}
.acx .c-cg{display:grid;grid-template-columns:auto auto 1fr;gap:8px}
.acx .c-ch{background:#18301F;border:1px solid #22402B;border-radius:12px;padding:8px 12px;display:flex;flex-direction:column;gap:2px;min-width:0}
.acx .c-ch span{font-size:11px;font-weight:600;color:#93A396}.acx .c-ch b{font-size:14px;font-weight:600;color:#EEF2EA;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.acx .c-av{flex:none;display:grid;place-items:center;width:38px;height:38px;border-radius:50%;font-size:13px;font-weight:700;background:#18301F;border:1px solid #2C4A34;color:#C9F59A}
.acx .c-av.me{background:#8EFF01;border-color:#8EFF01;color:#0E1A12}
.acx .c-ln{position:relative;flex:1;height:0;border-top:1.5px dashed #2C4A34;max-width:90px}
.acx .c-ln i{position:absolute;top:-4px;left:0;width:7px;height:7px;border-radius:50%;background:#8EFF01;opacity:0}
.acx .in .c-ln i,.acx .c-ln.on i{opacity:1;animation:cmv 1.6s cubic-bezier(.5,0,.5,1) infinite}
@keyframes cmv{0%{left:0}100%{left:calc(100% - 7px)}}
.acx .c-snd{display:flex;align-items:center;gap:10px;background:#0E1A12;border:1px solid rgba(142,255,1,.35);border-radius:14px;padding:10px 12px}
.acx .c-snd .c-ln{max-width:46px}.acx .c-snd span:last-child{font-size:13px;font-weight:600;color:#C9F59A;margin-left:4px}
.acx .c-pair{display:flex;align-items:center;justify-content:center;gap:10px;padding:4px 0}
.acx .c-pair .c-ln{max-width:140px}
.acx .a-ag small{display:block;font-size:11px;font-weight:600;color:#93A396;margin-bottom:3px}
.acx .c-r{align-self:flex-end;border-radius:14px 14px 4px 14px}
.acx .c-pill,.acx .c-pl{align-self:center;display:inline-flex;align-items:center;gap:8px;font-size:13px;font-weight:600;color:#C9F59A;background:#18301F;border:1px solid rgba(142,255,1,.35);border-radius:99px;padding:7px 14px;white-space:nowrap}
.acx .c-file{display:flex;align-items:center;gap:12px;background:#18301F;border:1px solid #22402B;border-radius:12px;padding:10px 12px;max-width:100%}
.acx .c-file b{display:block;font-size:13px;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.acx .c-file div{min-width:0}.acx .c-file span{font-size:12px;color:#93A396}
.acx .c-fi{flex:none;display:grid;place-items:center;width:32px;height:38px;border-radius:5px;background:#EEF2EA;color:#0E1A12;font-style:normal;font-size:9px;font-weight:800;letter-spacing:.02em}
.acx .c-pl .c-fi{width:20px;height:24px;font-size:7px}
.acx .c-req{display:flex;flex-direction:column;gap:3px;background:#0E1A12;border:1px solid rgba(142,255,1,.35);border-radius:14px;padding:12px 14px}
.acx .c-req span{font-size:11px;font-weight:600;color:#93A396}.acx .c-req b{font-size:15px;font-weight:600}.acx .c-req em,.acx .c-cr em{font-family:inherit;letter-spacing:0}.acx .c-req em{font-style:normal;font-size:12px;color:#C9F59A}
.acx .c-bts{display:flex;justify-content:flex-end;gap:8px}
.acx .c-b{font-size:13px;font-weight:600;padding:8px 16px;border-radius:99px;border:1px solid #2C4A34;color:#C8D2C9;transition:all .4s}
.acx .c-ap{border-color:#C8D2C9;color:#EEF2EA}.acx .c-ap.on{background:#8EFF01;border-color:#8EFF01;color:#0E1A12;transform:scale(.96)}
.acx .c-top{display:flex;align-items:center;gap:12px;padding-bottom:10px;border-bottom:1px solid #22402B}
.acx .c-top b{display:block;font-size:14px;font-weight:600}.acx .c-top span{font-size:12px;color:#93A396}
.acx .c-ic{flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:10px;background:#18301F;border:1px solid #2C4A34;color:#C9F59A}
.acx .c-new{border:1px solid rgba(142,255,1,.35);border-radius:14px;padding:10px 12px;background:#0E1A12}
.acx .c-nx{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:600;color:#C9F59A}
.acx .c-nx span{display:grid;place-items:center;width:20px;height:20px;border-radius:50%;background:rgba(142,255,1,.15);font-size:11px}
.acx .c-seg{display:flex;gap:4px;align-self:flex-start;background:#0E1A12;border:1px solid #22402B;border-radius:99px;padding:4px}
.acx .c-seg span{font-size:12.5px;font-weight:600;padding:7px 13px;border-radius:99px;color:#93A396;transition:all .5s;white-space:nowrap}
.acx .c-seg span.sel,.acx .c-seg span.on{background:#8EFF01;color:#0E1A12}
.acx .c-dts{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.acx .c-dts>div{text-align:center;font-size:13px;font-weight:600;padding:9px 4px;border-radius:10px;background:#18301F;border:1px solid #22402B}
.acx .c-map{width:100%;height:auto;display:block;margin:4px 0}.acx .c-mm{display:none}.acx .c-mm .c-tx{font-size:14px}@media(max-width:700px){.acx .c-map{display:none}.acx .c-mm{display:block}}
.acx .c-pt{fill:none;stroke:#2C4A34;stroke-width:1.4}
.acx .c-nd{fill:#18301F;stroke:#2C4A34}.acx .c-tx{font-size:12px;font-weight:600;fill:#EEF2EA}
.acx .c-me{fill:#8EFF01}.acx .c-mt{font-size:15px;font-weight:700;fill:#0E1A12}
.acx circle.c-ds{fill:#8EFF01}.acx circle.c-dr{fill:#EEF2EA}
.acx .c-cnt{display:flex;flex-wrap:wrap;gap:6px}
.acx .c-cnt>span{font-size:12px;font-weight:600;color:#93A396;background:#18301F;border:1px solid #22402B;border-radius:99px;padding:6px 12px}
.acx .c-cnt b{color:#EEF2EA;font-size:14px;margin-right:2px}
.acx .c-leg{display:flex;gap:16px;font-size:12px;font-weight:600;color:#93A396}
.acx .c-leg span{display:flex;align-items:center;gap:6px}.acx i.c-ds,.acx i.c-dr{display:inline-block;width:7px;height:7px;border-radius:50%;background:#8EFF01}.acx i.c-dr{background:#EEF2EA}
.acx .c-hd{display:flex;justify-content:space-between;align-items:center;font-size:12px;font-weight:600;color:#93A396}
.acx .c-hd .g-lv{display:inline-flex;align-items:center;gap:6px}.acx .c-hd .g-lv i{width:7px;height:7px;border-radius:50%;background:#8EFF01;animation:apz 1.6s ease-in-out infinite}
.acx .c-cr{display:flex;align-items:center;gap:12px;background:#18301F;border:1px solid #22402B;border-radius:12px;padding:9px 12px;transition:border-color .5s,background .5s}
.acx .c-cr.on{border-color:rgba(142,255,1,.5);background:#1D3A27}
.acx .c-cr div{flex:1;min-width:0}.acx .c-cr b{display:block;font-size:13.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.acx .c-cr span{font-size:12px;color:#93A396}
.acx .c-cr em{flex:none;font-style:normal;font-size:12px;color:#93A396}
.acx .c-io{flex:none;display:grid;place-items:center;width:28px;height:28px;border-radius:50%;font-style:normal;font-size:14px;font-weight:700;background:rgba(142,255,1,.14);color:#8EFF01}
.acx .c-io.d{background:rgba(238,242,234,.1);color:#EEF2EA}
.acx .c-tl{position:relative;display:flex;flex-direction:column;gap:8px;padding-left:18px}
.acx .c-tl::before,.acx .c-fl{content:"";position:absolute;left:4px;top:8px;bottom:8px;width:2px;border-radius:2px;background:#22402B}
.acx .c-fl{background:#8EFF01;bottom:auto;height:0;transition:height 1s cubic-bezier(.2,.7,.2,1);z-index:1}
.acx.s5 .c-fl{height:14%}.acx.s6 .c-fl{height:40%}.acx.s7 .c-fl{height:66%}.acx.s8 .c-fl{height:calc(100% - 16px)}
.acx .c-tr{display:grid;grid-template-columns:34px minmax(0,1fr) auto;align-items:center;gap:12px;background:#18301F;border:1px solid #22402B;border-radius:12px;padding:9px 12px}
.acx .c-tr.on{border-color:rgba(142,255,1,.35)}
.acx .c-tr>div{min-width:0}.acx .c-s{width:22px;height:22px;border-radius:50%;border:1.5px solid #2C4A34;place-items:center;font-size:11px!important;transition:all .4s}.acx .on .c-s{background:#8EFF01;border-color:#8EFF01}.acx .on .c-s .d{color:#0E1A12!important}.acx .c-tr>em{justify-items:end}.acx .c-tr b{display:block;font-size:13.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.acx .c-tr div span{font-size:12px;color:#93A396}
.acx .c-dy{flex:none;width:34px;font-size:12px;font-weight:700;color:#C8D2C9;text-transform:uppercase;letter-spacing:.04em}
.acx .c-dg{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.acx .c-dp{background:#18301F;border:1px solid #22402B;border-radius:12px;padding:10px 12px;display:flex;flex-direction:column;gap:6px;transition:border-color .5s}
.acx .c-dp.on{border-color:#8EFF01;box-shadow:0 0 0 1px #8EFF01}
.acx .c-dp b{font-size:13px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.acx .c-k{display:flex;align-items:center;gap:6px;font-size:12px;font-weight:600;color:#C8D2C9}.acx .c-k i:nth-of-type(2){margin-left:8px}
.acx.s8 .c-q{color:#8EFF01}
.acx .c-st{display:grid;flex:1;align-content:center;min-height:240px}
.acx .c-fr{grid-area:1/1;display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px}
.acx .c-ill{display:flex;align-items:center;justify-content:center;gap:10px;min-height:64px;width:100%;margin-bottom:14px}
.acx .c-ill .c-ln{max-width:110px}
.acx .c-fr>b{font-size:20px;font-weight:600;letter-spacing:-.02em}.acx .c-fr>span{font-size:13.5px;color:#93A396;max-width:30ch;line-height:1.45}
.acx .c-sm span{padding:6px 11px;font-size:12px}
.acx .c-dots{display:flex;justify-content:center;gap:6px;padding-top:6px}
.acx .c-dots i{width:6px;height:6px;border-radius:3px;background:#2C4A34;transition:all .5s}.acx .c-dots i.on{width:22px;background:#8EFF01}
@media(max-width:700px){.acx .c-cg{grid-template-columns:1fr 1fr}.acx .c-cg>:last-child{grid-column:1/-1}.acx .c-dg{grid-template-columns:1fr}.acx .c-dp{flex-direction:row;justify-content:space-between;align-items:center}.acx .c-seg span{padding:6px 9px;font-size:11.5px}.acx .c-cr em{display:none}.acx .c-snd span:last-child{font-size:12px}}
'''

# --- Giro 2 (Fabio 24/12 15:18): la connessione si crea, poi la mappa si collega: due reparti in uscita, uno in entrata
_C2=[('Salute e sicurezza','Neoassunti · ogni lunedì','o',45),('Amministrazione','Stipendi · ogni mese','o',130),('Controllo di gestione','Budget assunzioni · ogni venerdì','i',215)]
def _map2(ks,hub=1,vw=400,cx=58,x0=226,pw=168,cls='c2-map'):
    s=f'<svg class="{cls}" viewBox="0 0 {vw} 260" role="img" aria-label="Mappa delle connessioni">'
    for (n,sub,d,y),k in zip(_C2,ks):
        a=cx+28;m=(a+x0)//2;p=f'M{a},130 C{m},130 {m},{y} {x0},{y}'
        s+=f'<g class="c2-c {d}" data-k="{k}"><path d="{p}" class="c2-bg"/><path d="{p}" class="c2-ln" pathLength="1"/>'
        s+=f'<circle r="4" class="c2-pk" style="offset-path:path(\'{p}\')"/><circle r="4" class="c2-pk c2-pk2" style="offset-path:path(\'{p}\')"/>'
        s+=f'<rect x="{x0}" y="{y-22}" width="{pw}" height="44" rx="12" class="c2-nd"/><text x="{x0+14}" y="{y-3}" class="c2-t1">{n}</text><text x="{x0+14}" y="{y+13}" class="c2-t2">{"↗ " if d=="o" else "↙ "}{sub}</text></g>'
    s+=f'<g data-k="{hub}"><circle cx="{cx}" cy="130" r="28" class="c-me"/><text x="{cx}" y="135" text-anchor="middle" class="c-mt">HR</text></g></svg>'
    return s
def map2(ks,hub=1):return _map2(ks,hub)+_map2(ks,hub,300,32,112,184,'c2-map c2-mm')
FORM=('<div class="c2-f">'
 +K(1,'<i class="c-ic">'+NET+'</i><b>Nuova connessione</b>','c2-fh')
 +K(1,'<span>Cosa</span><p class="a-ty" data-txt="Neoassunti, mansioni e cessati"></p>','c2-fr')
 +K(2,'<span>A</span><b class="c2-chip">Salute e sicurezza</b>','c2-fr')
 +K(3,'<span>Quando</span><b class="c2-chip">Ogni lunedì · 8:00</b>','c2-fr')
 +K(4,'<span class="c-b c-ap" data-on="5">Crea connessione</span>','c-bts')+'</div>')
N.append(('Crea la connessione','Si crea la connessione, poi la mappa mostra cosa parte e cosa arriva.',[400,2600,3300,4000,4700,5600,6200,7400,8600,9800],
 '<div class="c2-st">'+'<div class="c2-sf" data-x="6">'+FORM+'</div>'
 +'<div class="c2-sm" data-k="6">'+K(6,'<span><b>2</b> in uscita</span><span><b>1</b> in entrata</span>','c-cnt')+map2([7,8,9],6)
 +K(10,'<span><i class="c-ds"></i>Mandi</span><span><i class="c-dr"></i>Ricevi</span>','c-leg')+'</div></div>'))
N.append(('La mappa che si collega','Le connessioni nascono una alla volta: il dato viaggia verso un reparto o arriva da un altro.',[300,1200,2700,4200,5400],
 K(1,'<span>Le mie connessioni</span><span class="g-lv"><i></i>attive</span>','c-hd')+map2([2,3,4],1)
 +K(5,'<span><i class="c-ds"></i>Mandi</span><span><i class="c-dr"></i>Ricevi</span>','c-leg')))
def pr(k,on,a,b,doc,cap,inc=False):
    return K(k,f'<span class="c-av {"" if inc else "me"}">{a}</span><div class="c2-tk"><i class="c2-dc" data-on="{on}"><i class="c-fi">{doc}</i></i></div><span class="c-av {"me" if inc else ""}">{b}</span><p>{cap}<em class="a-st"><span class="w"></span><span class="d" data-on="{on}">✓ Consegnato</span></em></p>','c2-pr'+(' inc' if inc else ''),on=None)
N.append(('Il passaggio tra reparti','Il documento passa da un reparto all’altro, in automatico, nei due sensi.',[400,1100,2600,3300,4800,5500,7000,8200],
 K(1,'<span>Connessioni di Risorse umane</span><span>oggi</span>','c-hd')
 +pr(2,3,'HR','SS','XLS','Neoassunti a Salute e sicurezza')
 +pr(4,5,'HR','AM','PDF','Stipendi ad Amministrazione')
 +pr(6,7,'HR','CG','PDF','Budget assunzioni da Controllo di gestione',True)
 +K(8,'Tre passaggi, nei tempi previsti','a-ok')))

# --- Giro 3 (Fabio 24/12 17:31): dalla 13, io al centro; da un lato dove mando, dall'altro da dove ricevo; file con simbolo (XLS, PDF, DOC)
_FT={'XLS':'#1D6F42','PDF':'#C8402F','DOC':'#2B5797','CSV':'#5B6B60'}
_OUT=[('Sicurezza','Neoassunti','XLS'),('Contabilità','Stipendi','PDF')]
_INC=[('Finanza','Budget','XLS'),('Legale','Contratti','DOC')]
def _fk(ext,p,rev,dl):
    c=_FT[ext]
    return (f'<g class="c3-fk{" r" if rev else ""}" style="offset-path:path(\'{p}\');animation-delay:{dl}s">'
            f'<rect x="-14" y="-10" width="28" height="20" rx="5" fill="{c}"/><text y="3.5" text-anchor="middle" class="c3-ft">{ext}</text></g>')
def _map3(sx,dx,ks,hub,vert=False,tiles=False):
    # sx/dx: lista di (nome, cosa, ext, verso) con verso 'o' (dal centro al nodo) o 'i' (dal nodo al centro)
    if vert: W,Hh=300,430;cx,cy=150,215
    else: W,Hh=420,330;cx,cy=210,165
    s=f'<svg class="c3-map{" c3-mm" if vert else " c3-md"}" viewBox="0 0 {W} {Hh}" role="img" aria-label="Mappa delle connessioni">'
    def side(items,left,kk):
        o=''
        for j,((n,w,ext,d),k) in enumerate(zip(items,kk)):
            if vert:
                nw,nh=138,54;x=6+j*156;y=10 if left else Hh-64;ax=x+nw/2;ay=y+nh if left else y
                hx,hy=cx,(cy-30 if left else cy+30);m=(ay+hy)/2
                p=f'M{hx},{hy} C{hx},{m} {ax},{m} {ax},{ay}'
            else:
                nw,nh=136,58;x=0 if left else W-nw;y=40+j*190;ay=y+nh/2;ax=x+nw if left else x
                hx,hy=(cx-30 if left else cx+30),cy;m=(ax+hx)/2
                p=f'M{hx},{hy} C{m},{hy} {m},{ay} {ax},{ay}'
            o+=f'<g class="c3-c {d}" data-k="{k}"><path d="{p}" class="c2-bg"/><path d="{p}" class="c3-ln" pathLength="1"/>'
            o+=_fk(ext,p,d=='i',1.1)+_fk(ext,p,d=='i',2.5)
            o+=f'<rect x="{x}" y="{y}" width="{nw}" height="{nh}" rx="12" class="c3-nd"/>'
            tx=x+12
            if tiles:
                o+=f'<rect x="{x+10}" y="{y+nh/2-13}" width="26" height="26" rx="6" fill="{_FT[ext]}"/><text x="{x+23}" y="{y+nh/2+3}" text-anchor="middle" class="c3-ft c3-fs">{ext}</text>';tx=x+42
            o+=f'<text x="{tx}" y="{y+nh/2-3}" class="c3-t1">{n}</text><text x="{tx}" y="{y+nh/2+14}" class="c3-t2">{"↗ " if d=="o" else "↙ "}{w}</text></g>'
        return o
    s+=side(sx,True,ks[:len(sx)])+side(dx,False,ks[len(sx):])
    s+=f'<g data-k="{hub}"><circle cx="{cx}" cy="{cy}" r="30" class="c-me"/><text x="{cx}" y="{cy+5}" text-anchor="middle" class="c-mt">HR</text></g>'
    return s+'</svg>'
def map3(sx,dx,ks,hub,tiles=False):return _map3(sx,dx,ks,hub,False,tiles)+_map3(sx,dx,ks,hub,True,tiles)
def heads(a,b,k):return K(k,f'<span>{a}</span><span>{b}</span>','c3-hd')
OUT=[x+('o',) for x in _OUT];INC=[x+('i',) for x in _INC]
LEG=lambda k:K(k,'<span><i class="c-ds"></i>Mandi</span><span><i class="c-dr"></i>Ricevi</span>','c-leg')
N.append(('Io al centro: mando a sinistra','Al centro il reparto: a sinistra i file che manda, a destra quelli che riceve.',[300,900,1700,2900,4100,5300,6300],
 K(1,'<span>Le mie connessioni</span><span class="g-lv"><i></i>attive</span>','c-hd')+heads('Mando a','Ricevo da',2)
 +map3(OUT,INC,[3,4,5,6],2)+LEG(7)))
N.append(('Io al centro: ricevo a sinistra','Il flusso si legge da sinistra a destra: i file arrivano, il reparto li usa e ne manda altri.',[300,900,1700,2900,4100,5300,6300],
 K(1,'<span>Le mie connessioni</span><span class="g-lv"><i></i>attive</span>','c-hd')+heads('Ricevo da','Mando a',2)
 +map3(INC,OUT,[3,4,5,6],2)+LEG(7)))
N.append(('Io al centro, con i file','Ogni reparto mostra il tipo di file che scambia: Excel, PDF, Word.',[300,900,1700,2900,4100,5300,6300],
 K(1,'<span>Le mie connessioni</span><span class="g-lv"><i></i>attive</span>','c-hd')+heads('Ricevo da','Mando a',2)
 +map3(INC,OUT,[3,4,5,6],2,True)+K(7,'<span><b>2</b> in arrivo</span><span><b>2</b> in uscita</span>','c-cnt')))
N.append(('Io al centro, con le consegne','La mappa si collega e sotto compaiono i file consegnati, uno alla volta.',[300,900,1700,2900,4100,5300,6000,6700,7400,8100,9000],
 K(1,'<span>Le mie connessioni</span><span class="g-lv"><i></i>attive</span>','c-hd')+heads('Ricevo da','Mando a',2)
 +map3(INC,OUT,[3,4,5,6],2,True)
 +'<div class="c3-lg">'+''.join(K(7+j,f'<i class="c3-fi" style="background:{_FT[e]}">{e}</i><b>{w}</b><span>{"da " if d=="i" else "a "}{n}</span><em>✓</em>','c3-li') for j,(n,w,e,d) in enumerate(INC[:1]+OUT+INC[1:]))+'</div>'
 +K(11,'Quattro file scambiati oggi, in automatico','a-ok')))
CSS+="""
.acx .c3-hd{display:flex;justify-content:space-between;font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#93A396;padding:0 4px}
.acx .c3-map{width:100%;height:auto;display:block}.acx .c3-mm{display:none}
@media(max-width:700px){.acx .c3-md{display:none}.acx .c3-mm{display:block}.acx .c3-hd{display:none}}
.acx .c3-c{opacity:1!important;transform:none!important}
.acx .c3-ln{fill:none;stroke-width:2;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.1s cubic-bezier(.45,0,.2,1)}
.acx .c3-c.o .c3-ln{stroke:#8EFF01}.acx .c3-c.i .c3-ln{stroke:#EEF2EA;stroke-dashoffset:-1}.acx .c3-c.in .c3-ln{stroke-dashoffset:0}
.acx .c3-nd{fill:#18301F;stroke:#2C4A34;transition:stroke .6s .5s}
.acx .c3-c.o.in .c3-nd{stroke:rgba(142,255,1,.6)}.acx .c3-c.i.in .c3-nd{stroke:rgba(238,242,234,.55)}
.acx .c3-t1{font-size:14px;font-weight:600;fill:#93A396;transition:fill .5s .6s}.acx .c3-c.in .c3-t1{fill:#EEF2EA}
.acx .c3-t2{font-size:12.5px;font-weight:600;fill:#93A396;opacity:0;transition:opacity .5s .8s}.acx .c3-c.in .c3-t2{opacity:1}.acx .c3-c.o .c3-t2{fill:#C9F59A}
.acx .c3-mm .c3-t1{font-size:13.5px}.acx .c3-mm .c3-t2{font-size:12px}
.acx .c3-ft{font-size:8.5px;font-weight:700;fill:#fff;letter-spacing:.02em}.acx .c3-fs{font-size:7.5px}
.acx .c3-fk{offset-rotate:0deg;offset-distance:0%;opacity:0}
.acx .c3-c.in .c3-fk{animation:c2mv 2.8s cubic-bezier(.45,0,.55,1) infinite}
.acx .c3-c.in .c3-fk.r{animation-name:c2mvr}
.acx .c3-lg{display:flex;flex-direction:column;gap:6px}
.acx .c3-li{display:grid;grid-template-columns:30px auto 1fr auto;align-items:center;gap:10px;background:#18301F;border:1px solid #22402B;border-radius:12px;padding:7px 12px;font-size:13px}
.acx .c3-li span{color:#93A396;font-size:12px}.acx .c3-li em{font-style:normal;color:#8EFF01;font-weight:700}
.acx .c3-fi{display:grid;place-items:center;width:30px;height:22px;border-radius:5px;font-style:normal;font-size:8.5px;font-weight:700;color:#fff}
"""
ACV=[_ATT]+[{'n':n,'d':d,'ts':','.join(map(str,ts)),'h':h} for n,d,ts,h in N]
CSS+="""
.acx .c2-st{display:grid;flex:1}.acx .c2-st>div{grid-area:1/1;display:flex;flex-direction:column;gap:10px}
.acx .c2-sf{justify-content:center}
.acx .c2-f{display:flex;flex-direction:column;gap:8px;background:#0E1A12;border:1px solid #22402B;border-radius:16px;padding:14px}
.acx .c2-fh{display:flex;align-items:center;gap:10px;font-size:15px;padding-bottom:6px}
.acx .c2-fr{display:grid;grid-template-columns:64px 1fr;align-items:center;gap:10px;background:#18301F;border:1px solid #22402B;border-radius:12px;padding:10px 12px;min-height:44px}
.acx .c2-fr>span{font-size:12px;font-weight:600;color:#93A396}.acx .c2-fr p{margin:0;font-size:14px;min-height:1.2em}
.acx .c2-chip{justify-self:start;font-size:13px;font-weight:600;color:#C9F59A;border:1px solid rgba(142,255,1,.35);border-radius:99px;padding:4px 10px}
.acx .c2-map{width:100%;height:auto;display:block}.acx .c2-mm{display:none}
@media(max-width:700px){.acx .c2-map{display:none}.acx .c2-mm{display:block}}
.acx .c2-c{opacity:1!important;transform:none!important}
.acx .c2-bg{fill:none;stroke:#22402B;stroke-width:1.4;stroke-dasharray:3 4}
.acx .c2-ln{fill:none;stroke-width:2;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.1s cubic-bezier(.45,0,.2,1)}
.acx .c2-c.o .c2-ln{stroke:#8EFF01}.acx .c2-c.i .c2-ln{stroke:#EEF2EA;stroke-dashoffset:-1}
.acx .c2-c.in .c2-ln{stroke-dashoffset:0}
.acx .c2-nd{fill:#18301F;stroke:#2C4A34;transition:fill .6s,stroke .6s .5s}
.acx .c2-c.o.in .c2-nd{stroke:rgba(142,255,1,.6)}.acx .c2-c.i.in .c2-nd{stroke:rgba(238,242,234,.55)}
.acx .c2-t1{font-size:12.5px;font-weight:600;fill:#93A396;transition:fill .5s .6s}.acx .c2-c.in .c2-t1{fill:#EEF2EA}
.acx .c2-t2{font-size:10.5px;font-weight:600;fill:#93A396;opacity:0;transition:opacity .5s .8s}.acx .c2-c.in .c2-t2{opacity:1}.acx .c2-c.o .c2-t2{fill:#C9F59A}
.acx .c2-mm .c2-t1{font-size:14px}.acx .c2-mm .c2-t2{font-size:11.5px}
.acx .c2-pk{offset-rotate:0deg;offset-distance:0%;opacity:0}
.acx .c2-c.o .c2-pk{fill:#8EFF01}.acx .c2-c.i .c2-pk{fill:#EEF2EA}
.acx .c2-c.in .c2-pk{animation:c2mv 2.2s cubic-bezier(.45,0,.55,1) 1.1s infinite}.acx .c2-c.in .c2-pk2{animation-delay:2.2s}
.acx .c2-c.i.in .c2-pk{animation-name:c2mvr}
@keyframes c2mv{0%{offset-distance:0%;opacity:0}12%{opacity:1}88%{opacity:1}100%{offset-distance:100%;opacity:0}}
@keyframes c2mvr{0%{offset-distance:100%;opacity:0}12%{opacity:1}88%{opacity:1}100%{offset-distance:0%;opacity:0}}
.acx .c2-pr{display:grid;grid-template-columns:38px 1fr 38px;align-items:center;gap:10px 12px;background:#18301F;border:1px solid #22402B;border-radius:14px;padding:12px 14px}
.acx .c2-pr p{grid-column:1/-1;margin:0;display:flex;justify-content:space-between;gap:10px;font-size:13px;font-weight:600;color:#C8D2C9}
.acx .c2-pr p .a-st .d.on{opacity:1}.acx .c2-pr p .a-st .d{opacity:0;transition:opacity .4s .9s}
.acx .c2-tk{position:relative;height:30px;border-top:1.5px dashed #2C4A34;margin-top:15px}
.acx .c2-dc{position:absolute;top:-16px;left:0;transition:left 1.2s cubic-bezier(.6,0,.3,1)}
.acx .c2-dc .c-fi{width:24px;height:30px;font-size:7px;box-shadow:0 0 0 4px rgba(142,255,1,.12)}
.acx .c2-dc.on{left:calc(100% - 24px)}
.acx .c2-pr.inc .c2-dc{left:calc(100% - 24px)}.acx .c2-pr.inc .c2-dc.on{left:0}
"""


DEFV=12  # scelta di Fabio 24/12 16:19: Crea la connessione
