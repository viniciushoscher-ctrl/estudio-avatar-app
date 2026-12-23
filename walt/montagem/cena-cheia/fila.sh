#!/bin/bash
# fila.sh 66 67 ...: imagens dos vídeos, um depois do outro (sem narração nem render junto)
export LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 MALLOC_CONF="oversize_threshold:0,background_thread:false,metadata_thp:auto,thp:always,dirty_decay_ms:-1,muzzy_decay_ms:-1,narenas:1"
. /home/user/tts/bin/activate
N=$(dirname "$(readlink -f "$0")")
for v in "$@"; do cd "$N/../v$v" && python ../nucleo/gera.py p.json img 1152 656 >> gera.log 2>&1; done
