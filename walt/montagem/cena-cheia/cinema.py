"""Monta os shots em tela cheia: python cinema.py ALTURA saida.mp4 [id0 id1]"""
import json,sys,subprocess,numpy as np,cv2,os,glob
H=int(sys.argv[1]);W=H*16//9;SAI=sys.argv[2];FPS=25;K=H/2160
L=json.load(open('shots.json'));T=json.load(open('tempos.json'))
a,b=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,len(L)-1)
SO=os.environ.get('QUADROS')            # "0.5": só um quadro a cada x s, em jpg (conferência)
CL='/mnt/project-files/canal-walt/walt-clipes-videos-4-a-8/'
def clipe(ch): return CL+{4:'v04',5:'v05',6:'v06',7:'v07',8:'v08'}[next(v for v,lim in ((4,22),(5,46),(6,68),(7,90),(8,113)) if int(ch[1:])<=lim)]+f'/fala-{ch[1:]}-4k.mp4'
ARQ='/mnt/project-files/canal-walt/producao/cenas-arquivo/'
cv2.setNumThreads(1)
ez=lambda x:1-(1-min(1,max(0,x)))**3
rng=np.random.default_rng(1)
GR=[cv2.resize(rng.normal(0,1,(H//2,W//2)).astype(np.float32),(W,H)) for _ in range(5)]
GP=[np.clip(g*3.2,0,255).astype(np.uint8)[...,None].repeat(3,2) for g in GR];GN=[np.clip(-g*3.2,0,255).astype(np.uint8)[...,None].repeat(3,2) for g in GR]
yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);rr=((xx/(W/4)-.5)**2*1.1+(yy/(H/4)-.5)**2*1.3)
VG=cv2.resize(np.clip(1.04-.62*rr,.55,1),(W,H));VG8=(VG*255).astype(np.uint8)[...,None].repeat(3,2)
def fin(f,n,vin=True):
    if vin: f=cv2.multiply(f,VG8,scale=1/255)
    return cv2.subtract(cv2.add(f,GP[n%5]),GN[n%5])
_c={}
def foto(nome):
    if nome not in _c:
        _c.clear() if len(_c)>3 else None
        im=cv2.imread(f'up/{nome}.png') if os.path.exists(f'up/{nome}.png') else cv2.imread(f'img/{nome}.png')
        if im is None: im=np.full((768,1344,3),90,np.uint8)
        M=int(H*1.10);im=cv2.resize(im,(M*im.shape[1]//im.shape[0],M),interpolation=cv2.INTER_LANCZOS4 if M>im.shape[0] else cv2.INTER_AREA)
        s=cv2.GaussianBlur(im,(0,0),1.6*K*1.4+.3);im=cv2.addWeighted(im,1.45,s,-.45,0)
        d=cv2.imread(f'prof/{nome}.png',0);d=np.full(im.shape[:2],128,np.uint8) if d is None else d
        _c[nome]=(im,d.astype(np.float32)/255)
    return _c[nome]
MV={'in':(0,0,1.0,0,0,1.085),'lento':(0,0,1.03,.004,0,1.085),'dir':(-.016,0,1.07,.016,-.003,1.09),'esq':(.018,0,1.07,-.018,0,1.09)}
def camera(nome,mov,p,t,z0=1.0,par=.011):
    im,d=foto(nome);h,w=im.shape[:2];m=MV[mov];e=p*.75+.25*(p*p*(3-2*p))
    x=m[0]+(m[3]-m[0])*e;y=m[1]+(m[4]-m[1])*e;z=(m[2]+(m[5]-m[2])*e)*z0
    x+=.0016*np.sin(t*1.7+.4)+.0009*np.sin(t*3.9);y+=.0014*np.sin(t*2.1+1)+.0008*np.sin(t*4.3)   # mão na câmera
    qh,qw=H//12,W//12;v,u=np.mgrid[0:qh,0:qw].astype(np.float32);u=(u+.5)/qw-.5;v=(v+.5)/qh-.5
    dd=cv2.resize(d,(qw,qh),interpolation=cv2.INTER_AREA);dd=cv2.GaussianBlur(dd,(0,0),1.6)-.5
    zz=z*(1+(e-.5)*par*5*dd)                            # perto cresce mais que o fundo
    px=(m[3]-m[0])*(e-.5)*1.3*dd
    U=((u/zz+x*.6+px+.5)*w).astype(np.float32);V=((v/zz)*w*9/16+(y+.5)*h).astype(np.float32)
    w2,h2=(W*2//3,H*2//3) if H==2160 else (W,H)          # a imagem nasce em 1152 px: 1440p por dentro basta e corre o dobro
    o=cv2.remap(im,cv2.resize(U,(w2,h2),interpolation=cv2.INTER_LINEAR),cv2.resize(V,(w2,h2),interpolation=cv2.INTER_LINEAR),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return cv2.resize(o,(W,H),interpolation=cv2.INTER_LINEAR) if w2!=W else o
_p={}
def png(f):
    if f not in _p:
        if len(_p)>6: _p.pop(next(iter(_p)))
        im=cv2.imread(f,cv2.IMREAD_UNCHANGED)
        if f[3] not in 'fm': im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA) if H!=2160 else im
        im[...,:3]=cv2.multiply(im[...,:3],im[...,3:].repeat(3,2),scale=1/255);_p[f]=im
    return _p[f]
def cola(f,im,op=1.0,dy=0,z=1.0):
    """camada RGBA pré-multiplicada, só na área usada"""
    x,y,w,h=cv2.boundingRect(cv2.findNonZero(im[::4,::4,3]) if im[::4,::4,3].any() else np.zeros((1,1,2),np.int32));x,y,w,h=x*4,y*4,w*4+4,h*4+4
    s=im[y:min(H,y+h),x:min(W,x+w)]
    if z!=1.0:
        h0,w0=s.shape[:2];s=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);x-=int((s.shape[1]-w0)/2);y-=int((s.shape[0]-h0)/2)
    y+=int(dy)
    x0,y0=max(0,-x),max(0,-y);s=s[y0:,x0:];x,y=max(0,x),max(0,y);s=s[:H-y,:W-x]
    if s.size==0: return f
    if op<1: s=cv2.convertScaleAbs(s,alpha=op)
    r=f[y:y+s.shape[0],x:x+s.shape[1]]
    f[y:y+s.shape[0],x:x+s.shape[1]]=cv2.add(cv2.multiply(r,cv2.bitwise_not(cv2.cvtColor(s[...,3],cv2.COLOR_GRAY2BGR)),scale=1/255),s[...,:3]);return f
# câmera do celular: centro x,y (fração da tela), escala (1 = altura 2660 px em 4K), giro em y e z (graus): início -> fim
CAM={'frente':((.29,.59,.95,-13,-2),(.29,.57,1.02,-6,-1)),'perto':((.33,.40,1.12,11,3),(.33,.43,1.18,5,1.5)),
'soco':((.32,.44,1.05,-9,-2),(.33,.45,1.30,-4,-1)),'texto':((.5,.86,1.42,9,1.5),(.5,.90,1.54,3,.5)),'meio':((.5,.60,1.08,-12,-1.5),(.5,.58,1.2,-5,-.5)),'texto2':((.31,.80,1.18,-10,-2),(.32,.84,1.27,-5,-1)),
'notif':((.33,.55,1.12,10,2),(.33,.52,1.2,5,1)),'lado':((.27,.60,1.0,-14,-2),(.27,.57,1.08,-7,-1)),'meio2':((.5,.64,1.24,11,1.5),(.5,.60,1.36,4,.5)),'alto':((.5,.74,1.3,-9,-1),(.5,.72,1.4,-3,0)),'ilha':((.36,1.28,1.65,8,1),(.33,1.45,2.0,3,0)),'topo':((.5,.98,1.35,-10,-2),(.5,1.0,1.46,-4,-1))}
def fone(f,q,cam,p,t,alvo=None):
    if cam in('zoom','zoom2','zoomE'):           # chega perto da linha destacada
        s0,s1,x0,gy=(1.25,1.72,.5,9) if cam=='zoom' else (1.2,1.45,.29,-9) if cam=='zoomE' else (1.55,1.9,.5,-9);yy_=1180 if alvo is None else alvo
        cy=lambda s:.5-(min(2150,max(560,yy_))-1330)*s/2160*1.0
        c0,c1=(x0,cy(s0),s0,gy,gy*.12),(x0,cy(s1),s1,gy*.35,0)
    else: c0,c1=CAM[cam]
    e=ez(p*1.15)*.7+p*.3;x,y,s,ry,rz=[u+(v-u)*e for u,v in zip(c0,c1)]
    x+=.0012*np.sin(t*1.5);y+=.002*np.sin(t*1.9+1);ry+=.5*np.sin(t*1.1)
    h,w=2660,1300;ay,az=np.radians(ry),np.radians(rz);f0=7000.
    pts=np.array([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],np.float64)
    X=pts[:,0]*np.cos(ay);Z=pts[:,0]*np.sin(ay);Y=pts[:,1];k=f0/(f0+Z);X,Y=X*k,Y*k
    X,Y=X*np.cos(az)-Y*np.sin(az),X*np.sin(az)+Y*np.cos(az)
    D=np.stack([X*s*K+x*W,Y*s*K+y*H],1).astype(np.float32);S=np.float32([[0,0],[w,0],[w,h],[0,h]])
    im=q
    sc=s*K
    if sc<.6: im=cv2.resize(q,None,fx=sc*1.15,fy=sc*1.15,interpolation=cv2.INTER_AREA);S=S*(sc*1.15)
    M=cv2.getPerspectiveTransform(S,D)
    # sombra em 1/8
    R=8;m8=np.diag([1/R,1/R,1.])@np.array([[1,0,46*K],[0,1,70*K],[0,0,1.]])@M
    sh=cv2.warpPerspective(im[...,3],m8,(W//R,H//R),flags=cv2.INTER_AREA);sh=cv2.GaussianBlur(sh,(0,0),64*K/R+.5)
    sh=cv2.resize(sh,(W,H));f=cv2.multiply(f,cv2.cvtColor(255-cv2.convertScaleAbs(sh,alpha=.72),cv2.COLOR_GRAY2BGR),scale=1/255)
    x0,y0=np.maximum(np.floor(D.min(0)).astype(int)-2,0);x1,y1=np.ceil(D.max(0)).astype(int)+2;x1,y1=min(W,x1),min(H,y1)
    o=cv2.warpPerspective(im,np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    r=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=cv2.add(cv2.multiply(r,cv2.cvtColor(255-o[...,3],cv2.COLOR_GRAY2BGR),scale=1/255),o[...,:3]);return f
_b={}
def fundo(nome,p,t,esc=.72,sig=8):
    k=(nome,sig)
    if k not in _b:
        im,_=foto(nome);s=cv2.resize(im,(W//4,int(W//4*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA);s=cv2.GaussianBlur(s,(0,0),sig*K+.1);_b[k]=cv2.convertScaleAbs(s,alpha=esc)
    im=_b[k];h,w=im.shape[:2];z=(4.35+.22*p);M=np.float32([[z,0,W/2-w/2*z-22*K*4*(p-.5)],[0,z,H/2-h/2*z]])
    M[:,:2]*=.5;M[:,2]=M[:,2]*.5-.25;q=cv2.warpAffine(im,M,(W//2,H//2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)   # já é desfocado: metade do tamanho basta
    return cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR)
SH=np.linspace(0,1,H,dtype=np.float32)
def sombra_texto(f,pos,op):
    """escurece de leve o canto do texto, sem caixa"""
    if pos in('dir','topo','painel','faixa'): return f
    k=('st');
    if k not in _b:
        g=np.clip((yy/(H/4)-.42)/.58,0,1)*np.clip(1.25-xx/(W/4)*.8,0,1)*.62;_b[k]=cv2.resize(g,(W,H))
    return cv2.multiply(f,cv2.cvtColor(cv2.convertScaleAbs(_b[k],alpha=-255*op,beta=255),cv2.COLOR_GRAY2BGR),scale=1/255)
MK=lambda s:f"fr/m{round(s['ini']*25)}_{round((s['fim']-s['ini'])*25)}"
def quadro(s,i,cap=None):
    N=max(1,round((s['fim']-s['ini'])*FPS));p=i/max(1,N-1);t=i/FPS
    if s['tipo']=='img': f=camera(s['src'],s['mov'],p,t+s['id'],s.get('z0',1.0))
    elif s['tipo']=='fone':
        m=s.setdefault('_m',json.load(open(f"fr/f{s['id']}.json")));f=fundo(s['bg'],p,t);f=fone(f,png(f"fr/f{s['id']}_{m[min(i,len(m)-1)]}.png"),s['cam'],p,t+s['id'])
    elif s['tipo']=='motor':
        if '_m' not in s:
            s['_m']=json.load(open(MK(s)+'.json'));y=[v for v in s['_m']['ys'][int(N*.25):] if v is not None];s['_y']=float(np.median(y))+38 if y else None
        m=s['_m']['m'];f=fundo(s['bg'],p,t);f=fone(f,png(f"{MK(s)}_{m[min(i,len(m)-1)]}.png"),s['cam'],p,t+s['id'],s['_y'])
    elif s['tipo']=='carta':
        f=fundo(s['bg'],p,t,.5,5);e=1 if s.get('cont') else ez(t/.25);f=cola(f,png(f"fr/c{s['id']}.png"),e,(1-(1 if s.get('cont') else ez(t/.3)))*40*K,1+.018*p)
    elif s['tipo']=='film': f=cap(i)
    elif s['tipo']=='seq': return cap(i)
    elif s['tipo']=='placar' and t<s.get('foto_ate',0): f=camera(s['bg'],'esq',t/s['foto_ate'],t,1.12)
    elif s['tipo']=='placar':
        t-=s.get('foto_ate',0)
        f=fundo(s['bg'],p,t,.55,5);n=sum(t>=x for x in s['passo']);u=max([x for x in s['passo'] if t>=x],default=-9)
        f=cola(f,png(f"fr/p{s['id']}_{n}.png"),ez(t/.3),(1-ez(t/.35))*60*K,1+.02*max(0,1-(t-u)/.2)+.02*p)
    else:
        f=cap(i);z=s['z']*(1+.035*p)
        if z>1: h,w=f.shape[:2];ch,cw=h/z,w/z;x0=(w-cw)/2+w*.0;y0=(h-ch)*.22;f=cv2.warpAffine(f,np.float32([[z,0,-x0*z],[0,z,-y0*z]]),(W,H),flags=cv2.INTER_LINEAR)
    vin=s['tipo']!='walt'
    f=fin(f,i,vin)
    for k,x in enumerate(s.get('txt',[])):
        q=(t-x['at'])/.28
        if q>0: f=sombra_texto(f,x['pos'],ez(q));f=cola(f,png(f"fr/t{s['id']}_{k}.png"),ez(q),(1-ez(q))*46*K,1+.012*p)
    if s.get('flash') and s['fim']-s['ini']>3.4 and 0<=t-3.35<.22: f=cv2.addWeighted(f,1-(1-(t-3.35)/.22)*.75,np.full_like(f,255),(1-(t-3.35)/.22)*.75,0)
    return f
def walt(s):
    if s['tipo']=='seq':                 # trecho pronto em mp4 (insere.py)
        p=subprocess.Popen(['ffmpeg','-v','error','-i',s['src'],'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);st={'f':np.zeros((H,W,3),np.uint8)}
        def cap(i):
            x=p.stdout.read(W*H*3)
            if len(x)==W*H*3: st['f']=np.frombuffer(x,np.uint8).reshape(H,W,3)
            return st['f'].copy()
        return cap,p
    if s['tipo']=='film':                # filme de domínio público em tela cheia, cortado em 16:9, 25 q/s
        p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(s['s']),'-i',ARQ+s['src']+'.mp4','-vf',f"fps=25,crop='min(iw,ih*16/9)':'min(ih,iw*9/16)':(iw-ow)/2:(ih-oh)*.35,hqdn3d=3:2:4:3,scale={W}:{H}:flags=lanczos,unsharp=5:5:.6,eq=gamma=1.12:contrast=1.06",'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);st={'f':np.zeros((H,W,3),np.uint8)}
        def cap(i):
            x=p.stdout.read(W*H*3)
            if len(x)==W*H*3: st['f']=np.frombuffer(x,np.uint8).reshape(H,W,3)
            return st['f'].copy()
        return cap,p
    d=T[s['nome']];src=d['src'][0]+(s['ini']-d['ini'])
    N=round((s['fim']-s['ini'])*FPS);r=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,src):.3f}','-i',clipe(d['chave']),'-frames:v',str(N+2),'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE) if False else None
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{max(0,src):.3f}','-i',clipe(d['chave']),'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    st={'f':None}
    def cap(i):
        x=p.stdout.read(W*H*3)
        if len(x)==W*H*3: st['f']=np.frombuffer(x,np.uint8).reshape(H,W,3)
        return st['f'].copy()
    return cap,p
if SO:
    os.makedirs(SAI,exist_ok=True);passo=float(SO)
    for s in L[a:b+1]:
        t=np.ceil(s['ini']/passo)*passo;N=round((s['fim']-s['ini'])*FPS);tt=[]
        while t<s['fim']-.02: tt.append(t);t+=passo
        if not tt and os.environ.get('TODOS'): tt=[(s['ini']+s['fim'])/2+.2]
        cap,pr=walt(s) if s['tipo'] in('walt','film','seq') else (None,None);cur=-1
        for t in tt:
            i=min(N-1,round((t-s['ini'])*FPS))
            if cap: 
                while cur<i: fr=cap(0);cur+=1
                f=quadro(s,i,lambda _:fr)
            else: f=quadro(s,i)
            cv2.imwrite(f'{SAI}/{t:06.2f}.jpg',f,[1,88])
        if pr: pr.kill()
else:
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset',os.environ.get('PRE','veryfast'),'-crf',os.environ.get('CRF','24'),'-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-threads','2',SAI],stdin=subprocess.PIPE)
    for s in L[a:b+1]:
        cap,pr=walt(s) if s['tipo'] in('walt','film','seq') else (None,None)
        for i in range(round((s['fim']-s['ini'])*FPS)): e.stdin.write(quadro(s,i,cap).tobytes())
        if pr: pr.kill()
        print(s['id'],flush=True)
    e.stdin.close();e.wait()
