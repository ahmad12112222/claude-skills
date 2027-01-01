"""RULE ONE.   mumtest.py - shot:frame ..  |  mumtest.py run A B OUT"""
import sys,os,json,subprocess
from rich import *
FPS=25;BL='../bld/'
INK=Rich(**INKU);M=Rich(**MUM)
CUE=dict(n1=('narR',.16,2.20),n2=('narR',3.48,4.24),m1=('mumR',.34,2.36),m2=('mumR',3.74,5.10),m3=('mumR',6.60,7.68),i1=('inkR',.48,1.92),i2=('inkR',4.38,5.28))
_e={}
def env(f):
    if f not in _e:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{BL}vo/{f}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//160;r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(4)/4,'same');_e[f]=r/np.percentile(r[r>.01],90)
    return _e[f]
def say(k,at,t,sm=.3,rest='flat'):
    f,a,b=CUE[k];u=t-at
    if not 0<=u<b-a:return rest
    q=env(f);e=float(q[min(int((a+u)*100),len(q)-1)]);j=int(u*9);o=min(1.,e*(.9,.6,1.,.7)[j%4]);return (o,(1.05,.75,1.15,.85,1.,.65)[j%6],sm)
def blink(t,L,lid):
    for q in L:
        u=(t-q)/.16
        if 0<=u<1:return max(.0,lid*abs(1-2*u)) if abs(1-2*u)>.3 else 0.
    return lid
def src(k,op=''):   # the good painting if it is ready, the sketch if not
    for d in(('c1o/',) if op else ('c1/',))+(('zco/',) if op else ('zc/',)):
        if os.path.exists(f'{BL}{d}{k}.png') and os.path.exists(f'{BL}{d}{k}_id.png') :return f'{BL}{d}{k}.png',f'{BL}{d}{k}_id.png'
    return src('T1') if not k.startswith('T') else src({'T3':'T1','T3a':'T3','T2':'T1'}.get(k,'T1')) if not op else src('T3')
def bgplate(k,blur=0,gain=1.14,tint=None):
    q=('bg',k,blur,gain)
    from rich import _io
    if q not in _io:
        f=f'{BL}c1/{k}.png'
        if os.path.exists(f):m=plate(f,gain)
        else:m=plate(src('W')[0],gain);x0,y0={'M':(700,330),'R':(1150,300),'L':(180,330)}[k];m=cv2.resize(m[y0:y0+405,x0:x0+720],(W,H),interpolation=cv2.INTER_CUBIC);m=cv2.GaussianBlur(m,(0,0),16)
        _io[q]=cv2.GaussianBlur(m,(0,0),blur) if blur else m
    return _io[q]
def cam(im,z,cx=960,cy=540,dx=0,dy=0,rot_=0):
    mx=960/z+abs(rot_)*9+2;my=540/z+abs(rot_)*16+2;cx=min(max(cx,mx),W-mx) if mx<960 else 960;cy=min(max(cy,my),H-my) if my<540 else 540
    M_=cv2.getRotationMatrix2D((cx,cy),rot_,z);M_[0,2]+=960-cx+dx;M_[1,2]+=540-cy+dy;return cv2.warpAffine(im,M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT),M_
class Layer:
    def __init__(s,M_=None):
        s.S=skia.Surface(W,H);s.c=s.S.getCanvas();s.c.clear(0)
        if M_ is not None:s.c.concat(skia.Matrix.MakeAll(*[float(q) for q in M_[0]],*[float(q) for q in M_[1]],0,0,1))
    def put(me,bg,mask=None,**k):
        co,a=sunlit(lay(me.S),**k)
        if mask is not None:co=co*mask[...,None];a=a*mask
        return bg*(1-a[...,None])+co
def air(bg,t,i,ray=.15,n=40,dustk=1.,r=(-200,-260,34)):
    L=Layer();rays(L.c,t,*r,al=ray*1.7);m=lay(L.S);bg=255-(255-bg)*(1-m[...,:3]/255);L=Layer();dust(L.c,t,n,.8,dustk);m=lay(L.S);a=m[...,3:]/255;bg=bg*(1-a)+m[...,:3];return bg
_y,_x=np.mgrid[0:H,0:W].astype(np.float32);VG=(1-.24*np.clip(((_x/W-.5)**2*1.5+(_y/H-.5)**2*1.9)-.14,0,1)*1.6)[...,None]
def finish_(bg,i,t,warm=1.):
    x=np.clip(bg/255,0,1);b=cv2.resize(x,(W//8,H//8),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(np.clip(b-.66,0,1),(0,0),9);x=x+cv2.resize(b,(W,H))*.55   # light spills over its edges
    x=x*VG;g=x.mean(2,keepdims=True);x=x*(1-.06*(1-g))+np.float32([.030,.010,.012])*(1-g)**2;x=np.clip(x,0,1);x=x*x*(3-2*x)*.16+x*.84;return (x*255+grain(i)).clip(0,255).astype(np.uint8)
def castshadow(m,dx,dy,al=.34,soft=11,sy=1.):   # a layer's shadow thrown across what is behind it
    a=cv2.resize(m[...,3]/255,(W//2,H//2),interpolation=cv2.INTER_AREA);a=cv2.GaussianBlur(shift(a,dx/2,dy/2),(0,0),soft/2);return cv2.resize(a,(W,H))*al
def shadowed(bg,sh,col=np.float32([.52,.36,.40])):return bg*(1-sh[...,None]*(1-col))
BAGG=[(0+1,),2,3,4,5,6,7,8,9,10];BODY=[tuple(range(1,11))]
def streaks(c,t,x,y,n=46,col='FFF6DA',r0=420):   # only for the two or three frames when something lands
    r=np.random.default_rng(int(t*25));c.save();c.translate(x,y)
    for i in range(n):a=r.uniform(0,360);q=r.uniform(r0,r0+260);w=r.uniform(5,22);c.save();c.rotate(a);z=skia.Path();z.moveTo(q,0);z.lineTo(2300,-w*2.2);z.lineTo(2300,w*2.2);z.close();c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(col if i%3 else LN,.9)));c.restore()
    c.restore()
# ------------------------------------------------------------------ the shots
def s1(t,i,d):   # the bag
    f,g=src('T1');b=inked(f,g,BODY+[2,3,5,6,8,9,10,(7,)],4.8,1.05);u=ez(t/d*.9+.05);im,_=cam(b,1.07+.14*u,880-80*u,470+30*u,rot_=-.6+1.2*u);im=air(im,t,i,.17,46)
    gl=(t-1.25)/.35
    if 0<gl<1:L=Layer(_);q=math.sin(math.pi*gl);c=L.c;c.save();c.translate(786,205);c.rotate(20+30*gl);[c.drawPath(star4(62*q*k),skia.Paint(AntiAlias=True,Color=C('FFFFFF',al),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl) if bl else None)) for k,al,bl in((1.5,.5,9),(1.,1.,0))];c.restore();m=lay(L.S);a=m[...,3:]/255;im=im*(1-a)+m[...,:3]
    return im
def star4(r):z=skia.Path();[(z.moveTo if j==0 else z.lineTo)(r*(1 if j%2==0 else .13)*math.cos(j*math.pi/4),r*(1 if j%2==0 else .13)*math.sin(j*math.pi/4)) for j in range(8)];z.close();return z
def proj(x,y,z,e=(.15,-3.05,1.52),g=(.02,2.2,1.06),ln=25):
    e,g=np.array(e),np.array(g);f=g-e;f=f/np.linalg.norm(f);r=np.cross(f,[0,0,1]);r/=np.linalg.norm(r);u=np.cross(r,f);p=np.array([x,y,z])-e;q=p@f;k=ln/36*W/q;return 960+(p@r)*k,540-(p@u)*k,k
def front(l,**k):   # everything that stands between us and them, with the cloth and the crumbs filled in
    m=(l>0).astype(np.uint8);h_,w_=m.shape;P=np.array([proj(x,y,.744,**k)[:2] for x,y in((.165,-.345),(.665,-.345),(.665,-.015),(.165,-.015))],np.float32)*(w_/W);cv2.fillPoly(m,[P.round().astype(np.int32)],1);n,q,st,_=cv2.connectedComponentsWithStats(1-m)
    for i in range(1,n):
        if st[i,4]<900:m[q==i]=1
    return cv2.resize(m.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)
def backhair(P):   # the back of her head
    h=P.h;R=P.a['R'];z=P.path([h(-1.0,.30),h(-.70,.86),h(0,1.06),h(.70,.86),h(1.0,.30),h(1.02,-.50),h(.70,-.98),h(.25,-.90),h(0,-1.02),h(-.25,-.90),h(-.70,-.98),h(-1.02,-.50)],1,.9);c_=P.o['hairc'];dk=mix(c_,'14066A',.5);P.fill(z,c_)
    for x in(-.72,-.46,-.20,.08,.34,.60,.82):P.ln([h(x*.55,.98),h(x,.30),h(x*1.02,-.40),h(x*.92,-.90)],.6,dk,.8)
    P.ln([h(-.52,.62),h(-.60,.10)],2.0,mix(c_,'FFFFFF',.45),.8);b=P.path([h(-1.05,.46),h(-.60,.66),h(0,.72),h(.60,.66),h(1.05,.46),h(1.04,.62),h(.60,.84),h(0,.90),h(-.60,.84),h(-1.04,.62)],1,.8);P.shape(b,P.o['band'],edge=.006,w=.9)
def s2(t,i,d):   # the kitchen: she cooks, he leans
    f,g=src('W');b=inked(f,g,[(1,2,3,4,5,6,7,8,9,10),(11,),(12,13),(14,15,16),(17,18)],2.6,1.10);l=labels(g);from rich import _io
    if 'wm' not in _io:_io['wm']=front(l)
    u=ez(t/d);z=1.24+.26*u;cx,cy=900-50*u,590-30*u;bg,M_=cam(b,z,cx,cy);fm=cv2.warpAffine(_io['wm'],M_,(W,H),flags=cv2.INTER_LINEAR)
    L=Layer(M_);x,y,k=proj(.30,1.72,0);HM=1.66*k;st=math.sin(t*6.5);M.draw(L.c,x,y,HM,back=1,turn=0,shadow=0,lean=1.5*math.sin(t*3.2),hx=.008*math.sin(t*3.2),tilt=2*math.sin(t*3.2+.5),rh=(.13+.020*st,.60+.010*math.cos(t*6.5)),rk='fist',lh=(-.10,.56),lk='relax',lback=1,rback=1,sway=.03*math.sin(t*3.2-.6));backhair(M);m=lay(L.S)
    # their shadows lie on the floor and the cupboards, away from the window
    bg=shadowed(bg,castshadow(m,74,16,.42,20)*(1-fm));bg=L.put(bg,mask=1-fm,s=.55,shade=.60)
    x,y,k=proj(-.42,.72,0);HI=1.30*k;p=act(t,[(0,0,dict(turn=.0,lean=0,look=(0,.2),lh=(-.17,.42),rh=(.17,.42),tilt=0.,hx=0.,lid=1.,brow=.3,bob=-.47)),(.24,.34,dict(bob=.015,brow=.9)),(.66,.26,dict(turn=.50,look=(1.,.3),tilt=-5.,lean=-3,bob=.0)),(1.08,.34,dict(turn=-.15,lean=6,look=(-.2,-1.),hx=.02,tilt=9.,lid=.72,brow=-.1,bob=-.02)),(1.55,.30,dict(tilt=-3.,lean=2,bob=.01))])
    HB=[]
    for q,(wx,t0) in enumerate(((-.66,.04),(.05,.15))):v=over((t-t0)/.14,2.2);hx_,hy_,_=proj(wx,.585,.765);HB.append(((hx_-x)/HI,-(hy_-y)/HI+.07*(1-v)+(.012*abs(math.sin(t*9+q)) if t>1.2 else 0)) if t>=t0 else None)
    if p['bob']>-.27:p.update({k:(h_[0],h_[1]-.035) for k,h_ in zip(('lh','rh'),HB) if h_},le=-1,re=1)
    low=(_y<(proj(0,.55,.70)[1]-cy)*z+540).astype(np.float32) if p['bob']<-.27 else 1.
    L=Layer(M_);INK.draw(L.c,x,y,HI,mouth='smirk' if t>1.15 else 'flat',shadow=0,lk='relax',rk='relax',sway=.30*math.exp(-max(0,t-.45)*5)*math.sin(max(0,t-.45)*16),**p);m=lay(L.S);bg=shadowed(bg,castshadow(m,90,24,.40,18)*(1-fm)*low);bg=L.put(bg,mask=(1-fm)*low,s=.6,shade=.60)
    L=Layer(M_);INK.draw(skia.Surface(8,8).getCanvas(),x,y,HI,shadow=0);INK.c=L.c   # fingers over the far edge of the table, one hand, then the other
    [INK.hand(V(*h_),(0,-1),'relax',1 if q else -1,1.15) for q,h_ in enumerate(HB) if h_]
    m=lay(L.S);bg=shadowed(bg,castshadow(m,10,7,.40,5));bg=L.put(bg,s=.5,shade=.5)
    return air(bg,t,i,.20,40,.8,(-300,-120,24))
def creep(t):   # the fingers walk
    return [max(0,math.sin(t*9+q*1.6)) for q in range(4)]+[.4+.4*math.sin(t*9+3)]
def handpos(t):x=kf(t,[(0,0,1980),(.05,.55,1560),(.85,.45,1330),(1.45,.45,1120)]);y=kf(t,[(0,0,560),(.05,.55,470),(.85,.45,410),(1.45,.45,340)]);return x,y
def s3(t,i,d):
    f,g=src('T1');b=inked(f,g,BODY+[2,3,5,6,8,9,10,(7,)],4.8,1.05);u=ez(t/d);im,M_=cam(b,1.10+.10*u,960-70*u,470-40*u,rot_=.5-.8*u);L=Layer(M_);x,y=handpos(t);mv=math.exp(-((t%.72)-.3)**2*30)
    reach(L.c,x,y+6*math.sin(t*9),172,189+3*math.sin(t*4.5),-1,t,.28,1.05,sleeve=None,bend=[.9*q for q in creep(t)],lw=5.);m=lay(L.S);im=shadowed(im,castshadow(m,30,84,.40,26));im=L.put(im,s=1.1,shade=.62);return air(im,t,i,.17,46)
def cu(c,P,x,y,Hh,**p):a=P.a;P.draw(c,x,y+a['hc']*Hh,Hh,shadow=0,**p)
def s4(t,i,d):   # a look over the shoulder
    u=t/d;im,M_=cam(bgplate('M',3),1.06+.05*ez(u),960-50*u,540);L=Layer(M_);p=act(t,[(0,0,dict(turn=-.42,lean=3,tilt=5.,look=(-.7,-.5),lid=.78,brow=.0,rh=(.15,.40),lh=(-.34,.56),hx=0.,ang=-2)),(.28,.34,dict(turn=.55,tilt=-4.,look=(1.,.1),lid=1.,brow=.7,lean=-1)),(.72,.24,dict(turn=-.25,tilt=7.,look=(-.5,-.4),lid=.60,brow=.1,lean=4,ang=-5))])
    p['lid']=blink(t,(.62,),p['lid']);cu(L.c,INK,980,590,1600,mouth='smirk' if t>.72 else 'flat',sway=.10*math.sin(max(0,t-.3)*7)*math.exp(-max(0,t-.3)*1.5),**p);im=L.put(im,s=1.7,shade=.66,dap=None);return air(im,t,i,.15,30,1.2)
def s5(t,i,d):   # caught
    f,g=src('T1');b=inked(f,g,BODY+[2,3,5,6,8,9,10,(7,)],4.8,1.05);hit=.34;e=t-hit;sh=0 if e<0 else math.exp(-e*9)*30;z=1.20+(.10*over(e/.16) if e>0 else 0);im,M_=cam(b,z,920,430,sh*math.sin(e*75),sh*math.cos(e*62)*.9,rot_=(0 if e<0 else 1.5*math.exp(-e*8)*math.sin(e*50)))
    L=Layer(M_);q=0 if e<0 else over(e/.16,2.);x=1120-26*ez(t/.3)+ (0 if e<0 else 20*q);y=340-22*ez(t/.3)+(0 if e<0 else 60*q);tr=0 if e<.2 else 2.2*math.sin(t*70)
    reach(L.c,x+tr,y,172,189+(0 if e<0 else -5*q),-1,t,.28-(0 if e<0 else .28*q),1.05+(0 if e<0 else .55*q),sleeve=None,bend=[.5*q_ for q_ in creep(t)] if e<0 else [0,0,0,0,0],lw=5.)
    v=min(1,max(0,(t-.18)/.16));v=v*v;wx,wy=x+215,y+30;ang=101+10*(1-v);a=math.radians(ang);off=(1-v)*1100+ (0 if e<0 else -14*math.exp(-e*12)*math.sin(e*40));k=188
    if t>.18:grab(L.c,wx-math.cos(a)*(k*.52+off)+tr*.4,wy-math.sin(a)*(k*.52+off),k,ang,1,'F0668E',0 if e<0 else .8)
    m=lay(L.S);im=shadowed(im,castshadow(m,30,84,.40,26));im=L.put(im,s=1.1,shade=.62);im=air(im,t,i,.17,40)
    if 0<=e<.11:L=Layer();streaks(L.c,t,960+(wx-920)*z,540+(wy-430)*z,40,r0=330);m=lay(L.S);a=m[...,3:]/255*.92;im=im*(1-a)+m[...,:3]*.92
    return im
def s6(t,i,d):   # she arrives over his shoulder
    u=ez(t/d);im,M_=cam(bgplate('L',2),1.08+.10*u,930+40*u,540-16*u);at=.36
    pm=act(t,[(0,0,dict(hx=.62,lean=16,tilt=10.,turn=-.5,look=(-.8,-.2),lid=.8,brow=.1,bob=0.,hd=(0.,0.))),(.0,.42,dict(hx=.0,lean=-9,tilt=-9.,turn=-.38,look=(-.9,-.3))),(1.15,.45,dict(tilt=-3.,turn=-.30,lid='happy' if t>1.25 else .7,brow=.45,lean=-7))])
    jp=max(0,1-abs(t-.34)/.13);pi=act(t,[(0,0,dict(turn=-.35,lean=5,tilt=6.,look=(-.5,-.7),lid=.7,brow=.0,hx=0.,bob=0.,rh=(.16,.42),lh=(-.30,.50),ang=-3)),(.20,.16,dict(turn=-.05,lean=-2,tilt=-4.,look=(0,.1),lid=1.,brow=1.,ang=0)),(.95,.20,dict(look=(1.,.35),turn=.10,tilt=-7.)),(1.55,.20,dict(look=(-.1,.05),turn=-.05,brow=.9,tilt=-3.))])
    L=Layer(M_);cu(L.c,M,1240,395,1560,mouth=say('m1',at,t,.55,'smile'),sway=-.16*math.exp(-max(0,t-.35)*3)*math.cos(max(0,t-.35)*9) if t>.3 else -.2,lh=(-.31,.60),rh=(.12,.42),**pm);im=L.put(im,s=1.5,shade=.66)
    L=Layer(M_);cu(L.c,INK,760,690-36*jp,1420,mouth='wob' if t>.3 else 'smirk',sway=.14*math.exp(-max(0,t-.3)*3)*math.sin(max(0,t-.3)*13),pupil=1. if t<.3 else .72,sweat=() if t<.95 else ((-.74,.42-.10*(t-.95)),),**pi)
    if t>.26:
        v=over((t-.26)/.14,1.6);q=INK.S['l'];px=INK.P(V(*q)+V(-.012,.030));mp=M.P(V(0,0));hb=V((px.x()-mp.x())/M.k,-(px.y()-mp.y())/M.k)+V(0,.16*(1-v));tp=.006*abs(math.sin(t*6)) if t>1.2 else 0;M.c=L.c;M.hand(hb+V(0,tp),(-.55,-.85),'relax',1,1.1)
    m=lay(L.S);im=shadowed(im,castshadow(m,60,30,.34,30));im=L.put(im,s=1.6,shade=.66);return air(im,t,i,.17,36)
def s7(t,i,d):   # a very bad liar
    at=.14;im,M_=cam(bgplate('M',3),1.10+.10*ez(t/d),960+20*t,540-20*t);tr=1.6*math.sin(t*55);L=Layer(M_)
    p=act(t,[(0,0,dict(turn=.20,lean=-3,tilt=-5.,look=(.8,.35),brow=1.1,ang=0,rh=(.24,.50),lh=(-.24,.50),hx=0.,bob=-.02)),(.10,.30,dict(rh=(.30,.66),lh=(-.30,.66),lean=3,tilt=5.,turn=.32,bob=.01,arc=.25)),(.70,.28,dict(rh=(.25,.58),lh=(-.33,.62),tilt=-6.,turn=.12,look=(-.6,.0))),(1.10,.24,dict(rh=(.32,.68),lh=(-.28,.66),tilt=3.,turn=.25,look=(.8,.3)))])
    cu(L.c,INK,960+tr,560,1560,mouth=say('i1',at,t,-.1,'teeth' if t>1.5 else 'wob'),lid=blink(t,(.55,1.42),1.),pupil=.70,rk='open',lk='open',ra=70,la=110,sway=.10*math.sin(t*8),sweat=((-.70,.48-.16*t),(.84,.30-.20*((t*.9)%1)),(-.50,.78-.05*t)),**p);im=L.put(im,s=1.7,shade=.66);return air(im,t,i,.15,30,1.2)
def s8(t,i,d):   # mum, the sun in her hair, half of her in the dark
    at=.16;u=ez(t/d);im,M_=cam(bgplate("R",3,1.0),1.05+.16*u,980-20*u,520-10*u,rot_=-1.5+1.5*u);L=Layer(M_);p=act(t,[(0,0,dict(turn=-.18,lean=0,tilt=-4.,look=(-.3,.1),brow=.2,hx=0.,ang=0)),(.55,.50,dict(turn=-.05,tilt=7.,look=(-.1,-.1),brow=.05,lean=2)),(1.45,.30,dict(tilt=2.,turn=.0,look=(0,0),ang=-9,brow=-.15))])
    lid='happy' if t<1.38 else .62;cu(L.c,M,960,520,1900,mouth=say('m2',at,t,.6,'smile'),lid=lid,pupil=.55 if t>1.38 else 1.,lh=(-.16,.44),rh=(.16,.44),sway=.05*math.sin(t*3),**p);dp=panes(930,190,560,760,-.30,2,3,9,.0) if t>99 else None;im=L.put(im,s=2.1,shade=.90 if t<1.38 else 1.12,warm=1.25);return air(im,t,i,.24,44,1.3)
def s9(t,i,d):   # it?
    at=.30;im,M_=cam(bgplate('M',3),1.16+.16*over(t/.5,.6)+.03*t,960,545);L=Layer(M_);p=act(t,[(0,0,dict(turn=.10,tilt=0.,look=(.4,.3),brow=.9,lean=0,hx=0.)),(.0,.28,dict(turn=.0,tilt=9.,look=(0,.0))),(.85,.22,dict(look=(-1.,-.6),tilt=7.,turn=-.12))])
    cu(L.c,INK,960,560,1560,mouth=say('i2',at,t,-.3,'dot'),lid=blink(t,(.12,),1.),pupil=.50,eye=1.06,sway=.04*math.sin(t*5),sweat=((.80,.40-.35*t),),**p);im=L.put(im,s=1.7,shade=.70);return air(im,t,i,.13,30,1.2)
def s10(t,i,d):   # it
    o=kf(t,[(0,0,0),(.62,.10,.5),(.95,.18,1.)]);a,b_=('T3',''),('T3a','o')
    if t<.64:f,g=src('T3')
    elif t<.98:f,g=src('T3a','o')
    else:f,g=src('T3','o')
    b=inked(f,g,BODY+[2,4,5,6,8,9,10,(7,)],4.8,1.04,ks=3);rt=math.exp(-((t-.30)/.16)**2)+math.exp(-max(0,t-.64)*6)*(t>.64)+.8*math.exp(-max(0,t-.98)*4)*(t>.98);z=1.06+.10*ez(t/d)+.05*(t>.98)*over((t-.98)/.15);im,M_=cam(b,z,930,520,9*rt*math.sin(t*71),7*rt*math.cos(t*83),rot_=1.1*rt*math.sin(t*47))
    im=im*(1-.16*ez((t-.9)/.4))
    if t>1.12:   # it has eyes, and it has seen you
        L=Layer(M_);c=L.c;op=min(1,(t-1.12)/.14);bl_=1 if not 1.62<t<1.74 else .08;ex,ey_=EYE;lo=3*math.sin(t*6)
        for q in(-1,1):
            x,y=ex+q*100+12*kf(t,[(0,0,0),(1.45,.12,-1.4)]),ey_+q*7;hh=46*op*bl_;r=skia.Rect(x-50,y-hh,x+50,y+hh);c.drawOval(r.makeOutset(34,26),skia.Paint(Color=C('FFB020',.42*op),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,24)));c.drawOval(r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y+6),58,[C('FFF9B0'),C('FFC21E'),C('E0620A')])));c.drawOval(skia.Rect(x-8,y-hh*.84,x+8,y+hh*.84),skia.Paint(AntiAlias=True,Color=C('1A0524')));c.drawOval(r,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=4,Color=C(LN)))
        m=lay(L.S);a_=m[...,3:]/255;im=im*(1-a_)+m[...,:3]
    return air(im,t,i,.13,40)
EYE=(785,455)
def s11(t,i,d):   # as if nothing happened
    at=.22;u=ez(t/d);im,M_=cam(bgplate('L',2),1.14-.05*u,990,530);pm=act(t,[(0,0,dict(turn=-.35,lean=-4,tilt=-3.,look=(-.8,-.5),brow=.3,hx=.0,lid='happy')),(.25,.30,dict(tilt=6.,lean=-9,hx=-.03)),(.95,.35,dict(tilt=-4.,lean=-3,turn=-.2))])
    pt=abs(math.sin(max(0,t-.3)*8.5))*(t<1.25);pi=act(t,[(0,0,dict(turn=-.30,tilt=-3.,look=(-.9,-.6),brow=.8,lean=0,hx=0.,bob=0.,lh=(-.17,.42),rh=(.17,.42))),(.60,.3,dict(tilt=3.,turn=-.38))])
    L0=Layer();cu(L0.c,INK,740,720+13*pt,1420,mouth='flat',sway=0,**pi);q=INK.P(INK.h(.34,.97));mx,my=1230,370+M.a['hc']*1560;hb=V((q.x()-mx)/1560,-(q.y()-my)/1560)+V(0,.060*(1-pt))
    L=Layer(M_);cu(L.c,M,1230,370,1560,mouth=say('m3',at,t,.6,'smile'),sway=.05*math.sin(t*6),lh=tuple(hb+V(.02,0)),lk='flat',la=200,rh=(.16,.42),**pm);im=L.put(im,s=1.5,shade=.66)
    L=Layer(M_);cu(L.c,INK,740,720+13*pt,1420,mouth='flat',lid=blink(t,(.5,),.98),pupil=.62,sway=.08*math.sin(t*17)*(t<1.3),squash=.02*pt,**pi);M.c=L.c;M.org=V(mx,my);M.hand(hb,(-.94,-.34+.16*pt),'flat',1,1.12);m=lay(L.S);im=shadowed(im,castshadow(m,60,30,.34,30));im=L.put(im,s=1.6,shade=.66);return air(im,t,i,.17,36)
def s12(t,i,d):   # where is the toast
    gone=.62;f,g=src('T2') if t<gone else src('T2','o');b=inked(f,g,BODY+[2,3,5,6,8,9,10,(7,)]+([(11,),(12,),(13,),(14,15,16)] if t<gone else [(11,),(12,13,14)]),4.4,1.06);l=labels(g);from rich import _io
    k=('t2m',t<gone)
    if k not in _io:_io[k]=front(l,e=(.06,-1.05,.985),g=(.04,-.03,.815),ln=40)
    e=t-gone;sh=0 if e<0 else 26*math.exp(-e*10);e2=t-1.62;j=0 if e2<0 else 10*math.exp(-e2*5);im,M_=cam(b,1.08+.05*ez(t/d),1010+6*t,540,sh*math.sin(e*70)+j*math.sin(e2*60),sh*math.cos(e*80)*.6);fm=cv2.warpAffine(_io[k],M_,(W,H),flags=cv2.INTER_LINEAR);pass
    p=act(t,[(0,0,dict(turn=.55,tilt=-3.,look=(.9,.6),brow=.2,lean=0,hx=0.,bob=0.)),(.72,.20,dict(turn=.20,tilt=6.,look=(.55,-1.),brow=.6)),(1.14,.30,dict(turn=-.50,tilt=-5.,look=(-1.,-.45),brow=1.1)),(1.64,.12,dict(lean=7,tilt=-9.,bob=.02))])
    L=Layer(M_);cu(L.c,INK,800,262,1010,mouth='flat' if t<1.2 else 'wob' if t<1.64 else 'teeth',lid=blink(t,(.66,1.18),1.),pupil=1. if t<1.2 else .6,sway=.05*math.sin(t*5)+(.2*math.sin(e2*18)*math.exp(-e2*4) if e2>0 else 0),lh=(-.19,.56),rh=(.19,.56),le=-1,re=1,sweat=() if t<1.35 else ((.80,.45-.3*(t-1.35)),),**p);im=L.put(im,mask=1-fm,s=1.15,shade=.64)
    L=Layer(M_);INK.c=L.c;gp=0 if e2<0 else 8*math.exp(-e2*4)   # holding on to the table
    for q,hx_ in((-1,622),(1,978)):o=INK.P(V(0,0));tp=5*abs(math.sin(t*9+q)) if .8<t<1.3 else 0;INK.hand(V((hx_+q*gp-o.x())/INK.k,-(508-tp-o.y())/INK.k),(0,-1),'relax' if e2<0 else 'fist',-q,1.05)
    m=lay(L.S);im=shadowed(im,castshadow(m,22,16,.40,9));im=L.put(im,s=.9,shade=.55)
    L=Layer(M_);c=L.c
    if 0<=e<.10:   # something pink went past very quickly
        for q in range(7):y=800+q*17;c.drawLine(300,y-250+q*8,1560,y+(q-3)*9,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=14-q,Color=C(('F0507A','FFF2DA','8E2638')[q%3],.85),StrokeCap=skia.Paint.kRound_Cap,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,3)))
    if e2>0:   # manners
        r=np.random.default_rng(5)
        for q in range(26):v=r.uniform(300,900);a=math.radians(r.uniform(-75,-5));x=190+v*math.cos(a)*e2;y=180+v*math.sin(a)*e2+900*e2*e2;s_=r.uniform(4,11);c.save();c.translate(x,y);c.rotate(r.uniform(0,360)+e2*500);c.drawRect(skia.Rect(-s_,-s_*.7,s_,s_*.7),skia.Paint(AntiAlias=True,Color=C(('C98A42','E8B868','A4622A')[q%3],min(1,max(0,2.2-e2*3.)))));c.restore()
        for q in range(5):u=min(1,e2/.5);c.drawCircle(190+(60+50*q)*u*1.6,175-(20+22*q)*u,(18+15*q)*(.4+u),skia.Paint(AntiAlias=True,Color=C('E8F2D0',.55*max(0,1-e2/.6)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8)))
    m=lay(L.S);a=m[...,3:]/255;im=im*(1-a)+m[...,:3];return air(im,t,i,.16,40)
ORDER=[('s1',2.52),('s2',2.0),('s3',2.2),('s4',1.12),('s5',1.0),('s6',2.56),('s7',1.80),('s8',1.92),('s9',1.36),('s10',2.08),('s11',1.56),('s12',2.44)]
VO=[('n1','s1',.22),('n2','s2',.72),('m1','s6',.36),('i1','s7',.14),('m2','s8',.16),('i2','s9',.30),('m3','s11',.22)]
def frame(n,i):t=i/FPS;d=dict(ORDER)[n];return finish_(globals()[n](t,i,d),i,t)
if __name__=='__main__':
    if sys.argv[1]=='-':
        for q in sys.argv[2:]:n,i=q.split(':');cv2.imwrite(f'mt/{n}_{int(i):03d}.jpg',frame(n,int(i)),[1,92])
    if sys.argv[1]=='run':
        import time;T=[(n,i) for n,d in ORDER for i in range(round(d*FPS))];a,b=int(sys.argv[2]),int(sys.argv[3]);D=sys.argv[4];os.makedirs(D,exist_ok=True)
        for q,(n,i) in enumerate(T):
            if (len(sys.argv)<6 or n in sys.argv[5].split(',')) and q%b==a:cv2.imwrite(f'{D}/{q:04d}.jpg',frame(n,i),[1,96])
        print('part',a,'done',flush=True)
