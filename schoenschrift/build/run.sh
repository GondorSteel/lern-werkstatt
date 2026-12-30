#!/bin/zsh
# Usage: build/run.sh STYLE  — runs the generator in a locked-down container without bind mounts.
set -e
cd "$(dirname "$0")/.."
STYLE=${1:-LA}
C=$(docker create --network none --cap-drop ALL --security-opt no-new-privileges --memory 1g --pids-limit 200 -u 0 schoenschrift-build sleep 600)
trap 'docker rm -f $C >/dev/null' EXIT
docker start $C >/dev/null
docker exec -u 0 $C mkdir -p /fonts /build && docker exec -u 1000 $C mkdir -p /home/app/out
docker cp fonts/. $C:/fonts
docker cp build/make.py $C:/build/make.py
docker exec -u 1000 $C python /build/make.py $STYLE
docker exec -u 1000 $C sh -c 'cd /home/app/out && pdftoppm -r 60 -png Referenzblatt_*.pdf ref && pdftoppm -r 50 -png Uebungsblaetter_*.pdf pr'
mkdir -p Druckvorlagen && docker cp $C:/home/app/out/. Druckvorlagen/ && rm -f Druckvorlagen/*.png
