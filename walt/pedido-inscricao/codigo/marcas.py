import json,subprocess
P=json.load(open('palavras.json'));Q={1:dict(under='under',word='word',finger='finger',tap='once.',free="it's"),2:dict(pic='small,',line='same',word='says',tap='Tap',done='changes'),
3:dict(one='One.',two='Two.',color='white',three='Three.',tap='Touch',all="That's"),4:dict(remote='pick',down='down',up2='up',sub="You'll",move='Move',tap='middle.',done='Now'),
5:dict(means='means',pay='pay.',nothing='nothing,',penny='penny.',button='Tap',tap='right',done='turns',back='take')}
Q[5]['not']="doesn't."
Q[6]=dict(before='This',after='And',word2='Subscribed.',now='Now',still='If',give='give')
O={}
for v,m in Q.items():
    p=P[f'{v:03d}']['p'];r={}
    for k,w in m.items():
        c=[x for x in p if x[0]==w]
        if v==4 and k=='up2':c=[x for x in p if x[0]=='up'][1:]        # "pick up the remote. ... shows up, ... press the up arrow"
        r[k]=c[-1][1] if (v,k) in ((4,'up2'),(3,'one')) else c[0][1]
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'voz/{v:03d}.wav']));r['dur']=round(d+.35,2);O[v]=r
# o toque cai logo depois da palavra
O[1]['tap']+=.35;O[2]['tap']=[x for x in P['002']['p'] if x[0]=='time.'][0][2]-.1;O[3]['tap']=[x for x in P['003']['p'] if x[0]=='it.'][-1][1]+.1
O[4]['tap']+=.3;O[4]['up']=O[4]['up2']+.15;O[5]['tap']=[x for x in P['005']['p'] if x[0]=='video.'][0][1]+.2
O[6]['tap']=[x for x in P['006']['p'] if x[0]=='tap.'][0][1]+.25;O[6]['dur']+=.9
json.dump(O,open('marcas.json','w'),indent=1);print(json.dumps(O))
