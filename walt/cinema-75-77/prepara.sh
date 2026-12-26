#!/bin/bash
# prepara.sh NN mus1,mus2,...: depois das imagens prontas, faz profundidade, plano, telas e som do vídeo NN
set -e
N=$1; D=/home/user/c$N; PY=/tmp/tts/bin/python; C=/home/user/cine; cd $D
$PY $C/prof.py 2>/dev/null
$PY plano.py
(cd /home/user/prod/walt/motor-iphone && python3 painel.py $N --pecas $D/pecas.json)
if [ $N = 76 ]; then $PY fotos.py; elif [ $N = 77 ] || [ $N = 90 ] || [ $N = 97 ] || [ $N = 106 ] || [ $N = 113 ] || [ $N = 115 ]; then python3 telas.py; else cp /home/user/prod/walt/motor-iphone/eventos-v$N.json eventos.json; fi
rm -rf fr; for p in 0 1 2 3; do node $C/quadros2.js . - $p/4 & done; wait
$PY $C/mix2.py $N $2
