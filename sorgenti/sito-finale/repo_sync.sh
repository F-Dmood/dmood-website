#!/bin/bash
# Copia la versione pulita e i sorgenti nel repository e la invia a GitHub (git) e Bitbucket (API src).
# Uso: repo_sync.sh "messaggio"
set -e; MSG="${1:-Aggiornamento sito}"; R=/home/user/dmood-website; S=/mnt/project-files/sito-ai-first
[ -d $R/.git ] || git clone https://github.com/F-Dmood/dmood-website $R
cp $S/sito-pulito/index.html $R/; cp -r $S/sito-pulito/loghi $S/sito-pulito/manifesto $R/
cd $S && find . \( -name '*.py' -o -name '*.css' -o -name '*.js' -o -name '*.sh' \) -not -path '*/node_modules/*' -size -2M -print0 | while IFS= read -r -d '' f; do mkdir -p "$R/sorgenti/$(dirname "$f")"; cp "$f" "$R/sorgenti/$f"; done
cd $R; git add -A; CH=$(git diff --cached --name-only); [ -z "$CH" ] && { echo nessuna modifica; exit 0; }
git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -m "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012jb7XDbT9TEcZQzaRaef8Z"; git push -q origin main
echo "$CH" > /tmp/ch; split -l 40 /tmp/ch /tmp/chp_; for p in /tmp/chp_*; do a=(); while IFS= read -r f; do a+=(-F "/$f=@$f"); done < $p
 echo "bitbucket $(curl -s -o /dev/null -w '%{http_code}' -X POST https://api.bitbucket.org/2.0/repositories/dmood/dmood-website/src --form-string "message=$MSG" --form-string branch=main "${a[@]}")"; done; rm -f /tmp/chp_*
