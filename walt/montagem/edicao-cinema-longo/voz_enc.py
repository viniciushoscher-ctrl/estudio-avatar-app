"""voz_enc.py PASTA chave=arquivo.wav=texto ...: o mesmo tratamento do voz2.py para falas novas do encaixa.py (st do confere.json ao lado)."""
import subprocess,json,numpy as np,re,sys,os,difflib
from pathlib import Path
from faster_whisper import WhisperModel
WD=sys.argv[1];J=[]
for x in sys.argv[2:]:
    k,p,t=x.split('=',2);n=str(int(re.search(r'(\d+)\.wav',p)[1]));c=Path(p).parent.parent/'confere.json';st=json.loads(c.read_text()).get(n,{}).get('st',0.) if c.exists() else 0.
    ac=-np.sign(st)*min(1.5,max(0.,abs(st)-1.));P=2**((-0.7+ac)/12);J.append((k,f'rubberband=pitch={P}:tempo=0.88:formant=preserved:pitchq=quality:window=standard,',p,t))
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
