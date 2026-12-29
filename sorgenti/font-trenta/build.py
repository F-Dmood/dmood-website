# 30 abbinamenti di font sul sito online (Fabio, 2026-12-29). Contenitore con selettore dispositivi + barra font; il sito resta in sito.html.
import json,pathlib,re,shutil
Q=pathlib.Path(__file__).parent;S=Q.parent
# nome, gruppo, titoli (famiglia, peso, spaziatura, variazioni), testo, query Google Fonts
F=[
('Attuale','Hanken Grotesk',("'Hanken Grotesk'",600,'-.02em',''),"'Hanken Grotesk'",''),
('Albert Sans','Grotesk neutro',("'Albert Sans'",600,'-.03em',''),"'Albert Sans'",'Albert+Sans:wght@400..700'),
('Reddit Sans','Grotesk neutro',("'Reddit Sans'",650,'-.025em',''),"'Reddit Sans'",'Reddit+Sans:wght@400..800'),
('SUSE','Grotesk neutro',("'SUSE'",600,'-.03em',''),"'SUSE'",'SUSE:wght@400..700'),
('Public Sans','Grotesk neutro',("'Public Sans'",650,'-.03em',''),"'Public Sans'",'Public+Sans:wght@400..800'),
('Libre Franklin','Grotesk istituzionale',("'Libre Franklin'",600,'-.03em',''),"'Libre Franklin'",'Libre+Franklin:wght@400..700'),
('Jost','Geometrico',("'Jost'",500,'-.02em',''),"'Jost'",'Jost:wght@400..700'),
('Questrial e Mulish','Geometrico morbido',("'Questrial'",400,'-.02em',''),"'Mulish'",'Questrial&family=Mulish:wght@400..700'),
('Josefin Sans e Lato','Geometrico classico',("'Josefin Sans'",600,'-.01em',''),"'Lato'",'Josefin+Sans:wght@400..700&family=Lato:wght@400;700'),
('Parkinsans e Albert Sans','Geometrico contemporaneo',("'Parkinsans'",600,'-.03em',''),"'Albert Sans'",'Parkinsans:wght@400..800&family=Albert+Sans:wght@400..700'),
('Geologica','Geometrico tecnico',("'Geologica'",600,'-.03em',''),"'Geologica'",'Geologica:wght@400..700'),
('Oswald e Source Sans 3','Stretto editoriale',("'Oswald'",500,'0',''),"'Source Sans 3'",'Oswald:wght@400..700&family=Source+Sans+3:wght@400..700'),
('Bebas Neue e Inter','Stretto manifesto',("'Bebas Neue'",400,'.01em',''),"'Inter'",'Bebas+Neue&family=Inter:wght@400..700'),
('Antonio e Inter','Stretto moderno',("'Antonio'",600,'0',''),"'Inter'",'Antonio:wght@400..700&family=Inter:wght@400..700'),
('Sofia Sans Condensed e Sofia Sans','Stretto morbido',("'Sofia Sans Condensed'",650,'-.01em',''),"'Sofia Sans'",'Sofia+Sans+Condensed:wght@400..800&family=Sofia+Sans:wght@400..700'),
('Anton e Karla','Stretto pesante',("'Anton'",400,'.005em',''),"'Karla'",'Anton&family=Karla:wght@400..700'),
('Encode Sans Expanded','Largo',("'Encode Sans Expanded'",600,'-.03em',''),"'Encode Sans'",'Encode+Sans+Expanded:wght@400..700&family=Encode+Sans:wght@400..700'),
('Saira largo','Largo dinamico',("'Saira'",600,'-.02em',"'wdth' 125"),"'Saira'",'Saira:wdth,wght@50..125,400..700'),
('Lexend Exa e Lexend','Largo leggibile',("'Lexend Exa'",500,'-.04em',''),"'Lexend'",'Lexend+Exa:wght@400..700&family=Lexend:wght@400..700'),
('Michroma e Exo 2','Largo tecnico',("'Michroma'",400,'-.02em',''),"'Exo 2'",'Michroma&family=Exo+2:wght@400..700'),
('Anybody largo e Inter','Largo espressivo',("'Anybody'",700,'-.03em',"'wdth' 130"),"'Inter'",'Anybody:wdth,wght@50..150,400..800&family=Inter:wght@400..700'),
('DM Mono e DM Sans','Tecnico',("'DM Mono'",500,'-.04em',''),"'DM Sans'",'DM+Mono:wght@400;500&family=DM+Sans:wght@400..700'),
('Azeret Mono e Inter Tight','Tecnico preciso',("'Azeret Mono'",600,'-.06em',''),"'Inter Tight'",'Azeret+Mono:wght@400..700&family=Inter+Tight:wght@400..700'),
('Tomorrow','Tecnico squadrato',("'Tomorrow'",600,'-.02em',''),"'Tomorrow'",'Tomorrow:wght@400;500;600'),
('Bai Jamjuree','Tecnico morbido',("'Bai Jamjuree'",600,'-.02em',''),"'Bai Jamjuree'",'Bai+Jamjuree:wght@400;500;600;700'),
('Radio Canada Big','Umanista',("'Radio Canada Big'",600,'-.025em',''),"'Radio Canada Big'",'Radio+Canada+Big:wght@400..700'),
('Tenor Sans e Nunito Sans','Umanista elegante',("'Tenor Sans'",400,'-.01em',''),"'Nunito Sans'",'Tenor+Sans&family=Nunito+Sans:wght@400..700'),
('Playfair Display e Inter','Serif editoriale',("'Playfair Display'",600,'-.02em',''),"'Inter'",'Playfair+Display:wght@400..800&family=Inter:wght@400..700'),
('Cormorant e Hanken Grotesk','Serif di lusso',("'Cormorant Garamond'",600,'-.01em',''),"'Hanken Grotesk'",'Cormorant+Garamond:wght@500;600;700'),
('Gloock e Inter Tight','Serif contrastato',("'Gloock'",400,'-.02em',''),"'Inter Tight'",'Gloock&family=Inter+Tight:wght@400..700'),
('Young Serif e Instrument Sans','Serif caldo',("'Young Serif'",400,'-.02em',''),"'Instrument Sans'",'Young+Serif&family=Instrument+Sans:wght@400..700'),
('Geist come Marketers','Grotesk contemporaneo',("'Geist'",500,'-.035em',''),"'Geist'",'Geist:wght@400..700'),
]
D=[dict(n=n,g=g,h=h[0],hw=h[1],hl=h[2],hv=h[3],b=b,q=q) for n,g,h,b,q in F]
w=(S/'switcher/index.html').read_text()
w=re.sub(r'<div id="nv">.*?</script>','<div id="nv"></div><div id="fl"></div><script>window.FT='+json.dumps(D,ensure_ascii=False)+';</script><script>'+(Q/'ft.js').read_text()+'</script>',w,1,flags=re.S)
w=w.replace('</style>',(Q/'ft.css').read_text()+'</style>',1).replace('<title>Dmood · anteprima</title>','<title>Dmood · 30 font</title>')
(Q/'out').mkdir(exist_ok=True);(Q/'out/index.html').write_text(w);shutil.copy(S/'sito-pulito/index.html',Q/'out/sito.html')
for d in ('loghi','manifesto'):shutil.copytree(S/'sito-pulito'/d,Q/'out'/d,dirs_exist_ok=True)
print(len(D))
