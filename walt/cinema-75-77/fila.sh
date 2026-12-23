#!/bin/bash
# fila de trabalho pesado, uma coisa de cada vez; o arquivo /tmp/pausa segura a próxima etapa
g(){ cd /home/user/c$1; LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 MALLOC_CONF=oversize_threshold:0,background_thread:false,metadata_thp:auto,thp:always,dirty_decay_ms:-1,muzzy_decay_ms:-1,narenas:1 /tmp/tts/bin/python /home/user/cine/gera.py p.json img 1344 768 >> gera.log 2>&1; }
v(){ bash /home/user/c$1/voz.sh > /home/user/c$1/voz.log 2>&1; }
p(){ while [ -e /tmp/pausa ]; do sleep 5; done; }
g 75; p; v 76; p; g 76; p; v 77; p; g 77
