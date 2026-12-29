import sys,numpy as np,random
from PIL import Image,ImageFilter,ImageDraw
fr=eval(sys.argv[1]);SH=[(1,'wide',1.3),(50,'girl',5),(88,'man',5),(163,'hero',5.5),(232,'tight',8),(276,'react',2.2)]
rn=random.Random(4);D=[(rn.random(),rn.random(),rn.random()) for _ in range(46)]
B={n:Image.open(f'b/{n}.png').convert('RGB').filter(ImageFilter.GaussianBlur(b)) for _,n,b in SH}
for f in fr:
    i=[k for k,s in enumerate(SH) if f>=s[0]][-1];f0,n,_=SH[i];f1=SH[i+1][0] if i<5 else 319;x=(f-f0)/(f1-f0);w,h=1280,720
    z=1.03+.025*x;bw,bh=w/z,h/z;b=B[n].resize((w,h),Image.BICUBIC,box=((w-bw)/2,(h-bh)*.5,(w+bw)/2,(h+bh)*.5))
    z=1.0+.018*x;c=Image.open(f'c/{f:04d}.png').convert('RGBA');bw,bh=w/z,h/z;c=c.resize((w,h),Image.BICUBIC,box=((w-bw)/2,(h-bh)*.45,(w+bw)/2,(h-bh)*.45+bh))
    a=np.asarray(c).astype(np.float32)/255;B_=np.asarray(b).astype(np.float32)/255;al=a[...,3]
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);u,v=xx/w,yy/h
    hz=np.clip(1-np.hypot((u-.95)*1.2,(v-.12)*1.3)/1.1,0,1)**1.5;B_=B_+(1-B_)*hz[...,None]*.20*np.array([1,.72,.5])   # glow behind them
    sx,sy=11,7;sh=np.zeros_like(al);sh[sy:,:-sx]=al[:-sy,sx:];sh[:, -sx:]=1;rim=np.asarray(Image.fromarray(((al*(1-sh))*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)))/255   # warm sunset edge
    lum=a[...,:3].mean(2);C=a[...,:3]+(1-a[...,:3])*(rim*np.clip(lum*2.2-.25,0,1)*.50)[...,None]*np.array([1,.80,.52])
    x_=B_*(1-al[...,None])+C*al[...,None]
    l=Image.new('RGB',(w,h));d=ImageDraw.Draw(l)
    for px,py,q in D:
        X=((px+f*.0009*(.4+q)+.01*np.sin(f*.04+q*20))%1)*w;Y=((py-f*.0007*(.5+q))%1)*h;r=1+2.6*q**3;g=int(120*(.4+.6*np.sin(f*.07+q*40)**2));d.ellipse([X-r,Y-r,X+r,Y+r],fill=(g,int(g*.8),int(g*.55)))
    x_=1-(1-x_)*(1-np.asarray(l.filter(ImageFilter.GaussianBlur(1.3)))/255.)
    hi=Image.fromarray((np.clip((x_-.74)/.26,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14));x_=1-(1-x_)*(1-np.asarray(hi)/255*.14)
    x_=x_*(1-.40*np.clip(((u-.5)**2*1.5+(v-.5)**2*1.6)*1.7-.10,0,1))[...,None];x_=x_+np.random.default_rng(f).normal(0,.007,(h,w,1))
    Image.fromarray((np.clip(x_,0,1)*255).astype(np.uint8)).save(f'o/{f:04d}.png')
