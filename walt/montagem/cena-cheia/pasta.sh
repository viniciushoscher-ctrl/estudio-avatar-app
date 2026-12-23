#!/bin/bash
# pasta.sh NN "31:52": copia para a pasta do projeto só o leve e o necessário para remontar (o 4K fica no disco)
set -e
N=$1; V=/home/user/longa/v$N; D=/mnt/project-files/canal-walt/producao/video$N
Y=/home/user/estudio-avatar-app/walt/video$N/youtube.md
mkdir -p $D/remontar $D/img
cp $V/walt-v$N-720p.mp4 $V/walt-v$N.srt $V/thumb-v$N.jpg $D/
cp $Y $D/youtube-v$N.md
for f in ajuste config eventos listas p palavras shots telas tempos telas_extra; do [ -f $V/$f.json ] && cp $V/$f.json $D/remontar/; done
cp $V/plano.txt $V/prompts*.txt $V/est.py $D/remontar/
ls $V/telas$N.py >/dev/null 2>&1 && cp $V/telas$N.py $D/remontar/
[ -f $D/remontar/mix.m4a ] || ffmpeg -v error -y -i $V/mix.wav -c:a aac -b:a 256k $D/remontar/mix.m4a
cp $V/img/*.png $D/img/
cat > $D/LEIA-ME.md <<T
Vídeo $N ($2). walt-v$N-720p.mp4 é a cópia para aprovar. O 4K (3840x2160) está pronto no disco da thread e sobe em partes para esta pasta quando o Vinicius aprovar.
remontar/ + img/ + linhas/ têm o necessário para refazer tudo com producao/ferramentas/cena-cheia (cerca de 1h20 de máquina).
T
sleep 10; ls -la $D; cmp $V/walt-v$N-720p.mp4 $D/walt-v$N-720p.mp4 && echo COPIA OK
