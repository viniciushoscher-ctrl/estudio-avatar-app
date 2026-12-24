#!/bin/bash
# fecha o 92 sem arquivo intermediário: refaz a parte 1, corta a parte 3 na linha 024 e põe o pedido de inscrição entre as duas
cd /home/user/c92; . ../voz/v/bin/activate
for p in 01 03; do while [ ! -f par/$p.ok ]; do sleep 1; done; mv par/$p.ok par/$p.antigo; done
while pgrep -f "cine7/render.sh 92" >/dev/null; do sleep 2; done
r(){ [ -f par/$1.ok ] || { CRF=17 python ../cine7/cinema2.py 2160 par/$1.mp4 $2 $3 > par/$1.log 2>&1 && touch par/$1.ok; }; }
r 01b 0 41 & r 03a 76 98 & r 03b 99 109 & wait
echo partes prontas; ls par/*.ok | wc -l
