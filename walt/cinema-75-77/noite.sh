#!/bin/bash
# noite.sh: encadeia o trabalho pesado sem intervalo; cada etapa pula o que já está pronto, então pode ser relançado a qualquer hora
exec 9>/tmp/noite2.lock; flock -n 9 || exit 0
g(){ cd /home/user/c$1; LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 MALLOC_CONF=oversize_threshold:0,background_thread:false,metadata_thp:auto,thp:always,dirty_decay_ms:-1,muzzy_decay_ms:-1,narenas:1 /tmp/tts/bin/python /home/user/cine/gera.py p.json img 1344 768 9>&- >> gera.log 2>&1; }
v(){ [ -e /home/user/c$1/voz.ok ] || { bash /home/user/c$1/voz.sh 9>&- > /home/user/c$1/voz.log 2>&1 && touch /home/user/c$1/voz.ok; }; }
r(){ [ -s /home/user/c$1/saida/walt-v$1-4k.mp4 ] || bash /home/user/cine/render.sh $1 9>&- > /home/user/c$1/render.log 2>&1; }
falta(){ python3 -c "import json,os;print(sum(not os.path.exists(f'/home/user/c$1/img/{k}.png') for k in json.load(open('/home/user/c$1/p.json'))))"; }
while pgrep -f cine/gera.py >/dev/null; do sleep 3; done
while [ ! -s /home/user/c76/saida/walt-v76-4k.mp4 ]; do          # 76: imagens, depois espera o "aprovado" (eu conferi) e renderiza
  if [ $(falta 76) != 0 ]; then g 76; elif [ -e /home/user/c76/aprovado ]; then r 76; else v 77; sleep 3; fi
done
v 77
while [ ! -s /home/user/c77/saida/walt-v77-4k.mp4 ]; do
  if [ $(falta 77) != 0 ]; then g 77; elif [ -e /home/user/c77/aprovado ]; then r 77; else sleep 3; fi
done
