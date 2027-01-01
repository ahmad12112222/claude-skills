"""DAD NINJA, clip eight: nobody breathe.   eighth.py - [shot.frame,..] | smoke | run"""
n8=lambda a,b:('nar8',a,b);o8=lambda a,b:('oma7',a,b);i8=lambda a,b:('ink7',a,b)
CUE_T=dict(square=n8(.14,3.70),mtn=n8(5.17,7.16),snow=n8(8.37,10.87),noise=n8(12.35,13.50),down=n8(13.89,15.19),sledge=n8(16.40,19.60),pip=n8(20.28,20.84),some=n8(21.96,23.51),crunch=n8(24.48,26.57),friend=o8(5.35,6.44),thirty=n8(27.57,29.33),foot=n8(30.26,31.24),slowly=n8(31.89,32.45),wrap=i8(5.15,6.56),duke=n8(33.59,35.0),breathe=n8(35.71,37.67),getto=n8(38.58,39.60),snore=n8(40.29,40.99),rope=n8(42.04,42.98),look=n8(43.66,45.04),clock=n8(45.94,46.67),bell=n8(47.40,49.25),six=n8(50.18,51.50),one=n8(52.20,53.25),what=o8(7.35,8.59),ohno=i8(7.75,8.39))
exec(open('snowkit.py').read())
LFT=(('HOLT',-7.6,.9),('FOX',-6.5,.9),('NED',-5.5,1.1),('GRAN',-4.6,.9),('STAN',-8.7,.6),('TESS',-7.1,-.2),('FINN',-6.0,-.3),('LULU',-5.0,-.2),('MUM',-8.1,-.5),('KIT',-4.2,-.4));RGT=(('LEN',4.9,2.6),('BEE',5.9,2.8),('LADY',8.5,1.2),('POST',7.4,1.0),('WREN',6.5,-.1),('ZED',7.6,-.3),('ROSA',8.7,-.2),('AYA',5.7,-1.9),('JUN',6.8,-2.0),('SUKI',7.9,-1.9))
def crowd(c,cm,t,L=LFT+RGT,hush=1,skip=(),look=None,**k):   # everybody, furthest first, all trying not to
    for n,(w_,x,y) in enumerate(sorted(L,key=lambda q:-q[2])):
        if w_ in skip:continue
        X,Y,s=at(cm,x,y);sd=1 if x<0 else -1;q=n*1.7;kw=dict(turn=.45*sd,lid=bl(t,(.4+.13*n%1.7,),1.),mouth='flat',brow=.9,look=(.7*sd,.2) if look is None else look,bob=.003*math.sin(t*5+q));kw.update(SHH(n%2) if hush and n%3==0 else dict(lh=(-.05,.62),rh=(.05,.62),lk='fist',rk='fist') if n%3==1 else {});kw.update(k);who(c,w_,X,Y,s,t,**kw)
def sled(c,cm,t,x=0.,y=-.6,sleep=1):X,Y,s=at(cm,x,y);return sledge(c,X,Y,1.25*s,t,sleep)
def spy(c,cm,x,y=.75):X,Y,s=at(cm,x,y);return snowman(c,X,Y,s)
def dukeice(c,cm,t):X,Y,s=at(cm,4.25,-.55,.08);duke.sleep(c,X,Y,.80*s,flip=1,t=t,hat=1);return X,Y,s
def boysin(c,t):   # here they come, round the corner, and now they see it
    for P,x,h,col,y in((ink,-5.1,1.36,'F6C445',-2.7),(oma,-5.9,1.34,'E2463E',-2.4)):
        v=min(1,t/.9);X,Y,s=at('W',x-1.7*(1-v),y);w=gait(1.7*v/h+(.2 if P is oma else 0),1,age='kid') if v<1 else dict(turn=.45);w.update(lid=1.,mouth='dot',brow=.9,look=(.8,0));P.draw(c,X,Y,h*s,**w);scarf(c,P,col,t)
def q1(c,t):hands(c,'W',5.75,46);bell_(c,'W');spy(c,'W',-1.0);dukeice(c,'W',t);crowd(c,'W',t);sled(c,'W',t);boysin(c,t);flakes(c,t,34)
def q2(c,t):flakes(c,t,30)
def q3(c,t):   # it has started to dribble
    r=np.random.default_rng(4)
    for i in range(16):
        x=r.uniform(650,1300);t0=r.uniform(0,2.);d=(t-t0)
        if d>0:y=285+r.uniform(-20,50)+340*d*d;R_=r.uniform(4,9);c.drawCircle(x+40*d,y,R_,Pt('FFFFFF'));c.drawCircle(x+40*d,y,R_,Pt('8A9AD0',.8,2))
def q4(c,t):   # not now, Kit
    T=2.02;P,h,sc=TOWN['KIT'];z=min(1,t/T);sh=.5*math.sin(t*50)*z*z;ins=t>T;fx_=K([(0,760),(T-.10,0)],t,.10);Pf,_,sf=TOWN['FOX'];Pf.draw(c,420+(40 if ins else 0),1800,1420,turn=.5,lid=1. if not ins else .8,brow=1.1,mouth='dot',look=(.8,.1),shadow=0);scarf(c,Pf,sf,t)
    P.draw(c,1180+6*sh,1700,1320,turn=-.10,lid=K([(0,.9),(.7,.5),(1.5,.12)],t,.3) if not ins else 1.,brow=1.2,mouth=((.35+.35*z),.5+.7*z,.0) if not ins else 'flat',look=(0,-.9) if not ins else (-.5,.2),tilt=-2-12*z if not ins else 0,red=.10+.30*z if not ins else .1,shadow=0);scarf(c,P,sc,t)
    if t>T-.10:nx,ny=[*P.P(P.h(-.05,-.22))];x=nx-20-fx_;p=skia.Path();p.moveTo(x-900,ny+260);p.quadTo(x-420,ny+120,x-120,ny+24);c.drawPath(p,Pt(LN,1,190));c.drawPath(p,Pt('4E9E8E',1,166));Pf.c=c;Pf.k=1900;Pf.sd=0;Pf.org=V(x-90,ny+20);Pf.lw=12;Pf.hand((0,0),(1,.12),'point',1)
def q5(c,t):hands(c,'G',5.78,47);bell_(c,'G');dukeice(c,'G',t);crowd(c,'G',t,L=(('LEN',4.9,4.6),('BEE',5.9,4.8),('HOLT',-5.6,4.4),('FOX',-4.5,4.6),('NED',-3.6,4.8),('GRAN',-6.4,3.9)));spy(c,'G',-1.0,.5);sled(c,'G',t,0,-.6);flakes(c,t,30)
def q6(c,t):   # not me.  not me.  not me
    b=.85;[who(c,w_,x-(0 if t<b else 0),1640+k_,1180,t,turn=tn,lid=1.,brow=.9,mouth='flat',look=lk,lh=(-.05,.56),rh=(.05,.56),lk='fist',rk='fist',shadow=0) for w_,x,k_,tn,lk in (('HOLT',380,40 if t<b else 160,.3,(K([(0,.9),(.4,-.9)],t,.1),.1)),('LEN',1540,40 if t<b else 160,-.3,(K([(0,-.9),(.4,.9)],t,.1),.1)),('NED',960,0,0,(K([(0,-.8),(.3,.8),(b,0)],t,.1),.0 if t<b else -.2)))]
def q7(c,t):   # one step
    T=.95;st=t>T;P,h,sc=TOWN['NED'];X,Y,s=at('G',-1.2,-.5);P.draw(c,X,Y,1.78*s,**(dict(side=1,turn=.5,lft=(-.05,0),rft=(.17,K([(0,.02),(.3,.10),(T-.06,.10),(T,0)],t,.1)),rfr=10 if not st else 0,walk=1,lid=.8,mouth='flat',brow=.5,lh=(-.16,.5),rh=(.18,.5),lk='fist',rk='fist') if t<T+.06 else dict(turn=.2,lid=1.,eye=1.15,brow=1.2,mouth='wob',look=(.3,-.9),lh=(-.13,.62),rh=(.13,.62),lk='flat',rk='flat',sweat=((-.7,.5),(.75,.3)))));word(c,'CRUNCH',X+330,Y-150,120,'E2263C',t-T,-8,1.2);crowd(c,'G',t,L=(('HOLT',-5.6,3.0),('FOX',-4.5,3.2),('LEN',4.9,3.4),('BEE',5.9,3.6)),look=(0,-.9) if st else None,brow=1.2);flakes(c,t,30)
def q8(c,t):oma.draw(c,960,1740,1400,turn=.2,lid=.7,ang=8,mouth=cue('friend',.08,t,.1,'flat'),look=(.5,0),brow=.2,tilt=K([(0,0),(.1,4)],t),lh=(-.28,.70),lk='open' if t>.7 else 'relax',la=150,le=1,shadow=0);scarf(c,oma,'E2463E',t)
def q8b(c,t):   # oh good
    [who(c,w_,x,1380,760,t,turn=.45 if x<960 else -.45,lid=1.,brow=.9,mouth='flat',look=(.9 if x<960 else -.9,.2),shadow=0) for w_,x in(('GRAN',180),('STAN',480),('TESS',1470),('POST',1750))];ink.draw(c,960,1760,1320,turn=0,lid=.7,mouth='dot' if t>.35 else 'flat',look=(K([(0,-.8),(.35,.8),(.7,0)],t,.09),0),brow=.9,shadow=0);scarf(c,ink,'F6C445',t)
def q9(c,t):   # from there to there
    hands(c,'W',5.83,50);bell_(c,'W');dukeice(c,'W',t);crowd(c,'W',t,skip=('KIT',));spy(c,'W',3.5);sled(c,'W',t,2.4,-.9);X,Y,s=at('W',-3.4,-.9);ink.draw(c,X,Y,1.36*s,turn=.5,lid=.8,mouth='flat',look=(.8,0));scarf(c,ink,'F6C445',t);X2,_,_=at('W',1.75,-.9);u=min(1,max(0,(t-.35)/.6))
    if u>0:y=Y+26;x1=X+(X2-X)*u;c.drawLine(X,y,x1,y,Pt(LN,1,15));c.drawLine(X,y,x1,y,Pt('F6C445',1,8));[c.drawLine(q,y-16,q,y+16,Pt(LN,1,11)) for q in(X,x1)]
    if u>=1:f=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),50);c.drawString('30 m',(X+X2)/2-56,Y+84,f,Pt(LN,1,14));c.drawString('30 m',(X+X2)/2-56,Y+84,f,Pt('FFFFFF'))
def q10(c,t):   # outside edge, then the rest, and not a sound
    c.drawRect(skia.Rect.MakeXYWH(-100,760,2200,500),Pt('E4ECFA'));p=skia.Path();p.moveTo(-100,800);[p.quadTo(-100+240*j+120,740+18*math.sin(j*2.1),-100+240*(j+1),790+10*math.sin(j*1.3)) for j in range(10)];p.lineTo(2100,1200);p.lineTo(-100,1200);p.close();c.drawPath(p,Pt('EEF3FD'));c.drawPath(p,Pt('B8C8EA',1,6));r=np.random.default_rng(3);[c.drawCircle(r.uniform(0,1920),r.uniform(820,1080),r.uniform(2,5),Pt('FFFFFF')) for _ in range(90)]
    u=min(1,t/1.9);u=u*u*(3-2*u);y=-330+330*min(1,u*1.05)+34*max(0,(t-1.9)/.7)*(t>1.9)*(1 if t<2.6 else 0);y=min(y,30);rt=-13*(1-min(1,max(0,(t-1.35)/.7)));c.save();c.translate(40,y+60);c.rotate(rt,1000,740);p=skia.Path();p.moveTo(960,-900);p.lineTo(960,470);c.drawPath(p,Pt(LN,1,300));c.drawPath(p,Pt('2A2A5E',1,276));f=skia.Path();f.moveTo(820,470);f.lineTo(1100,470);f.quadTo(1120,560,1290,610);f.quadTo(1400,650,1390,745);f.lineTo(820,745);f.close();q=Pt('E2263C');q.setPathEffect(skia.CornerPathEffect.Make(40));c.drawPath(f,q);q=Pt(LN,1,12);q.setPathEffect(skia.CornerPathEffect.Make(40));c.drawPath(f,q);rr(c,806,704,596,48,20,'FBF7FF',10,0);[c.drawLine(1090+46*j,540+16*j,1140+46*j,500+22*j,Pt('FFFFFF',1,13)) for j in range(3)];c.restore()
    if t>1.3:c.drawOval(skia.Rect.MakeXYWH(820,790,680,46),Pt('9AB0E0',.55*min(1,(t-1.3)/.6),0,10))
def q11(c,t):ink.draw(c,960,1740,1400,turn=.2,lid=K([(0,.02),(.5,.6)],t),mouth=cue('wrap',.10,t,.1,'flat'),look=(.4,.5),brow=.1,tilt=0,shadow=0);scarf(c,ink,'F6C445',t);flakes(c,t,30)
def tip(c,x,y,H_,d,t,**k):w=gait(d,1,age='kid');w.update(lid=.6,mouth='flat',lh=(-.10,.56),rh=(.16,.56),lk='flat',rk='flat',lean=6);w.update(k);ink.draw(c,x,y,H_,**w)
def q12(c,t):   # step.  step.  step.
    X0,Y,s=at('G',-2.6,-.5);x=X0+t*.95*s;dukeice(c,'G',t);crowd(c,'G',t,L=(('LEN',4.9,4.6),('BEE',5.9,4.8),('HOLT',-5.6,4.4),('FOX',-4.5,4.6),('NED',-3.6,4.8),('GRAN',-6.4,3.9)),lh=(-.05,.70),rh=(.05,.70),lk='fist',rk='fist',ltop=1,rtop=1);spy(c,'G',3.15,.5);sled(c,'G',t,2.2,-.6);tip(c,x,Y,1.36*s,t*.95/1.36,t);flakes(c,t,30)
def q13(c,t):duke.sleep(c,930,960,620,flip=1,t=t,br=.5-.5*math.cos(t*3.6),hat=1);zed(c,520,430,t);flakes(c,t,20)
def q14(c,t):   # in.  out.
    b=.5-.5*math.cos(t*3.2);mv=max(0,-math.sin(t*3.2));g=(t*3.2)%(2*math.pi);adv=int((t*3.2)//(2*math.pi))+max(0,(g-math.pi)/math.pi);X=430+adv*360
    still=g<math.pi;ink.draw(c,X,860,760,**({**gait(.18+adv*.43,1,age='kid'),'lid':1. if still else .7,'mouth':(.3,.3,0.) if still else 'flat','lh':(-.16,.54),'rh':(.20,.54),'lk':'flat','rk':'flat','bob':.018*b,'look':(.8,.5)}));duke.sleep(c,1330,1030,520,flip=1,t=t,br=b,hat=1);[c.drawCircle(1010-30-130*((t*1.5+i/3)%1),905,7+14*((t*1.5+i/3)%1),Pt('FFFFFF',.7*(1-((t*1.5+i/3)%1)),0,4)) for i in range(3) if not still]
def q15(c,t):   # made it
    X0,Y,s=at('G',.15,-.5);u=min(1,t/.6);spy(c,'G',3.0,.5);sled(c,'G',t,2.2,-.6);tip(c,X0+u*.75*s,Y,1.36*s,u*.55+.1,t) if u<1 else (ink.draw(c,X0+.75*s,Y,1.36*s,turn=.5,lid=.8,mouth='smile',look=(.8,.5),brow=.4),scarf(c,ink,'F6C445',t));flakes(c,t,30)
def q16(c,t):h=sledge(c,1180,900,1500,t);b=.5-.5*math.cos(t*5);x,y=862,486;c.drawCircle(x,y,30+60*b,Pt('BFE8FA',.75));c.drawCircle(x,y,30+60*b,Pt('2E86B8',1,7));c.drawCircle(x-14-20*b,y-14-20*b,8+6*b,Pt('FFFFFF'));zed(c,760,250,t)
def q17(c,t):   # the rope
    X,Y=1250,930;sledge(c,X,Y,900,t);h_=K([(0,(.20,.30)),(.25,(.27,.10)),(.62,(.22,.44))],t,.2);p0=(X-.50*900+20,Y-60);ink.draw(c,560,980,820,turn=.5,lid=.7,mouth='flat',look=(.7,.8 if t<.6 else .2),rh=h_,rk='fist',re=-1,rtop=1,lean=K([(0,4),(.25,26),(.62,0)],t));scarf(c,ink,'F6C445',t);q=[*ink.P(h_)]
    if t>.34:p=skia.Path();p.moveTo(*p0);p.quadTo((p0[0]+q[0])/2,max(p0[1],q[1])+70,q[0],q[1]);c.drawPath(p,Pt(LN,1,22));c.drawPath(p,Pt('E8C48A',1,12));ink.hand(h_,(.3,-1),'fist',-1)
    else:p=skia.Path();p.moveTo(*p0);p.quadTo(p0[0]-60,Y+30,p0[0]-170,Y+14);c.drawPath(p,Pt(LN,1,22));c.drawPath(p,Pt('E8C48A',1,12))
def q18(c,t):ink.draw(c,960,1740,1400,turn=K([(0,.3),(.45,0)],t),lid=K([(0,.6),(.45,1.)],t),eye=K([(0,1.),(.9,1.15)],t),mouth='flat' if t<.9 else 'dot',look=(0,K([(0,.4),(.45,-1.)],t)),brow=K([(0,.1),(.45,1.)],t),pitch=K([(0,0),(.45,.10)],t),shadow=0);scarf(c,ink,'F6C445',t);flakes(c,t,30)
def q19(c,t):hands(c,'T',5.97,58);bell_(c,'T');flakes(c,t,24)
def q20(c,t):hands(c,'C',5.975,58.4);X,Y,k=bell_(c,'C',1.5*math.sin(t*2));flakes(c,t,20)
def q21(c,t):   # bong, it says
    hands(c,'C',5.975,58.4);X,Y,k=bell_(c,'C',0);g=.5+.5*math.sin(t*10);[c.drawArc(skia.Rect.MakeXYWH(X-(.7+.22*j)*k,Y+.45*k-(.5+.2*j)*k,2*(.7+.22*j)*k,(1.+.4*j)*k),a,64,False,Pt('F6C445',(.35+.5*g)*min(1,max(0,(t-.35)*3)),.05*k)) for j in range(2) for a in(-32,148)]
def q22(c,t):hands(c,'C',5.983+(0 if t<.55 else .002),58.6 if t<.55 else 59);bell_(c,'C',0)
def q23(c,t):oma.draw(c,960,1740,1400,turn=-.3,lid=1.,mouth=cue('what',.08,t,-.3,'dot'),look=(-.7,0),brow=1.,tilt=K([(0,0),(.1,-5),(.8,5)],t),lh=(-.22,.60),lk='open',la=120,le=1,shadow=0);scarf(c,oma,'E2463E',t)
def q24(c,t):ink.draw(c,960,1740+40*t,1400+60*t,turn=0,lid=1.,eye=1.12,mouth=cue('ohno',.16,t,-1.,'dot'),look=(0,-.6),brow=1.2,sweat=((-.72,.5),(.75,.35)),shadow=0);scarf(c,ink,'F6C445',t)
SHAKE.update(q7=lambda t:((7*math.exp(-(t-.95)*1.6)*math.sin(t*62),5*math.exp(-(t-.95)*1.6)*math.sin(t*71)) if t>.95 else (0,0)),q3=lambda t:(1.5*math.sin(t*60),0))
SH=[(q1,R25(q_['square']+.16),'W_E',(1.,960,540),(1.22,960,600),0,0),(q2,R25(q_['mtn']+.14),'M_E',(1.,960,540),(1.20,980,460),0,0),(q3,R25(q_['snow']+.14),'M_E',(1.70,1050,330),(2.05,1050,300),0,0),(q4,R25(2.02+.72),*Z('G_E',1.5,1.62,1000,520,9)),(q5,R25(q_['sledge']+.24+q_['pip']+.30),'G_E',(1.,960,540),(2.5,960,800),0,0),(q6,R25(q_['some']+.14),*Z('G_E',1.4,1.44,700,520,9)),(q7,R25(q_['crunch']+.20),'G_E',(1.60,960,690),(1.72,960,680),0,0),(q8,R25(q_['friend']+.24),*Z('G_E',1.6,1.66,1100,520,9)),(q8b,1.0,*Z('G_E',1.5,1.6,700,520,9)),(q9,R25(q_['thirty']+.24),'W_E',(1.45,920,690),(1.55,930,690),0,0),(q10,R25(q_['foot']+.55+q_['slowly']+.60),*Z('G_E',1.8,1.84,900,520,14)),(q11,R25(q_['wrap']+.26),*Z('G_E',1.7,1.76,1000,520,9)),(q12,2.0,'G_E',(1.55,920,720),(1.68,960,730),0,0),(q13,R25(q_['duke']+.14),*Z('G_E',1.5,1.58,1300,640,8)),(q14,R25(q_['breathe']+1.0),*Z('G_E',1.4,1.48,1100,600,8)),(q15,R25(q_['getto']+.16),'G_E',(2.0,1200,750),(2.1,1215,750),0,0),(q16,R25(q_['snore']+.30),*Z('G_E',1.6,1.68,900,640,9)),(q17,R25(q_['rope']+.20),*Z('G_E',1.5,1.56,900,600,8)),(q18,R25(q_['look']+.16),*Z('G_E',1.7,1.84,960,500,9)),(q19,R25(q_['clock']+.24),'T_E',(1.,960,540),(1.16,960,420),0,0),(q20,R25(q_['bell']+.14),'C_E',(1.15,960,330),(1.5,960,700),0,0),(q21,R25(q_['six']+.14),'C_E',(1.5,960,700),(1.7,960,730),0,0),(q22,R25(q_['one']+.24),'C_E',(1.55,960,270),(1.85,960,260),0,0),(q23,R25(q_['what']+.18),*Z('G_E',1.6,1.66,1100,520,9)),(q24,1.10,*Z('G_E',1.8,1.96,960,500,9))]
if __name__=='__main__':stage_main('c8')
