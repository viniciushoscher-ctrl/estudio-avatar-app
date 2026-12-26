#!/bin/bash
# fim.sh NN musicas: depois do render, encaixa o pedido de inscrição, refaz os blocos cortados, som, capítulos, 4K, 720p e legenda
v=$1; PY=/home/user/ve/bin/python; C=/home/user/cine; cd /home/user/v$v; set -e
$PY $C/encaixa.py $v; $PY $C/blocos.py $v; $PY $C/mix2.py $v $2
cp pecas.json /home/user/prod/walt/video$v/; cd /home/user/prod; python3 walt/montagem/capitulos.py $v; python3 $C/creditos.py $v $2
cd /home/user/v$v; ffmpeg -v error -y -f concat -safe 0 -i r4k/lista.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart r4k/video.mp4
$PY $C/entrega.py $v; echo FIM-TUDO
