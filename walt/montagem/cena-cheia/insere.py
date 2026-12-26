"""python insere.py T0 trecho.wav trecho.mp4 "texto da fala": abre espaço em T0 (início de um plano) e encaixa um trecho pronto.
trecho.wav: fala já no tom do canal (e o clique, se houver); trecho.mp4: imagem 3840x2160 a 25 q/s com a mesma duração, ou
planos.json com imagens que já existem: [{"src":"vault","mov":"in","p":0.4,"txt":"<b>oi</b>"}, ...] (p = parte da duração; roda quadros.js depois).
Pode ser usado mais de uma vez; comece pelo ponto mais tarde do vídeo.
Move voz, tempos, planos, eventos, quadros do celular e blocos prontos; só o bloco cortado e o novo são renderizados.
Depois: mix.py, entrega.py, render.py, leve.sh."""
import sys,json,os,shutil,glob,subprocess,re,numpy as np,soundfile as sf
T0,WAV,MP4,TXT=float(sys.argv[1]),*sys.argv[2:5];C=json.load(open('config.json'))
S=json.load(open('shots.json'));T=json.load(open('tempos.json'));E=json.load(open('eventos.json'));f=lambda t:round(t*25)
y,s2=sf.read(WAV,dtype='float32');y=y.mean(1) if y.ndim>1 else y;PL=json.load(open(MP4)) if MP4.endswith('.json') else None
q=round((len(y)/s2+.3)*25) if PL else int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',MP4],capture_output=True,text=True).stdout.strip().strip(','));D=q/25
i0=next(i for i,s in enumerate(S) if abs(s['ini']-T0)<.001)
os.makedirs('antes_ins',exist_ok=True)
for x in('shots.json','tempos.json','eventos.json','config.json','blocos.json'):
    if os.path.exists(x): shutil.copy(x,'antes_ins/')
B=json.load(open('blocos.json')) if os.path.exists('blocos.json') else [[i,min(i+17,len(S)-1)] for i in range(0,len(S),18)]
MK=lambda s:f"m{f(s['ini'])}_{f(s['fim']-s['ini'])}";mot=[]
for s in S[i0:]:
    a=MK(s);n=f(s['fim'])-f(s['ini']);s['ini']=round(s['ini']+D,2);s['fim']=round(s['ini']+n/25,2)
    if s['tipo']=='motor': mot.append((a,MK(s)))
for a,b in reversed(mot):                                  # do fim para o começo: o nome novo nunca cai num que ainda não andou
    for x in glob.glob(f'fr/{a}.json')+glob.glob(f'fr/{a}_*.png'): os.replace(x,'fr/'+os.path.basename(x).replace(a,b,1))
novo=[];p=T0;m=max(s['id'] for s in S)+1
if PL:
    for z,x in enumerate(PL):
        e=round(T0+D,2) if z==len(PL)-1 else round(p+f(D*x['p'])/25,2);novo.append(dict(tipo='img',src=x['src'],mov=x.get('mov','in'),z0=x.get('z0',1.0),ini=round(p,2),fim=e,id=m+z,txt=[dict(html=x['txt'],at=x.get('at',.15),pos='be',tam=1.0)] if x.get('txt') else []));p=e
else: novo=[dict(tipo='seq',src=os.path.abspath(MP4),ini=T0,fim=round(T0+D,2),id=m,txt=[])]
S[i0:i0]=novo;K=len(novo);print('ids novos',','.join(str(s['id']) for s in novo))
assert all(abs(a['fim']-b['ini'])<1e-6 for a,b in zip(S,S[1:]))
ant=None
for k,d in T.items():
    if d['ini']+.1>=T0: d['ini']=round(d['ini']+D,3);d['fim']=round(d['fim']+D,3);d['pal']=[(p,round(t+D,3)) for p,t in d['pal']]
    else: ant=re.sub(r'\D','',k)
for e in E['eventos']:
    if e['t']+.06>=T0: e['t']=round(e['t']+D,2)
v,sr=sf.read('voz.wav',dtype='float32');assert s2==sr
c=int((T0-.04)*sr);n=round(D*sr);assert len(y)<=n+sr//25,(len(y)/sr,D);print('nível no corte dB',round(20*np.log10(np.abs(v[c-240:c+240]).max()+1e-9)))
y=np.pad(y,(int(.04*sr),n))[:n];sf.write('voz.tmp.wav',np.concatenate([v[:c],y,v[c:]]),sr);os.replace('voz.tmp.wav','voz.wav')
from faster_whisper import WhisperModel
import librosa
w=[x for s in WhisperModel('small.en',compute_type='int8',cpu_threads=2).transcribe(librosa.resample(y,orig_sr=sr,target_sr=16000),word_timestamps=True,language='en')[0] for x in s.words]
print('fala:',' '.join(x.word.strip() for x in w))
ch=ant+'z'
while ch in T: ch+='z'
T[ch]=dict(ini=round(T0-.04+w[0].start,3),fim=round(T0-.04+w[-1].end,3),pal=[(x.word.strip(),round(T0-.04+x.start,3)) for x in w],chave='n000',src=[0,D],txt=TXT)
T=dict(sorted(T.items(),key=lambda x:x[1]['ini']));N=[];os.makedirs('antes_ins/bl2160',exist_ok=True);os.makedirs('antes_ins/lv',exist_ok=True)
for a,b in reversed(B):
    if a>=i0: N+=[[a+K,b+K]];mv=lambda d:os.replace(f'{d}/{a:04d}.mp4',f'{d}/{a+K:04d}.mp4')
    elif b>=i0: N+=[[i0+K,b+K],[i0,i0+K-1],[a,i0-1]];mv=lambda d:os.replace(f'{d}/{a:04d}.mp4',f'antes_ins/{d}/{a:04d}.mp4')
    else: N+=[[a,b]];mv=lambda d:0
    if a==i0: N+=[[i0,i0+K-1]]
    for d in('bl2160','lv'):
        if os.path.exists(f'{d}/{a:04d}.mp4'): mv(d)
C.setdefault('inserido',[]).append([T0,D])
for n,o in(('shots',S),('tempos',T),('eventos',E),('config',C),('blocos',N[::-1])): json.dump(o,open(n+'.json','w'))
print('inserido',T0,D,'plano',i0,'blocos',len(N))
