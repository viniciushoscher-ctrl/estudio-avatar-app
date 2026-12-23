#!/bin/bash
# cadeia.sh NN "refazer1 refazer2": imagens (e refação) -> profundidade -> render 4K -> cópia 720p; tudo retomável
V=$1; cd /home/user/longa/v$V; . /home/user/tts/bin/activate; exec 9>/tmp/cadeia.lock; flock -n 9 || exit
while pgrep -f nucleo/gera.py >/dev/null; do sleep 3; done
python est.py; bash ../nucleo/fila.sh $V
if [ -n "$2" ] && [ ! -f refeitas ]; then mkdir -p img/velho; for k in $2; do mv img/$k.png img/velho/; done; touch refeitas; fi
python est.py; bash ../nucleo/fila.sh $V
[ $(python -c "import json,os;print(sum(not os.path.exists(f'img/{k}.png') for k in json.load(open('p.json'))))") = 0 ] || { echo faltam imagens; exit 1; }
python ../nucleo/prof.py && python ../nucleo/render.py $V && bash ../nucleo/leve.sh $V && echo TUDO PRONTO
