#!/bin/bash
# noite3.sh: depois do noite.sh (76 e 77), faz o 80: narração, tempos das palavras, imagens, espera o "aprovado" e renderiza. Pode ser relançado.
exec 8>/tmp/noite3.lock; flock -n 8 || exit 0
N=80; D=/home/user/c$N
while pgrep -f cine/noite.sh >/dev/null; do sleep 5; done
if [ ! -e $D/narra.ok ]; then
  cd /home/user/prod; source /tmp/tts/bin/activate
  timeout 3h python walt/montagem/narrar_lote.py $N 8>&- > /tmp/n$N.log 2>&1 && touch $D/narra.ok
fi
[ -e $D/voz.ok ] || { bash $D/voz.sh 8>&- > $D/voz.log 2>&1 && touch $D/voz.ok; }
falta(){ python3 -c "import json,os;print(sum(not os.path.exists(f'$D/img/{k}.png') for k in json.load(open('$D/p.json'))))"; }
while [ ! -s $D/saida/walt-v$N-4k.mp4 ]; do
  if [ $(falta) != 0 ]; then cd $D; LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 MALLOC_CONF=oversize_threshold:0,background_thread:false,metadata_thp:auto,thp:always,dirty_decay_ms:-1,muzzy_decay_ms:-1,narenas:1 /tmp/tts/bin/python /home/user/cine/gera.py p.json img 1344 768 8>&- >> gera.log 2>&1
  elif [ -e $D/aprovado ]; then bash /home/user/cine/render.sh $N 8>&- > $D/render.log 2>&1; else sleep 3; fi
done
