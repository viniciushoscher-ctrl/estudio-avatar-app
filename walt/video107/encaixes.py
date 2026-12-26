import json
_p=json.load(open('/mnt/project-files/canal-walt/producao/ferramentas/pedido-inscricao/codigo/palavras.json'))['003']['p']
ENC=[dict(em=286.64,clipe='enc/sub-3.mp4',voz='enc/sub-3-som.wav',nome='inscricao',tempos={'020':dict(ini=0,fim=_p[-1][2],pal=[(w,a) for w,a,b in _p],chave='020',src=[0,_p[-1][2]])})]
