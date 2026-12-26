#!/bin/bash
# finaliza.sh NN: completa o render, junta com o som ; 4K em partes < 480 MB fica em saida/ (só vai para a pasta do projeto depois da aprovação, com ENVIA4K=1) e um 1080p leve (~250 MB) vai para aprovar
set -e; NN=$1; D=$(cd "$(dirname "$0")"; pwd); T=${TRAB:-$HOME/am$NN}; O=${SAIDA:-/mnt/project-files/canal-walt/producao/video$NN}; cd $T
for t in 1 2 3; do $D/render.sh $NN 4 12 | tee -a render.log; ls seg/*.tmp.mp4 >/dev/null 2>&1 || break; done
python3 - <<P
import json,glob,os,subprocess
L=json.load(open('shots.json')); S=sorted(glob.glob('seg/????.mp4')); n=(len(L)+11)//12
assert len(S)==n, f'faltam pedaços: {len(S)} de {n}'
qs=lambda a,b: sum(round((s['fim']-s['ini'])*25) for s in L[a:b])
par,tam,q=[[]],0,[0]
for i,f in enumerate(S):
    r=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
    assert r==qs(i*12,i*12+12),(f,r,qs(i*12,i*12+12))
    t=os.path.getsize(f)
    if tam+t>455e6: par.append([]); tam=0; q.append(0)
    par[-1].append(f); tam+=t; q[-1]+=r
open('tudo.txt','w').write(''.join(f"file '{f}'\n" for f in S))
ini=0; cmds=[]
for i,(p,k) in enumerate(zip(par,q),1):
    open(f'parte{i}.txt','w').write(''.join(f"file '{f}'\n" for f in p)); cmds.append(f'{i} {ini/25:.3f} {k/25:.3f}'); ini+=k
open('partes.txt','w').write('\n'.join(cmds)+'\n'); print('quadros',ini,'=',ini/25/60,'min;',len(par),'partes')
P
mkdir -p saida $O; LN=$(ffmpeg -hide_banner -nostats -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 | tr -s ' '); echo "som: $LN"
ffmpeg -v error -y -i mix.wav -c:a aac -b:a 256k -ar 48000 som.m4a
[ "${SEM_PARTES:-0}" = 1 ] || while read i a d; do ffmpeg -v error -y -f concat -safe 0 -i parte$i.txt -ss $a -t $d -i som.m4a -map 0:v -map 1:a -c copy -movflags +faststart saida/walt-v$NN-4k-parte$i.mp4 </dev/null; done < partes.txt
ffmpeg -v error -y -f concat -safe 0 -i tudo.txt -i mix.wav -map 0:v -map 1:a -vf scale=1920:1080:flags=area,hqdn3d=2:1.5:3:3 -c:v libx264 -preset medium -crf 22 -maxrate ${TETO1080:-960}k -bufsize 5000k -pix_fmt yuv420p -c:a aac -b:a 128k -shortest -movflags +faststart saida/walt-v$NN-1080p.mp4 </dev/null
ls -la saida; cp saida/*1080p.mp4 $O/; [ "${ENVIA4K:-0}" = 1 ] && cp saida/*-4k-* $O/; mkdir -p $O/remontar; cp shots.json tempos.json pecas.json palavras.json prompts.json $O/remontar/; [ -f v$NN.srt ] && cp v$NN.srt $O/; cp $D/../video$NN/youtube.md $O/youtube-v$NN.md; ls -la $O; echo FIM $(date -u +%T)
