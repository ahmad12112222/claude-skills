"""Inky trains: whole-body moves as cut-outs (colour, direction and shadow pictures).  train.py W H SPP SHOT OUT THREADS "frames|all"   SHOT 'plate' draws the empty gym for each camera"""
import os,sys,math,random
XARG=sys.argv[1:8];HERE_=os.path.dirname(os.path.abspath(__file__));src=open(os.path.join(HERE_,'..','jump','fig.py')).read()
head_=src[:src.index("CO=mat('coatx'")];mid=src[src.index("def swing(") if "def swing(" in src else 0:0]
K_XARG=XARG[:];__file__=os.path.join(HERE_,'..','jump','fig.py');exec(head_)
XARG=K_XARG;W_,H_,SPP_,SHOT_,OUT_,TH_,FR=XARG
SC_=mat('scx','E8413A','8E1C3A',None);SC2=mat('scx2','FF6A4E','B22A40',None);STL=mat('stl','8E97BC','4A5078',None);DK=mat('dkm','34384F','181A30',None);RED=mat('redp','E8483C','9A2440',None);BLU=mat('bllb','F28C38','B0502C',None);BLK=flat('blkl','241826');GLS=mat('gls','20243E','0E1024',None);GFR=mat('gfr','E8413A','8E1C3A',None);WHT=flat('whl','F4F8FF')
F=V((0,-1,0));dn=(0,-.2,-1)
def person(yaw,mood='calm',lw=1.):inkyset('stand',yaw,mood,fit='street',lw=lw);noshade(h);h.lines(lw)
def loc(P,yaw,o=(0,0,0)):   # poses are written facing the reader; turn the whole thing round
    f=rot(yaw);o=V(o)
    for k in list(P):
        v=P[k]
        if k in('hipR','chestR','headR'):P[k]=(v[0]+yaw,*v[1:])
        elif k.startswith('foot'):P[k]=(f@v[0]+o,v[1]+yaw,*v[2:])
        elif k in('pelvis','hand.L','hand.R'):P[k]=f@v+o
        elif isinstance(v,V):P[k]=f@v
    return P
LEG=(TH+SN)*.985
def plank(hz,spread=.10,hx=.27,one=None,headp=22,heady=0,tw=0,rise=0,by=0):   # hz = shoulder height, toes stay where they are
    P={};pit=60;ball=V((0,0,.035));an=ball-rot(0,pit)@V((0,-.105,-.090));L=LEG+.01+.155+h.SY;s=max(-.3,min(.9,(hz-an.z)/L));a=math.asin(s);d=V((0,-math.cos(a),s));up=V((0,s,math.cos(a)));pe=an+d*(LEG+.01)+V((0,0,rise));P['pelvis']=pe;p_=90-math.degrees(a);P['hipR']=(0,p_-2,0);P['chestR']=(0,p_+2,tw);P['headR']=(heady,headp,0)
    sh=pe+d*(.155+h.SY);top=an.y-math.cos(math.asin((.50-an.z)/L))*L-.01
    for q,x in(('.L',1),('.R',-1)):
        P['foot'+q]=(an+V((x*spread,0,0)),x*4,pit,-pit);P['hand'+q]=V((x*hx,top,.062));P['handD'+q]=V((x*.18,-1,-.05)).normalized();P['handN'+q]=V((0,0,1));P['pole'+q]=V((x*.9,.8,.25))
    if one:
        x=1 if one=='.L' else -1;q='.R' if one=='.L' else '.L';y=-x   # one = the hand on the floor, the other rests on the small of his back
        P['hand'+one]=V((x*.055,top,.062));P['pole'+one]=V((x*1,.55,.2));P['hand'+q]=pe+d*.12+up*.165+V((y*.02,0,0));P['handD'+q]=(V((-y*1,0,0))+d*.35).normalized();P['handN'+q]=up;P['pole'+q]=(V((y*1,0,0))+up*.55-d*.1).normalized()
    return P,sh
def situp(q,headx=0):   # q 0 flat, 1 up
    P={};P['pelvis']=V((0,.02*q,.125));hp=lp(-84,-22,q);cp_=lp(-90,20,q);P['hipR']=(0,hp,0);P['chestR']=(0,cp_,0);P['headR']=(headx,lp(-58,16,q),0);mid=P['pelvis']+rot(0,hp)@V((0,0,.155));cu=rot(0,cp_)@V((0,0,1));nk=mid+cu*.315;hd=nk+(cu*.6+V((0,0,.4))).normalized()*h.NL;HR=rot(headx,P['headR'][1]);c=hd+HR@V((0,0,R-.02))
    for x_,k in((1,'.L'),(-1,'.R')):
        P['foot'+k]=(V((x_*.12,-.50,.092)),x_*6,0,0);P['hand'+k]=c+HR@V((x_*(R+.005),.03,-.075));P['handD'+k]=(HR@V((-x_*.10,.35,.95))).normalized();P['handN'+k]=(HR@V((x_,0,0))).normalized();P['pole'+k]=(HR@V((x_*1,-.35,-.1))).normalized()
    return P
def grip(k,d=.075):v=h.B['hand'+k];return V(v.translation)+h.PP['handD'+k]*d
def go(P,g=('relax','relax'),mood='calm',sw=((0,0),(0,0)),**kw):h.gest(*g);h.PP=P;h.solve(P);swing(*sw);h.set(mood,**kw)
def jl(t,*ev):   # what the hair does after each jolt (time, strength)
    a=sum(k*ring(t-e,4.5,13) for e,k in ev);b=sum(k*ring(t-e-.05,3.8,11) for e,k in ev);return ((3*a,9*a),(6*b,30*b))
def cyl2(name,r,l,m,line=1.,n=28,ch=.012):   # along x, centred
    v,f=[],[];pr=[(-l/2,0),(-l/2,r-ch),(-l/2+ch,r),(l/2-ch,r),(l/2,r-ch),(l/2,0)]
    for x,q in pr:v+=[(x,q*math.cos(math.tau*j/n),q*math.sin(math.tau*j/n)) for j in range(n)]
    for i in range(len(pr)-1):f+=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for j in range(n)]
    return obj(name,v,f,m,LN*line)
class Bell:
    def __init__(s,lw=1.):
        s.o=[(cyl2('dbb',.018,.30,STL,lw),0)]
        for x in(-1,1):s.o+=[(cyl2('dbp',.088,.045,DK,lw),x*.095),(cyl2('dbq',.070,.040,RED,lw),x*.137)]
    def at(s,c,ax):
        ax=V(ax).normalized();u=V((0,0,1)) if abs(ax.z)<.9 else V((0,1,0));y=u.cross(ax).normalized();z=ax.cross(y);M=Matrix((ax,y,z)).transposed().to_4x4();M.translation=V(c)
        for o,d in s.o:o.matrix_world=M@Matrix.Translation((d,0,0))
class Ball:
    def __init__(s,r=.135,lw=1.):
        s.r=r;v,f=sph(r,40,24);s.o=[obj('bal',v,f,BLU,LN*lw)]
        for k in range(3):
            v,f=[],[];n=56
            for j in range(n):
                a=math.tau*j/n;c,q=math.cos(a),math.sin(a)
                for w in(-.0055,.0055):
                    p=V((c,q,w/r)) if k==0 else V((c,w/r,q)) if k==1 else V((c*.80+0,.60,q*.80))+V((0,w/r,0))
                    v.append(tuple(p.normalized()*r*1.006))
            f=[(2*j,2*((j+1)%n),2*((j+1)%n)+1,2*j+1) for j in range(n)];s.o.append(ns(obj('bln',v,f,BLK)))
    def at(s,c,sx=0,sz=0,sq=1):
        M=Matrix.Translation(V(c))@Matrix.Diagonal((1/math.sqrt(sq),1/math.sqrt(sq),sq,1))@Matrix.Rotation(sz,4,'Z')@Matrix.Rotation(.35,4,'X')@Matrix.Rotation(sx,4,'X')
        for o in s.o:o.matrix_world=M
class Shades:   # sits on his round face; held by the arm at the side
    def __init__(s,lw=1.):
        s.o=[];s.G=V((-.262,.215,.075));q=lambda az,el,r:(r*math.sin(rad(az))*math.cos(rad(el)),R-.02+r*math.sin(rad(el)),r*math.cos(rad(az))*math.cos(rad(el)))
        def patch(pts,r0,r1,m,line):n=len(pts);c=(sum(p[0] for p in pts)/n,sum(p[1] for p in pts)/n);v=[q(*p,r1) for p in pts]+[q(*p,r0) for p in pts]+[q(*c,r1+.002)];s.o.append(obj('shd',v,[(j,(j+1)%n,2*n) for j in range(n)]+[(j,n+j,n+(j+1)%n,(j+1)%n) for j in range(n)],m,LN*line))
        def rr(cx,cy,w,h_,p=3.2,n=36,ti=0):return [(cx+w*math.copysign(abs(math.cos(a))**(2/p),math.cos(a)),cy+h_*math.copysign(abs(math.sin(a))**(2/p),math.sin(a))+ti*math.cos(a)*3) for a in[math.tau*j/n for j in range(n)]]
        for x in(-1,1):
            patch(rr(x*25,-8,20,16,ti=x),R*1.0,R*1.055,GFR,lw);patch(rr(x*25,-8,16.5,12.5,ti=x),R*1.05,R*1.075,GLS,0)
            for a,w in((-7,3.2),(1,1.5)):s.o.append(ns(obj('shg',[q(x*25+a+d,-8+e,R*1.082) for d,e in((-3.4,-8),(-3.4+w*1.6,-8),(3.4+w*1.6,8),(3.4,8))],[(0,1,2,3)],flat('shgl','8FA2E0'))))
            patch([(x*44,-4),(x*92,-1),(x*92,3),(x*44,3)][::x],R*1.005,R*1.05,GFR,lw*.8)
        patch([(-6,-4),(6,-4),(6,1),(-6,1)],R*1.0,R*1.06,GFR,lw*.8)
    def at(s,M,hand=None,k=1):   # M = head; hand = place of the holding fingers, or None when worn
        T=M.copy()
        if hand is not None:T=Matrix.Translation(V(hand)-M@s.G)@M
        T=T@Matrix.Translation(s.G)@Matrix.Scale(max(.01,k),4)@Matrix.Translation(-s.G) if k<1 else T
        for o in s.o:o.matrix_world=T;o.hide_render=k<=.02
def wear(P,M,g,q,a,d=.075):   # move hand q (0..1) to where the glasses are held
    return P
ACT_={}
def shot(f):ACT_[f.__name__]=f;return f
@shot
def scarf_():   # pulls the scarf off and throws it aside
    Y=-14;person(Y,'calm',1.);h.scarfring(SC_,.088,.040,.012);ring_=h.parts[-1][0];SF=[Flap('sfA',SC_,SC2,nu=5,nv=34,th=.012),Flap('sfB',SC_,SC2,nu=5,nv=30,th=.012)];q=lambda **k:ps(h,Y,**k)
    A=q();G=q(chest=(6,4,0),head=(6,8,0),L=((.13,-.23,1.10),(-.6,.2,.7),(1,-.1,-.5)),R=((-.13,-.23,1.10),(.6,.2,.7),(-1,-.1,-.5)));W1=q(chest=(-12,8,-3),head=(-14,4,-5),L=((.12,-.24,1.10),(-.6,.0,.6),(1,-.1,-.5)),R=((-.22,-.24,1.02),(.4,-.3,.7),(-1,.1,-.4)));PL=q(x=-.03,chest=(-30,2,-8),hip=(-10,0,0),head=(-34,2,-8),L=((.24,.0,.80),dn,(1,.5,-.2)),R=((-.52,-.20,1.36),(-.7,-.1,.6),(-.5,.5,-.6)));TH_1=q(x=.04,chest=(26,6,6),hip=(8,0,0),head=(4,2,4),L=((.30,.02,.80),dn,(1,.5,-.2)),R=((-.12,-.42,1.30),(.8,-.6,.2),(-1,.2,-.4)));TH_2=q(x=-.05,chest=(-34,4,-8),hip=(-12,0,0),head=(-36,4,-6),L=((.26,.05,.82),dn,(1,.5,-.2)),R=((-.62,-.10,1.16),(-1,-.1,.1),(-.3,.6,-.6)));E_=q(head=(4,0,0),chest=(0,-4,0),L=((.27,-.02,.72),dn),R=((-.27,-.02,.72),dn))
    KY=[(0,A),(.30,G,dict(d=.15)),(.62,W1,dict(d=.10,over=.3)),(.92,PL,dict(d=.15,over=.20)),(1.42,TH_1,dict(d=.18)),(1.72,TH_2,dict(d=.12,over=.25)),(2.25,E_,dict(d=.22))];off=.98;rel=1.80
    st_={}
    def f(i,t):
        s=i/30;P=poses(KY,s);P=alive(P,s,1) if s<.25 else P;fi='fist' if s>.42 else 'relax';go(P,('fist' if .42<s<.95 else 'relax',fi if s<rel+.05 else 'open'),'calm' if s<.3 else 'focused' if s<.92 else 'determined' if s<2.25 else 'smirk',jl(s,(.92,-1),(1.72,1.1)))
        N_=h.B['neck'];R4=N_.to_3x3();b2=(R4@V((0,0,-1))).normalized();sn=ez((s-.62)/.3)
        ring_.hide_render=s>off
        if s<off:
            for fl,x,l in zip(SF,(1,-1),(.52,.40)):fl.set(lambda u:N_@V((x*.055+(u-.5)*.11,.015,-.125)),V((.12*math.sin(s*3),.10,-1))+b2*.3,l,s*.8,lambda u:R4@V((1,0,0)),.05,.03+.05*sn,5,1,ph=2+x,hem=.02,q0=lambda u:b2)
        else:
            g_=grip('.R',.06);v_=V((-.6,0,.0))
            if s<rel:st_['p']=g_
            p0=V((-.70,-.10,1.20));d=s-rel
            if d>0:g_=p0+rot(Y)@V((-3.6*d,-.2*d,1.0*d-2.6*d*d))
            hv=poses(KY,max(0,s-.10));dx=(P['hand.R']-hv['hand.R'])*7 if d<=0 else V((-2.6,0,.4-1.5*d));w=(V((0,0,-1))-dx).normalized()
            for fl,l,ph in zip(SF,(.86,.60),(0,1.6)):fl.set(lambda u:g_+V((0,(u-.5)*.12,(u-.5)*.05)),w,l,s*1.6,lambda u:V((0,1,.3)),.10,.055,6.5,1,ph=ph,hem=.02)
        camat((0,-7,1.02),(0,0,.99),4.0,0)
    return 90,f
@shot
def jumps():   # two star jumps and a high tuck
    Y=-10;person(Y,'determined',1.);q=lambda **k:ps(h,Y,**k)
    A=q(L=((.24,-.05,.72),dn),R=((-.24,-.05,.72),dn));C1=q(z=-.17,hip=(0,20,0),chest=(0,28,0),head=(0,-8,0),L=((.28,.22,.72),(.2,.7,-.7),(1,.6,.2)),R=((-.28,.22,.72),(-.2,.7,-.7),(-1,.6,.2)));C2=q(z=-.27,hip=(0,30,0),chest=(0,42,0),head=(0,-2,0),L=((.30,.30,.70),(.2,.9,-.4),(1,.6,.3)),R=((-.30,.30,.70),(-.2,.9,-.4),(-1,.6,.3)))
    ST=q(chest=(0,-10,0),head=(0,-8,0),L=((.47,-.04,1.42),(.6,0,.8),(.6,.6,-.4)),R=((-.47,-.04,1.42),(-.6,0,.8),(-.6,.6,-.4)));TK=q(hip=(0,-16,0),chest=(0,22,0),head=(0,0,0),L=((.25,-.34,.72),(-.6,-.3,-.7),(1,.1,.1)),R=((-.25,-.34,.72),(.6,-.3,-.7),(-1,.1,.1)));LD=q(z=-.20,hip=(0,22,0),chest=(0,30,0),head=(0,-6,0),L=((.40,-.16,.86),(.7,-.2,-.4),(1,.4,0)),R=((-.40,-.16,.86),(-.7,-.2,-.4),(-1,.4,0)))
    J=((.48,.50,.30,ST),(1.32,.50,.30,ST),(2.26,.76,.62,TK));KY=[(0,A)]
    for a,T_,hh,X in J:big=X is TK;KY+=[(a-(.32 if big else .22),C2 if big else C1,dict(d=.14,ant=0,over=.06)),(a-.03,X,dict(d=.11,ant=0,over=.10)),(a+T_-.07,LD,dict(d=.10,ant=0,over=.10)),(a+T_+.13,A,dict(d=.16,ant=0,over=.10))]
    ev=[(a,1.) for a,*_ in J]+[(a+T_,-1.5) for a,T_,*_ in J]
    def f(i,t):
        s=i/30;P=poses(KY,s);z=0
        for a,T_,hh,X in J:
            u=(s-a)/T_
            if 0<=u<=1:
                z=4*hh*u*(1-u);w=math.sin(math.pi*u)**.6
                for k,x in(('.L',1),('.R',-1)):
                    p,y_,pi_,to=P['foot'+k]
                    if X is ST:P['foot'+k]=(p+rot(Y)@V((x*.21*w,.02,.0)),y_+x*8*w,pi_+34*w,to)
                    else:P['foot'+k]=(p.lerp(P['pelvis']+rot(Y)@V((x*.11,-.22,-.17)),w*.96),y_,pi_+24*w,to)
        P=shift(P,(0,0,z));q_=0
        for a,T_,hh,X in J:q_+=.10*math.exp(-abs(s-a-T_-.04)*16)
        P['sq']=1-q_;air=z>.02;go(P,('open','open') if air else ('relax','relax'),'determined' if s<2.2 else ('shout' if air else 'smile'),jl(s,*ev));camat((0,-8,.98),(0,0,1.22),5.0,0);globals()['LIFT']=z
    return 104,f
def reps(s,T_,lo=.50,n=9,a0=.30):   # 0 up .. 1 down, slow down, fast up
    s-=a0
    if s<0 or s>n*T_:return 0
    u=(s/T_)%1;return ez(u/.52) if u<.52 else 1-ez((u-.60)/.30) if u>.60 else 1
@shot
def pushups():
    Y=62;person(Y,'determined',1.)
    def f(i,t):
        s=i/30;d=reps(s,1.0,n=3,a0=.22);P,_=plank(lp(.50,.235,d),headp=lp(20,14,d),heady=-34,hx=.27);P=loc(P,Y,(-.62,.28,0));go(P,('open','open'),'determined',((0,4*math.sin(s*6.3)),(0,16*math.sin(s*6.28-1.0))),lid=lp(1,.7,d));camat((0,-7,1.05),(.02,0,.53),3.35,0)
    return 98,f
@shot
def onehand():   # one hand on the floor, the other on his back
    Y=100;person(Y,'determined',1.)
    def f(i,t):
        s=i/30;d=reps(s,1.32,n=3,a0=.30);tr=.006*math.sin(s*43)*d;P,_=plank(lp(.50,.255,d)+tr,spread=.20,one='.R',headp=lp(18,12,d),heady=lp(-70,-64,d),tw=0);P=loc(P,Y,(-.60,-.12,0));go(P,('relax','open'),'determined' if s<1.7 else 'shout' if d>.5 and s>2.9 else 'angry',((0,4*math.sin(s*4.8)),(0,18*math.sin(s*4.8-1.0))));camat((0,-7,2.0),(.02,0,.50),3.25,0)
    return 128,f
@shot
def situps():
    Y=64;person(Y,'determined',1.)
    def f(i,t):
        s=i/30;u=reps(s,1.05,n=3,a0=.25);u=u*1.0;P=situp(u,-26);P=loc(P,Y,(-.10,.05,0));go(P,('relax','relax'),'determined' if u<.5 else 'focused',((0,-6*u),(0,24*math.sin(s*6-1)*.6)));camat((0,-7,1.1),(-.06,0,.56),3.3,0)
    return 104,f
@shot
def hold():   # a ball in one hand, a weight in the other; toss, catch, lift
    Y=-6;person(Y,'calm',1.);db=Bell();bl=Ball();q=lambda **k:ps(h,Y,**k);UPH=(0,-1,.12)
    lh=lambda x,y,z:((x,y,z),(.25,-1,.05),(.7,.8,-.4),(0,.05,-1));rh=lambda x,y,z,d=(0,-.55,.85):((x,y,z),d,(-.6,.8,-.5),(0,1,.4))
    A=q(L=lh(.31,-.27,1.00),R=rh(-.31,-.24,1.00));B=q(chest=(6,-4,3),head=(18,2,5),L=lh(.36,-.30,1.16),R=rh(-.31,-.16,.90));TS=q(z=.02,chest=(4,-9,2),head=(12,-16,3),L=lh(.35,-.30,1.30),R=rh(-.31,-.14,.88));CT=q(z=-.05,chest=(6,6,4),head=(14,6,4),L=lh(.35,-.32,.98),R=rh(-.31,-.16,.92));C_=q(chest=(-10,-4,-4),head=(-20,-4,-6),L=lh(.33,-.27,.98),R=rh(-.42,-.10,1.33,(-.15,-.05,1)));D_=q(head=(0,0,0),chest=(0,-3,0),L=lh(.36,-.30,1.12),R=rh(-.36,-.28,1.12))
    KY=[(0,A),(.35,B,dict(d=.16)),(.78,TS,dict(d=.10,over=.1)),(1.36,CT,dict(d=.09,ant=0,over=.25)),(1.75,C_,dict(d=.18)),(2.45,A,dict(d=.16)),(2.75,D_,dict(d=.16))];t0,t1=.88,1.42
    def f(i,t):
        s=i/30;P=poses(KY,s);go(P,('open','fist'),'calm' if s<.8 else 'awe' if s<1.4 else 'smile' if s<1.75 else 'determined' if s<2.5 else 'smirk',jl(s,(.80,.5),(1.40,-.7),(1.78,.5)))
        pc=lambda P_:P_['hand.L']+P_['handD.L']*.085+V((0,0,.135+.028))
        if t0<s<t1:
            u=(s-t0)/(t1-t0);a,b=pc(poses(KY,t0)),pc(poses(KY,t1));bl.at(a.lerp(b,u)+V((0,0,4*.42*u*(1-u))),-u*math.tau,0)
        else:bl.at(pc(P),0,0,1-.10*math.exp(-abs(s-t1-.03)*18))
        db.at(grip('.R'),rot(P['chestR'][0])@V((1,0,0)));camat((0,-7,1.12),(0,0,1.12),3.75,0)
    return 98,f
@shot
def multi():   # on one leg: squats, curls the weight and spins the ball on a finger, all at once
    Y=-20;person(Y,'focused',1.);db=Bell();bl=Ball();q=lambda **k:ps(h,Y,**k);r3=rot(Y)
    def f(i,t):
        s=i/30;w=s*math.tau/1.1;sq=.5-.5*math.cos(w);cu_=.5-.5*math.cos(w*1.0+1.4);k=ez(s/.35);a=lp(-8,122,cu_);wob=math.sin(s*5.1)*.012
        P=q(x=.095*k+wob,z=-.17*sq*k,y=.03*sq,hip=(0,8*sq,0),chest=(-4,14*sq,-5*k),head=(6,-9+4*sq,6))
        P['foot.R']=(P['pelvis']+r3@V((-.11-.05*sq,-.34-.10*sq,-.36+.02*sq)),Y-12,18,0);P['foot.L']=(r3@V((.10,0,0))+V((0,0,.09)),Y+4,0,0)
        cr=rot(*P['chestR']);sh=h.shoulder(P,-1);up_=(cr@V((-.16,-.10,-1))).normalized();el=sh+up_*ARM;fd=(rot(P['chestR'][0]-4)@V((-.06,-math.sin(rad(a)),-math.cos(rad(a))))).normalized();P['hand.R']=el+fd*FORE*.99;P['handD.R']=fd;P['pole.R']=r3@V((-.3,1,0));P['handN.R']=(rot(P['chestR'][0])@V((-1,0,0)))
        P['hand.L']=P['pelvis']+r3@V((.33,-.14,.80-.03*sq));P['handD.L']=V((0,0,1));P['handN.L']=r3@V((.3,1,0));P['pole.L']=r3@V((1,.4,-.4))
        go(P,('open','fist'),'focused' if s<2.2 else 'smirk',((0,5*math.sin(w)),(0,20*math.sin(w-1))),lid=1.);bl.at(P['hand.L']+V((0,0,.165+.133)),0,s*15);db.at(grip('.R'),cr@V((1,0,0)));camat((0,-7,1.12),(.06,0,.98),4.3,0)
    return 112,f
@shot
def shades():   # puts sunglasses on, poses, takes them off again
    Y=-10;person(Y,'calm',.8);sh_=Shades(.8);q=lambda **k:ps(h,Y,**k)
    A=q();
    def at(P,o=(0,0,0),dr=(.45,-.25,.75)):   # right hand holds the arm of the glasses that sit on this head
        h.solve(P);M=h.B['head'];g=M@sh_.G;d=(rot(P['headR'][0])@V(dr)).normalized();P['hand.R']=g-d*.105+rot(Y)@V(o);P['handD.R']=d;P['handN.R']=(rot(P['headR'][0])@V((-1,-.1,.2))).normalized();P['pole.R']=(rot(Y)@V((-1,.1,-.7)));return P
    BK=q(chest=(-14,4,-4),head=(-20,8,-4),R=((-.17,.17,.76),(.5,.4,-.5),(-1,.5,.2)));SH=q(chest=(-6,0,0),head=(-10,4,-3),R=((-.36,-.40,1.10),(.3,-.4,.85),(-1,.3,-.6)));O1=at(q(chest=(4,2,0),head=(4,9,2)));PO=q(x=-.02,hip=(-6,0,0),chest=(12,-8,4),head=(16,-10,6),L=((.27,-.05,.72),dn),R=((-.25,-.16,.70),(.6,-.3,-.7),(-1,.7,.1)))
    PO=q(x=-.02,chest=(10,-8,3),head=(12,-8,5),L=((.25,.02,.76),(-.5,-.4,-.6),(1,.6,0)),R=((-.25,.02,.76),(.5,-.4,-.6),(-1,.6,0)));O2=at(q(chest=(0,0,0),head=(-4,6,2)));DN=at(q(chest=(6,-4,2),head=(10,-2,5)),(-.10,-.22,-.16),(.45,-.4,.75))
    KY=[(0,A),(.18,BK,dict(d=.16)),(.62,SH,dict(d=.15)),(1.05,O1,dict(d=.15,over=.05)),(1.42,PO,dict(d=.18,over=.18)),(2.45,O2,dict(d=.16,over=.03)),(2.80,DN,dict(d=.16,over=.12))]
    for _,P_,*_ in KY:P_.setdefault('handN.R',(rot(P_['chestR'][0])@V((-1,0,0))).normalized())
    def f(i,t):
        s=i/30;P=poses(KY,s);on=1.24<=s<2.66;go(P,('relax','fist' if .3<s<1.36 or s>2.60 else 'relax'),'calm' if s<.62 else 'smirk' if s<2.66 else 'wink',jl(s,(1.24,.35),(1.44,.7),(2.70,.4)));M=h.B['head'];sh_.at(M,None if on else grip('.R',.105),1 if on or s>.5 else ez((s-.44)/.14));camat((0,-7,1.24),(0,0,1.22),2.75,0)
    return 108,f
PLATE=os.environ.get('PLATE')
N_,F_=ACT_[SHOT_]();os.makedirs(OUT_,exist_ok=True);SHN=shinemat();ids={id(q[0][0]) for q in hair};HN={q[0][0].name for q in hair}
for p in h.parts:p[0].pass_index=2 if id(p[0]) in ids else 1
k_=max((p for p in h.parts if id(p[0]) not in ids and p[0].data.materials and p[0].data.materials[0]==getattr(h,'FM',0)),key=lambda p:len(p[0].data.vertices));k_[0].pass_index=3
for o in C.objects:
    if o.type=='MESH' and not o.pass_index:o.pass_index=1
VL=bpy.context.view_layer;IS=S.render.image_settings;SHW=flat('shw','FFFFFF');SHW.use_backface_culling=False
if os.environ.get('CAMS'):
    import json;F_(0,0);json.dump(dict(loc=list(cam.location),rot=list(cam.rotation_euler),lens=cam.data.lens),open(f'{OUT_}/{SHOT_}.json','w'));sys.exit()
import cv2,numpy as np
_MC={}
def shadow(path):   # every part pressed flat on the floor along the sunlight (a sheared matrix cannot be given to an object, so the corners are moved here)
    im=np.zeros((H,W),np.uint8);cm=cam.matrix_world.inverted();CM=np.array(cm);f=cam.data.lens/36*W;PJ=np.array(PROJ)
    for o in C.objects:
        if o.type!='MESH' or o.hide_render or o.name.startswith('sf') or o.name in HN or not o.data.polygons:continue
        me=o.data;n=len(me.vertices);co=np.empty(n*3,np.float32);me.vertices.foreach_get('co',co);co=np.c_[co.reshape(-1,3),np.ones(n,np.float32)]
        if o.name not in _MC:me.calc_loop_triangles();tr=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',tr);_MC[o.name]=tr.reshape(-1,3)
        p=co@np.array(o.matrix_world).T@PJ.T;p=p@CM.T;z=np.maximum(-p[:,2],.05);x=np.c_[W/2+f*p[:,0]/z,H/2-f*p[:,1]/z];x=np.clip(x,-4000,8000)
        for q in (x[_MC[o.name]]*16).astype(np.int32):cv2.fillConvexPoly(im,q,255,cv2.LINE_8,4)
    im=cv2.GaussianBlur(im,(0,0),1.2);cv2.imwrite(path,np.dstack([im*0+255]*3+[im]))
SO=os.environ.get('SHONLY')
for i in(range(N_) if FR=='all' else eval(FR)):
    if i>=N_:continue
    d=f'{OUT_}/{SHOT_}_{i:03d}'
    if os.path.exists(d+'_s.png'):continue
    F_(i,i/N_);bpy.context.view_layer.update();ov=[(k,round(v,2)) for k,v in h.reach.items() if v>1.01]
    if ov:print('REACH',SHOT_,i,ov)
    lo=min((o.matrix_world@V(c)).z for o in C.objects if o.type=='MESH' and not o.hide_render and not o.name.startswith('sf') for c in o.bound_box);lo<-.05 and print('FLOOR',SHOT_,i,round(lo,3))
    [setattr(o,'hide_render',True) for o in C.objects if o.type=='MESH' and o.material_slots and o.material_slots[0].material==SHADOW]
    if SO:shadow(d+'_s.png');continue
    IS.file_format='PNG';IS.color_mode='RGBA';IS.color_depth='8';S.view_settings.view_transform='Standard';S.cycles.samples=SPP;VL.material_override=None;S.render.filepath=d+'_c.png';bpy.ops.render.render(write_still=True)
    md=[m for o in C.objects for m in o.modifiers if m.name=='line' and m.show_render];[setattr(m,'show_render',False) for m in md];VL.material_override=SHN;S.view_settings.view_transform='Raw';S.cycles.samples=2;S.render.filepath=d+'_n.png';bpy.ops.render.render(write_still=True)
    shadow(d+'_s.png')
    [setattr(m,'show_render',True) for m in md]
print('DONE',SHOT_)
