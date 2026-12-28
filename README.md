# Sito Dmood

Sito statico: `index.html` con le cartelle `loghi/` e `manifesto/`. Si pubblica così com'è, senza build (per esempio su Vercel come progetto statico).

- Le CTA «Parliamone» aprono il calendario Cal.com `dmood/30min`.
- `sorgenti/` contiene gli script che generano la pagina. La pipeline è `sito-finale/assemble.py` (pagina con le prove), poi `sito-finale/pulito.py` (versione pubblicabile, senza configuratori). Gli script usano i percorsi della cartella di lavoro originale.
