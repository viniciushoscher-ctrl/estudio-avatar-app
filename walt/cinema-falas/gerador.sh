#!/bin/bash
# gerador.sh NN: imagens com jemalloc (menos tempo de sistema)
cd /home/user/am$1; export LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 MALLOC_CONF="oversize_threshold:0,background_thread:false,metadata_thp:auto,thp:always,dirty_decay_ms:-1,muzzy_decay_ms:-1,narenas:1"
exec /home/user/ve/bin/python /home/user/am64/gera.py prompts.json img 1344 768
