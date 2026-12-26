import json
_p=json.load(open('/mnt/project-files/canal-walt/producao/ferramentas/pedido-inscricao/codigo/palavras.json'))['002']['p']
ENC=[dict(em=284.92,clipe='enc/sub-2.mp4',voz='enc/sub-2-som.wav',nome='inscricao',tempos={'019':dict(ini=0,fim=_p[-1][2],pal=[(w,a) for w,a,b in _p],chave='019',src=[0,_p[-1][2]])})]
