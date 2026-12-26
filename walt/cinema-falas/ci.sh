#!/bin/bash
# ci.sh NN N SEG: espera até N imagens do vídeo NN prontas ou SEG segundos; conta só as dele; religa o gerador se tiver parado
f=$(($(date +%s)+$3)); c(){ python3 -c "
import json,os;p=json.load(open('/home/user/am$1/prompts.json'));print(sum(os.path.exists('/home/user/am64/img/%s.png'%k) for k in p),len(p))"; }
while :; do n=$(c $1); set -- $1 $2 $3; [ ${n% *} -ge $2 ] && break; [ $(date +%s) -ge $f ] && break
pgrep -f "gera.py prompts|gera8.py" >/dev/null || { echo RELIGADO; (HOME=/root setsid nohup /home/user/gerador.sh $1 >> /home/user/am$1/gera.log 2>&1 &); sleep 20; }; sleep 5; done; echo "$n $(date -u +%T)"
