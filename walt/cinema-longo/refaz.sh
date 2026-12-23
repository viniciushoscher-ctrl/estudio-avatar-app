#!/bin/bash
# refaz.sh NN: depois de mudar cenas.txt ou telas, refaz planos, telas, letreiros e som
nn=$1; T=/home/user/trab/c$nn; P=/home/user/tts/bin/python; cd /home/user/estudio-avatar-app/walt/cinema-longo
$P som.py $nn $T && $P telas.py $nn $T; for i in 0 1 2 3; do node telas.js $T $i 4 & done; wait
$P grafs.py $nn $T && node grafs.js $T && $P mix.py $nn $T /home/user/trab/kit; echo FIM
