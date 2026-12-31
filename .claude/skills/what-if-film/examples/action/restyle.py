"""Shot 1 in the inked look.  restyle.py OUT SCALE STEP r1"""
from inkworld import *
import inspect
_c=inspect.getsource(fx.chips);assert ".uniform(.6,1.15,(8,3))" in _c;exec(_c.replace(".uniform(.6,1.15,(8,3))",".uniform(.30,1.25,(8,3))"))
SH.clear();DU.clear();HITT=29/30;T1=HITT+.22
@shot('r1',4.4)
def r1(T):
    hit=HITT;p0=A(-.62,-13.2,.95);up_=3.72
    def ang(t):return LIN(64,86,S01(t/.50)) if t<.52 else LIN(86,0,I3((t-.52)/(hit-.52))**.8)
    def sw(t):a=math.radians(ang(t));return HD_+A(0,8,30)*math.sin(a),nrm(BD*math.cos(a)+A(0,.12,1)*math.sin(a))
    jp=path3([(up_,-.62,-13.2,.95),(up_+.20,1.5,-12.4,4.7),(up_+.46,2.7,-7.5,6.0),(T+.05,2.9,-2.5,7.4)])
    a=Free([(0,D(CALM_,ht=-16,hp=-2)),(1.75,D(CALM_,ht=-34,hp=-5),.8),(2.75,D(CALM_,ht=-12,hp=-1),.8),(3.40,D(LANDC,hz=-.30,rx=.40,ry=.32),1.5),(up_,PUSH,1.7)],[(0,'bored')],lambda t:(p0 if t<up_ else jp(t),aim(FACE(t))),seed=2,wind=lambda t:(3,1,0) if t<hit else (-30*math.exp(-(t-hit)*1.5)+3,-5*math.exp(-(t-hit)*1.5),7*math.exp(-(t-hit)*2)),lively=.22)
    def FACE(t):g=math.radians(LIN(-107,-107-192,S01((t-3.36)/.34)) if 0 else -107+168*S01((t-3.36)/.36));return A(math.cos(g),math.sin(g),0)
    # the tower on the left: it takes the shock, thinks about it, and goes
    TB=belltower((-15.,17,-1),5.6,52,3).done();r=np.random.default_rng(8);zz=TB.C[:,2]+r.normal(size=TB.N)*1.3;ga=np.arctan2(TB.C[:,1]-17,TB.C[:,0]+15.);zz=zz+2.2*np.sin(ga*2+1);m1=zz>7.5;m2=zz>25.;fd=nrm(A(-.72,.50,0));ax=np.cross(A(0,0,1),fd)
    def tower(t):
        u=max(0.,t-T1);R=np.repeat(np.eye(3)[None],TB.N,0);P=TB.C.copy();a1=58*(u/3.2)**2.05;a2=24*(max(0,u-.9)/2.3)**1.8;s1=min(1.6,.9*u*u)
        if u>0:
            R,P=topple(TB.C,P,R,A(-15,17,24)+fd*3.8,ax,math.radians(a2),m2);P[m2]+=fd*1.6*(max(0,u-.75)/2.3)**2-A(0,0,2.6)*(max(0,u-.75)/2.3)**2;R,P=topple(TB.C,P,R,A(-15,17,6.5)+fd*4.6,ax,math.radians(a1),m1);P[m1]-=A(0,0,s1)
            if u<.9:P[m1]+=A(.10*math.sin(u*41),.05*math.sin(u*33),0)*math.exp(-u*3)*2
        return TB.mesh(R,P)
    big=[chips(A(-15,17,8)+fd*2,16,T1+.35,9,5,1.5,(CRM_,CR2,CRM_),d=(-.4,-.3,.25),cone=.6,spin=2.6),chips(A(-15,17,25)+fd*3,14,T1+1.1,6,6,1.35,(CRM_,CR2,PLM),d=(-.5,-.3,.1),cone=.6,spin=2.2),chips(HD_+BD*41+A(.4,0,-1),12,hit,17,3,.62,(CRM_,CR2,PLM),d=(-.25,.35,1),cone=.45,spin=5.,away=True)]
    base=HD_+BD*30;du=Dust([(A(2.2,3,.6),38,hit,1.55,(1.2,13,.8),(-2.4,1.2,3.6),1.0,3.9,1),(A(1.8,8,3.0),20,hit+.10,1.35,(1.,11,1.2),(-2.6,1.,2.6),1.3,3.4,21),(A(4.8,-2,1.),8,hit,2.6,(1.,9,.5),(2.6,1.,2.6),1.,2.6,2),
        (A(-15,14,1.),20,T1+.05,3.4,(8.5,4.5,1.2),(-1.4,-1.6,3.4),2.0,5.,3),(A(-15,15,7),9,T1+.30,2.6,(5,3,1.6),(-2.2,-1.,.6),1.5,2.6,4),(A(-16,17,25),8,T1+1.05,1.9,(4.,3,1.6),(-6.5,3.,-7.),.9,1.5,5),(A(-20,19,20),8,T1+1.75,2.1,(4.,3,2.),(-7.5,4.,-9.),.9,1.4,51),(A(-30,26,1.),16,T1+2.65,5.0,(13,8,1),(-1,-2,5.),1.3,4.,6)])
    def bl(t):h,d=sw(t);v=I3((t-.52)/(hit-.52)) if t>.52 else 0.;return giant(t,blade(h,d),turn=0,ra=(tuple(h+A(0,.4,1)),(1,.2,-.5),grip(-d)),body=(LIN(-14,20,v),0,LIN(-16,8,v)),head=(LIN(4,14,v),0,6),**{k:v_ for k,v_ in FIST.items() if k[0]=='r'}).meshes()+still('d','e','g')+[tower(t)]+[q(t) for q in big]
    c=quake(C((0,(-2.62,-16.55,.40),(2.2,20,17.5),17.,-4),(.52,(-2.60,-16.5,.42),(2.2,20,19.),17.2,-4),(hit,(-2.56,-16.4,.46),(2.0,20,16.2),17.6,-3),(2.6,(-2.60,-16.25,.50),(-1.6,20,15.6),17.6,-1),(3.6,(-2.70,-16.2,.54),(-2.4,20,15.0),17.6,1),(T,(-2.75,-16.25,.60),(-1.0,18,15.4),17.4,3)),[(hit,.085,6.5),(T1+2.75,.018,6.)],0.)
    def pre(im,t,s):return du.draw(im,t,s,(0,1e9))
    def post(im,t,s):
        k=int(round((t-hit)*30))
        if k in(0,1):return impact(im,s,P2(s,(2.4,-6,.6))[0],k,3)
        if 2<=k<5:im=zoom(im,s,t,P2(s,(2.4,-6,.6))[0],.75-.18*(k-2),40,620,1)
        return grade(im)
    return cam2([a],bl,c,(-4,18,85),hk=.12,pre=pre,post=post,key=lambda t:(tuple(p0+A(-3.6,-2.6,2.2)),tuple(p0),34,14,(.10,.07,.04)))
if __name__=='__main__':
    import traceback
    st=int(sys.argv[3])
    if len(sys.argv)>5:L=[int(q) for q in sys.argv[5].split(',')]
    else:L=None
    f=SH[sys.argv[4]](DU[sys.argv[4]]);N_=round(DU[sys.argv[4]]*30)
    try:
        for i in range(N_):
            p=f'{OUT}/{sys.argv[4]}_{i:03d}.jpg'
            if (i in L if L is not None else i%st==0) and not os.path.exists(p):t0=time.time();im=f.frame(i/30);cv2.imwrite(p,(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8),[1,96]);print(i,round(time.time()-t0,1),flush=True)
            else:[z.at(i/30) for z in f.acts]
    except Exception:print('ERR',traceback.format_exc()[-1500:],flush=True)
