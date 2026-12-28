# Hero 32-33 (Fabio 25/12 16:33): in alto CTA e cambio lingua come developermood.com (pillola con cerchio lime + «IT ⌄»).
# 32 con «Leggi il manifesto», 33 con «Parliamone». Copia della hero 31; cambia solo il menu. EN solo visivo per ora.
import re,json
ARR='<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M7 17 17 7M9 7h8v8"/></svg>'
CHV='<svg viewBox="0 0 12 12" width="10" height="10" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="m3 4.5 3 3 3-3"/></svg>'
def end(h,i):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[i:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0:return i+t.end()
def apply_hn(h):
    a=h.index('<div class="alt on" data-a="31"');b=end(h,a);src=h[a:b].replace('<div class="alt on" data-a="31"','<div class="alt" data-a="N"',1)
    nav=re.search(r'<nav class="glass" aria-label="Principale">.*?</nav>',src).group(0)
    links=''.join(re.findall(r'<a href="#">[^<]*</a>',nav))
    lang=f'<div class="hn-l"><button type="button" class="hn-lb" aria-haspopup="true">IT{CHV}</button><div class="hn-m"><a href="#" class="on">Italiano</a><a href="#">English</a></div></div>'
    out=''
    for n,(t,cls) in zip((32,33),(('Leggi il manifesto',' mf-open'),('Parliamone',''))):
        href='#manifesto' if cls else '#'
        nn=f'<nav class="glass hn" aria-label="Principale">{links}</nav><div class="hn-x"><a class="hn-c{cls}" href="{href}"><span>{t}</span><i>{ARR}</i></a>{lang}</div>'
        out+=src.replace('data-a="N"',f'data-a="{n}"',1).replace(nav,nn,1)
    h=h[:b]+out+h[b:]
    i=h.index('META=')+5;d,k=json.JSONDecoder().raw_decode(h[i:])
    names=d['hero']['a'];names+=['']*(31-len(names));names[31:33]=['Menu con manifesto e lingua','Menu con Parliamone e lingua']
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+k:]
    return h.replace('</body>','<style>'+CSS+'</style><script>'+JS+'</script></body>',1)
CSS=r'''
.nv .nvi{gap:28px}.nv nav.hn{margin-left:auto}
.hn-x{display:flex;align-items:center;gap:18px}
.hn-c{display:inline-flex;align-items:center;gap:14px;height:46px;padding:0 5px 0 20px;border-radius:99px;border:1px solid rgba(238,242,234,.22);color:#EEF2EA;text-decoration:none;font-size:15px;font-weight:500;white-space:nowrap;transition:border-color .25s}
.hn-c:hover{border-color:rgba(238,242,234,.5)}
.hn-c i{width:36px;height:36px;border-radius:50%;background:#8EFF01;color:#121314;display:grid;place-items:center;transition:transform .3s}.hn-c:hover i{transform:rotate(45deg)}
.hn-l{position:relative}
.hn-lb{font:inherit;font-size:14px;font-weight:500;letter-spacing:.04em;color:#EEF2EA;background:none;border:0;display:flex;align-items:center;gap:8px;cursor:pointer;padding:8px 2px}
.hn-m{position:absolute;right:0;top:calc(100% + 8px);min-width:150px;background:#16181A;border:1px solid rgba(238,242,234,.12);border-radius:16px;padding:6px;display:none;z-index:50}
.hn-l.op .hn-m{display:block}
.hn-m a{display:block;padding:10px 12px;border-radius:10px;font-size:14px;color:#A7AAA5;text-decoration:none}.hn-m a:hover{background:rgba(238,242,234,.06);color:#fff}.hn-m a.on{color:#EEF2EA}.hn-m a.on::after{content:" ✓";color:#8EFF01}
@media(max-width:860px){.nv nav.hn{display:none!important}.hn-x{gap:12px;margin-left:auto}.hn-c{height:40px;font-size:14px;padding-left:16px;gap:10px}.hn-c i{width:30px;height:30px}.hn-lb{font-size:13px}}
'''
JS=r'''document.addEventListener('click',function(e){var b=e.target.closest('.hn-lb');document.querySelectorAll('.hn-l.op').forEach(function(x){if(!b||x!==b.parentNode)x.classList.remove('op')});if(b){e.preventDefault();b.parentNode.classList.toggle('op');return}var m=e.target.closest('.hn-m a');if(m){e.preventDefault();m.parentNode.querySelectorAll('a').forEach(function(x){x.classList.toggle('on',x===m)});var l=m.closest('.hn-l');l.querySelector('.hn-lb').firstChild.nodeValue=m.textContent==='English'?'EN':'IT';l.classList.remove('op')}});'''
