#!/bin/bash
# gerador.sh NN: escolhe o modo pela CPU (AMX: bf16 ~1 min; sem AMX: int8 ~3 min)
cd /home/user/am$1; D=-1; G=/home/user/am64/gera.py
grep -q -w amx_bf16 /proc/cpuinfo || { D=1000; G=/home/user/gera8.py; }
export LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 MALLOC_CONF="oversize_threshold:0,background_thread:false,metadata_thp:auto,thp:always,dirty_decay_ms:$D,muzzy_decay_ms:$D,narenas:1"
exec /home/user/ve/bin/python $G prompts.json img 1344 768
