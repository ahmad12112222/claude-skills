# ---- throws
def tank(e,yaw):
    A=ps(e,yaw,y=.02,z=-.07,hip=(-10,6,0),chest=(-18,14,0),head=(10,-6,0),R=((-.20,-.34,.92),(.3,-.8,.3)),L=((.16,-.34,.92),(-.4,-.8,.2)),fL=(.05,-.12,0),fR=(-.06,.14,0))
    B=ps(e,yaw,y=.20,z=-.03,hip=(-34,-8,0),chest=(-62,-20,-6),head=(34,8,0),R=((-.40,.46,1.36),(-.2,.5,.8),(-1,.2,.3)),L=((.24,-.60,1.30),(.1,-1,.2)),fL=(.03,-.34,.34,0,-24),fR=(-.08,.22,0,-20))
    C=ps(e,yaw,y=-.34,z=-.10,hip=(22,14,0),chest=(38,26,4),head=(-20,-10,0),R=((-.10,-.84,1.34),(.1,-1,.0),(-1,.2,.3)),L=((.38,.10,.92),(.5,.6,-.2)),fL=(.05,-.62,0),fR=(-.08,.24,.05,-20,38))
    D=ps(e,yaw,y=-.42,z=-.20,hip=(30,26,0),chest=(58,50,8),head=(-30,-32,0),R=((.24,-.72,.46),(.4,-.6,-.7),(-1,.2,.3)),L=((.34,.42,1.02),(.4,.8,.3)),fL=(.05,-.66,0),fR=(-.10,.40,.34,-20,66))
    return A,B,C,D
def pal(e):M_=e.W@e.B['hand.R'];return M_@V((0,.11,0))
SHK=dict(by=1.5,mood=-1.2,lid=1.4,vis='O')
def react_all(L,t):   # L = (person, body turn, [(time, reaction)...], number): everyone answers in their own way, at their own moment
    for e,yw,ks,n in L:
        if not hasattr(e,'KS'):e.KS=[(0,cp(e.P0))]+[(a,react(e,yw,k)) for a,k in ks]
        P=poses(e.KS,t,d=.12);P=alive(P,t,n) if t<ks[0][0]-.1 else breathe(P,t,n,1.5);j=ks[0][0]
        if t>j-.12:P=hop(P,t-j,.035,.20)
        on=t>j-.04;solo(e,P,dict(SHK,vis='O' if t<j+.5 else 'E') if on else dict(lid=.1) if blinkat(t+n*.37,.5) else {})
def ball_(o,p,v=(1,0,0),k=1.):   # stretched along its path
    v=V(v);R_=v.to_track_quat('X','Z').to_matrix().to_4x4() if v.length>.01 else Matrix.Identity(4);o.matrix_world=Matrix.Translation(V(p))@R_@Matrix.Diagonal((k,k**-.5,k**-.5,1))
G1=dict(tr=1.02,tc=1.28)
@act_
def g1():
    T_=side('TANK_g',(-2.75,.1,0),66,lw=1.0,face=dict(mood=-.6,vis='E',brow=1));m=side('MILO_g',(3.45,.9,0),-34,lw=1);cr=crowd();inkyset('stand',-52,'calm',fit='street',lw=.95,px=2.05,py=.1);h.O=(2.05,.1,0);B=ball0();db_();tr,tc=G1['tr'],G1['tc']
    A,W,C,D=tank(T_,66);TK=[(0,A),(.22,W,dict(d=.18)),(.94,C,dict(d=.085,ta=.16,ant=.16)),(1.05,D,dict(d=.12))]
    s=lambda **k:ps(h,-52,**k);N0=cp(h.P0);SEE=s(y=.06,chest=(0,-8,0),head=(0,-4,0),L=((.24,-.24,.86),UP,(1,.2,-.6)),R=((-.24,-.22,.84),UP,(-1,.2,-.6)))
    HIT=s(y=.34,z=.06,hip=(0,-22,0),chest=(12,-44,6),head=(22,-44,16),L=((.34,-.46,1.04),(.2,-.9,.5),(1,.2,.4)),R=((-.36,-.40,1.10),(-.2,-.9,.5),(-1,.2,.4)),fL=(.04,-.10,.22,0,-34),fR=(-.04,.24,.03,0,14))
    FLY=s(y=.72,z=-.10,hip=(0,-12,0),chest=(-14,-20,-8),head=(-14,-10,-12),L=((.44,-.10,1.00),(.8,-.3,.4),(1,.2,-.2)),R=((-.46,.02,.92),(-.8,-.1,.2),(-1,.2,-.2)),fL=(.08,.44,0),fR=(-.10,.92,0))
    IK=[(0,N0),(tr+.02,SEE,dict(d=.10,ant=0)),(tc,HIT,dict(d=.07,ant=0,over=.10)),(tc+.24,FLY,dict(d=.16,ant=0,over=.12))]
    RX=[(e,yw,[(tc+a,k)],i) for i,(e,yw,a,k) in enumerate(((cr[0],20,.10,'head'),(cr[1],8,.16,'mouth'),(cr[2],-8,.07,'jump'),(cr[3],-20,.20,'head'),(cr[4],24,.24,'step'),(m,-30,.03,'duck')))];J=jolt((tc,-1.5),(tc+.24,1.1))
    def f(t,u):
        solo(T_,poses(TK,t,drag=.6),dict(mood=-.9,vis='E' if t<.9 else 'A',brow=1.4,lid=.8));p=pal(T_)
        P=poses(IK,t);P=alive(P,t,2) if t<tr-.1 else P
        ink(P,'calm' if t<tr else 'shocked' if t<tc else 'hurt',sw=J(t) if t>tc else sway(t,1.5),t=t)
        a=V((-1.72,-.02,1.52));b=V((1.80,.04,1.32))
        if t<tr:ball_(B,p+V((.03,0,.06)))
        elif t<tc:q=(t-tr)/(tc-tr);ball_(B,a.lerp(b,q),b-a,1.55)
        elif t<tc+.05:ball_(B,V((1.86,.04,1.32)),(1,0,0),.62)
        else:d=t-tc-.05;ball_(B,V((1.80-2.6*d,-.5*d,1.34+2.9*d-5*d*d)),(-1,-.2,.7-2*d),1.12)
        react_all(RX,t);w=snap(t-tr+.02,.16,.05,0);z=snap(t-tc,.07,.3,0);cam_((-1.5+2.3*w,-8,.72),(-1.15+2.35*w,0,1.22),5.7-.35*w-.45*z,-6+9*w-3*z,t,.014);globals()['near']=8
    return f
@act_
def g2():
    cr=crowd(('BEA','LEI_g'));m=side('MILO_g',(.98,1.7,0),-18,lw=1,pz='calm');inkyset('stand',-14,'hurt',fit='street',lw=.55,px=.1);h.O=(.1,0,0);c0=h.headc.copy();th=(4.85-2.35)/1.06;s=lambda **k:ps(h,-14,**k);dn=(0,-.3,-1)
    BK=s(y=.10,chest=(8,-22,6),head=(16,-34,14),L=((.36,-.20,.92),(.6,-.5,.4)),R=((-.36,-.16,.92),(-.6,-.5,.4)))
    FW=s(y=-.03,z=-.02,chest=(-6,13,-4),head=(-10,15,-10),R=((-.17,-.30,1.16),(.35,-.1,1),(-1,.1,-.5),(0,1,.1)),L=((.24,-.12,.70),dn))
    UPP=s(chest=(0,2,0),head=(4,-6,8),R=((-.24,-.24,1.06),(.2,-.1,1),(-1,.1,-.5)),L=((.24,-.10,.70),dn));LL=s(head=(-26,2,-4),chest=(-6,0,0));RR=s(head=(30,0,5),chest=(8,0,0));CC=s(y=-.02,head=(10,4,0),chest=(0,3,0))
    IK=[(0,BK),(.16,FW,dict(d=.16,over=.22)),(1.35,UPP),(th+.45,LL,dict(d=.10)),(th+.92,RR,dict(d=.12)),(D_-.42,CC,dict(d=.10))];J=jolt((0,1.4),(.24,-1.2),(1.4,.5),(th+.5,.6),(th+1.0,-.7))
    RX=[(cr[0],20,[(0,'head'),(1.5,'step'),(th+.35,'jump')],0),(cr[1],8,[(0,'mouth'),(th+.5,'head')],1),(cr[2],-8,[(0,'jump'),(1.7,'mouth'),(th+.42,'point')],2),(m,-18,[(0,'duck'),(1.15,'mouth'),(th+.28,'jump')],3)]
    def f(t,u):
        k=snap(t-th+.10,.62,.0,0);cl=1-max(0,min(1,k));P=poses(IK,t);w=math.exp(-abs(t-th)*7)*math.sin(t*46);hrot(P,2.4*w,0,1.6*w)
        md,kw=('hurt',{}) if t<1.30 else ('worried',{}) if t<th-.12 else ('shocked',dict(by=22)) if t<th+.40 else ('calm',dict(gx=-1.6,lid=1.05)) if t<th+.92 else ('calm',dict(gx=1.6,lid=1.05)) if t<D_-.42 else ('calm',dict(lid=.9))
        if blinkat(t,1.33,th+.88,D_-.40):kw=dict(kw,lid=.1)
        h.gest('relax','open');ink(P,md,sw=J(t),t=t,crack=round(cl*12)/12 or 0,**kw);react_all(RX,t)
        z=snap(t-th,.10,.25,0);cam_(c0+V((-.25,-4,.10)),c0+V((-.02,0,.15)),1.98-.10*u-.34*z,-5+4*z,t)
    return f
@act_
def g3():
    T_=side('TANK_g',(0,0,0),-8,lw=.8,face=dict(mood=-1,vis='E',brow=1.3));b=side('BEA',(1.9,3.4,0),-14,lw=1,pz='hip2');i_=side('INES_g',(-1.7,3.0,0),16,lw=1,pz='calm');B=ball0();tr=1.62;s=lambda **k:ps(T_,-8,**k)
    HD=((-.36,-.24,.74),(0,-.6,-.4));IDL=s(z=-.02,chest=(0,10,4),head=(0,8,-10),R=HD,L=((.34,-.08,.72),(.2,-.3,-1)))
    NK=s(chest=(8,2,-8),head=(6,-6,20),R=HD,L=((.36,-.10,.74),(.2,-.3,-1)));WP=s(z=-.03,chest=(18,8,0),head=(14,6,-6),R=HD,L=((-.02,-.27,1.34),(-1,-.1,.1),(1,-.2,-.1)))
    WU=s(y=.16,z=-.04,hip=(-26,-6,0),chest=(-54,-16,-6),head=(48,8,0),R=((-.52,.30,1.36),(-.2,.4,.8),(-1,.2,.3)),L=((.50,-.30,.92),(.5,-.8,.1)),fL=(.06,-.16,.22,0,-20),fR=(-.10,.16,0))
    RL=s(y=-.30,z=-.12,hip=(16,16,0),chest=(34,30,0),head=(-18,-16,0),R=((-.12,-.86,1.24),(.1,-1,-.1),(-1,.2,.3)),L=((.44,.14,.90),(.5,.6,-.2)),fL=(.08,-.42,0),fR=(-.10,.26,.05,0,34));_,_,_,D=tank(T_,-8)
    TK=[(0,IDL),(.24,NK,dict(d=.12)),(.66,WP,dict(d=.12)),(1.02,WU,dict(d=.17,over=.10)),(tr-.08,RL,dict(d=.085,ta=.18,ant=.14)),(tr+.06,D,dict(d=.14))];RX=[(b,-14,[(tr-.1,'step')],0),(i_,16,[(1.05,'jump')],1)]
    def f(t,u):
        solo(T_,poses(TK,t,drag=.7),dict(mood=-1.2,vis='E' if t<1.5 else 'A',brow=1.7,lid=.75 if t<1.05 else 1.1));p=pal(T_);a=V((-.12,-.95,1.42))
        if t<tr:ball_(B,p+V((0,-.02,.07)))
        else:q=min(1,(t-tr)/.26);e_=V((.0,-5.3,1.10));ball_(B,a.lerp(e_,q**1.5),e_-a,1.25)
        react_all(RX,t);z=snap(t-1.02,.12,.18,0);y_=snap(t-tr,.10,.2,0);cam_((.05,-5.6,.80),(-.06*z,0,1.17+.09*z),2.95-.35*z+.55*y_,-4+7*z-4*y_,t,.014);globals()['near']=5.6
    globals()['FOCUS']=lambda:T_.W@T_.B['head'].translation;return f
G4=dict(tc=.17)
@act_
def g4():
    T_=side('TANK_g',(-2.35,.3,0),62,lw=1.0,face=dict(mood=-1));m=side('MILO_g',(2.6,1.6,0),-30,lw=1,pz='calm');cr=crowd(('DEV_g',));inkyset('stand',-40,'deadpan',fit='street',lw=.85,px=1.0,py=0);h.O=(1.0,0,0);B=ball0();tc=G4['tc'];_,_,C,D=tank(T_,62)
    TK=[(0,D),(.50,ps(T_,62,y=-.10,chest=(0,4,0),head=(0,-6,0),L=((.30,-.22,.86),UP),R=((-.30,-.22,.86),UP)),dict(d=.16)),(.86,react(T_,62,'duck'),dict(d=.08,ta=.06)),(1.45,react(T_,62,'step'),dict(d=.14))]
    pth=[(tc+.05,(.56,.0,1.30)),(tc+.24,(-1.0,3.2,2.75)),(tc+.50,(3.6,1.2,.20)),(tc+.86,(-2.1,.25,1.62)),(tc+1.10,(-5.6,-.8,2.3))]
    RX=[(cr[0],20,[(tc+.18,'duck'),(1.35,'head')],0),(cr[1],8,[(tc+.24,'duck'),(1.5,'mouth')],1),(cr[2],-20,[(tc+.36,'duck'),(1.42,'jump')],2),(cr[3],24,[(tc+.30,'step')],3),(m,-30,[(tc+.40,'duck'),(1.28,'head')],4)];J=jolt((tc,-1.7));FL=ps(h,-40,head=(3,-5,2))
    def f(t,u):
        solo(T_,poses(TK,t),dict(mood=-.6,brow=1) if t<.45 else dict(WOW,lid=1.4,vis='O'));P=poses([(0,cp(h.P0)),(tc,FL,dict(d=.05,ant=0,over=.4,k=12)),(tc+.12,cp(h.P0),dict(ant=0,d=.10))],t);P=breathe(P,t)
        ink(P,'deadpan',sw=J(t),t=t,**(dict(lid=.1) if blinkat(t,1.30) else {}))
        if t<tc:a,b=V((-2.4,.05,1.55)),V((.60,.0,1.30));ball_(B,a.lerp(b,t/tc),b-a,1.6)
        elif t<tc+.05:ball_(B,(.68,0,1.30),(1,0,0),.55)
        else:
            for (a,p),(b,q) in zip(pth,pth[1:]):
                if t<=b or (b,q)==pth[-1]:w=min(1,(t-a)/(b-a));p,q=V(p),V(q);ball_(B,p.lerp(q,w)+V((0,0,.25*w*(1-w)*4 if q.z<p.z else 0)),q-p,1.45 if w>.12 else .7);break
        react_all(RX,t);z=snap(t-1.15,.12,.15,0);cam_((.2,-7.2,.72),(-.35+.85*z,0,1.24-.04*z),5.5-1.5*z,4-5*z,t,.014)
    return f
@act_
def g5():
    E_=[side(w,(x,y,0),yw,lw=.8,pz='calm') for w,x,y,yw in(('MILO_g',-1.05,0,16),('NOOR_g',-.30,.42,6),('AYO_g',.45,-.08,-8),('DEV_g',1.22,.36,-16))];Y=(16,6,-8,-16)
    RX=[(E_[0],16,[(.10,'head'),(1.12,'step'),(1.62,'jump')],0),(E_[1],6,[(.24,'mouth'),(1.40,'point')],1),(E_[2],-8,[(.38,'jump'),(.95,'laugh'),(1.55,'head')],2),(E_[3],-16,[(.52,'point'),(1.30,'head')],3)]
    def f(t,u):react_all(RX,t);z=snap(t-.52,.12,.15,0);cam_((.05,-5,.92),(.08,0,1.17),3.25-.45*z,-3+5*z,t,.014);globals()['near']=5
    return f
@act_
def s1():
    s=SM(-3.4,-.05,72,lw=.95,pz='calm');inkyset('stand',-52,'calm',fit='street',lw=.9,px=.72);h.O=(.72,0,0);H_=hole(2.35,1.1,.80);openhole(H_,1,1);st=.92
    q=lambda **k:ps(s,72,**k);SK=q(y=.12,z=-.14,hip=(0,-16,0),chest=(0,-20,0),head=(0,2,0),L=((.44,-.10,1.10),(.8,0,.5)),R=((-.44,-.10,1.10),(-.8,0,.5)),fL=(.02,-.30,.02,0,-22),fR=(-.02,-.06,.02,0,-18));CH=react(s,72,'cheer');GR=q(y=-.08,chest=(0,14,0),head=(0,-24,0),L=((.13,-.42,1.12),(-.2,-.6,.7)),R=((-.13,-.42,1.12),(.2,-.6,.7)))
    K=[(0,cp(s.P0)),(st-.05,SK,dict(d=.09)),(1.24,CH,dict(d=.12)),(2.05,GR,dict(d=.13))];hs=(1.28,1.66,2.08,2.42);I0=cp(h.P0);IK=[(0,I0),(.62,ps(h,-52,head=(-6,6,-4),chest=(0,2,0))),(st+.05,ps(h,-52,y=.07,chest=(0,-9,0),head=(0,12,3),L=((.26,-.20,.84),UP),R=((-.26,-.20,.84),UP)),dict(d=.10)),(1.62,ps(h,-52,head=(0,17,7)))];J=jolt((.7,.5),(st+.1,-.9),(1.7,.5));r3=random.Random(2);PF=[(obj('sp%d'%i,*sph(1,14,10),flat('spr','F4FAFF'),.008),r3.uniform(0,.12),r3.uniform(.4,1.7),r3.uniform(.5,1.6),r3.uniform(.02,.06)) for i in range(16)]
    def f(t,u):
        e_=min(1,t/st);x=-3.3+2.72*e_+.28*out_(max(0,t-st)*3);s.W=Matrix.Translation(V((x,-.05,0)))@Matrix.Diagonal((s.kk,)*3+(1,))
        if t<st-.05:P=walkp(s,cp(s.P0),72,t*3.0,A=.30,arm=58,lean=20);shift(P,(0,0,.05*abs(math.sin(t*3*math.tau))));hrot(P,0,-20)
        else:
            P=poses(K,t)
            for a in hs:P=hop(P,t-a,.17 if a<2 else .10,.28) if a-.12<t<a+.36 else P
        s.gest('open','open') if t>1.2 and t<2.05 else s.gest('fist','fist');solo(s,P,dict(mood=1.7,vis=TALK[int(t*9)%8] if t>1.2 else 'A',by=1.2,lid=1.25))
        for o,a,vx,vz,r_ in PF:d=t-st-a;show(o,0<d<.55);o.matrix_world=Matrix.Translation(V((-.35+vx*max(d,0),-.15+.2*(vz-1),.04+vz*max(d,0)-3*max(d,0)**2)))@Matrix.Scale(max(.002,r_*(1-max(d,0)/.55)),4)
        ink(poses(IK,t),'tired' if t<.6 else 'calm' if t<st else 'shocked' if t<1.5 else 'calm',sw=J(t),t=t,**(dict(lid=.1) if blinkat(t,.58,1.5) else {}));w=ez(t/st);z=snap(t-1.24,.13,.12,0);cam_((-.95+.9*w,-7.6,.80),(-1.1+1.05*w,0,1.02),5.0-1.05*w-.45*z,-4+4*w+2*z,t,.014)
    return f
S2T=((.10,.98),(1.86,2.86))   # film seconds inside the shot: "Too easy" ... "Can I do it too?"
def talk2(t,W):
    for a,b in W:
        if a<=t<b:return TALK[int((t-a)*9)%8]
    return 'rest'
@act_
def s2():
    s=SM(0,0,14,lw=.55,pz='calm');q=lambda **k:ps(s,14,**k)
    A=q(z=-.05,chest=(0,14,0),head=(0,-8,-6),L=((.13,-.36,1.02),(-.3,-.4,.8)),R=((-.13,-.36,1.02),(.3,-.4,.8)))
    SHR=q(y=.05,z=.02,chest=(-6,-14,6),head=(4,-12,12),L=((.46,-.20,1.12),(.8,-.3,.4),(1,.2,-.6),(0,0,1)),R=((-.46,-.20,1.12),(-.8,-.3,.4),(-1,.2,-.6),(0,0,1)))
    FLK=q(chest=(14,-4,-6),head=(-16,-6,-8),R=((.12,-.24,1.18),(.9,-.1,.3),(-1,-.2,-.2)),L=((.26,-.02,.80),(-.6,-.3,-.5),(1,.35,.1)))
    ME=q(y=-.08,z=-.03,chest=(0,14,0),head=(0,-14,8),R=((-.05,-.21,1.04),(.4,.5,.5),(-1,0,-.3)),L=((.05,-.23,1.00),(-.4,.5,.5),(1,0,-.3)));BEG=q(y=-.12,z=-.05,chest=(0,16,0),head=(0,-22,-9),L=((.035,-.36,.90),(-.12,-.5,.85),(1,0,-.6)),R=((-.035,-.36,.90),(.12,-.5,.85),(-1,0,-.6)))
    w1,w2=S2T;K=[(0,A),(w1[0]-.05,SHR,dict(d=.11,over=.22)),(w1[1]-.12,FLK,dict(d=.11)),(w2[0]-.06,ME,dict(d=.12)),(w2[0]+.52,BEG,dict(d=.12))]
    def f(t,u):
        v=talk2(t,(w1,w2));P=poses(K,t);[hop(P,t-a,.06,.22) for a in(w2[0]+.60,w2[0]+.92,w2[0]+1.24) if a-.12<t<a+.3];s.gest('open','open');solo(s,P,dict(mood=1.7,vis=v if v!='rest' else 'E',by=1.4 if t>w2[0] else .6,lid=.12 if blinkat(t,w1[1]+.05,w2[1]+.2) else 1.2 if t>w2[0] else .8,brow=0))
        c=V((0,0,1.0*s.kk+.14));z=snap(t-w2[0],.12,.18,0);cam_(c+V((.12,-4,.12)),c+V((0,0,-.08+.05*z)),1.72-.26*z,-5+8*z,t);globals()['near']=4
    globals()['FOCUS']=lambda:s.W@s.B['head'].translation;return f
