"""voz2.py NN PASTA clipe,clipe...: narração inteira no tom do canal + tempo de cada palavra DO ROTEIRO (voz/NNN.wav, palavras.json). Retoma."""
import subprocess,json,numpy as np,re,sys,os,difflib
from pathlib import Path
from faster_whisper import WhisperModel
NN,WD=sys.argv[1:3];CL=[c for c in sys.argv[3].split(',') if c] if len(sys.argv)>3 else []
PJ=Path('/mnt/project-files/canal-walt');os.makedirs(WD+'/voz',exist_ok=True)
L=[l for l in open(f'/home/user/prod/walt/video{NN}/roteiro.txt',encoding='utf-8').read().splitlines() if l.strip()]
LI=Path(WD)/'linhas' if (Path(WD)/'linhas').exists() else PJ/f'producao/video{NN}/linhas'
CF=LI.parent/'confere.json';CF=json.loads(CF.read_text()) if CF.exists() else {}
FT=dict((a+'/'+b,c) for a,b,c in (x.split('\t')[:3] for x in open(PJ/'walt-clipes-videos-4-a-8/falas-texto.tsv',encoding='utf-8').read().splitlines() if x.count('\t')>=2))
PULA=[int(x) for x in os.environ.get('PULA','').split()] # linhas trocadas por clipe pronto
J=[]
for n,l in enumerate(L,1):
    t=re.sub(r'\[[^\]]*\]','',l).strip();p=LI/f'fala-{n:03d}.wav'
    if n in PULA: continue
    if '[walt: lugar' in l or not p.exists(): 
        if not p.exists() and '[walt: lugar' not in l: print('FALTA',n)
        continue
    st=CF.get(str(n),{}).get('st',0.);ac=-np.sign(st)*min(1.5,max(0.,abs(st)-1.));P=2**((-0.7+ac)/12)
    J.append((f'{n:03d}',f'rubberband=pitch={P}:tempo=0.88:formant=preserved:pitchq=quality:window=standard,',str(p),t))
for c in CL: J.append((c,'',str(PJ/f'walt-clipes-videos-4-a-8/{c}-4k.mp4'),FT[c]))
F=WD+'/palavras.json';T=json.load(open(F)) if os.path.exists(F) else {}
m=None;nz=lambda s:re.sub(r"[^a-z0-9]",'',s.lower())
for k,f,p,t in J:
    o=f"{WD}/voz/{k.replace('/','-')}.wav"
    if k in T and T[k]['t']==t and os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(p): continue
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vn','-af',f+'loudnorm=I=-17:TP=-2:LRA=7','-ar','48000','-ac','1',o],check=True)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',o,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    m=m or WhisperModel('small.en',compute_type='int8',cpu_threads=4)
    w=[z for s in m.transcribe(x,word_timestamps=True,language='en',beam_size=1)[0] for z in s.words]
    S=[a for a in t.replace('—',' ').split() if nz(a)];A=[nz(a) for a in S];B=[nz(z.word) for z in w];D=len(x)/16000
    e=[None]*len(S);s=[None]*len(S)
    for a,b,q in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for i in range(q): s[a+i]=w[b+i].start;e[a+i]=w[b+i].end
    bat=sum(v is not None for v in s)/max(1,len(s))
    pts=[(-1,w[0].start if w else 0.)]+[(i,v) for i,v in enumerate(s) if v is not None]+[(len(S),w[-1].end if w else D)]
    s=[float(np.interp(i,[a for a,_ in pts],[b for _,b in pts])) if v is None else v for i,v in enumerate(s)]
    e=[(s[i+1] if i+1<len(s) else D) if v is None else v for i,v in enumerate(e)]
    T[k]=dict(t=t,p=[[a,round(b,2),round(c,2)] for a,b,c in zip(S,s,e)]);print(k,round(D,1),round(bat,2),flush=True)
    json.dump(T,open(F,'w'))
print('fim voz')
