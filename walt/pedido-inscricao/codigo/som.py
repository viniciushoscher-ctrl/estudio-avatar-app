# clique.wav (toque real em tela, FSD50K 428634, CC0) e som de cada variação: só voz, só cliques, e os dois juntos
import json,subprocess,numpy as np,soundfile as sf
SR=48000;M=json.load(open('marcas.json'));x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i','/home/user/cine/sfx/428634.wav','-ac','1','-ar','48000','-af','highpass=250,lowpass=9000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
i=int(np.abs(x).argmax());c=x[max(0,i-200):i+4200].copy();c[-1500:]*=np.linspace(1,0,1500);c/=np.abs(c).max();sf.write('clique.wav',c*.5,SR)
for v,m in M.items():
    N=int(m['dur']*SR);w,_=sf.read(f'voz/{int(v):03d}.wav',dtype='float32');w=np.pad(w,(0,max(0,N-len(w))))[:N];k=np.zeros(N,np.float32)
    T=[(m['tap'],.32)]+([(m['down'],.13),(m['down']+.45,.13),(m['up2'],.13),(m['move'],.13)] if v=='4' else [])
    for t,g in T:
        a=int(t*SR)-200;k[a:a+len(c)]+=c[:N-a]*g
    sf.write(f'som/sub-{v}-voz.wav',w,SR,subtype='PCM_16');sf.write(f'som/sub-{v}-clique.wav',k,SR,subtype='PCM_16');sf.write(f'som/sub-{v}-junto.wav',w+k,SR,subtype='PCM_16');print(v,round(float(np.abs(w+k).max()),2))
