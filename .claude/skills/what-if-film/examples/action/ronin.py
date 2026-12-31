"""THE STRONGEST SAMURAI.  Same bones as the castle, man-sized: about 2.9 metres to the horns.  Faces -y.
Clues, if you look: the black ink tail from his helmet ends in a heavy drop, and there is a small x under the crack in the mask."""
from inkworld import *
import keep as _kp
LAC,LA2,BON,BRS,CLO,CL2,MSK,INK_,GLW,STL=('2A2236',0.),('3B3049',0.),('E9DAC0',0.),('B99A63',0.),('332A44',0.),('463A58',0.),('F7EEDC',-.1),('120C1C',-.1),('FFE9B8',3.),('E3DCCF',0.)
class Ronin(_kp.Keep):
    def __init__(s,seed=0):
        s.B={};s.J={};b=s.part;pi=math.pi;r=np.random.default_rng(5)
        def plates(q,n,R,z,h,w,col,sq=1.,tilt=0.,skip=lambda a:False,rows=3,fl=.10):   # hanging lacquer plates, laced in rows
            for i in range(n):
                a=2*pi*(i+.5)/n
                if skip(a):continue
                for j in range(rows):
                    rr=R*(1+fl*j);c=(math.cos(a)*rr,math.sin(a)*rr*sq,z-h*(j+.5)/rows*2);q.box(c,(w*(1+.05*j),.42,h/rows*.94),col if (i+j)%2 else LA2,yaw=math.degrees(a)+90,tap=.95);q.box((c[0]*1.03,c[1]*1.05,c[2]-h/rows*.86),(w*(1+.05*j)*.98,.40,.17),BON,yaw=math.degrees(a)+90)
        q=b('hips',(0,0,27));q.ring((0,0,0),10,4.3,4.2,23.,27.5,CLO,ri=.2,sq=.80);q.ring((0,0,0),10,4.9,4.9,26.2,28.9,BON,ri=.6,sq=.82);q.ring((0,0,0),10,5.05,5.05,27.2,27.9,LAC,ri=.8,sq=.82)
        plates(q,9,5.2,26.6,4.4,1.72,LAC,.86);q.box((.6,-4.9,25.6),(1.5,.45,.75),BON,yaw=8);q.box((-.5,-5.0,22.6),(.42,.22,2.7),BON,yaw=4,tap=.7);q.box((1.5,-5.0,22.9),(.42,.22,2.4),BON,yaw=-6,tap=.7)
        q=b('body',(0,0,29.4))
        for j in range(6):
            z0=28.9+2.62*j;R0=4.7+.36*j;q.ring((0,0,0),12,R0,R0+.34,z0,z0+2.35,LAC if j%2 else LA2,ri=.62,sq=.74);q.ring((0,0,0),12,R0+.42,R0+.46,z0+2.22,z0+2.62,BON,ri=.90,sq=.74)
        q.ring((0,0,0),12,6.9,4.0,44.6,46.6,LAC,ri=.5,sq=.72);q.ring((0,0,0),10,3.2,2.7,46.2,48.8,CLO,ri=.3,sq=.85)
        for f in(-1,1):q.box((f*4.4,-.4,45.9),(1.1,4.2,.55),BRS,tap=.8);q.box((f*2.6,-4.75,42.2),(.34,.3,1.3),BON,yaw=f*10)
        q.box((0,-5.05,37.8),(1.5,.34,1.5),BRS,tap=.8);q.box((0,-5.35,37.8),(.62,.2,.62),LAC)
        for k,(x,z,w,ro) in enumerate(((3.1,40.4,3.4,38),(-2.6,34.2,2.6,-30))):   # old cuts across the breastplate
            for i in range(5):q.box((x-(i-2)*w*.24*math.cos(math.radians(ro)),-5.02-.10*(2-abs(i-2))-(0.35 if z>38 else -.12),z+(i-2)*w*.24*math.sin(math.radians(ro))),(w*.13,.16,.13),BON)
        q=b('head',(0,-.6,48.4));C=np.array([0,-.9,51.6])
        q.ring((0,-.9,0),12,2.9,3.6,47.8,50.2,INK_,ri=.1);q.ring((0,-.9,0),12,3.6,3.7,50.2,53.6,INK_,ri=.1)
        def face(P,y0,y1,col):   # a slab shaped by its front outline (4 corners x,z), wrapped back at the sides
            g=lambda x,y:-.9-math.sqrt(max(0,(y)**2-(x*.92)**2));Q=[(x,g(x,y1),z) for x,z in P]+[(x,g(x,y0),z) for x,z in P];q.add([Q],col)
        G=q.new()
        for x0,x1 in((-3.0,-1.9),(-1.9,-.8),(-.8,.8),(.8,1.9),(1.9,3.0)):   # the mask, cheek to cheek, chin drawn in
            lo=lambda x:47.3+.16*abs(x)**2.0;hi=54.1;face([(x0,lo(x0)),(x1,lo(x1)),(x1,hi),(x0,hi)],4.15,3.5,MSK)
        for f in(-1,1):   # half-lidded eyes, a frown cut above them
            face([(f*.75,51.05),(f*2.35,51.35),(f*2.35,51.95),(f*.75,51.75)],4.28,4.0,INK_);face([(f*1.15,51.22),(f*1.75,51.33),(f*1.75,51.66),(f*1.15,51.60)],4.36,4.2,GLW);face([(f*.55,52.05),(f*2.65,52.95),(f*2.65,53.45),(f*.55,52.55)],4.30,4.0,INK_);face([(f*2.0,49.3),(f*2.75,50.3),(f*2.75,50.55),(f*2.0,49.6)],4.24,4.0,LA2)
        face([(-1.05,48.75),(1.05,48.75),(1.05,49.02),(-1.05,49.02)],4.28,4.0,INK_)
        Z=[(2.75,53.7),(2.0,52.9),(2.2,52.2),(1.45,50.7),(1.8,50.0),(1.25,49.2),(1.6,48.2)]   # the crack
        for (x0,z0),(x1,z1) in zip(Z,Z[1:]):face([(x1-.10,z1),(x1+.10,z1),(x0+.13,z0),(x0-.13,z0)],4.27,4.0,INK_)
        face([(-1.72,48.1),(-1.48,48.1),(-1.40,51.1),(-1.75,51.1)],4.25,4.0,INK_)   # one ink tear
        for a,bb in(((2.35,50.55),(2.85,50.05)),((2.35,50.05),(2.85,50.55))):face([(a[0]-.06,a[1]),(a[0]+.06,a[1]),(bb[0]+.06,bb[1]),(bb[0]-.06,bb[1])],4.30,4.0,INK_)
        q.ring((0,-.9,0),14,5.0,4.5,53.6,54.7,LAC,ri=.6);q.ring((0,-.9,0),14,5.1,5.1,53.45,53.8,BRS,ri=.86);q.ring((0,-.9,0),14,4.4,3.7,54.7,56.6,LA2,ri=.4);q.ring((0,-.9,0),14,3.7,1.9,56.6,58.2,LAC,ri=.3);q.ring((0,-.9,0),14,1.9,.6,58.2,58.9,BRS,ri=.1)
        for j in range(4):   # neck guard, open at the front
            t_=Blk();t_.ring((0,-.9,0),14,5.6+.75*j,4.8+.75*j,52.6-1.15*j,53.7-1.15*j,LAC if j%2 else LA2,ri=.80)
            for P,c in zip(t_.P,t_.col):
                if P[:,1].mean()>-3.1:q.add([P],c)
        for f in(-1,1):q.box((f*4.7,-3.6,53.2),(.35,1.3,1.5),BRS,yaw=f*24,tap=.7)
        def horn(L,f,W):
            for (x0,z0,w0),(x1,z1,w1) in zip(L,L[1:]):
                dx,dz=x1-x0,z1-z0;m=math.hypot(dx,dz);nx,nz=-dz/m,dx/m;q.add([[(f*(x0+nx*w0),-4.6-W,z0+nz*w0),(f*(x0-nx*w0),-4.6-W,z0-nz*w0),(f*(x0-nx*w0),-4.6+W,z0-nz*w0),(f*(x0+nx*w0),-4.6+W,z0+nz*w0),(f*(x1+nx*w1),-4.6-W,z1+nz*w1),(f*(x1-nx*w1),-4.6-W,z1-nz*w1),(f*(x1-nx*w1),-4.6+W,z1-nz*w1),(f*(x1+nx*w1),-4.6+W,z1+nz*w1)]],BRS)
        horn([(.7,54.9,.62),(2.6,56.3,.60),(4.3,58.7,.52),(5.0,61.8,.40),(4.7,65.0,.26),(3.9,67.6,.05)],-1,.32);horn([(.7,54.9,.62),(2.6,56.3,.60),(4.0,58.1,.55)],1,.32);q.box((0,-5.1,55.2),(.9,.4,.9),BRS,tap=.7)
        T=[(0,3.6,56.6),(0,6.6,58.6),(.2,9.6,57.6),(.5,12.0,53.6),(.8,13.2,48.2),(1.0,13.3,42.8),(1.1,12.6,38.4)];W_=[.95,.92,.86,.78,.72,.66,.8]   # the ink tail
        T=spl(T,3);w=np.interp(np.linspace(0,1,len(T)),np.linspace(0,1,len(W_)),W_);g=q.new()
        for i in range(len(T)-1):
            d=nrm(T[i+1]-T[i]);x=nrm(np.cross(d,A(1,.01,0)));y=np.cross(d,x);n=7
            for k in range(n):
                a0,a1=2*pi*k/n,2*pi*(k+1)/n;c=lambda P,R,a:P+(x*math.cos(a)+y*math.sin(a))*R;q.add([[T[i],c(T[i],w[i],a0),c(T[i],w[i],a1),T[i],T[i+1]+d*.05,c(T[i+1]+d*.05,w[i+1],a0),c(T[i+1]+d*.05,w[i+1],a1),T[i+1]+d*.05]],INK_,g)
        e=T[-1]+A(0,-.2,-1.4)
        for z0,z1,r0,r1 in((-1.9,-1.4,.7,1.5),(-1.4,-.3,1.5,1.95),(-.3,.8,1.95,1.5),(.8,1.9,1.5,.6)):q.ring(tuple(e),9,r0,r1,z0,z1,INK_,g,ri=.1)
        for n,f in(('l',-1),('r',1)):
            sx=f*9.0;q=b(n+'ua',(sx,0,44.4));q.ring((sx,0,0),9,2.5,2.2,33.6,44.8,CLO,ri=.3);g=None
            for j in range(6):   # big laced shoulder plates
                q.box((sx+f*(2.5+.34*j),0,44.9-1.72*j),(.42,3.7+.10*j,.82),LAC if j%2 else LA2);q.box((sx+f*(2.62+.34*j),0,44.05-1.72*j),(.42,3.7+.10*j,.17),BON)
            q.box((sx+f*1.6,0,46.1),(1.7,3.5,.5),BRS,tap=.85)
            q=b(n+'fa',(sx,0,33.6));q.ring((sx,0,0),9,1.55,2.15,23.2,33.8,CLO,ri=.3)
            for i in range(5):a=-pi/2+(i-2)*.52;q.box((sx+math.cos(a)*2.05,math.sin(a)*2.05,27.6),(.46,.26,3.9),LA2 if i%2 else LAC,yaw=math.degrees(a)+90,tap=1.12)
            q.ring((sx,0,0),9,2.0,2.05,23.3,24.2,BRS if f>0 else BON,ri=.8)
            q=b(n+'ha',(sx,0,23.0));q.box((sx,0,21.5),(.85,1.45,1.6),LAC,tap=.92)
            q=b(n+'fi',(sx-f*.1,0,20.2))
            for j in range(4):q.box((sx,-1.15+.76*j,18.9),(.72,.34,1.35),MSK if 0 else CL2)
            q=b(n+'th',(sx-f*.5,-1.3,22.0));q.box((sx-f*.95,-1.5,20.9),(.55,.45,1.15),CL2)
            lx=f*3.9;q=b(n+'tl',(lx,0,25.6));q.ring((lx,0,0),9,4.6,3.0,13.0,26.,CLO,ri=.4,sq=.92)
            for k in range(6):a=2*pi*(k+.25)/6;q.box((lx+math.cos(a)*4.0,math.sin(a)*3.7,18.0),(.18,.26,5.0),CL2,yaw=math.degrees(a)+90,tap=.6)
            q=b(n+'sl',(lx,0,13.6));q.ring((lx,0,0),9,5.6,4.5,5.2,14.0,CLO,ri=.5,sq=.92);q.ring((lx,0,0),9,5.75,5.65,4.7,5.6,CL2,ri=.8,sq=.92);q.ring((lx,0,0),8,1.9,2.2,1.0,8.0,LAC,ri=.3);q.box((lx,-1.0,.9),(1.7,3.5,.9),BON,tap=.86);q.box((lx,-1.0,.25),(1.8,3.7,.28),LAC)
        q=b('sword',(0,0,0));L,n=236.,18   # a blade as long as a street is wide, with a slow curve
        for i in range(6):q.box((0,0,-14+2.4*i),(.62,.95,1.15),CLO if i%2 else BON)
        q.box((0,0,1.2),(1.5,3.0,.45),BRS)
        cv=lambda z:10.*(z/L)**2;wd=lambda z:3.9-1.1*(z/L)
        for i in range(n):
            z0,z1=2+L*i/n,2+L*(i+1)/n
            if i==n-1:z1+=6
            c0,c1,w0,w1=cv(z0),cv(z1),wd(z0),(wd(z1) if i<n-1 else .15);o=(0 if i<n-1 else 2.6)
            for a0,a1,t0,t1,col in((-1.,.25,.75,.85,STL),(.25,1.,.85,.10,MSK)):q.add([[(-t0,c0+w0*a0,z0),(t0,c0+w0*a0,z0),(t1,c0+w0*a1,z0),(-t1,c0+w0*a1,z0),(-t0,c1+w1*a0-o,z1),(t0,c1+w1*a0-o,z1),(t1,c1+w1*a1-o,z1),(-t1,c1+w1*a1-o,z1)]],col)
        for k in s.B:s.B[k].done()
KR=.0435   # his scale: about 2.9 m
def stand(R_,o,turn=0,sw=None,**p):R_.pose(dict(dict(ltl=(-5,8,0),rtl=(5,-8,0),lsl=(3,-6,0),rsl=(-2,6,0),lua=(0,10,0),rua=(0,-10,0),lfa=(-14,0,0),rfa=(-14,0,0),lfi=(-30,0,0),rfi=(-70,0,0)),o=tuple(o),turn=turn,k=KR,**p),sw);return R_
class Cape:   # a torn black cloth, heavy, carried by the wind
    def __init__(s,wind,L=2.3,w=1.15,seed=3):s.c=[Scarf(L,w,16,('33294A','1A1228'),0.,seed),Scarf(L*.72,w*.62,16,('2A2140','150E22'),1.3,seed+5)];s.w=wind;s.j=None
    def at(s,t,R_,turn):
        j=int(round(t*30));up=A(0,0,1);q=math.radians(turn);bk=A(-math.sin(q),math.cos(q),0)*1.;n0=(s.j+1) if s.j is not None else -40
        for i in range(n0,j+1):
            for k,c in enumerate(s.c):c.step(R_.at('body',((-1.6,2.2)[k],4.4,45.6)),bk+A(0,0,-.35),1/30,A(*s.w)+A(math.sin(i*.21+k)*1.6,0,math.sin(i*.33+k*2)*1.1),1.)
        s.j=j;return [c.mesh(up*.3+A(math.cos(q),math.sin(q),0),1.) for c in s.c]
def scene(cmf,fig,acts=(),extra=lambda t:[],turn=0,wind=(-7,1.5,.8),t=.6,box=(0,0,26),cape=True,light=None):
    R_=Ronin();cp=Cape(wind);fig(R_);f=cam2(list(acts),lambda t:fig(R_).meshes()+extra(t),cmf,box,hk=0.,props=(lambda t:cp.at(t,R_,turn)) if cape else None,lights=light)
    for a in acts:[a.at(i/30) for i in range(int(t*30))]
    return (grade(f.frame(t))[...,::-1]*255).astype(np.uint8)
def grip2(d,up=(0,0,1)):d=nrm(d);x=nrm(np.cross(A(*up),d));return np.stack([x,d,np.cross(x,d)],1)
def sheet():
    I=[]
    def rest(R_):   # blade over his shoulder, weight on one leg
        H_=A(.86,-.42,1.06);d=nrm(A(.34,.20,.92));return stand(R_,(0,0,0),0,blade(H_,d),head=(8,0,-14),body=(2,0,-9),ra=(tuple(H_),(1,.3,-.6),grip2(-d,(0,1,.01))),lua=(4,16,0),lfa=(-30,0,0),ltl=(-6,12,-10),rtl=(5,-12,10),lsl=(6,-8,0),rsl=(2,8,0))
    I.append(scene(lambda t:((-2.0,-5.6,.75),(.25,0,1.55),30,-2),rest));I.append(scene(lambda t:((-.72,-1.95,2.12),(.02,0,2.20),46,-3),rest));I.append(scene(lambda t:((3.0,4.6,1.2),(0,0,1.5),30,2),rest))
    cv2.imwrite('sheet1.png',np.hstack(I))
def story():   # he brings it down; Inku has a hand up
    HN=A(1.9,3.7,1.70);P_=A(-.55,-13.33+13.2,2.055);n=A(0,0,1.)
    for _ in range(4):d=nrm(P_+n*.10-HN);n=blade(HN,d)[0][:,1]
    def slam(R_):return stand(R_,(2.2,4.4,0),8,blade(HN,d),body=(26,0,-10),head=(-4,0,6),ra=(tuple(HN+d*.0),(1,.4,-.6),grip2(-d)),la=(tuple(HN-d*.42),(-1,.2,-.6),grip2(-d)),ltl=(-34,10,-8),lsl=(38,0,0),rtl=(26,-12,14),rsl=(16,0,0),hipo=(0,0,-.16))
    a=Free([(0,D(CALM_,rx=.10,ry=-.10,rz=1.25,rap=88,shr=.08,ht=-4,hp=2))],[(0,'bored')],lambda t:(A(-.62,0,.95),aim(A(-.86,-.52,0))),G_=((0,'fist','open'),),seed=2,wind=(15,6,3.5),lively=.1)
    r=np.random.default_rng(3);S=[chips(A(-.6,0,.0)+A(math.cos(q)*1.3,math.sin(q)*1.3,.05),4,-.35,5,int(q*10),.16,(CRM_,CR2,PLM),d=(math.cos(q),math.sin(q),1.6),cone=.3) for q in np.linspace(.3,3.4,7)]
    fl=Blk()
    for i in range(46):q=r.uniform(0,6.28);R=r.uniform(.4,5.5);fl.box((-.6+math.cos(q)*R,.6+math.sin(q)*R,-.16+min(.10,R*.02)),(r.uniform(.4,.9),r.uniform(.35,.8),.16),[CRM_,CR2,PLM][i%3],yaw=r.uniform(0,180),shx=0)
    fl=fl.done().mesh()
    cv2.imwrite('st1.png',scene(lambda t:((-4.5,-1.7,.50),(.85,1.75,1.58),23,-4),slam,[a],lambda t:[fl]+[q(t) for q in S],8,(9,5,1.5)))
def dusk():   # far off, waiting, the sun at his back
    O=A(1.7,3.2,2.62)
    def wait(R_):H_=O+A(.80,-.35,1.0);d=nrm(A(.62,-.42,-.40));return stand(R_,O,-14,blade(H_,d),head=(10,0,6),body=(3,0,4),ra=(tuple(H_),(1,.3,-.4),grip2(-d)),lua=(0,14,0),ltl=(-2,13,0),rtl=(2,-13,0),lsl=(0,-10,0),rsl=(0,10,0))
    b=Blk();c=(O[0],O[1],0)
    b.ring(c,4,7.4,5.0,.1,1.1,PLM,a0=math.pi/4+.12,ri=.4,up=.9,sub=5);b.ring(c,4,4.5,.8,1.1,2.5,PL2,a0=math.pi/4+.12,ri=.2,sub=3);b.box((c[0],c[1],2.5),(1.3,.42,.16),GLD_,yaw=7);b.ring(c,4,4.6,4.4,-1.,.2,CRM_,a0=math.pi/4+.12,ri=.5);b=b.done().mesh()
    a=Free([(0,D(CALM_,ht=-6))],[(0,'bored')],lambda t:(A(-2.35,-3.4,.95),aim(A(.62,1,0))),seed=6,wind=(-9,-2,2),lively=.1)
    cv2.imwrite('st2.png',scene(lambda t:((-2.0,-7.4,.50),(-.1,2.2,2.55),24,4),wait,[a],lambda t:[b],-14,(-9,1,1.5),box=(0,2,24)))
if __name__=='__main__':dict(sheet=sheet,story=story,dusk=dusk)[sys.argv[4]]()
