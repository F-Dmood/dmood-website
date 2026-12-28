# Prova (Fabio 28/12 16:49): My Agent più minimale, sei contenuti alternativi per lo schermo. Parte dal sito attuale. Uso: python3 agente.py <cartella di uscita>
import re,sys,shutil,pathlib
QUI=pathlib.Path(__file__).parent;SRC=QUI.parent/'sito-pulito';OUT=pathlib.Path(sys.argv[1]);OUT.mkdir(parents=True,exist_ok=True)
b=(QUI/'approvata/build.py').read_text();h=(QUI/'base-prova.html').read_text()
# il sito è senza descrizioni: qui si rimettono, e l'interruttore della barra le mostra o le nasconde
sys.path.insert(0,str(QUI/'approvata'));import descrizioni;h=descrizioni.rimetti(h)
# Fabio 28/12 17:24: titolo e primo punto invertiti nella seconda card di «Cos'è il modello AI First?»
A1='<h3>Riduciamo i colli di bottiglia tra i dipartimenti.</h3><ul><li>Connettiamo i flussi di lavoro tra dipartimenti</li>';A2='<h3>Connettiamo i flussi di lavoro tra dipartimenti.</h3><ul><li>Riduciamo i colli di bottiglia tra i dipartimenti</li>'
h=h.replace(A1,A2);assert h.count(A2)==1
for m in('Inbox','Report','Deadline','Search'):h=h.replace('Smart<br>'+m,'Smart <br>'+m)
D=lambda n:f'style="--d:{.1+n*.12:.2f}s"'
OK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.500l4.500 4.500L19 7.500"/></svg>'
SU='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>'
DOC='<i class="mn-doc" style="--c:#2B5797">DOC</i>'
FILE=lambda s,n:f'<div class="a-file mn-in" {D(n)}>{DOC}<b>Offerta Gamma 2027</b><span>{s}</span></div>'
PG='<div class="a-pg mn-in" '+D(0)+'>'+''.join(f'<i class="{c}"></i>' for c in['h','','s','','t','','s','','t','','s'])+'</div>'
S=[('Una richiesta, un documento',f'<div class="mn-q mn-in" {D(0)}>Prepara l’offerta per Gamma.</div><div class="a-dc mn-in" {D(3)}>'+PG+'<div class="a-nm"><b>Offerta Gamma 2027</b><span>Pronta</span></div></div>'),
('Le attività affidate','<div class="a-ls">'+''.join(f'<div class="mn-in" {D(n)}><i class="a-st {c}">{OK if c=="on" else ""}</i><b>{t}</b><span>{s}</span></div>' for n,(t,s,c) in enumerate([('Offerta Gamma','Pronta','on'),('Verbale riunione','Pronto','on'),('Report vendite','In corso','run'),('Email ai fornitori','Pronte','on'),('Agenda di domani','In corso','run')]))+'</div>'),
('La richiesta in primo piano',f'<div class="a-in mn-in" {D(0)}><b>Prepara l’offerta per Gamma.</b><i>{SU}</i></div>'),
('Il risultato da approvare',PG+f'<b class="a-tt mn-in" {D(1)}>Offerta Gamma 2027</b><div class="a-bt mn-in" {D(2)}><span class="on">Approva</span><span>Modifica</span></div>'),
('La giornata in numeri','<div class="a-kp">'+''.join(f'<div class="mn-in" {D(n)}><p>{l}</p><b>{v}</b></div>' for n,(l,v) in enumerate([('Completate','8'),('In corso','2'),('Da approvare','1')]))+'</div>'),
('La giornata in agenda','<div class="a-ls ag">'+''.join(f'<div class="mn-in" {D(n)}><time>{o}</time><b>{t}</b></div>' for n,(o,t) in enumerate([('09:00','Offerta pronta'),('11:30','Verbale inviato'),('15:00','Report pronto'),('16:30','Email inviate'),('18:00','Agenda aggiornata')]))+'</div>')]
i=h.index('hx-at">');f=h.index('</article>',i)
X=''.join(f'<div class="scr mn a-s a{n}"><div class="mn-v on" data-k="0"><div class="a-c">{x}</div></div></div>' for n,(_,x) in enumerate(S,1))
h=h[:f]+X+h[f:]
Z='html[data-hx] body main .slot[data-s=intelligence] .hx.hx .hx-at '
CSS=Z+'.a-s{display:none!important}\n'+''.join(f'html[data-hx="{n}"] body main .slot[data-s=intelligence] .hx.hx .hx-at .scr.mn.a{n}{{display:block!important}}html[data-hx="{n}"] body main .slot[data-s=intelligence] .hx.hx .hx-at .scr.mn0{{display:none!important}}\n' for n in range(1,len(S)+1))+'''.a-s .mn-v.on{height:100%}
.a-c{height:100%;display:flex;flex-direction:column;justify-content:center;gap:26px}
.a-c b{font-weight:600;color:#F2F4F0;letter-spacing:-.025em;line-height:1.2}
.a-c span{color:#9AA096;font-weight:500}
.hx .hx-at.hx-at .a1 .mn-q{font-size:21px!important;padding:18px 24px!important;letter-spacing:-.025em;border-radius:24px 24px 6px 24px;max-width:100%;align-self:flex-end}
.a-file{align-self:flex-start;display:flex;align-items:center;gap:14px;padding:18px 24px 18px 18px;border-radius:24px 24px 24px 6px;background:#202225;font-size:21px}
.a-file .mn-doc{margin:0}.a-file span{color:#8EFF01!important}
.a-ls{display:flex;flex-direction:column}.a-ls>div{display:flex;align-items:center;gap:18px;padding:30px 0;border-bottom:1px solid rgba(238,242,234,.1);font-size:21px}.a-ls>div:last-child{border:0}.a-ls span{margin-left:auto;font-size:17px}
.a-st{flex:none;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;border:2px solid rgba(238,242,234,.25)}.a-st.on{background:#8EFF01;border-color:#8EFF01;color:#0D0E0F}.a-st svg{width:16px}
.a-st.run{border-color:rgba(142,255,1,.25);border-top-color:#8EFF01;animation:a-r 1.4s linear infinite}@keyframes a-r{to{transform:rotate(360deg)}}
.a-ls time{color:#8EFF01;width:84px;font-variant-numeric:tabular-nums}
.a-in{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 14px 14px 28px;border-radius:99px;background:#1B1C1E;border:1px solid rgba(238,242,234,.14);font-size:21px}
.a-in i{flex:none;width:52px;height:52px;border-radius:50%;background:#8EFF01;color:#0D0E0F;display:grid;place-items:center}.a-in svg{width:24px}
.a4 .a-c{align-items:center;gap:24px}.a-tt{font-size:23px}
.a-pg{width:170px;aspect-ratio:1/1.3;background:#EEF2EA;border-radius:8px;padding:22px 20px;display:flex;flex-direction:column;justify-content:space-between}
.a-pg i{height:5px;border-radius:3px;background:#C9CDC6}.a-pg i.h{height:10px;width:55%;background:#0D0E0F}.a-pg i.s{width:72%}.a-pg i.t{width:40%;background:#0D0E0F}
.a-bt{display:flex;gap:10px}.a-bt span{padding:13px 24px;border-radius:99px;border:1px solid rgba(238,242,234,.2);color:#EEF2EA;font-size:17px;font-weight:600}.a-bt .on{background:#8EFF01;border-color:#8EFF01;color:#0D0E0F}
.a-kp{display:grid;gap:14px;height:100%;grid-template-rows:repeat(3,1fr)}.a-kp>div{display:flex;align-items:center;justify-content:space-between;padding:0 28px;border-radius:18px;background:#18191B;border:1px solid rgba(238,242,234,.06)}
.a-kp p{margin:0;font-size:21px;font-weight:600;letter-spacing:-.025em;color:#C9CDC6}.a-kp b{font-size:64px;letter-spacing:-.05em;line-height:1}.a-kp>div:first-child b{color:#8EFF01}
@media(min-width:861px){.a-s .mn-v.on{padding-bottom:8px;box-sizing:border-box}}
@media(max-width:1240px) and (min-width:861px){.hx .hx-at.hx-at .a1 .mn-q,.a-file,.a-ls>div,.a-in{font-size:17px!important}.a-ls span{font-size:15px}.a-ls>div{gap:14px}.a-ls time{width:62px}.a-in{padding-left:22px}.a-in i{width:44px;height:44px}.a-file{gap:10px;padding:16px 18px 16px 14px}}
@media(max-width:860px){.a-c{gap:12px;min-height:150px}.hx .hx-at.hx-at .a1 .mn-q,.a-file{font-size:16px!important;padding:13px 16px!important}.a-file{gap:10px}
.a-ls>div{font-size:16px;padding:14px 0;gap:12px}.a-ls span{font-size:14.5px}.a-st{width:22px;height:22px}.a-st svg{width:13px}.a-ls time{width:56px}
.a-in{font-size:16px;padding:9px 9px 9px 18px}.a-in i{width:42px;height:42px}.a-in svg{width:20px}
.a-pg{width:64px;padding:8px 7px;border-radius:4px}.a-pg i{height:2px}.a-pg i.h{height:4px}.a4 .a-c{gap:10px}.a-tt{font-size:17px}.a-bt span{padding:9px 18px;font-size:15px}
.a-kp{grid-template-rows:none;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;min-height:150px}.a-kp>div{flex-direction:column;align-items:flex-start;padding:14px 12px}.a-kp p{font-size:14px;line-height:1.2}.a-kp b{font-size:44px}}
/* le attività e la richiesta occupano tutta l'altezza dello schermo */
.a-s.a1 .mn-q{background:#8EFF01!important;color:#0D0E0F!important}
.a1 .a-c{justify-content:space-between;gap:20px}.a-dc{display:flex;align-items:flex-end;gap:20px}.a-nm{display:flex;flex-direction:column;gap:6px;font-size:21px}.a-nm span{color:#8EFF01!important;font-size:17px}
.a-in{all:unset;display:flex;flex-direction:column;justify-content:space-between;height:100%}.a-in b{font-size:52px;line-height:1.04;letter-spacing:-.05em;max-width:9em}.a-in i{align-self:flex-end;width:76px;height:76px}.a-in svg{width:34px}
@media(min-width:861px){.a-ls{height:100%}.a-ls>div{flex:1;padding:0}.a1 .a-pg,.a4 .a-pg{width:230px;box-sizing:border-box}.a4 .a-c{gap:28px}.a-in{padding:10px;box-sizing:border-box}}
@media(max-width:1240px) and (min-width:861px){.a-in b{font-size:38px}.a-in i{width:60px;height:60px}.a-kp p,.a-nm{font-size:17px}.a-kp b{font-size:52px}.a-kp>div{padding:0 20px}.a1 .a-pg,.a4 .a-pg{width:170px}}
@media(max-width:860px){.a-ls>div:nth-child(n+4){display:none}.a-ls>div:nth-child(3){border:0}.a-in{min-height:150px}.a-in b{font-size:28px}.a-in i{width:46px;height:46px}.a-in svg{width:22px}.a-in{padding:0}.a1 .a-c{gap:14px}.a-dc{gap:14px;align-items:center}.a-nm{font-size:16px;gap:3px}.a-nm span{font-size:14.5px}.a-kp>div{padding:12px 10px}}
@media(max-width:860px){.a-kp{grid-template-columns:none;grid-template-rows:repeat(3,1fr);gap:7px}.a-kp>div{flex-direction:row;align-items:center;padding:9px 16px;border-radius:14px}.a-kp p{font-size:16px}.a-kp b{font-size:28px}.a-ls time{flex:none;width:50px}}
@media(prefers-reduced-motion:reduce){.a-st.run{animation:none}}
/* interni in scala di grigi, senza nero (Fabio 28/12 16:53): c0 componente, c1 interno, c2 riquadri, c3 elementi spenti */
html[data-gr="1"]{--c0:#121314;--c1:#1B1C1E;--c2:#26282B;--c3:#3A3D41}
html[data-gr="2"]{--c0:#121314;--c1:#232528;--c2:#303338;--c3:#474B51}
html[data-gr="3"]{--c0:#1B1C1E;--c1:#27292C;--c2:#34373B;--c3:#4B4F55}
G .hx-c{background:var(--c0);border-color:rgba(238,239,235,.08)}
G .hx-c .scr.mn{background:var(--c1)!important;box-shadow:none!important}
G .scr :is(.mn-w,.m-gr>div,.a-kp>div,.mn-a>div){background:var(--c2)!important;border-color:transparent!important}
G .scr .mn-mx i:not(.on):not(.x){background:var(--c2)}G .scr .mn-mx i.x{background:transparent}
G .scr .mn-tg:not(.on),G .scr .mn-bars i:not(:last-child){background:var(--c3)}G .scr .mn-tg:not(.on)::after{background:#A9AEA6}
G .scr .mn-stk i:nth-child(3){background:#6A6F75}G .scr .mn-rb{stroke:var(--c3)}
G .scr :is(.mn-l,.mn-mh,.mn-s,.a-ls span,.mn-hd span){color:#B4B8B1!important}
G .scr .a-nm span{color:#8EFF01!important}
/* sezioni senza descrizione sotto il titolo (Fabio 28/12 16:58) */
html[data-ds="0"] body main :is(.t3-h .t3-d,.slot[data-s=intelligence] .hd>.c-side,.slot[data-s=perche] .pq-tx,.slot[data-s=adozione] .hd>.c-side,.slot[data-s=operativo] .hd>.c-side){display:none!important}
html[data-ds="0"] body main :is(.t3 .t3-g,.slot[data-s=intelligence] .lab.blk.ccl,.slot[data-s=perche] .g.p3.blk,.slot[data-s=adozione] .fc,.slot[data-s=operativo] .tm-pan.blk){margin-top:clamp(40px,4.4vw,64px)!important}
/* misura unica (Fabio 28/12 17:11): tutti i riquadri interni sono alti --u, stesso raggio, spazio e testi; ogni contenuto è alto 2 riquadri. Griglia 2 sopra, 3 sotto; «Attuale» resta come online */
H{--u:112px;--g:10px;--p:34px;display:grid!important;grid-template-columns:repeat(12,minmax(0,1fr));gap:20px!important}
K .hx-tl2,K .hx-tl2>div,K .hx-57{display:contents!important}
K .hx-c.hx-c{grid-column:span 4;margin:0!important;padding:var(--p)!important;gap:28px!important;display:flex!important;flex-direction:column;justify-content:space-between}
K .hx-at.hx-at{grid-column:span 7}K .mo.mo{grid-column:span 5}
K .hx-c .hx-t.hx-t{padding:0!important;min-height:0!important;font-size:clamp(22px,1.8vw,26px)!important;line-height:1.16}
K .hx-c.hx-c .scr.mn{flex:none!important;height:calc(var(--u)*2 + var(--g))!important;min-height:0!important;margin:0!important;padding:0!important;background:none!important;border-radius:0!important;overflow:visible}
K .scr .mn-v.on{height:100%;padding:0!important}
K .hx-at.hx-at .scr.mn{background:var(--c2)!important;border-radius:16px!important;padding:22px!important;overflow:hidden}
K .hx-at.hx-at .scr.mn.a5{background:none!important;padding:0!important}
K .m-gr,K .mn-g2{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-rows:var(--u);gap:var(--g)!important;height:auto;min-height:0!important}
K .mn-g2{grid-template-columns:repeat(2,minmax(0,1fr))}
K .m-gr>div,K .mn-g2 .mn-w{box-sizing:border-box;height:var(--u);min-height:0;padding:16px!important;border-radius:16px!important;border:0!important}
K .m-gr>div{display:flex;flex-direction:column;justify-content:space-between;align-items:flex-start;gap:0}
K .m-gr svg{width:22px;height:22px}K .m-gr b{font-size:15px;line-height:1.15;letter-spacing:-.03em}
K .mn-g2 .mn-w{display:grid!important;grid-template-columns:minmax(0,1fr) auto;grid-template-rows:auto 1fr;align-items:end;gap:0 8px}
K .mn-g2 .mn-l{grid-column:1/-1;align-self:start;margin:0;font-size:13px!important;line-height:1.2;letter-spacing:-.01em!important;text-transform:none!important;font-weight:500}
K .mn-g2 .mn-k{font-size:26px!important;line-height:1;letter-spacing:-.045em;margin:0}
K .mn-g2 .mn-wr{grid-column:1/-1;display:flex;flex-direction:row-reverse;justify-content:space-between;align-items:flex-end;gap:6px;margin:0}
K .mn-g2 .mn-rg.sm{width:34px!important;height:34px!important}K .mn-g2 .mn-bars.sm{width:44px;height:34px;gap:3px;margin:0}K .mn-g2 .mn-bars i{border-radius:2px}
K .mn-g2 .mn-stk{grid-column:1/-1;margin:0 0 24px;width:100%}K .mn-g2 .mn-s{grid-column:1/-1;grid-row:2;margin:0;font-size:12.5px;line-height:1;white-space:nowrap;letter-spacing:-.02em}K .mn-g2 .mn-stk{grid-row:2}
K .hx-ls{display:grid;grid-template-rows:repeat(3,minmax(0,1fr));gap:var(--g);height:100%}
K .hx-r.hx-r .hx-li.hx-li{box-sizing:border-box;padding:0 16px!important;border:0!important;border-radius:16px;background:var(--c2);display:flex;align-items:center;justify-content:space-between}K .hx-r.hx-r .hx-li b{font-size:15px;letter-spacing:-.03em}
K .mn2 .mn-c{height:100%;min-height:0!important;padding:0;display:block}
K .mn-mx.mn-mx{height:100%;grid-template-columns:34px repeat(4,minmax(0,1fr))!important;grid-template-rows:14px repeat(4,minmax(0,1fr));gap:8px!important}
K .mn-mx.mn-mx i{height:100%!important;border-radius:10px!important}K .mn-mx .mn-mh{font-size:12px!important;letter-spacing:0;justify-self:center}K .mn-mx .mn-mh:nth-child(5n+1){justify-self:start}
@media(max-width:600px){K .mn2 .mn-mx.mn-mx{gap:0!important;grid-template-rows:20px repeat(4,minmax(0,1fr))}K .mn-mx.mn-mx i{width:41px!important;height:41px!important;border-radius:10px!important}}
/* My Agent nel nuovo formato */
K .hx-at .a-c.a-c{min-height:0;height:100%}
K .a1 .a-c{gap:12px}K .a1.a1 .mn-q{font-size:17px!important;padding:13px 18px!important}K .a1 .a-pg{width:88px;padding:9px 9px;border-radius:5px}K .a1 .a-pg i{height:2.5px}K .a1 .a-pg i.h{height:5px}K .a1 .a-nm{font-size:17px}K .a1 .a-nm span{font-size:15px}
K .a-ls>div{flex:1;padding:0;font-size:17px;gap:14px;border-color:rgba(238,242,234,.12)}K .a-ls{height:100%}K .a-ls>div:nth-child(n+4){display:none}K .a-ls>div:nth-child(3){border:0}K .a-ls span{font-size:15px}K .a-ls time{width:62px}
K .a-in{padding:0}K .a-in b{font-size:38px}K .a-in i{width:56px;height:56px}K .a-in svg{width:26px}
K .a4 .a-c{display:grid;grid-template-columns:auto auto;grid-template-rows:1fr 1fr;justify-content:center;gap:14px 36px}K .a4 .a-pg{grid-row:1/3;width:146px;height:190px;aspect-ratio:auto;box-sizing:border-box;padding:16px 15px}K .a4 .a-tt{align-self:end;font-size:22px}K .a4 .a-bt{align-self:start}K .a-bt span{padding:11px 20px;font-size:15px}
K .a-kp{grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:none;gap:var(--g);height:100%;min-height:0}K .a-kp>div{box-sizing:border-box;flex-direction:column;align-items:flex-start;justify-content:space-between;padding:18px;border-radius:16px;border:0}K .a-kp p{font-size:15px}K .a-kp b{font-size:56px}
@media(max-width:1240px) and (min-width:1101px){H{--p:26px;--u:104px}K .m-gr>div,K .mn-g2 .mn-w{padding:14px 13px!important}K .m-gr b{font-size:14px}K .mn-g2 .mn-k{font-size:22px!important}K .mn-g2 .mn-s{font-size:11.5px}K .mn-g2 .mn-bars.sm{width:34px}}
@media(max-width:1100px){H{--p:28px}K .hx-c.hx-c{grid-column:span 6}K .hx-at.hx-at{grid-column:1/-1}}
@media(max-width:700px){H{--p:24px;--u:98px;--g:8px;gap:12px!important}K .hx-c.hx-c{grid-column:1/-1;gap:22px!important}K .hx-c .hx-t.hx-t{font-size:22px!important}
K .hx-at.hx-at .scr.mn{padding:16px!important}K .m-gr>div,K .mn-g2 .mn-w{padding:13px 11px!important}K .m-gr b{font-size:14px}K .mn-g2 .mn-k{font-size:22px!important}K .mn-g2 .mn-s{font-size:11px}K .mn-g2 .mn-bars.sm{width:36px}
K .a4 .a-c{gap:10px 18px}K .a4 .a-pg{width:104px;height:138px;padding:11px 10px}K .a4 .a-pg i{height:3px}K .a4 .a-pg i.h{height:6px}K .a4 .a-tt{font-size:17px}K .a4 .a-bt{flex-direction:column;gap:6px}K .a-bt span{padding:7px 15px;font-size:14px;text-align:center}
K .a1.a1 .mn-q{font-size:15px!important;padding:11px 14px!important}K .a1 .a-pg{width:76px}K .a1 .a-nm{font-size:15px}K .a-in b{font-size:28px}K .a-in i{width:48px;height:48px}K .a-ls>div{font-size:15px}K .a-kp>div{padding:13px 11px}K .a-kp p{font-size:13px}K .a-kp b{font-size:42px}}
@media(max-width:1240px) and (min-width:1101px){K .a4 .a-pg{width:132px;height:168px}}
@media(max-width:1100px){K .mn-g2 .mn-bars.sm{display:none}K .mn-g2 .mn-s{font-size:11.5px;letter-spacing:-.03em}}
@media(max-width:850px) and (min-width:701px){K .mn-g2 .mn-w{padding:14px 12px!important}K .mn-g2 .mn-s{font-size:11px}}
/* telefono: testi più grandi, etichette su una riga (Fabio 28/12 17:12) */
@media(max-width:700px){H{--u:106px}K .hx-c .hx-t.hx-t{font-size:24px!important}K .m-gr b,K .hx-r.hx-r .hx-li b{font-size:15.5px}K .mn-g2 .mn-l{font-size:14px!important;white-space:nowrap}K .mn-g2 .mn-k{font-size:26px!important}K .mn-g2 .mn-s{font-size:11.5px}K .mn-mx .mn-mh{font-size:13px!important}
K .a4 .a-tt{font-size:18px}K .a-bt span{font-size:15px}K .a-ls>div,K .a1.a1 .mn-q,K .a1 .a-nm{font-size:16px!important}K .a-ls span{font-size:15px}K .a-kp p{font-size:13.5px;white-space:nowrap;letter-spacing:-.045em}K .a-kp>div{padding:13px 9px}}
@media(max-width:380px){K .m-gr b{font-size:14.5px}K .m-gr>div{padding:13px 9px!important}K .mn-g2 .mn-s{font-size:10.5px}K .a-kp p{font-size:12px}}
/* Costo per mese: solo la cifra, su una riga (Fabio 28/12 17:15) */
K .mn-g2 .mn-bars.sm{display:none!important}K .mn-g2 .mn-w>.mn-k{grid-column:1/-1;white-space:nowrap}
@media(max-width:480px){K .mn-g2 .mn-s{display:none}K .mn-g2 .mn-stk{margin-bottom:8px}}
@media(max-width:700px){K .a-kp{grid-template-columns:none;grid-template-rows:repeat(3,minmax(0,1fr))}K .a-kp>div{flex-direction:row;align-items:center;padding:0 16px}K .a-kp p{font-size:15.5px;letter-spacing:-.03em}K .a-kp b{font-size:30px}}
@media(max-width:380px){K .a4 .a-pg{width:84px;height:112px}K .a4 .a-c{gap:10px 14px}K .a4 .a-tt{font-size:16px}K .mn-g2 .mn-l{font-size:13px!important}}
/* AI Module: quattro moduli (Inbox, Report, Deadline, Search), riquadri identici a quelli di AI Governance (Fabio 28/12 17:25) */
K .m-gr{grid-template-columns:repeat(2,minmax(0,1fr))}K .m-gr>div:nth-child(2),K .m-gr>div:nth-child(4){display:none}K .m-gr b br{display:none}K .m-gr b{white-space:nowrap}
@media(min-width:1101px){H{--u:124px}K .hx-at.hx-at{grid-column:span 8}K .mo.mo{grid-column:span 4}}
@media(min-width:1101px) and (max-width:1300px){H{--u:108px;--p:24px}K .m-gr>div,K .mn-g2 .mn-w{padding:14px 13px!important}}
.hxb .hxg{flex-basis:100%;display:flex;justify-content:center;align-items:center;gap:2px;border-top:1px solid rgba(255,255,255,.1);margin-top:4px;padding-top:4px}.hxg span{font:500 12.5px 'Hanken Grotesk',system-ui,sans-serif;color:#C9CCC6;padding:0 8px 0 4px}.hxb .hxg button{padding:0 11px;min-width:34px;flex:none}.hxb .hxg .hxd{display:flex;align-items:center;gap:8px;margin-left:6px;border-left:1px solid rgba(255,255,255,.14);border-radius:0;padding:0 8px 0 14px;background:none!important;color:#C9CCC6!important}.hxd i{width:30px;height:18px;border-radius:9px;background:#4A4D4F;position:relative;transition:background .2s}.hxd i::after{content:'';position:absolute;left:2px;top:2px;width:14px;height:14px;border-radius:50%;background:#EEF2EA;transition:transform .2s}@media(min-width:601px){.hxb{width:430px!important;max-width:none!important;box-sizing:border-box}}@media(max-width:600px){.hxb{width:calc((100vw - 16px)/1.15)!important;box-sizing:border-box}.hxb .hxg button{padding:0 9px;min-width:30px}.hxb .hxg .hxd{padding:0 2px 0 10px;margin-left:4px}.hxg span{padding-left:0}}.hxd[aria-checked=true] i{background:#8EFF01}.hxd[aria-checked=true] i::after{transform:translateX(12px);background:#0D0E0F}
'''.replace('H{','html[data-hx]:not([data-hx="0"]) body main .slot[data-s=intelligence] section.ic4s.pal .hx.hx{').replace('K .','html[data-hx]:not([data-hx="0"]) body main .slot[data-s=intelligence] section.ic4s.pal .hx.hx .').replace('G .',':is(html[data-gr="1"],html[data-gr="2"],html[data-gr="3"]) body main .slot[data-s=intelligence] section.ic4s.pal .hx.hx .')+b[b.index('#ck{display:none'):b.index("'''+(QUI/'barra.css')")]+(QUI/'testi.css').read_text().replace('T ','html[data-hx]:not([data-hx="0"]) body.body ').replace('body.body','body:not(#_)')+(QUI/'barra.css').read_text()
JS=b[b.index("JS='''")+6:b.index("})();'''",b.index("JS='''"))+5]
JS=JS[:JS.index("(function(){var c=document.querySelectorAll('.slot[data-s=perche]")]+JS[JS.index("if(!location.hash)"):]
JS=JS.replace('dm-gerarchia5','dm-agente1')
JS+='''(function(){var R=document.documentElement,B=document.querySelector('.hxg');function s(v){R.setAttribute('data-gr',v);[].forEach.call(B.querySelectorAll('button'),function(b){if(b.dataset.g)b.setAttribute('aria-pressed',b.dataset.g===v)});try{localStorage.setItem('dm-grigi1',v)}catch(e){}}
var v='1';try{v=localStorage.getItem('dm-grigi1')||'1'}catch(e){}s(v);B.addEventListener('click',function(e){e.stopPropagation();var b=e.target.closest('button');if(b&&b.dataset.g)s(b.dataset.g)})})();
(function(){var R=document.documentElement,B=document.querySelector('.hxd');function s(v){R.setAttribute('data-ds',v);B.setAttribute('aria-checked',v==='1');try{localStorage.setItem('dm-descr1',v)}catch(e){}window.dispatchEvent(new Event('resize'))}
var v='0';try{v=localStorage.getItem('dm-descr1')||'0'}catch(e){}s(v);B.addEventListener('click',function(e){e.stopPropagation();s(R.getAttribute('data-ds')==='1'?'0':'1')})})();'''
BAR='<div class="hxb" role="group" aria-label="Alternative per My Agent e per i grigi interni"><p aria-live="polite"></p>'+''.join(f'<button type="button" data-v="{n}" title="{t}">{n or "Attuale"}</button>' for n,t in enumerate(['Come online']+[t for t,_ in S]))+'<div class="hxg"><span>Interni</span>'+''.join(f'<button type="button" data-g="{n}">{t}</button>' for n,t in enumerate(['Nero','A','B','C']))+'<button type="button" class="hxd" role="switch" aria-checked="false">Descrizioni<i></i></button></div></div>'
q='#mb,.mqs-tab,.mqs-menu,.mqs-m,[class^="mqs-"],#sb';assert q in h;h=h.replace(q,'#mb,#sb',1)
k=h.rindex('</body>');h=h[:k]+'<style>'+CSS+'</style>'+BAR+'<script>'+JS+'</script>'+h[k:]
h=re.sub(r'<title>.*?</title>','<title>Dmood · Gerarchia di Dmood Intelligence</title><meta name="claude:search" content="Prova del sito Dmood con sei contenuti più essenziali per My Agent nella sezione Dmood Intelligence, da confrontare dalla barra in basso.">',h,count=1,flags=re.S)
(OUT/'index.html').write_text(h)
for d in('loghi','manifesto'):shutil.copytree(SRC/d,OUT/d,dirs_exist_ok=True)
