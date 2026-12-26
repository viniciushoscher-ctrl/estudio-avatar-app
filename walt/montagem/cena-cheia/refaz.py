"""refaz.py nome "prompt novo" ...: troca o prompt e tira a imagem ruim (a cadeia gera de novo)"""
import sys,os,re,shutil
os.makedirs('velho',exist_ok=True)
for k,t in zip(sys.argv[1::2],sys.argv[2::2]):
    n=0
    for f in('prompts.txt','prompts2.txt','prompts3.txt'):
        if not os.path.exists(f): continue
        s=open(f).read();s,m=re.subn(rf'^{k}\|.*$',lambda _:k+'|'+t,s,flags=re.M);n+=m;open(f,'w').write(s)
    if os.path.exists(f'img/{k}.png'): shutil.move(f'img/{k}.png',f'velho/{k}.png')
    p=f'/mnt/project-files/canal-walt/producao/video{os.path.basename(os.getcwd())[1:]}/img/{k}.png'
    if os.path.exists(p): shutil.move(p,f'velho/{k}_pasta.png')
    print(k,n)
