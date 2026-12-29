"""Mixes flat colour, real shadows, edge light, haze, focus and glow into one painted frame. key_paint.py in.npz out.png shot"""
import os,sys,numpy as np
from PIL import Image,ImageDraw
from light_grade import g,_b,rgb
SET=dict(gate=dict(key='FFD9A8',kk=.45,sh=(.50,.42,.74),rim='FFB45E',rk=.95,h0='F0805A',h1='5A3A8E',hs=8,he=75,hz=.62,glow=.68,gk=.75,halo='FFE3B0',foc=(5.2,9),blur=3.2),
 face=dict(key='FFF4E4',kk=.35,sh=(.50,.52,.80),rim='7FF0DC',rk=.85,h0='2E8E94',h1='17506E',hs=5,he=46,hz=.72,glow=.70,gk=.60,halo='B8FFF0',foc=(2.3,1.6),blur=9),
 hall=dict(key='FFE0B4',kk=.50,sh=(.47,.44,.80),rim='FFC27A',rk=.90,h0='E8906A',h1='4A3A96',hs=9,he=46,hz=.55,glow=.70,gk=.80,halo='FFE8C0',foc=(3.5,16),blur=2.2))
def paint(f,dst,k):
    d=np.load(f);c=d['flat'];lm=d['lm'];z=d['z'];A=d['a'];near=float(d['near']);s=dict(SET[k]);PO=os.environ.get('PORTRAIT');H,W=z.shape;u=(H/1300 if PO else W/1920);PO and s.update(foc=(2.5,3.0),blur=5.5,rk=s['rk']*1.0);Y,X=np.mgrid[0:H,0:W].astype(np.float32);r=np.random.default_rng(3);st=lambda a,lo,w:np.clip((a-lo)/w,0,1);n_=lambda a:a[...,None]
    lit=st(lm[...,0],.05,.05);nl=st(lm[...,1],.05,.05);cast=np.clip(nl-lit,0,1);rim=st(lm[...,2],.52 if k=='hall' else .40,.05);solid=(lm.max(-1)>.004)|(z<near+22);far=np.clip((z-s['hs'])/(s['he']-s['hs']),0,1);far[z<.01]=1;lum=c@np.array([.3,.59,.11],np.float32);ink=np.clip((.17-lum)/.06,0,1);sky=z>s['he']-1
    br=st(c.max(-1),.80,.12)*(((c.max(-1)-c.min(-1))>.25)|sky)*(z>near+6);br=br*(1-A)
    o=c*(1+(rgb(s['key'])-1)*n_(s['kk']*lit*(1-br)))*(1+.10*n_(lit*(~sky)));o=o*(1+(np.array(s['sh'],np.float32)-1)*n_(cast*.92*(1-br)*(~sky)))
    n1=np.asarray(Image.fromarray((r.random((H//90+2,W//200+2))*255).astype('u1')).resize((W,H),Image.BICUBIC)).astype(np.float32)/255;n2=np.asarray(Image.fromarray((r.random((H//12+2,W//70+2))*255).astype('u1')).resize((W,H),Image.BICUBIC)).astype(np.float32)/255;o*=n_(1+((n1-.5)*.16+(n2-.5)*.08)*(~sky)*(1-A*.6))
    o=o+rgb(s['rim'])*n_(s['rk']*.75*rim*(1-ink)*(~sky)*(1-far))*(1-o)*np.clip(n_(lum)*1.6+.25,0,1)
    gy=n_(np.clip(Y/H*1.25,0,1));hz=rgb(s['h1'])*(1-gy)+rgb(s['h0'])*gy;w=n_(far**.75*s['hz']*(1-br)*(~sky));o=o*(1-w)+hz*w
    lo=s['foc'];q=np.clip((z-near-lo[1])/max(6,lo[1]*1.5),0,1);B=g(o,s['blur']*u);o=o*(1-n_(_b(q,1.2*u)))+B*n_(_b(q,1.2*u))
    # thin glowing line just outside the hero's ink outline
    a1=np.clip(_b(A,1.6*u)*2.6,0,1)*(1-A)*(z>near-1.5);a2=_b(A,9*u)*(1-A)*(z>near-1.5);side=np.clip(.30+.85*st(-(np.gradient(_b(A,5*u),axis=1)*0+(X-d['head'][0]*W)/(W*.10)),-1.2,2.0),.25,1);hl=rgb(s['halo']);o=1-(1-np.clip(o,0,1))*(1-hl*n_(a1*.85*side))*(1-hl*n_(a2*.20*side))
    L=o*n_(br);b=g(L,46*u)*.9+g(L,12*u)*.4;o=1-(1-np.clip(o,0,1))*(1-np.clip(b,0,1)*s['gk'])
    if k!='face':   # shafts of light fan out from the sun or window
        ys,xs=np.nonzero(br*(lum>.75));cx,cy=(xs.mean(),ys.mean()) if len(xs) else (W/2,H*.3);an=np.arctan2(Y-cy,X-cx);rr=np.hypot(X-cx,Y-cy)/W;p=np.clip(np.sin(an*17+1.3)*.5+np.sin(an*29+.4)*.35+.1,0,1)*np.exp(-rr*3.0)*np.clip(rr*9,0,1)*(np.where(z>near+3,1,.35));o=1-(1-o)*(1-rgb(s['halo'])*n_(p*.26))
    else:
        t=(X/W+Y/H*.42);p=np.zeros_like(X)
        for c0,w0 in((.42,.045),(.55,.025),(.93,.055)):p+=np.clip(1-np.abs(t-c0)/w0,0,1)**.6
        o=1-(1-o)*(1-rgb('CFFFF2')*n_(_b(p,6*u)*.20*(1-Y/H*.5)*np.where(z>near+1,1,.25)))
    fgm=np.clip((near-lo[0]*.55-z)/.25,0,1)*(z>.01);   # out-of-focus things close to the lens
    if k=='face':fgm=np.clip((2.35-z)/.1,0,1)*(z>.01)
    if k=='gate':fgm=np.clip((3.6-z)/.2,0,1)*(z>.01)
    if fgm.max()>0:R_=(13 if k=='face' else 9)*u;m=_b(fgm.astype(np.float32),R_);F=g(o*n_(fgm)*(.55 if k=='face' else .9),R_);o=o*(1-n_(m))+F
    M=Image.new('RGB',(W,H));md=ImageDraw.Draw(M);hh=rgb(s['halo'])
    for _ in range(130):x,y=r.uniform(0,W),r.uniform(0,H);q=r.choice([1.2,1.8,2.8,5],p=[.42,.33,.2,.05])*u;a=r.uniform(40,200);md.ellipse([x-q,y-q,x+q,y+q],fill=tuple(int(a*v) for v in hh))
    M=np.asarray(M).astype(np.float32)/255*n_(1-A*.85);o=1-(1-o)*(1-M*.7);o=1-(1-o)*(1-g(M,5*u)*.7)
    hx,hy=d['head'][0]*W,(1-d['head'][1])*H;v=((X-(hx+W/2)/2)/W/.70)**2+((Y-(hy+H*.5)/2)/H/.72)**2;o*=n_(1-.52*np.clip(v-.16,0,1))*np.array([1,.98,1.04]);o=np.clip(o,0,1);o=o+(o-.5)*.16*(1-np.abs(2*o-1));Image.fromarray((np.clip(o,0,1)*255+.5).astype('u1')).save(dst)
paint(sys.argv[1],sys.argv[2],sys.argv[3])
