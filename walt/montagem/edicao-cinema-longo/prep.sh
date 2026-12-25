#!/bin/bash
# prep.sh NN musicas: depois do plano.py; telas, letreiros, som, capítulos e créditos
v=$1; PY=/home/user/ve/bin/python; cd /home/user/v$v && cp pecas.json palavras.json /home/user/prod/walt/video$v/
(cd /home/user/prod/walt/motor-iphone && python3 painel.py $v) && $PY /home/user/cine/eventos.py $v /home/user/v$v
cd /tmp; nice -n 10 node /home/user/cine/quadros2.js /home/user/v$v - 0/1
python3 /home/user/cine/sobe.py /home/user/v$v; cd /home/user/v$v; nice -n 10 $PY /home/user/cine/mix2.py $v $2
cd /home/user/prod; python3 walt/montagem/capitulos.py $v; python3 /home/user/cine/creditos.py $v $2; cp walt/video$v/youtube.md /mnt/project-files/canal-walt/producao/video$v/; echo PREP-FIM
