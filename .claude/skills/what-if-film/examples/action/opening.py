"""THE KEEP: twenty seconds, one fight.  opening.py OUT SCALE STEP shots"""
from fx import *
GO=A(3.,52.,0.);KP=Keep();SH={};DU={}
def shot(n,T):
    def d(f):SH[n]=f;DU[n]=T;return f
    return d
LIN=lambda a,b,u:a+(b-a)*min(1.,max(0.,u))
def giant(t,sw=None,**p):KP.pose(dict(STAND,o=tuple(GO),**p),sw);return KP
def blade(hand,d):d=nrm(d);x=nrm(np.cross(A(0,0,1),d));return np.stack([x,np.cross(d,x),d],1),np.asarray(hand,float)
def grip(d):   # palm wrapped round a hilt that points along d
    d=nrm(d);x=nrm(np.cross(A(0,0,1),d));return np.stack([np.cross(d,x)*-1,d,x],1) if 0 else np.stack([x,d,np.cross(x,d)],1)
FIST=dict(lfi=(-84,0,0),rfi=(-84,0,0),lth=(-30,0,0),rth=(-30,0,0))
KEY=lambda p,k=.5,o=(-3.5,-4.5,4):(lambda t:(tuple(np.asarray(p(t) if callable(p) else p,float)+A(*o)),tuple(np.asarray(p(t) if callable(p) else p,float)),34,16,(k,k,k)))
RIM=.17
def cam(a,bl,c,bx=(0,40,170),**k):k.setdefault('hk',.4);k.setdefault('rim',RIM);return ACam('W_mizuto',a,c,blocks=bl,box=bx,seed=k.pop('seed',5),**k)
def once(f):
    z=[]
    def g():
        if not z:z.append(f())
        return z[0]
    return g
# where the sword lies once it has come down
HD_=A(3.6,36.,10.5);BD=nrm(A(-.035,-1.,-.185));BU=blade(HD_,BD)
def onblade(m,h=2.32):return HD_+BD*m+BU[0][:,1]*h   # m metres from the hand, on the back of the blade
SWH=dict(ra=(tuple(HD_+A(0,.4,1.)),(1,.2,-.5),grip(-BD)))
TW=once(lambda:dict(a=pagoda((-30,33,-1),4.6,50,4,6,11).done(),b=belltower((-17,24,-1),4.6,46,3).done(),c=pagoda((-40,20,-1),4.,38,8,5,5).done(),d=belltower((34,60,-1),5,52,5).done(),e=pagoda((-22,70,-1),5,54,4,6,8).done(),f=belltower((26,14,-1),3.8,30,9).done(),g=pagoda((44,34,-1),4.4,44,4,5,21).done()))
def sweep(T_,mv,pol=(-.6,1,.2),side=-1):   # an arm whose open palm faces the way it is moving
    S=GO+A(side*12.2,0,44.4);z=nrm(S-np.asarray(T_,float));return (tuple(T_),pol,None,tuple(np.cross(z,nrm(mv))))
def gates_():   # a drowned avenue of red gates beside the blade: something to measure speed by
    b=Blk()
    for i in range(15):
        y=-30+5.2*i;z=5.6+.5*math.sin(i*1.7);g=b.new()
        for sx in(0,4.4):b.ring((8.2+sx,y,0),8,.34,.28,-1.,z,SCA,g,ri=.1);b.ring((8.2+sx,y,0),8,.46,.46,-.2,.5,DRK,ri=.1)
        b.box((10.4,y,z-1.1),(2.5,.16,.2),SCA);b.box((10.4,y,z+.1),(3.1,.26,.24),SCA,tap=1.06);b.box((10.4,y,z+.42),(3.4,.34,.13),DRK,tap=1.05);b.box((10.4,y,z-.5),(.3,.12,.42),GLD_)
    return b.done().mesh()
GATES=once(gates_)
HEAD=lambda a,t:(a.at(t),a.head)[1]
def still(*n):return [TW()[k].mesh() for k in n]
# ================================================================ 1  the sword comes down beside him
@shot('s1',1.27)
def s1(T):
    hit=.30;p0=A(-.6,-13.2,.95)
    def ang(t):return LIN(78,0,I3((t+.10)/(hit+.10)))
    def sw(t):
        a=math.radians(ang(t));d=nrm(BD*math.cos(a)+A(0,.12,1)*math.sin(a));return LIN(0,1,1)*(HD_+A(0,8,30)*math.sin(a)),d
    jp=path3([(.93,-.6,-13.2,.95),(1.10,1.5,-12.4,4.6),(1.30,2.6,-8.5,5.6)])
    a=Free([(0,D(CALM_,turn=0,hz=-.02,ht=-24)),(.62,D(LANDC,hz=-.30,rx=.40,ry=.32),1.5),(.93,PUSH,1.6)],[(0,'bored')],lambda t:(p0 if t<.93 else jp(t),aim(A(.35,-1,0) if t<.6 else A(.5,.9,0))),seed=2,wind=lambda t:(0,0,0) if t<hit else (-34*math.exp(-(t-hit)*2.2),-6,6*math.exp(-(t-hit)*3)))
    pl=[Plume((BU[1]+BD*(43 if sd<0 else 52))*A(1,1,0)+A(sd*1.2,0,0),130,hit,36,(sd*.20,.10,1),.20,1.5,7.,-BD*38*A(1,1,0),life=1.1,seed=4+sd) for sd in(-1,1)];ch_=chips(HD_+BD*40+A(.6,0,-1),22,hit,24,3,.45,d=(.3,.3,1))
    def bl(t):h,d=sw(t);return giant(t,blade(h,d),turn=0,ra=(tuple(h+A(0,.4,1)),(1,.2,-.5),grip(-d)),body=(LIN(-12,20,I3((t+.1)/.4)),0,LIN(-14,8,I3((t+.1)/.4))),head=(12,0,6),**{k:v for k,v in FIST.items() if k[0]=='r'}).meshes()+still('a','d','e','g')+[GATES()]+[q.mesh(t) for q in pl]+[ch_(t)]
    c=quake(C((0,(-2.7,-17.1,.62),(1.2,20,15.),19.,-3),(hit,(-2.6,-16.7,.66),(1.2,20,13.6),19.5,-2),(.7,(-2.9,-17.2,.8),(.9,2,4.9),20.5,3),(T,(-3.1,-17.4,1.2),(1.0,-6,3.9),21.5,6)),[(hit,.10,5.)],.004)
    def pre(im,t,s):return trail(im,s,a.P,t) if t>.95 else im
    def post(im,t,s):
        k=int(round((t-hit)*30))
        if t<hit:
            h,d=sw(t);z=P2(s,h+d*50);im=dash(im,s,t,(-.15,1),.7*I3((t+.1)/.4),30,2,.8);return look_(im)
        if k in(0,1):return impact(im,s,P2(s,(2.4,-9,.6))[0],k,3,red='FF2B40')
        im=over(im,lambda c_:[ringf(c_,s,(2.2,-8,.15),2+46*E3((t-hit)/.7)*q,.5*(1-(t-hit)/.8),cl=CREAM,brk=.12,seed=int(t*15)+q) for q in(1,)] if t-hit<.7 else 0)
        im=zoom(im,s,t,(1240,560),.9*math.exp(-(t-hit)*4.5),60,520,1);im=near_(im,t,[(.42,100,-160,2600,2600,70),(.62,700,-190,1500,2900,60)],3);return look_(im)
    return cam([a],bl,c,(0,20,120),pre=pre,post=post,key=KEY(lambda t:a.p if hasattr(a,'p') else p0))
# ================================================================ 2  he runs up it
def runblade(m0,v,F='bored',seed=3,sp=4.9,**o):   # m: metres from the hand, going down as he climbs
    m=lambda t:m0-v*t
    a=Free([(0,RUN)],[(0,F)] if isinstance(F,str) else F,lambda t:(onblade(m(t))+A(0,0,.93),aim(-BD+A(0,0,.02))),walk=sprint(sp),seed=seed,**o);a.m=m;return a
def stepdust(a,seed=0,v=34):   # the blade chips at every footfall
    L=[chips(onblade(a.m(j/9.8))+A(0,0,.05),9,j/9.8,8,seed+j,.10,(CRM_,CR2),d=(0,-.8,1),cone=.6) for j in range(-1,12)];return lambda t:[f(t) for f in L]
@shot('s2',.80)
def s2(T):
    a=runblade(46,33,'bored');dz=stepdust(a,5)
    def bl(t):return giant(t,BU,turn=0,body=(20,0,8),**SWH,**{k:v for k,v in FIST.items() if k[0]=='r'}).meshes()+still('a','b','c','e','f')+[GATES()]+dz(t)
    def cm(t):p=onblade(a.m(t))+A(0,0,1.15);u=t/T;return p+A(-2.5+.7*u,2.9-.8*u,.15-.45*u),p+A(.1,.30,-.02),25+4*u,6-9*u
    def pre(im,t,s):return trail(im,s,a.P,t,.30,.11)
    def post(im,t,s):p=P2(s,a.p)[0];q=P2(s,a.p-BD*2)[0];return look_(dash(im,s,t,p-q,1.,58,7,.62,(p[0]+20,p[1]-120,380),1.2))
    return cam([a],bl,quake(cm,[],.010),(0,20,110),pre=pre,post=post,key=KEY(lambda t:onblade(a.m(t))+A(0,0,1.4),.75,(-4,3.6,2.4)))
@shot('s3',.93)
def s3(T):
    a=runblade(37,27,'bored',4);dz=stepdust(a,30)
    def bl(t):u=S01((t-.15)/.6);return giant(t,BU,turn=0,body=(22-8*u,0,8),head=(16+10*u,0,-4),la=sweep((-30+4*u,44-6*u,18+16*u),(1,-.3,0)),**SWH,**{k:v for k,v in FIST.items() if k[0]=='r'}).meshes()+still('a','b','d','e')+[GATES()]+dz(t)
    def cm(t):p=onblade(a.m(t));u=t/T;return p+A(-1.5+2.5*u,-3.1+.3*u,.75+.3*u),p+A(.4,9,6.6+3.4*u),16.5,-9+15*u
    def pre(im,t,s):return trail(im,s,a.P,t,.24,.2)
    def post(im,t,s):
        e=KP.at('head',(0,-5.,52.25));k=S01((t-.42)/.12)*(1+.25*math.sin(t*60));im=flare(im,s,e,k,r=1.5) if k>0 else im;q=P2(s,e);return look_(zoom(im,s,t,q[0] if q else (960,200),.95,66,560,9,.7,w=1.25))
    return cam([a],bl,quake(cm,[],.012),(0,40,110),pre=pre,post=post,key=KEY(lambda t:a.p if hasattr(a,'p') else A(0,0,0)))
@shot('s4',.47)
def s4(T):
    def bl(t):u=E3(t/.16);return giant(t,BU,turn=0,body=(16,0,8),head=(LIN(24,14,u),LIN(-10,0,u),LIN(-44,-6,u)),**SWH).meshes()+still('e','d')
    def cm(t):h=GO+A(-.6,-8.,49.4);u=t/T;return h+A(-7+2*u,-13+1.5*u,-6.),h+A(.5,3,.7),31+5*u,12-7*u
    def post(im,t,s):e=KP.at('head',(0,-5.05,52.25));k=S01((t-.12)/.05)*(1.+.9*math.exp(-max(0,t-.14)*14));im=flare(im,s,e,k,r=.62,rays=8);return look_(zoom(im,s,t,P2(s,e)[0],.8*S01((t-.1)/.06),50,640,3,.8,w=1.5))
    return cam([],bl,quake(cm,[(.14,.035,9.)],.004),(0,50,90),post=post)
# ================================================================ 5  the other hand comes through the towers
def swat(t,t0=.0,T=.85):   # path of the left hand: through two towers and at him
    f=path3([(t0,-46,40,26),(t0+.30*T,-32,32,24),(t0+.55*T,-18,24.5,21),(t0+.80*T,-2,22,18),(t0+T,14,26,17)]);return f(t)
@shot('s5',1.07)
def s5(T):
    W_=TW();T0=.02;HB={}
    for n,tm,pw in(('a',T0+.29,44),('b',T0+.53,46)):b=W_[n];p=swat(tm,T0);HB[n]=(b,p,tm,Burst_(b.N,b.C,p,tm,(.95,-.35,.15),pw,13.,ord(n),12,8,.008))
    pl=[Plume((swat(tm,T0)*A(1,1,0)),70,tm+.05,20,(.4,-.2,1),.5,1.4,5.,cols=(('F4FFFA',1.),('A6F2DE',1.),('4FC9C0',0.)),seed=k) for k,tm in enumerate((T0+.29,T0+.53))];dst=[chips(swat(tm,T0),90,tm,40,k+8,.9,d=(1,-.5,.25),cone=.55) for k,tm in enumerate((T0+.29,T0+.53))]
    a=runblade(41,17,'bored',6)
    def bl(t):
        h=swat(t,T0);L=giant(t,BU,turn=0,body=(16,0,LIN(-16,22,S01((t-T0)/.9))),head=(14,0,LIN(-20,16,S01((t-T0)/.9))),la=sweep(h,(1,-.35,-.1)),**SWH).meshes()
        for n,(b,p,tm,B_) in HB.items():
            R=np.repeat(np.eye(3)[None],b.N,0);C_=b.C.copy();u=max(0,t-tm-.05);up=(b.C[:,2]>p[2]+2)&~B_.m
            if u>0:R,C_=topple(b.C,C_,R,(p[0],p[1],p[2]+2),(.35,.95,0),1.1*u+3.4*u*u,up);C_[up]+=A(9*u,-4*u,-9*u*u)
            R,C_,own=B_.at(t,b.C,R,C_);L.append(b.mesh(R,C_,None,own))
        return L+still('c','d','g')+[GATES()]+[q.mesh(t) for q in pl]+[f(t) for f in dst]
    c=quake(C((0,(-4,-25,2.6),(-23,30,21),20,-5),(.45,(-4,-24,3.),(-19,26,21),20.5,-2),(T,(-5,-21,4.4),(-6,24,17),22,7)),[(T0+.29,.045,6),(T0+.53,.07,6)],.004)
    def post(im,t,s):
        h=P2(s,swat(t,T0));k=int(round((t-(T0+.53))*30))
        if k==0:return impact(im,s,P2(s,swat(T0+.53,T0))[0],0,11,red='FF2B40',subj=cv2.resize((s.dep<75).astype(np.uint8),(W,H))>0)
        im=zoom(im,s,t,h[0],1.*S01(t/.2),56,500,12,.66,w=1.3);return look_(near_(im,t,[(.50,200,200,3300,-500,110),(.60,400,120,3000,900,90),(.76,100,700,3600,-1200,130),(.92,300,300,3400,200,110)],6))
    return cam([a],bl,c,(-5,25,120),post=post,key=KEY(lambda t:a.p if hasattr(a,'p') else A(0,0,0)))
@shot('s6',.43)
def s6(T):
    a=runblade(26,24,[(0,'bored'),(.14,D(look=1) if 0 else 'smirk')],7);a.a.K=[(0,dict(RUN,ht=-30,ly=.34,lz=-.30,lx=-.42,ry=-.30,rz=-.34,rx=.40)),(.13,dict(RUN,ht=16,hr=6,ly=.30,lz=-.34,lx=-.42,ry=.28,rz=-.36,rx=.42),2.2)]
    def bl(t):return giant(t,BU,turn=0,body=(16,0,8),**SWH).meshes()+still('b','c','f')+[GATES()]
    def cm(t):p=HEAD(a,t);u=t/T;return p+A(-.95+.35*u,1.75,-.16),p+A(.10,0,-.06),36+8*u,-9+5*u
    def post(im,t,s):return look_(zoom(im,s,t,P2(s,a.head)[0],1.,60,560,21,.6,w=1.3))
    return cam([a],bl,quake(cm,[],.010),(0,30,80),post=post,pre=lambda im,t,s:trail(im,s,a.P,t,.3,.2),key=KEY(lambda t:HEAD(a,t),.85,(-3.2,4.2,2.0)))
# ================================================================ 7  over the hand
@shot('s7',1.03)
def s7(T):
    p=path3([(-.12,3.4,17.5,13),(0,3.3,19.2,15.2),(.30,2.2,20.4,22.6),(.62,-1.2,20.0,24.6),(1.05,-6.4,17.8,20.6)]);sp=lambda t:-400*S01(t/.86);hx=path3([(0,-26,30,17.5),(.26,-10,24,17.0),(.50,3,21,16.4),(.72,17,22,16.6),(1.1,38,30,18)])
    a=Free([(0,PUSH),(.12,TUCK,1.8),(.66,WIDE,1.3)],[(0,'bored')],lambda t:(p(t),RZ(28)@aim((-.5,-1,0))@RX(sp(t)),p(t+.02)-p(t),1.+.18*math.exp(-max(0,t)*7)),seed=8)
    ch_=[chips(hx(k)+A(0,0,3),20,k,24,40+i,.7,d=(1,-.2,.7),cone=.6) for i,k in enumerate((.05,.2,.35,.5))]
    def bl(t):h=hx(t);return giant(t,BU,turn=0,body=(14,0,LIN(-8,24,t)),head=(10,0,LIN(-10,20,t)),la=sweep(h,(1,-.1,0)),**SWH).meshes()+still('c','f','g')+[f(t) for f in ch_]
    def cm(t):q=p(t);u=t/T;an=math.radians(-62+76*S01(u));return q+A(math.sin(an)*5.0,-math.cos(an)*5.0,-1.9+5.0*u),q+A(0,.6,.15-.7*u),23-2*u,-26+46*S01(u)
    def post(im,t,s):q=P2(s,a.p)[0];return look_(near_(zoom(im,s,t,q,.75,48,560,31,.6),t,[(.42,-100,980,3900,-300,130),(.66,-150,1000,3300,-200,150)],9))
    return cam([a],bl,quake(cm,[(.30,.03,6)],.004),(0,25,80),post=post,pre=lambda im,t,s:trail(im,s,a.P,t,.42,.26),key=KEY(p))
# ================================================================ 8-10  he uses the rubble as stairs
CK=once(lambda:[pagoda((0,0,-2.4),2.3,4.2,4,1,5).done(),belltower((0,0,-7.6),1.9,9.,6).done(),pagoda((0,0,-3.),2.0,6.,8,2,9).done()])
def stair(n,i,T,land,vel,side,cm,F='bored',up=False):
    O=A(side*4,20,34+4*i);b=CK()[i];sp=RZ(35*i)@RY(side*24)@RX(14)
    def rock(t):return O+vel*t*np.array([1,1,1.])
    N_=nrm(land);foot=lambda t:rock(t)+N_*2.2;ac=.40*T;th=nrm(A(-side*1.0,-.1,.95) if not up else A(-side*.2,0,1))
    def go(t):
        if t<.0+1e-6:q=foot(0)+N_*.62-(A(side*1.,0.,-.5)*34)*(-t)*-1*0+A(-side,0,.45)*30*(-t)
        elif t<ac:q=foot(t)+N_*(.62-.20*math.sin(math.pi*min(1,t/ac)))
        else:q=foot(ac)+N_*.62+th*(44*(t-ac))
        return q,aim(A(-side*.8,-.55,0) if t>ac*.6 else A(side*.8,-.55,0),nrm(N_*.8+A(0,0,.5))),th,(1.+.35*math.exp(-(t-ac)*9)) if t>ac else 1.
    a=Free([(0,LANDC,2.),(ac-.02,PUSH,2.2)],[(0,F)],go,seed=10+i)
    B_=Burst_(b.N,b.C,(0,0,1.),ac+.01,-th,30,7.,5+i,4,12,.006);cr=chips(foot(ac),50,ac,26,60+i,.35,d=-th,cone=.7);amb=[chips(O+A(r_,s_*3,-6+4*s_),16,-.9+.2*s_,12,80+i*7+s_,.8,d=(0,0,1),cone=1.) for s_,r_ in((0,9),(1,-10),(2,4))]
    def bl(t):
        R=np.repeat((RZ(40*t*side)@RX(60*t)@sp)[None],b.N,0);T_=(b.C)@R[0].T;R,T_,own=B_.at(t,b.C,R,T_,-99);return [b.mesh(R,T_+rock(t),None,own),cr(t)]+[f(t) for f in amb]+giant(t,BU,turn=0,body=(-6,0,10),head=(-18,0,0),lua=(-30,20,0),lfa=(-40,0,0),**SWH).meshes()
    def post(im,t,s):
        k=int(round((t-ac)*30));q=P2(s,foot(ac));im=zoom(im,s,t,q[0] if q else (960,540),(.95 if t>=ac else .45),60,430,40+i,.62,w=1.25);im=over(im,lambda c_:ringf(c_,s,foot(ac),1.0+9*E3((t-ac)/.3),.16*(1-(t-ac)/.32),th,brk=.1,seed=int(t*15))) if 0<=t-ac<.3 else im;return look_(im)
    return cam([a],bl,quake(cm(rock,foot,ac,a),[(ac,.05,9.),(0,.02,12)],.005),(0,30,90),post=post,pre=lambda im,t,s:trail(im,s,a.P,t,.30,.26),key=KEY(lambda t:rock(t)))
@shot('s8',.57)
def s8(T):return stair('s8',0,T,A(.42,-.25,.9),A(-3,-4,4),1,lambda r,f,ac,a:(lambda t:(r(t)+A(-2.4+1.5*t,-6.6,.9+2*t),r(t)+A(-.1-9*max(0,t-ac),0,2.7+13*max(0,t-ac)),22,-14+24*t)))
@shot('s9',.50)
def s9(T):return stair('s9',1,T,A(-.55,-.2,.8),A(4,-3,2),-1,lambda r,f,ac,a:(lambda t:(r(t)+A(2.8-2*t,-5.6,-.9+2*t),r(t)+A(.2+9*max(0,t-ac),0,2.5+12*max(0,t-ac)),20,16-26*t)))
@shot('s10',.50)
def s10(T):return stair('s10',2,T,A(.1,-.25,.96),A(0,-2,-4),1,lambda r,f,ac,a:(lambda t:(r(t)+A(1.7,-4.4,-.9),r(t)+A(0,.4,3.+16*max(0,t-ac)),18,8+18*t)),up=True)
# ================================================================ 11  the clap
PC=A(3.,27.,42.)
def palms(x,shk=0.,t=0.):   # both hands up, flat, x metres of air between each palm and the middle
    j=lambda i:shk*A(math.sin(t*97+i*2),math.sin(t*83+i),math.sin(t*71+i*3));return dict(la=(tuple(PC+A(-1.6-x,.4,-4.8)+j(0)),(-1,.5,-.5),RZ(0)@RX(180)),ra=(tuple(PC+A(1.6+x,.4,-4.8)+j(1)),(1,.5,-.5),RZ(0)@RX(180)))
@shot('s11',.70)
def s11(T):
    hit=.5667;x=lambda t:LIN(13,0.02,I3((t+.02)/(hit+.02))**.75);p=lambda t:PC+A(0,-.4,.4-.8*t)
    a=Free([(0,dict(WIDE,ht=-50)),(.17,dict(WIDE,ht=50),2.4),(.36,dict(WIDE,ht=0,hp=4,lz=.34,rz=.34),2.4)],[(0,'bored')],lambda t:(p(t),aim((0,-1,0))),seed=20,wind=(3,5,9))
    def bl(t):return giant(t,None,turn=0,body=(10,0,0),head=(12,0,0),**palms(x(t))).meshes()+still('a','d','e')
    c=quake(C((0,(3.5,20.6,41.0),(3,27,42.0),22,5),(.6,(3.1,21.4,41.3),(3,27,41.95),24,0),(T,(3,21.4,41.4),(3,27,41.95),24,0)),[(hit,.09,5)],.003)
    def post(im,t,s):
        k=int(round((t-hit)*30));q=P2(s,p(t))[0]
        if k in(0,1,2):return impact(im,s,(960,520),k,51,inv=True,red='FF2B40',subj=cv2.resize((s.dep<34).astype(np.uint8),(W,H))>0)
        u=S01(t/.3);im=dash(im,s,t,(1,0),.9*I3(t/hit)+.15,52,14,.65,(960,540,300),1.4) if t<hit else zoom(im,s,t,(960,520),1.,70,420,15,.6,w=1.6);return look_(im)
    a0=a.at;a.at=lambda t:a0(t) if t<hit+.02 else []
    return cam([a] ,bl,c,(0,40,100),post=post,key=KEY(p)) if 1 else None
@shot('s12',.97)
def s12(T):
    W_=TW();S_=[('c',28.),('f',21.),('g',30.),('a',34.)];rad=lambda t:6+150*E3((t-.03)/1.05);BB={}
    for n,z in S_:b=W_[n];d=b.C[:,:2].mean(0)-PC[:2];L=np.linalg.norm(d);tm=next(q/60 for q in range(200) if rad(q/60)>L);BB[n]=(b,z,tm,nrm(A(*d,0)),Burst_(b.N,b.C,(*b.C[:,:2].mean(0),z),tm,nrm(A(*d,.1)),26,6.,ord(n),6,7,.01))
    pl=[Plume(PC*A(1,1,0)+A(math.cos(q)*30,math.sin(q)*30,0),46,.16,17,(math.cos(q),math.sin(q),.9),.4,1.7,5.,seed=int(q*9)) for q in np.linspace(0,6.283,13)[:-1]]
    def bl(t):
        L=giant(t,None,turn=0,body=(10,0,0),head=(12,0,0),**palms(.02,.14*math.exp(-t*4),t)).meshes()
        for n,(b,z,tm,d,B_) in BB.items():
            R=np.repeat(np.eye(3)[None],b.N,0);C_=b.C.copy();u=max(0,t-tm);up=(b.C[:,2]>z)&~B_.m
            if u>0:R,C_=topple(b.C,C_,R,(*b.C[:,:2].mean(0),z),np.cross(A(0,0,1),d),.5*u+2.6*u*u,up);C_[up]+=d*14*u
            R,C_,own=B_.at(t,b.C,R,C_);L.append(b.mesh(R,C_,None,own))
        return L+still('e','d')+[q.mesh(t) for q in pl]
    c=quake(C((0,(-62,-52,7),(4,36,31),27,-3),(T,(-58,-56,8.5),(4,36,29),25.5,1)),[(0,.05,3.5)],.002)
    def post(im,t,s):
        def f(c_):
            for i,(z,w_,cl) in enumerate(((42,2.2,CREAM),(42,.9,'FF2B40'),(.3,1.5,CREAM))):R=rad(t-.04*(i==1))*(.94 if i==1 else 1);ringf(c_,s,(PC[0],PC[1],z),R,w_*(1-.75*t/T),brk=.05,seed=int(t*15)+i)
        im=over(im,f);return look_(zoom(im,s,t,P2(s,PC)[0],.9*math.exp(-t*2.4),60,420,61,.55,w=1.1))
    return cam([],bl,c,(0,30,150),post=post)
def fracture(c,s,O,X,Y,k,seed=0,w=.034,cols=('FF2B40','FFF6D8'),n=7,L=5.):   # light getting out through stone: straight, sharp, branching
    r=np.random.default_rng(seed);J=[]
    for i in range(n):
        a=6.283*i/n+r.uniform(-.3,.3);p=np.zeros(2);l=L*r.uniform(.55,1.);m=6
        for q in range(m):
            b=a+r.choice([-1,1])*r.uniform(.25,.85);e=p+np.array([math.cos(b),math.sin(b)])*l/m*r.uniform(.6,1.3);J.append((p,e,(q+1)/m,1-.13*q))
            if q in(1,3):b2=b+r.choice([-1,1])*r.uniform(.6,1.1);J.append((e,e+np.array([math.cos(b2),math.sin(b2)])*l/m*1.3,(q+2.2)/m,.45))
            p=e
    for z_,(cl,q) in enumerate(zip(cols,(3.,1.1))):
        for p,e,at,wd in J:
            g=min(1.,max(0.,(k*1.15-at+1/6)*6))
            if g<=0:continue
            a,b=P2(s,O+X*p[0]+Y*p[1]),P2(s,O+X*(p[0]+(e[0]-p[0])*g)+Y*(p[1]+(e[1]-p[1])*g))
            if a is None or b is None:continue
            pt=strk(cl,max(1.,w*q*wd*s.l/36*1920/a[1]*2));pt.setStrokeCap(skia.Paint.kSquare_Cap);pt.setStrokeJoin(skia.Paint.kMiter_Join);c.drawLine(*a[0],*b[0],pt)
@shot('s13',.80)
def s13(T):
    k=lambda t:S01((t-.18)/.5)
    def bl(t):return giant(t,None,turn=0,body=(10,0,0),head=(12,0,0),**palms(.02+.10*k(t),.02+.16*k(t),t)).meshes()+still('d','e')
    c=quake(C((0,(-5.4,17.2,41.2),(2.6,27,41.8),29,-4),(T,(-3.6,18.6,41.6),(2.8,27,41.9),34,3)),[],.0)
    def post(im,t,s):
        g=k(t);O=PC+A(-3.15-.1*g,-2.0,.2)
        if g>0:im=over(im,lambda c_:(fracture(c_,s,PC+A(-3.12-.1*g,-.3,.3),A(0,1,0),A(0,0,1),g,3,L=4.4),fracture(c_,s,PC+A(-1.5,-2.95,-.2),A(1,0,0),A(0,0,1),g*1.1,5,L=4.2),fracture(c_,s,PC+A(1.5,-2.95,.6),A(1,0,0),A(0,0,1),g,9,L=3.8)));im=flare(im,s,PC+A(0,-3,0),.75*g*(1+.2*math.sin(t*70)),(1.,.45,.35),1.3,rays=5,seed=int(t*15)*.4)
        return look_(zoom(im,s,t,P2(s,PC+A(0,-3,0))[0],.9*g,58,520,71,.5,w=1.2))
    return cam([],bl,c,(0,35,80),post=post)
@shot('s14',.83)
def s14(T):
    PT=('lha','rha','lfi','rfi','lth','rth');giant(0,None,turn=0,body=(10,0,0),head=(12,0,0),**palms(.1));BB={n:Burst_(KP.B[n].N,KP.place(n)[1],PC+A(0,-1.4,0),0.,(0,.55,.10),40,30.,i,5,11,.0) for i,n in enumerate(PT)}
    ch_=[chips(PC+A(0,1,0),150,0.,50,90,.36,(CRM_,CR2,PLM,SCA),d=(0,.5,.2),cone=1.1,away=True)]+[chips(PC+A(q*2.6,-.6,.2),34,0.,44,92+q,.4,(CRM_,CR2,PLM),d=(q,-.05,.25),cone=.30) for q in(-1,1)]
    p=path3([(0,3,26.4,41.8),(.45,3,24.2,42.4),(.9,3.2,22.,41.6)]);a=Free([(-1,TUCK),(0,WIDE,2.4),(.46,dict(PUSH,lz=.10,rz=.16),1.5)],[(0,'angry'),(.42,'bored')],lambda t:(p(t),aim((-.1,-1,0))),seed=22,wind=lambda t:(5,20,7))
    def fx(t):
        def f(n,C_,R,T_):
            if n not in BB:return None
            R,T_,own=BB[n].at(t,None,R,T_,-99);return R,T_,own,None
        return f
    def bl(t):return giant(t,None,turn=0,body=(10-24*E3(t/.5),0,0),head=(12-34*E3(t/.4),0,8*t),**{k:v for k,v in palms(.1+13*E3(t/.35)).items()}).meshes(fx(t))+[f(t) for f in ch_]+still('d','e')
    c=quake(C((0,(3.5,22.6,41.2),(3,27,42.1),21,5),(.25,(3.4,20.4,41.0),(3,26,42.3),21,1),(T,(2.4,19.4,41.3),(3,24,42.2),25,-8)),[(0,.09,4.5)],.004)
    def post(im,t,s):
        k=int(round(t*30));q=P2(s,p(t))[0]
        if k in(0,1):return impact(im,s,q,k,77,red='FF2B40')
        im=over(im,lambda c_:[ringf(c_,s,PC,2+34*E3(t/.55)*z,.8*(1-t/.6)*z,(.2*z,-1,.3-.4*z),brk=.08,seed=int(t*15)) for z in(1,.62)]) if t<.55 else im;return look_(near_(zoom(im,s,t,q,1.25*math.exp(-t*1.6),76,430,81,.6,w=1.5),t,[(.08,500,500,-2600,-1300,110),(.1,1400,540,2900,700,130),(.26,1400,700,2500,1500,120)],5))
    return cam([a],bl,c,(0,35,90),post=post,pre=lambda im,t,s:im,key=KEY(p,.7))
# ================================================================ 15  up the arm
ARM=(A(10.5,29.5,41.5),A(21.,43.,41.),A(15.2,52,44.4))
@shot('s15',.93)
def s15(T):
    P_=[ARM[0]+A(0,0,4.3),ARM[0]*.5+ARM[1]*.5+A(-.3,0,4.9),ARM[1]+A(-1.2,0,4.6),ARM[1]*.45+ARM[2]*.55+A(-3.4,-3.6,8.0),ARM[2]+A(-5.,-6.,11.5)];p=path3([(-.06+.27*i,*q) for i,q in enumerate(P_)]);tn=lambda t:nrm((p(t+.04)-p(t-.04))*A(1,1,.35))
    a=Free([(0,RUN)],[(0,'bored')],lambda t:(p(t)+A(0,0,.93),aim(tn(t))),walk=sprint(5.2),seed=24);cs=[chips(p(j*.07)+A(0,0,-.1),16,j*.07+.04,15,100+j,.34,(PLM,PL2,CRM_),d=(0,-.5,1),cone=.7) for j in range(-1,14)]
    def bl(t):return giant(t,None,turn=0,body=(2,0,LIN(6,-8,t)),head=(8,0,LIN(26,40,t)),ra=(tuple(ARM[0]),(1,-.2,.1)),lua=(-40,30,0),lfa=(-50,0,0)).meshes(hide=('lha','rha','lfi','rfi','lth','rth'))+still('d','g','f')+[f(t) for f in cs]
    def cm(t):q=p(t);d=tn(t);u=t/T;sd=np.cross(d,A(0,0,1));return q-d*(2.9-1.2*u)+sd*(1.7-4.2*u)+A(0,0,1.35+.9*math.sin(u*3.1)),q+d*(2.6-1.*u)+A(0,0,1.05+.3*u),19,-14+28*u
    def post(im,t,s):z=P2(s,p(t)+tn(t)*30);return look_(near_(zoom(im,s,t,z[0] if z else (960,540),1.,64,520,91,.64,w=1.25),t,[(.2,900,1100,-1800,-3000,80),(.45,1200,1100,1500,-3300,100),(.7,700,1100,-2300,-2700,90)],7))
    return cam([a],bl,quake(cm,[],.012),(10,40,70),post=post,pre=lambda im,t,s:trail(im,s,a.P,t,.3,.24),key=KEY(lambda t:p(t)))
DOOR=GO+A(0,-7.2,42.8)
@shot('s16',.57)
def s16(T):   # straight at us
    p=path3([(0,DOOR[0]+.95,DOOR[1]-6.6,DOOR[2]+3.0),(.30,DOOR[0]+.6,DOOR[1]-3.9,DOOR[2]+1.4),(.57,DOOR[0]+.15,DOOR[1]-1.55,DOOR[2]+.25)])
    fl=lambda t:math.radians(330*(1-S01(t/.24)))   # one somersault, then the arm goes back, then it comes
    def up(t):q=fl(t);f=nrm(A(-.12,1,-.25));u=nrm(A(0,.25,1));return f*math.cos(q)-u*math.sin(q),f*math.sin(q)+u*math.cos(q)
    a=Free([(0,TUCK,3.),(.16,WIDE,3.),(.25,COIL,2.6),(.44,HIT,3.)],[(0,'bored'),(.30,'angry')],lambda t:(p(t),aim(*up(t)),p(t+.02)-p(t),1.25),seed=26,scarf='wrap')
    def cm(t):return DOOR+A(.35,1.1,.2),p(t)+A(0,0,.25),44-20*S01(t/T),-10+16*t/T
    def post(im,t,s):q=P2(s,a.p);return look_(zoom(im,s,t,q[0] if q else (960,540),1.25,84,360,95,.66,w=1.7))
    return cam([a],lambda t:still('a','b','c','f','g'),quake(cm,[],.010),(0,20,90),post=post,pre=lambda im,t,s:trail(im,s,a.P,t,.36,.22),key=lambda t:(tuple(DOOR+A(-2.4,2.,3.)),tuple(p(t)),40,22,(1.,.95,.9)))
# ================================================================ 17  the punch
HOLE=lambda C_,o=DOOR,r=5.2:np.linalg.norm((C_-o)*A(1,0,1),axis=1)<r
@shot('s17',.37)
def s17(T):
    hit=.0667;p=path3([(0,DOOR[0],DOOR[1]-2.3,DOOR[2]+.1),(hit,DOOR[0],DOOR[1]-1.15,DOOR[2]-.35),(.4,DOOR[0],DOOR[1]-.7,DOOR[2]-.4)])
    a=Free([(0,COIL),(.02,HIT,3.4)],[(0,'angry')],lambda t:(p(t),aim((0,1,0))),seed=28,scarf='wrap');giant(0,None,turn=0);R,C_=KP.place('body');m=HOLE(C_)&(C_[:,1]<DOOR[1]+3.);B_=Burst_(len(C_),C_,DOOR+A(0,-2.4,0),hit,(0,1,0),30,9.,3,2,10,.006,m=m);cs=chips(DOOR,60,hit,24,130,.3,(SCA,CRM_,PLM),d=(.5,-.6,.3),cone=.55)
    def fx(t):return lambda n,C0,R,T_:(lambda z:(z[0],z[1],z[2],None))(B_.at(t,None,R,T_,-99)) if n=='body' else None
    def bl(t):return giant(t,None,turn=0,body=(0,0,0),lua=(-20,20,0),rua=(-20,-20,0)).meshes(fx(t),hide=('lha','rha','lfi','rfi','lth','rth'))+[cs(t)]
    def cm(t):q=DOOR+A(0,-1.1,-.2);u=t/T;return q+A(-3.7,-3.9-.5*u,.35),q+A(-.15,-.15,.1),33-3*u,-7+3*u
    def post(im,t,s):
        k=int(round((t-hit)*30));q=P2(s,DOOR+A(0,-.3,-.05))[0]
        if k in(0,1,2):return impact(im,s,q,k,140,red='FF2B40',n=96)
        return look_(zoom(im,s,t,q,1.4,90,330,141,.6,w=1.6))
    return cam([a],bl,quake(cm,[(hit,.12,5)],.004),(0,45,60),post=post,key=KEY(p,.6))
@shot('s18',1.47)
def s18(T):   # it comes out of the other side
    giant(0,None,turn=0);R,C_=KP.place('body');m=HOLE(C_,DOOR,5.6);B_=Burst_(len(C_),C_,DOOR,.02,(0,1,.04),92,30.,5,3,9,.004,m=m);X0=GO+A(0,7,42.8)
    cs=[chips(X0,230,.02,115,150,.95,(CRM_,CR2,PLM,SCA),d=(0,1,.05),cone=.30),chips(X0,90,.06,60,151,1.3,(CRM_,PLM),d=(0,1,.1),cone=.6)];pl=Plume(GO*A(1,1,0)+A(0,14,0),260,.08,30,(0,.25,1),.35,2.2,8.,(0,190,0),run=.42,life=1.2,seed=9)
    a=Free([(0,HIT)],[(0,'bored')],lambda t:(DOOR+A(0,-.4,-.4),aim((0,1,0))),seed=30)
    def fx(t):return lambda n,C0,R,T_:(lambda z:(z[0],z[1],z[2],None))(B_.at(t,None,R,T_,-99)) if n=='body' else None
    lean=lambda t:-4*E3(t/.2)-7*S01((t-1.0)/.6)
    def bl(t):return giant(t,None,turn=0,hips=(lean(t),0,0),body=(0,0,0),head=(-22*E3(t/.15)+30*S01((t-.8)/.5),0,0),lua=(24*E3(t/.2),24,0),rua=(24*E3(t/.2),-24,0)).meshes(fx(t),hide=('lha','rha','lfi','rfi','lth','rth'))+[f(t) for f in cs]+[pl.mesh(t)]+still('d')
    c=quake(C((0,(-66,38,12),(3,70,39),26,4),(T,(-72,32,14),(3,66,36),24.5,-2)),[(0,.07,3.2)],.002)
    def post(im,t,s):
        def f(c_):
            for i,(y,R_) in enumerate(((10,9),(34,16),(66,25),(108,36))):
                u=(t-.02-i*.05)/1.1
                if 0<u<1:ringf(c_,s,X0+A(0,y+22*E3(u),0),R_*(.35+.95*E3(u*1.6)),1.7*(1-u)**1.2,(0,1,0),CREAM if i%2==0 else 'FF2B40',brk=.06,seed=int(t*15)+i)
        im=over(im,f);k=.95*math.exp(-t*2.2);q=P2(s,X0);im=zoom(im,s,t,q[0],k,60,380,155,.6,w=1.2)
        if t<.75:im=dash(im,s,t,(1,-.01),.8*(1-t/.75),46,156,.55,None,1.2)
        return look_(im)
    return cam([a],bl,c,(0,90,170),post=post)
FH=GO+A(-6.,0,0)   # it goes over sideways, off its left foot
def fallen(t_,hide_hole=True):   # the whole giant, turned t_ degrees about its ankle
    giant(0,None,turn=0,hips=(-5,0,0),head=(20,0,-12),lua=(20,46,0),rua=(10,-58,0),lfa=(-24,0,0),rfa=(-30,0,0));m=HOLE(KP.place('body')[1],DOOR,5.6);Q=RY(-t_);L=[]
    for n in KP.M:
        if n in('lha','rha','lfi','rfi','lth','rth'):continue
        R,T_=KP.place(n)
        if n not in('lsl',):R=np.einsum('ij,njk->nik',Q,R);T_=(T_-FH)@Q.T+FH
        L.append(KP.B[n].mesh(R,T_,~m if n=='body' else None,None))
    return L
HOLE0=lambda an:FH+RY(-an)@(DOOR-FH)
@shot('s19',1.20)
def s19(T):   # down it goes, across two towers
    an=lambda t:80*(max(0,t+.27)/1.10)**2.7 if t<.83 else 80.;tm=.83;W_=TW();BB={}
    for n,z,tq in(('a',33.,.61),('e',41.,.53)):b=W_[n];p=(*b.C[:,:2].mean(0),z);BB[n]=(b,p,tq,Burst_(b.N,b.C,p,tq,(-1,-.1,-.1),34,15.,ord(n),8,8,.012))
    pl=[Plume((-8,52,0),210,tm,46,(0,-.12,1),.36,2.6,11.,(-58,0,0),cols=(('F4FFFA',1.),('A6F2DE',1.),('4FC9C0',0.)),life=1.4,seed=12),Plume((-12,44,0),110,tm+.02,26,(0,-1,.55),.35,1.8,6.,(-46,0,0),cols=(('F4FFFA',1.),('A6F2DE',1.),('4FC9C0',0.)),life=1.1,seed=13)]
    cs=[chips((x,46,8),60,tm,36,170+i,1.1,(CRM_,PLM,CR2),d=(-.1,-.5,1),cone=.7) for i,x in enumerate((-18,-44))]+[chips(BB[n][1],60,BB[n][2],30,180+i,.9,(CRM_,PLM),d=(-1,-.3,.4),cone=.7) for i,n in enumerate(BB)]
    def bl(t):
        L=fallen(an(t))
        for n,(b,p,tq,B_) in BB.items():
            R=np.repeat(np.eye(3)[None],b.N,0);C_=b.C.copy();u=max(0,t-tq);up=~B_.m
            if u>0:R,C_=topple(b.C,C_,R,(p[0],p[1],-1),(.12,-1,0),.45*u+2.2*u*u,up)
            R,C_,own=B_.at(t,b.C,R,C_);L.append(b.mesh(R,C_,None,own))
        return L+still('d')+[q.mesh(t) for q in pl]+[f(t) for f in cs]
    c=quake(C((0,(2,-26,2.2),(1,52,37),21,-7),(.67,(-3,-25,2.4),(-14,52,24),20,1),(T,(-6,-24,3.),(-20,52,15),20.5,5)),[(tm,.12,3.2),(.57,.03,6)],.004)
    def post(im,t,s):
        k=int(round((t-tm)*30))
        if k==0:return impact(im,s,P2(s,(-28,50,4))[0],0,171,red='FF2B40',subj=cv2.resize((s.dep<110).astype(np.uint8),(W,H))>0)
        if t>tm:im=over(im,lambda c_:ringf(c_,s,(-26,50,.3),16+110*E3((t-tm)/.6),1.6*(1-(t-tm)/.6),brk=.05,seed=int(t*15)));im=zoom(im,s,t,P2(s,(-28,50,4))[0],.8*math.exp(-(t-tm)*4),50,520,173,.55)
        elif t>.15:im=dash(im,s,t,(-1,.5),.5*S01((t-.15)/.5),44,174,.6,None,1.1)
        return look_(near_(im,t,[(tm+.06,1500,900,-2600,-1500,120),(tm+.12,900,1000,900,-2900,100)],8))
    return cam([],bl,c,(-15,45,130),post=post)
# ================================================================ 20  quiet
@shot('s20',1.50)
def s20(T):
    LY=fallen(80);td=.23;p=path3([(-.1,2.2,5.,17),(td,2.2,1.6,.93)]);dn=A(2.2,1.6,.93)
    a=Free([(0,PUSH),(td-.10,dict(LANDC,hz=-.44,rz=.42,ry=.34),2.6),(.86,dict(CALM_,hp=4),.75)],[(0,'bored')],lambda t:(p(t) if t<td else dn,aim((-.18,-1,0)),p(t+.02)-p(t),1.25 if t<td else 1.),seed=32,wind=lambda t:(6.5,3-9*math.exp(-max(0,t-td)*2),1.2+1.5*math.sin(t*5)))
    pl=[Plume(dn*A(1,1,0),90,td,12,(0,0,1),.9,.42,1.7,seed=14,life=.8),Plume((-10,62,0),150,-.25,34,(0,0,1),.4,2.6,8.,(30,30,0),life=1.5,seed=16)];rn=[Plume((x,y,.05),16,t0,9,(0,0,1),.5,.4,1.5,seed=int(x*7+y+99)) for x,y,t0 in((-5,11,.42),(8,14,.55),(-9,20,.75),(12,24,.9),(5.5,9,1.05),(-3.5,16,1.2))];sk=[chips((x,y,26*((t0)**2)*.5*1.0+.2),3,-.0,.6,190+i,.55,d=(0,0,-1),cone=.2) for i,(x,y,t0) in enumerate(((-5,11,.42),(8,14,.55),(-9,20,.75),(12,24,.9),(5.5,9,1.05),(-3.5,16,1.2)))]
    def bl(t):return LY+still('d','c')+[q.mesh(t) for q in pl+rn]+[f(t) for f in sk]
    c=quake(C((0,(1.0,-2.2,.55),(1.9,5,2.6),21,-6),(td,(1.0,-2.2,.45),(1.9,5,1.3),22,-4),(.8,(1.15,-1.9,.6),(2.0,5,1.35),23,-1),(T,(1.3,-1.6,1.0),(2.1,5,1.95),25,1)),[(td,.07,5)],.002)
    def post(im,t,s):
        if td<=t<td+.45:im=over(im,lambda c_:[ringf(c_,s,(dn[0],dn[1],.06),.6+9*E3((t-td)/.5)*z,.16*z*(1-(t-td)/.5),brk=.08,seed=int(t*15)) for z in(1.,.6)]);im=zoom(im,s,t,P2(s,dn-A(0,0,.8))[0],.8*math.exp(-(t-td)*7),50,520,195,.55)
        if t<td:im=dash(im,s,t,(0,1),.9,46,196,.6,None,1.2)
        return look_(im)
    return cam([a],bl,c,(0,20,60),post=post,pre=lambda im,t,s:trail(im,s,a.P,t,.24,.2) if t<td+.2 else im,key=KEY(dn))
# ---- the hole in its chest, at the water's edge.  He is outside (-y), it is dark inside (+y)
O2=A(0,0,2.05)
def rim_():
    r=np.random.default_rng(4);b=Blk();ring=lambda R,a,y:O2+A(math.cos(a)*R,y,math.sin(a)*R)
    for x in range(-9,10):   # the wall of the chest, broken open
        for z in range(-3,8):
            p=A(x*1.45+(.72 if z%2 else 0),0,2.0+z*.98);d=np.linalg.norm((p-O2)*A(1,0,1))
            if d<2.75:continue
            k=r.uniform(-.10,.10)+(.42*math.exp(-(d-2.7)*1.3))*r.uniform(-1,1);b.box(tuple(p+A(0,.55+k,0)),(.71,.55,.475),[CRM_,CR2,CRM_,CRM_][(x*3+z*5)%4],yaw=r.uniform(-1,1)*18*math.exp(-(d-2.7)*1.1))
    for i in range(26):   # teeth round the edge
        a=6.283*i/26+r.uniform(-.06,.06);R=2.62+r.uniform(-.28,.22);q=np.array([(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-.5,-.8,1),(.5,-.8,1),(.5,.8,1),(-.5,.8,1)],float)*A(.36,.42,.40)*r.uniform(.7,1.3,(8,3));b.add([q@(RY(90-math.degrees(a))).T+ring(R,a,.45+r.uniform(-.2,.3))],[CRM_,CR2,PLM,CRM_][i%4])
    for i,(x,z,ro) in enumerate(((-3.3,.2,14),(3.3,-.5,-28),(-2.4,-1.5,70))):   # what's left of the red doors
        q=np.array([(-.7,-.16,-1.3),(.7,-.16,-1.3),(.7,.16,-1.3),(-.7,.16,-1.3),(-.7,-.16,1.3),(.5,-.16,.9),(.5,.16,.9),(-.7,.16,1.3)],float);b.add([q@RY(ro).T+O2+A(x,-.45,z-.8)],SCA)
    for z,w,d in((10.2,16.,2.4),):b.box((0,-.6,z),(w,d,.5),PLM,tap=.92);b.box((0,-.9,z+.9),(w*.9,d*.8,.5),PL2,tap=.9)
    b.box(tuple(O2+A(0,4.6,0)),(4.2,.3,4.2),DRK);b.box(tuple(O2+A(0,2.8,-2.05)),(4.2,2.2,.42),PLM)   # inside
    for sg in(-1,1):b.box(tuple(O2+A(sg*3.5,2.8,0)),(.3,2.2,4.),DRK)
    b.box(tuple(O2+A(0,2.8,3.6)),(4.,2.2,.3),DRK)
    for i in range(9):b.box((r.uniform(-7,7),r.uniform(-4.6,-1.4),r.uniform(-.1,.15)),(r.uniform(.25,.8),r.uniform(.25,.7),r.uniform(.15,.4)),[CRM_,PLM,SCA][i%3],yaw=r.uniform(0,90))
    return b.done().mesh()
RIM_=once(rim_)
def cellar_():   # where it lived: a hundred years counted on the wall, the works that moved the giant, and one toy
    r=np.random.default_rng(11);b=Blk();LI=('B49BEE',0.);LG=('FFE08A',2.)
    def slab(c,h,ro,col,g=None):   # a flat bar in the plane of the back wall
        q=np.array([(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)],float)*np.array(h,float);b.add([q@RY(ro).T+A(*c)],col,g)
    for row in range(4):   # days, in fives
        x=-3.0+r.uniform(-.1,.1)
        while x<2.9:
            z=1.15+row*.72+r.uniform(-.04,.04);far=abs(x+.25)<.62 and row==0
            if not far:
                for k in range(4):slab((x+k*.105,4.285,z),(.017,.012,.19*r.uniform(.85,1.1)),r.uniform(-7,7),LI)
                slab((x+.16,4.272,z),(.017,.012,.29),58+r.uniform(-6,6),LI)
            x+=.74+r.uniform(-.03,.05)
    def gear(c,R,n,col,ro=0.):
        for i in range(n):a=ro+360*i/n;q=math.radians(a);slab((c[0]+math.sin(q)*R*.86,c[1],c[2]+math.cos(q)*R*.86),(R*3.1416/n*.62,.10,R*.20),a,col)
        for i in range(12):a=360*i/12;q=math.radians(a);slab((c[0]+math.sin(q)*R*.70,c[1]-.02,c[2]+math.cos(q)*R*.70),(R*.20,.09,R*.10),a,col)
        for i in range(3):slab((c[0],c[1]-.01,c[2]),(R*.07,.07,R*.68),ro+60*i,col)
        slab((c[0],c[1]-.10,c[2]),(R*.16,.10,R*.16),45,GLD_)
    gear((-2.75,3.7,3.55),1.35,16,PLM,6);gear((-3.0,3.4,1.35),.80,11,PL2,0);gear((2.85,3.6,3.0),1.55,18,PLM,3);gear((2.55,3.2,1.0),.55,9,SCA,8)
    for sg in(-1,1):   # ribs
        for y in(1.0,2.35,3.7):b.box((sg*3.05,y,2.3),(.16,.17,2.0),PL2);b.box((sg*2.6,y,4.35),(.62,.17,.16),PL2)
    for x,y,z in((-1.35,3.1,3.05),(1.30,2.6,3.35)):b.box((x,y,z+.62),(.012,.012,.55),PL2);b.ring((x,y,0),8,.17,.17,z-.16,z+.10,LG);b.ring((x,y,0),8,.21,.13,z+.10,z+.18,SCA,ri=.01);b.ring((x,y,0),8,.13,.19,z-.22,z-.16,SCA,ri=.01)
    return b.done().mesh()
CELL_=once(cellar_)
def toy_():   # the giant, as he made it, out of scraps
    b=Blk();x,y,z=.62,1.38,.42;B=lambda c,h,col,**k:b.box((x+c[0],y+c[1],z+c[2]),h,col,yaw=14,**k)
    for sg in(-1,1):B((sg*.055,0,.06),(.036,.045,.06),CRM_);B((sg*.155,-.01,.19),(.030,.036,.075),CRM_)
    B((0,0,.19),(.115,.062,.075),PLM);B((0,-.06,.20),(.036,.008,.036),SCA);B((0,0,.283),(.15,.08,.018),PL2,tap=.8);B((0,0,.335),(.045,.045,.036),PLM);B((0,-.044,.337),(.026,.006,.011),SCA)
    for sg in(-1,1):B((sg*.045,0,.40),(.010,.010,.036),GLD_,shx=sg*.02,tap=.4)
    return b.done().mesh()
TOY_=once(toy_)
SIT=D(hz=-.70,bend=30,hp=12,lx=-.10,rx=.10,ly=-.44,ry=-.44,lz=-.46,rz=-.50,lax=-.10,rax=.10,lay=-.40,ray=-.40,shr=.03)
SEAT=O2+A(0,1.55,-1.62)
def little(F,K=(),seed=40):return Free([(0,SIT)]+list(K),F,lambda t:(SEAT+A(0,0,.93*.60),aim((0,-1,0))),seed=seed,k=.60,scarf=False,lively=.35)
wk=lambda y:(0,y,.93)
@shot('s21',1.10)
def s21(T):   # he goes to look
    y=lambda t:LIN(-8.4,-2.75,1-(1-min(1,t/.98))**1.35);a=Free([(0,dict(CALM_,hp=-2)),(.80,dict(CALM_,hp=2,bend=4),1.)],[(0,'bored')],lambda t:(A(.1,y(t),.95),aim((0,1,0))),walk=lambda t:D(ph=t*2.0,step=.38*max(.08,1-max(0,t-.74)*4),run=0.) if t<.96 else None,seed=34,wind=(3.2,.8,.3),sp=1.)
    c=C((0,(-2.7,-10.4,.55),(.1,-2.,2.3),23,-4),(T,(-1.7,-7.6,.9),(.15,-.6,1.95),24,1));w_=[Plume((.1,y(q),.02),12,q,4.,(0,0,1),.9,.16,.6,seed=int(q*50),life=.4) for q in(.12,.37,.62,.87)]
    return cam([a],lambda t:[RIM_()]+[q.mesh(t) for q in w_],c,(0,0,40),post=lambda im,t,s:look_(im),key=KEY(lambda t:(.1,y(t),1.4),.35))
@shot('s22',1.63)
def s22(T):   # what they put in it
    b=little([(0,'closed'),(.86,'bored'),(1.0,'worry')],[(.74,dict(SIT,hp=-14,bend=16),.9)]);a=Free([(0,dict(CALM_))],[(0,'bored')],lambda t:(A(.1,-2.75,.95),aim((0,1,0))),seed=35,wind=(3.2,.8,.3),sp=1.)
    c=C((0,(.95,-4.6,1.95),(.05,1.4,1.3),28,2),(.62,(.62,-1.9,1.55),(.0,1.5,.98),33,1),(T,(.12,-.05,1.12),(0,1.55,.92),35,0))
    return cam([a,b],lambda t:[RIM_(),CELL_(),TOY_()],c,(0,0,40),post=lambda im,t,s:look_(im),key=lambda t:((-1.6,-5.2,5.4),tuple(SEAT+A(0,0,.5)),38,18,(1.05,.98,.85)),hk=.9)
@shot('s23',1.97)
def s23(T):   # and for the first time all day, his face moves
    a=Free([(0,dict(CALM_)),(.50,dict(CALM_,hp=-6,bend=-7,lx=-.24,rx=.24,ly=-.12,ry=-.12,lz=.12,rz=.12,shr=.03),1.5)],[(0,'bored'),(.48,'shock'),(1.35,'worry')],lambda t:(A(.1,-2.75,.95),aim((0,1,0))),seed=35,wind=(3.2,.8,.3),sp=1.)
    b=little([(0,'worry')]);c=quake(C((0,(-1.0,4.1,1.75),(.1,-2.75,1.55),21,-3),(.46,(-.95,3.2,1.75),(.1,-2.75,1.6),23,-2),(1.1,(-.55,.2,1.7),(.1,-2.75,1.68),27,-1),(T,(-.05,-1.35,1.7),(.1,-2.75,1.74),31,0)),[(.48,.018,8)],0.)
    return cam([a,b],lambda t:[RIM_(),TOY_()],c,(0,0,40),post=lambda im,t,s:look_(im),key=lambda t:((.6,1.4,2.4),(.1,-2.75,1.5),30,14,(.62,.58,.66)),hk=.8)
ORDER='s1 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 s12 s13 s14 s15 s16 s17 s18 s19 s20 s21 s22 s23'.split()
if __name__=='__main__':
    import traceback
    st=int(sys.argv[3])
    for n in sys.argv[4:]:
        try:
            f=SH[n](DU[n]);N_=round(DU[n]*30)
            for i in range(N_):
                if i%st==0 or (st>1 and i==N_-1):
                    p=f'{OUT}/{n}_{i:03d}.jpg'
                    if st==1 and os.path.exists(p):[z.at(i/30) for z in f.acts];continue
                    im=f.frame(i/30);cv2.imwrite(p,(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8),[1,96])
                else:[z.at(i/30) for z in f.acts]
        except Exception:print('ERR',n,traceback.format_exc()[-700:],flush=True)

