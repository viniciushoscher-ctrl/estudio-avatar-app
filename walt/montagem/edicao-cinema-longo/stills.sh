#!/bin/bash
# stills.sh NN : fotos do vídeo inteiro (3,3 s) em 4 partes ao mesmo tempo, depois folhas /tmp/cNN_*.jpg
v=$1; cd /home/user/v$v; PY=/home/user/ve/bin/python; mkdir -p conf
n=$($PY -c "import json;print(len(json.load(open('shots.json'))))"); q=$(( (n+3)/4 ))
for i in 0 1 2 3; do a=$((i*q)); b=$((a+q-1)); [ $b -ge $n ] && b=$((n-1)); QUADROS=3.3 $PY /home/user/cine/cinema2.py 432 conf $a $b > /tmp/st$v-$i.log 2>&1 & done; wait
$PY /home/user/cine/conf.py conf /tmp/c${v}_ 10 80; ls conf | wc -l; tail -qn1 /tmp/st$v-*.log
