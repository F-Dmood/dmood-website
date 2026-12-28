# PDF del Manifesto Dmood (testo di Fabio 2026-12-25, testi.py), stile del PDF originale: copertina e intro grafite, punti su carta #F5F5F3.
# python3 build_pdf.py -> manifesto_pdf.html -> ../sito-finale/manifesto/Dmood-Manifesto.pdf (chrome headless)
import re,subprocess
exec(open('/mnt/project-files/sito-ai-first/manifesto/testi.py').read())
def svg(path,cls):
    s=open(path).read();s=re.sub(r'<\?xml.*?\?>','',s);s=re.sub(r'<metadata.*?</metadata>','',s,flags=re.S);s=re.sub(r'xmlns:c2pa="[^"]*"','',s)
    s=s.replace('fill="black"','fill="currentColor"')
    return re.sub(r'<svg ([^>]*?)width="\d+" height="\d+"',rf'<svg \1class="{cls}"',s,count=1)
BR=f'<div class="br">{svg("/mnt/project-files/brand/Logo_Dmood.svg","logo")}<span>AI Business Engineering</span></div>'
G={'fl':'<rect x="3" y="3.5" width="11" height="5" rx="2.5"/><rect x="7" y="9.5" width="11" height="5" rx="2.5"/><rect x="10" y="15.5" width="11" height="5" rx="2.5"/>',
'ps':'<circle cx="12" cy="7.5" r="4.5"/><path d="M4 21a8 8 0 0 1 16 0z"/>',
'ag':'<path fill-rule="evenodd" d="M9 3h6a6 6 0 0 1 6 6v6a6 6 0 0 1-6 6H9a6 6 0 0 1-6-6V9a6 6 0 0 1 6-6zm3 5a4 4 0 1 0 0 8 4 4 0 0 0 0-8z"/>',
'dp':'<rect x="3" y="3" width="8" height="8" rx="3"/><rect x="13" y="3" width="8" height="8" rx="4"/><rect x="3" y="13" width="8" height="8" rx="4"/><rect x="13" y="13" width="8" height="8" rx="3"/>',
'co':'<circle cx="7" cy="12" r="4.5"/><circle cx="17" cy="12" r="4.5"/><rect x="7" y="10.3" width="10" height="3.4" rx="1.7"/>',
'sw':'<rect x="3" y="4" width="7" height="16" rx="3"/><rect x="12" y="4" width="9" height="4.6" rx="2.3"/><rect x="12" y="9.7" width="9" height="4.6" rx="2.3"/><rect x="12" y="15.4" width="9" height="4.6" rx="2.3"/>',
'lk':'<rect x="4" y="10" width="16" height="11" rx="3"/><path d="M7.5 10V8a4.5 4.5 0 0 1 9 0v2h-2.6V8a1.9 1.9 0 0 0-3.8 0v2z"/>',
'go':'<path d="M12 2.5l8.5 3.2v6.1c0 5.2-3.6 8.6-8.5 9.7-4.9-1.1-8.5-4.5-8.5-9.7V5.7z"/>',
'di':'<rect x="3" y="10" width="5" height="10" rx="2"/><rect x="10" y="6" width="5" height="14" rx="2"/><path d="M17 3h1a3 3 0 0 1 3 3v14h-4z"/>',
'pe':'<path d="M3 6h9a6 6 0 0 1 6 6 6 6 0 0 1-6 6H3z"/>'}
ICS=['fl','ps','ag','dp','co','sw','lk','go','di','pe']
ps=lambda xs:''.join(f'<p{" class=em" if i==len(xs)-1 else ""}>{x}</p>' for i,x in enumerate(xs))
pages=[];n=[0]
def page(body,dark=False,num=True):
    n[0]+=1
    pages.append(f'<section class="pg{" dk" if dark else ""}"><header class="hd">{BR}<span>Il Manifesto Dmood</span></header><div class="ct">{body}</div><footer class="ft">{n[0] if num and n[0]>1 else ""}</footer></section>')
page(f'<div class="cv"><p class="lab">Il Manifesto Dmood</p><h1>{SUB}</h1></div><div class="mt"><span>Dmood S.r.l.</span><span>Dicembre 2026</span></div>',True)
page(f'<p class="lab">Il Manifesto Dmood</p><h2 class="big">{INTRO_H}</h2><div class="lo">{ps(INTRO)}</div>',True)
def pt(i):
    h,xs=P[i];return f'<article class="pt"><div class="ph"><span class="nm">{i+1:02d}</span><span class="ic"><svg viewBox="0 0 24 24">{G[ICS[i]]}</svg></span></div><h3>{h}</h3>{ps(xs)}</article>'
for i in range(0,10,2):page(pt(i)+pt(i+1))
page(f'<p class="lab">Il nostro impegno</p><h2 class="big">{IMP_H}</h2><div class="lo">{ps(IMP)}</div>',True)
page(f'<div class="cv"><p class="lab">Il Manifesto Dmood</p><h1>AI Business Engineering.</h1></div><div class="mt"><span>Dmood S.r.l.</span><span>Dicembre 2026</span></div>',True,False)
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0}body{font-family:'Hanken Grotesk',sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:210mm;height:297mm;background:#F5F5F3;color:#121314;padding:12mm 16mm 12mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden;position:relative}
.pg.dk{background:#121314;color:#F2F4F0}
.hd{display:flex;justify-content:space-between;align-items:flex-start;padding-bottom:8mm;border-bottom:.3mm solid #D8D9D4}.dk .hd{border-color:rgba(242,244,240,.18)}
.hd>span{font-size:6.5pt;letter-spacing:.12em;text-transform:uppercase;color:#8A8C88;padding-top:1mm}
.br .logo{height:3.2mm;width:auto;display:block}.br span{display:block;font-size:5.2pt;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin-top:1.2mm}
.ct{flex:1;display:flex;flex-direction:column;padding-top:6mm}
.ft{text-align:right;font-size:7pt;font-weight:600;height:4mm}
.lab{color:#8EFF01;font-size:9pt;font-weight:500;margin:0 0 10mm}
.cv{flex:1;display:flex;flex-direction:column;justify-content:center}
.cv h1{font-size:40pt;line-height:1.02;letter-spacing:-.035em;font-weight:600;margin:0;max-width:150mm}
.mt{display:flex;justify-content:space-between;font-size:8pt;border-top:.3mm solid rgba(242,244,240,.18);padding-top:4mm;color:#C8CBC6}
h2.big{font-size:30pt;line-height:1.05;letter-spacing:-.035em;font-weight:600;margin:0;max-width:150mm}
.lo{margin-top:auto;max-width:120mm}.lo p{font-size:10.5pt;line-height:1.55;color:#A3A6A1;margin:0 0 3.5mm}.lo p.em{color:#F2F4F0;font-weight:600}
.pt{flex:1;display:flex;flex-direction:column}.pt+.pt{border-top:.3mm solid #D8D9D4;padding-top:5mm;margin-top:3mm}
.ph{display:flex;justify-content:space-between;align-items:flex-start}
.nm{font-size:30pt;font-weight:600;letter-spacing:-.04em;color:#8A8C88;line-height:1}
.ic{width:8mm;height:8mm;border-radius:2mm;background:#D8D9D4;display:grid;place-items:center}.ic svg{width:4.2mm;height:4.2mm;fill:#4A4C49}
.pt h3{font-size:17pt;line-height:1.15;letter-spacing:-.02em;font-weight:600;margin:4mm 0 4mm;max-width:150mm}
.pt p{font-size:9.6pt;line-height:1.55;color:#55585A;margin:0 0 2.2mm;max-width:150mm;letter-spacing:.005em}.pt p.em{color:#121314;font-weight:600}
'''
html=f'''<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><title>Il Manifesto Dmood</title>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'''
open('manifesto_pdf.html','w').write(html)
