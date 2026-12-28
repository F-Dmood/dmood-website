# Dmood Intelligence, schermate brevi (Fabio 27/12 09:08): le animazioni di My Agent / AI Connect sono troppo lunghe,
# si rischia di vedere il componente vuoto. Una schermata per componente che si forma in ~1,5 s quando la card entra
# (numeri che salgono, grafico che si disegna, righe che compaiono) e poi resta ferma e completa.
# Tre prove come alt 4-6 dello slot intelligence (copie della 3 con le sole schermate cambiate). Classi sx-*.
import re,json
def end(h,i):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[i:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0:return i+t.end()
def bars(vals,cls='sx-bars'):
    m=max(vals);return f'<div class="{cls}">'+''.join(f'<i style="--h:{v/m*100:.0f}%;--d:{k*.06:.2f}s"></i>' for k,v in enumerate(vals))+'</div>'
def line(pts,area=True,cls='',w=600,h=150):
    m=max(pts);n=len(pts)-1;P=[(k*w/n,h-8-(v/m)*(h-24)) for k,v in enumerate(pts)]
    d='M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in P)
    a=f'<path class="sx-ar" d="{d} L{w},{h} L0,{h} Z"/>' if area else ''
    return f'<svg class="sx-ln {cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="none">{a}<path class="sx-lp" pathLength="1" d="{d}"/></svg>'
def ring(p):
    return f'<svg class="sx-rg" viewBox="0 0 120 120"><circle cx="60" cy="60" r="52" class="sx-rb"/><circle cx="60" cy="60" r="52" class="sx-rf" pathLength="100" style="--p:{p}"/></svg>'
def hd(t,live=None):
    return f'<div class="sx-hd"><span>{t}</span>'+(f'<span class="sx-lv"><i></i>{live}</span>' if live else '')+'</div>'
def big(n,suf,lab,fmt=''):
    return f'<div class="sx-big"><b><b data-n="{n}" data-f="{fmt}">0</b>{suf}</b><span>{lab}</span></div>'
def rows(R,k0=0):
    return '<div class="sx-rows">'+''.join(f'<div class="sx-r" style="--d:{.5+(k0+k)*.12:.2f}s">'+''.join(f'<span class="sx-c{j}">{c}</span>' for j,c in enumerate(r))+'</div>' for k,r in enumerate(R))+'</div>'
OK='<b class="sx-ok">✓</b>'
A={ # numero, grafico e righe
 0:hd('My Agent · stanotte','attivo')+big(212,'','ordini verificati nell’ERP')+bars([2,5,9,14,20,26,31,35],'sx-bars sx-b8')+'<div class="sx-ax"><span>19:00</span><span>23:00</span><span>03:00</span><span>07:00</span></div>'+rows([(OK,'6 ritardi individuati'),(OK,'6 solleciti preparati'),(OK,'Report pronto alle 07:55')]),
 1:hd('AI Flow · ultimi 7 giorni','attivi')+big(14,'','flow attivi')+bars([42,51,47,63,58,71,66],'sx-bars sx-b7')+'<div class="sx-ax"><span>Lun</span><span>Mer</span><span>Ven</span><span>Dom</span></div>'+rows([('Fatture scadute','3 trovate','Amministrazione'),('Ordini in ritardo','6 trovati','Acquisti'),('Contratti in scadenza','2 trovati','Legale')]),
 2:hd('AI Connect · questa settimana')+big(38,'','informazioni scambiate tra dipartimenti')+rows([('HR','→','Salute e sicurezza','ogni lunedì'),('HR','→','Amministrazione','ogni mese'),('Commerciale','→','Legale','al bisogno'),('Acquisti','→','Contabilità','ogni giorno')]),
 3:hd('Utilizzo dell’AI · 2026','live')+'<div class="sx-kp">'+big(1760,' €','costo mensile','k')+big(78,'%','adozione')+'</div>'+line([8,12,15,22,30,37,45,52,58,66,72,78])+'<div class="sx-ax"><span>Gen</span><span>Apr</span><span>Lug</span><span>Dic</span></div>'+rows([('09:02','Commerciale','Offerta Gamma','0,04 €'),('09:05','Legale','Revisione NDA','0,01 €'),('09:11','HR','Annuncio posizione','0,03 €')]),
}
B={ # un numero e un grafico, niente righe
 0:hd('My Agent · 07:00','attivo')+'<div class="sx-rgw">'+ring(100)+'<div class="sx-rgt"><b><b data-n="23">0</b></b><span>attività completate<br>durante la notte</span></div></div>'+'<p class="sx-note">Report ordini in ritardo pronto per la revisione.</p>',
 1:hd('AI Flow · questo mese')+big(1248,'','controlli eseguiti','k')+bars([30,34,29,41,38,45,52,48,55,61,58,66,63,70],'sx-bars sx-b14 sx-tall'),
 2:hd('AI Connect · questa settimana')+big(38,'','informazioni scambiate')+'<div class="sx-hb">'+''.join(f'<div class="sx-hr" style="--w:{w}%;--d:{.3+k*.1:.1f}s"><span>{n}</span><i></i><b>{v}</b></div>' for k,(n,v,w) in enumerate([('HR',14,100),('Amministrazione',11,79),('Legale',7,50),('Commerciale',6,43)]))+'</div>',
 3:hd('Adozione dell’AI · 2026','live')+big(78,'%','delle persone usa l’AI ogni settimana')+line([8,12,15,22,30,37,45,52,58,66,72,78],cls='sx-tall')+'<div class="sx-ax"><span>Gen</span><span>Apr</span><span>Lug</span><span>Dic</span></div>',
}
C={ # elenco con un numero piccolo in testa
 0:hd('My Agent · stanotte','attivo')+'<p class="sx-lead"><b data-n="212">0</b> ordini verificati</p>'+rows([(OK,'Ordini verificati nell’ERP','212'),(OK,'Ritardi individuati','6'),(OK,'Solleciti preparati','6'),(OK,'Report ordini in ritardo','PDF')]),
 1:hd('AI Flow','attivi')+'<p class="sx-lead"><b data-n="14">0</b> flow attivi</p>'+rows([('Quando','Fattura scaduta da 15 giorni','Avvisa Amministrazione'),('Quando','Ordine in ritardo','Prepara sollecito'),('Quando','Contratto in scadenza','Avvisa Legale'),('Quando','Nuovo neoassunto','Avvisa Sicurezza')]),
 2:hd('AI Connect')+'<p class="sx-lead"><b data-n="38">0</b> scambi questa settimana</p>'+rows([('HR','→','Salute e sicurezza'),('HR','→','Amministrazione'),('Commerciale','→','Legale'),('Acquisti','→','Contabilità')]),
 3:hd('Registro di utilizzo','oggi')+'<p class="sx-lead"><b data-n="1760" data-f="k">0</b> € questo mese</p>'+rows([('09:02','Commerciale','Offerta Gamma','Claude'),('09:05','Legale','Revisione NDA','Interno'),('09:11','HR','Annuncio posizione','ChatGPT'),('09:14','Operations','Piano consegne','Gemini')]),
}
BELL='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 3a6 6 0 0 0-6 6v3.6L4.3 16a1 1 0 0 0 .9 1.5h13.6a1 1 0 0 0 .9-1.5L18 12.6V9a6 6 0 0 0-6-6Zm-2.2 16a2.3 2.3 0 0 0 4.4 0Z"/></svg>'
def fb(t,c):return f'<i class="sx-fb" style="--c:{c}">{t}</i>'
D={ # Fabio 09:13: ognuno il suo contenuto, stesse misure; immagine che si anima, non animazione
 0:hd('My Agent','attivo')+'<div class="sx-clk"><b data-clock="1140-1860">19:00</b><span><b data-n="23">0</b> attività completate stanotte</span></div>'
   +rows([('03:12',OK,'212 ordini verificati nell’ERP'),('04:40',OK,'6 ritardi individuati'),('05:15',OK,'6 bozze di sollecito preparate'),('07:00','<i class="sx-pdf">PDF</i>','Report ordini in ritardo')]),
 1:hd('Nuovo evento')+'<div class="sx-ev"><div class="sx-f" style="--d:.15s"><span>Quando</span><b>Fattura passiva scaduta da 15 giorni</b></div><div class="sx-f" style="--d:.3s"><span>Controllo</span><b>Ogni mattina · 08:00</b></div><div class="sx-f" style="--d:.45s"><span>Notifica</span><b>Amministrazione</b><em>Email</em><em>Teams</em></div><div class="sx-tg" style="--d:.7s"><i></i><b>Evento attivo</b></div></div>'
   +f'<div class="sx-nt"><span class="sx-bl">{BELL}</span><div><p class="sx-nh">Notifica · 08:00</p><b>3 fatture passive scadute da 15 giorni</b><span>Inviata ad Amministrazione</span></div></div>',
 2:hd('AI Connect · HR')+'<div class="sx-cn"><div class="sx-me">HR</div><svg class="sx-cl" viewBox="0 0 100 300" preserveAspectRatio="none"><path pathLength="1" d="M0,150 C50,150 50,50 100,50"/><path pathLength="1" d="M0,150 L100,150"/><path pathLength="1" class="sx-in" d="M0,150 C50,150 50,250 100,250"/></svg><div class="sx-dp">'
   +''.join(f'<div class="sx-dc" style="--d:{.5+k*.15:.2f}s">{fb(t,c)}<div><b>{n}</b><span>{w}</span></div><i class="sx-dir">{a}</i></div>' for k,(t,c,n,w,a) in enumerate([('XLS','#1D6F42','Salute e sicurezza','Neoassunti · ogni lunedì','↗'),('PDF','#C8402F','Amministrazione','Cedolini · ogni mese','↗'),('DOC','#2B5797','Legale','Contratti · al bisogno','↙')]))+'</div></div>'
   +'<div class="sx-leg"><span><b data-n="2">0</b> in uscita</span><span><b data-n="1">0</b> in entrata</span></div>',
 3:A[3],
}
SETS=[('Schermate brevi, una per componente',D,'sxd')]
def apply_intel2(h):
    s=h.index('<div class="slot" data-s="intelligence"');a=h.index('<div class="alt on" data-a="3"',s);b=end(h,a);src=h[a:b]
    out=''
    for k,(nm,S,cls) in enumerate(SETS):
        x=src.replace('<div class="alt on" data-a="3"',f'<div class="alt" data-a="{4+k}"',1)
        for j in range(4):
            i=x.index(f'<article class="cd rv k{j}"');m=x.index('<div class="scr',i);e=end(x,m)
            x=x[:m]+f'<div class="scr scx {cls}" data-j="{j}">{S[j]}</div>'+x[e:]
        out+=x
    h=h[:b]+out+h[b:]
    i=h.index('META=')+5;d,kk=json.JSONDecoder().raw_decode(h[i:])
    nm=d['intelligence']['a'];nm+=['']*(3-len(nm));del nm[3:];nm+=[n for n,_,_ in SETS]
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+kk:]
    return h.replace('</body>','<style>'+CSS+'</style><script>'+JS+'</script></body>',1)
JS=r'''(function(){function fmt(v,f){var r=String(Math.round(v));return f==='k'?r.replace(/\B(?=(\d{3})+(?!\d))/g,'.'):r}
function go(s){if(s.classList.contains('sxgo'))return;s.classList.add('sxgo');s.querySelectorAll('[data-clock]').forEach(function(e){var a=e.dataset.clock.split('-'),A=+a[0],B=+a[1],t0=performance.now(),D=1200;(function st(t){var p=Math.min(1,(t-t0)/D);p=1-Math.pow(1-p,3);var m=Math.round((A+(B-A)*p)/5)*5%1440;e.textContent=String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');if(p<1)requestAnimationFrame(st)})(t0)});s.querySelectorAll('[data-n]').forEach(function(e){var n=+e.dataset.n,f=e.dataset.f,t0=performance.now(),D=1100;(function st(t){var p=Math.min(1,(t-t0)/D);p=1-Math.pow(1-p,3);e.textContent=fmt(n*p,f);if(p<1)requestAnimationFrame(st)})(t0)})}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){go(e.target);io.unobserve(e.target)}})},{threshold:.3});
function scan(){document.querySelectorAll('.scx:not(.sxgo)').forEach(function(s){if(s.offsetParent)io.observe(s)})}
scan();document.addEventListener('click',function(){setTimeout(scan,60)});setInterval(scan,800)})();'''
CSS=r'''
.scr.scx{display:flex;flex-direction:column;gap:18px;color:#EEF2EA;font-size:13px;overflow:hidden}
.scx .sx-hd{display:flex;justify-content:space-between;align-items:center;font-size:12.5px;color:#9AA096}
.scx .sx-lv{display:flex;align-items:center;gap:6px}.scx .sx-lv i{width:7px;height:7px;border-radius:50%;background:#8EFF01}
.scx .sx-big{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}.scx .sx-big>b{font-size:44px;line-height:1;font-weight:640;letter-spacing:-.03em;color:#F2F4F0;font-variant-numeric:tabular-nums}
.scx .sx-big>b b{font-weight:inherit}.scx .sx-big span{font-size:13px;color:#9AA096}
.scx .sx-kp{display:flex;gap:36px}.scx .sx-kp .sx-big>b{font-size:36px}
.scx .sx-bars{display:flex;align-items:flex-end;gap:8px;height:96px;flex:none}.scx .sx-tall{height:170px}
.scx .sx-bars i{flex:1;height:var(--h);border-radius:6px 6px 2px 2px;background:#2A2D2F;transform:scaleY(0);transform-origin:bottom;transition:transform .7s cubic-bezier(.2,.8,.2,1) var(--d)}
.scx .sx-bars i:last-child{background:#8EFF01}
.scx.sxgo .sx-bars i{transform:scaleY(1)}
.scx .sx-ax{display:flex;justify-content:space-between;font-size:11.5px;color:#6E746C;margin-top:-10px}
.scx .sx-rows{display:flex;flex-direction:column;gap:8px}
.scx .sx-r{display:flex;align-items:center;gap:10px;padding:11px 14px;border-radius:12px;background:#18191B;border:1px solid rgba(238,242,234,.06);opacity:0;transform:translateY(6px);transition:opacity .45s var(--d),transform .45s var(--d)}
.scx.sxgo .sx-r{opacity:1;transform:none}
.scx .sx-r span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.scx .sx-r span:last-child:not(:nth-child(-n+2)){margin-left:auto;color:#9AA096}
.scx .sx-ok{color:#8EFF01;font-weight:700}
.scx .sx-ln{width:100%;height:120px;flex:none;overflow:visible}.scx .sx-ln.sx-tall{height:190px}
.scx .sx-lp{fill:none;stroke:#8EFF01;stroke-width:2.2;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.2s cubic-bezier(.3,.7,.2,1)}
.scx .sx-ar{fill:rgba(142,255,1,.12);opacity:0;transition:opacity .8s .5s}
.scx.sxgo .sx-lp{stroke-dashoffset:0}.scx.sxgo .sx-ar{opacity:1}
.scx .sx-rgw{display:flex;align-items:center;gap:28px;flex:1}.scx .sx-rg{width:170px;height:170px;flex:none;transform:rotate(-90deg)}
.scx .sx-rb{fill:none;stroke:#222426;stroke-width:9}.scx .sx-rf{fill:none;stroke:#8EFF01;stroke-width:9;stroke-linecap:round;stroke-dasharray:100;stroke-dashoffset:100;transition:stroke-dashoffset 1.2s cubic-bezier(.3,.7,.2,1)}
.scx.sxgo .sx-rf{stroke-dashoffset:calc(100 - var(--p))}
.scx .sx-rgt b{display:block;font-size:56px;line-height:1;font-weight:640;letter-spacing:-.03em;color:#F2F4F0}.scx .sx-rgt span{display:block;margin-top:8px;color:#9AA096;font-size:13px;line-height:1.4}
.scx .sx-note{margin:0;padding:12px 14px;border-radius:12px;background:#18191B;color:#C9CDC6;font-size:13px;opacity:0;transition:opacity .5s .9s}.scx.sxgo .sx-note{opacity:1}
.scx .sx-hb{display:flex;flex-direction:column;gap:14px;margin-top:6px}
.scx .sx-hr{display:grid;grid-template-columns:120px 1fr 28px;align-items:center;gap:12px;color:#C9CDC6}
.scx .sx-hr i{height:10px;border-radius:5px;background:#2A2D2F;position:relative;overflow:hidden}
.scx .sx-hr i::after{content:"";position:absolute;inset:0;width:var(--w);background:#8EFF01;border-radius:5px;transform:scaleX(0);transform-origin:left;transition:transform .8s cubic-bezier(.2,.8,.2,1) var(--d)}
.scx.sxgo .sx-hr i::after{transform:scaleX(1)}.scx .sx-hr b{text-align:right;color:#F2F4F0;font-weight:600}
.scx .sx-lead{margin:0;font-size:15px;color:#9AA096}.scx .sx-lead b{font-size:30px;font-weight:640;color:#F2F4F0;letter-spacing:-.02em;margin-right:6px;font-variant-numeric:tabular-nums}
.sxc[data-j="1"] .sx-r .sx-c0,.sxc[data-j="3"] .sx-r .sx-c0{color:#8A9086;min-width:52px}.sxc[data-j="2"] .sx-r .sx-c1{color:#8EFF01}
.sxa[data-j="2"] .sx-r .sx-c1,.sxc[data-j="2"] .sx-r .sx-c1{color:#8EFF01;flex:none}
.sxa[data-j="1"] .sx-r .sx-c1{color:#8EFF01}
.sxa[data-j="3"] .sx-r .sx-c0,.sxc[data-j="3"] .sx-r .sx-c0{color:#8A9086}
.scx .sx-r .sx-c1:not(:last-child),.scx .sx-r .sx-c2:not(:last-child){color:#EEF2EA}
.sxc[data-j="2"] .sx-r span:last-child{margin-left:0!important;color:#EEF2EA!important}.sxc[data-j="2"] .sx-r .sx-c0{color:#EEF2EA}
@media(max-width:900px){.sxa[data-j="1"] .sx-r .sx-c2,.sxc[data-j="1"] .sx-r .sx-c0,.sxa[data-j="3"] .sx-r .sx-c1,.sxc[data-j="3"] .sx-r .sx-c1{display:none}.sxa[data-j="1"] .sx-r .sx-c1{margin-left:auto;color:#9AA096}.scx .sx-big>b{font-size:36px}.scx .sx-kp{gap:24px}.scx .sx-kp .sx-big>b{font-size:30px}.scx .sx-rg{width:130px;height:130px}.scx .sx-rgt b{font-size:44px}.scx .sx-hr{grid-template-columns:96px 1fr 24px}.scx .sx-r{padding:10px 12px;font-size:12.5px}}
'''
CSS+=r'''
.sxd .sx-clk{display:flex;align-items:baseline;gap:16px;flex-wrap:wrap}.sxd .sx-clk>b{font-size:56px;line-height:1;font-weight:640;letter-spacing:-.04em;color:#F2F4F0;font-variant-numeric:tabular-nums}
.sxd .sx-clk span{color:#9AA096;font-size:13px}.sxd .sx-clk span b{color:#8EFF01;font-weight:640;font-size:15px}
.sxd[data-j="0"] .sx-r .sx-c0{color:#6E746C;min-width:38px;font-variant-numeric:tabular-nums}.sxd[data-j="0"] .sx-r span:last-child{margin-left:0!important;color:#EEF2EA!important}
.sxd .sx-pdf{font-style:normal;font-size:9.5px;font-weight:700;color:#fff;background:#C8402F;border-radius:4px;padding:2px 4px}
.sxd .sx-ev{display:flex;flex-direction:column;gap:8px}
.sxd .sx-f{display:flex;align-items:center;gap:10px;padding:11px 14px;border-radius:12px;background:#18191B;border:1px solid rgba(238,242,234,.06);opacity:0;transform:translateY(6px);transition:opacity .45s var(--d),transform .45s var(--d)}
.sxd .sx-f span{min-width:72px;color:#8A9086}.sxd .sx-f b{font-weight:500;color:#EEF2EA}.sxd .sx-f em{font-style:normal;font-size:11.5px;padding:3px 9px;border-radius:99px;border:1px solid rgba(142,255,1,.4);color:#8EFF01}.sxd .sx-f b+em{margin-left:auto}
.sxd .sx-tg{display:flex;align-items:center;gap:10px;padding:6px 2px;opacity:0;transition:opacity .4s var(--d)}.sxd .sx-tg i{width:34px;height:20px;border-radius:99px;background:#2A2D2F;position:relative;transition:background .3s 1s}
.sxd .sx-tg i::after{content:"";position:absolute;top:3px;left:3px;width:14px;height:14px;border-radius:50%;background:#C9CDC6;transition:transform .3s 1s,background .3s 1s}.sxd .sx-tg b{font-weight:600}
.sxd.sxgo .sx-f,.sxd.sxgo .sx-tg{opacity:1;transform:none}.sxd.sxgo .sx-tg i{background:#8EFF01}.sxd.sxgo .sx-tg i::after{transform:translateX(14px);background:#0D0E0F}
.sxd .sx-nt{display:flex;gap:14px;align-items:flex-start;padding:16px;border-radius:16px;background:#202225;border:1px solid rgba(142,255,1,.25);opacity:0;transform:translateY(14px) scale(.98);transition:opacity .5s 1.25s,transform .5s 1.25s}
.sxd.sxgo .sx-nt{opacity:1;transform:none}
.sxd .sx-bl{width:36px;height:36px;border-radius:10px;background:#8EFF01;color:#0D0E0F;display:grid;place-items:center;flex:none}.sxd .sx-bl svg{width:18px;height:18px}
.sxd .sx-nt p{margin:0 0 4px;font-size:11.5px;color:#8A9086}.sxd .sx-nt b{display:block;font-weight:600;color:#F2F4F0}.sxd .sx-nt div>span{display:block;margin-top:2px;color:#9AA096;font-size:12.5px}
.sxd .sx-cn{display:grid;grid-template-columns:64px 1fr 1.9fr;align-items:center;gap:0;flex:1;min-height:220px}
.sxd .sx-me{width:64px;height:64px;border-radius:50%;background:#8EFF01;color:#0D0E0F;display:grid;place-items:center;font-weight:700;font-size:16px;transform:scale(.6);opacity:0;transition:transform .5s cubic-bezier(.3,1.4,.5,1),opacity .3s}
.sxd.sxgo .sx-me{transform:none;opacity:1}
.sxd .sx-cl{width:100%;height:100%;overflow:visible}.sxd .sx-cl path{fill:none;stroke:#8EFF01;stroke-width:1.6;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .8s .25s cubic-bezier(.3,.7,.2,1)}
.sxd .sx-cl .sx-in{stroke:#C9CDC6;stroke-dasharray:none;opacity:0;transition:opacity .6s .5s}.sxd.sxgo .sx-cl path{stroke-dashoffset:0}.sxd.sxgo .sx-cl .sx-in{opacity:.6}
.sxd .sx-dp{display:flex;flex-direction:column;justify-content:space-between;gap:14px;height:100%}
.sxd .sx-dc{display:flex;align-items:center;gap:12px;padding:11px 14px;border-radius:12px;background:#18191B;border:1px solid rgba(238,242,234,.08);opacity:0;transform:translateX(8px);transition:opacity .45s var(--d),transform .45s var(--d)}
.sxd.sxgo .sx-dc{opacity:1;transform:none}.sxd .sx-dc b{display:block;font-weight:600;color:#F2F4F0}.sxd .sx-dc div span{display:block;font-size:12px;color:#9AA096;margin-top:2px}
.sxd .sx-fb{font-style:normal;font-size:9.5px;font-weight:700;color:#fff;background:var(--c);border-radius:5px;padding:7px 5px;flex:none;width:32px;text-align:center}
.sxd .sx-dir{font-style:normal;margin-left:auto;color:#8EFF01}.sxd .sx-dc:last-child .sx-dir{color:#C9CDC6}
.sxd .sx-leg{display:flex;gap:8px}.sxd .sx-leg span{padding:6px 12px;border-radius:99px;border:1px solid rgba(238,242,234,.12);color:#9AA096;font-size:12px}.sxd .sx-leg b{color:#F2F4F0;margin-right:3px}
@media(max-width:900px){.sxd .sx-clk>b{font-size:44px}.sxd .sx-cn{grid-template-columns:48px 40px 1fr;min-height:200px}.sxd .sx-me{width:48px;height:48px;font-size:13px}.sxd .sx-f span{min-width:60px}.sxd .sx-f em:last-child{display:none}.sxd .sx-dc{padding:10px}.sxd[data-j="3"] .sx-r .sx-c1{display:none}}
'''
CSS+=r'''
.sxd .sx-f em{font-family:inherit!important}
.sxd .sx-dp{display:grid;grid-template-rows:repeat(3,1fr);align-items:center;gap:0;height:100%;min-width:0}
.sxd .sx-cn{min-height:260px;grid-template-columns:64px minmax(40px,1fr) minmax(0,2.2fr)}
.sxd .sx-dc{min-width:0}.sxd .sx-dc>div{min-width:0}
@media(max-width:900px){.sxd .sx-cn{grid-template-columns:48px 28px minmax(0,1fr);min-height:240px}.sxd .sx-dir{display:none}.sxd .sx-dc{gap:10px}}
'''
# Fabio 28/12 09:20: con la rotella del mouse lo scorrimento era lentissimo. Lo scorrimento morbido in JS (premium 17)
# intercettava la rotella; ora la pagina usa lo scorrimento nativo del browser.
_ai=apply_intel2
def apply_intel2(h):
    h=_ai(h);a="addEventListener('wheel',e=>{if(!H.classList.contains('pz17')||!mo||e.ctrlKey)return;"
    assert a in h
    return h.replace(a,"addEventListener('wheel',e=>{return;",1)
