"""python render.py NN [ALTURA=2160] [PROCESSOS=4]: renderiza em blocos de ~18 planos (retomável), junta com mix.wav e
separa em partes de até ~4,5 min -> saida/walt-vNN-4k-parteK.mp4, saida/walt-vNN-720p.mp4"""
import sys,os,json,subprocess,shutil
from concurrent.futures import ThreadPoolExecutor
V=sys.argv[1];H=sys.argv[2] if len(sys.argv)>2 else '2160';P=int(sys.argv[3]) if len(sys.argv)>3 else 4
NU=os.path.dirname(os.path.abspath(__file__));L=json.load(open('shots.json'));D=f'bl{H}';os.makedirs(D,exist_ok=True);os.makedirs('saida',exist_ok=True)
def dur(f):
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip();return int(r) if r.isdigit() else 0
B=[(i,min(i+17,len(L)-1)) for i in range(0,len(L),18)]
if os.path.exists('blocos.json'): B=[tuple(b) for b in json.load(open('blocos.json'))]   # depois de insere.py
nq=lambda a,b:sum(round((s['fim']-s['ini'])*25) for s in L[a:b+1])
def faz(b):
    f=f'{D}/{b[0]:04d}.mp4'
    if os.path.exists(f) and dur(f)==nq(*b): return
    r=subprocess.run([sys.executable,NU+'/cinema.py',H,f+'.tmp.mp4',str(b[0]),str(b[1])],capture_output=True,text=True,env=dict(os.environ,OPENCV_LOG_LEVEL='ERROR'))
    n=dur(f+'.tmp.mp4') if os.path.exists(f+'.tmp.mp4') else 0
    if r.returncode or n!=nq(*b): print('ERRO',b,n,nq(*b),r.stderr[-400:],flush=True);return
    os.replace(f+'.tmp.mp4',f);print('bloco',b,flush=True)
with ThreadPoolExecutor(P) as ex: list(ex.map(faz,B))
falta=[b for b in B if not os.path.exists(f'{D}/{b[0]:04d}.mp4')]
if falta: sys.exit(f'faltam {falta}')
open('lista.txt','w').write(''.join(f"file '{D}/{a:04d}.mp4'\n" for a,_ in B));ff=lambda *a:subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
ff('-i','mix.wav','-c:a','aac','-b:a','256k','mix.m4a')
ff('-f','concat','-safe','0','-i','lista.txt','-i','mix.m4a','-map','0:v','-map','1:a','-c','copy','-shortest','-movflags','+faststart',f'inteiro{H}.mp4')
print('inteiro',dur(f'inteiro{H}.mp4'),nq(0,len(L)-1))
