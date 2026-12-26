#!/bin/bash
# render.sh NN [processos] [cenas por pedaço]: 4K em pedaços pequenos; se a máquina reiniciar, rodar de novo continua de onde parou
NN=$1; J=${2:-4}; K=${3:-12}; D=$(cd "$(dirname "$0")"; pwd); T=${TRAB:-$HOME/am$NN}; S=$T/seg; PY=${PY:-python3}; mkdir -p $S
N=$(python3 -c "import json;print(len(json.load(open('$T/shots.json'))))")
faz(){ a=$1; b=$((a+K-1)); [ $b -ge $N ] && b=$((N-1)); o=$S/$(printf %04d $a).mp4; [ -s $o ] && exit 0
  nice -n 5 $PY $D/montar.py $NN 2160 $S/$(printf %04d $a).tmp.mp4 $a $b > $S/$(printf %04d $a).log 2>&1 && mv $S/$(printf %04d $a).tmp.mp4 $o || echo "ERRO $a"; }
export -f faz; export NN K D S PY N
seq 0 $K $((N-1)) | xargs -P $J -I{} bash -c 'faz {}'
echo "pedaços: $(ls $S/????.mp4 | wc -l) de $(( (N+K-1)/K ))"
