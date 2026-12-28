# Banner e preferenze cookie (Fabio 2026-12-25: «dal sito attuale»). developermood.com non ha pagine di privacy/cookie policy:
# ha solo il banner con 4 categorie (Essenziali, Analytics, Marketing, Funzionali) e «Gestisci Cookie» nel footer.
# Stesse categorie, testi resi impersonali. Scelta in localStorage 'dm-cookie'. Classi ck-*.
CAT=[('ess','Essenziali','Necessari per il funzionamento del sito.',True),('ana','Analytics','Permettono di capire come viene utilizzato il sito.',False),
('mkt','Marketing','Permettono di mostrare contenuti pertinenti.',False),('fun','Funzionali','Migliorano le funzionalità del sito.',False)]
def apply_ck(h):
    rows=''.join(f'<label class="ck-row"><span><b>{n}</b><small>{d}</small></span>'+('<em>Sempre attivi</em>' if on else f'<input type="checkbox" data-c="{k}"><i class="ck-sw"></i>')+'</label>' for k,n,d,on in CAT)
    box=('<div class="ck" id="ck" role="dialog" aria-label="Preferenze cookie" hidden><p class="ck-t">Cookie</p>'
      '<p class="ck-d">Il sito utilizza cookie per garantirne il funzionamento e migliorare l’esperienza di navigazione. È possibile scegliere quali categorie accettare.</p>'
      f'<div class="ck-p" hidden>{rows}</div>'
      '<div class="ck-a"><button type="button" class="ck-b ck-y" data-a="all">Accetta tutti</button><button type="button" class="ck-b" data-a="ess">Solo essenziali</button>'
      '<button type="button" class="ck-b ck-l" data-a="cus">Personalizza</button><button type="button" class="ck-b ck-y" data-a="save" hidden>Salva preferenze</button></div></div>')
    css='''<style>.ck{position:fixed;left:24px;bottom:88px;z-index:2147483000;width:min(420px,calc(100vw - 32px));background:#16181A;color:#EEF2EA;border:1px solid rgba(238,242,234,.12);border-radius:22px;padding:22px 22px 18px;box-shadow:0 24px 60px rgba(0,0,0,.45);font-family:inherit}
.ck[hidden]{display:none}.ck-t{margin:0 0 8px;font-size:17px;font-weight:600;letter-spacing:-.01em}.ck-d{margin:0 0 16px;font-size:14px;line-height:1.5;color:#A3A6A1}
.ck-p{display:flex;flex-direction:column;margin:0 0 16px;border-top:1px solid rgba(238,242,234,.1)}.ck-p[hidden]{display:none}
.ck-row{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:12px 0;border-bottom:1px solid rgba(238,242,234,.1);cursor:pointer;position:relative}
.ck-row b{display:block;font-size:14px;font-weight:600}.ck-row small{display:block;font-size:12.5px;color:#8A8C88;margin-top:2px}.ck-row em{font-family:inherit!important;font-style:normal!important;font-weight:600;font-size:12px;color:#8EFF01;white-space:nowrap}
.ck-row input{position:absolute;opacity:0;pointer-events:none}.ck-sw{flex:none;width:38px;height:22px;border-radius:99px;background:#2A2D30;position:relative;transition:background .25s}
.ck-sw::after{content:"";position:absolute;top:3px;left:3px;width:16px;height:16px;border-radius:50%;background:#EEF2EA;transition:transform .25s}
.ck-row input:checked+.ck-sw{background:#8EFF01}.ck-row input:checked+.ck-sw::after{transform:translateX(16px);background:#121314}
.ck-a{display:flex;flex-wrap:wrap;gap:8px}.ck-b{font:inherit;font-size:14px;font-weight:600;border-radius:99px;padding:10px 16px;border:1px solid rgba(238,242,234,.2);background:transparent;color:#EEF2EA;cursor:pointer}
.ck-b[hidden]{display:none}.ck-y{background:#8EFF01;border-color:#8EFF01;color:#121314}.ck-l{border-color:transparent;text-decoration:underline;text-underline-offset:3px;padding-left:6px;padding-right:6px}
@media(max-width:700px){.ck{left:16px;bottom:76px;padding:18px}}</style>'''
    js='''<script>(function(){var K='dm-cookie',ck=document.getElementById('ck');if(!ck)return;var P=ck.querySelector('.ck-p'),sv=ck.querySelector('[data-a=save]'),cu=ck.querySelector('[data-a=cus]');
function get(){try{return JSON.parse(localStorage.getItem(K)||'null')}catch(e){return null}}
function open(det){var s=get()||{};ck.querySelectorAll('input[data-c]').forEach(function(i){i.checked=!!s[i.dataset.c]});P.hidden=!det;sv.hidden=!det;cu.hidden=!!det;ck.hidden=false}
function save(s){s.ess=true;s.t=Date.now();try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}ck.hidden=true}
ck.addEventListener('click',function(e){var b=e.target.closest('[data-a]');if(!b)return;var a=b.dataset.a;
 if(a=='all')save({ana:true,mkt:true,fun:true});else if(a=='ess')save({ana:false,mkt:false,fun:false});else if(a=='cus'){P.hidden=false;sv.hidden=false;cu.hidden=true}
 else if(a=='save'){var s={};ck.querySelectorAll('input[data-c]').forEach(function(i){s[i.dataset.c]=i.checked});save(s)}});
document.addEventListener('click',function(e){var o=e.target.closest('.ck-open');if(!o)return;e.preventDefault();open(true)});
if(!get())setTimeout(function(){open(false)},1200);})();</script>'''
    return h.replace('</body>',css+box+js+'</body>',1)
