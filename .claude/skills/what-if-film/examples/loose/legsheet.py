import sys;from legends2 import *
import cv2
LP={'slit':D(turn=-14,rx=.34,ry=-.26,rz=.16,lx=-.24,ly=-.30,lz=.30,hr=14,hp=8,ht=-6,bend=6),'crawler':D(z=-.62,turn=-24,bend=58,hp=-62,lx=-.46,rx=.44,ly=-.62,ry=-.36,lz=-.12,rz=-.14),'toilet':D(turn=10,hr=-14,hp=8,lx=-.16,rx=.16,ly=-.22,ry=-.22,lz=.16,rz=.16),'longneck':D(turn=-10,lx=-.16,rx=.26,ly=-.26,ry=-.24,lz=.16,rz=.40,hr=20,hp=12),'spider':D(z=.0,turn=-18,bend=14,lx=-.20,rx=.22,ly=-.38,ry=-.38,lz=.24,rz=.28,hr=-10,hp=6),'redcloak':D(turn=6,lx=-.40,rx=.40,ly=-.36,ry=-.36,lz=.34,rz=.44,hp=8,hr=6),'doll':D(turn=-8,hr=10,lx=-.13,rx=.12,ly=-.14,ry=-.10,lz=.08,rz=.02),'tall':D(turn=12,bend=12,hp=10,hr=12,lx=-.34,rx=.44,ly=-.40,ry=-.44,lz=-.22,rz=.40),'kappa':D(turn=-20,hz=-.10,bend=16,hp=-10,lx=-.50,rx=.52,ly=-.36,ry=-.40,lz=.26,rz=.40,lax=-.20,rax=.20),'eyes':D(turn=6,lx=-.36,rx=.36,ly=-.34,ry=-.34,lz=.42,rz=.42,hp=6,lt=90,rt=90),'mayor':D(turn=-8,rx=.42,ry=-.20,rz=.72,lx=-.24,lz=.06,le=.3),'mayor0':D(turn=-14,rx=.34,ry=-.36,rz=.34,lx=-.26,lz=.02,hp=4),'bones':D(turn=-12,bend=12,hp=8,hr=-6,lx=-.52,rx=.50,ly=-.30,ry=-.34,lz=.28,rz=.10,lax=-.17,rax=.17)}
GR=dict(slit=('claw','grip'),crawler=('claw','claw'),longneck=('relax','relax'),spider=('claw','claw'),redcloak=('open','open'),tall=('claw','relax'),kappa=('claw','claw'),eyes=('open','open'),bones=('claw','claw'),mayor=('relax','open'),mayor0=('relax','grip'),toilet=('open','open'))
def fig(n,k=1.,**o):
    if n=='kasa':return Kasa(turn=-14,lean=6,k=1.25,f=-.6).at(0)
    if n=='jizo':return Jizo(turn=-12).at(0)
    p=dict(LP[n],**o);return Actor(n,[(0,p)],[(0,'laugh' if n=='mayor' else 'calm')],((0,*GR.get(n,('relax','relax'))),),lively=0,seed=3,k=k).at(0.)
BG=np.array([116,122,190.])
def cell(g,F,w,h,m=.06,z=1.,cz=None,bg=BG):
    V=np.concatenate([q['v'] for q in F]);lo,hi=V.min(0),V.max(0);c=(lo+hi)/2;H_=max(hi[2]-lo[2],(hi[0]-lo[0])*h/w)*(1+m*2)/z;d=9.;lens=math.degrees(2*math.atan(H_/2/d));return c,d,lens
if __name__=='__main__':
    W_,H_=int(sys.argv[2]),int(sys.argv[3]);G=GL(W_,H_,1.5);T={};import time
    for n in sys.argv[1].split(','):
        t=time.time();F=fig(n);c,d,l=cell(G,F,W_,H_)
        foc=18/math.tan(math.radians(l)/2)*H_/W_   # lens in mm for a 36 mm wide picture
        if len(sys.argv)>4 and n not in('kasa','jizo'):
            c=np.array([0,0,0.]);a_=Actor(n,[(0,dict(LP[n],noprop=1) if n=='slit' else LP[n])],[(0,'laugh' if n=='mayor' else 'calm')],((0,*GR.get(n,('relax','relax'))),),lively=0,seed=3);F=a_.at(0.);R,h=a_.B.at['head'];c=h+R@A(0,0,.10)*1.;d,foc=3.,18/(.24/3.);fd=R@A(0,-1,0);e=c+(fd*.8+A(-.25,-.35,.05))*d/np.linalg.norm(fd*.8+A(-.25,-.35,.05));im=G.draw([F],e,c,foc,L=(-.62,-.70,.55),rim=.10);a=im[...,3:]/255.;cv2.imwrite(f'lg/{n}_f.png',np.uint8((im[...,:3]+(1-a)*BG).clip(0,255))[...,::-1]);continue
        im=G.draw([F],(c[0],c[1]-d,c[2]+.25),(c[0],c[1],c[2]),foc,L=(-.62,-.70,.55),rim=.10);a=im[...,3:]/255.;cv2.imwrite(f'lg/{n}.png',np.uint8((im[...,:3]+(1-a)*BG).clip(0,255))[...,::-1]);print(n,round(time.time()-t,1),flush=True)
