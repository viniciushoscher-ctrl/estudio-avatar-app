"""render.py ALTURA PASTA [n]: (na pasta do vídeo) divide o vídeo em n blocos de cenas de mesma duração, 4 por vez, e pula os prontos.
Depois junta tudo com mix.wav em PASTA/video.mp4."""
import json,sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
H,D=sys.argv[1],sys.argv[2];n=int(sys.argv[3]) if len(sys.argv)>3 else 24
os.makedirs(D,exist_ok=True);L=json.load(open('shots.json'));T=L[-1]['fim'];blocos=[];a=0
for k in range(n):
    b=max(a,max(i for i,s in enumerate(L) if s['ini']<T*(k+1)/n-.01)) if k<n-1 else len(L)-1
    if a<=b: blocos.append((a,b))
    a=b+1
def faz(x):
    a,b=x;f=f'{D}/b{a:04d}.mp4'
    if os.path.exists(f): return
    r=subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/cinema2.py',H,f+'.tmp.mp4',str(a),str(b)],capture_output=True,text=True)
    if r.returncode: print('ERRO',a,b,r.stderr[-600:],flush=True);return
    os.replace(f+'.tmp.mp4',f);print('ok',a,b,flush=True)
with ThreadPoolExecutor(4) as p: list(p.map(faz,blocos))
if all(os.path.exists(f'{D}/b{a:04d}.mp4') for a,_ in blocos):
    open(f'{D}/lista.txt','w').write(''.join(f"file 'b{a:04d}.mp4'\n" for a,_ in blocos))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{D}/lista.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',f'{D}/video.mp4'],check=True);print('FIM')
