# Icone nelle sezioni chiare (Fabio, 2026-12-15): la tessera scura stacca troppo; opzioni più minimali, sempre tessera + icona.
# html.iclN (2..12) nelle sezioni chiare (.mpl = Cos'è l'AI First, .paper = Il modello operativo), escluso il tutto scuro (html.dkt).
OPT=[('Attuale','Tessera scura, icona lime'),('Grigio chiaro','Tessera grigio chiaro, icona nera'),('Bianco a filetto','Tessera bianca con bordo sottile'),('Tono su tono','Tessera appena velata, icona grigia'),('Solo contorno','Tessera trasparente con bordo'),('Verde tenue','Tessera salvia chiara, icona verde scuro'),('Bianco con ombra','Tessera bianca sollevata'),('Piccola','Tessera più piccola, grigio chiaro'),('Grigi · tenue','Tessera e icona grigio chiaro'),('Grigi · medio','Tessera grigia, icona grigio medio'),('Grigi · deciso','Tessera grigia più scura, icona grafite'),('Grigi · in rilievo','Tessera più chiara del fondo, icona grigia'),('Carta','Tessera color carta, icona grigio caldo'),('Carta · tinta','Tessera carta più tinta, icona grigio caldo scuro')]
S="html.icl{n}:not(.dkt) main :is(.mpl,.paper) .ic"
R={2:'background:#E6E7E3!important;color:#121314!important',
 3:'background:#FFFFFF!important;color:#121314!important;box-shadow:inset 0 0 0 1px rgba(18,19,20,.10)!important',
 4:'background:rgba(18,19,20,.06)!important;color:#5E605D!important',
 5:'background:transparent!important;color:#121314!important;box-shadow:inset 0 0 0 1px #CFD0CB!important',
 6:'background:#E2EADD!important;color:#2C4A2E!important',
 7:'background:#FFFFFF!important;color:#121314!important;box-shadow:0 1px 2px rgba(18,19,20,.06),0 8px 18px -10px rgba(18,19,20,.18)!important',
 9:'background:#E6E7E3!important;color:#A3A5A0!important',
 10:'background:#E1E2DE!important;color:#7A7C78!important',
 11:'background:#D8D9D4!important;color:#4A4C49!important',
 12:'background:#F9F9F7!important;color:#8A8C88!important;box-shadow:inset 0 0 0 1px rgba(18,19,20,.06)!important',
 13:'background:#E6E5DF!important;color:#9A9991!important',
 14:'background:#DCDDD6!important;color:#6E7069!important',
 8:'background:#E9EAE6!important;color:#121314!important;width:40px!important;height:40px!important;border-radius:12px!important'}
CSS='\n'+'\n'.join(S.format(n=n)+'{'+v+'}' for n,v in R.items())+'\nhtml.icl8:not(.dkt) main :is(.mpl,.paper) .ic svg{width:20px!important;height:20px!important}\n'+'\n'.join(S.format(n=n)+' svg{filter:none!important}' for n in R)+'\n'
