"""Refaz o mostrador de img/relogio_parede.png marcando 4:45 (a IA não acerta ponteiros)."""
import math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
im=Image.open('img/relogio_parede.png').convert('RGB');S=4
cx,cy,a,b=1718-1440,414-290,58,74      # na folha de contato, 476x272
k=1344/476;cx,cy,a,b=[v*k for v in(cx,cy,a,b)];rot=-8
D=1000;m=Image.new('RGBA',(D,D));d=ImageDraw.Draw(m);d.ellipse((4,4,D-4,D-4),fill=(238,238,234,255))
f=ImageFont.truetype('/root/.fonts/Inter-Bold.ttf',110) if __import__('os').path.exists('/root/.fonts/Inter-Bold.ttf') else ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',100)
for i in range(60):
    t=math.radians(i*6);r=478;q=440 if i%5==0 else 462;d.line([(500+q*math.sin(t),500-q*math.cos(t)),(500+r*math.sin(t),500-r*math.cos(t))],fill=(40,40,42,255),width=12 if i%5==0 else 5)
for h in range(1,13): t=math.radians(h*30);d.text((500+365*math.sin(t),500-365*math.cos(t)),str(h),font=f,fill=(35,35,38,255),anchor='mm')
for g,r,w in((4.75*30,235,34),(270,350,22)): t=math.radians(g);d.line([(500-50*math.sin(t),500+50*math.cos(t)),(500+r*math.sin(t),500-r*math.cos(t))],fill=(25,25,28,255),width=w)
d.ellipse((470,470,530,530),fill=(25,25,28,255))
m=m.resize((int(2*a),int(2*b)),Image.LANCZOS).rotate(rot,expand=True,resample=Image.BICUBIC).filter(ImageFilter.GaussianBlur(.7))
im.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m);im.save('img/relogio_parede.png');im.save('rel.png')
