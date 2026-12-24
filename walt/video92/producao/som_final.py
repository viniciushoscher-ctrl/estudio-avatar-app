"""mix.wav + pedido de inscrição (sub-3) em 306.04 s, com a música da hora por baixo -> som_final.wav"""
import soundfile as sf,numpy as np,subprocess
K='/mnt/project-files/canal-walt/producao/ferramentas/pedido-inscricao/sub-3.mp4';SR=48000;C=int(306.04*SR);N=int(15.72*SR)
r=lambda f,*a:np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
k=r(K);k=np.pad(k,((0,max(0,N-len(k))),(0,0)))[:N]
k*=10**(2.7/20)
m=r('/home/user/cine7/mus/Bossa_Antigua.mp3','-ss','8','-t','15.72')[:N];m*=10**(-31/20)/np.sqrt((m**2).mean())
f=int(.4*SR);m[:f]*=np.linspace(0,1,f)[:,None];m[-f:]*=np.linspace(1,0,f)[:,None]
x,_=sf.read('mix.wav',dtype='float32');a=x[:C].copy();b=x[C:].copy();g=int(.12*SR);a[-g:]*=np.linspace(1,0,g)[:,None];b[:g]*=np.linspace(0,1,g)[:,None]
sf.write('som_final.wav',np.clip(np.concatenate([a,k+m,b]),-.98,.98),SR);d=lambda v:20*np.log10(np.sqrt((v**2).mean()));print('kit',d(k),'antes',d(a[-15*SR:]),'pico',abs(k+m).max())
