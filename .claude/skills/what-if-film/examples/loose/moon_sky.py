"""Painted night sky: puffy clouds built from balls and lit by the moon, a cratered moon with halo and ring, stars, wind streaks.  Everything is a picture with alpha, stacked in depth."""
import numpy as np,cv2,math,os
rgb=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32)
ss=lambda a,lo,hi:(lambda q:q*q*(3-2*q))(np.clip((a-lo)/(hi-lo),0,1))
PAL=dict(dark='0B1440',a='14246A',b='213C92',c='3560BE',d='6A97E2',rim='CFE4FF',ink='070C2A')
def blur(a,s):return cv2.GaussianBlur(a,(0,0),max(.01,s))
def balls(r,seeds,lv=(34,13),k=(.30,.40),flat=.85):   # every ball is covered evenly in smaller balls, twice: cauliflower
    L=[(x,y,z,q,i) for i,(x,y,z,q) in enumerate(seeds)];o=[(x,y,z-q*.10,q*.90,g) for x,y,z,q,g in L]
    for n,s in zip(lv,k):
        N=[]
        for x,y,z,q,g in L:
            a0=r.uniform(0,6.28)
            for i in range(n):
                h=1-1.18*(i+.5)/n;e=math.sqrt(max(0,1-h*h));a=a0+i*2.39996+r.uniform(-.25,.25);p=q*s*r.uniform(.62,1.25)
                if p<2.2:continue
                d=q*r.uniform(.86,1.0);N.append((x+d*e*math.cos(a),y+d*e*math.sin(a),z+d*h*flat,p,g))
        o+=[(x,y,z-q*.06,q*(.93 if n==lv[0] else 1),g) for x,y,z,q,g in N];L=N
    return o
def cloud(W,H,B,light=(.5,-.75,.45),pal=PAL,deep=0,line=1.,haze=0,soft=0,tone=0.,rimk=1.):
    """B: balls (x,y,z,r,group) in pixels, y down, z to the camera. gives float RGBA (not multiplied)"""
    Z=np.full((H,W),-1e9,np.float32);NX=np.zeros((H,W),np.float32);NY=NX.copy();NZ=NX.copy();ID=np.zeros((H,W),np.int32);R_=NX.copy();GX=NX.copy();GY=NX.copy();GZ=NX.copy();S={}
    for x,y,z,q,g in B:
        if g not in S:S[g]=(x,y,z,q)
    for i,(x,y,z,q,g) in enumerate([(x,y,z,q*(.93 if i<len(S) else 1) if 0 else q,g) for i,(x,y,z,q,g) in enumerate(B)],1):
        x0,x1,y0,y1=max(0,int(x-q)),min(W,int(x+q)+2),max(0,int(y-q)),min(H,int(y+q)+2)
        if x1<=x0 or y1<=y0:continue
        Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);dx,dy=(X-x)/q,(Y-y)/q;r2=dx*dx+dy*dy;h=np.sqrt(np.clip(1-r2,0,1));zz=z+h*q;m=(r2<1)&(zz>Z[y0:y1,x0:x1]);sl=(slice(y0,y1),slice(x0,x1))
        gx,gy,gz,gq=S[g]
        for A,v in((Z,zz),(NX,dx),(NY,dy),(NZ,h),(R_,np.sqrt(r2)),(GX,(X-gx)/gq),(GY,(Y-gy)/gq)):A[sl][m]=v[m]
        ID[sl][m]=i
    on=ID>0;l=np.array(light,np.float32);l/=np.linalg.norm(l);sm=NX*l[0]+NY*l[1]+NZ*l[2];gr=np.clip(1-GX**2-GY**2,0,1)**.5;n=np.sqrt(GX**2+GY**2+gr**2)+1e-6;big=(GX*l[0]+GY*l[1]+gr*l[2])/n
    Zf=np.where(on,Z,Z[on].min() if on.any() else 0);occ=blur(Zf,14)-Zf;occ=np.clip(occ/40,-1,1)       # crevices are darker
    w=.34*sm+.74*big-.50*np.clip(occ,0,1)+.16*np.clip(-occ,0,1)+tone;c=np.zeros((H,W,3),np.float32)+rgb(pal['dark'])
    for k,(lo,p) in enumerate(((-.06,'a'),(.22,'b'),(.50,'c'),(.82,'d'))):q=ss(w,lo-.018,lo+.018)[...,None];c=c*(1-q)+rgb(pal[p])*q
    d2=(NX*l[0]+NY*l[1])/max(1e-3,math.hypot(l[0],l[1]));lip=ss(R_,.78,.84)*ss(d2,.30,.62)*ss(big,-.10,.30)*rimk;c=c+(rgb(pal['rim'])-c)*(lip*np.clip(.28+big*.75,0,1))[...,None]
    zb=cv2.dilate(Zf.astype(np.float32),np.ones((3,3)));e=((zb-Zf)>9)&on;e=blur(e.astype(np.float32),.6*line)*.85*line;c=c+(rgb(pal['ink'])-c)*np.clip(e,0,1)[...,None]
    y=np.linspace(0,1,H,dtype=np.float32)[:,None,None]
    if deep:c=c*(1-deep*y)+rgb(pal['dark'])*deep*y
    if haze:c=c*(1-haze)+rgb('2C55B0')*haze
    a=blur(on.astype(np.float32),.8)
    if soft:a=a*np.clip(blur(on.astype(np.float32),soft)*2-1,0,1)
    return np.dstack([c,a]).astype(np.float32)
def heap(seed,W=1100,H=700,n=16,kind='pile',light=(.5,-.75,.45),**k):   # one cumulus
    r=np.random.default_rng(seed);s=[]
    for i in range(n):
        x=r.normal()*.19+.5;y=.80-abs(r.normal())*.20*(1-abs(x-.5)*1.7);q=r.uniform(.07,.145)
        if kind=='ball':a=r.uniform(0,6.28);d=r.uniform(0,.24);x=.5+d*math.cos(a)*.75;y=.5+d*math.sin(a)*1.25;q=r.uniform(.09,.15)
        if kind=='wall':x=r.uniform(.15,.85);y=r.uniform(.2,.85);q=r.uniform(.09,.16)
        s.append((x*W,y*H,r.uniform(-40,40)+(y-.5)*160,q*min(W,H*1.4)))
    s=[(min(max(x,q*1.55),W-q*1.55),min(max(y,q*1.55),H-q*1.55),z,q) for x,y,z,q in s];return cloud(W,H,balls(r,s),light,**k)
def moon(R=520,seed=5,cold=0):   # flat pale disc, drawn seas, craters with a lit lip and rays
    S=R*2+8;r=np.random.default_rng(seed);Y,X=np.mgrid[0:S,0:S].astype(np.float32);X=(X-S/2)/R;Y=(Y-S/2)/R;d=np.hypot(X,Y)
    def noise(sc,o=3):
        z=np.zeros((S,S),np.float32)
        for i in range(o):g=int(sc*2**i)+2;z+=cv2.resize(r.random((g,g)).astype(np.float32),(S,S),interpolation=cv2.INTER_CUBIC)/2**i
        return z/z.mean()
    c=np.zeros((S,S,3),np.float32)+rgb('F1F5FF');A=noise(4);B=noise(5)
    for f,t,h in((A,1.08,'D6DFFA'),(B,1.16,'C6D2F6'),(A*B,1.36,'B2C2EE')):c+=(rgb(h)-c)*ss(f,t-.012,t+.012)[...,None]
    c+=(rgb('FFFFFF')-c)*ss(-B,-.80,-.78)[...,None]
    for i in range(74):
        a=r.uniform(0,6.28);e=r.uniform(0,.93)**.6*.93;x,y=e*math.cos(a),e*math.sin(a);q=.012+.055*r.random()**4+.004;sq=math.sqrt(max(.15,1-e*e));u=(X-x)*math.cos(a)+(Y-y)*math.sin(a);v=-(X-x)*math.sin(a)+(Y-y)*math.cos(a);k=np.hypot(u/sq,v)/q
        c+=(rgb('B7C6F0')-c)*(1-ss(k,.80,.90))[...,None];sh=(1-ss(k,.80,.90))*ss((X-x)*.7+(Y-y)*.7,-.02*q*50*.02,q*.18);c+=(rgb('DDE6FD')-c)*sh[...,None];ring=ss(k,.84,.92)*(1-ss(k,1.10,1.2));c+=(rgb('8FA2DA')-c)*(ring*ss(-(X-x)-(Y-y),-.2*q,.8*q))[...,None];c+=(rgb('FFFFFF')-c)*(ring*ss((X-x)+(Y-y),-.2*q,.8*q))[...,None]
        if q>.052:
            for j in range(11):b=j/11*6.28+r.uniform(-.1,.1);L_=q*r.uniform(1.8,5);t=((X-x)*math.cos(b)+(Y-y)*math.sin(b));w=np.abs(-(X-x)*math.sin(b)+(Y-y)*math.cos(b));c+=(rgb('FFFFFF')-c)*(ss(t,q*1.2,q*1.5)*(1-ss(t,L_*.6,L_))*(1-ss(w,.003,.006))*.9)[...,None]
    c+=(rgb('AFC0EE')-c)*(ss(np.hypot(X+.10,Y+.12),.965,1.0)*.55)[...,None]
    return np.dstack([c,1-ss(d,.994,1.0)]).astype(np.float32)
class Sky:
    def __init__(s,W=1920,H=1080):
        s.W,s.H=W,H;s.Y,s.X=np.mgrid[0:H,0:W].astype(np.float32);s.M=moon();r=np.random.default_rng(9);s.st=[(r.uniform(-.5,1.5),r.uniform(-.5,1.5),r.random()**4,r.uniform(0,6)) for _ in range(420)]
    def grad(s,top='0A1550',mid='1A3488',bot='3A68C4',m=.55):
        y=(s.Y/s.H)[...,None];return np.where(y<m,rgb(top)+(rgb(mid)-rgb(top))*(y/m),rgb(mid)+(rgb(bot)-rgb(mid))*((y-m)/(1-m))).astype(np.float32)
    def stars(s,o,dx=0,dy=0,t=0,k=1):
        for x,y,b,p in s.st:
            x=((x+.5+dx/s.W)%2-.5)*s.W;y=((y+.5+dy/s.H)%2-.5)*s.H
            if 3<x<s.W-4 and 3<y<s.H-4:
                q=int(b>.35)+int(b>.8);v=(.35+.65*b)*(.8+.2*math.sin(t*5+p))*k;x,y=int(x),int(y);o[y-q:y+q+1,x-q:x+q+1]=np.maximum(o[y-q:y+q+1,x-q:x+q+1],rgb('DDEBFF')*v)
        return o
    def moonlight(s,o,x,y,R,ring=2.25,glow=1,disc=1,ringa=.62):   # light in the air first, then the moon itself
        d=np.hypot(s.X-x,s.Y-y)/R;g=np.exp(-np.clip(d-1,0,None)*2.6)*.85*glow+np.exp(-np.clip(d-1,0,None)*.62)*.42*glow;g=g*(1-ss(d,ring-.03,ring+.5)*.38);o=1-(1-o)*(1-rgb('7FB2FF')*g[...,None])
        for rr,w,a in((ring,.030,ringa),(ring*1.62,.05,ringa*.16)):q=np.exp(-((d-rr)/w)**2)*a+np.exp(-((d-rr)/(w*5))**2)*a*.22;o=1-(1-o)*(1-rgb('A9CCFF')*q[...,None])
        if disc:o=paste(o,s.M,x,y,R/520)
        return o
def paste(o,im,x,y,sc=1,rot=0,al=1,tint=None,ta=0,mul=False):   # centre at x,y
    H,W=o.shape[:2];h,w=im.shape[:2];q=max(abs(w*sc),abs(h*sc))*.75
    if x+q<0 or y+q<0 or x-q>W or y-q>H or al<=0:return o
    src=im
    while sc<.5 and min(src.shape[:2])>8:src=cv2.resize(src,(src.shape[1]//2,src.shape[0]//2),interpolation=cv2.INTER_AREA);sc*=2*(im.shape[1]/src.shape[1])/(im.shape[1]/src.shape[1])
    h2,w2=src.shape[:2];c,n=math.cos(rot)*sc,math.sin(rot)*sc;M=np.float32([[c,-n,x-c*w2/2+n*h2/2],[n,c,y-n*w2/2-c*h2/2]]);P=np.abs(np.float32([[c*w2/2,n*h2/2],[n*w2/2,c*h2/2]]));ex,ey=P[0].sum()+2,P[1].sum()+2;x0,x1,y0,y1=max(0,int(x-ex)),min(W,int(x+ex)+1),max(0,int(y-ey)),min(H,int(y+ey)+1)
    if x1<=x0 or y1<=y0:return o
    M[0,2]-=x0;M[1,2]-=y0;p=src.copy() if 0 else src;pm=np.dstack([p[...,:3]*p[...,3:],p[...,3]]) if not mul else p;r=cv2.warpAffine(pm,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);a=r[...,3:]*al;c_=r[...,:3]*al
    if ta:c_=c_*(1-ta)+rgb(tint)*ta*a
    o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-a)+c_;return o
def pm(im):return np.dstack([im[...,:3]*im[...,3:],im[...,3]]).astype(np.float32)
def radial(o,cx,cy,k,n=14):   # speed blur away from a point
    if k<=.003:return o
    H,W=o.shape[:2];a=np.zeros_like(o)
    for i in range(n):q=1+k*(i/(n-1)-.5);a+=cv2.warpAffine(o,np.float32([[q,0,cx*(1-q)],[0,q,cy*(1-q)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return a/n
def dirblur(o,dx,dy,n=13):
    L=math.hypot(dx,dy)
    if L<3:return o
    K=np.zeros((int(L)+3|1,)*2,np.float32);c=K.shape[0]//2;cv2.line(K,(int(c-dx/2),int(c-dy/2)),(int(c+dx/2),int(c+dy/2)),1,1,cv2.LINE_AA);return cv2.filter2D(o,-1,K/K.sum(),borderType=cv2.BORDER_REPLICATE)
def bloom(o,k=.5,th=.72):
    s=cv2.resize(np.maximum(o-th,0),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);g=blur(s,5)*.8+blur(s,22)*.9;return 1-(1-np.clip(o,0,1))*(1-np.clip(cv2.resize(g,(o.shape[1],o.shape[0])),0,1)*k)
_G=np.random.default_rng(1).normal(size=(1200,2100)).astype(np.float32)
def finish(o,i,vig=.30,grain=.010):
    H,W=o.shape[:2];Y,X=np.mgrid[0:H,0:W].astype(np.float32);d=np.hypot((X/W-.5)*1.1,(Y/H-.5));o=o*(1-vig*ss(d,.36,.80))[...,None];a,b=(i*37)%110,(i*71)%170;return np.clip(o+_G[a:a+H,b:b+W][...,None]*grain,0,1)
def save(o,f):cv2.imwrite(f,(np.clip(o,0,1)[...,::-1]*255+.5).astype('u1'),[cv2.IMWRITE_PNG_COMPRESSION,1])
