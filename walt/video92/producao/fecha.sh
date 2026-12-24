cd /home/user/c92; K=/mnt/project-files/canal-walt/producao/ferramentas/pedido-inscricao/sub-3.mp4; cp -u $K sub-3.mp4
for p in 01b 02 03a KIT 03b 04 05 06 07 08 09 10 11 12 13 14 15 16; do [ $p = KIT ] && echo "file '../sub-3.mp4'" || { [ -f par/$p.ok ] || { echo falta $p; exit 1; }; echo "file '$p.mp4'"; }; done > par/j.txt
ffmpeg -v error -y -f concat -safe 0 -i par/j.txt -i som_final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart saida/walt-v92-4k.mp4
