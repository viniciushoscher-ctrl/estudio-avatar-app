import subprocess,json,sys,numpy as np
from faster_whisper import WhisperModel
PJ='/mnt/project-files/canal-walt/walt-clipes-videos-4-a-8/';P=2**(-0.7/12);k0,K=int(sys.argv[1]),int(sys.argv[2])
G={4:(1,22),5:(23,46),6:(47,68),7:(69,90),8:(91,113)}
def clipe(n):
    v=[a for a,(x,y) in G.items() if x<=n<=y][0];return f'{PJ}v{v:02d}/fala-{n:03d}-4k.mp4'
jobs=[(f'n{n:02d}',f"rubberband=pitch={P}:tempo=0.88:formant=preserved:pitchq=quality:window=standard,",f'linhas/fala-{n:03d}.wav') for n in range(20,137) if n not in (23,69,136)]
jobs+=[(f'w{n:03d}','',clipe(n)) for n in (60,97,103,30,31,33,85,88,81,43,14,34,59,99,32,5,44,12,111,112,22)]
m=WhisperModel('small.en',compute_type='int8',cpu_threads=2);T={}
for k,f,p in jobs[k0::K]:
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vn','-af',f+'loudnorm=I=-17:TP=-2:LRA=7','-ar','48000','-ac','1',f'voz/{k}.wav'],check=True)
    a=subprocess.run(['ffmpeg','-v','error','-i',f'voz/{k}.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout
    s,_=m.transcribe(np.frombuffer(a,np.float32).copy(),word_timestamps=True,language='en',beam_size=1)
    T[k]=[[w.word.strip(),round(w.start,2),round(w.end,2)] for x in s for w in x.words]
    json.dump(T,open(f'pal{k0}.json','w'))
print('ok')
