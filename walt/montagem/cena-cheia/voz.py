"""python voz.py NN: narração no tom do canal + clipes do Walt, com o tempo de cada palavra -> voz/, palavras.json"""
import subprocess,json,numpy as np,sys,os,re
from concurrent.futures import ThreadPoolExecutor
from faster_whisper import WhisperModel
V=sys.argv[1];PJ='/mnt/project-files/canal-walt/';P=2**(-0.7/12);os.makedirs('voz',exist_ok=True)
C=json.load(open('config.json'));jobs=[]
clipes=sorted({c.split('#')[0] for v in C['antes'].values() for c in v}|{c.split('#')[0] for v in C['no_lugar'].values() for c in v}|{c.split('#')[0] for c in C.get('abre',[])})
R=[l for l in open(f'/home/user/estudio-avatar-app/walt/video{V}/roteiro.txt',encoding='utf-8').read().splitlines() if l.strip()]
for n in range(1,len(R)+1):
    f=f'linhas/fala-{n:03d}.wav' if os.path.exists('linhas') else PJ+f'producao/video{V}/linhas/fala-{n:03d}.wav'
    if str(n) in C['no_lugar']: continue
    jobs.append((f'n{n:03d}',f"rubberband=pitch={P}:tempo=0.88:formant=preserved:pitchq=quality:window=standard,",f))
for c in clipes: jobs.append(('w'+c[-3:],'',PJ+f'walt-clipes-videos-4-a-8/{c}-4k.mp4'))
T=json.load(open('palavras.json')) if os.path.exists('palavras.json') else {}
jobs=[j for j in jobs if j[0] not in T or not os.path.exists(f'voz/{j[0]}.wav')]
def conv(j):
    k,f,p=j;subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vn','-af',f+'loudnorm=I=-17:TP=-2:LRA=7','-ar','48000','-ac','1',f'voz/{k}.wav'],check=True)
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{k}.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
m=WhisperModel('small.en',compute_type='int8',cpu_threads=3,num_workers=1)
with ThreadPoolExecutor(2) as ex:
    for (k,_,_),a in zip(jobs,ex.map(conv,jobs)):
        s,_=m.transcribe(a,word_timestamps=True,language='en',beam_size=1);T[k]=[[w.word.strip(),round(w.start,2),round(w.end,2)] for x in s for w in x.words]
        if len(T)%20==0: json.dump(T,open('palavras.json','w'));print(len(T),flush=True)
json.dump(T,open('palavras.json','w'));print('fim',len(T))
