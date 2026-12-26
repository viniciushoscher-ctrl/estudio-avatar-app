#!/bin/bash
# uma.sh NN chave PASTA "texto": refaz uma imagem sozinha (texto sem o começo comum); não troca nada, só gera em PASTA
cd /home/user/v$1; /home/user/ve/bin/python - "$@" <<'P'
import json,os,sys
_,v,k,d,t=sys.argv;P=json.load(open('p.json'));json.dump({k:os.path.commonprefix(list(P.values()))+t},open('uma.json','w'))
P
env LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 MALLOC_CONF="oversize_threshold:0,background_thread:false,metadata_thp:auto,thp:always,dirty_decay_ms:60000,muzzy_decay_ms:60000,narenas:1" /home/user/ve/bin/python /home/user/cine/gera.py uma.json $3 1152 656 2>&1 | tail -1
