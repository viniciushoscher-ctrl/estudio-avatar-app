"""entrega.py NN: cópia leve 720p (até ~245 MB) + legenda + o necessário para remontar, em producao/videoNN/. O 4K fica no disco local até a aprovação."""
import sys,os,glob,subprocess,json,shutil
NN=sys.argv[1];V=f'/home/user/v{NN}';W=V+'/r4k';P=f'/mnt/project-files/canal-walt/producao/video{NN}';os.makedirs(P+'/final',exist_ok=True);os.chdir(V)
T=json.load(open('tempos.json'));L=json.load(open('shots.json'));fim=L[-1]['fim']
# legenda em inglês com o tempo real de cada palavra: até 2 linhas de 42 letras, até 6 s
hh=lambda s:f'{int(s//3600):02d}:{int(s//60)%60:02d}:{int(s)%60:02d},{int(round(s%1*1000))%1000:03d}'
out=[]
for d in sorted(T.values(),key=lambda d:d['ini']):
    cur=[]
    def solta(f):
        if cur:
            t=' '.join(w for w,_ in cur);m=len(t)
            if m>42:
                e=[i for i,c in enumerate(t) if c==' '];q=min(e,key=lambda i:abs(i-m/2));t=t[:q]+'\n'+t[q+1:]
            out.append([cur[0][1],f,t]);cur.clear()
    for w,t in d['pal']:
        s=' '.join(x for x,_ in cur)
        if cur and (len(s)+1+len(w)>80 or t-cur[0][1]>6 or (s[-1] in '.?!' and len(s)>24)): solta(t-.02)
        cur.append((w,t))
    solta(d['fim']+.15)
out[0][2]=out[0][2][0].upper()+out[0][2][1:]
for a,b in zip(out,out[1:]): a[1]=min(a[1],b[0]-.02)
open(f'{P}/final/walt-v{NN}.srt','w',encoding='utf-8').write('\n'.join(f'{i}\n{hh(a)} --> {hh(b)}\n{t}\n' for i,(a,b,t) in enumerate(out,1)))
f=f'{W}/walt-v{NN}-720p.mp4'
if not os.path.exists(f):
    vb=int(238*8*2**20/fim/1000-100)
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'/lista.txt','-i','mix.wav','-map','0:v','-map','1:a','-vf','scale=1280:720:flags=area,hqdn3d=1.5:1:3:3','-c:v','libx264','-preset','fast','-b:v',f'{vb}k','-maxrate',f'{vb*2}k','-bufsize',f'{vb*5}k','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-shortest','-movflags','+faststart',f+'.tmp.mp4'],check=True);os.replace(f+'.tmp.mp4',f)
if os.path.exists('/home/user/pasta_cheia'): print('PASTA CHEIA: só a legenda foi copiada; 720p em',f); sys.exit()
shutil.copy(f,P+'/final/')
# para remontar: tempos e cenas em json, imagens em jpg (qualidade 96) num arquivo só
os.makedirs(P+'/remontar',exist_ok=True)
for x in ('tempos.json','shots.json','palavras.json','eventos.json','pecas.json','plano.py','prompts.py','p.json'): shutil.copy(x,P+'/remontar/')
import cv2
os.makedirs('jpg',exist_ok=True)
for x in glob.glob('img/*.png'): cv2.imwrite('jpg/'+os.path.basename(x)[:-4]+'.jpg',cv2.imread(x),[1,96])
subprocess.run(['tar','-cf',f'{P}/remontar/imagens-jpg.tar','-C','jpg','.'],check=True)
if os.path.exists(W+'/video.mp4'): os.remove(W+'/video.mp4')      # refaz em segundos com os blocos b*.mp4
print('ENTREGUE',round(fim/60,2),'min',round(os.path.getsize(f)/2**20),'MB')
