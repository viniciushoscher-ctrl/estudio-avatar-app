#!/bin/bash
# render.sh NN: 4K em 4 processos (partes de tamanho igual em quadros), retoma as partes prontas; junta com o som em saida/
N=$1; D=/home/user/c$N; cd $D; mkdir -p par saida
python3 - <<'P' > par/lista
import json
L=json.load(open('shots.json'));n=[round((s['fim']-s['ini'])*25) for s in L];Q=16;t=sum(n)/Q;a=0;ac=0;q=1
for i,x in enumerate(n):
    ac+=x
    if ac>=t*q-1e-6 or i==len(n)-1: print(f"{q:02d} {a} {i}");a=i+1;q+=1
P
xargs -P4 -L1 bash -c '[ -f par/$0.ok ] || { CRF=17 /tmp/tts/bin/python /home/user/cine/cinema2.py 2160 par/$0.mp4 $1 $2 > par/$0.log 2>&1 && touch par/$0.ok; }' < par/lista
[ $(ls par/*.ok | wc -l) = $(wc -l < par/lista) ] || { echo FALTA; exit 1; }
awk '{print "file \x27" $1 ".mp4\x27"}' par/lista > par/j.txt
ffmpeg -v error -y -f concat -safe 0 -i par/j.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart saida/bruto.mp4
ls -la saida
ffmpeg -v error -y -i saida/bruto.mp4 -vf scale=1280:720:flags=area -c:v libx264 -preset faster -crf 24 -maxrate 1800k -bufsize 3600k -c:a aac -b:a 128k -movflags +faststart saida/walt-v$N-720p.mp4
mv saida/bruto.mp4 saida/walt-v$N-4k.mp4; ls -la saida
