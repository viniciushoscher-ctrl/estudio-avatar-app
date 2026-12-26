"""enc_sub.py NN FALA CLIPE: escreve encaixes.py para o pedido de inscrição entrar no lugar da fala FALA (kit sub-CLIPE)"""
import sys,json,os,shutil,subprocess
v,n,c=sys.argv[1],int(sys.argv[2]),sys.argv[3];D=f'/home/user/v{v}';K='/mnt/project-files/canal-walt/producao/ferramentas/pedido-inscricao'
s=[e for e in json.load(open(D+'/shots.json')) if e['nome']==f'{n+1:03d}'];em=min(e['ini'] for e in s)
open(D+'/encaixes.py','w').write(f"""import json
_p=json.load(open('{K}/codigo/palavras.json'))['{int(c):03d}']['p']
ENC=[dict(em={em},clipe='enc/sub-{c}.mp4',voz='enc/sub-{c}-som.wav',nome='inscricao',tempos={{'{n:03d}':dict(ini=0,fim=_p[-1][2],pal=[(w,a) for w,a,b in _p],chave='{n:03d}',src=[0,_p[-1][2]])}})]
""");print('entra em',em,os.listdir(D+'/enc') if os.path.exists(D+'/enc') else 'SEM enc/')
