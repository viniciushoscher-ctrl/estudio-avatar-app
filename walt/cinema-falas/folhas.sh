#!/bin/bash
# folhas.sh NN: folhas de contato das cenas (80 por folha) em amNN/sX.jpg
cd /home/user/am$1/fotos; rm -f ../s?.jpg; n=$(ls *.jpg | wc -l)
for i in $(seq 0 $(((n-1)/80))); do montage $(ls *.jpg | sed -n "$((i*80+1)),$((i*80+80))p" | while read f; do echo -label ${f%.jpg} $f; done) -geometry 300x169+2+1 -tile 8x -pointsize 13 ../s$i.jpg & done; wait
