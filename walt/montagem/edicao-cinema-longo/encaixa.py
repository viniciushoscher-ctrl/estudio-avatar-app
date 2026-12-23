"""encaixa.py NN: põe falas novas num vídeo já montado sem refazer os blocos prontos.
Lê encaixes.py da pasta do vídeo: ENC=[dict(em=INI de uma cena, falas=[(chave,texto,wav cru)] ou clipe='x.mp4', cenas=[(palavra ou None, cena)], antes=.2, depois=.26)]
Guarda os originais em base/ (sempre parte deles) e grava shots, tempos, eventos, pecas e voz.wav novos, a lista de blocos (plano_blocos.json) e enc/clipes.json."""
import sys,os,json,shutil,subprocess,math,re,numpy as np,soundfile as sf
NN=sys.argv[1];os.chdir(f'/home/user/v{NN}');sys.path[:0]=['/home/user/cine','.']
FS=('shots.json','tempos.json','eventos.json','pecas.json','voz.wav');SR=48000;NB=60
if not os.path.exists('base'):
    os.makedirs('base');[shutil.copy2(f,'base/'+f) for f in FS]
B=lambda f:json.load(open('base/'+f))
import encaixes;ENC=sorted(encaixes.ENC,key=lambda e:e['em'])
S=B('shots.json');T=B('tempos.json');EV=B('eventos.json');PC=B('pecas.json');v,_=sf.read('base/voz.wav',dtype='float32')
# blocos do render original, pela mesma conta do render.py
tot=S[-1]['fim'];blocos=[];a=0
for k in range(NB):
    b=max(a,max(i for i,s in enumerate(S) if s['ini']<tot*(k+1)/NB-.01)) if k<NB-1 else len(S)-1
    if a<=b: blocos.append((a,b))
    a=b+1
import audio2
q4=lambda x:math.ceil(x*25-1e-6)/25
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
novos=[];nid=900
for e in ENC:
    i=next(i for i,s in enumerate(S) if abs(s['ini']-e['em'])<.011);e['i']=i;e['em']=S[i]['ini'];e['sh']=[];e['T']={}
    if e.get('clipe'):
        e['D']=round(dur(e['clipe'])*25)/25;y=audio2.np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',e.get('voz') or e['clipe'],'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
        e['voz_']=[(0,y)] if e.get('voz') else [];e['T']=e.get('tempos',{});e['sh']=[dict(tipo='clipe',src=e['clipe'],txt=[],ini=0,fim=e['D'],nome=e.get('nome','clipe'),id=nid)];nid+=1
    else:
        t=e.get('antes',.2);e['voz_']=[]
        for ch,tx in e['falas']:
            y,p,x0,x1=audio2.trecho(ch);e['voz_'].append((t,y));e['T'][ch]=dict(ini=t,fim=t+len(y)/SR,pal=[(w,t+x) for w,x in p],chave=ch,src=[x0,x1]);t+=len(y)/SR+e.get('entre',.34)
        e['D']=q4(t-e.get('entre',.34)+e.get('depois',.26));pal=[z for d in e['T'].values() for z in d['pal']]
        for n,(w,c) in enumerate(e['cenas']):
            ini=0 if w is None else next(x for z,x in pal if z.lower().startswith(w.lower()));c=dict(c);c['ini']=round(round(max(0,ini-.12)*25)/25,2) if w else 0
            c['txt']=[dict(x,at=(x['at'] if not isinstance(x['at'],str) else next(y for z,y in pal if z.lower().startswith(x['at'].lower()))-c['ini'])) for x in c.get('txt',[])]
            c.update(nome=next(iter(e['T'])),id=nid);nid+=1;e['sh'].append(c)
        for c,d in zip(e['sh'],e['sh'][1:]+[dict(ini=e['D'])]): c['fim']=d['ini']
sh=lambda t:t+sum(e['D'] for e in ENC if t>=e['em']-1e-6)
# som
out=[];p=0
for e in ENC:
    c=round(e['em']*SR);out.append(v[p:c]);z=np.zeros(round(e['D']*SR),np.float32)
    for t,y in e['voz_']: k=int(t*SR);y=y[:len(z)-k];z[k:k+len(y)]+=y
    out.append(z);p=c
out.append(v[p:]);sf.write('voz.wav',np.concatenate(out),SR)
# cenas, tempos, eventos
N=[];mapa={}
for i,s in enumerate(S):
    for e in ENC:
        if e['i']==i:
            t0=sh(e['em'])-e['D'];e['t0']=t0
            for c in e['sh']: N.append(dict(c,ini=round(t0+c['ini'],2),fim=round(t0+c['fim'],2),novo=1))
    d=sh(s['ini'])-s['ini'];mapa[i]=len(N);N.append(dict(s,ini=round(s['ini']+d,2),fim=round(s['fim']+d,2)))
for x,y in zip(N,N[1:]): assert abs(x['fim']-y['ini'])<.011,(x,y)
for d in T.values(): m=sh(d['ini'])-d['ini'];d['ini']+=m;d['fim']+=m;d['pal']=[(w,round(t+m,3)) for w,t in d['pal']]
for e in ENC:
    for k,d in e['T'].items(): T[k]=dict(d,ini=round(d['ini']+e['t0'],3),fim=round(d['fim']+e['t0'],3),pal=[(w,round(t+e['t0'],3)) for w,t in d['pal']])
for x in EV['eventos']: x['t']=round(sh(x['t']),3)
for f in PC['frases']: m=sh(f['ini'])-f['ini'];f['ini']+=m;f['fim']+=m
PC['duracao']=N[-1]['fim']
json.dump(N,open('shots.json','w'));json.dump(T,open('tempos.json','w'));json.dump(EV,open('eventos.json','w'));json.dump(PC,open('pecas.json','w'))
# blocos: inteiros continuam; os que têm encaixe no meio são refeitos em dois pedaços
PB=[]
for a,b in blocos:
    cs=sorted(e['i'] for e in ENC if a<=e['i']<=b);x=a
    for c in cs+[b+1]:
        if c>x: PB.append(dict(f=f'b{a:04d}.mp4',velho=1) if (x,c-1)==(a,b) else dict(f=f'n{x:04d}_{c-1:04d}.mp4',a=mapa[x],b=mapa[c-1]))
        for e in ENC:
            if e['i']==c and c<=b:
                k=[i for i,s in enumerate(N) if s['id'] in {z['id'] for z in e['sh']}];PB.append(dict(f=f'x{e["sh"][0]["id"]}.mp4',a=k[0],b=k[-1],clipe=e.get('clipe')))
        x=c
json.dump(PB,open('plano_blocos.json','w'),indent=0)
cob=sum(p['b']-p['a']+1 if 'a' in p else next(b-a+1 for a,b in blocos if p['f']==f'b{a:04d}.mp4') for p in PB);assert cob==len(N),(cob,len(N))
print('duração',N[-1]['fim'],'encaixes',[(round(e['t0'],2),e['D']) for e in ENC],'refazer',[p['f'] for p in PB if not p.get('velho')],'ids',[s['id'] for s in N if s.get('novo')])
