"""Ajustes nas telas do 77: a barra de baixo do app Telefone vai para o pé da tela."""
import json,sys
ev=json.load(open('/home/user/prod/walt/motor-iphone/eventos-v77.json'));v=ev['telas']['phonefav']
assert 'left:0;right:0;bottom:60px' in v['html'];v['html']=v['html'].replace('left:0;right:0;bottom:60px','left:0;right:0;top:2290px')
json.dump(ev,open('eventos.json','w'))
