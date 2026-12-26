"""Plano de cortes do 80. As cenas vêm do cenas.txt escrito pela conversa do 61 e 63; aqui entram os clipes do Walt, o QR perto dos 2 min e as listas no meu motor."""
import sys,json,re;sys.path.insert(0,'/home/user/cine')
import audio2;from lib import *
LN=[l for l in open('/home/user/prod/walt/video80/roteiro.txt',encoding='utf-8').read().splitlines() if l.strip()]
W=audio2.W
C=lambda c,i=0,f=None:(c,i,f)
ANTES={1:[C('v08/fala-100',0,'that.')],7:[C('v06/fala-068',9,'Walt.')],8:[C('v05/fala-027',0,'twice.')],12:[C('v05/fala-035'),C('v05/fala-029')],19:[C('v08/fala-101',0,'you.')],41:[C('v08/fala-093',8)],48:[C('v05/fala-034',2)],54:[C('v05/fala-031')],57:[C('v08/fala-091')],65:[C('v06/fala-059')],68:[C('v05/fala-032',0,'taps.')],86:[C('v08/fala-099')],97:[C('v04/fala-012',0,'great.')],101:[C('v08/fala-103')],112:[C('v05/fala-043')],118:[C('v05/fala-044')],143:[C('v05/fala-045')]}
LUGAR={40:[C('v08/fala-097',11)],51:[],64:[C('v05/fala-030',0,'wait.')]}      # as falas "Take your time." viram o próprio Walt; a 51 era o aviso da apostila, que foi para perto dos 2 min
PAUSA={39:3.5,63:3.5,131:2.5}
def seq():
    S=[]
    def clipe(c,i,f,g):
        j=None if f is None else [p[0] for p in W[c]['p']].index(f)
        S.append((c,c,i,j,g,1.7 if c=='v05/fala-029' else .05))
    for n,l in enumerate(LN,1):
        g=.5 if '[p:' in l else .32
        if n in(6,97): g=.8
        for c,i,f in ANTES.get(n,[]): clipe(c,i,f,0 if n==1 else .4);g=.22
        if n in LUGAR:
            for c,i,f in LUGAR[n]: clipe(c,i,f,.4)
            continue
        S.append((f'{n:03d}',f'{n:03d}',0,None,g,PAUSA.get(n,0)))
    return S
T=audio2.monta(seq())
class P80(Plano):
    def t(s,k,fr=None,off=0.): return s.T[k]['pal'][fr][1]+off if isinstance(fr,int) and not isinstance(fr,bool) else super().t(k,fr,off)
P=P80(T)
CAR=json.load(open('/home/user/prod/walt/motor-iphone/telas/v80.json'))['cartoes']
TIT=dict(look='Search <b>yourself</b>',where='Where it <b>comes from</b>',epsilon='It <b>really</b> happened',mail='Stop the <b>credit offers</b>',jobs2='Jobs <b>6 to 10</b>',clean='Take these <b>off your page</b>',freeze='Freeze <b>all three</b>',opt='Ask to be <b>removed</b>',paper='Your <b>little list</b>',bonus='Three <b>extra</b> jobs',tally='Your <b>score</b>',quarter='<b>Four times</b> a year',summary='The <b>whole</b> afternoon')
def lst(bg,nome,n):
    b=5 if nome=='jobs2' else 0;it=[[x[0],x[1],b+i] for i,x in enumerate(CAR[nome]['itens'],1)]
    o=dict(k='lista',tit=TIT[nome],itens=it,n=n or len(it),h=n-1,dim=1)
    return G(bg,(0,o),som='toques')
def marcas(bg,n): return G(bg,(0,dict(k='marcas',tit='Your <b>points</b> today',tot=10,on=list(range(1,n+1)))),som='toques')
def gt(bg,num,sub):
    f=820 if len(num)<=2 else 720 if len(num)<=4 else 560 if len(num)<=8 else 400
    return G(bg,(0,dict(k='gt',tam=f,html=f'<b>{num}</b><div style="font-size:{215/f:.2f}em;letter-spacing:-4px;margin-top:.25em;font-weight:800;color:#fff">{re.sub("</?b>","",sub)}</div>')),som='grave')
FUNDO={**{n:'margaret' for n in range(8,16)},34:'folha_papel',35:'folha_papel',36:'folha_papel',37:'clube_jardim',38:'placa_estrada',**{n:'cafe_manha' for n in range(52,57)},**{n:'caminho_correio' for n in range(59,64)},68:'sapataria',85:'porao',1:'casa_margaret'}
CE=[]
for l in open('/home/user/c80/cenas.txt',encoding='utf-8').read().split('[imagens]')[0].splitlines():
    if not l.strip() or l[0]=='#': continue
    txt=re.findall(r'"([^"]*)"',l);p=re.sub(r'"[^"]*"','',l).split()
    if p[0][-1]=='+' or int(p[0]) in LUGAR or p[2]=='walt': continue
    CE.append([int(p[0]),p[1],p[2],p[3:],txt[0] if txt else None])
norm=lambda s:nz(s.replace('’',''))
ult='casa_margaret';sai={};somatoria={n:i for i,n in enumerate(range(132,140),1)};uso={}
for n,gat,tp,arg,tt in CE:
    k=f'{n:03d}';pal=[norm(a) for a,_ in T[k]['pal']]
    if gat=='.': i=None
    else:
        w,_,q=gat[1:].partition('#');c=[a for a,x in enumerate(pal) if x==norm(w)]
        if len(c)<=int(q or 0): print('GATILHO',n,gat);continue
        i=c[int(q or 0)]
    if n==7 and i is None: i=None
    if tp in('img','pausa'):
        ult=arg[0];mv=[a for a in arg[1:] if a in('in','lento','dir','esq')] or ['in'];z=[float(a[1:]) for a in arg if re.fullmatch(r'z[\d.]+',a)]
        uso[ult]=uso.get(ult,0)+1
        if mv[0]=='in' and uso[ult]%2==0: mv=['lento']
        c=I(ult,mv[0],*([tx(tt)] if tt else []),**(dict(z0=z[0]) if z else {}))
        if tp=='pausa': c=S('folha_papel','<b>Pause here</b><br>and do it now')
    elif tp=='fone': c=S(FUNDO[n],*([tt] if tt else []))
    elif tp=='placar': c=marcas(ult,int(arg[0].split('/')[0])) if n!=6 else I('folha_papel','in',tx(tt))
    elif tp in('numero','carimbo'): c=gt(ult,' '.join(arg),tt)
    elif tp=='lista': c=lst('familia_torta' if n>130 else ult,*( (arg[0],int(arg[1])) if arg else ('summary',somatoria[n])))
    elif tp=='guia': c=I('familia_torta','lento',tx('<b>2 jobs</b> today.<br>1 website tomorrow.'))
    sai.setdefault(n,[]).append((i,c))
# acertos meus
sai[7]=[x for x in sai[7]];sai[7][0]=(None,sai[7][0][1])
sai[63]=[(None,S('folha_papel','<b>Pause here</b>.<br>Pick 3 apps<br>to say <b>no</b> to'))]
for n,it in sai.items():
    P.add(n,*[c if i is None else (i,c) for i,c in it])
NOME={'v06/fala-068':[tx('Walt Harper<small>Walter Harper Tips</small>',.2)]}
z=0
for d in list(ANTES.values())+list(LUGAR.values()):
    for c,_,_ in d: z+=1;P.add(c,dict(tipo='qr',txt=[]) if c=='v05/fala-029' else WL([1.0,1.12][z%2],*NOME.get(c,[])))
L=P.lista(4.3)
q=T['v05/fala-029'];print('QR',q['ini'],q['fim']+1.7)
F0=[]
for n in range(1,len(LN)+1):
    k=f'{n:03d}';F0.append(dict(n=n,ini=T[k]['ini'],fim=T[k]['fim']) if k in T else dict(n=n,ini=F0[-1]['fim']+.05,fim=F0[-1]['fim']+.2))
json.dump(dict(frases=F0,duracao=L[-1]['fim']),open('pecas.json','w'))
pj=set(json.load(open('p.json')));us={x for e in L for x in (e.get('src'),e.get('bg')) if x}
print('sem imagem descrita:',sorted(us-pj));print('não usadas:',sorted(pj-us))
