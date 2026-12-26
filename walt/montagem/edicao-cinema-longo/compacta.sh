# troca WAV por FLAC (sem perda) só depois de conferir que o som volta idêntico; volta com: ffmpeg -i x.flac x.wav
cd /home/user
for f in v69/voz v72/voz v85/voz v89/voz v91/voz v94/voz v102/voz v103/voz v91/mix v91/mix_cru v102/mix v102/mix_cru v103/mix v103/mix_cru; do
 [ -f $f.wav ] && [ ! -L $f.wav ] || continue
 nice -n 5 ffmpeg -v error -y -i $f.wav -c:a flac -compression_level 5 $f.flac || { echo ERRO $f; continue; }
 a=$(ffmpeg -v error -i $f.wav -map 0:a -f s16le - | md5sum); b=$(ffmpeg -v error -i $f.flac -map 0:a -f s16le - | md5sum)
 if [ "$a" = "$b" ]; then rm $f.wav; echo ok $f $(du -m $f.flac | cut -f1)MB; else echo DIFERENTE $f; rm $f.flac; fi
done; df -h / | tail -1; echo FIM
