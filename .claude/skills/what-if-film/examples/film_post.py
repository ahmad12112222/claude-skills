"""Puts the drawings together: smooth camera between drawings, impact frame, shakes, live-stream frame, words, fades. args: SRC DST [first last]  (24 pictures a second)"""
import sys,os,json,math,random,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import filmshots as FS
SRC,DST=sys.argv[1:3];S=FS.SHOTS;T=FS.T;W,H=1280,720;TOT=sum(v['n'] for v in S.values())*2;os.makedirs(DST,exist_ok=True)
BF='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';fnt=lambda n:ImageFont.truetype(BF,n)
def aff(b0,b1):
    A=[];B=[]
    for p,q in zip(b0,b1):A+=[[p[0],p[1],1,0],[p[1],-p[0],0,1]];B+=[q[0],q[1]]
    return np.linalg.lstsq(np.array(A),np.array(B),rcond=None)[0]
def load(n,i):return Image.open(f'{SRC}/{n}_{i:03d}.png').convert('RGB')
def grid(n,i):return json.load(open(f'{SRC}/{n}_{i:03d}.json'))
def warp(im,m):   # move the picture; uncovered edges keep the old pixels instead of black
    k=Image.new('L',(W,H),255).transform((W,H),Image.AFFINE,m,Image.BICUBIC).point(lambda v:255 if v>254 else 0).filter(ImageFilter.MinFilter(3));return Image.composite(im.transform((W,H),Image.AFFINE,m,Image.BICUBIC),im,k)
def shake(im,t,amp,seed=0):
    if amp<.3:return im
    r=random.Random(int(t*24)*7+seed);dx,dy=r.uniform(-1,1)*amp,r.uniform(-1,1)*amp;z=1+2.5*amp/H;return im.transform((W,H),Image.AFFINE,(1/z,0,W/2-W/2/z+dx,0,1/z,H/2-H/2/z+dy),Image.BICUBIC)
def mix(im,c,a):return Image.blend(im,Image.new('RGB',(W,H),c),max(0,min(1,a)))
def grey(im,a):return Image.blend(im,im.convert('L').convert('RGB'),max(0,min(1,a)))
def impact(im):   # one drawn black and white picture
    g=np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32);o=np.where((g>118)[...,None],np.array([18,16,34]),np.array([246,238,214])).astype('u1');return Image.fromarray(o)
def ticks(im,x,y,q,n=14,c='#FFF6DC',r0=.05,l=.07):
    o=im.copy();d=ImageDraw.Draw(o)
    for i in range(n):
        a=i/n*math.tau+.2*math.sin(i*5);a0=W*(r0+.09*q);a1=a0+W*(l+.03*math.sin(i*7))*(1-q);w=9*(1-q)+1;nx,ny=-math.sin(a)*w/2,math.cos(a)*w/2;p,z=(x+math.cos(a)*a0,y+math.sin(a)*a0),(x+math.cos(a)*a1,y+math.sin(a)*a1);d.polygon([(p[0]+nx,p[1]+ny),(p[0]-nx,p[1]-ny),z],fill=c,outline='#1A1428')
    return o
def text(im,s,x,y,size,fill='#FFFFFF',st=7,al=1,anchor='mm'):
    if al<=0:return im
    l=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(l).text((x,y),s,font=fnt(size),fill=fill,anchor=anchor,stroke_width=st,stroke_fill='#17122A');l.putalpha(l.getchannel('A').point(lambda v:int(v*al)));o=im.convert('RGBA');o.alpha_composite(l);return o.convert('RGB')
def live(im,t,D):
    o=im.convert('RGBA');l=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(l);k=min(1,t/.25);m=26
    for x,y,sx,sy in((m,m,1,1),(W-m,m,-1,1),(m,H-m,1,-1),(W-m,H-m,-1,-1)):d.line([(x+sx*70,y),(x,y),(x,y+sy*70)],fill=(255,255,255,int(230*k)),width=6,joint='curve')
    a=int(255*k);d.rounded_rectangle([54,50,176,100],12,fill=(232,44,60,a));d.ellipse([68,68,82,82],fill=(255,255,255,a if int(t*3)%2==0 else 90));d.text((90,75),'LIVE',font=fnt(27),fill=(255,255,255,a),anchor='lm')
    n=int(1_204_882*(21_460_317/1_204_882)**min(1,(t/(D*.9))**1.1));n+=int(37*math.sin(t*50));d.rounded_rectangle([190,50,430,100],12,fill=(20,16,34,int(190*k)));d.ellipse([206,65,236,85],outline=(255,255,255,a),width=3);d.ellipse([216,70,226,80],fill=(255,255,255,a));d.text((248,75),f'{n:,}',font=fnt(25),fill=(255,255,255,a),anchor='lm')
    r=random.Random(3)
    for i in range(26):   # hearts float up the right side
        t0=i*D/26-.4;q=(t-t0)/1.5
        if 0<q<1:
            x=W-90+22*math.sin(q*7+i)+r.uniform(-26,26);y=H-60-430*q;s=r.uniform(12,21)*min(1,q*6);c=((255,76,106),(255,190,70),(120,214,255))[i%3]+(int(240*(1-q)**.5),);d.ellipse([x-s,y-s*.9,x+s*.08,y+s*.2],fill=c);d.ellipse([x-s*.08,y-s*.9,x+s,y+s*.2],fill=c);d.polygon([(x-s*.93,y-s*.08),(x+s*.93,y-s*.08),(x,y+s*1.05)],fill=c)
        else:r.uniform(0,1);r.uniform(0,1)
    o.alpha_composite(l);return o.convert('RGB')
def frame(k):
    i12=k//2
    for n,v in S.items():
        if v['f0']<=i12<v['f0']+v['n']:break
    i=i12-v['f0'];t=i/12+(k%2)/24;D=v['dur'];rt=lambda x:T(x)-v['f0']/12;im=load(n,i);cx=None
    if k%2 and i+1<v['n']:
        a,b,c,d=aff(grid(n,i+1),grid(n,i));q=.5;im=warp(im,(1+(a-1)*q,b*q,c*q,-b*q,1+(a-1)*q,d*q)) if max(abs(c),abs(d))<200 else im
    dec=lambda t0,a,r=6:a*math.exp(-(t-t0)*r) if t>=t0 else 0
    if n=='g1':
        tc=D-.42;j=round((t-tc)*24)
        if 0<=j<2:im=impact(im) if j==0 else mix(im,(255,250,236),.55)
        elif 2<=j<8:im=ticks(im,W*.735,H*.46,(j-2)/6,12,r0=.045,l=.05)
        im=shake(im,t,dec(tc,16))
    if n=='g3':im=shake(im,t,dec(1.6,5))
    if n=='g4':
        j=round((t-.42)*24)
        if 0<=j<6:im=ticks(im,W*.690,H*.46,j/6,10,r0=.035,l=.04)
        im=shake(im,t,dec(.42,5))
    if n=='l1':im=shake(im,t,dec(1.2,3,3)+dec(2.95,13,4))
    if n=='u1':im=mix(im,(232,250,255),.8-t*3)
    if n=='f1':im=live(im,t,D)
    if n=='k2':im=shake(im,t,3.2)
    if n=='k3':im=shake(im,t,1.5)
    if n=='z1':
        tc=rt(53.05);j=round((t-tc)*24)
        if 0<=j<2:im=impact(im) if j==0 else mix(im,(236,248,255),.7)
        elif j>=0:im=mix(im,(200,230,255),(.30 if (j//2)%4 in(0,3) else 0)*max(0,1-j/16))
        im=shake(im,t,dec(tc,14,4))
    if n=='n1':
        for w,a,b,c in(('HEAT',63.75,64.55,'#FFC06A'),('COLD',65.05,65.85,'#A6E4FF'),('FEAR',66.35,67.1,'#D9C2FF')):
            a,b=rt(a),rt(b)
            if t>=a and t<b+.35:
                u=t-a;z=1+.5*math.exp(-u*18);g=max(0,min(1,(t-b+.12)/.3));y=H*.52+90*g*g;im=text(im,w,W*.815,y,int(84*z),c,8,1-g)
                if t>b-.30:
                    q=min(1,(t-b+.30)/.12);o=im.copy();dd=ImageDraw.Draw(o);x0,x1=W*.815-135,W*.815+135;[dd.line([(x0,y+10),(x0+(x1-x0)*q,y-8)],fill=cc,width=ww) for cc,ww in(('#17122A',20),('#F4F0FF',10))];im=Image.blend(im,o,1-g)
        im=grey(im,.5*max(0,min(1,(t-rt(66.95))*3)))
    if n=='r2':im=grey(im,.30)
    if n=='w3':im=shake(im,t,dec(1.35,3.5,2.5))
    if n=='w4':im=shake(im,t,dec(.28,14,4))
    if n=='w5':im=shake(im,t,dec(.45,3,4))
    if n=='u3':im=mix(im,(232,250,255),.8-t*4)
    if n=='b1' and .9<t<2.2:im=shake(im,t,2.2*max(0,math.sin((t-.9)*13)))
    if n=='b4':im=grey(im,.88*max(0,min(1,(t-.45)/1.2)))
    if n=='b5':
        im=grey(im,.88 if t<.28 else 0);j=round((t-.28)*24)
        if 0<=j<8:im=mix(im,(255,246,226),.75*(1-j/8)**1.5)
        im=shake(im,t,dec(.28,10,4))
    tt=k/24
    if tt<.25:im=mix(im,(0,0,0),1-tt/.25)
    e=TOT/24-tt
    if e<1.1:im=mix(im,(0,0,0),1-e/1.1+.02)
    im.save(f'{DST}/{k:05d}.jpg',quality=95,subsampling=0)
if __name__=='__main__':
    a,b=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,TOT)
    step=int(sys.argv[5]) if len(sys.argv)>5 else 1
    for k in range(a,min(b,TOT),step):frame(k)
