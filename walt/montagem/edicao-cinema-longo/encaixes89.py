I=lambda s,m,*t,z0=1.0:dict(tipo='img',src=s,mov=m,z0=z0,txt=list(t))
tx=lambda h,at:dict(html=h,at=at,pos='be',tam=1.0)
import os
import json
_p=json.load(open('/mnt/project-files/canal-walt/producao/ferramentas/pedido-inscricao/codigo/palavras.json'))['004']['p']
ENC=[
 dict(em=295.44,clipe='enc/sub-4.mp4',voz='enc/sub-4-som.wav',nome='inscricao',tempos={'021x':dict(ini=0,fim=13.1,pal=[(w,a) for w,a,b in _p],chave='021x',src=[0,13.1])}),
 dict(em=56.08,falas=[('006x','')],cenas=[(None,I('gancho_vazio','dir',tx('At the <b>very end</b>','very'),z0=1.12))]),
 dict(em=1814.12,falas=[('130x',''),('130y','')],cenas=[(None,I('caderno','in',tx('<b>45 methods</b><br>with boxes to tick','forty'))),('And',I('fim','in',tx('Tomorrow <b>morning</b>','tomorrow')))]),
]
