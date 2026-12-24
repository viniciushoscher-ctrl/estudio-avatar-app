from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,sys
im=Image.open('img_ruins/termostato_orig.png').convert('RGB');Z=4;W,H=im.size
CX,CY,R=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3])
t=Image.new('L',(W*Z,H*Z),0);d=ImageDraw.Draw(t);F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',24*Z)
for i in range(31):
    v=50+i*1.333;a=math.radians(-210+i*8);r0=R-26;r1=R-(14 if i%5 else 8)
    d.line([( (CX+r*math.cos(a))*Z,(CY+r*math.sin(a))*Z) for r in(r0,r1)],fill=235,width=(2 if i%5 else 4)*Z)
    if i%5==0:
        g=Image.new('L',(60*Z,60*Z),0);ImageDraw.Draw(g).text((30*Z,30*Z),str(50+i//5*5),font=F,fill=235,anchor='mm');g=g.rotate(-math.degrees(a)-90,resample=3)
        x,y=(CX+(R+9)*math.cos(a))*Z,(CY+(R+9)*math.sin(a))*Z;t.paste(255,(int(x-30*Z),int(y-30*Z)),g)
m=t.resize((W,H),3).filter(ImageFilter.GaussianBlur(.6));im.paste((58,54,50),(0,0),m);im.save('img/termostato.png')
