#!/bin/bash
# serve2.sh NN ARQUIVO: igual ao serve.sh, mas confere cada pedaço relido da pasta contra o original, grava os sha256 em "sha" e para se algo falhar
N=$1; F=$2; D=/mnt/project-files/e/$N; B=25000000
mkdir -p $D; T=$(stat -c %s "$F"); U=$(( (T+B-1)/B ))
echo "$T $U $(sha256sum "$F" | cut -c1-64)" > $D/info
feito=""; meus=(); FIM=$((SECONDS+30000))
apaga(){ for f in "${meus[@]}"; do rm -f "$f"; done; meus=(); }
while [ $SECONDS -lt $FIM ]; do
  ls $D >/dev/null; p=$(cat $D/pede 2>/dev/null)
  [ "$p" = fim ] && { apaga; rm -f $D/tem; echo entregue; exit 0; }
  if [ -n "$p" ] && [ "$p" != "$feito" ]; then
    apaga; : > /tmp/sha$N
    for ((i=p;i<p+10&&i<U;i++)); do
      o=$D/p$(printf %03d $i); dd if="$F" of=$o bs=$B skip=$i count=1 status=none || { echo "FALHA gravar $i"; exit 1; }
      meus+=("$o"); echo "$(dd if="$F" bs=$B skip=$i count=1 status=none | sha256sum | cut -c1-64)  p$(printf %03d $i)" >> /tmp/sha$N
    done
    sleep 8
    # a pasta soma uma credencial de origem (C2PA) ao cabeçalho do MP4, no pedaço 000: ela fica. Confere os últimos 20 MB (vídeo e som) e anota o sha do arquivo como ficou na pasta
    if [ "$p" = 0 ]; then
      cmp -s <(tail -c 20000000 $D/p000) <(head -c $B "$F" | tail -c 20000000) && [ $(stat -c %s $D/p000) = $((B+5875)) ] || { echo "FALHA conferir pedaço 0"; exit 1; }
      sed -i "1s/.*/$(sha256sum $D/p000 | cut -c1-64)  p000/" /tmp/sha$N
    fi
    (cd $D && sha256sum -c --quiet /tmp/sha$N) || { echo "FALHA conferir lote $p"; exit 1; }
    cp /tmp/sha$N $D/sha; echo $p > $D/tem; feito=$p; echo "lote $p ok"
  fi
  sleep 3
done
echo tempo
