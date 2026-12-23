#!/bin/bash
# noite.sh: encadeia o trabalho pesado sem intervalo; cada etapa pula o que já está pronto, então pode ser relançado a qualquer hora
A=/home/user/am84; exec 9>/tmp/noite.lock; flock -n 9 || exit 0
g(){ cd $1; LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 MALLOC_CONF=oversize_threshold:0,background_thread:false,metadata_thp:auto,thp:always,dirty_decay_ms:-1,muzzy_decay_ms:-1,narenas:1 /tmp/tts/bin/python /home/user/cine/gera.py p.json img 1344 768 >> gera.log 2>&1; }
v(){ [ -e /home/user/c$1/voz.ok ] || { bash /home/user/c$1/voz.sh > /home/user/c$1/voz.log 2>&1 && touch /home/user/c$1/voz.ok; }; }
r(){ [ -s /home/user/c$1/saida/walt-v$1-4k.mp4 ] || bash /home/user/cine/render.sh $1 > /home/user/c$1/render.log 2>&1; }
while pgrep -f "cine/render.sh" >/dev/null; do sleep 5; done
r 75; v 76; g /home/user/c76
[ -e /home/user/c76/aprovado ] && r 76          # aprovado = eu conferi imagens e quadros
v 77; g /home/user/c77
[ -e /home/user/c76/aprovado ] && r 76; [ -e /home/user/c77/aprovado ] && r 77
bash $A/narra.sh
