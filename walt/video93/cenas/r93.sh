#!/bin/bash
# 93: 4K retomável (blocos no disco; o arquivo final é só a junção deles, feita na memória)
exec 9>/tmp/r93.lock; flock -n 9 || exit
cd /home/user/longa/v93; . /home/user/tts/bin/activate
for i in 1 2; do python ../nucleo/render.py 93 >> render.log 2>&1 && { bash ../nucleo/leve.sh 93 >> render.log 2>&1; echo FIM93 >> render.log; break; }; done
