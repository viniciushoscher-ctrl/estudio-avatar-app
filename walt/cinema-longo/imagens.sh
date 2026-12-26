#!/bin/sh
# imagens.sh NN pasta [nomes]: gera.py com jemalloc e páginas grandes (ajuste PY para o seu python)
export LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 MALLOC_CONF="oversize_threshold:0,background_thread:false,metadata_thp:auto,thp:always,dirty_decay_ms:-1,muzzy_decay_ms:-1,narenas:1"
exec "${PY:-/home/user/tts/bin/python}" "$(dirname "$0")/gera.py" "$@"
