# bash gera.sh NN: imagens que faltam do vídeo NN (rodar sem narração nem render junto)
export LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2 MALLOC_CONF="oversize_threshold:0,background_thread:false,metadata_thp:auto,thp:always,dirty_decay_ms:-1,muzzy_decay_ms:-1,narenas:1"
cd ${CINE:-/home/user/cine/v$1} && PYTHONPATH=/tmp/imgpkgs2 python -u ../gera.py p.json img 1344 768
