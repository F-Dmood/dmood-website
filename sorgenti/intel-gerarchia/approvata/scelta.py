# Interni dei cinque componenti Dmood Intelligence scelti da Fabio nella pagina di prova (28/12). Ultimo passo sull'HTML finale, dopo apply_griglia.
# SCELTA = numeri nell'ordine My Agent, AI Module, AI Flow, AI Connect, AI Governance; 0 = interno attuale.
# Gli interni (pezzi.py) stanno in shadow DOM: il CSS del sito non li tocca e la pulizia non deve toglierli.
import re,pezzi
SCELTA=[1,6,10,2,1]  # Fabio 28/12 19:20, dagli screenshot
Z='html:root:root:root body:not(#_):not(#__) main .slot[data-s=intelligence] .hx.hx '
CSS=f"<style id=\"scelta\">{Z}.k5{{display:block;flex:none;height:calc(var(--u)*2 + var(--g));font-family:'Hanken Grotesk',system-ui,sans-serif}}</style>"
JS='<script>document.querySelectorAll(".k5>template").forEach(function(t){var r=t.parentNode.attachShadow({mode:"open"});r.appendChild(t.content);t.remove()})</script>'
def apply_scelta(h,S=None):
    S=S or SCELTA
    if not S or len(S)!=5:raise SystemExit('scelta.py: mancano i cinque numeri di Fabio')
    if 'id="scelta"' in h:return h
    N=pezzi.tutti(1);W=pezzi.tutti(1,True)[0][1];p=h.index('<div class="slot" data-s="intelligence"')
    for c,n in enumerate(S):
        p=h.index('<article class="hx-c',p);j=h.index('</article>',p)
        if n:
            s=N[c][1][n-1][1]
            if c==0:s='<style>.d{display:none}.d,.t{height:100%}@media(min-width:1000px){.d{display:block}.t{display:none}}</style><div class="t">'+s+'</div><div class="d">'+W[n-1][1]+'</div>'
            k=h.index('<div class="scr mn',p,j);x='<div class="k5"><template shadowrootmode="open">'+s+'</template></div>'
            h=h[:k]+x+h[j:];j=k+len(x)
        p=j
    k=h.rindex('</body>');return h[:k]+CSS+JS+h[k:]
