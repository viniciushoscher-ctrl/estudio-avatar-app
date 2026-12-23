"""voz_longa.py NN (na pasta amNN): voz no tom do canal + tempo de cada palavra. Refaz só o que mudou."""
import subprocess,json,numpy as np,sys,os
from pathlib import Path
from faster_whisper import WhisperModel
sys.path.insert(0,'.');from clipes import C
V=sys.argv[1];PJ='/mnt/project-files/canal-walt/';P=2**(-0.7/12);os.makedirs('voz',exist_ok=True)
T=json.load(open('palavras.json')) if os.path.exists('palavras.json') else {}
jobs=[(f'n{int(p.stem[-3:]):03d}',f"rubberband=pitch={P}:tempo=0.88:formant=preserved:pitchq=quality:window=standard,",str(p)) for p in sorted(Path(PJ+f'producao/video{V}/linhas').glob('fala-*.wav'))]
jobs+=[(k,'',PJ+f'walt-clipes-videos-4-a-8/{c}-4k.mp4') for k,c in C.items()]
m=WhisperModel('small.en',compute_type='int8',cpu_threads=3)
for k,f,p in jobs:
    o=f'voz/{k}.wav'
    if k in T and os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(p): continue
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vn','-af',f+'loudnorm=I=-17:TP=-2:LRA=7','-ar','48000','-ac','1',o],check=True)
    a=subprocess.run(['ffmpeg','-v','error','-i',o,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout
    s,_=m.transcribe(np.frombuffer(a,np.float32).copy(),word_timestamps=True,language='en')
    T[k]=[[w.word.strip(),round(w.start,2),round(w.end,2)] for x in s for w in x.words]
    json.dump(T,open('palavras.json','w'));print(k,len(T[k]),flush=True)
print('PRONTO',len(T))
