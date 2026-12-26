#!/bin/bash
# imagens do 117: só depois da narração (as duas juntas não cabem na memória). Retomável.
exec 9>/tmp/img117.lock; flock -n 9 || exit
. /home/user/tts/bin/activate; cd /home/user/longa/v117
export MALLOC_MMAP_MAX_=0 MALLOC_TRIM_THRESHOLD_=100000000000 MALLOC_TOP_PAD_=268435456
while pgrep -f narrar_lote.py >/dev/null; do sleep 5; done
grep -q "NARRACAO PRONTA" narra.log || exit
python est.py; for i in 1 2 3; do python ../nucleo/gera.py p.json img 1152 656 >> gera.log 2>&1 && { echo IMAGENS PRONTAS >> gera.log; break; }; done
