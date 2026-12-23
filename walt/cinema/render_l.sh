#!/bin/bash
# render_l.sh NN [ALTURA] (na pasta amNN): 24 partes, 4 em paralelo, por quadros iguais (um desligamento custa pouco); junta com o som em final-NN.mp4. Parte pronta é pulada.
V=$1; H=${2:-2160}; PY=${PY:-/home/user/venv/bin/python}; mkdir -p partes
[ -s partes/faixas.txt ] || $PY - <<'P' > partes/faixas.txt
import json
L=json.load(open('shots.json'));d=[s['fim']-s['ini'] for s in L];T=sum(d);N=24;a=0;ac=0;k=1
for i,x in enumerate(d):
    ac+=x
    if ac>=T*k/N or i==len(d)-1: print(k-1,a,i);a=i+1;k+=1
P
xargs -P4 -L1 bash -c '[ -e partes/ok$1 ] || { PRE=${PRE:-veryfast} '$PY' cinema_l.py '$H' partes/p$1.mp4 $2 $3 >partes/log$1 2>&1 && touch partes/ok$1; }' _ < partes/faixas.txt
for i in $(cut -d' ' -f1 partes/faixas.txt); do [ -e partes/ok$i ] || { echo "falhou parte $i"; exit 1; }; echo "file 'p$i.mp4'"; done > partes/lista.txt
ffmpeg -v error -y -f concat -safe 0 -i partes/lista.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart final-$V.mp4 || exit 1
# cópia leve (720p) feita junto com cada parte, para aprovar
if [ -z "$(cut -d" " -f1 partes/faixas.txt | while read i; do [ -e partes/leve-p$i.mp4 ] || echo falta; done)" ]; then
  sed "s/'p/'leve-p/" partes/lista.txt > partes/lista-leve.txt
  ffmpeg -v error -y -f concat -safe 0 -i partes/lista-leve.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -ar 48000 -movflags +faststart walt-$V-720p.mp4
fi
echo PRONTO
