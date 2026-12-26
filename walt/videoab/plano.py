# plano_ab.py 69|72 TOMADA : monta a pasta /home/user/vaNN (tempos, cenas, voz)
import sys,os,json,shutil;N,K=sys.argv[1],sys.argv[2];sys.path[:0]=['/home/user/cine']
W=f'/home/user/va{N}';os.makedirs(W+'/voz',exist_ok=True)
for d in('img','prof'):
    if not os.path.lexists(f"{W}/{d}"): os.symlink(f'/home/user/vab/{d}',f'{W}/{d}')
os.chdir(W);k=f'{int(K):03d}';p=json.load(open('/home/user/vab/palavras.json'));json.dump({'x01':p[k]},open('palavras.json','w'));shutil.copy(f'/home/user/vab/voz/{k}.wav','voz/x01.wav')
import audio2;from lib import *
T=audio2.monta([('x01','x01',0,None,.2,0)],fimextra=.3);A=Plano(T)
if N=='69':
    A.add('x01',I('ab_toca','in'),("When a number",F(dict(tela='liga',nome='+1 (555) 014-2277',sub='Unknown'),'ab_mesa','frente','Unknown number?<br><b>Let it ring</b>')),("Don't pick",I('ab_mesa','lento',z0=1.0)),('A real',I('ab_recado','in',tx('A real person<br><b>leaves a message</b>',.5))),('A machine',I('ab_maquina','dir')),("that somebody's",I('ab_casa','in',tx('“Somebody’s<br><b>home</b>”',.15))))
else:
    A.add('x01',I('ab_criado','in'),('If somebody',I('ab_viuvo','in')),("don't cancel",I('ab_conta','lento',tx('Don’t cancel<br>the line <b>yet</b>',.1))),('The bank',F(dict(tela='sms',de='Your bank',html='Your security code is 508&nbsp;214.'),'ab_criado','frente','The bank’s<br><b>codes</b> still<br>go here')),('Keep the',I('ab_carrega','in',tx('<b>Keep</b> the line',.1))),('account is',I('ab_pasta','in',tx('Until every account<br>is <b>closed</b>',.05))))
L=A.lista();D=round((T['x01']['fim']+.26)*25)/25;L[-1]['fim']=D;L[0]['ini']=0
for i,s in enumerate(L): s.setdefault('id',i)
json.dump(L,open('shots.json','w'))
for s in L: print(s['id'],s['tipo'],s.get('src') or s['tela']['tela'],s['ini'],s['fim'])
