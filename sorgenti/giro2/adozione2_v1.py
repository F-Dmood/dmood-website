# Formazione e adozione: 4 prove di layout (Fabio 25/12 18:20: «un po' disordinata, parti e spazi troppo vuoti»).
# Testi invariati (presi dall'alt 18), stile del sito (carta, tessere grigie, filetti). Classi ad2-*. Alt 19-22.
import re,json
def end(h,i):
    d=0
    for t in re.finditer(r'<div\b|</div>',h[i:]):
        d+=1 if t.group(0)!='</div>' else -1
        if d==0:return i+t.end()
def apply_ad2(h):
    s=h.index('<div class="slot" data-s="adozione"');a=h.index('<div class="alt on" data-a="18"',s);b=end(h,a);src=h[a:b]
    lab=re.search(r'<p class="lab c-12 rv">(.*?)</p>',src).group(1)
    tit=re.search(r'<h2 class="c-7 rv">(.*?)</h2>',src).group(1)
    desc=re.search(r'<div class="c-side rv"><p class="txt">(.*?)</p>',src).group(1)
    L=re.findall(r'<div><span class="ic ">(<svg.*?</svg>)</span><p class="av-l">(.*?)</p><h3>(.*?)</h3><p class="txt s">(.*?)</p></div>',src)
    pf=re.search(r'<div class="av-pf"><b>(.*?)</b>\s*(.*?)</div>',src)
    pft,pfd=pf.group(1),pf.group(2)
    CAP='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3 1.5 8.5 12 14l8.6-4.5V16h1.9V8.5L12 3Zm-6.5 8.9V15c0 2.3 2.9 4.2 6.5 4.2s6.5-1.9 6.5-4.2v-3.1L12 15.3l-6.5-3.4Z"/></svg>'
    ic=lambda sv:f'<span class="ad2-ic">{sv}</span>'
    head=f'<div class="g hd hdl"><p class="lab c-12 rv">{lab}</p><h2 class="c-7 rv">{tit}</h2><div class="c-side rv"><p class="txt">{desc}</p></div></div>'
    sec=lambda cls,body:f'<section class="sec paper av ad2 {cls}"><div class="w">{body}</div></section>'
    V=[]
    # 19 tre card uguali + fascia finanziabile
    cards=''.join(f'<div class="ad2-cd">{ic(sv)}<p class="ad2-l">{l}</p><h3>{t}</h3><p>{d}</p></div>' for sv,l,t,d in L)
    strip=f'<div class="ad2-st">{ic(CAP)}<div><b>{pft}</b><p>{pfd}</p></div></div>'
    V.append(('Tre card e fascia',sec('ad2a',head+f'<div class="ad2-3 rv">{cards}</div>'+strip)))
    # 20 tre colonne a filetto, numerate
    cols=''.join(f'<div class="ad2-co"><div class="ad2-ch">{ic(sv)}<span>0{i+1}</span></div><p class="ad2-l">{l}</p><h3>{t}</h3><p>{d}</p></div>' for i,(sv,l,t,d) in enumerate(L))
    V.append(('Colonne a filetto',sec('ad2b',head+f'<div class="ad2-cols rv">{cols}</div>'+strip)))
    # 21 titolo a sinistra con finanziabile, livelli a destra
    rows=''.join(f'<div class="ad2-rw">{ic(sv)}<div><p class="ad2-l">{l}</p><h3>{t}</h3><p>{d}</p></div></div>' for sv,l,t,d in L)
    left=f'<div class="ad2-lf"><p class="lab rv">{lab}</p><h2 class="rv">{tit}</h2><p class="txt rv">{desc}</p><div class="ad2-pf rv">{ic(CAP)}<b>{pft}</b><p>{pfd}</p></div></div>'
    V.append(('Titolo a sinistra, livelli a destra',sec('ad2c',f'<div class="ad2-2c">{left}<div class="ad2-rws rv">{rows}</div></div>')))
    # 22 griglia 2x2: tre livelli + finanziabile in grafite
    q=''.join(f'<div class="ad2-cd">{ic(sv)}<p class="ad2-l">{l}</p><h3>{t}</h3><p>{d}</p></div>' for sv,l,t,d in L)
    q+=f'<div class="ad2-cd ad2-dk">{ic(CAP)}<p class="ad2-l">Fondi interprofessionali</p><h3>{pft}</h3><p>{pfd}</p></div>'
    V.append(('Griglia con finanziabile',sec('ad2d',head+f'<div class="ad2-4 rv">{q}</div>')))
    out=''.join(f'<div class="alt" data-a="{19+i}">{x}</div>' for i,(n,x) in enumerate(V))
    h=h[:b]+out+h[b:]
    i=h.index('META=')+5;d,k=json.JSONDecoder().raw_decode(h[i:])
    nm=d['adozione']['a'];nm+=['']*(18-len(nm));del nm[18:];nm+=[n for n,_ in V]
    h=h[:i]+json.dumps(d,ensure_ascii=False)+h[i+k:]
    return h.replace('</body>','<style>'+CSS+'</style></body>',1)
CSS=r'''
.ad2 .ad2-ic{width:48px;height:48px;border-radius:14px;background:#E4E5E0;color:#4A4C49;display:grid;place-items:center;flex:none}.ad2 .ad2-ic svg{width:22px;height:22px}
.ad2 .ad2-l{margin:0 0 8px!important;font-size:12px!important;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:#121314!important}
.ad2 h3{margin:0 0 10px;font-size:22px;line-height:1.2;letter-spacing:-.02em;font-weight:600;color:#121314}
.ad2 .ad2-cd p:not(.ad2-l),.ad2 .ad2-co p:not(.ad2-l),.ad2 .ad2-rw p:not(.ad2-l){margin:0;font-size:15.5px;line-height:1.55;color:#5E605D}
/* 19 */
.ad2-3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:56px}
.ad2-cd{background:#F4F4F2;border-radius:22px;padding:32px;display:flex;flex-direction:column}.ad2-cd .ad2-ic{margin-bottom:40px}
.ad2-st{display:flex;align-items:center;gap:20px;margin-top:20px;padding:24px 32px;border-radius:22px;border:1px solid rgba(18,19,20,.12)}
.ad2-st b{display:block;font-size:17px;font-weight:600;color:#121314;margin-bottom:2px}.ad2-st p{margin:0;font-size:15px;line-height:1.5;color:#5E605D}
/* 20 */
.ad2-cols{display:grid;grid-template-columns:repeat(3,1fr);margin-top:56px;border-top:1px solid rgba(18,19,20,.14)}
.ad2-co{padding:32px 32px 8px 0}.ad2-co+.ad2-co{padding-left:32px;border-left:1px solid rgba(18,19,20,.14)}
.ad2-ch{display:flex;justify-content:space-between;align-items:center;margin-bottom:32px}.ad2-ch span{font-size:14px;font-weight:600;color:#8A8C88}
.ad2b .ad2-st{margin-top:40px}
/* 21 */
.ad2-2c{display:grid;grid-template-columns:5fr 7fr;gap:72px;align-items:start}
.ad2-lf h2{margin:0 0 20px;font-size:clamp(30px,3.2vw,46px);line-height:1.06;letter-spacing:-.035em;font-weight:600;color:#121314}
.ad2-lf .txt{margin:0 0 32px}
.ad2-pf{background:#F4F4F2;border-radius:22px;padding:24px;display:grid;grid-template-columns:48px 1fr;gap:4px 16px;align-items:center}
.ad2-pf .ad2-ic{grid-row:span 2;align-self:start}.ad2-pf b{font-size:17px;font-weight:600;color:#121314}.ad2-pf p{margin:0;grid-column:2;font-size:14.5px;line-height:1.5;color:#5E605D}
.ad2-rws{border-top:1px solid rgba(18,19,20,.14)}
.ad2-rw{display:grid;grid-template-columns:48px 1fr;gap:24px;padding:28px 0;border-bottom:1px solid rgba(18,19,20,.14)}
.ad2-rw h3{margin-bottom:8px}
/* 22 */
.ad2-4{display:grid;grid-template-columns:repeat(2,1fr);gap:20px;margin-top:56px}
.ad2-4 .ad2-cd .ad2-ic{margin-bottom:32px}
.ad2-dk{background:#121314!important}.ad2-dk .ad2-ic{background:#24262A;color:#C8CBC6}.ad2-dk .ad2-l{color:#8EFF01!important}.ad2-dk h3{color:#F2F4F0}.ad2 .ad2-dk p:not(.ad2-l){color:#A3A6A1}
@media(max-width:900px){
.ad2-3,.ad2-4,.ad2-cols{grid-template-columns:1fr;gap:12px;margin-top:36px}
.ad2-cd{padding:24px;border-radius:20px}.ad2-cd .ad2-ic,.ad2-4 .ad2-cd .ad2-ic{margin-bottom:24px}
.ad2-co,.ad2-co+.ad2-co{padding:24px 0;border-left:0;border-bottom:1px solid rgba(18,19,20,.14)}.ad2-ch{margin-bottom:18px}
.ad2-st{align-items:flex-start;padding:20px;gap:16px}
.ad2-2c{grid-template-columns:1fr;gap:36px}
.ad2-rw{grid-template-columns:40px 1fr;gap:16px;padding:22px 0}.ad2-rw .ad2-ic{width:40px;height:40px;border-radius:12px}
.ad2 h3{font-size:20px}
.ad2-2c{display:flex;flex-direction:column}.ad2-lf{display:contents}.ad2-rws{order:5}.ad2-pf{order:6}
}
'''
