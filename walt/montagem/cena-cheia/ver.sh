#!/bin/bash
# ver.sh NN QTD saida.jpg: folha das últimas imagens + o pedido de cada uma
cd /home/user/longa/v$1; . /home/user/tts/bin/activate; L=$(ls -t img/*.png | xargs -n1 basename | sed 's/.png//' | head -$2); python ../nucleo/folha.py $3 $L; for k in $L; do grep -hE "^$k\|" prompts*.txt | cut -c1-140; done
