# 10 animazioni di AI Connect (Fabio, 2026-12-14) nello stile di My Agent (sequenza chat) e AI Flow (regola scritta).
# Motore generico: .acx con data-ts (istanti dei passi, ms). Figli: data-k=N appare al passo N, data-on=N prende .on, data-x=N sparisce; .a-ty digita data-txt.
import json
def K(k,html,cls='',on=None,x=None,tag='div',extra=''):
    a=f' data-k="{k}"'+(f' data-on="{on}"' if on else '')+(f' data-x="{x}"' if x else '')
    return f'<{tag} class="{cls}"{a}{extra}>{html}</{tag}>'
P=lambda d:f'<span class="a-p">{d}</span>'
ST=lambda a,b:f'<em class="a-st"><span class="w">{a}</span><span class="d">{b}</span></em>'
def row(k,dept,txt,on=None,st=None):
    return K(k,P(dept)+f'<b>{txt}</b>'+(ST(*st) if st else ''),'a-row',on=on)
TY=lambda k,txt,cls='a-msg':K(k,'',cls+' a-ty',extra=f' data-txt="{txt}"')
H=lambda k,t:K(k,t,'a-h',tag='p')
V=[]
# 1 passaggio di consegne
V.append(('Passaggio di consegne','Un evento in un reparto attiva in automatico i passaggi negli altri.',[700,1700,2600,3500,4400,5300,6400],
 H(1,'Ordine Gamma Srl')+K(1,P('Commerciale')+'<b>Offerta approvata</b><i class="a-dot"></i>','a-row a-ev')
 +K(2,'AI Connect avvisa i reparti coinvolti','a-lnk',tag='p')
 +row(3,'Legale','Contratto preparato',4,('In corso','✓ Pronto'))
 +row(4,'Amministrazione','Anagrafica cliente creata',5,('In corso','✓ Fatto'))
 +row(5,'Operations','Kickoff pianificato giovedì',6,('In corso','✓ In calendario'))
 +K(7,'Nessun passaggio perso tra i reparti','a-ok')))
# 2 email -> azioni
V.append(("Dall'email all'azione",'Una richiesta via email diventa azioni coordinate in tre reparti.',[600,800,3600,4400,5200,6000,7000],
 K(1,'<div class="a-mh"><b>Gamma Srl</b><span>09:12</span></div><p class="a-sub">Anticipo della consegna</p><p class="a-ty" data-txt="Buongiorno, possiamo anticipare la consegna dell\'ordine 4821 al 12 marzo?"></p>','a-mail')
 +K(3,'Impatto su tre reparti','a-lnk',tag='p')
 +row(4,'Logistica','Consegna spostata al 12 marzo',5,('Da fare','✓ Fatto'))
 +row(5,'Produzione','Lotto anticipato di due giorni',6,('Da fare','✓ Fatto'))
 +row(6,'Commerciale','Risposta al cliente pronta',7,('Da fare','✓ Pronta'))))
# 3 riunione spostata
V.append(('Riunione spostata','Un cambio di calendario ripianifica le attività che ne dipendono.',[600,1900,2800,3700,4600,5500,6600],
 H(1,'Calendario · Direzione')+K(1,'<b>Riunione di budget</b><span class="a-sw"><s>martedì 10:00</s><i>giovedì 15:00</i></span>','a-row a-cal',on=2)
 +K(3,'Attività collegate ripianificate','a-lnk',tag='p')
 +K(4,P('Amministrazione')+'<b>Report costi</b><span class="a-sw"><s>lun</s><i>mer</i></span>','a-row',on=5)
 +K(5,P('Commerciale')+'<b>Previsioni di vendita</b><span class="a-sw"><s>lun</s><i>mer</i></span>','a-row',on=6)
 +K(6,P('Risorse umane')+'<b>Piano assunzioni</b><span class="a-sw"><s>mar</s><i>gio</i></span>','a-row',on=7)
 +K(7,'Tre reparti avvisati, nessuna scadenza saltata','a-ok')))
# 4 dalla riunione ai compiti
V.append(('Dalla riunione ai compiti','Dal verbale di una riunione nascono compiti assegnati ai reparti, con le scadenze.',[600,1300,2000,2700,3700,4500,5300,6300],
 K(1,'<p class="a-dt">Verbale · Progetto Alfa</p><i class="a-ln" style="--w:92%"></i><i class="a-ln" style="--w:78%"></i><i class="a-ln" style="--w:86%"></i><i class="a-ln" style="--w:60%"></i>','a-doc')
 +K(4,'3 compiti estratti e assegnati','a-lnk',tag='p')
 +K(5,P('IT')+'<b>Accessi per il fornitore</b><span class="a-dd">entro lun</span>','a-row')
 +K(6,P('Legale')+'<b>Revisione NDA</b><span class="a-dd">entro mer</span>','a-row')
 +K(7,P('Acquisti')+'<b>Ordine licenze</b><span class="a-dd">entro ven</span>','a-row')
 +K(8,'Scadenze inserite nei calendari','a-ok')))
# 5 a che punto e'
V.append(('A che punto è?','Una domanda in chat, una risposta che unisce lo stato di tre reparti.',[500,2600,3400,4100,4800,5800,6800,7600],
 '<p class="a-tm">10:24</p>'+TY(1,"A che punto è l'ordine di Gamma Srl?")
 +K(2,'Ho verificato con tre reparti:','a-ag')
 +K(3,P('Produzione')+'<b>Completata</b>','a-row a-sm')+K(4,P('Logistica')+'<b>Consegna giovedì</b>','a-row a-sm')+K(5,P('Amministrazione')+'<b>Fattura pronta</b>','a-row a-sm')
 +K(6,'Nessun blocco. Aggiorno il cliente?','a-ag')+K(7,'Sì, grazie.','a-msg')+K(8,'Fatto, conferma inviata.','a-ag')))
# 6 criticita' anticipata
V.append(('Criticità anticipata','Un ritardo a monte viene visto prima che fermi il processo, con il piano già pronto.',[600,1600,2400,3200,4300,5100,5900,6900],
 K(1,'<span class="a-wn">!</span><div><b>Fornitore Beta: ritardo di 3 giorni</b><span>rilevato dalla conferma d\'ordine</span></div>','a-al')
 +H(2,'Effetti previsti')+K(2,P('Produzione')+'<b>Linea 2 ferma mercoledì</b>','a-row a-rk')+K(3,P('Clienti')+'<b>Consegna Gamma a rischio</b>','a-row a-rk')
 +H(4,'Piano proposto e avviato')+row(5,'Acquisti','Ordine ponte a Delta Spa',6,('','✓'))+row(6,'Commerciale','Cliente informato',7,('','✓'))
 +K(8,'Consegna confermata al 12 marzo','a-ok')))
# 7 bacheca tra reparti
V.append(('Bacheca tra reparti','La pratica passa da un reparto all\'altro da sola, ogni passaggio registrato.',[600,1800,3400,5000,6200],
 '<div class="a-kb" data-k="1"><div><p>Commerciale</p></div><div><p>Legale</p></div><div><p>Amministrazione</p></div><div class="a-card"><b>Contratto Gamma</b><span>4.200 € · 12 mesi</span></div></div>'
 +K(2,'<span>09:02</span>Offerta firmata, pratica al Legale','a-lg')+K(3,'<span>09:40</span>Contratto verificato, pratica ad Amministrazione','a-lg')+K(4,'<span>10:05</span>Fattura di acconto emessa','a-lg')
 +K(5,'Tre passaggi, nessuna email di sollecito','a-ok')))
# 8 punto del mattino
V.append(('Il punto del mattino','Ogni mattina la sintesi di ciò che è passato tra i reparti e di ciò che serve oggi.',[500,1500,2400,3300,4200,5200],
 K(1,'<span class="a-big">08:30</span><span>Tra i reparti oggi</span>','a-ck')
 +K(2,'<b>5</b><span>passaggi completati stanotte</span>','a-nm')+K(3,'<b>1</b><span>blocco risolto: firma del contratto Beta</span>','a-nm')+K(4,'<b>3</b><span>scadenze nei prossimi due giorni</span>','a-nm')
 +K(5,'Sintesi inviata ai responsabili','a-ok')))
# 9 processo che non si ferma
V.append(('Il processo non si ferma','Un passaggio fermo viene sbloccato: responsabile individuato e sollecito inviato.',[500,1300,2100,3000,4200,5200,6200,7200],
 '<div class="a-stp" data-k="1"><span data-on="2">Ordine</span><span data-on="3">Contratto</span><span class="a-hold" data-on="7">Fattura</span><span data-on="8">Consegna</span></div>'
 +K(4,'<span class="a-wn">!</span><div><b>Fattura ferma da 2 giorni</b><span>nessun responsabile assegnato</span></div>','a-al')
 +row(5,'Amministrazione','Responsabile individuato',6,('','✓'))+row(6,'AI Connect','Sollecito inviato con i dati dell\'ordine',7,('','✓'))
 +K(8,'Processo ripartito, consegna nei tempi','a-ok')))
# 10 domanda tra reparti
V.append(('Domanda tra reparti','Un reparto chiede, AI Connect trova la risposta nei documenti di un altro.',[500,2700,3600,4600,6900,7800],
 '<p class="a-tm">Legale · 11:05</p>'+TY(1,'Qual è il termine di pagamento concordato con Gamma?')
 +K(2,'Nel contratto quadro: 60 giorni data fattura.','a-ag')
 +K(3,'<i class="a-dpi"></i><div><b>Contratto quadro Gamma.pdf</b><span>Amministrazione · art. 7</span></div>','a-src')
 +TY(4,'E la penale per ritardata consegna?')+K(5,'Lo 0,5% per settimana, art. 9.','a-ag')
 +K(6,'Risposte trovate senza interrompere nessuno','a-ok')))
CSS='''
.scr.acx{display:flex;flex-direction:column;gap:10px;overflow:hidden;position:relative}
.acx [data-k]{opacity:0;transform:translateY(10px);transition:opacity .6s cubic-bezier(.2,.7,.2,1),transform .6s cubic-bezier(.2,.7,.2,1)}
.acx [data-k].in{opacity:1;transform:none}
.acx .gone{display:none!important}
.acx.out>*{opacity:0!important;transition:opacity .5s!important}
.acx .a-h{margin:4px 0 0;font-size:12px;font-weight:600;color:#93A396}
.acx .a-row{display:flex;align-items:center;gap:10px;background:#18301F;border:1px solid #22402B;border-radius:12px;padding:10px 12px;font-size:14px;color:#EEF2EA}
.acx .a-row b{font-weight:500;flex:1 1 0%!important;min-width:0}.acx .a-row>em{flex:none!important;justify-items:end;text-align:right}
.acx .a-p{flex:none;font-size:11px;font-weight:700;padding:3px 9px;border-radius:99px;background:#22402B;color:#A3B5A6}
.acx .a-st{font-family:inherit;letter-spacing:0;font-style:normal;font-size:12px;font-weight:600;display:grid;white-space:nowrap}.acx .a-st>span{grid-area:1/1;transition:opacity .4s}
.acx .a-st .w{color:#93A396}.acx .a-st .d{opacity:0;color:#C9F59A}.acx .on .a-st .w{opacity:0}.acx .on .a-st .d{opacity:1}
.acx .a-row.on{border-color:rgba(142,255,1,.35)}
.acx .a-ev{border-color:#8EFF01;box-shadow:0 0 0 1px #8EFF01}
.acx .a-dot{width:8px;height:8px;border-radius:50%;background:#8EFF01;box-shadow:0 0 0 4px rgba(142,255,1,.15)}
.acx .a-lnk{margin:2px 0;font-size:12px;font-weight:600;color:#C9F59A;display:flex;align-items:center;gap:8px}.acx .a-lnk::before{content:"";width:14px;height:1px;background:#8EFF01}
.acx .a-ok{margin-top:auto;display:flex;align-items:center;gap:10px;font-size:13px;font-weight:600;color:#EEF2EA;border-top:1px solid #22402B;padding-top:14px}.acx .a-ok::before{content:"✓";display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#8EFF01;color:#0E1A12;font-size:12px;font-weight:800}
.acx .a-mail{background:#0E1A12;border:1px solid #22402B;border-radius:16px;padding:14px 16px}
.acx .a-mh{display:flex;justify-content:space-between;font-size:14px}.acx .a-mh span{font-size:12px;color:#93A396}
.acx .a-sub{margin:4px 0 8px;font-size:12px;font-weight:600;color:#93A396}
.acx p.a-ty{margin:0;font-size:15px;line-height:1.45;min-height:44px}
.acx .a-sw{display:grid;font-size:12px;font-weight:600;white-space:nowrap;text-align:right}.acx .a-sw>*{grid-area:1/1;transition:opacity .4s}
.acx .a-sw s{color:#93A396}.acx .a-sw i{font-style:normal;color:#C9F59A;opacity:0}.acx .on .a-sw s{opacity:0}.acx .on .a-sw i{opacity:1}
.acx .a-cal{background:#0E1A12}
.acx .a-doc{background:#EEF2EA;border-radius:10px;padding:14px 16px;display:flex;flex-direction:column;gap:8px;color:#0E1A12}
.acx .a-dt{margin:0 0 4px;font-size:13px;font-weight:700}.acx .a-ln{display:block;height:6px;border-radius:3px;background:#C8D2C9;width:var(--w)}
.acx .a-dd{font-size:12px;font-weight:600;color:#C9F59A;white-space:nowrap}
.acx .a-tm{margin:0;text-align:center;font-size:12px;font-weight:600;color:#93A396}
.acx .a-msg{align-self:flex-end;background:#8EFF01;color:#0E1A12;padding:10px 14px;border-radius:14px 14px 4px 14px;max-width:85%;font-size:14px;font-weight:500;min-height:1em}
.acx .a-ag{align-self:flex-start;background:#18301F;border:1px solid #22402B;color:#EEF2EA;padding:10px 14px;border-radius:14px 14px 14px 4px;max-width:85%;font-size:14px;font-weight:500}
.acx .a-sm{padding:8px 12px;font-size:13px;margin-left:8px}
.acx .a-al{display:flex;gap:12px;align-items:center;background:#0E1A12;border:1px solid rgba(201,245,154,.5);border-radius:14px;padding:12px 14px}
.acx .a-al b{display:block;font-size:14px}.acx .a-al span{font-size:12px;color:#93A396}
.acx .a-wn{flex:none;display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:#C9F59A;color:#0E1A12;font-weight:800;font-size:14px}
.acx .a-rk b{color:#C8D2C9}
.acx .a-kb{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;min-height:150px}
.acx .a-kb>div:not(.a-card){background:#0E1A12;border:1px solid #22402B;border-radius:12px;padding:10px}
.acx .a-kb p{margin:0;font-size:11px;font-weight:700;color:#93A396;text-transform:uppercase;letter-spacing:.05em}
.acx .a-card{position:absolute;top:38px;left:6px;width:calc((100% - 16px)/3 - 12px);background:#18301F;border:1px solid #8EFF01;border-radius:10px;padding:10px;display:flex;flex-direction:column;gap:4px;transition:left .9s cubic-bezier(.2,.7,.2,1)}
.acx .a-card b{font-size:13px}.acx .a-card span{font-size:11px;color:#93A396}
.acx.s2 .a-card{left:calc((100% - 16px)/3 + 14px)}.acx.s3 .a-card{left:calc((100% - 16px)/3*2 + 22px)}
.acx .a-lg{font-size:13px;color:#C8D2C9;display:flex;gap:10px}.acx .a-lg span{color:#93A396;font-variant-numeric:tabular-nums}
.acx .a-ck{display:flex;flex-direction:column;align-items:center;padding:8px 0 6px}.acx .a-big{font-size:clamp(52px,5vw,72px);font-weight:600;letter-spacing:-.05em;line-height:1}.acx .a-ck>span:last-child{font-size:13px;font-weight:600;color:#93A396;margin-top:6px}
.acx .a-nm{display:flex;align-items:baseline;gap:12px;background:#18301F;border:1px solid #22402B;border-radius:12px;padding:10px 14px}.acx .a-nm b{font-size:26px;font-weight:600;color:#8EFF01;letter-spacing:-.03em;min-width:22px}.acx .a-nm span{font-size:14px}
.acx .a-stp{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.acx .a-stp span{font-size:12px;font-weight:600;text-align:center;padding:8px 4px;border-radius:10px;background:#0E1A12;border:1px solid #22402B;color:#93A396;transition:all .5s}
.acx .a-stp span.on{background:#8EFF01;border-color:#8EFF01;color:#0E1A12}
.acx.s4 .a-hold:not(.on){border-color:#C9F59A;color:#C9F59A;animation:apz 1.2s ease-in-out infinite}@keyframes apz{50%{opacity:.45}}
.acx .a-src{display:flex;gap:12px;align-items:center;margin-left:8px}
.acx .a-dpi{width:34px;height:44px;border-radius:4px;background:#EEF2EA;flex:none}
.acx .a-src b{display:block;font-size:13px}.acx .a-src span{font-size:12px;color:#93A396}

.acx .a-row>:is(.a-st,.a-sw,.a-dd),.acx .a-ev .a-dot{margin-left:auto}
.acx .a-wn{color:#0E1A12!important;line-height:1}
@media(max-width:700px){.acx .a-kb{min-height:170px}.acx .a-kb p{font-size:9px;letter-spacing:0;overflow:hidden;text-overflow:ellipsis}.acx .a-card{padding:8px}.acx .a-card b{font-size:12px}.acx .a-row{font-size:13px;gap:8px}}
'''
JS='''(function(){var mo=!matchMedia('(prefers-reduced-motion: reduce)').matches,AC=window.ACV;
function typ(e){var t=e.getAttribute('data-txt'),n=0;e.textContent='';(function k(){e.textContent=t.slice(0,++n);if(n<t.length)e._t=setTimeout(k,32)})()}
function run(el){(el._T||[]).forEach(clearTimeout);el._T=[];var ts=el.getAttribute('data-ts').split(',').map(Number);
 el.className=el.className.replace(/\\s*\\b(out|s\\d+)\\b/g,'');el.querySelectorAll('.in,.on,.gone').forEach(function(x){x.classList.remove('in','on','gone')});
 el.querySelectorAll('.a-ty').forEach(function(x){clearTimeout(x._t);x.textContent=''});
 function step(n){el.classList.add('s'+n);el.querySelectorAll('[data-k="'+n+'"]').forEach(function(x){x.classList.add('in');if(x.classList.contains('a-ty'))typ(x);x.querySelectorAll('.a-ty').forEach(typ)});
  el.querySelectorAll('[data-on="'+n+'"]').forEach(function(x){x.classList.add('on')});el.querySelectorAll('[data-x="'+n+'"]').forEach(function(x){x.classList.add('gone')})}
 if(!mo){ts.forEach(function(_,i){step(i+1)});el.querySelectorAll('.a-ty').forEach(function(x){x.textContent=x.getAttribute('data-txt')});return}
 ts.forEach(function(t,i){el._T.push(setTimeout(function(){step(i+1)},t))});var end=ts[ts.length-1];
 el._T.push(setTimeout(function(){el.classList.add('out')},end+4500));el._T.push(setTimeout(function(){run(el)},end+5200))}
window.acSet=function(v){var d=AC[v-1];if(!d)return;document.querySelectorAll('.scr.acx').forEach(function(el){el.setAttribute('data-v',v);el.setAttribute('data-ts',d.ts);el.innerHTML=d.h;el._r=function(){run(el)};run(el)})};
acSet(+(document.querySelector('.scr.acx')||{getAttribute:function(){return 1}}).getAttribute('data-v')||1)})();
'''
ACV=[{'n':n,'d':d,'ts':','.join(map(str,ts)),'h':h} for n,d,ts,h in V]
