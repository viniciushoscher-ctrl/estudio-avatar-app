import subprocess,json,sys,os,shutil,numpy as np,soundfile as sf
from pathlib import Path
W=Path('/home/user/estudio-avatar-app/walt');C=Path('/home/user/c73');os.chdir(C);A='/home/user/am73/'
for d in('voz','fone','fr','img'): os.makedirs(d,exist_ok=True)
for n in('img','prof','clipes.py','capa.png','tela_hw.png','cinema_l.py'):
    q=C/n
    if n=='img' and q.is_dir() and not q.is_symlink(): os.rmdir(q)
    if not q.exists(): os.symlink(A+n,q)
P=2**(-0.7/12)
from faster_whisper import WhisperModel
m=WhisperModel('small.en',compute_type='int8',cpu_threads=4);T={};X=[];t=0.;PAD=.75
for n in(1,2,3):
    o=f'voz/n{n}.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',f'linhas/fala-{n:03d}.wav','-af',f'rubberband=pitch={P}:tempo=0.88:formant=preserved:pitchq=quality:window=standard,loudnorm=I=-17:TP=-2:LRA=7','-ar','48000','-ac','1',o],check=True)
    y,_=sf.read(o,dtype='float32');r=np.sqrt((y[:len(y)//480*480].reshape(-1,480)**2).mean(1));f=np.where(r>max(r.max()*.02,10**(-52/20)))[0]
    y=y[max(0,f[0]*480-1200):(f[-1]+8)*480]
    a=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-ar','16000','-f','f32le','-'],input=y.tobytes(),capture_output=True).stdout
    w=[(x.word.strip(),round(x.start+t,3)) for s in m.transcribe(np.frombuffer(a,np.float32).copy(),word_timestamps=True,language='en')[0] for x in s.words]
    N=int(np.ceil((len(y)/48000+PAD)*25))*1920;z=np.zeros(N,np.float32);z[:len(y)]=y;X.append(z)
    T[str(n)]=dict(n=n,ini=round(t,3),fim=round(t+len(y)/48000,3),dur=N/48000,chave=f'n{n:03d}',src=[0,len(y)/48000],pal=w);t+=N/48000
sf.write('voz.wav',np.concatenate(X),48000);json.dump(T,open('tempos.json','w'))
json.dump(dict(frases=[dict(n=d['n'],ini=d['ini'],fim=d['fim']) for d in T.values()],duracao=t),open(W/'video73c/pecas.json','w'))
for d in T.values(): print(d['n'],d['ini'],d['fim'],d['dur'],d['pal'])
