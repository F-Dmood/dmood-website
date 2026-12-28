# Come l'Intelligence incontra le persone (Fabio, 2026-12-23, dallo schema "Chi inizia / Canale / Lavoro della persona").
# Blocco in fondo alla sezione Dmood Intelligence, in tutti i layout. Solo i contenuti dello schema.
R=[("La persona chiede","Piattaforma, in futuro anche dentro Outlook","Analizza, prepara, approfondisce"),
   ("Il sistema cerca la persona","Avvisi, app companion","Decide e approva"),
   ("Il sistema lavora da solo","Automazioni, System-to-System","Supervisiona")]
HEAD=("Chi inizia","Canale","Lavoro della persona")
rows=''.join(f'<div class="cn-r rv"><span class="cn-n">0{i+1}</span><p class="cn-a">{a}</p><p class="cn-b"><small>{HEAD[1]}</small>{b}</p><p class="cn-c"><small>{HEAD[2]}</small>{c}</p></div>' for i,(a,b,c) in enumerate(R))
HTML=f'<div class="w cn"><div class="cn-h"><span></span><span>{HEAD[0]}</span><span>{HEAD[1]}</span><span>{HEAD[2]}</span></div>{rows}</div>'
CSS=r'''
.cn{margin-top:clamp(56px,6vw,96px)}
.w>.w.cn{width:auto!important;max-width:none!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}
.cn-h,.cn-r{display:grid;grid-template-columns:56px 1.25fr 1.25fr 1fr;gap:24px;align-items:baseline}
.cn-h{padding:0 0 14px;font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:rgba(238,242,234,.5);border-bottom:1px solid rgba(238,242,234,.14)}
.cn-r{padding:26px 0;border-bottom:1px solid rgba(238,242,234,.1)}
.cn-r p{margin:0}
.cn-n{font-size:13px;font-weight:500;color:#8EFF01;font-variant-numeric:tabular-nums}
.cn-a{font-size:clamp(20px,1.7vw,26px);font-weight:640;letter-spacing:-.02em;line-height:1.15;color:#EEF2EA}
.cn-b,.cn-c{font-size:16px;line-height:1.4;color:rgba(238,242,234,.62)}
.cn-c{color:#EEF2EA}
.cn-r small{display:none}
@media(max-width:860px){.cn-h{display:none}
 .cn-r{grid-template-columns:1fr 1fr;gap:10px 16px;padding:22px 0}
 .cn-n{grid-column:1/-1}.cn-a{grid-column:1/-1;font-size:21px;margin-bottom:6px}
 .cn-r small{display:block;font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:rgba(238,242,234,.42);margin-bottom:4px}
 .cn-b,.cn-c{font-size:15px}
 .cn-r:first-of-type{border-top:1px solid rgba(238,242,234,.14)}}
'''
