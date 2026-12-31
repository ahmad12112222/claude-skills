"""DAD NINJA, clip six: behind the fridge.   sixth.py - [shot.frame,..] | smoke | run"""
n6=lambda a,b:('nar5',a,b);o6=lambda a,b:('oma5',a,b);i6=lambda a,b:('ink5',a,b);d6_=lambda a,b:('dad5',a,b)
CUE_T=dict(behind=n6(28.65,30.26),opened=n6(31.73,34.76),shelves=n6(36.15,38.14),toys=n6(39.41,39.99),trophies=n6(40.95,41.57),umb=n6(42.44,43.17),leg=n6(44.09,45.05),stole=i6(7.84,9.16),nope=d6_(2.30,4.84),loses=n6(46.48,47.85),doorstep=n6(48.68,51.02),knows=n6(52.07,53.70),wedont=d6_(6.23,8.64),canleg=o6(22.36,23.10),ami=i6(9.71,11.0),caught=d6_(10.01,11.52),sodid=i6(11.54,12.50),sunday=d6_(13.87,15.92),findme=d6_(16.72,18.51),ifidont=i6(13.30,14.46),blink=n6(54.92,55.45),gone=n6(56.44,57.09),tie=n6(58.30,60.59))
PLT=dict(K='ra/K',O='ra/O',R='ra/R',U='ra/U',B='r6/B',A='r7/A',P='r9/O');ALT=dict(K='kp/K');GAM=dict(K=1.30,O=1.30,R=.96,U=.96,B=1.06)
fx,Yk=1.35,3.0
CAMS_=dict(K=((.15,-3.0,1.42),(.15,3.0,1.22),27),O=((fx-.25,-.55,1.42),(fx-.06,Yk+1.5,1.22),29),R=((fx,Yk+.42,1.35),(fx,Yk+4.6,1.52),20),U=((fx,Yk+.60,.62),(fx+.05,Yk+4.0,3.25),18),B=((-.4,-7.6,1.35),(-.4,3.0,2.32),25),A=((1.0,-5.4,1.30),(1.0,1.2,1.02),28),P=((40.,-6.2,1.55),(40.,2.0,1.62),30))
exec(open('stage.py').read())
from lamp import shade as _shade,head_px as _hpx,LAMP as _LAMP
ink=Pup(**dict(INKH,age='kid',topc='2F9AA8',cord='F6C445',legc='2A2A5E'));oma=Pup(**OMARI);lulu=Pup(**LULU);k4=Pup(**dict(INKU,age='small',topc='E8783A',logo='F6E84A'));k7=Pup(**dict(INKH,age='small',topc='3FA06A',cord='FFFFFF',legc='3E4A9A'));dv=Pup(**dict(DAD))
def e1(c,t):   # what is he doing
    X,Y,s=at('K',.55,1.9);u=min(1,t/.7);x=at('K',-.6+1.28*u,1.9)[0];H_=1.74*s;ox,oy,os=at('K',-.95,1.15);ix,iy,is_=at('K',-1.55+.1,1.0);dad.draw(c,x,Y,H_,**(gait(1.28*u/1.74+.1,1) if u<1 else dict(turn=.6,lid=.7,mouth='flat',rh=(.27,.62),rk='fist',re=-1,rtop=1,lean=K([(.7,0),(.85,-5)],t),look=(.7,.1))));oma.draw(c,ox+190,oy,1.34*os,turn=.4,lid=1.,mouth='dot',brow=.7,look=(.8,.2));ink.draw(c,ix+100,iy+20,1.36*is_,turn=.4,lid=1.,mouth='flat',brow=.6,look=(.8,.2))
def e2(c,t):   # light on their faces
    [c.drawPath((lambda p:(p.moveTo(*at('O',1.12,3.0,1.7)[:2]),p.lineTo(-200,1200-300*q),p.lineTo(-200,1450-300*q),p.close(),p)[-1])(skia.Path()),Pt('FFD890',.16+.05*math.sin(t*4+q),0,20)) for q in(0,1,2)]
    oma.draw(c,250,1650,1130,turn=.5,lid=1.,eye=1.12,mouth=(.7,1.2,.3),brow=1.2,look=(.8,.2),bob=.004*math.sin(t*6),shadow=0);ink.draw(c,720,1720,1120,turn=.5,lid=1.,eye=1.1,mouth=(.5,1.,.2),brow=1.1,look=(.8,.1),bob=.004*math.sin(t*5+1),shadow=0)
def carton(c,x,y,s):rr(c,x-.10*s,y-.16*s,.20*s,.26*s,.02*s,'FBF7FF',.014*s);rr(c,x-.10*s,y-.06*s,.20*s,.08*s,0,'3E86D8',0,0);p=skia.Path();p.moveTo(x-.10*s,y-.16*s);p.lineTo(x,y-.25*s);p.lineTo(x+.10*s,y-.16*s);p.close();c.drawPath(p,Pt('E8E4F4'));c.drawPath(p,Pt(LN,1,.014*s))
def frdoor(c,cm='K'):   # its door open, cold light coming out
    a=at(cm,fx-.44,2.35,1.80);b=at(cm,fx+.44,2.35,.12);r=skia.Rect.MakeLTRB(a[0],a[1],b[0],b[1]);c.drawRoundRect(r,16,16,Pt('EAF8FF'));c.drawRoundRect(r,16,16,Pt(LN,1,8));w,h=b[0]-a[0],b[1]-a[1]
    for j in range(1,5):c.drawLine(a[0]+8,a[1]+h*j/5,b[0]-8,a[1]+h*j/5,Pt('9CC4DC',1,6))
    r2=np.random.default_rng(4)
    for j in range(5):
        for i in range(4):
            x=a[0]+w*(.16+.23*i);y=a[1]+h*(j+1)/5-4;k=int(r2.integers(4));col=('E2463E','F6C445','5AB45E','F08A3A','8A5AC8')[int(r2.integers(5))];hh=h*.075*(1+.5*r2.random())
            if k<2:rr(c,x-w*.07,y-hh,w*.14,hh,5,col,4,0)
            else:c.drawCircle(x,y-w*.06,w*.06,Pt(col));c.drawCircle(x,y-w*.06,w*.06,Pt(LN,1,4))
    p=skia.Path();p.moveTo(b[0],a[1]);p.lineTo(b[0]+w*.62,a[1]+h*.05);p.lineTo(b[0]+w*.62,b[1]+h*.09);p.lineTo(b[0],b[1]);p.close();c.drawPath(p,Pt('F4ECD2'));c.drawPath(p,Pt(LN,1,8));c.drawRect(skia.Rect.MakeXYWH(a[0]-60,a[1]-40,w+120,h+80),Pt('DFF6FF',.22,0,50))
def e3(c,t):   # for ten years
    frdoor(c);d=1.0;k=min(2,int(t/d));u=t-k*d;P,hh,st=((k4,1.04,dict(rh=(.16,.66),rk='fist',re=-1,rtop=1)),(k7,1.20,dict(rh=(.18,.62),rk='fist',re=-1,rtop=1)),(ink,1.36,dict(rh=(.20,.60),rk='fist',re=-1,rtop=1)))[k];X,Y,s=at('K',.72,1.85);H_=hh*s;P.draw(c,X,Y-14*abs(math.sin(min(u,.25)/.25*math.pi)),H_,**{**dict(turn=.4,lid=(.9,.7,.45)[k],mouth=('smile','flat','flat')[k],look=(.7,.1)),**st});q=[*P.P(st['rh'])];carton(c,q[0]+18,q[1]-16,250);w_=('4','7','10')[k];word(c,w_,640,400,190,('F6C445','4AC0D8','F0668E')[k],u,-6,1.4)
def e4(c,t):   # up and up
    for P,x,y,h_,tn in((oma,820,1290,520,-.05),(ink,1110,1300,530,.05)):P.draw(c,x,y,h_,back=1,turn=tn,tilt=0,shadow=0,lk='relax',rk='relax',bob=.004*math.sin(t*5+x))
def pick(c,t,col):pass
def e5(c,t):pass
def e6(c,t):   # you name it
    oma.draw(c,1500,1520,1100,turn=.4,lid=1.,mouth='smile',look=(.8,-.7),brow=.7,shadow=0);ink.draw(c,800,1740,1400,turn=-.2,lid=1.,ang=6,mouth=cue('stole',.06,t,-.4,'dot'),look=(-.6,.1),brow=.9,lh=(-.26,.66),rh=(.24,.62),lk='open',rk='open',la=120,ra=62,le=1,re=-1,tilt=K([(0,0),(.1,-5)],t),shadow=0)
def teddy(c,x,y,s,col='C98A4C',t=0):
    E=lambda a,b,w,h,cl,l=.03:(c.drawOval(skia.Rect.MakeXYWH(x+(a-w)*s,y-(b+h)*s,2*w*s,2*h*s),Pt(cl)),c.drawOval(skia.Rect.MakeXYWH(x+(a-w)*s,y-(b+h)*s,2*w*s,2*h*s),Pt(LN,1,l*s)));dk=mix(col,'14066A',.2)
    [E(q*.22,.06,.13,.09,dk) for q in(-1,1)];[E(q*.32,.40,.10,.17,col) for q in(-1,1)];E(0,.32,.28,.30,col);E(0,.28,.16,.17,'F2DDB8',.018);[E(q*.22,.92,.11,.11,col) for q in(-1,1)];E(0,.72,.29,.26,col);E(0,.64,.13,.10,'F2DDB8',.018);[c.drawCircle(x+q*.11*s,y-.77*s,.032*s,Pt(LN)) for q in(-1,1)];c.drawOval(skia.Rect.MakeXYWH(x-.045*s,y-.70*s,.09*s,.06*s),Pt(LN))
def e7(c,t):dad.draw(c,960,1980,1720,turn=.2,lid=.6,mouth=cue('nope',.05,t,.1,'flat'),look=(K([(0,.4),(.95,-.6),(1.7,.4)],t,.12),0),brow=K([(0,.3),(.95,.6)],t),tilt=K([(0,0),(.1,-4),(.95,5)],t),lh=(-.18,.42),rh=K([(0,(.18,.42)),(.95,(.27,.62))],t,.2),rk='open' if t>.95 else 'relax',ra=62 if t>.95 else None,re=-1,shadow=0)
def e8(c,t):   # oh no, Gerald the bear
    X,Y,s=at('P',38.9+.9*t,-.7);H_=1.34*s;lulu.draw(c,X,Y,H_,**{**gait(.9*t/1.34+.1,1,age='kid'),'lid':'happy','mouth':'smile'});bx,by,_=at('P',38.95,-.8);u=min(1,max(0,(t-.18)/.35));teddy(c,bx+10,by-(1-u*u)*.55*s+20-14*abs(math.sin(max(0,t-.53)*16))*math.exp(-max(0,t-.53)*8),.40*s)
def e9(c,t):   # and by the morning
    X,Y,s=at('B',-2.35,2.35,.05);on=t>.95
    if t<1.75:u=min(1,t/.42) if t<.95 else 1-min(1,(t-.95)/.5);x=X+430-330*u;y=Y+60-150*math.sin(u*math.pi)*.8;nin.draw(c,x,y,1.74*s,turn=-.4,lid=.7,lh=(-.20,.50) if not on else (-.16,.36),lk='flat',le=1,rh=(.14,.40),lft=(-.10,.04) if u<1 else (-.05,0),rft=(.10,.02) if u<1 else (.05,0),walk=1);h=[*nin.P((-.20,.46))]
    if not on and t<.55:teddy(c,h[0]-20,h[1]+40,.40*s)
    else:teddy(c,X-8,Y+34,.40*s)
    if t>1.5:word(c,'!',X-60,Y-1.0*s,1,'F6C445',-1);[star(c,X+math.cos(a+t)*90,Y-40+math.sin(a+t)*60,6+16*abs(math.sin(t*6+a*3))) for a in np.arange(5)*1.26]
def e10(c,t):   # nobody.  ever.
    X,Y,s=at('A',-2.55,1.5);H_=1.74*s*.98;dv.draw(c,X,Y,H_,mouth='flat',lid=.02 if not .95<t<1.35 else 1.,look=(.8,0),**{**_LAMP});hx,hy=_hpx(dv);_shade(c,hx,hy-H_*(.045 if not .95<t<1.35 else .28),H_*1.12,0);X,Y,s=at('A',-1.10,.3);lulu.draw(c,X,Y,1.34*s,turn=K([(0,.5),(.45,-.5),(.85,.5)],t,.12),lid=1.,mouth='smile',brow=.6,look=(K([(0,.7),(.45,-.7),(.85,.7)],t,.12),0),lh=(-.05,.44),rh=(.05,.44),lk='fist',rk='fist');q=[*lulu.P((0,.36))];teddy(c,q[0],q[1]+20,.36*s);[lulu.hand((k*.07,.40),(-k,.2),'fist',-k) for k in(-1,1)]
def e11(c,t):b=1.35;dad.draw(c,960,1980,1720,turn=-.15,lid=K([(0,.75),(b,.65)],t),mouth=cue('wedont',.06,t,.3,'smile'),look=(-.4,.2),brow=.5,tilt=K([(0,0),(.1,-4),(b,5)],t),lh=(-.05,.56),rh=(.08,.56),lk='flat',rk='flat',shadow=0)
def leg_(c,x,y,s,r):   # one wooden leg
    c.save();c.translate(x,y);c.rotate(r);p=skia.Path();p.moveTo(-.10*s,-.95*s);p.lineTo(.12*s,-.95*s);p.lineTo(.07*s,-.16*s);p.quadTo(.09*s,-.08*s,.30*s,-.05*s);p.quadTo(.36*s,0,.30*s,.04*s);p.lineTo(-.08*s,.04*s);p.close();q=Pt('B8743A');q.setPathEffect(skia.CornerPathEffect.Make(.05*s));c.drawPath(p,q);c.save();c.clipPath(p,doAntiAlias=True);[c.drawLine((-.04+.05*j)*s,-.95*s,(-.03+.03*j)*s,0,Pt('8A5226',.6,.012*s)) for j in range(3)];c.restore();q=Pt(LN,1,.028*s);q.setPathEffect(skia.CornerPathEffect.Make(.05*s));c.drawPath(p,q);rr(c,-.13*s,-.98*s,.28*s,.07*s,.02*s,'F2C14E',.02*s,0);c.restore()
def e12(c,t):leg_(c,1230,1010+8*math.sin(t*9),760,10+3*math.sin(t*7));oma.draw(c,840,1740,1400,turn=.2,lid=1.,mouth=cue('canleg',.10,t,.6,'smile'),look=(-.2,-.6),brow=1.,tilt=K([(0,0),(.1,6)],t),rh=(.22,.52),rk='fist',re=-1,rtop=1,shadow=0)
def e13(c,t):ink.draw(c,960,1740,1400,turn=-.2,lid=1.,mouth=cue('ami',.06,t,.5,'smile'),look=(-.4,-.4),brow=.9,lh=(-.05,.60),rh=(.05,.60),lk='fist',rk='fist',bob=.012*abs(math.sin(t*9)),shadow=0)
def e14(c,t):dad.draw(c,960,1980,1720,turn=.2,lid=.55,ang=6,mouth=cue('caught',.06,t,-.1,'flat'),look=(.4,.2),brow=.4,tilt=K([(0,0),(.1,-5)],t),lh=(-.05,.56),rh=(.08,.56),lk='fist',rk='fist',shadow=0)
def e15(c,t):ink.draw(c,960,1740,1400,turn=-.3,lid=.9,ang=16,mouth=cue('sodid',.06,t,-.3,'flat'),look=(-.6,-.3),brow=0,lh=(-.30,.66),lk='point',la=172,le=1,ltop=1,tilt=K([(0,0),(.1,5)],t),shadow=0)
def e16(c,t):dad.draw(c,960,1980,1720,turn=0,lid=.8,mouth='flat',look=(K([(0,0),(.22,.9),(.55,-.9)],t,.08),0),brow=.7,lh=(-.05,.56),rh=(.08,.56),lk='fist',rk='fist',sweat=((-.72,.5),) if t>.3 else (),shadow=0)
def clock(c,x,y,r,h,m):
    c.drawCircle(x,y,r*1.12,Pt(LN));c.drawCircle(x,y,r*1.05,Pt('F2C14E'));c.drawCircle(x,y,r*.92,Pt('FFFDF6'));c.drawCircle(x,y,r*.92,Pt(LN,1,r*.04))
    for i in range(12):a=i*math.pi/6;c.drawLine(x+r*.76*math.sin(a),y-r*.76*math.cos(a),x+r*.86*math.sin(a),y-r*.86*math.cos(a),Pt(LN,1,r*(.07 if i%3==0 else .035)))
    for a,l,w in((h*math.pi/6,.46,.09),(m*math.pi/30,.70,.06)):c.drawLine(x,y,x+r*l*math.sin(a),y-r*l*math.cos(a),Pt(LN,1,r*w))
    c.drawCircle(x,y,r*.08,Pt('E2263C'))
def e17(c,t):dad.draw(c,960,1990,1740,turn=-.1,lid=.6,ang=10,mouth=cue('sunday',.06,t,-.1,'flat'),look=(-.3,0),brow=0,tilt=K([(0,0),(.1,3)],t),shadow=0)
def e18(c,t):   # before the bell rings
    u=min(1,t/1.5);m=(1-(1-u)**2);dad.draw(c,620,1980,1640,turn=.2,lid=.65,ang=10,mouth=cue('findme',.06,t,-.1,'flat'),look=(.4,0),brow=.1,tilt=-3,shadow=0);h=2+4*m;clock(c,1430,500,300,h,(h%1)*60 if m<1 else 0);m>=.999 and [c.drawLine(1430+math.cos(a)*370,500-math.sin(a)*370,1430+math.cos(a)*(430+20*math.sin(t*40)),500-math.sin(a)*(430+20*math.sin(t*40)),Pt('F6C445',1,16)) for a in np.linspace(.4,2.74,6)]
def e19(c,t):ink.draw(c,960,1740,1400,turn=-.2,lid=1.,mouth=cue('ifidont',.06,t,-.4,'flat'),look=(-.5,-.4),brow=1.,tilt=K([(0,0),(.1,-5)],t),shadow=0)
def e20(c,t):   # blink
    ink.draw(c,960,2350,2350,turn=0,lid=.9,mouth='flat',shadow=0);u=K([(0,0),(.16,1.),(.40,0)],t,.10);h=560*max(0,min(1,u));c.drawRect(skia.Rect.MakeXYWH(-100,-100,2200,100+h),Pt('0C0626'));c.drawRect(skia.Rect.MakeXYWH(-100,1080-h,2200,h+200),Pt('0C0626'))
def smoke(c,x,y,s,t):
    r=np.random.default_rng(3)
    Q=[]
    for i in range(16):a=r.uniform(0,6.28);v=r.uniform(.2,1.);R=(.16+.30*min(1,t*2.2))*s*r.uniform(.6,1.1)*max(.15,1-t*.75);Q.append((x+math.cos(a)*v*s*.75*(1-math.exp(-t*7)),y-math.sin(a)*v*s*.85*(1-math.exp(-t*7))-110*t,R))
    [c.drawCircle(X,Y,R+.014*s,Pt(LN)) for X,Y,R in Q];[c.drawCircle(X,Y,R,Pt('CFC4E8')) for X,Y,R in Q];[c.drawCircle(X-R*.12,Y-R*.14,R*.84,Pt('FBF8FF')) for X,Y,R in Q]
def tie_(c,x,y,s,r):
    c.save();c.translate(x,y);c.rotate(r);p=skia.Path();p.moveTo(-.07*s,-.5*s);p.lineTo(.07*s,-.5*s);p.lineTo(.05*s,-.38*s);p.lineTo(.13*s,.32*s);p.lineTo(0,.5*s);p.lineTo(-.13*s,.32*s);p.lineTo(-.05*s,-.38*s);p.close();c.drawPath(p,Pt('E2263C'));c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(p,Pt('8A0E2A',.6,.10*s,.04*s));c.drawLine(-.05*s,-.30*s,-.08*s,.22*s,Pt('FFFFFF',.5,.02*s));c.restore();q=Pt(LN,1,.035*s);q.setPathEffect(skia.CornerPathEffect.Make(.02*s));c.drawPath(p,q);c.drawLine(-.055*s,-.38*s,.055*s,-.38*s,Pt(LN,1,.028*s));c.restore()
def e21(c,t):
    smoke(c,980,560,520,t);u=t;tie_(c,980+70*math.sin(t*5),380+300*t,190,24*math.sin(t*5+1))
    for P,x,tn in((oma,300,.5),(ink,1660,-.5)):P.draw(c,x,1560,1080,turn=tn,lid=1.,eye=1.1,mouth='dot',brow=1.2,look=(tn*1.4,0),shadow=0)
def e22(c,t):   # on the rug
    c.drawRect(skia.Rect.MakeWH(1920,1080),Pt('C8402E'));[c.drawOval(skia.Rect.MakeXYWH(960-w,620-h,2*w,2*h),Pt(col,1,sw)) for w,h,col,sw in((1180,760,'F6D04A',90),(760,480,'F6D04A',46))];r=np.random.default_rng(6);[c.drawLine(x_,y_,x_+r.uniform(-9,9),y_+16,Pt('A83224' if i%2 else 'E8604C',.55,6)) for i in range(420) for x_,y_ in((r.uniform(0,1920),r.uniform(0,1080)),)]
    y=K([(0,-300),(.30,520)],t,.34);land=t>.34;c.drawOval(skia.Rect.MakeXYWH(700,650,520,90),Pt('4A0E1A',.45 if land else .2,0,22));tie_(c,960+(40*math.sin(t*9)*max(0,1-t/.4)),min(560,y),620,68 if land else 68*t/.34)
    if t>1.0:u=K([(1.0,0),(1.01,1)],t,.25);[P.draw(c,x,y0+260*(1-u),760,turn=tn,lid=1.,mouth='dot',brow=.9,look=(tn*.8,-.9),shadow=0) for P,x,y0,tn in((oma,360,1480,.4),(ink,1560,1490,-.4))]
def e23(c,t):leg_(c,1240,1010,760,10);oma.draw(c,840,1740,1400,turn=K([(0,-.2),(.35,.1)],t),lid=bl(t,(.55,),.9),mouth='flat' if t<.7 else 'smile',look=(K([(0,-.7),(.35,.3)],t,.1),0),brow=.6,rh=(.22,.52),rk='fist',re=-1,rtop=1,shadow=0)
SHAKE.update(e21=lambda t:(10*math.exp(-t*7)*math.sin(t*70),0))
rz=lambda x,y,z0,z1:((z0,x,y),(z1,x,y),0,0)
SH=[(e1,1.10,'K',(1.15,1000,560),(1.24,1060,560),0,0),(e2,R25(q_['behind']+.30),'O',(1.,960,540),(1.14,1000,520),0,0),(e3,R25(q_['opened']+.14),'K',(1.40,1090,590),(1.44,1090,590),0,0),(e4,R25(q_['shelves']+.20),'U',(1.45,960,700),(1.0,960,540),0,0),
(e5,.72,'R',*rz(300,460,2.6,2.75)),(e5,.76,'R',*rz(1440,640,2.8,2.95)),(e5,.86,'R',*rz(470,880,2.4,2.55)),(e5,1.20,'R',*rz(1440,880,2.2,2.6)),
(e6,R25(q_['stole']+.18),*Z('R',1.4,1.46,900,480,7)),(e7,R25(q_['nope']+.22),*Z('R',1.5,1.56,1100,480,8)),(e8,R25(q_['loses']+.16),'P',(1.15,900,600),(1.22,940,610),0,0),(e9,R25(q_['doorstep']+.12),'B',(2.10,700,690),(2.30,690,700),0,0),(e10,R25(q_['knows']+.14),'A',(1.45,560,610),(1.52,560,610),0,0),(e11,R25(q_['wedont']+.24),*Z('R',1.5,1.62,1000,480,8)),(e12,R25(q_['canleg']+.36),*Z('R',1.5,1.56,1300,560,8)),(e13,R25(q_['ami']+.20),*Z('R',1.5,1.56,800,480,8)),(e14,R25(q_['caught']+.18),*Z('R',1.6,1.66,1100,480,8)),(e15,R25(q_['sodid']+.18),*Z('R',1.6,1.66,800,480,8)),(e16,.92,*Z('R',1.6,1.62,1100,480,8)),(e17,R25(q_['sunday']+.16),*Z('R',1.6,1.80,1000,480,8)),(e18,R25(q_['findme']+.40),*Z('R',1.5,1.56,1000,480,8)),(e19,R25(q_['ifidont']+.20),*Z('R',1.6,1.70,800,480,8)),(e20,R25(q_['blink']+.14),*Z('R',1.6,1.62,900,480,8)),(e21,R25(q_['gone']+.34),'R',(1.12,960,560),(1.18,960,560),0,0),(e22,R25(q_['tie']+.24),'R',(1.,960,540),(1.06,960,540),0,0),(e23,1.0,*Z('R',1.5,1.52,1300,560,8))]
if __name__=='__main__':stage_main('c6')
