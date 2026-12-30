"""Brock's punch: a moving test of the "saved every hit" look.  punchfilm.py OUT SCALE STEP shots"""
from film3 import *;import subprocess
SH.clear();DU=dict(p1=2.6,p2=1.0,p3=1.85,p4=1.85,p5=.8,p6=.72,p7=1.15,p8=2.5,p9=1.15,pa=3.6)
P=lambda x,y:(lambda p,t:dict(p,x=x,y=y))
E_,F_=np.array([.69,-.72]),np.array([.72,.69]);pl=lambda s,d:np.array([-1.75,.15])+E_*s+F_*d   # the locker shots: s to the right of the picture, d away from it
IN=dict(sh=('2C2842','120E20'),tr=('4A4E66','282A44'));R2=('relax','relax');FF=('fist','fist')
HOLD=D(lx=-.10,ly=-.26,lz=.18,rx=.10,ry=-.26,rz=.18);UPS=D(lx=-.12,ly=-.24,lz=.40,rx=.12,ry=-.24,rz=.40)
def talk(k,a,b):   # mouth from the loudness of the real line
    f='vo/%s.mp3'%k;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//160;r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(3)/3,'same');r/=np.percentile(r,95)
    def g(t):
        i=int((a+t)*100)
        if t<0 or t>b-a or i>=len(r):return None
        e=r[i];return None if e<.08 else 'M' if e<.24 else 'AEOEAAOE'[int(t*10.5)%8]
    return g
E3_=lambda u:1-(1-min(1,max(0,u)))**3
def vig(im,k=.3):yy,xx=np.mgrid[:H,:W]/SC;d=np.hypot((xx-960)/1150,(yy-540)/760);return im*(1-k*np.clip(d-.35,0,1))[...,None]
def inky(K,F,G_=((0,*R2),),stage=1,k=.94,**o):return Actor('inky',K,F,G_,stage=stage,k=k,**IN,**o)
def paper(c,t,n=9,seed=2,t0=0.,x=(300,1700),y=-60):   # homework coming down
    r=np.random.default_rng(seed);q=t-t0
    if q<0:return
    for i in range(n):
        X=r.uniform(*x);v=r.uniform(260,520);ph=r.uniform(0,6);yy=y-r.uniform(0,500)+v*q*1.6+v*q;xx=X+90*math.sin(q*3.4+ph);a=r.uniform(-40,40)+35*math.sin(q*3.4+ph+1.2);z=r.uniform(30,52);w=max(.22,abs(math.cos(q*4+ph)));p=poly(np.array([(-z*.75,-z*w),(z*.75,-z*w),(z*.75,z*w),(-z*.75,z*w)])@rot(a).T+np.array([xx,yy]));c.drawPath(p,fillp('FBF8FF' if i%3 else 'F6E8B8'));c.drawPath(p,strk(INK,3.2))
@shot
def p1(T):   # they walk, everybody else gets out of the way
    ty=lambda y:max(.10+.05*(y%1.3),(3.0-y)/1.52-.92);A_=[]
    L=[('lulu',-1,.55,'scared',HOLD),('omari',-1,1.75,'worry',{}),('amal',-1,2.9,'shock',UPS),('priya',1,1.05,'scared',HOLD),('jay',1,2.2,'worry',UPS),('sven',1,3.3,'shock',{}),('kit',-1,4.3,'sus',{}),('bex',1,4.6,'sus',{})]
    for i,(n,sd,y,e,p1_) in enumerate(L):
        t0=ty(y);x0,x1=sd*(.78+.12*(i%3)),sd*(1.62+.10*(i%2))
        def air(p,t,t0=t0,x0=x0,x1=x1,y=y):u=min(1,max(0,(t-t0)/.24));u=u*u*(3-2*u);return dict(p,x=x0+(x1-x0)*u,y=y,z=.10*math.sin(math.pi*u))
        A_.append(Actor(n,[(0,D(turn=-sd*70+30*(i%2),lx=-.12,ly=-.25,lz=.26,rx=.12,ry=-.27,rz=.24,bend=3)),(t0-.16,D(turn=sd*10+180*(0),hp=-8,shr=.03,ht=sd*20,sq=.95),2.),(t0,D(sq=1.04,lx=-.34,rx=.34,lz=.34,rz=.34,ly=-.16,ry=-.16,lean=-sd*9),2.),(t0+.26,dict(D(turn=-sd*52,sq=.98,lean=sd*3,lx=-.34,rx=.34,lz=0.,rz=0.,ly=-.06,ry=-.06,ht=0),**p1_),1.4),(t0+.8,D(ht=-sd*16,hp=5))],[(0,['laugh','smile','calm'][i%3]),(t0-.16,'shock'),(t0+.5,e)],((0,*R2),(t0,'open','open'),(t0+.35,*R2)),seed=20+i,air=air))
    w=lambda o,s:(lambda t:D(ph=t*1.62+o,step=.40*s));go=lambda x,y0:(lambda p,t:dict(p,x=x+.03*math.sin(t*5),y=y0-1.52*t))
    b=Actor('brock',[(0,D(turn=2,hp=5,lean=0,shr=.02)),(.9,D(hr=6,ht=-14),1.4),(1.6,D(hr=-4,ht=6,hp=8),1.4)],[(0,'smirk'),(1.55,D(n='smirk',bya=.8))],((0,*FF),),seed=1,walk=w(0,1.),air=go(0,3.0));d=Actor('dex',[(0,D(turn=6)),(.5,D(ht=34,hp=-10,bend=-5),1.8),(1.15,D(ht=-20,hp=2,bend=6),1.8)],[(0,'smirk'),(.45,'laugh'),(1.5,'smirk'),(1.9,'laugh')],((0,*R2),),seed=2,walk=w(.32,.98),air=go(-.80,3.75));g=Actor('gia',[(0,D(turn=-8,hr=5)),(1.0,D(ht=-26,hr=-5),1.5),(1.9,D(ht=8))],[(0,'sus')],((0,*R2),),seed=3,walk=w(.6,.95),air=go(.82,3.65))
    return Shot('h_wide',A_+[g,d,b],lambda t:lerp([(0,1.75,955,520,2.2),(1.15,1.50,960,540,-.6),(2.0,1.22,960,560,-1.8),(T,1.55,960,470,-3.)])(t),seed=1,hk=1.4,post=lambda im,t,s:vig(im,.25))
@shot
def p2(T):   # the shadow gets to him first
    a=inky([(0,D(turn=62,hp=8,rx=.12,ry=-.36,rz=.42,bend=6)),(.34,D(sq=1.05,shr=.04,hp=-4),2.),(.50,D(turn=-40,hp=-20,ht=0,sq=.96,bend=-7,lx=-.10,ly=-.22,lz=.24,rx=.10,ry=-.24,rz=.24),1.7),(.80,D(hp=-26,hr=5))],[(0,'smile'),(.32,'shock'),(.62,'worry')],((0,'relax','open'),(.5,'claw','claw')),seed=4,air=P(*pl(.05,4.7)))
    def post(im,t,s):u=E3_((t-.22)/.22);xx=np.mgrid[:H,:W][1]/SC;m=np.clip((u*2350-150-xx)/90,0,1)[...,None];return vig(im*(1-m*np.array([.50,.48,.34])),.3)
    return Shot('h_lock',[a],lambda t:lerp([(0,2.5,960,560,1.5),(.35,2.6,960,560,1.),(.55,3.0,960,545,-2.),(T,3.15,960,540,-2.6)])(t),seed=2,hk=1.3,trk=0,post=post)
@shot
def p3(T):   # That's my locker
    a=Actor('brock',[(0,D(turn=-46,hp=2,lean=0)),(.10,D(bend=15,hp=12,shr=.03),1.7),(.52,D(rx=.62,ry=-.10,rz=.40,rf=-5,hr=7,ht=-10),1.8),(.92,D(bend=20,hr=-6,ht=8,rx=.30,ry=-.10,rz=.16),1.5)],[(0,'smirk'),(.12,D(n='smirk',ba=12)),(.95,'smirk')],((0,*FF),(.42,'fist','point'),(.95,*FF)),seed=5,talk=[(.0,talk('brock',0,2.5))],air=P(*pl(.0,4.2)))
    return Shot('h_lock',[a],lambda t:(*pn(t,(2.35,960,585),(2.75,960,560),2.2),3.5-1.2*t),blur=6,seed=3,par=.5,hk=1.4,trk=0,post=lambda im,t,s:vig(im,.35))
@shot
def p4(T):   # It's got my name on it
    a=inky([(0,D(turn=-40,hp=-20,shr=.05,sq=.95,lx=-.10,ly=-.22,lz=.24,rx=.10,ry=-.24,rz=.24)),(.22,D(sq=.92,hp=-6,ht=22),1.6),(.46,D(sq=1.03,ht=-6,hp=-16,shr=.02,rx=.40,ry=.02,rz=.46,rf=-10,lx=-.28,lz=.02,ly=-.08,lean=4),1.9),(1.10,D(hr=-8,ht=8,rx=.34,rz=.40),1.5),(1.45,D(rx=.26,rz=.05,ry=-.10,sq=1.,hr=4),1.4)],[(0,'scared'),(.20,'worry'),(.44,'sus'),(1.5,'worry')],((0,'claw','claw'),(.42,'relax','point'),(1.42,*R2)),seed=6,talk=[(.10,talk('inky',.12,1.75))],air=P(*pl(.0,4.6)))
    return Shot('h_lock',[a],lambda t:(*pn(t,(2.55,960,560),(2.95,960,545),1.6),-2+1.6*t),blur=5,seed=4,par=.45,hk=1.4,trk=0,post=lambda im,t,s:vig(im,.3))
class Swap:   # one body until t0, another after it
    def __init__(s,a,b,t0,pop=0.):s.a,s.b2,s.t0,s.pop=a,b,t0,pop;s.on=a;s.b=a.b;s.ink=a.ink;s.k=a.k;s.B=a.B;s.k2=b.k
    def at(s,t):
        x=s.a.at(t);u=t-s.t0;s.b2.k=s.k2*(1+s.pop*math.exp(-max(0,u)*9)*math.cos(max(0,u)*34));y=s.b2.at(t);s.on=s.b2 if u>=0 else s.a;s.B=s.on.B;return y if u>=0 else x
@shot
def p5(T):   # nobody has ever answered back
    d=Actor('dex',[(0,D(turn=-30,hp=-10,bend=-5)),(.24,D(hp=6,bend=5,sq=.97,ht=18),2.4),(.52,D(ht=-22,shr=.04),2.)],[(0,'laugh'),(.20,'shock'),(.55,'worry')],seed=7,air=P(*pl(-.42,4.55)));g=Swap(Actor('gia',[(0,D(turn=-60,hr=4)),(.24,D(hp=-10,sq=1.03,shr=.04),2.4),(.50,D(ht=24,hr=-6),1.8)],[(0,'sus'),(.22,'shock')],seed=8,air=P(*pl(.42,4.5))),Actor('gia_pop',[(0,D(turn=-60,hr=4)),(.24,D(hp=-10,sq=1.03,shr=.04),2.4),(.50,D(ht=24,hr=-6),1.8)],[(0,'sus'),(.22,'shock')],seed=8,air=P(*pl(.42,4.5))),.22)
    def post(im,t,s):
        if .22<=t<.40:   # pop
            F9,hd=g.B.at['head'];q=s.px(hd+F9@A(0,-.15,.034));u=(t-.22)/.18
            def f(c):
                for i in range(9):an=i*.698;d_=V(math.cos(an),math.sin(an));c.drawPath(taper([q+d_*(50+90*u),q+d_*(95+150*u)],[3,9*(1-u)+2]),fillp('FF8AC0'))
            im=over(im,f)
        return vig(im,.3)
    return Shot('h_lock',[d,g],lambda t:lerp([(0,2.15,960,500,-2),(.24,2.3,960,500,-1),(T,2.5,960,500,2.)])(t),blur=5,seed=5,par=.5,hk=1.5,post=post)
@shot
def p6(T):   # the smile goes, the arm goes back
    a=Actor('brock',[(0,D(turn=6,bend=10,hp=8)),(.14,D(bend=2,hp=0,hr=7,ht=-8),2.),(.34,D(turn=34,tw=38,lt=-85,lx=-.40,ly=.34,lz=.44,rx=.26,ry=-.34,rz=.34,bend=-6,hp=6,lay=.20,ray=-.14,hz=-.03,lean=-6),2.2),(.60,D(tw=44,hz=-.05,bend=-9),1.2)],[(0,'smirk'),(.15,'stern'),(.34,'angry')],((0,*FF),),seed=9,air=P(*pl(-.10,4.35)))
    def post(im,t,s):return vig(over(im,lambda c:streaks(c,t,960,500,30,.35*E3_((t-.34)/.2),r0=680)) if t>.34 else im,.4)
    return Shot('h_lock',[a],lambda t:lerp([(0,2.6,960,560,-1),(.30,2.1,960,520,2),(T,1.85,960,520,5.)])(t),blur=4,seed=6,par=.5,hk=1.6,trk=0,post=post)
HT=.15   # when it lands
@shot
def p7(T):
    c0,c1=pl(-.10,4.72),pl(.95,4.66)
    def ia(p,t):
        u=min(1,max(0,(t-HT-.05)/.17));q=c0+(c1-c0)*u-E_*.10*math.sin(min(1,max(0,(t-HT-.24)/.35))*math.pi*.5);sl=min(1,max(0,(t-.62)/.4));return dict(p,x=q[0],y=q[1],z=.16*math.sin(math.pi*u)-.0*sl)
    b0=pl(-1.05,4.52)
    def ba(p,t):q=b0+E_*.30*E3_((t-.06)/.14);return dict(p,x=q[0],y=q[1])
    b=Actor('brock',[(0,D(turn=41,tw=40,lx=-.36,ly=.34,lz=.50,rx=.24,ry=-.32,rz=.34,bend=-6,lt=-85,lay=.12,ray=-.16)),(.08,D(tw=-26,bend=17,lx=.10,ly=-.50,lz=.28,rx=.40,ry=.10,rz=.22,hp=8,hr=-10,lean=0,lay=-.18,ray=.16),3.4),(.42,D(tw=-34,lx=.18,ly=-.34,lz=.28,bend=20),1.6),(.78,D(tw=-6,bend=8,lx=-.24,ly=-.20,lz=.26,hr=4),1.6)],[(0,'angry'),(.05,'shout'),(.5,'angry'),(.8,'smirk')],((0,*FF),),seed=10,air=ba)
    i=inky([(0,D(turn=-34,lx=-.14,ly=-.22,lz=.26,rx=.14,ry=-.24,rz=.26,shr=.04)),(.08,D(hp=-6,bend=-5),2.),(HT,D(hr=30,ht=34,hp=-8,lean=16,sq=.92,lx=-.42,ly=-.34,lz=.40,rx=.34,ry=-.36,rz=.44,lay=-.20,raz=.12,rap=-20),3.6),(HT+.24,D(lean=-6,hr=-16,ht=-6,sq=.88,lx=-.36,ly=-.10,lz=.30,rx=.36,ry=-.10,rz=.30,lay=0,raz=0,rap=0,bend=-6),3.),(HT+.50,D(sq=.96,lean=2,hr=10,bend=12,hp=16,lx=-.26,lz=.02,rx=.26,rz=.02),1.6)],[(0,'scared'),(HT,'hurt'),(HT+.62,'hurt')],((0,'claw','claw'),(HT,'open','open'),(HT+.55,*R2)),seed=11,air=ia)
    i.flow=lambda t:(E3_((t-HT)/.06)*1.12,.14*E3_((t-HT-.3)/.5),0.) if t>=HT else 0
    def post(im,t,s):
        F9,hd=i.B.at['head'];q=s.px(hd+F9@A(-.20,-.10,.15));u=t-HT
        if u<0:return over(im,lambda c:streaks(c,t,*q,40,.5,r0=560))
        if u<1.9/30:   # two black and white frames
            l=im.mean(-1);k=(l>.42).astype(np.float32);k=k if u<.9/30 else 1-k;m=np.repeat(k[...,None],3,-1)
            def f(c):
                cl='000000' if u<.9/30 else 'FFFFFF'
                for n in range(34):an=n/34*6.283+.07*(n%3);d_=V(math.cos(an),math.sin(an));c.drawPath(taper([q+d_*(170+70*(n%4)),q+d_*1900],[5,46 if n%2 else 20]),fillp(cl))
            return over(m,f)
        def f(c):
            if u<.24:
                k=E3_(u/.24)
                for n in range(20):an=n/20*6.283;d_=V(math.cos(an),math.sin(an));c.drawPath(taper([q+d_*(210+420*k),q+d_*(330+620*k+90*(n%3))],[2,12*(1-k)+1]),fillp('FFFFFF'))
            for n in range(15):   # ink spray
                an=-2.95+n*.10;v=700+260*((n*5)%4);z=(8+5*(n%3))*max(0,1-u*1.1);p=q0[0]+V(-70,-30)+V(math.cos(an)*v*u,math.sin(an)*v*u+900*u*u)
                if z>1:c.drawPath(ell(*p,z,z*1.15),fillp('241D38'))
            paper(c,t,7,3,HT+.30)
        if 'v' not in q0:q0['v']=q
        q0[0]=q0['v'];im=over(im,f);w=s.px((*c1,.05));im=dust(im,[(w[0]+(n-3)*46,w[1]-20,50+10*(n%3),(n-3)*230,-60-30*(n%2),HT+.21,.62) for n in range(7)],t,('E8DCEC','BFB0D8','8E7EB6'))
        return vig(im,.3)
    q0={}
    def cam(t):
        j=0 if t<HT else 26*math.exp(-(t-HT)*9)*math.sin(t*70)+(30*math.exp(-(t-HT-.22)*9)*math.sin(t*82) if t>HT+.22 else 0);z,x,y,r=lerp([(0,2.0,880,520,-5),(HT,2.35,930,500,-6),(HT+.10,1.75,980,520,3),(HT+.40,1.62,1090,540,2.),(T,1.95,1130,560,-1.)])(t);return z,x+j,y+j*.7,r+j*.05
    return Shot('h_lock',[b,i],cam,seed=7,hk=1.4,post=post)
@shot
def p8(T):   # it should hurt
    a=inky([(0,D(turn=-14,hp=14,hr=10,bend=10,shr=.03,lx=-.24,rx=.24)),(.34,D(hr=3,hp=6),1.1),(.62,D(ht=-12,hr=-6,hp=-6),1.6),(1.00,D(ht=-2,hr=9,hp=4,lx=-.33,ly=-.12,lz=.46,le=-.3),1.7),(1.50,D(ht=-12,hr=-5,hp=-4,lx=-.30,lz=.0,ly=-.08,le=0),1.6),(2.0,D(ht=-4,hr=4,hp=8),1.5)],[(0,'hurt'),(.36,'worry'),(.62,'shock'),(1.05,'sus'),(1.75,D(name='sus') if 0 else 'shock'),(2.1,'sus')],((0,*R2),(.95,'open','relax'),(1.6,*R2)),stage=1,seed=12,air=P(*pl(1.0,4.5)))
    a.flow=lambda t:(1.12*(1-E3_((t-.95)/.8)),min(1.,.14+max(0,t-.18)*.95+.03*math.sin(t*9)),max(0,min(1.,(t-1.15)/1.0)))
    def post(im,t,s):
        F9,hd=a.B.at['head'];q=s.px(hd+F9@A(-.13,-.17,.12));yy,xx=np.mgrid[:H,:W]/SC;k=(.10+.05*math.sin(t*11))*min(1,t*3)*np.exp(-(np.hypot(xx-q[0],yy-q[1])/210)**2);im=im*np.array([.90,.88,.98])+k[...,None]*np.array([.75,.55,1.]);return vig(over(im,lambda c:paper(c,t+.9,5,9,0.)),.4)
    return Shot('h_lock',[a],lambda t:lerp([(0,2.35,960,545,3),(.5,2.6,950,548,2),(1.2,2.85,950,545,-1.),(T,2.5,960,560,-2.4)])(t),blur=6,seed=8,par=.5,hk=1.2,trk=0,post=post)
@shot
def p9(T):   # into the arm, and the sleeve gets tight
    k0=.46;K=[(0,D(turn=-46,rx=.37,ry=-.13,rz=.20,rt=-60,hp=12,ht=14,lx=-.24)),(k0-.08,D(sq=.97),2.),(k0,D(sq=1.05,shr=.03,rx=.33,ry=-.13,rz=.42,hp=6),2.6),(k0+.22,D(sq=1.,shr=0),1.7)];F=[(0,'worry'),(k0,'shock'),(.95,'smile')];G_=((0,'relax','open'),(k0+.10,'relax','fist'))
    a=inky(K,F,G_,stage=1,seed=13,air=P(*pl(1.0,4.5)));b=inky(K,F,G_,stage=2,k=.99,seed=13,air=P(*pl(1.0,4.5)))
    w=Swap(a,b,k0,.07)
    def post(im,t,s):
        A9=[s.px(z) for z in s.acts[0].on.B.arms['r']];L=resamp(np.array([A9[0]+(A9[1]-A9[0])*.32,A9[1],A9[1]+(A9[2]-A9[1])*.86]),40);h_=min(1.,(t-.04)/.40);tl=max(0,min(1,(t-.34)/.34))
        def f(c):
            if h_-tl>.08:
                q=L[int(tl*39):max(int(tl*39)+3,int(h_*39))+1];q=q+np.stack([5*np.sin(np.arange(len(q))*.8+t*20)]*2,-1);c.drawPath(taper(q,[9,24,20,8]),fillp('241D38'));c.drawPath(spline(q[::2],False),strk('8E6AFF',11));c.drawPath(spline(q[::2],False),strk('E6DCFF',5))
            u=t-k0
            if 0<=u<.22:
                m=(A9[0]+A9[1])/2;k=u/.22
                for n in range(14):an=n/14*6.283;d_=V(math.cos(an),math.sin(an));c.drawPath(taper([m+d_*(150+190*k),m+d_*(230+260*k)],[2,11*(1-k)+1]),fillp('FFFFFF'))
        return vig(over(im,f),.3)
    def cam(t):j=16*math.exp(-(t-k0)*10)*math.sin(t*75) if t>k0 else 0;z,x,y,r=lerp([(0,2.55,1190,560,-3),(k0,2.8,1190,555,-2),(k0+.08,2.45,1180,548,2),(T,2.3,1170,545,1.)])(t);return z,x+j,y+j,r
    return Shot('h_lock',[w],cam,blur=5,seed=9,par=.3,hk=1.1,post=post)
@shot
def pa(T):   # hits don't break you
    b=Actor('brock',[(0,D(turn=30,bend=20,lx=.02,ly=-.26,lz=.22,rx=.06,ry=-.26,rz=.22,hp=16)),(.18,D(bend=-6,hp=-10,lx=-.18,ly=-.40,lz=.52,rx=.36,rz=.04,ry=.02),2.4),(.31,D(lz=.24,ly=-.46,bend=12,hp=14),3.4),(.44,D(lz=.54,ly=-.38,bend=0),3.4),(.57,D(lz=.24,ly=-.46,bend=14),3.4),(.70,D(lz=.48,bend=4),3.),(.88,D(lx=-.02,ly=-.25,lz=.20,rx=.05,ry=-.24,rz=.14,bend=22,hp=18,le=-.2),1.9),(1.30,D(bend=2,hp=-8,sq=1.03,ht=14,shr=.03),2.2),(1.9,D(bend=-9,hp=-2,lx=-.16,ly=-.24,lz=.32,rx=.16,ry=-.24,rz=.32),1.6),(2.6,D(ht=-12,hr=5))],[(0,'shock'),(.2,'angry'),(.75,'worry'),(1.30,'shock'),(2.0,'worry'),(2.7,'scared')],((0,'claw',R2[0]),(.16,'open',R2[0]),(.86,'fist','claw'),(1.85,'open','open')),seed=14,air=lambda p,t:(lambda q:dict(p,x=q[0],y=q[1]))(pl(-.92-.16*E3_((t-1.85)/.35),4.6)))
    i=inky([(0,D(turn=-30,bend=16,hp=18,sq=.95,lx=-.26,rx=.26)),(.62,D(bend=0,hp=-4,sq=1.05,shr=.02),1.7),(.90,D(sq=1.,rx=.18,ry=-.34,rz=.38,rt=-50,hp=10,ht=-14),1.7),(1.62,D(rz=.42,hr=6),1.6),(2.15,D(turn=-58,rx=.36,ry=-.06,rz=.02,hp=-6,ht=0,lx=-.36,hr=0,shr=-.01),1.8),(2.75,D(hr=7,hp=-10,ht=-8),1.5)],[(0,'calm'),(.88,'sus'),(1.55,'smile'),(2.2,'calm'),(2.72,'smile')],((0,*R2),(.86,'relax','open'),(1.30,'relax','fist'),(2.1,*FF)),stage=2,k=.99,seed=15,air=P(*pl(.55,4.55)))
    d=Actor('dex',[(0,D(turn=30,**UPS)),(1.35,D(sq=1.05,hp=-8),2.),(1.7,D(bend=-6,ht=24),1.6)],[(0,'worry'),(1.35,'shock')],((0,'relax','open'),),seed=16,air=P(*pl(-2.02,5.4)));g=Actor('gia_pop',[(0,D(turn=24)),(1.4,D(sq=1.04,hp=-6),2.),(1.8,D(ht=-20,hr=5),1.6)],[(0,'worry'),(1.4,'shock')],seed=17,air=P(*pl(-1.62,5.75)))
    return Shot('h_lock',[d,g,b,i],lambda t:lerp([(0,1.62,900,560,2.5),(.8,1.72,915,560,1),(1.30,1.80,930,555,-.5),(2.10,1.92,950,550,-1.6),(2.6,2.35,1055,535,-2.4),(T,2.55,1080,530,-3.)])(t),seed=10,hk=1.3,post=lambda im,t,s:vig(over(im,lambda c:paper(c,t+1.6,4,6,0.)),.3+.1*t/T))
if __name__=='__main__':
    for n in sys.argv[4:]:
        t0=time.time();T=DU[n];f=SH[n](T);N=round(T*FPS);m=0;k=max(1,STEP)
        for i in range(N):
            if STEP>1 and i%STEP:   # keep the springs honest while skipping pictures
                [a.at(i/FPS) for a in f.acts];continue
            im=f.frame(i/FPS);cv2.imwrite(f'{OUT}/{n}_{i:03d}.jpg',(im[...,::-1]*255).astype(np.uint8),[1,97]);m+=1
        print(n,m,round((time.time()-t0)/max(1,m),2),flush=True)
