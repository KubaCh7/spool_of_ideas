#!/bin/bash
# sklada strone do public/: strona, dane i obrazki z ../polski i ../english (bez kopii w repo)
set -e
cd "$(dirname "$0")"
rm -rf public && mkdir -p public/i
cp index.html druk.html dane.json ikona.svg public/
cd ..
# tylko obrazki, ktorych uzywa strona
grep -oE '(polski|english)/[^"]+\.jpg' strona/dane.json | sort -u | tr '\n' '\0' | xargs -0 cp --parents -t strona/public/i
du -sh strona/public
