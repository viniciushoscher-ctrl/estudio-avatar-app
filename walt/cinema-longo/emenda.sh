#!/bin/bash
# emenda.sh ORIGEM.mp4 T1 T2 SAIDA.mp4 BITRATE_AUDIO MIX.wav trechos...: troca o pedaço T1..T2 (pontos de quadro-chave) pelos trechos novos, sem recodificar
S=$1; A=$2; B=$3; O=$4; K=$5; M=$6; shift 6; t=$(mktemp -d /home/user/trab/emXXXX)
ffmpeg -v error -y -i "$S" -map 0:v -c copy -f segment -segment_times $A,$B -reset_timestamps 1 $t/s%d.mp4
{ echo "file '$t/s0.mp4'"; for f in "$@"; do echo "file '$(realpath $f)'"; done; echo "file '$t/s2.mp4'"; } > $t/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $t/l.txt -i "$M" -map 0:v -map 1:a -c:v copy -c:a aac -b:a $K -ar 48000 -movflags +faststart "$O"; ls $t; rm -r $t
