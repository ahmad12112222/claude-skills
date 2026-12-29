import sys,numpy as np,random
from PIL import Image,ImageFilter,ImageDraw,ImageFont
D=sys.argv[1];fr=eval(sys.argv[2])
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',s)
SH=[(1,'wide',1.2),(43,'calm',9),(85,'heel',7),(109,'eyes',11),(127,'act',2.2),(151,'plough',1.0),(184,'end',8)]
SUB=[(6,42,'HE COULD CRUSH YOU.'),(48,82,'SO WHY AREN\'T YOU MOVING?'),(186,214,'YOU HAVE LOST THIS FIGHT 3,000 TIMES.')]
import json;HE=json.load(open('heel.json'))
rng=random.Random(2);fl=[(rng.random(),rng.random(),rng.random()) for _ in range(150)]
for f in fr:
    a=[s for s in SH if f>=s[0]][-1];sh=a[1]
    b=Image.open(f'{D}/b/{f:04d}.png').convert('RGB');c=Image.open(f'{D}/c/{f:04d}.png').convert('RGBA');w,h=b.size;k=w/1280
    b=b.filter(ImageFilter.GaussianBlur(a[2]*k))
    x=np.asarray(b).astype(np.float32)/255;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);u=xx/w;v=yy/h
    # soft light shafts from the upper right, only over the background
    s=(u*1.0+v*.55);sh_=np.clip(np.sin(s*21+.6)*.5+np.sin(s*47+f*.012)*.25+.1,0,1)*np.clip(1.05-v*1.1,0,1)*np.clip(u*1.3-.1,0,1)
    x=x+(1-x)*(sh_*.17)[...,None]*np.array([1,.97,.9])
    im=Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8)).convert('RGBA')
    def flakes(im,z0,z1,br):
        l=Image.new('RGBA',(w,h),(255,255,255,0));d=ImageDraw.Draw(l);g=3.2 if f>=151 else 1
        for px,py,z in fl:
            if not z0<=z<z1:continue
            sp=.25+z;X=((px+f*.0022*sp*g)%1.1-.05)*w;Y=((py+f*.0045*sp)%1.1-.05)*h;r=(1+3.2*z**3)*k;d.ellipse([X-r*(1+g*.25),Y-r,X+r*(1+g*.25),Y+r],fill=(240,246,255,int(br*(.45+.55*z))))
        if z1>.8:l=l.filter(ImageFilter.GaussianBlur(1.6*k))
        return Image.alpha_composite(im,l)
    im=flakes(im,0,.6,190);im=Image.alpha_composite(im,c);im=flakes(im,.6,1.01,215)
    x=np.asarray(im.convert('RGB')).astype(np.float32)/255
    # bloom, cool shadows, vignette, fine grain
    hi=Image.fromarray((np.clip((x-.72)/.28,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16*k));x=1-(1-x)*(1-np.asarray(hi)/255*.16)
    x=x*(1-.36*np.clip(((u-.5)**2*1.5+(v-.5)**2*1.7)*1.75-.12,0,1))[...,None]
    x=np.clip(x,0,1)**1.12;L=x.mean(2,keepdims=True);x=x+(1-L)**3*np.array([.012,.008,.035]);x=x+np.random.default_rng(f).normal(0,.009,(h,w,1))
    im=Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8));d=ImageDraw.Draw(im)
    def tx(p,s,z,anchor='la',st=3):d.text(p,s,font=F(int(z*k)),fill=(238,244,250),stroke_width=max(1,int(st*k)),stroke_fill=(20,20,36),anchor=anchor)
    if sh=='wide':
        n=min(7,max(0,(f-3)//2));tx((60*k,54*k),'YEAR 10'[:n],44)
    if sh=='heel' and f>=95:
        q=min(1,(f-95)/4);hx,hy=HE[str(f)];cx,cy,rw,rh=hx*w,hy*h,(.5-.5*q+1)*120*k,(.5-.5*q+1)*95*k
        d.rectangle([cx-rw,cy-rh,cx+rw,cy+rh],outline=(238,244,250),width=max(1,int(4*k)));tx((cx-rw,cy-rh-46*k),'HEEL LIFTS = LEFT HOOK'[:max(0,(f-96)*3)],30)
    for p,q,s in SUB:
        if p<=f<=q:tx((w/2,h*.90),s,36,'mm',4)
    im.save(f'{D}/o/{f:04d}.png')
