#!/bin/bash
# monta em blocos; pode ser rodado de novo depois de uma queda (pula os prontos)
cd /tmp/am2; mkdir -p b
faz(){ o=b/$1.mp4; [ -s $o ] && exit 0; CRF=21 /tmp/tts/bin/python cinema.py 2160 b/$1.tmp.mp4 $2 $3 > b/$1.log 2>&1 && mv b/$1.tmp.mp4 $o; }
export -f faz
python3 - <<'P' | xargs -P4 -L1 bash -c 'faz $0 $1 $2'
import json
L=json.load(open('shots.json'));alvo=0;a=0;n=0;t0=0
for i,s in enumerate(L):
    if s['fim']-t0>=45 or i==len(L)-1: print(f'{n:02d}',a,i);n+=1;a=i+1;t0=s['fim']
P
