"""THE KEEP.  A castle that got to its feet.  60 metres.  Faces -y.  Bones carry blocks, so it can lose any part of itself."""
from act import *
RX=lambda a:rx(a) ;RY=lambda a:ry(a);RZ=lambda a:rz(a)
class Keep:
    H=62.
    def __init__(s,seed=0):
        s.B={};s.J={};b=s.part
        # ---- hips: a stone base with a skirt of roof tiles
        q=b('hips',(0,0,27));q.box((0,0,27),(6.2,4.4,2.4),CR2);q.box((0,-4.7,26.6),(2.0,.5,2.6),SCA,tap=.8);q.box((0,-5.1,26.6),(1.1,.35,1.4),GLD_)
        for k in range(8):
            a=2*math.pi*(k+.5)/8;q.box((math.cos(a)*7.2,math.sin(a)*5.4,22.6),(2.5,.5,3.9),PLM if k%2 else PL2,yaw=math.degrees(a)+90,tap=.72);q.box((math.cos(a)*7.5,math.sin(a)*5.7,19.2),(2.3,.6,.5),GLD_,yaw=math.degrees(a)+90)
        q.ring((0,0,0),8,8.6,6.4,28.0,29.8,PLM,a0=math.pi/8,ri=.6,up=.7,sub=2,sq=.76)
        # ---- body: three storeys of keep, windows lit, a great door in the chest
        q=b('body',(0,0,29.4))
        for i,(w,d,z0,z1) in enumerate(((6.0,4.5,29.6,33.6),(7.4,5.3,34.6,39.4),(8.8,6.0,40.4,46.0))):
            n=4+i
            for f in(-1,1):
                for j in range(n):
                    for l in(0,1):x0=-w+2*w*(j+.5)/n;q.box((x0,f*(d-.55),z0+(z1-z0)*(l+.5)/2),(w/n*.985,.62,(z1-z0)/4*.97),CRM_ if (j+l+i)%4 else CR2)
                for j in range(3):
                    for l in(0,1):q.box((f*(w-.55),-d+2*d*(j+.5)/3,z0+(z1-z0)*(l+.5)/2),(.62,d/3*.985,(z1-z0)/4*.97),CRM_ if (j+l)%3 else CR2)
            q.box((0,0,(z0+z1)/2),(w-1.2,d-1.2,(z1-z0)/2),DRK)
            if i<2:
                q.ring((0,0,0),4,(w+3.2)*1.41,(w+.4)*1.41,z1-.1,z1+1.7,PLM if i else PL2,a0=math.pi/4,ri=.6,up=1.1,sub=3,sq=d/w)
                g=q.new()
                for j in(-2,-1,1,2):q.box((j*w*.33,-d-.10,z0+(z1-z0)*.52),(.42,.16,.85),WIN if (j+i)%2 else DRK,g)
        for f in(-1,1):   # doors of the heart
            for l in range(3):q.box((f*1.55,-6.75,41.3+1.45*l),(1.5,.42,.70),SCA);
            q.box((f*3.4,-6.7,42.8),(.42,.62,2.6),PLM)
        q.box((0,-6.75,45.7),(4.3,.75,.5),PLM);q.box((0,-7.2,42.8),(.42,.3,.42),GLD_)
        q.ring((0,0,0),4,11.6*1.41,7.4*1.41,46.0,48.6,PLM,a0=math.pi/4,ri=.5,up=1.5,sub=4,sq=.72)
        # ---- head: a helmet with a crescent, and one eye behind a slit
        q=b('head',(0,-1.0,49.0));q.ring((0,-1,0),8,2.2,2.0,47.6,50.2,DRK,ri=.2,a0=math.pi/8)
        q.ring((0,-1.2,0),8,3.3,3.6,50.0,54.2,CRM_,a0=math.pi/8,ri=.3);q.box((0,-4.35,52.25),(2.5,.42,.62),DRK);q.box((0,-4.62,52.25),(.95,.34,.52),EYE_);q.box((0,-4.7,50.75),(1.25,.45,.75),SCA,tap=1.25)
        for j in(-1,0,1):q.box((j*.75,-5.15,50.6),(.12,.12,.55),DRK)
        q.ring((0,-1.2,0),8,5.6,3.7,53.4,55.2,PLM,a0=math.pi/8,ri=.55,up=.5,sub=2);q.ring((0,-1.2,0),8,3.8,1.2,55.2,58.4,PL2,a0=math.pi/8,ri=.2);q.ring((0,-1.2,0),8,1.0,.15,58.4,60.6,GLD_,ri=.1)
        for f in(-1,1):   # crescent
            L=[(1.0,54.6),(3.4,55.9),(5.2,58.6),(5.9,62.6)]
            for i in range(3):
                (x0,z0),(x1,z1)=L[i],L[i+1];w0,w1=.95-.27*i,.95-.27*(i+1);dx,dz=x1-x0,z1-z0;m=math.hypot(dx,dz);nx,nz=-dz/m,dx/m;Q=[(f*(x0+nx*w0),-4.9,z0+nz*w0),(f*(x0-nx*w0),-4.9,z0-nz*w0),(f*(x0-nx*w0),-4.3,z0-nz*w0),(f*(x0+nx*w0),-4.3,z0+nz*w0),(f*(x1+nx*w1),-4.9,z1+nz*w1),(f*(x1-nx*w1),-4.9,z1-nz*w1),(f*(x1-nx*w1),-4.3,z1-nz*w1),(f*(x1+nx*w1),-4.3,z1+nz*w1)];q.add([Q],GLD_)
        # ---- arms: shoulders are roofs, forearms are towers
        for n,f in(('l',-1),('r',1)):
            sx=f*12.2;q=b(n+'ua',(sx,0,44.4));q.ring((sx,0,0),8,3.1,2.8,34.2,44.6,CR2,a0=math.pi/8,ri=.3)
            for i,(R,z) in enumerate(((6.9,41.6),(6.1,43.7),(5.0,45.8))):q.ring((sx+f*.6,0,0),4,R*1.35,R*.80,z,z+2.0,(PLM,PL2,PLM)[i],a0=math.pi/4,ri=.5,up=1.0,sub=2,sq=.86)
            q.ring((sx+f*.6,0,0),4,2.2,.3,47.8,50.6,GLD_,a0=math.pi/4,ri=.1);q.ring((sx,0,0),8,3.5,3.5,34.0,35.6,PLM,a0=math.pi/8,ri=.3)
            q=b(n+'fa',(sx,0,34.0))
            for i in range(4):r0,r1=2.7+.42*i,2.7+.42*(i+1);q.ring((sx,0,0),8,r1,r0,31.4-2.6*i,34.0-2.6*i,CRM_ if i%2 else CR2,a0=math.pi/8,ri=.3)
            for i in(0,2):q.ring((sx,0,0),8,4.6+.7*i,3.1+.5*i,30.6-2.9*i,32.0-2.9*i,PLM,a0=math.pi/8,ri=.6,up=.5,sub=2)
            q.ring((sx,0,0),8,4.75,4.75,23.0,23.8,SCA,a0=math.pi/8,ri=.02)
            q=b(n+'ha',(sx,0,23.0));q.box((sx,0,20.7),(1.55,2.9,2.3),CRM_,tap=.92)
            for j in range(4):q.box((sx,-2.25+1.5*j,17.6),(1.35,.68,1.35),CR2);q.box((sx,-2.25+1.5*j,17.6),(1.42,.72,.35),PLM)
            for j in range(4):q.add_(n+'f1',(sx,-2.25+1.5*j,16.2)) if 0 else None
            q=b(n+'fi',(sx-f*.2,0,16.3))
            for j in range(4):q.box((sx,-2.25+1.5*j,14.9),(1.5,.66,1.45),CRM_,tap=.96)
            q=b(n+'th',(sx-f*1.0,-2.4,21.6));q.box((sx-f*1.9,-2.9,19.9),(1.2,.85,1.9),CRM_,tap=1.);q.box((sx-f*2.5,-2.9,17.4),(1.0,.75,1.1),CR2)
            # ---- legs
            lx=f*4.6;q=b(n+'tl',(lx,0,25.6));q.ring((lx,0,0),8,3.7,3.3,14.4,25.4,CR2,a0=math.pi/8,ri=.3)
            for i in(0,1):q.box((lx,-3.5,22.6-4.4*i),(2.6,.5,2.1),PLM if i else PL2,tap=1.12)
            q=b(n+'sl',(lx,0,14.2));q.box((lx,-3.6,14.2),(2.3,.9,1.7),SCA,tap=.7);q.ring((lx,0,0),8,4.7,3.5,2.0,13.4,CRM_,a0=math.pi/8,ri=.3);q.ring((lx,0,0),8,5.7,4.4,5.0,6.6,PLM,a0=math.pi/8,ri=.6,up=.4,sub=2);q.box((lx,-1.2,-.2),(4.0,6.2,2.2),CR2,tap=.84);q.box((lx,-6.4,-.6),(3.4,1.4,1.7),PLM,tap=.8)
        q=b('sword',(0,0,0));q.box((0,0,-3.2),(.62,.62,4.2),SCA);q.box((0,0,-7.6),(1.1,1.1,.7),GLD_);q.box((0,0,1.6),(1.0,3.6,.55),GLD_)
        for i in range(9):w0=2.3-.03*i;q.add([[(-.42,-w0,2.1+5.2*i),(.42,-w0,2.1+5.2*i),(.42,w0,2.1+5.2*i),(-.42,w0,2.1+5.2*i),(-.40,-w0,7.25+5.2*i),(.40,-w0,7.25+5.2*i),(.40,w0,7.25+5.2*i),(-.40,w0,7.25+5.2*i)]],CRM_ if i%3 else CR2)
        q.add([[(-.40,-2.03,48.9),(.40,-2.03,48.9),(.40,2.03,48.9),(-.40,2.03,48.9),(-.1,1.7,55.4),(.1,1.7,55.4),(.1,2.03,55.4),(-.1,2.03,55.4)]],CRM_)
        for k in s.B:s.B[k].done()
    PAR=dict(hips=None,body='hips',head='body',lua='body',rua='body',lfa='lua',rfa='rua',lha='lfa',rha='rfa',lfi='lha',rfi='rha',lth='lha',rth='rha',ltl='hips',rtl='hips',lsl='ltl',rsl='rtl')
    def part(s,n,j):s.B[n]=Blk();s.J[n]=np.array(j,float);return s.B[n]
    def pose(s,p,sword=None):
        """p: dict(o=(x,y,z), turn, and per bone (pitch,roll,yaw) ; la/ra=(target,pole) aims a palm at a point"""
        M={};R0=RZ(p.get('turn',0));o=np.array(p.get('o',(0,0,0)),float);k=p.get('k',1.)
        def ang(n):a=p.get(n,(0,0,0));return RZ(a[2])@RY(a[1])@RX(a[0])
        for n,q in s.PAR.items():
            if q is None:M[n]=(R0@ang(n),o+R0@(s.J[n]*k+np.array(p.get('hipo',(0,0,0)),float)));continue
            Rp,op=M[q];M[n]=(Rp@ang(n),op+Rp@((s.J[n]-s.J[q])*k))
        for h in'lr':
            if p.get(h+'a') is not None:   # reach: shoulder, elbow, wrist
                T,pol=[np.array(z,float) for z in p[h+'a'][:2]];S=M[h+'ua'][1];a=(s.J[h+'ua'][2]-s.J[h+'fa'][2])*k;b=(s.J[h+'fa'][2]-s.J[h+'ha'][2])*k;E,_,kk=ik3(S,T,a,b,pol);f=lambda d,u:(lambda z,y:np.stack([np.cross(y,z),y,z],1))(-d/np.linalg.norm(d),(lambda v:v/np.linalg.norm(v))(u-d*(u@d)/(d@d)))
                up=np.array(p[h+'a'][3] if len(p[h+'a'])>3 else (0,1.,.01),float);M[h+'ua']=(f(E-S,up),S);M[h+'fa']=(f(T-E,up),E);Rh=np.array(p[h+'a'][2],float) if len(p[h+'a'])>2 and p[h+'a'][2] is not None else M[h+'fa'][0];M[h+'ha']=(Rh,T)
                for q in('fi','th'):M[h+q]=(Rh@ang(h+q),T+Rh@((s.J[h+q]-s.J[h+'ha'])*k))
        if sword is not None:M['sword']=sword
        s.M=M;s.k=k;return M
    def place(s,n):   # block matrices of one part in the world
        R,o=s.M[n];b=s.B[n];return np.repeat(R[None],b.N,0),(b.C-s.J[n])*s.k@R.T+o
    def meshes(s,fx=None,hide=()):   # fx(name,C_world,R,T)->(R,T,loose,keep) to break it
        out=[]
        for n in s.M:
            if n in hide:continue
            R,T=s.place(n);own=keep=None
            if fx:
                z=fx(n,T.copy(),R,T)
                if z:R,T,own,keep=z
            out.append(s.B[n].mesh(R,T,keep,own,s.k))
        return out
    def at(s,n,p):R,o=s.M[n];return o+R@((np.array(p,float)-s.J[n])*s.k)   # a rest-pose point, wherever it is now
STAND=dict(lua=(0,6,0),rua=(0,-6,0),lfa=(-14,0,0),rfa=(-14,0,0),lfi=(-14,0,0),rfi=(-14,0,0),ltl=(-4,5,0),rtl=(4,-5,0))
if __name__=='__main__':
    K_=Keep();print('blocks',sum(b.N for b in K_.B.values()))
    def bl(t):K_.pose(dict(STAND,o=(0,60,0),turn=18 if t<1 else -35,ra=((-4,24,34) if t<1 else (6,30,30),(1,0,-.4)),body=(8,0,6),head=(10,0,-10)),sword=(RZ(20)@RX(74),np.array((-4,24,34.)) if t<1 else np.array((6,30,30.))));return K_.meshes()
    f=ACam('W_mizuto',[],lambda t:((-6,-26,3.),(0,60,33),22,-4) if t<1 else ((-20,6,30),(0,60,46),30,3),blocks=bl,box=(0,60,190),hk=0.);I=[f.frame(t) for t in(0.,1.)]
    cv2.imwrite('z.png',(np.clip(np.vstack(I),0,1)[...,::-1]*255).astype(np.uint8))
