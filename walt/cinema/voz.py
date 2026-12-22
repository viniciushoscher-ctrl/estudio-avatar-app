import subprocess,json,numpy as np,soundfile as sf,re
from faster_whisper import WhisperModel
PJ='/mnt/project-files/canal-walt/'
P=2**(-0.7/12)
L=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19]
C={'w101':'v08/fala-101','w070':'v07/fala-070','w095':'v08/fala-095','w046':'v05/fala-046','w111':'v08/fala-111','w012':'v04/fala-012','w001':'v04/fala-001','w088':'v07/fala-088','w080':'v07/fala-080'}
jobs=[]
for n in L: jobs.append((f'n{n:02d}',f"rubberband=pitch={P}:tempo=0.88:formant=preserved:pitchq=quality:window=standard,",PJ+f'narracao/v74/linhas/fala-{n:03d}.wav'))
for k,c in C.items(): jobs.append((k,'',PJ+f'walt-clipes-videos-4-a-8/{c}-4k.mp4'))
m=WhisperModel('small.en',compute_type='int8',cpu_threads=2)
T={}
for k,f,p in jobs:
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vn','-af',f+'loudnorm=I=-17:TP=-2:LRA=7','-ar','48000','-ac','1',f'voz/{k}.wav'],check=True)
    a16=subprocess.run(['ffmpeg','-v','error','-i',f'voz/{k}.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout
    s,_=m.transcribe(np.frombuffer(a16,np.float32).copy(),word_timestamps=True,language='en')
    T[k]=[[w.word.strip(),round(w.start,2),round(w.end,2)] for x in s for w in x.words]
    print(k,' '.join(f'{w}@{a}' for w,a,b in T[k]),flush=True)
json.dump(T,open('palavras.json','w'))
