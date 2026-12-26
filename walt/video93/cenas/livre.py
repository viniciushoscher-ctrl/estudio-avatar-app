"""depois do pos93.py: letreiro nunca por cima de texto da tela da TV.
sai onde a tela já diz o mesmo; vai para o alto nas telas do player; nas outras desce, sobe ou ganha faixa própria"""
import json
S=json.load(open('shots.json'));P=json.load(open('p.json'))
TIRA={'tv_priv_on:It’s','tv_rail_kid','tv_me:The','tv_me:That','tv_code','tv_auto_off','tv_look','tv_link','tv_unlink','tv_pause','tv_accept'}
MUDA={'tv_ad':'sobe','tv_prev_off':'painel','tv_me:Press':'faixa','tv_rail_me':'faixa','tv_rail_set':'faixa','tv_priv_on:Look':'desce','tv_reset':'desce','tv_timer':'desce','tv_pic':'desce','tv_subs':'recuo'}
TOPO='tv_row tv_gear tv_menu tv_boost tv_stable tv_cc tv_capsmall tv_capstyle tv_speed tv_wheel tv_quality tv_desc tv_ask tv_fakedoc tv_report'.split()
for i,s in enumerate(S):
    x=s.get('src') or ''
    if s['tipo']!='img' or x[:3]!='tv_' or x in P or not s.get('txt'): continue
    h=s['txt'][0]['html'].replace('<b>','')
    acha=lambda d:next((k for k in d if k.split(':')[0]==x and h.startswith((k+':').split(':')[1])),None)
    if acha(TIRA): s['txt']=[];print(i,x,'sem letreiro')
    elif x in TOPO or acha(MUDA):
        p='topo' if x in TOPO else MUDA[acha(MUDA)]
        for t in s['txt']:
            t['pos']=p
            if h.startswith('One goes'): t['tam']=.9   # não encosta no painel
        print(i,x,p)
json.dump(S,open('shots.json','w'))
