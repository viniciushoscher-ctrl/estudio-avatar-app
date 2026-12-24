import json
W=json.load(open('/home/user/c98/palavras.json'))
S=[(.0,2.52,"Some folks think Subscribe means you have to pay."),(2.94,5.44,"It doesn't. On this channel it costs nothing,"),(5.98,9.02,"not one penny. Tap the Subscribe button, right"),(9.02,11.94,"under the video. The word turns into Subscribed."),(11.94,14.28,"And you can take it back any time you like.")]
p=[]
for a,b,t in S:
    w=t.split();n=[len(x)+1.5 for x in w];c=a
    for x,k in zip(w,n): d=(b-a)*k/sum(n);p.append([x,round(c,2),round(c+d*.9,2)]);c+=d
W['sub-5']=dict(t=' '.join(x[2] for x in S),p=p);import os,shutil
if os.path.exists('/home/user/c98/x/palavras.json'):
    for k,v in json.load(open('/home/user/c98/x/palavras.json')).items(): W['x'+k[1:]]=v;shutil.copy(f'/home/user/c98/x/voz/{k}.wav',f'/home/user/c98/voz/x{k[1:]}.wav')
json.dump(W,open('/home/user/c98/palavras.json','w'))
