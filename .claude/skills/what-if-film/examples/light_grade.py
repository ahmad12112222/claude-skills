import sys,numpy as np,math
from PIL import Image,ImageFilter,ImageDraw
def g(a,r):   # blur a float picture
    if a.ndim==2:return np.asarray(Image.fromarray(a.astype(np.float32),'F').filter(ImageFilter.GaussianBlur(r)) if 0 else _b(a,r))
    return np.stack([_b(a[...,i],r) for i in range(a.shape[2])],-1)
def _b(a,r):
    n=int(r*3)|1;k=np.exp(-.5*(np.arange(-n,n+1)/r)**2);k/=k.sum();N=a.shape;q=lambda x,ax:np.apply_along_axis(lambda v:np.convolve(np.pad(v,n,'edge'),k,'valid'),ax,x)
    s=max(1,int(r/4))
    if s>1:
        im=Image.fromarray(a.astype(np.float32));lo=np.asarray(im.resize((N[1]//s,N[0]//s),Image.BOX));return np.asarray(Image.fromarray(_b(lo,r/s).astype(np.float32)).resize((N[1],N[0]),Image.BICUBIC))
    return q(q(a,0),1)
rgb=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32)
def grade(f,dst,near,seed=2):
    d=np.load(f);c=d['flat'];lm=d['lm'];z=d['z'];H,W=z.shape;u=W/1920;r=np.random.default_rng(seed);Y,X=np.mgrid[0:H,0:W].astype(np.float32);
    lit=np.clip((lm[...,0]-.05)/.05,0,1);nl=np.clip((lm[...,1]-.05)/.05,0,1);cast=np.clip(nl-lit,0,1);rim=np.clip((lm[...,2]-.34)/.05,0,1)
    far=np.clip((z-near)/5,0,1);wall=np.clip((z-near-9)/5,0,1)
    lum=c@np.array([.3,.59,.11],np.float32);ink=np.clip((.17-lum)/.06,0,1)[...,None]
    win=(c[...,0]>.62)&(c[...,2]<.52)&(z>near+12);win=win.astype(np.float32)
    # key light warm, cast shadow cool and see-through, never grey
    o=c*(1+(rgb('FFE9CC')-1)*(.55*lit*(1-win))[...,None])*(1+.07*lit[...,None])
    sh=np.array([.53,.49,.78],np.float32);o=o*(1+(sh-1)*(cast*.92*(1-win))[...,None]);o=o*(1+(np.array([.77,.75,.97],np.float32)-1)*((1-nl)*(1-far)*(1-win))[...,None])
    # painted unevenness inside big flat areas
    t=np.asarray(Image.fromarray((r.random((H//90+2,W//220+2))*255).astype('u1')).resize((W,H),Image.BICUBIC)).astype(np.float32)/255;t2=np.asarray(Image.fromarray((r.random((H//14+2,W//60+2))*255).astype('u1')).resize((W,H),Image.BICUBIC)).astype(np.float32)/255
    o*=(1+(t-.5)*.16+(t2-.5)*.07)[...,None]*(1-0*ink)
    # light from the windows catching edges
    o=o+(rgb('FFB070')*.62)*(rim*(1-far)*(1-ink[...,0]))[...,None]*(1-o)
    # air: things further away pick up the glow of the room
    g_=np.clip((Y/H),0,1)[...,None];haze=rgb('3A6E86')*(1-g_)+rgb('E08A6A')*g_;o=o*(1-.34*(wall*(1-win))[...,None])+haze*(.34*(wall*(1-win))[...,None])
    # ceiling falls away into the dark
    o*=(1-.45*np.clip(.42-Y/H,0,1)/.42*far)[...,None]
    # soft background, sharp cast
    B=g(o,5.5*u);fm=_b(far,1.2*u)[...,None];o=o*(1-fm)+B*fm
    # beams
    bm=Image.new('L',(W,H));dr=ImageDraw.Draw(bm)
    for q in d['win']:
        if min(p[2] for p in q)<0:continue
        p=[(a[0]*W,(1-a[1])*H) for a in q];wd=p[1][0]-p[0][0];L=1.9*(p[0][1]-p[3][1]);k=.62
        for a,b in((.02,.30),(.36,.64),(.70,.98)):x0,x1=p[3][0]+wd*a,p[3][0]+wd*b;y0=p[3][1]+.12*(p[0][1]-p[3][1]);dr.polygon([(x0,y0),(x1,y0),(x1-L*k-wd*.0,y0+L),(x0-L*k-wd*.10,y0+L)],fill=110)
    bm=_b(np.asarray(bm).astype(np.float32)/255,9*u);dep_=np.clip((z-near+.3)/3,0,1)*.75+.10;fade=np.clip(1.15-Y/H,0,1);o=1-(1-np.clip(o,0,1))*(1-(rgb('FFB885')*(bm*fade*dep_*.62)[...,None]))
    # glow round bright windows
    b=g(o*win[...,None],38*u)*.85+g(o*win[...,None],12*u)*.35;o=1-(1-np.clip(o,0,1))*(1-np.clip(b,0,1)*.62)
    # motes hanging in the light
    M=Image.new('RGB',(W,H));md=ImageDraw.Draw(M)
    for _ in range(150):x,y=r.uniform(0,W),r.uniform(0,H);s=r.choice([1.2,1.8,2.6,4.5],p=[.4,.35,.2,.05])*u;a=int(r.uniform(60,210));md.ellipse([x-s,y-s,x+s,y+s],fill=(a,int(a*.80),int(a*.58)))
    M=np.asarray(M).astype(np.float32)/255;o=1-(1-o)*(1-M*(.35+.65*np.clip(bm*2.4,0,1))[...,None]*.8);o=1-(1-o)*(1-g(M,5*u)*.8)
    v=((X/W-.5)/.72)**2+((Y/H-.47)/.72)**2;o*=(1-.42*np.clip(v-.22,0,1))[...,None]*np.array([1,.985,1.03])
    o=np.clip(o,0,1);o=o+(o-.5)*.10*(1-np.abs(2*o-1));Image.fromarray((np.clip(o,0,1)*255+.5).astype('u1')).save(dst)
if __name__=='__main__':grade(sys.argv[1],sys.argv[2],float(sys.argv[3]))
