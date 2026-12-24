import json
_p=json.load(open('/mnt/project-files/canal-walt/producao/ferramentas/pedido-inscricao/codigo/palavras.json'))['005']['p']
ENC=[dict(em=300.64,clipe='enc/sub-5.mp4',voz='enc/sub-5-som.wav',nome='inscricao',tempos={'032':dict(ini=0,fim=_p[-1][2],pal=[(w,a) for w,a,b in _p],chave='032',src=[0,_p[-1][2]])})]
