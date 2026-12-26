import json
I=lambda s,m,*t,z0=1.0:dict(tipo='img',src=s,mov=m,z0=z0,txt=list(t))
tx=lambda h,at:dict(html=h,at=at,pos='be',tam=1.0)
_p=json.load(open('/mnt/project-files/canal-walt/producao/ferramentas/pedido-inscricao/codigo/palavras.json'))['006']['p']
ENC=[
 dict(em=282.24,clipe='enc/sub-6.mp4',voz='enc/sub-6-som.wav',nome='inscricao',tempos={'022x':dict(ini=0,fim=14.86,pal=[(w,a) for w,a,b in _p],chave='022x',src=[0,14.86])}),
 dict(em=1892.24,falas=[('130y','')],cenas=[(None,I('tribunal','in',tx('Tomorrow <b>morning</b>','tomorrow')))]),
]
