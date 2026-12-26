"""leve4k.py NN: regrava os blocos 4K de r4k em r4k-leve (~9 Mb/s no máximo) e junta com o som. Retoma de onde parou."""
import sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
os.chdir(f'/home/user/v{sys.argv[1]}');os.makedirs('r4k-leve',exist_ok=True)
B=[l.split("'")[1] for l in open('r4k/lista.txt')]
def faz(b):
    o='r4k-leve/'+b
    if os.path.exists(o): return
    subprocess.run(['ffmpeg','-v','error','-y','-threads','2','-i','r4k/'+b,'-an','-c:v','libx264','-preset','veryfast','-crf','24','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-threads','2',o+'.tmp.mp4'],check=True);os.replace(o+'.tmp.mp4',o);print('ok',b,flush=True)
with ThreadPoolExecutor(3) as p: list(p.map(faz,B))
open('r4k-leve/lista.txt','w').write(''.join(f"file '{b}'\n" for b in B))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','r4k-leve/lista.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',f'r4k-leve/walt-v{sys.argv[1]}-4k.mp4'],check=True);print('FIM')
