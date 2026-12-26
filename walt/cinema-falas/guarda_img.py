# guarda na pasta do projeto as imagens usadas (jpg leve), para dar para remontar
import json,sys,cv2,os
v=sys.argv[1];o=f'/mnt/project-files/canal-walt/producao/video{v}/remontar/img';os.makedirs(o,exist_ok=True)
S=json.load(open(f'/home/user/am{v}/shots.json'));n=b=0
for k in sorted({s['src'] for s in S if s['tipo']=='img'}|{s['bg'] for s in S if s.get('bg')}):
    i=cv2.imread(f'/home/user/am64/img/{k}.png'); 
    if i is None: print('sem',k); continue
    f=f'{o}/{k}.jpg'
    if not os.path.exists(f): cv2.imwrite(f,i,[1,93])
    n+=1;b+=os.path.getsize(f)
print(v,n,'imagens',b//10**6,'MB')
