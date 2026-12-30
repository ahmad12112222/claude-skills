ACTS={}
def act_(f):ACTS[f.__name__]=f;return f
toL=lambda e,p:(V(p)-e.pos)/e.kk
def solo(e,P,face=None):e.solve(P);face is not None and e.face_(face)
def twist(P,y=0,p=0):a,b,c=P['chestR'];P['chestR']=(a+y,b+p,c);return P
def idle(e,t,ph=0,**face):P=breathe(cp(e.P0),t,ph);solo(e,P,face or None);return P
TALK=['A','E','rest','O','E','A','rest','E']
db_=lambda:mat('db','F0503E','94283E',None)
def ball0():
    v,f=sph(1,28,18,(0,0,0),(.17,.17,.17));o=obj('BALL',v,f,db_(),.016);globals().setdefault('HOT',[]).append(o);return o
def setball(o,p,sp=0,dirx=1,spin=0):o.matrix_world=Matrix.Translation(V(p))@Matrix.Diagonal((1+.22*sp,1-.08*sp,1-.08*sp,1))@Matrix.Rotation(spin,4,'Y')
def throwP(e,yaw,u):   # wind-up (0-.45), whip (.45-.6), follow through
    P=cp(e.P0);f=rot(yaw);w=ez(u/.42)*(1-ez((u-.45)/.13));r=ez((u-.45)/.13);end=ez((u-.62)/.3)
    P['pelvis']=f@V((0,.10*w-.16*r,0))+V((0,0,.62));P['hipR']=(yaw-26*w+20*r,4+12*r,0);P['chestR']=(yaw-52*w+40*r,-8*w+22*r,0);P['headR']=(yaw-10*r,3,0)
    P['foot.L']=(f@V((.12,-.10-.28*ez((u-.25)/.25),.10*w*(1-r)))+V((0,0,.09)),yaw,0,0);P['foot.R']=(f@V((-.12,.26,0))+V((0,0,.09+.03*r)),yaw-24,34*r,0)
    a=V((-.36,.34,1.22));b=V((-.18,-.30,1.42));c=V((.06,-.56,.86));q=a*w+(1-w)*V((-.26,-.05,.80));q=q.lerp(b,ez((u-.45)/.07));q=q.lerp(c,ez((u-.50)/.14));hand(P,'.R',yaw,q,(.1,-.6,.7) if r<.5 else (.2,-.9,-.4),(-1,.3,.1))
    hand(P,'.L',yaw,V((.30,-.40,1.10)).lerp(V((.34,.18,.74)),r),(.3,-.9,.2) if r<.5 else (.5,.6,-.5),(.7,.6,-.2));return P
def wrist(e):M_=e.W@e.B['hand.R'];return M_@V((0,.10,0))
# ---------------------------------------------------------------- gym
def crowd(ex=()):
    o=[]
    for w,x,y,yw,pz in(('AYO_g',-.6,3.4,20,'hip'),('NOOR_g',.35,4.1,8,'pray'),('DEV_g',1.5,3.6,-8,'hip'),('LEI_g',3.9,3.6,-20,'calm'),('BEA',-2.6,4.3,24,'hip2')):
        if w not in ex:o.append(side(w,(x,y,0),yw,lw=1,pz=pz))
    return o
WOW=dict(by=1.2,mood=-1,lid=1.3,vis='O')
@act_
def g1():
    T_=side('TANK_g',(-2.75,.1,0),66,lw=1.0,face=dict(mood=-.6,vis='E',brow=1));m=side('MILO_g',(3.3,2.1,0),-30,lw=1);cr=crowd();inkyset('stand',-52,'calm',fit='street',lw=.95,px=2.05,py=.1);B=ball0();g=db_()
    hx=1.72;tr=1.30;tc=D_-.42
    def f(t,u):
        P=throwP(T_,66,min(1,t/2.9) if t<tr else .448+(t-tr)*.75);solo(T_,P,dict(mood=-.6,vis='E' if t<tr else 'A',brow=1))
        hit=max(0,t-tc);k=min(1,hit/.12);P=breathe(cp(h.P0),t);
        if hit>0:hrot(P,18*k,-34*k,14*k);twist(P,10*k,-16*k);P['pelvis']=P['pelvis']+V((.10*k,0,-.02*k))
        ink(P,'hurt' if hit>0 else 'calm',sw=((-10-30*k,0),(-14-60*k*math.cos(hit*9),0)) if hit>0 else sway(t),t=t)
        p1=h.headc.copy() if hit<=0 else None
        if t<tr:setball(B,wrist(T_)+V((.02,0,.10)))
        elif hit<=0:q=(t-tr)/(tc-tr);a=V((-1.55,.02,1.62));b=V((hx-.02,.02,1.30));setball(B,a.lerp(b,q),1,spin=q*3)
        else:setball(B,V((hx-.05-1.6*hit,-.2*hit,1.30+1.5*hit-4*hit*hit)),0)
        for i,e in enumerate(cr):idle(e,t,i,**(WOW if hit>0 else {}))
        idle(m,t,3,**(WOW if t>tr else {}));camat((-.3+.35*u,-8.6+.4*u,1.05),(-.25+.55*u,0,1.36),7.5-.8*u,-2)
    return f
@act_
def g2():
    cr=crowd(('BEA',));m=side('MILO_g',(1.05,1.9,0),-18,lw=1,pz='pray');inkyset('stand',-14,'hurt',fit='street',lw=.55,px=.1);c0=h.headc.copy();th=(4.85-2.35)/1.06
    def f(t,u):
        cl=1-ez((t-th)/1.0);P=breathe(cp(h.P0),t);k=math.exp(-t*3);hrot(P,14*k,-20*k+3*math.sin(t*3)*(cl>.5),10*k)
        md,kw=('hurt',{}) if t<.75 else ('worried',{}) if t<th else ('shocked',dict(by=22)) if cl>.35 else ('calm',dict(gx=-1.4 if u<.85 else 0,lid=.95))
        if blinkat(t,1.4,D_-.55):kw=dict(kw,lid=.12)
        ink(P,md,sw=((-26*k*math.cos(t*8)+3*math.sin(t*2),0),(-60*k*math.cos(t*8-1)+8*math.sin(t*2-1),0)),t=t,crack=round(cl*12)/12 or 0,**kw)
        for i,e in enumerate(cr):idle(e,t,i,**WOW)
        idle(m,t,2,**WOW);camat(c0+V((-.25,-4,.10)),c0+V((-.02,0,.17)),1.72-.16*u,-2)
    return f
@act_
def g3():
    T_=side('TANK_g',(0,0,0),-8,lw=.8,face=dict(mood=-1,vis='E',brow=1.3));side('BEA',(1.9,3.6,0),-14,lw=1,pz='hip2',face=WOW);side('INES_g',(-1.7,3.2,0),16,lw=1,face=WOW,pz='pray');B=ball0();tr=1.55
    def f(t,u):
        a=min(1,t/tr*.45) if t<tr else .45+(t-tr)*.42;solo(T_,throwP(T_,-8,a),dict(mood=-1.2,vis='E' if t<tr*.8 else 'A',brow=1.5,lid=.8))
        if t<tr+.08:setball(B,wrist(T_)+V((.02,-.02,.11)))
        else:q=min(1,(t-tr-.08)/.55);setball(B,V((-.15,-.6,1.55)).lerp(V((.02,-5.2,1.36)),q**1.4))
        camat((.05,-5.6,1.15),(0,0,1.18),2.75-.25*ez(u*1.4),2);globals()['near']=5.6
    globals()['FOCUS']=lambda:T_.W@T_.B['head'].translation;return f
@act_
def g4():
    T_=side('TANK_g',(-2.35,.3,0),62,lw=1.0,face=dict(mood=-1));m=side('MILO_g',(2.9,2.0,0),-30,lw=1,pz='pray');cr=crowd(('DEV_g',));inkyset('stand',-40,'deadpan',fit='street',lw=.85,px=1.0,py=0);B=ball0();tc=.42
    def f(t,u):
        solo(T_,throwP(T_,62,min(1,.62+t*.5)),dict(mood=-.6,brow=1) if t<tc+.35 else dict(WOW,lid=1.4));P=breathe(cp(h.P0),t);k=math.exp(-max(0,t-tc)*7) if t>tc else 0;hrot(P,2*k,-3*k)
        ink(P,'deadpan',sw=((-14*k*math.cos((t-tc)*12)+2*math.sin(t*2),0),(-34*k*math.cos((t-tc)*12-1)+5*math.sin(t*2-1),0)),t=t)
        if t<tc:setball(B,V((-1.5,.0,1.62)).lerp(V((.62,.0,1.30)),t/tc),1,spin=t*8)
        else:d=t-tc;setball(B,V((.62-3.4*d,-.9*d,max(.17,1.30+2.6*d-4.9*d*d) if d<.75 else .17+abs(.55*math.sin((d-.75)*5.2))*math.exp(-(d-.75)*1.6))),max(0,.5-d),spin=-d*7)
        for i,e in enumerate(cr):idle(e,t,i,**WOW)
        idle(m,t,1,**WOW);camat((.2,-7.2,.85),(-.25,0,1.22),5.3-.35*u,3)
    return f
@act_
def g5():
    E_=[side(w,(x,y,0),yw,lw=.8,pz=pz) for w,x,y,yw,pz in(('MILO_g',-1.0,0,16,'pray'),('NOOR_g',-.25,.35,6,'calm'),('AYO_g',.45,-.05,-8,'hip'),('DEV_g',1.15,.3,-16,'calm'))]
    def f(t,u):
        for i,e in enumerate(E_):
            g=t>.35+.22*i;P=breathe(cp(e.P0),t,i);j=ez((t-.35-.22*i)/.25);hrot(P,0,-5*j);P['pelvis']=P['pelvis']+V((0,.03*j,0));solo(e,P,dict(lid=.15 if blinkat(t,.2+.22*i,1.75+.1*i) else 1+.32*j,by=1.3*j,mood=-1*j,vis='O' if g else 'rest'))
        camat((.05,-5,1.18),(.08,0,1.17),2.9-.35*u,-1);globals()['near']=5
    return f
@act_
def g6():
    m=side('MILO_g',(-1.15,2.0,0),18,lw=1,pz='hip');cr=crowd(('BEA','LEI_g'));inkyset('stand',10,'calm',fit='street',lw=.62);c0=h.headc.copy()
    def f(t,u):
        r=ez((t-.3)/.6)*(1-ez((t-D_+.9)/.5));P=breathe(cp(h.P0),t);q=V(h.P0['hand.L']);hand(P,'.L',10,V((.24,-.02,.70)).lerp(V((.13,-.34,1.02)),r),V((.1,-.2,-1)).lerp(V((-.35,-.35,.85)),r),(.7,.2,-.6),(0,-.9,.3));hrot(P,10*r,14*r);h.gest('open' if r>.5 else 'relax','relax')
        late=t>D_-.75;ink(P,'smirk' if late else 'calm',sw=sway(t,1.2),t=t,**(dict(lid=.1) if blinkat(t,.9,2.2) else {} if late else dict(lid=.8)))
        for i,e in enumerate(cr+[m]):idle(e,t,i,**WOW)
        camat(c0+V((.2-.3*u,-4.4,.02)),c0+V((.0,0,-.02)),2.3-.3*u,1)
    return f
# ---------------------------------------------------------------- school, canteen
def crowdfront():
    o=[]
    for w,x,y,yw in(('LEI',2.7,6.4,168),('THEO',-2.4,7.4,190),('INES',3.9,8.4,160)):o.append((side(w,(x,y,0),yw,lw=1.1,pz='calm'),y))
    return o
@act_
def c1():
    a=side('MILO',(-.95,.1,0),4,lw=.95,pz='calm');b=side('AYO',(1.0,.15,0),-6,lw=.95,pz='calm');inkyset('stand',-4,'smile',fit='street',lw=.95);bg=crowdfront();HP=dict(h.P0)
    def f(t,u):
        y=1.2-1.0*t
        for e,x,p in((a,-.95,.1),(b,1.0,.6)):e.W=Matrix.Translation(V((x,y+.05,0)))@Matrix.Diagonal((e.kk,e.kk,e.kk,1));P=walkp(e,cp(e.P0),0,t*1.3+p);hrot(P,16 if e is a else -18,0);solo(e,P,dict(mood=1.5,vis=TALK[int(t*8)%8] if e is a else 'E',by=.6,gx=.4 if e is a else -.4))
        P=walkp(h,cp(HP),0,t*1.3+.35,(0,y,0));ink(P,'smile',sw=((5*math.sin(t*16),4),(15*math.sin(t*16-1),8)),t=t,**(dict(lid=.1) if blinkat(t,.8) else {}))
        for e,yy in bg:solo(e,walkp(e,cp(e.P0),e.yaw,t*1.0+yy))
        camat((.15,-7.6,.95),(.05,0,1.62),5.6,1);globals()['near']=8.4
    return f
def bowl(x,y,z,n=1):
    w=mat('bow','F4F0FA','A8A0D0',None);[cyl(x,y,.075,z+.052*i,z+.052*i+.055,w,.007,1.5) for i in range(n)];r_=mat('chl','D8402A','8A2634',None);zz=z+.052*(n-1);v=[(x+.103*math.cos(a),y+.103*math.sin(a),zz+.050) for a in[math.tau*i/28 for i in range(28)]];obj('ch',v,[tuple(range(28))],r_);[ball(x+.05*math.cos(i*2.4),y+.05*math.sin(i*2.4),zz+.054,.017,mat('bn_','7E2A2E','4A1C2C',None),.004) for i in range(6)]
def spoon(e_hand):pass
def tab():table(-2.6,2.4,0,near_=0);table(-7.0,-.9,3.1);table(3.4,8.0,3.0)
def steam():   # little curls that rise and shrink
    return lambda *a,**k:None   # white puffs read as dots; the user dislikes dots
    m=flat('stm','FFF4E8');o=[]
    for i in range(10):v,f=sph(1,16,10);q=obj('stm',v,f,m);q.visible_shadow=False;o.append(q)
    def g(t,src,s=1):
        for i,q in enumerate(o):p=(t*.9+i*.1)%1;c=V(src[i%len(src)]);r_=.034*s*math.sin(math.pi*p)**.7+.0005;q.matrix_world=Matrix.Translation(c+V((.045*math.sin(p*7+i),0,.05+.38*p*s)))@Matrix.Scale(r_,4)
    return g
@act_
def c2():
    tab();tk=dict(mood=-1.6,by=1.3,lid=.5,vis='A');a=seat('MILO',-1.0,.62,18,dict());b=seat('TANK',.12,.70,-2,dict());c=seat('DEV',1.15,.62,-18,dict());E_=[a,b,c];[bowl(x,.0,TBL) for x in(-.95,.1,1.05)];g=steam();side('POTT',(3.15,7.75,0),-10,lw=1.1,face=dict(mood=1.5,vis='E'),pz='hip')
    # hot faces
    tm=[]
    for e in E_:
        q=[]
        for x in(-1,1):v,f=sph(1,14,10,(0,0,0));o=obj('tear',v,f,flat('tr_','BFE8FF'),.005);globals().setdefault('HOT',[]).append(o);q.append((o,x))
        tm.append(q)
    def f(t,u):
        for i,e in enumerate(E_):
            s=t*17+i*2;hot=ez((t-.35*i)/.4);P=cp(e.P0);hrot(P,2.5*math.sin(s)*hot,(-14+3*math.sin(s*.7))*hot,2*math.cos(s)*hot);fan=math.sin(t*22+i)
            f_=rot(e.yaw);hand(P,'.R',e.yaw,(-.17-.03*fan,-.24,.92+.02*fan),(.2+.5*fan,-.2,.9),(-1,.1,-.5));solo(e,P,dict(mood=-1.5*hot,by=1.2*hot,lid=1-.72*hot if (int(t*6)+i)%3 else .1,vis='A' if hot>.4 else 'rest',brow=-.8*hot))
            HM=e.W@e.B['head']
            for o,x in tm[i]:q=(t*1.5+i*.3+(x>0)*.4)%1;show(o,hot>.8);o.matrix_world=HM@Matrix.Translation(V((x*(.052+.02*q),.10-.12*q,.152-.02*q)))@Matrix.Diagonal((.019,.030,.012,1))
        g(t,[tuple((e.W@e.B['head']).translation+V((s_*.07,-.06,.27))) for e in E_ for s_ in(-1,1)],1.1);camat((.12,-5.6,1.55),(.10,0,1.24),3.2-.2*u,-2);globals()['near']=6
    globals()['FOCUS']=lambda:V((.1,.6,1.2));return f
@act_
def c3():
    tab();a=seat('MILO',-1.05,.66,40,dict(WOW),(54,4,0));b=seat('AYO',1.10,.66,-40,dict(WOW),(-54,4,0));inkyset('seat',-2,'calm',fit='street',lw=.72,py=.60);bowl(-.36,-.10,TBL,2);bowl(.0,.02,TBL,1);g=steam();sp=bar((0,0,0),(0,0,.17),.008,mat('spn','D8DCEC','7E86A8',None),.005);v,f_=sph(1,16,10,(0,0,.185),(.026,.012,.034));s2=obj('sp2',v,f_,mat('spn2','D8DCEC','7E86A8',None),.005);globals().setdefault('HOT',[]).extend([sp,s2]);HP=dict(h.P0)
    def f(t,u):
        c=(t*1.05+.1)%1;up=ez(c/.35)*(1-ez((c-.62)/.33));P=breathe(cp(HP),t);y=-2;p=V((-.12,-.30,TBL+.11)).lerp(V((-.13,-.33,1.0)),up);hand(P,'.R',y,p,(.45,-.30,.55),(-1,.1,-.4),None,(0,.60,0));h.gest('relax','fist');hrot(P,0,5-3*up)
        ink(P,'peace' if up>.8 else 'calm',sw=sway(t),t=t,**({} if up>.8 else dict(lid=.75)));M_=h.W@h.B['hand.R'];hp=M_@V((0,.075,0));tg=V((0,.30,0)).lerp(h.headc+V((.0,-.26,-.10)),up) if up>.1 else V((.0,.02,TBL+.06));d=(tg-hp).normalized();R_=UP.rotation_difference(d).to_matrix().to_4x4()
        for o in(sp,s2):o.matrix_world=Matrix.Translation(hp-d*.03)@R_
        for i,e in enumerate((a,b)):P=breathe(cp(e.P0),t,i);solo(e,P,dict(WOW,lid=.15 if blinkat(t,.5+.6*i) else 1.3))
        g(t,[(-.36,-.10,TBL+.12),(0,.02,TBL+.08)],.9);camat((.05,-5.4,1.38),(.02,0,1.12),2.75-.2*u,0);globals()['near']=6
    return f
# ---------------------------------------------------------------- the lake
rt=lambda x:(T_F(x)-F0_)          # voice time -> seconds inside this shot
T_F=FS.T;F0_=SPEC['f0']/12
def talk(t,spans):   # mouth shape while someone speaks
    for a,b in spans:
        if rt(a)<=t<rt(b):return TALK[int(t*9)%8]
    return 'rest'
def splash(c,seed=1,n=34,pw=1):
    r=random.Random(seed);m=flat('spl','E8FAFF');m2=flat('spl2','8CCBEC');o=[]
    for i in range(n):v,f=sph(1,14,10);q=obj('spl',v,f,m if i%3 else m2,.010);a=r.uniform(0,math.tau);s=r.uniform(.3,1.3);o.append((q,V((math.cos(a)*s,math.sin(a)*s*.6,r.uniform(1.8,4.6)*pw)),r.uniform(.02,.065)))
    def g(d):
        for q,v,s in o:
            p=V(c)+v*max(d,0)+V((0,0,-4.9*max(d,0)**2));on=d>0 and p.z>.0;show(q,on)
            if on:w=v+V((0,0,-9.8*d));q.matrix_world=Matrix.Translation(p)@UP.rotation_difference(w.normalized()).to_matrix().to_4x4()@Matrix.Diagonal((s,s,s*(1+.25*w.length),1))
    return g
def shards(c,seed=3,n=9):
    r=random.Random(seed);m=mat('shd','EAF8FF','92BCE2',None);o=[]
    for i in range(n):
        w=r.uniform(.05,.15);v=[(w*a,w*b,z) for z in(0,.03) for a,b in((-1,-.6),(.8,-.9),(1,.5),(-.4,.9))];q=obj('shd',v,[(3,2,1,0),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)],m,.010,False);a=r.uniform(0,math.tau);o.append((q,V((math.cos(a)*r.uniform(.6,1.6),math.sin(a)*.7,r.uniform(1.5,3.4))),r.uniform(-9,9)))
    def g(d):
        for q,v,s in o:p=V(c)+v*max(d,0)+V((0,0,-4.9*max(d,0)**2));show(q,d>0 and p.z>0);q.matrix_world=Matrix.Translation(p)@Matrix.Rotation(s*d,4,V((1,.5,.3)))
    return g
@act_
def l1():
    inkyset('stand',-18,'smile',fit='street',lw=.95,px=0,py=.4);HP=dict(h.P0);H_=hole(0,.4,.72);sp=splash((0,.4,0));sh=shards((0,.4,0));a,b,c=1.15,2.15,2.95
    fr_=[side(w,(x,y,0),yw,lw=1.1,pz=pz) for w,x,y,yw,pz in(('AYO',-3.0,7.6,20,'wave'),('DEV',2.7,8.8,-20,'hip'),('MILO',3.6,8.4,-26,'calm'))]
    def f(t,u):
        openhole(H_,(t-a)/(b-a),t>=c-.12);P=breathe(cp(HP),t);d=t-c;w=ez((t-a)/.35);wob=math.sin(t*13)*w
        for q,s in(('.L',1),('.R',-1)):hand(P,q,-18,V((s*(.26+.20*w),-.03-.06*w,.72+.32*w+.05*wob*s)),(s*.8,-.2,-.3+.8*w),(s*.3,1,0),None,(0,.4,0))
        P['pelvis']=P['pelvis']-V((0,0,.05*w));hrot(P,4*wob,16*w,4*wob)
        if d>0:
            shift(P,(0,0,-4.6*d*d-.6*d));hrot(P,0,-30*min(1,d*6))
            for q,s in(('.L',1),('.R',-1)):hand(P,q,-18,V((s*.30,-.05,1.30)),(s*.2,0,1),(s*1,.2,0),None,(0,.4,-4.6*d*d-.6*d))
        h.gest(*(('open','open') if w>.5 else ('relax','relax')));ink(P,'scream' if d>.05 else 'smile' if t<a+.2 else 'worried' if t<b else 'shocked',sw=((6*wob,-30*min(1,max(0,d)*4)),(14*wob,-50*min(1,max(0,d)*4))),t=t);sp(d-.05);sh(d)
        for i,e in enumerate(fr_):idle(e,t,i,**(WOW if t>c-.3 else dict(mood=1.2)))
        camat((.1,-8.6+1.2*ez(u*1.2),1.75),(.05,.2,1.22-.45*ez((t-b)/.8)),6.8-2.0*ez(u*1.2),0)
    return f
def under_():
    B_=[o for o in C.objects if o.name.startswith(('bu','bs'))];Z0={o.name:o.matrix_world.copy() for o in B_}
    def g(t,sp=.7,on=1):
        for i,o in enumerate(B_):
            z=o.data.vertices[0].co.z;zz=((z+t*sp*(1+.3*((i//2*7)%5)/5))%3.3);show(o,on and zz>.1);M=Matrix.Translation(V((.04*math.sin(t*3+i//2),0,zz-z)))@Z0[o.name];q=M@o.data.vertices[0].co;hc=h.W@h.B['head']@V((0,0,.25));near_=q.y<hc.y+.2 and abs(q.x-hc.x)<.44 and abs(q.z-hc.z)<.44;o.matrix_world=Matrix.Translation(V((0,1.3 if near_ else 0,0)))@M   # never in front of his face
    return g
def flail(P,yaw,t,o,a=1,w=9):
    for q,s,ph in(('.L',1,0),('.R',-1,1.7)):x=math.sin(t*w+ph);y=math.cos(t*w*.8+ph);hand(P,q,yaw,V((s*(.40+.05*x),-.10+.16*y*a,1.05+.20*x*a)),(s*.5,-.2,.8),(s*1,.3,-.3),None,o)
    for q,s,ph in(('.L',1,0),('.R',-1,2.4)):f=rot(yaw);x=math.sin(t*w*.7+ph);P['foot'+q]=(f@V((s*.12,-.10+.18*x*a,0))+V(o)+V((0,0,.17+.06*math.cos(t*w*.7+ph))),yaw,34+14*x,0)
    return P
@act_
def u1():
    b_=under_();inkyset('stand',-20,'scream',fit='street',lw=.95,drop='8FE6FF');HP=dict(h.P0)
    def f(t,u):
        o=(0,0,.80-.66*out_(t/2.2));P=shift(cp(HP),o);flail(P,-20,t,o,1-.3*u);P['chestR']=(-20,-8+6*math.sin(t*5),5*math.sin(t*4));hrot(P,10*math.sin(t*6),-12+6*math.sin(t*4),8*math.sin(t*5));h.gest('open','open')
        ink(P,'scream' if t<.7 else 'scared' if t<1.9 else 'hurt',sw=((8*math.sin(t*4),18),(20*math.sin(t*4-1),50)),t=t);b_(t,1.0);camat((.15,-6.6,1.2+.35*(1-out_(t/2))),(.08,0,1.55),4.1-.5*u,-6+4*u)
    return f
@act_
def u2():
    b_=under_();inkyset('stand',-14,'hurt',fit='street',lw=.62,drop='8FE6FF');HP=dict(h.P0);a=rt(32.6)
    def f(t,u):
        k=1-ez((t-.35)/.8);o=(0,0,.10+.03*math.sin(t*1.6));P=shift(cp(HP),o);flail(P,-14,t*(.35+.3*k),o,.2+.5*k,5);hrot(P,4*math.sin(t*1.2),-6*k-2*math.sin(t*1.4),0)
        md,kw=('hurt',{}) if t<.5 else ('scared',{}) if t<a else ('worried',dict(ba=-6,by=23,lid=1.1,gx=1.6 if t<a+.75 else -1.2)) if t<a+1.25 else ('smile',dict(iris=1,lid=.95))
        if blinkat(t,a+.72,a+1.22):kw=dict(kw,lid=.12)
        h.gest('open','open');ink(P,md,sw=((5*math.sin(t*1.7),8),(12*math.sin(t*1.7-1),22)),t=t,**kw);b_(t,.5,t<a+.2);c=V((0,0,1.31));camat(c+V((.2,-4.6,.02)),c+V((0,0,.12)),2.3-.45*u,-2)
    return f
SM=lambda x,y,yaw,**k:side('SAMI',(x,y,0),yaw,scale=.86,**k)
@act_
def s1():
    s=SM(-3.4,-.05,72,lw=.95,pz='calm');inkyset('stand',-52,'calm',fit='street',lw=.9,px=.72);H_=hole(2.35,1.1,.80);openhole(H_,1,1);dr=[(obj('dr',*sph(1,12,8),flat('dr','8CD0F0'),.006),i) for i in range(9)];st=1.75
    def f(t,u):
        x=-3.3+2.95*min(1,t/st);run_=t<st;s.W=Matrix.Translation(V((x,-.05,0)))@Matrix.Diagonal((s.kk,s.kk,s.kk,1));P=cp(s.P0)
        if run_:walkp(s,P,78,t*2.35,A=.24,arm=42,lean=10);hrot(P,0,-8)
        else:
            d=t-st;b=abs(math.sin(d*8))*.07;breathe(P,t);shift(P,(0,0,b))
            for q,k in(('.L',1),('.R',-1)):hand(P,q,72,V((k*.20,-.22,1.10+.5*b)),(k*.1,-.2,1),(k*1,.2,-.6),None,(0,0,b));
            hrot(P,0,-16)
        s.gest('fist','fist');solo(s,P,dict(mood=1.6,vis='A' if int(t*5)%3 else 'E',by=1,lid=1.15));P=breathe(cp(h.P0),t);hrot(P,0,12*ez((t-.9)/.5));ink(P,'calm' if t>.6 else 'tired',sw=sway(t,1.3),t=t,**(dict(lid=.1) if blinkat(t,.7,2.1) else {}))
        for o,i in dr:q=(t*1.3+i*.137)%1;a=i*2.4;p=h.headc if i%3==0 else V((.72,0,.75));o.matrix_world=Matrix.Translation(p+V((.20*math.cos(a),-.16-.06*abs(math.sin(a)),-.12-(p.z-.15)*q*q)))@Matrix.Diagonal((.012,.012,.024,1));show(o,q>.05)
        camat((.0,-7.6,1.05),(-.15+.2*u,0,1.02),4.9-1.0*ez(u),0)
    return f
@act_
def s2():
    s=SM(0,0,14,lw=.55,pz='calm');
    def f(t,u):
        v=talk(t,((38.25,38.9),(39.7,40.6)));P=breathe(cp(s.P0),t);b=abs(math.sin(t*7.5))*.045*(1 if t<1.1 or v!='rest' else .2);shift(P,(0,0,b))
        for q,k in(('.L',1),('.R',-1)):hand(P,q,14,V((k*.17,-.25,1.05)),(k*.05,-.25,1),(k*1,.2,-.7),None,(0,0,b*1.5))
        s.gest('fist','fist');hrot(P,3*math.sin(t*3),-12+2*math.sin(t*5),5*math.sin(t*2.4));solo(s,P,dict(mood=1.6 if t<1.4 or t>2.8 else 1,vis=v if v!='rest' else 'E',by=1.0,lid=.15 if blinkat(t,1.25,2.75) else 1.15,gy=.4))
        c=V((0,0,1.0*s.kk+.14));camat(c+V((.12,-4,.32)),c+V((0,0,-.02)),1.30-.14*u,2);globals()['near']=4
    globals()['FOCUS']=lambda:s.W@s.B['head'].translation;return f
@act_
def s3():
    s=SM(-.50,-.30,140,lw=.7,pz='calm');inkyset('stand',-30,'calm',fit='street',lw=.66);c0=h.headc.copy()
    def f(t,u):
        P=breathe(cp(h.P0),t);k=ez((t-.1)/.3)*(1-ez((t-.95)/.3));hrot(P,15*k*math.sin(t*9.5),13,0);ink(P,'tired' if t<.35 else 'calm' if t<1.15 else 'smirk',sw=((-9*k*math.sin(t*9.5-.8),3),(-24*k*math.sin(t*9.5-1.6),6)),t=t,**(dict(lid=.1) if blinkat(t,.25) else {}))
        P=breathe(cp(s.P0),t,2);hrot(P,0,-14+8*ez((t-.8)/.5));solo(s,P);camat(c0+V((-.1,-4.6,-.05)),c0+V((-.18,0,-.12)),2.2-.12*u,1)
    return f
# ---------------------------------------------------------------- fame
@act_
def f1():
    E_=[side(w,(x,y,0),yw,lw=.95,pz=pz) for w,x,y,yw,pz in(('MILO',-1.45,.7,22,'wave'),('AYO',1.35,.75,-20,'wave'),('DEV',-2.55,1.5,30,'wave'),('NOOR',2.45,1.6,-28,'pray'),('LEI',-.75,2.2,10,'wave'),('INES',.85,2.3,-10,'wave'),('THEO',3.5,2.6,-32,'wave'),('TANK',-3.6,2.7,34,'heavy'))];inkyset('stand',-6,'calm',fit='street',lw=.95)
    def f(t,u):
        for i,e in enumerate(E_):
            b=abs(math.sin(t*7+i*1.3))*.09*(e.C is not CAST['TANK']);P=breathe(cp(e.P0),t,i)
            if i!=7:shift(P,(0,0,b));w=math.sin(t*11+i);i!=3 and hand(P,'.R',e.yaw,V((-.34-.07*w,-.10,1.26)),(-.15-.4*w,-.1,1),(-.7,.1,-.7),None,(0,0,b))
            solo(e,P,dict(mood=1.6,vis='A' if (int(t*6)+i)%3 else 'E',by=1) if i!=7 else dict(mood=-.6,brow=1,lid=.8))
        late=t>D_-1.0;P=breathe(cp(h.P0),t);ink(P,'smirk' if late else 'calm',sw=sway(t,1.2),t=t,**(dict(lid=.1) if blinkat(t,.8,D_-1.08) else {}));camat((-.4+.8*u,-8.0,1.0),(.0,0,1.75),6.4-1.3*ez(u),0);globals()['near']=8
    return f
@act_
def k1():
    e=side('KILN',(0,0,0),20,lw=.60);c=e.W@e.B['head'].translation;zz=.125*e.C['hs']
    def f(t,u):
        P=breathe(cp(e.P0),t,0,1.6);r=ez(t/1.1);hrot(P,2*math.sin(t*.8),26*(1-r)+4*r-3*ez((t-1.6)/.5),-3*ez((t-1.6)/.5));solo(e,P,dict(lid=.15 if t<.35 or blinkat(t,1.45) else .85,mood=.0 if t<1.7 else 1.5,vis='rest' if t<1.9 else 'E',brow=1.1,by=-.4));camat(c+V((-.5,-4.2,zz-.25)),c+V((0,0,zz-.10)),1.24-.16*ez(u),-3+2*u);globals()['near']=4.2
    globals()['FOCUS']=lambda:c;return f
def flames(k,seed0=4,V_=4):   # several drawings of the same fire, shown in turn
    G=[]
    for s in range(V_):
        n0={o.name for o in C.objects};globals()['rr']=random.Random(seed0+s*17);k();G.append([o for o in C.objects if o.name not in n0])
    def g(t):
        a=int(t*12)%V_
        for i,q in enumerate(G):[show(o,i==a) for o in q]
    return g
FC_=[flat(n,c) for n,c in(('fo','D83A2A'),('fm','FF7A28'),('fc','FFC23E'),('fw','FFF2B8'))]
@act_
def k2():
    def arm(P,yaw):hand(P,'.R',yaw,(-.10,-.50,.92),(.10,-1,-.02),(-1,.2,-.2));P['chestR']=(yaw+16,8,0);P['headR']=(yaw-10,4,0)
    k_=side('KILN',(-3.0,.2,0),74,lw=1.0,fix=arm);inkyset('stand',-40,'deadpan',fit='coat',lw=.9,px=1.15,drop='FF8A2E');ho=(k_.W@k_.B['fore.R'])@V((0,.26,0));E=V((1.15,.0,.95));fo,fm,fc,fw=FC_
    def mk_():
        for i in range(190):
            q=rr.random();p=ho.lerp(E,q);sp=.05+.55*q**1.3;a=rr.uniform(0,math.tau);c=rr.random()**.6;k=min(3,int((1-c)*4.4));p=p+V((0,math.cos(a)*c*sp+.45*(1-k/3)-.05,math.sin(a)*c*sp))
            if p.x>.35:p.y=max(p.y,.30+.5*(p.x-.35))
            tear(p,(E-ho).normalized()+V((0,math.cos(a)*.18*q,math.sin(a)*.55*q+.10)),rr.uniform(.3,.85)*(.5+q),(.05+.18*q)*(1.25-.22*k),(fo,fm,fc,fw)[k])
        for i in range(100):
            s=rr.choice((-1,1));c=rr.random();k=min(2,int(c*3));x=1.05+rr.uniform(-.2,2.5);tear((x,.55+.5*(1-k/2)+rr.uniform(0,.5),max(.0,.95+s*rr.uniform(.35,.95)*(1+.25*(x-1)))),(1,.15,s*.35+rr.uniform(-.1,.5)),rr.uniform(.4,1.0),rr.uniform(.10,.26)*(1-.18*k),(fo,fm,fc)[k])
        for i in range(34):tear((rr.uniform(-1.6,3.8),rr.uniform(.5,2.2),0),(rr.uniform(0,.7),0,1),rr.uniform(.2,.75),rr.uniform(.05,.14),rr.choice((fo,fm,fc)))
    fl=flames(mk_)
    def f(t,u):
        fl(t);j=.012*math.sin(t*31);P=cp(k_.P0);P['hand.R']=P['hand.R']+V((j,0,j));twist(P,.8*math.sin(t*25));solo(k_,P,dict(mood=-1.2,vis='A',brow=1.4,lid=.75));P=breathe(cp(h.P0),t);ink(P,'deadpan',(3.4,.4,.7+.3*math.sin(t*14)),((-12+4*math.sin(t*17),0),(-22+9*math.sin(t*17-1),0)),t*2,**(dict(lid=.08) if blinkat(t,.9) else {}))
        camat((-.3+.3*u,-8.4+.6*u,1.25),(-.45+.3*u,0,1.10),6.7-.6*u,-3);globals()['near']=8.4
    return f
@act_
def k3():
    inkyset('stand',-22,'deadpan',fit='coat',lw=.60,drop='FF8A2E');c0=h.headc.copy();fo,fm,fc,fw=FC_
    def mk_():
        for i in range(80):k=rr.randrange(3);x=rr.uniform(-1.6,1.7);tear((x,.8+.5*(2-k)+rr.uniform(0,.3),c0.z-1.0+rr.uniform(-.2,1.0)),(.9,.1,rr.uniform(.2,.9)),rr.uniform(.4,.9),rr.uniform(.09,.22)*(1-.15*k),(fo,fm,fc)[k])
        for i in range(12):s=rr.choice((-1,1));tear((s*rr.uniform(.70,1.2),-.75,c0.z-.85),(.3,0,1),rr.uniform(.25,.65),rr.uniform(.05,.10),rr.choice((fm,fc)))
    fl=flames(mk_,9)
    def f(t,u):
        fl(t);P=breathe(cp(h.P0),t);y=ez(t/.3)*(1-ez((t-.75)/.25));hrot(P,-4*y,-13*y,5*y);md,kw=('peace',dict(mouth='o',by=22)) if y>.5 else ('smirk',{});ink(P,md,(2.6,.4,.7),((-10+4*math.sin(t*17),0),(-20+9*math.sin(t*17-1),0)),t*2,**kw);camat(c0+V((-.3,-4.2,-.1)),c0+V((-.02,0,.10)),1.85-.15*u,-3);globals()['near']=4.2
    return f
def bolts(top,end,n=3,w=.10,y=.35):
    G=[]
    for s in range(n):
        r=random.Random(s+5);k=9;P=[V(top).lerp(V(end),i/k)+(V((r.uniform(-.55,.55),0,r.uniform(-.1,.1))) if 0<i<k else V((0,0,0))) for i in range(k+1)];o=[]
        br=[(P,w)];q=P[4];b=[q];[b.append(b[-1]+V((r.uniform(.3,.7)*(1 if s%2 else -1),0,-r.uniform(.4,.8)))) for _ in range(3)];br.append((b,w*.5));q=P[6];b=[q];[b.append(b[-1]+V((r.uniform(.3,.6)*(-1 if s%2 else 1),0,-r.uniform(.2,.6)))) for _ in range(3)];br.append((b,w*.45))
        for L,ww in br:
            for kk,c,dy in((2.3,'7FC8F0',.02),(1,'FFFFFF',0)):
                for i,(a,b) in enumerate(zip(L,L[1:])):z=ww*kk*(1-.4*i/len(L));o.append(ns(obj('blt',[(a.x-z,y+dy,a.z),(a.x+z,y+dy,a.z),(b.x+z*.9,y+dy,b.z),(b.x-z*.9,y+dy,b.z)],[(0,1,2,3)],flat('blt'+c,c))))
        G.append(o)
    return G
def bolt_show(G,i):
    for j,q in enumerate(G):[show(o,j==i) for o in q]
@act_
def z1():
    inkyset('stand',-20,'calm',fit='coat',lw=1.05,px=-.6);c0=h.headc.copy();G=bolts((c0.x+1.3,0,9.5),(c0.x-.02,0,c0.z+.22),3,.08);tc=rt(53.05)
    def f(t,u):
        d=t-tc;i=-1 if d<0 or d>.62 else (0,1,-1,2,0,1,-1,2)[int(d*12)%8];bolt_show(G,i);P=breathe(cp(h.P0),t);hrot(P,0,-16*ez((t-.2)/.5)*(d<0));k=math.exp(-max(0,d)*4) if d>0 else 0
        if d>0:
            for q,s in(('.L',1),('.R',-1)):P['hand'+q]=P['hand'+q]+rot(-20)@V((s*.10*k,-.03*k,.07*k+.012*math.sin(t*50)*k))
        ink(P,'calm' if d<0 else 'shocked' if d<.3 else 'deadpan',(1.6,.3,.2),((4*math.sin(t*3)+20*k*math.sin(t*40),0),(10*math.sin(t*3-1)+30*k*math.sin(t*40),0)),t);M['shaft']=0;camat((.5,-9.4+.6*u,1.15),(.0,0,1.85),5.5-.4*u,2);globals()['near']=9
    return f
@act_
def z2():
    inkyset('stand',-14,'deadpan',fit='coat',lw=.72);c0=h.headc.copy();sk=[]
    for s in range(6):
        r=random.Random(s);o=[]
        for q in range(3):
            a=r.uniform(-2.8,-.3)+(math.pi if q==2 else 0);p=c0+V((.27*math.cos(a),-.05,.27*math.sin(a)-.05*q));L=[p]
            for _ in range(4):L.append(L[-1]+V((r.uniform(-.10,.10)+.04*math.cos(a),0,r.uniform(-.11,.11))))
            for a_,b in zip(L,L[1:]):n=(b-a_).cross(V((0,1,0))).normalized();[o.append(ns(obj('sk_',[tuple(a_-n*w-V((0,y,0))),tuple(a_+n*w-V((0,y,0))),tuple(b+n*w*.7-V((0,y,0))),tuple(b-n*w*.7-V((0,y,0)))],[(0,1,2,3)],flat('sk'+c,c)))) for w,c,y in((.014,'7FC8F0',.30),(.006,'FFFFFF',.32))]
        sk.append(o)
    globals().setdefault('HOT',[]).extend([o for q in sk for o in q])
    def f(t,u):
        i=int(t*12)%6 if t<1.0 and int(t*12)%4!=3 else -1;bolt_show(sk,i);P=breathe(cp(h.P0),t);r=ez((t-.35)/.35);w=max(0,math.sin((t-.7)*11)) if t>.7 else 0;hrot(P,0,-12*r);hand(P,'.R',-14,V((-.27,-.02,.70)).lerp(V((-.40,-.24,1.14)),r),V((0,-.1,-1)).lerp(V((-.1,-.2+.9*w,1-.5*w)),r),(-.8,.2,-.7),(0,1,.2) if r>.4 else None);h.gest('relax','open' if w<.5 else 'relax')
        ink(P,'smirk' if t>.45 else 'deadpan',(1.6,.3,.2),((4*math.sin(t*3),0),(10*math.sin(t*3-1),0)),t,**(dict(gy=2.0) if t>.5 else {}));M['shaft']=0;camat(c0+V((.1,-4.8,-.35)),c0+V((-.04,0,-.06)),2.35-.2*u,-2);globals()['near']=4.8
    return f
# ---------------------------------------------------------------- the price
def tank_inky(P,mood,t,**kw):shift(P,(0,0,.27+.03*math.sin(t*1.1)));ink(P,mood,(.1,.1,-1.6),((4*math.sin(t*1.1),3),(10*math.sin(t*1.1-1),8)),t*.4,**kw)
@act_
def h1():
    inkyset('stand',-26,'tired',fit='coat',lw=.95,px=1.35)
    bb=[(ns(obj('tb',*sph(1,14,8),flat('tb','BFFCEC'),.006)),i) for i in range(16)]
    def think(P,yaw):hand(P,'.R',yaw,(-.10,-.24,1.14),(.35,-.2,1),(-.6,.1,-.9));P['headR']=(yaw+6,8,2)
    e=side('HALE',(-1.35,-1.1,0),58,lw=.95,fix=think)
    def f(t,u):
        P=breathe(cp(e.P0),t);k=ez((t-1.0)/.5);hrot(P,0,-8*k,-3*k);solo(e,P,dict(lid=.12 if blinkat(t,.75,2.2) else .9,mood=.2*k,gx=.6));tank_inky(breathe(cp(h.P0),t),'tired',t,**(dict(lid=.1) if blinkat(t,1.6) else {}))
        for o,i in bb:q=(t*.35+i*.0625*3)%1;r=.012+.010*(i%3);o.matrix_world=Matrix.Translation(V((1.35+.72*math.sin(i*2.1),-.15+.4*math.cos(i*1.7),.35+2.1*q)))@Matrix.Scale(r,4)
        camat((-.25+.3*u,-8.4+.8*u,1.35),(.0,0,1.42),6.2-.7*u,2);globals()['near']=8
    return f
@act_
def h2():
    def ph_(P,yaw):hand(P,'.R',yaw,(-.13,-.30,1.03),(.2,-.2,1),(-.7,.1,-.8))
    e=side('HALE',(0,0,0),24,lw=.55,fix=ph_);c=e.W@e.B['head'].translation;zz=.125*e.C['hs'];cl=mat('clp','E8E4F2','A49CC6',None);B_=box('clp',(-.15,-.008,-.20),(.15,.008,.20),mat('clb','8A5A44','53343C',None),.010);pp=box('clq',(-.13,-.012,-.18),(.13,-.008,.16),cl,0);globals().setdefault('HOT',[]).extend([B_,pp])
    def f(t,u):
        P=breathe(cp(e.P0),t);a=ez((t-.7)/.4)*(1-ez((t-2.6)/.4));hrot(P,-8*a,13*a,2*math.sin(t));solo(e,P,dict(lid=.12 if blinkat(t,.62,2.55) else .86 if a<.5 else .62,gy=-.7*a,gx=-.3*a,mood=.35-.9*ez((t-2.9)/.3),brow=.5*ez((t-2.9)/.3)))
        M_=Matrix.Translation(c+V((-.17,-.40,-.24+.03*a)))@Matrix.Rotation(rad(-24),4,'X')@Matrix.Rotation(rad(6),4,'Y');B_.matrix_world=M_;pp.matrix_world=M_;camat(c+V((0,-4.2,zz)),c+V((-.01,0,zz-.13+.04*ez(u))),1.18-.12*ez(u),1-2*u);globals()['near']=4.0
    globals()['FOCUS']=lambda:c;return f
@act_
def n1():
    inkyset('stand',-8,'calm',fit='coat',lw=.55,drop='FF8A2E');c0=h.headc.copy();dp_=max([q for q in hair if q is not stem_],key=lambda q:len(q[0][0].data.vertices)*max(q[0][0].dimensions))[0][0];dc=[flat('dn%d'%i,c) for i,c in enumerate(('FF8A2E','6FD0FF','B48AFF','8A8898'))]
    W0=[o for o in C.objects if o.name.startswith('wl')][0];DG=[o for o in C.objects if o.name.startswith('dg')];wm=[(flat('wa%d'%i,a),flat('wb%d'%i,b)) for i,(a,b) in enumerate((('8A3A2A','B8502E'),('1E4A86','2C62A6'),('3E2A6E','54388E'),('3A3A46','484856')))];ts=(rt(64.35),rt(65.6),rt(66.95))
    def f(t,u):
        i=sum(t>=q for q in ts);dp_.data.materials[0]=dc[i];W0.data.materials[0]=wm[i][0]
        for o in DG:o.data.materials[0]=wm[i][1]
        P=breathe(cp(h.P0),t,0,1-.25*i);md,kw=(('worried',dict(lid=1.0)),('sad',{}),('tired',dict(mouth='flat')),('deadpan',dict(lid=.44,by=17.5,ba=0)))[i]
        if blinkat(t,.7,*[q-.08 for q in ts]):kw=dict(kw,lid=.08)
        hrot(P,0,3*i);ink(P,md,(1,.3,-.4),sway(t,1.2-.35*i),t,**kw);M.update(shaftc=('FFC080','B0E0FF','D8C0FF','C8C8D0')[i],hz=(('B8502E','8A3A2A'),('2C62A6','1E4A86'),('54388E','3E2A6E'),('484856','3A3A46'))[i]);camat(c0+V((-.1,-4,.03)),c0+V((0,0,.12)),1.75-.30*u,0);globals()['near']=4
    return f
# ---------------------------------------------------------------- the hug nobody feels
def hugarms(s,yaw,o=(0,0,0),r=1,z=.86):   # little arms round whoever stands in front
    P=cp(s.P0);P['chestR']=(yaw,10*r,0);P['hipR']=(yaw,5*r,0)
    for q,k in(('.L',1),('.R',-1)):hand(P,q,yaw,V((k*.24,-.10,.75)).lerp(V((k*.13,-.40,z)),r),(-k*.75*r-.0,-.7,.05),(k*1,.1,-.1),None,o)
    return P
@act_
def r1():
    s=SM(-1.6,.0,82,lw=.95,pz='calm');inkyset('stand',-62,'deadpan',fit='coat',lw=.9,px=.12);ta=.75
    def f(t,u):
        x=-1.45+1.17*ez(t/ta)*1.0;s.W=Matrix.Translation(V((x,-.02,0)))@Matrix.Diagonal((s.kk,s.kk,s.kk,1));r=ez((t-ta+.25)/.35);P=hugarms(s,82,r=r)
        if t<ta:q=walkp(s,cp(s.P0),82,t*2.2,A=.2);[P.__setitem__(k,q[k]) for k in('foot.L','foot.R','pelvis')]
        hrot(P,-22*r,-6*r,10*r);solo(s,P,dict(mood=1.4,lid=.1 if r>.6 else 1,vis='rest',by=.6));k=math.exp(-max(0,t-ta)*6) if t>ta else 0;P=breathe(cp(h.P0),t);twist(P,0,-5*k);hrot(P,0,8*ez((t-1.0)/.5));ink(P,'deadpan',(.3,.2,-1),((-10*k*math.cos(t*12),0),(-22*k*math.cos(t*12-1),0)),t*.4,**(dict(lid=.08) if blinkat(t,1.3) else {}));camat((-.1,-6.8,1.1),(.0,0,1.05),3.9-.4*u,0);globals()['near']=6.8
    return f
@act_
def r2():
    s=SM(-.30,-.34,150,lw=.6,pz='calm');inkyset('stand',-18,'deadpan',fit='coat',lw=.55);c0=h.headc.copy()
    def f(t,u):
        P=hugarms(s,150);hrot(P,20,-4,8);solo(s,P,dict(lid=.1,mood=1.2));P=breathe(cp(h.P0),t,0,.6);e_=ez((t-.7)/.7);hrot(P,0,14*e_)
        ink(P,'deadpan' if t<.8 else 'sad',(.3,.2,-1),((1.5*math.sin(t*1.5),0),(4*math.sin(t*1.5-1),0)),t*.3,**(dict(lid=.08) if blinkat(t,.72) else dict(lid=.46,slant=-3,mouth='flat') if t>=.8 else dict(gx=0)));camat(c0+V((.2,-4.2,.1)),c0+V((-.03,0,-.01)),1.95-.22*u,-1);globals()['near']=4.2
    return f
# ---------------------------------------------------------------- next winter
@act_
def w1():
    s=SM(0,9,14,lw=1.3,pz='calm')
    def f(t,u):
        p=V((1.5+.35*t,8.0-1.35*t,0));s.W=Matrix.Translation(p)@Matrix.Diagonal((s.kk,s.kk,s.kk,1));P=walkp(s,cp(s.P0),14,t*1.7,A=.2);hrot(P,0,4);solo(s,P,dict(mood=.9));camat((-.6+.5*u,-7,1.5),(1.4,8,1.55),10.5,0);globals()['near']=13
    globals()['FOCUS']=lambda:s.W@s.B['head'].translation;return f
@act_
def w2():
    s=SM(0,0,24,lw=.62,pz='calm')
    def f(t,u):
        P=walkp(s,cp(s.P0),24,t*1.7,A=.2);k=ez((t-.9)/.4)*(1-ez((t-1.9)/.3));hrot(P,-8,10*k-3);solo(s,P,dict(mood=1.2-.5*k,by=.5+.4*k,gy=-.6*k,lid=.12 if blinkat(t,.85,1.85) else 1.05,vis='rest' if t<1.95 else 'E'));o=V((.55*t-.7,0,0));c=V((0,0,1.0*s.kk+.10));camat(c+V((-.35+.4*u,-4.4,.05))+V((0,0,0)),c+V((.02,0,0)),1.75-.1*u,0);globals()['near']=4.4
    globals()['FOCUS']=lambda:s.W@s.B['head'].translation;return f
SH_=(.1,.5)
@act_
def w3():
    s=SM(SH_[0],SH_[1],6,lw=.9,pz='calm');H_=hole(SH_[0],SH_[1],.72,5)
    def f(t,u):
        P=breathe(cp(s.P0),t);r=ez((t-.1)/.35);hy=.09*abs(math.sin(max(0,t-.25)*7.2))*(t<1.35);shift(P,(0,0,hy));w=ez((t-1.45)/.2)
        for q,k in(('.L',1),('.R',-1)):hand(P,q,6,V((k*.22,-.03,.72)).lerp(V((k*.46,-.04,1.14-.12*w)),r),V((0,0,-1)).lerp(V((k*.8,-.1,.6)),r),(k*.3,1,0),None,(0,0,hy*1.4))
        hrot(P,0,-10*r*(1-w)+30*w);s.gest(*(('open','open') if r>.5 else ('relax',)*2));solo(s,P,dict(mood=1.6-3*w,vis='A' if w<.5 else 'O',by=1.1,lid=1.1+.2*w,gy=-.8*w));openhole(H_,(t-1.35)/.75,False);camat((.4,-6.4,.60),(.1,.3,.92-.12*u),3.9-.4*u,3);globals()['near']=6.9
    globals()['FOCUS']=lambda:s.W@s.B['head'].translation;return f
@act_
def w4():
    s=SM(SH_[0],SH_[1],6,lw=.95,pz='calm');H_=hole(SH_[0],SH_[1],.72,5);sp=splash((*SH_,0),7,40,.9);sh=shards((*SH_,0),8,12);c=.30
    def f(t,u):
        d=max(0,t-c);z=-5.2*d*d-.8*d;openhole(H_,1,t>=c-.09);P=breathe(cp(s.P0),t);shift(P,(0,0,z))
        for q,k in(('.L',1),('.R',-1)):hand(P,q,6,V((k*.42,-.06,1.10+.25*min(1,d*5))),(k*.2,-.1,1),(k*1,.3,0),None,(0,0,z))
        s.gest('open','open');hrot(P,0,20-46*min(1,d*6));solo(s,P,dict(mood=-1.6,vis='O',by=1.4,lid=1.35));sp(d-.10);sh(d);camat((.5,-6.6,2.3-.2*u),(.12,.4,.62-.18*ez(u*1.5)),4.6-.7*ez(u),-2);globals()['near']=7
    globals()['FOCUS']=lambda:V((.1,.5,.4));return f
@act_
def w5():
    inkyset('stand',-34,'deadpan',fit='coat',lw=.55);c0=h.headc.copy()
    def f(t,u):
        k=ez((t-.45)/.18);g=ez((t-1.25)/.4);P=breathe(cp(h.P0),t);hrot(P,8*(1-k),-7*k*(1-g)+8*g);twist(P,0,16*g);shift(P,(-.55*g*g,0,-.04*g),False);md,kw=('deadpan',{}) if t<.42 else ('shocked',dict(iris=.42)) if t<1.2 else ('scared',{});ink(P,md,(1.6,.3,.1),((-20*math.exp(-max(0,t-.45)*5)*(t>.45)+3*math.sin(t*2),0),(-46*math.exp(-max(0,t-.45)*4)*(t>.45)*math.cos(t*10)+6*math.sin(t*2),0)),t,**(dict(lid=.08) if blinkat(t,.36) else kw));camat(c0+V((-.2,-4,.0)),c0+V((-.04-.1*g,0,.12)),1.95-.38*ez((t-.4)/.5),-3*k);globals()['near']=4
    return f
def body(p,axis,face,k=1):   # stand a whole figure along any axis: axis = towards the head, face = where the chest looks
    z=V(axis).normalized();y=-(V(face)-z*V(face).dot(z)).normalized();x=y.cross(z);return Matrix.Translation(V(p))@Matrix((x,y,z)).transposed().to_4x4()@Matrix.Diagonal((k,k,k,1))
def inkW(P,W_,mood,wind,sw,t,**kw):
    h.W=W_;h.solve(P);h.headc=W_@h.headc
    if sc:h.B['neck']=W_@h.B['neck'];scarf(h,sc,1.3+t,V(wind))
    swing(*sw);h.set(mood,**kw)
HYAW,HROLL=0,float(os.environ.get('HROLL','-100'))
def swimP(P,t,w=5.5):
    P['hipR']=(0,6,0);P['chestR']=(0,-6,0);P['headR']=(HYAW,-8,HROLL);a=(t*w/math.tau)%1;s_=ez(a/.45) if a<.45 else 1-ez((a-.45)/.55)
    for q,k in(('.L',1),('.R',-1)):hand(P,q,0,V((k*.36,-.16,1.30 if k<0 else 1.02)).lerp(V((k*.46,.06,.80)),s_),(k*.5*s_,-.3,1-1.3*s_),(k*1,.3,-.2));x=math.sin(t*w*1.6+(0 if k>0 else math.pi));P['foot'+q]=(V((k*.09,.10+.17*x,.13)),k*4,58,0)
    return P
@act_
def u3():
    b_=under_();inkyset('stand',0,'determined',fit='coat',lw=.9,drop='8FE6FF');HP=dict(h.P0);h.gest('open','open')
    def f(t,u):
        p=V((-1.35,0,3.3)).lerp(V((.35,0,1.95)),u);ax=V((.86,0,-.50));W_=body(p-ax*.55,ax,(-.15,-1,-.15));inkW(swimP(cp(HP),t),W_,'determined',(-1.6,.1,1.4),((10*math.sin(t*6),22),(20*math.sin(t*6-1),40)),t);b_(t,1.1);camat((.1,-7.4,1.9),(-.25+.3*u,0,2.05-.25*u),4.5,-7);globals()['near']=7
    return f
@act_
def u4():
    b_=under_();s=SM(.45,0,-10,lw=.85,pz='calm');s.gest('open','open');inkyset('stand',0,'scared',fit='coat',lw=.85,drop='8FE6FF');HP=dict(h.P0);h.gest('open','open')
    def f(t,u):
        P=cp(s.P0);w=math.sin(t*2.2)
        for q,k in(('.L',1),('.R',-1)):hand(P,q,0,V((k*.40,-.12,1.22+.05*w*k)),(k*.3,-.1,1),(k*1,.2,-.3));P['foot'+q]=(V((k*.10,-.05*k,.10)),k*8,44,0)
        P['headR']=(0,-20+4*w,12);P['chestR']=(0,-10,4);P['hipR']=(0,6,0);s.W=body((.62+.03*w,0,.62-.34*t),(.30,.10,.95),(-.15,-1,.2),s.kk);solo(s,P,dict(lid=.08,mood=-.4,vis='O' if t<.5 else 'rest'))
        g=ez(t/1.1);ax=V((.84,0,-.54)).normalized();Hh=V((-1.75,.12,2.75)).lerp(V((-.30,.12,1.72)),g);Q=swimP(cp(HP),t);W_=body(Hh-ax*.9,ax,(-.15,-1,-.2));tg=W_.inverted()@((s.W@s.B['fore.L' if 0 else 'fore.R'])@V((0,.16,-.06)));gg=ez((t-.35)/.5);Q['hand.L']=Q['hand.L'].lerp(tg,gg);inkW(Q,W_,'scared',(-1.4,.1,1.4),((8,20),(16,34)),t);b_(t,.6);camat((.1,-7,1.45),(.12,0,1.45),3.6-.25*u,-4);globals()['near']=7
    return f
# ---------------------------------------------------------------- on the ice
def kneelP(yaw,px,py,ch=20):   # both knees down, upright enough to hold someone
    f=rot(yaw);T0=V((px,py,0));P=dict(pelvis=T0+f@V((0,.10,.30)),hipR=(yaw,8,0),chestR=(yaw,ch,0),headR=(yaw,20,0))
    for q,k in(('.L',1),('.R',-1)):P['foot'+q]=(T0+f@V((k*.10,.36,.09)),yaw+k*6,60,-46);P['hand'+q]=T0+f@V((k*.16,-.30,.42));P['handD'+q]=(f@V((-k*.4,-.9,-.1))).normalized();P['pole'+q]=f@V((k*1,.3,-.2));P['handN'+q]=V((0,0,-1))
    return P
def lying(s,x,y,z=.13):   # on his back, head to the right
    P=cp(s.P0);P['hipR']=(0,0,0);P['chestR']=(0,4,0);P['headR']=(18,-6,0)
    for q,k in(('.L',1),('.R',-1)):hand(P,q,0,V((k*.36,.05,.72)),(k*.4,.1,-1),(k*.6,1,0));P['foot'+q]=(V((k*.11,.0,.07)),k*22,50,0)
    s.W=body((x,y,z),(1,.12,.0),(0,-.45,1),s.kk);return P
PUD=lambda:[quad([(x+a*math.cos(b),y+a*.35*math.sin(b),.005) for b in[math.tau*i/26 for i in range(26)]],flat('pud','8FB4E0')) for x,y,a in((-.05,-.10,1.15),(.9,-.25,.45),(-1.1,.05,.35))]
def holdP(s,t,ch=30,push=0):
    P=breathe(kneelP(-6,.02,.50,ch),t,0,1.2);P['pelvis']=P['pelvis']+V((0,0,-.02));CM=s.W@s.B['chest'];c=CM@V((0,.13,.11))
    for q,k in(('.L',1),('.R',-1)):P['hand'+q]=c+V((k*.075,.06,.05-.045*push));P['handD'+q]=V((-k*.55,-.75,-.25)).normalized();P['pole'+q]=V((k*1,.2,.3));P['handN'+q]=V((0,0,-1))
    P['chestR']=(-6,ch+4*push,0);return P
@act_
def b1():
    PUD();H_=hole(2.75,1.7,.85,5);openhole(H_,1,1);s=SM(0,0,0,lw=.85,pz='calm');inkyset('stand',-40,'worried',fit='coat',lw=.85);h.gest('open','open')
    def f(t,u):
        P=lying(s,-.62,-.02);solo(s,P,dict(lid=.08,mood=-.2));on=.9<t<2.2;pu=max(0,math.sin((t-.9)*13)) if on else 0;P=holdP(s,t,30,pu);hrot(P,14,10+5*pu)
        ink(P,'worried' if t<.9 else 'scared' if on else 'worried',(1.2,.3,-.2),((4*math.sin(t*13 if on else t*2),0),(11*math.sin((t*13 if on else t*2)-1),0)),t,**(dict(ba=-20,lid=1.05) if not on else dict(extra='')));camat((-.2+.4*u,-7.2,1.45),(.06,0,.66),4.0-.6*u,0);globals()['near']=7.2
    return f
def faceset(lw=.5,yaw=-26):inkyset('stand',yaw,'worried',fit='coat',lw=lw);return h.headc.copy()
@act_
def b2():
    c0=faceset(.55);a,b=1.15,2.2
    def f(t,u):
        k=ez((t-a)/1.6);P=breathe(cp(h.P0),t,0,1+2*k);s=math.sin(t*34)*k;hrot(P,.8*s,16-8*k,.5*s);md,kw=('tired',dict(lid=.42,mouth='flat')) if t<a else ('worried',dict(lid=.9,ba=-16)) if t<b else ('scared',dict(extra='',iris=.5))
        if blinkat(t,.5,a-.05,b-.08):kw=dict(kw,lid=.08)
        ink(P,md,(1.2,.3,-.2),((2*math.sin(t*2)+2.5*s,0),(5*math.sin(t*2-1)+8*s,0)),t,**kw);camat(c0+V((-.2,-4,.05)),c0+V((-.02,0,.09)),2.0-.55*ez(u),-1);globals()['near']=4
    return f
@act_
def b3():
    c0=faceset(.42)
    def f(t,u):
        s=math.sin(t*36);P=breathe(cp(h.P0),t,0,3);hrot(P,.9*s,4,.6*s);ink(P,'scared',(1.2,.3,-.2),((3*s,0),(9*s,0)),t,tears=1 if t>.35 else 0,extra='',mouth='wobble' if t>.35 else 'grit',ba=-20,lid=1.15);camat(c0+V((-.15,-3.4,.05)),c0+V((-.02,0,.12)),1.36-.10*u,2);globals()['near']=3.4
    return f
@act_
def b4():
    c0=faceset(.46)
    def f(t,u):
        k=ez((t-.35)/1.1);s=math.sin(t*36)*(1-k);P=breathe(cp(h.P0),t,0,3-2.5*k);hrot(P,.9*s,4+5*k,.6*s);md,kw=('crying',dict(lid=.9)) if t<.6 else ('sad',dict(lid=.6)) if t<1.1 else ('tired',dict(mouth='flat',lid=.44)) if t<1.6 else ('deadpan',dict(lid=.42,by=17.5,ba=0))
        if blinkat(t,.52,1.04,1.55):kw=dict(kw,lid=.08)
        ink(P,md,(1.2,.3,-.2),((3*s,0),(9*s,0)),t*(1-.6*k),**kw);camat(c0+V((-.15,-3.6,.0)),c0+V((-.02,0,.11)),1.36+.12*u,1-1*u);globals()['near']=3.6
    return f
@act_
def b5():
    c0=faceset(.46);a=.28
    def f(t,u):
        k=ez((t-a)/.2);s=math.sin(t*38)*k*(1-.6*ez((t-1.3)/.6));P=breathe(cp(h.P0),t,0,2.5);hrot(P,1.4*s,9-16*k*(1-ez((t-1.3)/.6))+6*ez((t-1.3)/.6),1*s);g=t-1.35
        md,kw=('deadpan',dict(lid=.42,by=17.5,ba=0)) if t<a else ('scream',dict(tears=1,extra='furrow',mouth='grit')) if t<a+.55 else ('angry',dict(tears=1,lid=.72,low=.1,slant=4,ba=-6,by=16,mouth='teeth',extra='furrow')) if g<0 else ('crying',dict(lid=.85,ba=-16))
        ink(P,md,(1.4,.3,.1),((10*s,0),(26*s,0)),t,**kw);camat(c0+V((-.15,-3.6,.0)),c0+V((-.02,0,.11)),1.48-.12*k,-2*k);globals()['near']=3.6
    return f
@act_
def b6():
    s=SM(0,0,0,lw=.5,pz='calm');PUD()
    def f(t,u):
        o=ez((t-.25)/.35);P=lying(s,-.72,-.02);c_=2.5*math.sin(t*20)*(t<.28);hrot(P,-14*o+c_,-10*o+c_,0);v='O' if .05<t<.2 else ('A','O','E')[int(t*9)%3] if rt(99.3)<t<rt(99.75) else 'rest';solo(s,P,dict(lid=.08 if o<.4 else .45+.4*ez((t-.55)/.5) if not blinkat(t,1.3) else .1,mood=-.2+.9*ez((t-1.2)/.3),vis=v,gx=-.3*o,by=.4*o));c=s.W@(s.B['head']@V((0,.11,.03)));camat(c+V((-.10,-2.6,2.9)),c+V((-.03,0,0)),1.20-.14*u,-62+6*u);globals()['near']=3.9
    globals()['FOCUS']=lambda:s.W@s.B['head'].translation;return f
@act_
def e1():
    PUD();H_=hole(2.75,1.9,.85,5);openhole(H_,1,1);s=SM(.02,-.17,70,lw=.7,pz='calm');inkyset('stand',-60,'crying',fit='coat',lw=.7);h.gest('open','open');s.gest('open','open')
    def f(t,u):
        b=.010*math.sin(t*7)*(1-u);P=hugarms(s,72,z=.84);hrot(P,-62,-2,12);shift(P,(0,0,b-.17),False);solo(s,P,dict(lid=.1,mood=1.3 if t>.8 else .3,by=.6));P=breathe(kneelP(-70,.34,.08,10),t,0,2);P['pelvis']=P['pelvis']+V((0,0,.10));P['hand.R']=V((-.12,-.30,.70+b));P['handD.R']=V((-.25,.75,.35)).normalized();P['pole.R']=V((.1,-1,-.3));P['handN.R']=V((-1,-.2,0));P['hand.L']=V((-.14,.06,.60+b));P['handD.L']=V((-.4,-.8,.1)).normalized();P['pole.L']=V((.2,1,-.2));P['handN.L']=V((-1,0,0));P['headR']=(-40,8,-10)
        ink(P,'crying' if t<1.3 else 'happytears',(1.2,.3,-.1),sway(t,1),t,**(dict(mouth='wobble') if t<1.3 else dict(mouth='smile')));camat((-.2,-6.6,1.05),(.06,0,.92),2.75-.35*u,0);globals()['near']=6.6
    return f
@act_
def e2():
    inkyset('sit',14,'calm',fit='street',lw=.8,px=.40);HP=dict(h.P0);e=people.Person('NS','SAMI');k=CAST['SAMI']['k']*.86;gg=_pose('sit',-10,0,0);gg.pop('g');e.kk=k;e.pos=V((-.50,.02,.0));e.W=Matrix.Translation(e.pos)@Matrix.Diagonal((k,k,k,1));e.P0=gg;noshade(e);e.solve(gg);e.lines(.8);A_E.append(e);HD=V((-.045,-.13,.17))
    def f(t,u):
        P=breathe(cp(gg),t,1);hand(P,'.L',-10,V((0,0,0)),(.7,-.5,-.1),(.8,.4,.2));P['hand.L']=toL(e,HD+V((-.02,0,.015)));a=ez((t-2.3)/.5);P['headR']=(18-10*a,-5,4+7*a);solo(e,P,dict(gx=.4*(1-a),mood=1.3,by=.6,vis='E' if t<1.2 else 'rest',lid=.1 if blinkat(t,1.1,2.9) else 1));P=breathe(cp(HP),t);P['hand.R']=HD+V((.045,0,0));P['handD.R']=V((-.8,-.45,-.1)).normalized();P['pole.R']=V((-.3,.9,.2));b=ez((t-1.0)/.6)*(1-ez((t-2.4)/.6));P['headR']=(8-34*b,2+8*b,0)
        ink(P,'calm' if t<1.2 else 'smile',(1.6,.2,.1),sway(t,1.4),t,**(dict(lid=.1) if blinkat(t,1.12,3.1) else dict(iris=1,lid=.85,extra='') if t>=1.2 else {}));camat((.05,-5.8,.52+.35*ez(u)),(-.02,0,.60+.22*ez(u)),3.0+1.3*ez(u),0);globals()['near']=5.6
    return f
