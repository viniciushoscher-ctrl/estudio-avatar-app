"""blocos.py NN: depois do encaixa.py, faz só os blocos novos e escreve r4k/lista.txt com os velhos e os novos na ordem."""
import json,sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
os.chdir(f'/home/user/v{sys.argv[1]}');P=json.load(open('plano_blocos.json'));L=json.load(open('shots.json'))
def faz(p):
    f='r4k/'+p['f']
    if p.get('velho'): assert os.path.exists(f),f;return
    if os.path.exists(f): return
    if p.get('clipe'):
        n=round((L[p['b']]['fim']-L[p['a']]['ini'])*25)
        r=subprocess.run(['ffmpeg','-v','error','-y','-i',p['clipe'],'-an','-vf','fps=25,scale=3840:2160:flags=lanczos','-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','22','-maxrate','10M','-bufsize','24M','-pix_fmt','yuv420p','-bsf:v','h264_metadata=colour_primaries=2:transfer_characteristics=2:matrix_coefficients=2','-threads','3',f+'.tmp.mp4'],capture_output=True,text=True)
    else: r=subprocess.run([sys.executable,'/home/user/cine/cinema2.py','2160',f+'.tmp.mp4',str(p['a']),str(p['b'])],capture_output=True,text=True,env=dict(os.environ,PRE='veryfast',CRF='24',MAXR='10M'))
    if r.returncode: raise SystemExit(r.stderr[-800:])
    os.replace(f+'.tmp.mp4',f);print('ok',p['f'],flush=True)
with ThreadPoolExecutor(4) as x: list(x.map(faz,P))
nq=lambda f:int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout)
t=sum(nq('r4k/'+p['f']) for p in P);q=round(L[-1]['fim']*25);print('quadros',t,'esperado',q);assert abs(t-q)<=1
open('r4k/lista.txt','w').write(''.join(f"file '{p['f']}'\n" for p in P));print('LISTA PRONTA')
