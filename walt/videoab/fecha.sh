n=$1; PY=/home/user/ve/bin/python; cd /home/user/va$n; D=/mnt/project-files/canal-walt/producao/aberturas-novas; mkdir -p $D
PRE=medium CRF=18 MAXR=24M $PY /home/user/cine/cinema2.py 2160 v.mp4 0 5
ffmpeg -v error -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart abertura-v$n-4k.mp4
$PY - <<P
import json
T=json.load(open('tempos.json'))['x01'];P=T['pal'];fim=T['fim'];B=[];c=[]
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for i,(w,t) in enumerate(P):
    c.append((w,t))
    if w[-1] in '.?!' or len(' '.join(x for x,_ in c))>62 or (w[-1]==',' and len(c)>4):
        B.append((c,P[i+1][1] if i+1<len(P) else fim));c=[]
def q(s):
    if len(s)<=42: return s
    m=min((i for i,x in enumerate(s) if x==' '),key=lambda i:abs(i-len(s)/2));return s[:m]+'\n'+s[m+1:]
open('abertura-v$n.srt','w').write('\n'.join(f"{k}\n{f(max(0,c[0][1]-.05))} --> {f(e-.06)}\n{q(' '.join(w for w,_ in c))}\n" for k,(c,e) in enumerate(B,1)))
P
cat abertura-v$n.srt; cp mix.wav som.wav
for x in abertura-v$n-4k.mp4 abertura-v$n.srt; do cp $x $D/; done; cp mix.wav $D/abertura-v$n-som.wav
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 abertura-v$n-4k.mp4; ls -la $D
