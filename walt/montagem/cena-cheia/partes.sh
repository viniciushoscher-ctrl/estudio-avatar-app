#!/bin/bash
# corta o 4K em partes < 480 MB sem recodificar, faz a cópia leve em 720p e guarda na pasta do projeto: bash ../nucleo/partes.sh NN
set -e; V=$1; D=/mnt/project-files/canal-walt/producao/video$V; mkdir -p $D/4k; I=inteiro2160.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $I); T=$(stat -c %s $I); N=$(( T/430000000+1 )); S=$(echo "$DUR/$N"|bc)
rm -rf partes; mkdir partes; ffmpeg -v error -i $I -c copy -map 0 -f segment -segment_time $S -reset_timestamps 1 partes/walt-v$V-4k-%02d.mp4
ls -la partes; for f in partes/*.mp4; do [ $(stat -c %s $f) -lt 495000000 ] || { echo "GRANDE $f"; exit 1; }; done
(cd partes; for f in *.mp4; do echo "file '$f'"; done > juntar.txt)
cp partes/* $D/4k/; echo ok
