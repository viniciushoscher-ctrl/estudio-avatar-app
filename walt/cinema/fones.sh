#!/bin/bash
# fones.sh NN : telas do celular em 4 partes ao mesmo tempo e textos (rodar sem gerar imagem)
cd /home/user/am$1; export NODE_PATH=/opt/node22/lib/node_modules; M=/home/user/estudio-avatar-app/walt/cinema; rm -f /tmp/fone$1.ok
for p in 0 1 2 3; do node $M/fone.js eventos.json intervalos.json fone $p 4 & done; wait
node $M/quadros_l.js /home/user/am$1 && touch /tmp/fone$1.ok; date -u
