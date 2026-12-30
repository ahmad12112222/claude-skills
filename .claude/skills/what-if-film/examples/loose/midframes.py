"""Look frames for "Everyone forgets you at midnight".  midframes.py OUT SCALE names"""
import sys;sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2],'0']+sys.argv[3:]
from film3 import *
P=lambda x,y,**k:(lambda p,t:dict(p,x=x,y=y,**k))
def still(who,x,y,pose,mood,g=('relax','relax'),seed=1,**k):return Actor(who,[(0,pose)],[(0,mood)],((0,*g),),seed=seed,air=P(x,y,z=k.pop('z',0.)),**k)
def tint(im,a,c):return im*(1-a)+np.array(c)*a
def watch(im,s,p,r=46,hand=0.):
    q=s.px(p)
    def f(c):
        c.drawPath(spline([(q[0],q[1]-r),(q[0]-r*.5,q[1]-r*2.2),(q[0]+r*.2,q[1]-r*3.4)],False),strk(INK,9));c.drawPath(spline([(q[0],q[1]-r),(q[0]-r*.5,q[1]-r*2.2),(q[0]+r*.2,q[1]-r*3.4)],False),strk('F2C14E',4.5))
        for k,cl in((1.12,INK),(1.0,'F2C14E'),(.84,INK),(.79,'FFFDF2')):c.drawPath(ell(*q,r*k,r*k),fillp(cl))
        for i in range(12):a=i*math.pi/6;c.drawPath(ell(q[0]+r*.62*math.sin(a),q[1]-r*.62*math.cos(a),r*.05,r*.05),fillp(INK))
        c.drawLine(*q,q[0]-r*.02,q[1]-r*.42,strk(INK,r*.10));c.drawLine(*q,q[0]-r*.06,q[1]-r*.58,strk('E2364C',r*.06))
    im=over(im,f);yy,xx=np.mgrid[:H,:W]/SC;d=np.hypot(xx-q[0],yy-q[1]);return im+(np.exp(-(d/170)**2)*.35)[...,None]*np.array([1.,.8,.35])
F={}
def fr(n,t):
    def d(f):F[n]=(f,t);return f
    return d
@fr('1_door',.9)
def _():
    m=still('mara',.02,1.62,D(turn=-14,lx=-.30,ly=.0,lz=.06,rx=.075,ry=-.24,rz=.34,ht=6,hp=2,bend=2),D(n='worry',sweat=0,bya=.6),seed=3,z=.15);i=still('inky',-.78,.42,D(turn=118,lx=-.2,ly=-.18,lz=.12,rx=.26,ry=-.20,rz=.18,hp=-8),D(name='sad') if 0 else 'guilty',seed=5)
    return Shot('y_door',[m,i],lambda t:(1.45,880,560,-.8),seed=3,hk=.2,blur=0)
@fr('2_kitchen',.9)
def _():
    d=getset('y_kit').d;m=still('mara',.10,2.62,D(turn=18,ht=14,hp=22,bend=9,lx=-.16,ly=-.30,lz=.20,rx=.24,ry=-.34,rz=.16),D(n='think',ex=.6,ey=.9,sweat=0),seed=8)
    return Shot('y_kit',[m],lambda t:(1.72,1010,640,.6),seed=8,hk=.2,occ=5.45,post=lambda im,t,s:im)
@fr('3_handshake',.9)
def _():
    a=still('juno',-.52,1.0,D(turn=42,lx=-.30,ly=-.05,lz=.05,rx=.42,ry=-.30,rz=.36,bend=8,hr=-5),'laugh',('relax','fist'),seed=11);b=still('inky',.52,1.0,D(turn=-46,rx=.32,ry=-.02,rz=.05,lx=-.38,ly=-.30,lz=.32,bend=5),'smile',('fist','relax'),seed=12)
    def post(im,t,s):
        q=s.px((0,.92,1.17))
        def f(c):
            for i in range(9):an=i/9*6.283+.3;c.drawPath(taper([q+70*V(math.cos(an),math.sin(an)),q+(120+30*(i%2))*V(math.cos(an),math.sin(an))],[3,9]),fillp('FFFFFF'))
        return over(im,f)
    return Shot('y_wide',[a,b],lambda t:(2.55,960,690,1.2),post=post,seed=11,hk=.2)
@fr('4_vane',.9)
def _():
    v=still('vane',.80,4.24,D(turn=-80,bend=10,lean=-7,ht=-10,lx=-.42,ly=-.34,lz=.40,rx=.20,ry=-.30,rz=.30),'smirk',('open','fist'),seed=21);i=still('inky',.10,5.10,D(turn=-34,ht=18,hp=-10,shr=.03,lx=-.24,rx=.24),'sus',seed=22)
    def post(im,t,s):
        q=(955,672)
        def f(c):
            c.save();c.translate(*q);c.rotate(-12);b=skia.Rect.MakeLTRB(-56,-78,56,78);c.drawRoundRect(b,8,8,fillp('7A2838'));c.drawRoundRect(b,8,8,strk(INK,6));c.drawRect(skia.Rect.MakeLTRB(-56,-78,-40,78),fillp('4E1828'));c.drawRect(skia.Rect.MakeLTRB(-22,-46,38,-8),fillp('F6E9D2'));c.drawRect(skia.Rect.MakeLTRB(-22,-46,38,-8),strk(INK,3.5));[c.drawLine(-12,y,28,y,strk('2A2036',3.5)) for y in(-34,-22)];c.drawRect(skia.Rect.MakeLTRB(28,-78,38,78),fillp('E2B04A'));c.restore()
        return im
    return Shot('n_right',[v,i],lambda t:(1.72,960,585,-1.5),post=post,seed=21,hk=.2,L=(-.95,-.35,.6))
@fr('5_midnight',.9)
def _():
    v=still('vane',-1.06,6.72,D(turn=44,bend=16,hp=-10,lx=-.40,ly=-.40,lz=.46,rx=.42,ry=-.38,rz=.52,lt=20,rt=-20,hz=-.03),D(n='scared',mo=.9,grit=0,teeth=1),('open','open'),seed=31);i=still('inky',-.26,4.32,D(turn=22,lx=-.24,rx=.24,ht=-4,hp=2),'calm',seed=32)
    return Shot('n_left',[v,i],lambda t:(1.55,960,600,1.4),post=lambda im,t,s:im,seed=31,hk=.2,L=(.75,-.75,.62))
@fr('6_hands',.9)
def _():
    a=still('juno',0,0,D(turn=-6,hp=20,ht=4,lx=-.13,ly=-.36,lz=.30,rx=.13,ry=-.37,rz=.27,lf=20,rf=20),D(n='shock',ey=.8,mo=.4,lid=-.25),('open','open'),seed=41)
    return Shot('y_back',[a],lambda t:(2.75,960,640,-1.2),blur=8,seed=41,hk=.2,trk=0,par=.5)
if __name__=='__main__':
    for n in sys.argv[4:]:
        f,t=F[n];s=f();im=s.frame(0);im=s.frame(t);cv2.imwrite(f'{OUT}/{n}.png',(im[...,::-1]*255).astype(np.uint8));print(n,flush=True)
