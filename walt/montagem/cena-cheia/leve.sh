#!/bin/bash
# cópia 720p para aprovação, retomável, feita dos blocos do render: bash ../nucleo/leve.sh NN (o 4K só sobe com partes.sh depois de aprovado)
V=$1; mkdir -p lv
f(){ n=$(basename $1 .mp4); [ -f lv/$n.mp4 ] || { ffmpeg -v error -y -i $1 -an -vf scale=1280:-2:flags=fast_bilinear -c:v libx264 -preset veryfast -crf 23 -threads 2 -f mp4 lv/$n.tmp && mv lv/$n.tmp lv/$n.mp4; }; }
export -f f; ls bl2160/[0-9][0-9][0-9][0-9].mp4 | xargs -P 3 -I{} bash -c 'f {}'
for f in bl2160/[0-9][0-9][0-9][0-9].mp4; do echo "file 'lv/$(basename $f)'"; done > lv.txt
ffmpeg -v error -y -f concat -safe 0 -i lv.txt -i inteiro2160.mp4 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart walt-v$V-720p.mp4 && ffprobe -v error -show_entries stream=nb_frames,duration -of csv=p=0 walt-v$V-720p.mp4
