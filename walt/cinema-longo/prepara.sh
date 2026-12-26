#!/bin/bash
# prepara.sh NN: imagens -> voz -> tempos -> profundidade -> telas -> letreiros -> som. Tudo retoma de onde parou.
nn=$1; T=/home/user/trab/c$nn; R=/home/user/estudio-avatar-app/walt; P=/home/user/tts/bin/python; mkdir -p $T/img; cd $R/cinema-longo
marca(){ echo "$(date -u +%T) $1" >> $T/passos.log; }
for k in 1 2 3; do ./imagens.sh $nn $T/img >> $T/img.log 2>&1 && break; done; marca imagens
[ -f $T/voz.ok ] || { $P ../montagem/montar_partes.py $nn audio > $T/voz.log 2>&1 && touch $T/voz.ok; marca voz; }
$P som.py $nn $T > $T/som.log 2>&1; marca som
$P prof.py $T > $T/prof.log 2>&1; marca prof
$P telas.py $nn $T > $T/telas.log 2>&1; for i in 0 1 2 3; do node telas.js $T $i 4 > $T/telas$i.log 2>&1 & done; wait; marca telas
$P grafs.py $nn $T > $T/grafs.log 2>&1; node grafs.js $T >> $T/grafs.log 2>&1; marca letreiros
$P mix.py $nn $T /home/user/trab/kit > $T/mix.log 2>&1; marca som_final
