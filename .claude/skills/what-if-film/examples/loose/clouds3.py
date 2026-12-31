"""Real clouds: each one is a block of noise with light sent through it, kept as a picture whose red is the lit side, green the
silver edge when the moon is behind it, blue the light from the sky.  Coloured, sorted and hidden behind the scenery when drawn."""
import sys,os,math,numpy as np,cv2,skia
def noise(sh,cells,g):   # smooth random lumps
    from scipy.ndimage import zoom
    c=[max(2,int(round(cells*s/sh[0])))+3 for s in sh];a=g.random(c).astype(np.float32);z=zoom(a,[(s+2)/ (q-1) for s,q in zip(sh,c)],order=2);return z[:sh[0],:sh[1],:sh[2]]
KIND=['cu','cu','cu','cu','cu','tow','tow','bank','bank','bank','wisp','wisp']
def make(i):
    g=np.random.default_rng(900+i);k=KIND[i];asp=dict(cu=2.0,tow=1.35,bank=3.4,wisp=3.6)[k];nx=360;nz=int(nx/asp);ny=int(nx/2.6);X,Y,Z=np.meshgrid(np.linspace(-asp/2,asp/2,nx),np.linspace(-.5,.5,ny)*asp/2*1.05,np.linspace(0,1,nz),indexing='ij');X,Y,Z=[q.astype(np.float32) for q in(X,Y,Z)]
    D=np.full(X.shape,9.,np.float32);n=dict(cu=12,tow=15,bank=20,wisp=9)[k]
    for j in range(n):   # heaps standing on a flat floor
        a=g.uniform(-1,1);b=g.uniform(-.55,.55)
        if k=='bank':x=a*asp*.42;top=.20+.30*g.random()*(1-.5*abs(a));r=g.uniform(.12,.20)
        elif k=='wisp':x=a*asp*.42;top=.40+.10*g.uniform(-1,1);r=g.uniform(.05,.11)
        elif k=='tow':x=a*asp*.30*(1-.45*j/n);top=.16+.62*(j/n)**.9*(1-.35*abs(a));r=.20-.055*j/n+g.uniform(-.03,.03)
        else:x=a*asp*.33;top=.16+.40*(1-abs(a)**1.4)*g.uniform(.35,1.);r=g.uniform(.13,.21)*(1.1-.35*abs(a))
        sx=1. if k!='wisp' else .32;D=np.minimum(D,np.sqrt(((X-x)*sx)**2+((Y-b*asp*.24)*1.15)**2+(Z-top)**2)-r)
    if k!='wisp':   # one long floor under all of it
        wd=dict(cu=.36,tow=.33,bank=.44)[k]
        for x in np.linspace(-1,1,dict(cu=9,tow=7,bank=17)[k]):r=g.uniform(.10,.15)*(1.1-.45*abs(x));D=np.minimum(D,np.sqrt((X-x*asp*wd)**2+((Y+asp*g.uniform(-.06,.10))*1.05)**2+(Z-.15)**2)-r)
    f=0.
    for o,(c,w) in enumerate(((5,.50),(11,.30),(24,.17),(52,.095),(100,.05))):
        q=noise(X.shape,c,np.random.default_rng(i*50+o));q=1-np.abs(q*2-1)*1.0 if o else q;f=f+w*(q-.5)
    ww=dict(cu=.26,tow=.24,bank=.26,wisp=.30)[k];d=np.clip(-(D-ww*f)/.045,0,1);d*=np.clip((Z-.075-.03*f*2)/.05,0,1);d*=np.clip((asp/2-np.abs(X))/.10,0,1)*np.clip((.985-Z)/.05,0,1);d=d.astype(np.float32);d*=dict(wisp=.35).get(k,1.)
    st=asp/nx;sg=dict(cu=15.,tow=15.,bank=13.,wisp=9.)[k]
    def optical(v,n=26,h=.020):   # how much cloud there is between here and the light
        s=np.zeros_like(d);v=np.array(v,float);v/=np.linalg.norm(v)
        for m in range(1,n):
            o=[int(round(v[0]*h*m/st)),int(round(v[1]*h*m/(asp*1.05/2/ny))),int(round(v[2]*h*m*nz))];q=np.zeros_like(d);sl=[(slice(max(0,-a),min(L,L-a)),slice(max(0,a),min(L,L+a))) for a,L in zip(o,d.shape)];q[tuple(a for a,_ in sl)]=d[tuple(b for _,b in sl)];s+=q*h
        return s
    A=np.exp(-optical((-.55,-.45,.70))*sg*.62);B=np.exp(-optical((.05,1.,.25),20,.024)*sg*.30);C=.35+.65*np.clip(Z*1.1,0,1);C=C*np.exp(-optical((0,0,1.),16,.022)*sg*.22)
    dy=asp*1.05/2/ny;T=np.ones(d[:,0].shape,np.float32);R=[np.zeros_like(T) for _ in range(3)];cs=.55
    for y in range(ny):
        a=1-np.exp(-d[:,y]*sg*dy*1.7)
        for r,q in zip(R,(A,B,C)):r+=T*a*q[:,y]
        T*=1-a
    al=1-T;m=np.maximum(al,1e-3);im=np.stack([np.clip(r/m,0,1) for r in(R[2],R[1],R[0])]+[al],-1).transpose(1,0,2)[::-1]   # b,g,r,a
    rgb=im[...,:3];rgb=rgb/np.array([np.percentile(rgb[...,q][al.T[::-1]>.4],98) for q in range(3)]);rgb=np.clip(rgb,0,1);q=np.round(rgb*5)/5;rgb=rgb*.80+q*.20;o=np.dstack([rgb,np.clip(im[...,3:]*1.04,0,1)]);o=cv2.resize(o,(960,int(960/asp)),interpolation=cv2.INTER_CUBIC);cv2.imwrite(f'tex/w_cloud{i}.webp',np.clip(o*255,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90]);return o
_S={}
def sprite(i,lv):
    if (i,lv) not in _S:
        q=cv2.imread(f'tex/w_cloud{i}.webp',-1);q=cv2.resize(q,None,fx=.5**lv,fy=.5**lv,interpolation=cv2.INTER_AREA) if lv else q;q=cv2.cvtColor(q,cv2.COLOR_BGRA2RGBA);_S[i,lv]=skia.Image.fromarray(q.copy(order='C'),colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType)
    return _S[i,lv]
class Clouds:   # L: (x,y,z of the flat bottom, width in metres, which, mirrored).  key, back, sky: colours of the light.  haze: (start, end, colour)
    def __init__(s,L,key,back,sky,base,moon,sun,haze,wind=(1.2,0.),mir=.55):s.L=L;s.c=[np.array(q,float) for q in(key,back,sky,base)];s.moon=np.array(moon,float)/np.linalg.norm(moon);s.sun=np.array(sun,float);s.haze=haze;s.wind=wind;s.mir=mir
    def pre(s,im,t,sc,pj,over,only=None):
        e=np.asarray(sc.e,float);fl=sc.l/18*960;Q=[];rt=None
        for j,(x,y,z,w,i,f) in enumerate(s.L):
            p=np.array([x+s.wind[0]*t,y+s.wind[1]*t,z]);d=p-e;q=pj(sc,p)
            if q is None or q[1]<w*.12:continue
            Q.append((q[1],p,w,i,f,d/np.linalg.norm(d)))
        Q.sort(key=lambda q:-q[0]);mk=getattr(sc,'mk',None);mk=None if mk is None else mk[...,:1]
        xy=lambda q:(q.x(),q.y()) if callable(getattr(q,'x',None)) else (float(q[0]),float(q[1]))
        def f(c,sg):
            for z_,p,w,i,fl_,dr in B:
                a=pj(sc,(p[0],p[1],p[2]*sg));b=pj(sc,(p[0],p[1],(p[2]+1.)*sg))
                if a is None or b is None:continue
                a0,b0=xy(a[0]),xy(b[0]);W_=w*fl/z_;asp=dict(cu=2.0,tow=1.35,bank=3.4,wisp=3.6)[KIND[i]];H_=W_/asp;an=math.degrees(math.atan2(b0[0]-a0[0],-(b0[1]-a0[1])));m=max(0.,float(dr@s.moon));bk=np.exp(-((1-m)/.10)**1.);h=min(1,max(0,(z_-s.haze[0])/(s.haze[1]-s.haze[0])))*s.haze[3];hc=np.array(s.haze[2],float);K,R_,S_,B0=s.c;M=np.zeros((4,5));M[3,3]=1.
                for r in range(3):M[r,0]=K[r]*(1-h);M[r,1]=R_[r]*bk*(1-h);M[r,2]=S_[r]*(1-h);M[r,4 if 0 else 3]=0;M[r,4]=B0[r]*(1-h)+hc[r]*h
                P_=skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Matrix([float(q) for q in M.flatten()]));lv=0 if W_>700 else 1 if W_>330 else 2 if W_>150 else 3;c.save();c.translate(*a0);c.rotate(an if sg>0 else an);c.scale(-1. if fl_ else 1.,1.);c.drawImageRect(sprite(i,lv),skia.Rect.MakeLTRB(-W_/2,-H_*.92,W_/2,H_*.08),skia.SamplingOptions(skia.FilterMode.kLinear),P_);c.restore()
        k=0
        while k<len(Q):   # far to near, in slabs, so near things stand in front
            n=k
            while n<len(Q) and Q[n][0]>Q[k][0]*.72:n+=1
            B=Q[k:n];dn=min(q[0] for q in B);wd=max(q[2] for q in B)
            if mk is not None:o=over(im,lambda c:f(c,-1));im=im+(o-im)*mk*s.mir
            oc=np.clip((sc.dep-dn+wd*.15)/(wd*.12+.5),0,1)[...,None].astype(np.float32)
            if mk is not None:oc=oc*(1-mk)
            o=over(im,lambda c:f(c,1));im=im+(o-im)*oc;k=n
        return im
if __name__=='__main__' and 'make' in sys.argv:
    for i in map(int,sys.argv[2:]):make(i);print(i,flush=True)
