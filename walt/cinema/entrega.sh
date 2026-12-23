#!/bin/bash
# entrega.sh NN [4k] (na pasta amNN, depois do render): confere o final e guarda na pasta do projeto o 720p para aprovar, legenda e texto.
# O 4K só vai (em partes de até 480 MB) com o segundo argumento 4k, depois que o vídeo é aprovado: a pasta tem limite de espaço.
set -e
V=$1; AQUI=$(cd "$(dirname "$0")" && pwd); D=/mnt/project-files/canal-walt/producao/video$V; F=final-$V.mp4; mkdir -p "$D"
if [ "$2" != 4k ]; then
/home/user/venv/bin/python "$AQUI/legenda_l.py" "$V"
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration -of csv=p=0 $F
[ walt-$V-720p.mp4 -nt $F ] || ffmpeg -v error -y -i $F -vf scale=1280:720:flags=lanczos -c:v libx264 -preset faster -crf 23 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart walt-$V-720p.mp4
cp walt-$V-720p.mp4 v$V.srt "$D/"; cp "$AQUI/../video$V/youtube.md" "$D/youtube-v$V.md"; ls -la "$D"
echo ENTREGUE; exit 0
fi
mkdir -p "$D/4k"
B=$(stat -c %s $F); T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $F)
N=$(python3 -c "import math;print(math.ceil($B/430e6))"); S=$(python3 -c "print($T/$N)")
rm -f parte4k-*.mp4
ffmpeg -v error -y -i $F -map 0 -c copy -f segment -segment_time "$S" -reset_timestamps 1 -segment_start_number 1 parte4k-%d.mp4
for f in parte4k-*.mp4; do s=$(stat -c %s "$f"); [ "$s" -lt 500000000 ] || { echo "$f passou de 500 MB: $s"; exit 1; }; cp "$f" "$D/4k/walt-$V-4k-${f#parte4k-}"; done
ls -la "$D/4k"; echo ENTREGUE
