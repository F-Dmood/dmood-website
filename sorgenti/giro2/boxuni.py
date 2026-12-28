# Fabio 28/12 13:08: box a volte separati a volte uniti -> due prove uniformate, scelta da un selettore in basso a sinistra.
# html.bxS = tutti separati (card piene, raggio 24); html.bxU = tutti uniti (pannello unico a filetti, raggio 24).
CSS=r"""
/* ---- SEPARATI ---- */
html.bxS body main .t3-g.t3-2.amf,html.bxS body main .t3-g.t3-4,html.bxS body main .tm-pan{border:0!important;border-radius:0!important;gap:20px!important;overflow:visible!important;background:transparent!important}
html.bxS body main .t3-g.t3-2.amf>*,html.bxS body main .t3-g.t3-4>*,html.bxS body main .tm-pan>*{border:1px solid rgba(18,19,20,.06)!important;border-radius:24px!important;background:#fff!important}
html.bxS body main section.tmd .tm-pan>*{border-color:rgba(238,239,235,.07)!important;background:#111214!important}
html.bxS body main article.cd,html.bxS body main button.pq-k{border-radius:24px!important;background:#111214!important;border:1px solid rgba(238,239,235,.07)!important}
html.bxS body main article.fc-c{border-radius:24px!important;border:1px solid rgba(18,19,20,.06)!important;background:#F4F4F2!important}
/* nessun bordo nella versione Separati: solo riempimento */
html.bxS body main .slot .alt section .tm-pan,html.bxS body main .slot[data-s=operativo] .alt section.tmd .tm-pan{border:0!important;background:transparent!important}
html.bxS body main .t3-g.t3-2.amf>*,html.bxS body main .t3-g.t3-4>*,html.bxS body main .tm-pan>*,html.bxS body main .slot[data-s=operativo] .alt section.tmd .tm-pan>*,html.bxS body main article.cd,html.bxS body main button.pq-k,html.bxS body main .slot[data-s=intelligence] .alt.on .blk.ma>article.cd,html.bxS body main .slot[data-s=perche] .alt.on .pq6>button.pq-k,html.bxS body main article.fc-c{border:0!important;box-shadow:none!important;outline:0!important}
html.bxS body main .slot[data-s=perche] .alt.on .pq6>button.pq-k::before,html.bxS body main .slot[data-s=perche] .alt.on .pq6>button.pq-k::after,html.bxS body main article.cd::before,html.bxS body main article.cd::after{display:none!important}
/* ---- UNITI ---- */
html.bxU body main .slot[data-s=intelligence] .alt.on .blk.ma,html.bxU body main .pq6{gap:1px!important;background:rgba(238,239,235,.14)!important;border:1px solid rgba(238,239,235,.14)!important;border-radius:24px!important;overflow:hidden!important}
html.bxU body main .slot[data-s=intelligence] .alt.on .cdh{gap:1px!important}
html.bxU body main article.cd,html.bxU body main button.pq-k{border-radius:0!important;background:#000!important;border:0!important;box-shadow:none!important}
html.bxU body main .slot[data-s=adozione] .fc-tr{gap:0!important}
html.bxU body main article.fc-c{border-radius:0!important;background:transparent!important;border:1px solid rgba(18,19,20,.12)!important;margin-left:-1px}
html.bxU body main article.fc-c:first-child{border-radius:24px 0 0 24px!important;margin-left:0}
html.bxU body main article.fc-c:last-child{border-radius:0 24px 24px 0!important}
html.bxU body main .t3-g.t3-2.amf,html.bxU body main .t3-g.t3-4{border-radius:24px!important}
html.bxU body main .tm-pan{border-radius:24px!important}
html.bxU body main .slot[data-s=intelligence] .alt.on .blk.ma>article.cd{flex-grow:1!important;background:#000!important;border-radius:0!important}
html.bxU body main .slot[data-s=perche] .alt.on .pq6>button.pq-k{background:#000!important;border-radius:0!important}
html.bxS body main .slot[data-s=intelligence] .alt.on .blk.ma>article.cd,html.bxS body main .slot[data-s=perche] .alt.on .pq6>button.pq-k{background:#111214!important;border-radius:24px!important}
/* ---- selettore ---- */
#bxsw{position:fixed;left:16px;bottom:74px;z-index:9998;display:flex;align-items:center;gap:2px;padding:4px;border-radius:999px;background:rgba(18,19,20,.88);backdrop-filter:blur(10px);font:500 12px/1 system-ui,sans-serif;color:#cfd0cc;box-shadow:0 6px 24px rgba(0,0,0,.25)}
#bxsw span{padding:0 8px 0 10px;color:#8A8C88}
#bxsw button{all:unset;cursor:pointer;padding:8px 11px;border-radius:999px}
#bxsw button.on{background:#8EFF01;color:#121314}@media(max-width:860px){#bxsw{bottom:112px}}
"""
JS=r"""(function(){var k='dm-box',v=localStorage.getItem(k)||'';function set(x){var r=document.documentElement;r.classList.remove('bxS','bxU');if(x)r.classList.add(x);localStorage.setItem(k,x);[].forEach.call(document.querySelectorAll('#bxsw button'),function(b){b.classList.toggle('on',b.dataset.v===x)})}
var d=document.createElement('div');d.id='bxsw';d.innerHTML='<span>Box</span><button data-v="">Attuali</button><button data-v="bxS">Separati</button><button data-v="bxU">Uniti</button>';document.body.appendChild(d);d.addEventListener('click',function(e){var b=e.target.closest('button');if(b)set(b.dataset.v)});set(v)})();"""
# Fabio 28/12 13:15: scelto SEPARATI, applicato in modo definitivo (niente selettore).
JS="document.documentElement.classList.add('bxS');"
# Fabio 28/12 13:30: i box separati hanno SEMPRE un bordo leggero.
CSS+=r"""
html.bxS body main .t3-g.t3-2.amf>*,html.bxS body main .t3-g.t3-4>*,html.bxS body main .tm-pan>*,html.bxS body main article.fc-c{border:1px solid rgba(18,19,20,.09)!important}
html.bxS body main .slot[data-s=operativo] .alt section.tmd .tm-pan>*,html.bxS body main article.cd,html.bxS body main button.pq-k,html.bxS body main .slot[data-s=intelligence] .alt.on .blk.ma>article.cd,html.bxS body main .slot[data-s=perche] .alt.on .pq6>button.pq-k{border:1px solid rgba(238,239,235,.1)!important}
"""

def apply_bx(h):
    return h.replace('</body>','<style>'+CSS+'</style><script>'+JS+'</script></body>',1)
