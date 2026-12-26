#!/bin/bash
# vigia.sh FILA SEGUNDOS: espera e religa a fila se a máquina reiniciou
F=$1; t=0
while [ $t -lt $2 ]; do
  if [ -f $F.fim ]; then echo "fila $F terminou"; break; fi
  pgrep -f "bash $F" >/dev/null || { echo "religando $F $(date +%T)"; setsid nohup bash $F >/dev/null 2>&1 & }
  sleep 10; t=$((t+10))
done
for v in 69 72 85 89; do echo "v$v $(ls /home/user/v$v/img/*.png 2>/dev/null | wc -l)"; done | tr '\n' ' '; date +%T; tail -c 60 /tmp/img*.log | grep -aE "s/it" | tail -1 | tail -c 60
