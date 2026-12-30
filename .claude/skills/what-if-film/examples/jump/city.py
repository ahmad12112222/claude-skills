"""Ruined city at night, painted walls seen through a real camera (each pixel finds its wall), plus helpers to place flat pictures in the same space.  metres, z up"""
import numpy as np,cv2,math
from PIL import Image,ImageDraw
from sky import rgb,ss,blur
PX=26
def facade(seed,base,nx=7,ny=14,lit=.007,broke=.3,vine=.25):
    r=np.random.default_rng(seed);cw,ch=int(3.1*PX),int(3.2*PX);k=2;W,H=nx*cw*k,ny*ch*k;C=lambda h,f=1:tuple(int(min(255,int(h[i:i+2],16)*f)) for i in(0,2,4));im=Image.new('RGB',(W,H),C(base));d=ImageDraw.Draw(im);ln=C('0E1230');q=k*PX
    for i in range(260):x,y=r.integers(0,W),r.integers(0,H);w,h_=r.integers(10,130),r.integers(6,46);d.rectangle([x,y,x+w,y+h_],fill=C(base,r.uniform(.90,1.09)))
    for j in range(ny):
        y=j*ch*k;d.rectangle([0,y,W,y+int(.16*q)],fill=C(base,1.22));d.line([0,y,W,y],fill=ln,width=3);d.line([0,y+int(.16*q),W,y+int(.16*q)],fill=ln,width=2)
        for i in range(nx):
            x=i*cw*k;x0,x1,y0,y1=x+int(.62*q),x+int(2.45*q),y+int(.72*q),y+int(2.55*q);d.rectangle([x0-7,y0-7,x1+7,y1+7],fill=C(base,1.38),outline=ln,width=3);g=r.random();on=r.random()<lit
            d.rectangle([x0,y0,x1,y1],fill=C('F2C878') if on else C(('10163C','182250','0B0F2C')[int(r.integers(0,3))]),outline=ln,width=3)
            if not on:
                if g<.5:d.polygon([(x0+3,y1-3),(x0+3,y0+(y1-y0)*.55),(x0+(x1-x0)*.6,y0+3),(x1-4,y0+3)],fill=C('24326E'))
                if g<broke:c=C('05081C');cx,cy=(x0+x1)/2,(y0+y1)/2;d.polygon([(cx+(x1-x0)*.46*math.cos(a)*r.uniform(.45,1),cy+(y1-y0)*.46*math.sin(a)*r.uniform(.45,1)) for a in np.linspace(0,6.28,11)[:-1]],fill=c)
                elif g>.86:d.polygon([(x0,y0),(x0+(x1-x0)*.5,y0),(x0+(x1-x0)*.34,y1),(x0,y1)],fill=C(('4E3E6E','6A4A66','55608E')[int(r.integers(0,3))]))
            d.line([(x0+x1)//2,y0,(x0+x1)//2,y1],fill=ln,width=4);d.line([x0,y0+int((y1-y0)*.38),x1,y0+int((y1-y0)*.38)],fill=ln,width=4);d.rectangle([x0-10,y1+4,x1+10,y1+15],fill=C(base,1.6),outline=ln,width=2)
            if r.random()<.20:a,b=x1-34,y1+18;d.rectangle([a-26,b,a+34,b+40],fill=C('7C88B4'),outline=ln,width=3);d.ellipse([a-18,b+6,a+10,b+34],outline=ln,width=3)
            if r.random()<.07:d.rectangle([x0-16,y1+2,x1+16,y1+44],outline=C('8490C0'),width=4);[d.line([a,y1+4,a,y1+42],fill=C('8490C0'),width=2) for a in range(x0-16,x1+16,14)]
    for i in range(9):   # cracks
        x,y=r.integers(0,W),r.integers(0,H);p=[(x,y)]
        for _ in range(9):x+=r.integers(-34,35);y+=r.integers(12,54);p.append((x,y))
        d.line(p,fill=ln,width=4,joint='curve')
    for i in range(int(nx*vine*3)):
        x,y=r.integers(0,W),r.integers(0,H)
        for _ in range(130):a,b=x+r.normal()*26,y+r.integers(0,300);s=r.integers(4,12);d.ellipse([a-s,b-s,a+s,b+s],fill=C(('1C3A4A','234A52','162C40')[int(r.integers(0,3))]))
    im=im.resize((W//k,H//k),Image.LANCZOS);a=np.asarray(im).astype(np.float32)/255;M=[a]
    for _ in range(4):M.append(cv2.resize(M[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return M
def street():
    r=np.random.default_rng(3);k=1;W,H=1040,2080;im=Image.new('RGB',(W,H),(30,36,78));d=ImageDraw.Draw(im)   # 40 m wide, 80 m long
    for i in range(1500):x,y,w,h=r.integers(0,W),r.integers(0,H),r.integers(4,80),r.integers(2,30);f=r.uniform(.86,1.12);d.ellipse([x,y,x+w,y+h],fill=tuple(int(c*f) for c in(30,36,78)))
    for x in(0,W-210):d.rectangle([x,0,x+210,H],fill=(48,56,106));[d.line([x,y,x+210,y],fill=(24,28,64),width=2) for y in range(0,H,40)]
    for x in(210,W-214):d.rectangle([x,0,x+5,H],fill=(96,110,176))
    for y in range(0,H,150):d.rectangle([W//2-5,y,W//2+5,y+80],fill=(150,160,210))
    for i in range(26):
        x,y=r.integers(200,W-200),r.integers(0,H);p=[(x,y)]
        for _ in range(8):x+=r.integers(-40,41);y+=r.integers(-46,47);p.append((x,y))
        d.line(p,fill=(12,14,38),width=int(r.integers(2,5)))
    M=[np.asarray(im).astype(np.float32)/255]
    for _ in range(4):M.append(cv2.resize(M[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return M
class Cam:
    def __init__(s,p,yaw,pitch,roll=0,fov=70,W=1920,H=1080):   # yaw 0 looks along +y, pitch 90 looks straight up
        s.p=np.array(p,float);s.W,s.H=W,H;s.f=W/2/math.tan(math.radians(fov/2));a,b,c=[math.radians(v) for v in(yaw,pitch,roll)];F=np.array([math.sin(a)*math.cos(b),math.cos(a)*math.cos(b),math.sin(b)]);Rt=np.array([math.cos(a),-math.sin(a),0]);U=np.cross(Rt,F);s.R=Rt*math.cos(c)+U*math.sin(c);s.U=-Rt*math.sin(c)+U*math.cos(c);s.F=F
    def pr(s,q,inf=False):
        d=np.array(q,float)-(0 if inf else s.p);z=d@s.F;return (s.W/2+s.f*(d@s.R)/max(z,1e-6),s.H/2-s.f*(d@s.U)/max(z,1e-6),z)
    def rays(s):
        Y,X=np.mgrid[0:s.H,0:s.W].astype(np.float32);x=(X-s.W/2)/s.f;y=-(Y-s.H/2)/s.f;return [(s.F[i]+x*s.R[i]+y*s.U[i]).astype(np.float32) for i in range(3)]
def samp(M,u,v,px):   # px: texture pixels per screen pixel
    h,w=M[0].shape[:2];lv=np.clip(np.log2(np.maximum(px,1e-3))+.2,0,4);o=None;L=np.clip(np.round(lv),0,4).astype(np.int8);o=np.zeros(u.shape+(3,),np.float32)
    for l in range(int(L.min()),int(L.max())+1):
        m=L==l
        if m.any():
            H,W=M[l].shape[:2];uu=(u[m]%1)*W-.5;vv=(v[m]%1)*H-.5;x0=np.floor(uu).astype(int);y0=np.floor(vv).astype(int);fx=(uu-x0)[:,None];fy=(vv-y0)[:,None];g=lambda a,b:M[l][b%H,a%W];o[m]=(g(x0,y0)*(1-fx)+g(x0+1,y0)*fx)*(1-fy)+(g(x0,y0+1)*(1-fx)+g(x0+1,y0+1)*fx)*fy
    return o
class City:
    def __init__(s,seed=1,gap=11,ny=9,opening=None,hs=(34,92),ys=(-30,200),ruin=1):
        r=np.random.default_rng(seed);s.T=[facade(i,b) for i,b in enumerate(('3A4484','4A3F70','35507E','55486E','2E3A78'))];s.G=street();s.B=[]
        for sd in(-1,1):
            y=ys[0]
            while y<ys[1]:
                d=r.uniform(14,24);w=r.uniform(14,22);g=gap+r.uniform(0,2.5)
                if not(opening and opening[0]<y+d/2<opening[1]):x0,x1=(sd*g,sd*(g+w)) if sd>0 else (sd*(g+w),sd*g);s.B.append((x0,x1,y,y+d,r.uniform(*hs),int(r.integers(0,5)),r.uniform(0,99)))
                y+=d+r.uniform(.5,3.5)
        s.r=r
    def add(s,*b):s.B.append(b)
    def draw(s,cam,o,sun=(0,.9,.35),fog='2B50A8',fd=260,ground=True,amb=.62,wet=None,dark=1.):
        D=cam.rays();p=cam.p;Z=np.full(D[0].shape,1e9,np.float32);sun=np.array(sun)/np.linalg.norm(sun);tx=1/cam.f
        def put(m,t,c,n,k=1.):
            l=amb+.62*max(0,float(np.dot(n,sun)));f=1-np.exp(-t[m]/fd);c=c*l*k*dark;o[m]=c*(1-f[:,None])+rgb(fog)*f[:,None]*dark**.5;Z[m]=t[m]
        if ground and p[2]>0:
            t=np.where(D[2]<-1e-4,-p[2]/np.minimum(D[2],-1e-4),1e9);m=(t<600)&(t<Z)
            if m.any():x=p[0]+t[m]*D[0][m];y=p[1]+t[m]*D[1][m];g=np.minimum(8,t[m]*tx/np.maximum(.05,-D[2][m]))*26;c=samp(s.G,(x+20)/40,y/80,g*.5);put(m,t,c,(0,0,1))
        for x0,x1,y0,y1,h,k,sd in s.B:
            for ax,val,n in((0,x0,(-1,0,0)),(0,x1,(1,0,0)),(1,y0,(0,-1,0)),(1,y1,(0,1,0)),(2,h,(0,0,1))):
                if n[ax]*(p[ax]-val)<=0:continue
                dv=D[ax];t=(val-p[ax])/np.where(np.abs(dv)<1e-6,1e-6,dv);m=(t>.05)&(t<Z)&(t<1500)
                if not m.any():continue
                q=[p[i]+t[m]*D[i][m] for i in range(3)]
                if ax==2:ok=(q[0]>x0)&(q[0]<x1)&(q[1]>y0)&(q[1]<y1)
                else:
                    u=q[1-ax];a,b=((y0,y1),(x0,x1))[ax];top=h+2.6*np.floor(2.2*np.sin(np.floor(u/2.3)*2.1+sd))*.8+.7*np.sin(u*2.7+sd);ok=(u>a)&(u<b)&(q[2]>0)&(q[2]<top)
                if not ok.any():continue
                idx=np.flatnonzero(m)[ok];m2=np.zeros(m.size,bool);m2[idx]=True;m2=m2.reshape(m.shape)
                if ax==2:c=np.zeros((ok.sum(),3),np.float32)+rgb('5A68A4');put(m2,t,c,n);continue
                uu=u[ok];zz=q[2][ok];co=np.abs(D[ax][m2]);px=np.minimum(20,t[m2]*tx/np.maximum(.04,co)**.6)*PX;c=samp(s.T[k],uu/(7*3.1)+sd,-zz/(14*3.2)+sd*1.7,px);e=np.minimum(np.minimum(uu-a,b-uu),top[ok]-zz);w=np.maximum(.10,t[m2]*tx*1.6);c=np.where((e<w)[:,None],rgb('9DB4F0')*.9 if n[1]<0 or ax==0 else rgb('0E1230'),c);put(m2,t,c,n,(.80+.20*np.clip(zz/60,0,1))[:,None])
        s.Z=Z;return o
