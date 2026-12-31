"""Channel picture: Inky, close up, glossy.   pfp.py OUT 2 1 names"""
from part3 import *
import skia
LOOK=dict(
 red=dict(face='smirk',ht=-14,hr=7,turn=16,hp=-3,bg=('FF5A4A','C81438','4A0626'),ring='FFE2B0',rim=(1.,.62,.45),glow='FFB870'),
 night=dict(face='grin',ht=12,hr=-6,turn=-14,hp=-4,bg=('8A6AFF','4A22C8','12083A'),ring='D8ECFF',rim=(.62,.80,1.),glow='9AC8FF'),
 gold=dict(face='smirk',ht=0,hr=-5,turn=0,hp=2,bg=('FFE46A','FFA21E','C84408'),ring='FFFBE0',rim=(1.,.90,.60),glow='FFFFFF'),
 teal=dict(face='angry',ht=-10,hr=5,turn=12,hp=8,bg=('5AF0DC','0E9AA8','04304A'),ring='F0FFF8',rim=(.65,1.,.95),glow='C8FFF4'))
h3=lambda c:np.array(c4_(c),np.float32)
def go(n):
    L=LOOK[n];a=kid([(0,D(turn=L['turn'],ht=L['ht'],hr=L['hr'],hp=L['hp'],lx=-.20,rx=.20,ly=.0,ry=.0,lz=.0,rz=.0,shr=.02))],[(0,L['face'])],((0,'fist','fist'),),seed=900,air=lambda p,t:dict(p,x=0,y=0,z=0),lively=0.)
    a.at(0.);h=np.asarray(a.B.at['head'][1]);R=a.b['R']*a.k;F_=np.asarray(a.B.at['head'][0]);c0=h+F_@A(0,0,R*.96);print(n,'head',h.round(2),'R',round(R,3))
    got={}
    def post(im,t,s):
        al=np.clip(s.a,0,1).astype(np.float32);al=al if al.ndim==3 else al[...,None];al=al[...,:1];yy,xx=np.mgrid[:H,:W].astype(np.float32);cx,cy=W/2,H/2;d=np.hypot(xx-cx,yy-cy)/(H/2);an=np.arctan2(yy-cy,xx-cx);a0,a1,a2=[h3(q) for q in L['bg']]
        k=np.clip(d/1.05,0,1)[...,None];g=np.where(k<.5,a0*(1-k*2)+a1*k*2,a1*(2-k*2)+a2*(k*2-1));ry_=(np.sin(an*18)>0)[...,None]*np.clip((d-.30)/.5,0,1)[...,None];g=g*(1+.10*ry_)
        g=g;g=g+h3(L['glow'])*np.exp(-(d/.55)**2)[...,None]*.42
        u=SC*2;dt=(yy%(26*u)-13*u)**2+(((xx+13*u*((yy//(26*u))%2))%(26*u))-13*u)**2;g=g*(1-.16*(dt<(np.clip((d-.55)*15,0,9)*u)**2)[...,None])   # printed dots toward the edge
        f=al[...,0];r1=int(13*SC*2)|1;st=cv2.dilate(f,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r1,r1)));st=cv2.GaussianBlur(st,(0,0),1.2*SC)[...,None];gl=cv2.GaussianBlur(cv2.dilate(f,np.ones((3,3))),(0,0),46*SC)[...,None];g=g+h3(L['glow'])*gl*.55;sh=cv2.GaussianBlur(cv2.warpAffine(st[...,0],np.float32([[1,0,int(10*SC)],[0,1,int(16*SC)]]),(W,H)),(0,0),12*SC)[...,None];g=g*(1-.40*sh);g=g*(1-st)+np.array([1,1,1.],np.float32)*st
        lu=im.mean(-1,keepdims=True);im=np.where(lu<.42,im*(.42+.58*np.clip(lu/.42,0,1)),im);im=np.clip((im-.5)*1.06+.52,0,1)   # deep ink, clean white
        q0,z0=pj(s,c0);e0=pj(s,c0+A(R*.97,0,0))[0];r0=float(np.hypot(e0[0]-q0[0],e0[1]-q0[1]))*W/1920;X0,Y0=q0[0]*W/1920,q0[1]*H/1080;hd=np.hypot(xx-X0,yy-Y0)/r0
        ot=np.clip((hd-1.0)/.02,0,1)[...,None];dk=np.clip((.50-im.mean(-1,keepdims=True))/.15,0,1);im=im*(1-.42*ot*dk)
        l2=im.mean(-1);ins=np.clip((.86-hd)/.05,0,1);ft=np.clip((.80-l2)/.16,0,1)*ins;im=im*(1-ft[...,None]*.90*(1-.55*np.clip((im[...,:1]-im[...,1:2]-.10)*6,0,1)))   # eyes, brows, mouth: real black
        dx,dy=(xx-X0)/r0,(yy-Y0)/r0;lt=np.clip(1-np.hypot(dx-.34,dy+.42)/1.35,0,1);hm=np.clip((1.0-hd)/.03,0,1)*(im.mean(-1)>.55);tone=np.stack([.80+.20*lt,.80+.20*lt,.90+.10*lt],-1).astype(np.float32);im=im*(1-hm[...,None])+im*tone*hm[...,None]   # china, not paper
        b_=np.clip((hd-.72)/.26,0,1)*(hd<.985)*np.clip((-dx*.55+dy*.83)*1.6-.2,0,1);im=im*(1-.62*b_[...,None])+h3(L['bg'][0])*b_[...,None]*.80   # the background shining back into him
        o=g*(1-al)+im*al
        def hi(c):   # the shine: a broad window of light, its little brother, and a thin edge on the far side
            q,z=pj(s,c0);r=R*1200/ z*s.l/22.5
            P=pj(s,c0+A(R,0,0))[0];r=float(np.hypot(*(np.array([P[0],P[1]])-np.array([q[0],q[1]]))));X,Y=q[0],q[1]
            arc=lambda a,b,k,m=26:[V(X+r*k*math.cos(math.radians(t_)),Y+r*k*math.sin(math.radians(t_))) for t_ in np.linspace(a,b,m)]
            c.drawPath(taper(arc(290,336,.835),[1,r*.07,r*.105,r*.08,1]),fillp('FFFFFF',1.));c.drawPath(ell(X+r*.835*math.cos(math.radians(349)),Y+r*.835*math.sin(math.radians(349)),r*.040,r*.048),fillp('FFFFFF',1.))
            c.drawPath(taper(arc(108,172,.915),[1,r*.022,r*.040,r*.022,1]),fillp('FFFFFF',.80))
        o=over(o.astype(np.float32),hi);got['im']=o;return o
    f=LCam('W_spike',[a],lambda t:(c0*A(1,0,1)*0+A(c0[0]*.6-.012,c0[1]-2.3,c0[2]+.03),A(c0[0]*.6-.012,c0[1],c0[2]+.045),51.,0),key=lambda t:(tuple(c0+A(.75,-2.6,1.55)),tuple(c0),30,12,(.95,.93,.92)),post=post,seed=900,hk=0.,rim=.19);im=f.frame(0.);im=got['im'];return np.clip(im,0,1)
if __name__=='__main__':
    for n in sys.argv[4:]:
        im=go(n);w=(W-H)//2;q=(im[:,w:w+H,::-1]*255).astype(np.uint8);cv2.imwrite(f'{OUT}/pfp_{n}.png',q);print(q.shape)
