"""Tall covers for the six clips, one look for all of them.   covers.py"""
import sys;src=open('thumb2.py').read().split("\ndef a():")[0];exec(src);W2,H2=1080,1920
LF=skia.Typeface.MakeFromFile('../fonts/LilitaOne-Regular.ttf');teal=Pup(**dict(INKH,age='kid',topc='8A5AD8',cord='F6C445',legc='2A2A5E'));yel=Pup(**dict(INKH,age='kid',topc='2F9AC8',cord='FFFFFF',legc='2A2A5E'))
def bg(f,cx,z,tint,a=.45,bl=9,dark=.0):
    m=cv2.imread('../bld/'+f).astype(np.float32);m=cv2.resize(m,(1920,1080),interpolation=cv2.INTER_AREA);s=1920/1080*z;M=np.float32([[s,0,540-cx*19.2*s],[0,s,960-540*s]]);m=cv2.warpAffine(m,M,(W2,H2),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);m=cv2.GaussianBlur(m,(0,0),bl);g=m.mean(2,keepdims=True);yy=np.linspace(0,1,H2,dtype=np.float32)[:,None,None];k=bgr(tint)/255;m=m*(1-a)+g*k*1.35*a;return m*(1-dark)*(1-.42*np.clip((yy-.52)/.48,0,1))
def rayz(im,x,y,col,a):
    yy,xx=np.mgrid[0:H2,0:W2].astype(np.float32);th=np.arctan2(yy-y,xx-x);d=np.hypot(xx-x,yy-y);r=np.clip(np.sin(th*16)*3,0,1)*np.clip(1-d/1700,0,1)*a;l=np.exp(-(d/620)**2)*a*1.3;r=np.clip(cv2.GaussianBlur(r,(0,0),3)+l,0,.9)[...,None];return im*(1-r)+bgr(col)*r
def title(im,A,B,n,y=1372,c2=('FFF27A','FF9A1E')):
    def fit(s,z,mx):f=skia.Font(LF,z);w=f.measureText(s);return z*min(1,mx/w)
    def f(c):
        for s,z,yy,cols in((A,fit(A,150,900),y,('FFFFFF','E4DCFF')),(B,fit(B,215,930),0,c2)):
            yy=yy or y+z*.98;F=skia.Font(LF,z);F.setSkewX(-.06);w=F.measureText(s);x=540-w/2-4
            for w_,k in((z*.34,'FFFFFF'),(z*.24,'140836')):q=Pt(k,1,w_);q.setStrokeJoin(skia.Paint.kRound_Join);c.drawString(s,x,yy,F,q);c.drawString(s,x,yy+z*.05,F,q)
            q=Pt('FFFFFF');q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,yy-z*.72),skia.Point(0,yy)],[C(cols[0]),C(cols[1])]));c.drawString(s,x,yy,F,q)
        # the part, on a sticker
        c.save();c.translate(858,330);c.rotate(9);rr(c,-150,-62,300,124,62,'E2263C',0,0);p=Pt('FFFFFF',1,11);c.drawRoundRect(skia.Rect.MakeXYWH(-150,-62,300,124),62,62,p);F=skia.Font(LF,82);s=f'PART {n}';c.drawString(s,-F.measureText(s)/2,29,F,Pt('FFFFFF'));c.restore()
    return over(im,lay(f),sh=(6,16))
def save(im,n):g=im.mean(2,keepdims=True);im=np.clip(g+(im-g)*1.15,0,255);cv2.imwrite(f'/home/user/videos/covers/cover_{n}.jpg',im.astype(np.uint8),[1,94]);return im.astype(np.uint8)
def eyes(c,x,y,k=1.):
    for s in(-1,1):e=skia.Path();e.moveTo(x+s*40*k,y+10*k);e.quadTo(x+s*105*k,y-62*k,x+s*182*k,y-44*k);e.quadTo(x+s*178*k,y+46*k,x+s*104*k,y+50*k);e.quadTo(x+s*54*k,y+46*k,x+s*40*k,y+10*k);e.close();c.drawPath(e,Pt('FFFFFF',.9,0,20));c.drawPath(e,Pt('FFFFFF'));c.save();c.clipPath(e,doAntiAlias=True);c.drawCircle(x+s*108*k,y,46*k,Pt('1F9A5A'));c.drawCircle(x+s*108*k,y+2,27*k,Pt(LN));c.drawCircle(x+s*108*k-14*k,y-16*k,12*k,Pt('FFFFFF'));c.restore();c.drawPath(e,Pt(LN,1,15*k))
def k1():
    im=rayz(bg('r3/T0.png',52,1.,'6A3AC8',.55),540,640,'FFC23A',.55)
    def f(c):dad.draw(c,540,2060,1560,lid=.02,mouth='flat',shadow=0,**_LAMP);q=[*dad.P(dad.h(0,.15))];_shade(c,q[0],q[1]-66,1700);eyes(c,q[0],q[1]+10,1.1)
    im=over(im,lay(f),'FFD25A',46,.75,'FFF6C8',(-8,-6));return title(im,'MY DAD IS','THE LAMP',1)
def k2():
    im=rayz(bg('r4/D.png',56,1.,'2E8A3A',.20),540,780,'FFF0A0',.30)
    def f(c):duke.sit(c,540,1560,905,t=.3,hat=1,lid=.52,ang=24,mouth=.0,tilt=-4)
    im=over(im,lay(f),'FFE48A',34,.5,'FFFFFF',(-8,-7));return title(im,'PUT A HAT ON','THE ANGRY DOG',2)
def k3():
    im=rayz(bg('r6/B.png',60,1.,'2F8AD0',.20),760,960,'FFF4C0',.30)
    def f(c):yel.draw(c,420,1990,1330,turn=.35,lid=.62,ang=14,mouth='smirk',look=(.7,.2),brow=.1,rh=(.33,.88),rk='open',ra=60,re=-1,rtop=1,lh=(-.28,.60),lk='fist',le=1,shadow=0,tilt=-5)
    im=over(im,lay(f),None,rim='FFF0B0',rd=(-9,-7))
    def g(c):
        r=np.random.default_rng(3);x,y=735,1010
        for i in range(24):a=r.uniform(-1.9,1.35);r0=r.uniform(250,360);L=r.uniform(120,420);c.drawLine(x+math.cos(a)*r0,y+math.sin(a)*r0,x+math.cos(a)*(r0+L),y+math.sin(a)*(r0+L),Pt('FFFFFF',.85,r.uniform(5,13)))
        sock(c,x,y,4.1,24)
    im=over(im,lay(g),'FF5A8A',30,.35);return title(im,'MY DAD MADE ME','THROW SOCKS',3)
def k4():
    im=rayz(bg('r9/S.png' if os.path.exists('../bld/r9/S.png') else 'r9/O.png',50,1.,'F0A83A',.25),540,760,'FFF4B0',.40)
    def f(c):teal.draw(c,540,2010,1480,turn=.1,lid=.48,ang=8,mouth='flat',look=(.1,.1),brow=.1,browr=1.2,rh=(.29,1.00),rk='open',ra=88,re=-1,rtop=1,lh=(-.16,.40),shadow=0,tilt=3)
    im=over(im,lay(f),'FFE06A',30,.45,'FFFFFF',(-8,-7))
    def g(c):c.save();c.translate(352,1080);c.rotate(-13);F=skia.Font(LF,112);w=F.measureText('ABSENT');r_=skia.Rect.MakeXYWH(-w/2-34,-96,w+68,136);c.drawRoundRect(r_,20,20,Pt('FFFFFF',.93));c.drawRoundRect(r_,20,20,Pt('E2263C',1,13));c.drawString('ABSENT',-w/2,16,F,Pt('E2263C'));c.restore()
    im=over(im,lay(g),sh=(6,10));return title(im,'NOBODY CAN','SEE ME',4)
def k5():
    im=rayz(bg('ra/R.png',50,1.,'C02A3A',.35),540,700,'FF8A3A',.50)
    def f(c):nin.draw(c,540,2030,1500,turn=-.1,lid=.85,look=(0,0),rh=(.02,.735),rk='point',ra=92,re=1,rtop=1,lh=(-.20,.42),tilt=-4,sway=.5,shadow=0)
    im=over(im,lay(f),'FFB04A',40,.65,'FFE08A',(-9,-7));return title(im,'DAD, ARE YOU','A NINJA?',5)
def k6():
    im=bg('rt/G.png',50,1.,'6A5AD0',.55,8);im=rayz(im,560,640,'D8C8FF',.40)
    def f(c):snowman(c,690,1640,700,0,awake=1,look=(-.85,.1),brow=.9,br=0)
    im=over(im,lay(f),'E8E0FF',34,.5,'FFFFFF',(-8,-7))
    def g(c):ink.draw(c,330,1860,1060,turn=.3,lid=1.,eye=1.06,mouth='dot',look=(.5,-.1),brow=1.1,rh=(.035,.70),rk='point',ra=92,re=1,rtop=1,shadow=0,tilt=-4);scarf(c,ink,'F6C445',0)
    im=over(im,lay(g),None,rim='FFE08A',rd=(-9,-7));return title(im,"DON'T MAKE",'A SOUND',6)
import os;O=[save(f(),i+1) for i,f in enumerate((k1,k2,k3,k4,k5,k6))];R=[cv2.resize(o,(405,720),interpolation=cv2.INTER_AREA) for o in O];cv2.imwrite('z.jpg',np.hstack(R),[1,92])
G=[cv2.resize(o[240:1680],(270,360),interpolation=cv2.INTER_AREA) for o in O];cv2.imwrite('zg.jpg',np.vstack([np.hstack(G[:3]),np.hstack(G[3:])]),[1,92])
