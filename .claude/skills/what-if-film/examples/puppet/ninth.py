"""DAD NINJA, clip nine: the bell, the snowman and the mountain.   ninth.py - [shot.frame,..] | smoke | run"""
n9=lambda a,b:('nar9',a,b);d9=lambda a,b:('dad9',a,b);i9=lambda a,b:('ink9',a,b)
CUE_T=dict(ladder=n9(.14,1.20),notime=n9(1.68,2.30),pairs=n9(2.84,4.28),drawer=n9(5.38,6.50),higher=n9(6.90,8.22),hammer=n9(9.33,10.70),breathes=n9(11.72,13.0),pull=n9(14.14,16.14),tie=n9(17.31,19.10),breathing=n9(20.21,21.41),found=i9(.25,1.15),six=d9(.17,1.86),why=i9(2.60,3.91),down=n9(22.65,23.47),knee=n9(23.83,25.20),eleven=n9(25.62,27.34),instead=n9(28.40,30.15),allaft=n9(30.52,31.37),wind=n9(31.76,32.73),sock=n9(33.88,36.05),moves=n9(37.09,38.42),outrun=n9(39.30,40.37),half=n9(40.65,42.48),soyour=n9(43.59,46.40),stands=n9(47.07,49.20),oi=d9(3.47,4.95),run=d9(5.06,6.60),looksup=n9(50.08,51.26),right=n9(51.53,53.49),carpark=n9(54.48,55.92),clap=n9(56.77,58.99),behind=n9(59.78,60.85),who=n9(61.10,62.10))
exec(open('snowkit.py').read())
PLT.update(K='rt/K',Y='rt/Y');ALT.update(K='tp/K',Y='tp/Y');GAM.update(K=1.10,Y=1.10);CAMS_.update(K=((-.3,-6.0,1.15),(-.1,4.5,2.35),27),Y=((58.7,-7.4,2.2),(58.7,6,1.95),25));CAM.update(CAMS_)
_t=open('seventh.py').read();exec(_t[_t.index("def t2(c,t)"):_t.index("def t3(")]);_t=open('eighth.py').read();exec(_t[_t.index("LFT=("):_t.index("def q1(c,t)")])
SB=('F6C445','4AC0D8','F0668E')
def r1(c,t):   # it is a long way up
    hands(c,'T',5.985,59);bell_(c,'T');ink.draw(c,960,1560,1080,back=1,turn=0,shadow=0,tilt=K([(0,0),(.5,-5)],t),bob=.004*math.sin(t*6),lk='fist',rk='fist');flakes(c,t,24)
def r2(c,t):hands(c,'C',5.995,59.5);bell_(c,'C')
def r3(c,t):   # out of the front pocket
    n=sum(t>q for q in(.30,.58,.86));up=min(1,t/.2);ink.draw(c,960,1740,1400,turn=.05,lid=K([(0,.9),(.86,.55)],t),ang=8,mouth='flat' if t<1.1 else 'smirk',look=(0,.9 if t<1. else -.6),brow=.2,lh=(-.16,.50),rh=(.16,.50),lk='open',rk='open',la=70,ra=110,le=-1,re=1,ltop=1,rtop=1,shadow=0);scarf(c,ink,'F6C445',t)
    for j in range(n):d=t-(.30,.58,.86)[j];x=960+(j-1)*190;y=900-60*(j==1)-220*max(0,1-(d/.16))*(d<.16) if d<.16 else 900-60*(j==1)-30*abs(math.sin((d-.16)*12))*math.exp(-(d-.16)*7);sockb(c,x,y,104,SB[j],(-16,6,22)[j])
def r4(c,t):ink.draw(c,960+10*t,1740,1400+50*t,turn=.1,lid=K([(0,.60),(.55,.34)],t),ang=12,mouth='flat' if t<.7 else 'smirk',look=(.1,-.9),brow=-.1,shadow=0);scarf(c,ink,'F6C445',t)
def r5(c,t):   # one.  two.  three
    hands(c,'T',5.99,59.6);X,Y,k=bell_(c,'T',3*math.sin(t*30)*(t>.55)*math.exp(-max(0,t-.55)*3));w=K([(0,(.20,.60)),(.10,(.30,.96)),(.20,(.20,.60)),(.28,(.30,.96)),(.40,(.20,.60)),(.48,(.30,.96)),(.62,(.20,.50))],t,.07);ink.draw(c,420,1500,1020,back=1,turn=0,shadow=0,tilt=-4,rh=w,rk='flat',re=1,rtop=1)
    for j,t0 in enumerate((.12,.32,.52)):
        u=(t-t0)/.42;x1,y1=X-.40*k+.10*k*(j-1),Y+(.86-.10*(j==1))*k
        if 0<u<1:x,y=fly((740,420),(x1,y1),u,170);sockb(c,x,y,70*(1-u)+.15*k*u,SB[j],u*700)
        elif u>=1:sockb(c,x1,y1,.15*k,SB[j],20*j);star(c,x1,y1,70*max(0,1-(u-1)/.5))
    flakes(c,t,20)
def socks(c,X,Y,k,n=3,wob=0):[sockb(c,X-.56*k+.02*k*j,Y+(.60+.15*j)*k+wob*k*(1+j),.135*k,SB[j],20*j-10) for j in range(n)]
def ham(c,X,Y,k,a):   # hangs from the end of the beam.  a = how far it has swung back
    c.save();c.translate(X-.92*k,Y-.04*k);c.rotate(a);c.drawLine(0,0,0,.66*k,Pt(LN,1,.105*k));c.drawLine(0,0,0,.66*k,Pt('6A6A94',1,.060*k));rr(c,-.17*k,.58*k,.34*k,.20*k,.05*k,'8A8AB4',.032*k);c.restore();c.drawCircle(X-.92*k,Y-.04*k,.07*k,Pt('4A4A72'));c.drawCircle(X-.92*k,Y-.04*k,.07*k,Pt(LN,1,.03*k))
def r6(c,t):   # fmp
    hands(c,'C',6.,60);X,Y,k=bell_(c,'C',1.2*math.sin(t*26)*(t>.62)*math.exp(-max(0,t-.62)*4));socks(c,X,Y,k,wob=.02*(t>.62)*math.exp(-max(0,t-.62)*6));ham(c,X,Y,k,K([(0,0),(.05,34,.45),(.54,-4,.08),(.72,6)],t,.1));word(c,'fmp.',X+330,Y+40,130,'B8AEE8',t-.62,-5,1.);flakes(c,t,20)
def r7(c,t):   # one eye at a time
    for w_,x,k_,o in(('FOX',330,60,.95),('NED',960,0,1.15),('LEN',1590,60,.75)):who(c,w_,x,1640+k_,1180,t,turn=(960-x)/2600,lid=.02 if t<o else 1.,brow=1.1,mouth='wob' if t<o else 'flat',look=(0,-.8),tilt=3*math.sin(t*3+x),lh=(-.05,.62),rh=(.05,.62),lk='fist',rk='fist',ltop=1,rtop=1,shadow=0,sweat=((-.7,.5),))
def r8(c,t):   # and off we go
    crowd(c,'G',t,L=(('LEN',5.6,4.6),('BEE',6.6,4.8),('HOLT',-5.6,4.4),('FOX',-4.5,4.6),('NED',-3.6,4.8)),look=(0,0));SX,SY,ss=at('G',1.15,.9);snowman(c,SX,SY,ss);x=-1.15+t*.82;X,Y,s=at('G',x,-.5);bx=X-1.55*s;c.save();c.scale(-1,1);sledge(c,-bx,Y,1.25*s,t);c.restore();w=gait(t*.82/1.36,1,age='kid');w.update(lid='happy' if t<.8 else .8,mouth='smile',lh=(-.22,.44),lk='fist',rh=(.16,.5),lean=10,look=(.7,0));p0=(bx+.64*s,Y-.12*s);ink.draw(c,X,Y,1.36*s,**w);scarf(c,ink,'F6C445',t);q=[*ink.P((-.22,.44))];p=skia.Path();p.moveTo(*p0);p.quadTo((p0[0]+q[0])/2,max(p0[1],q[1])+14,*q);c.drawPath(p,Pt(LN,1,13));c.drawPath(p,Pt('E8C48A',1,7));flakes(c,t,30)
def r9(c,t):   # hang on
    snowman(c,1390,1900,1000,t,br=0);ink.draw(c,520,1740,1400,turn=K([(0,.1),(.5,.6)],t),lid=K([(0,.7),(.5,1.)],t),mouth='flat',look=(K([(0,-.2),(.5,.9)],t),.2),brow=K([(0,.1),(.5,.8)],t),shadow=0,tilt=K([(0,0),(.9,7)],t));scarf(c,ink,'F6C445',t)
def r10(c,t):   # in.  out.
    b=.5-.5*math.cos(t*4.4);f=snowman(c,960,2400,1300,t,br=b*1.5);[c.drawCircle(f(.26+.5*u,0)[0],f(0,-1.44-.10*u)[1],20+70*u,Pt('FFFFFF',.75*(1-u),0,14)) for u in [((t*.72+.35+j/3)%1)*.9 for j in range(3)] if b<.75]
def r11(c,t):   # found you
    T=q_['found']+.34;aw=t>T-.10;snowman(c,1270,1960,1060,t,awake=aw,look=(K([(0,0),(T,-.9),(T+.9,.1),(T+1.35,-.9)],t,.08),.2),mouth=cue('six',T,t,0,'flat'),brow=.8 if t<T+.5 else .2,br=.5-.5*math.cos(t*4) if not aw else 0);ink.draw(c,560,1700,1320,turn=.55,lid=.62,ang=10,mouth=cue('found',.08,t,.5,'smirk'),look=(.9,0),brow=.1,lean=K([(0,0),(.05,7)],t),shadow=0);scarf(c,ink,'F6C445',t)
def r12(c,t):ink.draw(c,960,1740,1400,turn=.35,lid=.95,mouth=cue('why',.06,t,-.3,'flat'),look=(.7,-.1),brow=.9,browr=1.2,tilt=K([(0,0),(.1,-5)],t),shadow=0);scarf(c,ink,'F6C445',t)
def r13(c,t):snowman(c,960,2400,1300,t,awake=1,look=(0,K([(0,0),(.25,1.)],t)),brow=K([(0,.4),(.25,.9)],t),lid=K([(0,1.),(.30,.62)],t),br=0)
def r14(c,t):   # click
    T=q_['knee']-.34;j=5*math.sin(t*70)*(T<t<T+.22);snowman(c,960+j,980,1500,t,awake=1,shoes=1);word(c,'click',1500,430,180,'F6C445',t-T,8,1.);[c.drawLine(1180+a,720-b,1180+a*1.8,720-b*1.8,Pt(LN,1,13)) for a,b in((60,70),(90,10),(20,100)) if 0<t-T<.5]
def r15(c,t):   # eleven years of it
    t2(c,9.);[word(c,'click',300+440*j+(-1)**j*30,830+30*(-1)**j,92,('F6C445','F0508A','4AC0D8','F6C445')[j],t-(.10,.44,.78,1.12)[j],(-8,6,-5,9)[j],1.) for j in range(4)]
def guard(c,cm,t,wind=0,day=0,lean=0,**k):   # her, and him, in the way of the weather
    X,Y,s=at(cm,0,-.4);snowman(c,*at(cm,-1.05,-.1)[:2],at(cm,-1.05,-.1)[2],t,lean=lean,**k);sledge(c,X,Y,1.25*s,t)
def r16(c,t):guard(c,'G',t,lean=K([(0,0),(.9,5)],t,.3),awake=1,look=(.8,.6),lid=.8);flakes(c,t,26)
def gust(c,t,n=170):   # straight across, and it all lands on his back
    r=np.random.default_rng(8)
    for i in range(n):
        y=r.uniform(120,1050);v=r.uniform(1.6,2.6);x=((r.random()+t*v)%1.2)*2200-200;e=960-150+30*math.sin(y*.01);
        if y>520 and x>e-40:x=None
        if x is not None:c.drawLine(x,y,x-r.uniform(50,130),y-8,Pt('FFFFFF',.85,r.uniform(3,8)))
def r17(c,t):guard(c,'G',t,lean=6+1.6*math.sin(t*19),awake=1,look=(.5,.5),lid=.35,brow=-.4);gust(c,t)
def r18(c,t):guard(c,'G',t,lean=6+1.2*math.sin(t*15),awake=1,look=(.8,.7),lid=.7);gust(c,t,70);zed(c,905,560,t)
def r19(c,t):ink.draw(c,960,1740,1400,turn=.3,lid=K([(0,.9),(.35,.7)],t),mouth=K([(0,0),(1,1)],t)>.0 and ('flat' if t<.30 else 'smile'),look=(.8,-.1),brow=.9,blush=.45,shadow=0);scarf(c,ink,'F6C445',t)
def r20(c,t):   # oh, you little
    hands(c,'C',6.,60.3);a=1.5*math.sin(t*3);X,Y,k=bell_(c,'C',a);u=max(0,t-.62);socks(c,X,Y,k,2);x,y=X-.52*k,Y+.90*k+2200*u*u+10*math.sin(t*9)*(t>.3);sockb(c,x+60*u,y,.135*k,SB[2],10+300*u);ham(c,X,Y,k,K([(0,4),(1.0,36,.8)],t));flakes(c,t,20)
def r21(c,t):   # DONG
    b=max(0,t-.10);hands(c,'T',6.,60.3);X,Y,k=bell_(c,'T',15*math.sin(b*16)*math.exp(-b*1.2)*(b>0))
    if b>0:
        for j in range(4):
            r=(b*1500-j*210)
            if r>0:c.drawCircle(X,Y+.4*k,r,Pt('FFF2C0',max(0,.85-r/1500),26))
    word(c,'DONG',960,720,400,'F6C445',b-.04 if b>0 else -1,-6,1.25)
def r22(c,t):
    for w_,x,k_ in(('GRAN',300,150),('HOLT',770,0),('KIT',1230,120),('BEE',1650,30)):who(c,w_,x,1560+k_,1060,t,turn=(960-x)/2600,lid=1.,eye=1.18,brow=1.3,mouth=(.9,1.1,-.2),look=(0,-1.),lh=(-.235,.80) if w_!='HOLT' else (-.07,.66),rh=(.235,.80) if w_!='HOLT' else (.07,.66),lk='flat',rk='flat',la=75,ra=105,ltop=1,rtop=1,le=-1,re=1,shadow=0,tilt=4*math.sin(t*40)*math.exp(-t*5))
RIDGE=dict(M=((300,440),(443,348),(640,252),(700,196),(1040,202),(1200,290),(1800,640),(2100,850)),W=((688,432),(1072,96),(1232,52),(1400,72),(1488,112),(1808,304),(2100,470)))
def aval(c,t,top,w0,base,w1,seed=3,n=46,sc=1.,tong=.62,on=None):   # top: where it broke off.  base: the nose of it, now.  the sides hang back up the slope
    r=np.random.default_rng(seed);H_=base[1]-top[1];fx_=lambda a:base[0]+a*w1;rd=(lambda x:float(np.interp(x,*zip(*RIDGE[on])))) if on else (lambda x:-9e9);fy=lambda a:max(rd(fx_(a))+34*sc,base[1]-tong*H_*abs(a)**1.9+18*sc*math.sin(a*9+2))
    if on:c.save();p=skia.Path();p.moveTo(-400,1400);[p.lineTo(x,y-4) for x,y in ((RIDGE[on][0][0]-400,RIDGE[on][0][1]+300),)+RIDGE[on]];p.lineTo(2400,1400);p.close();c.clipPath(p,doAntiAlias=True)
    q=skia.Path();q.moveTo(top[0]-w0,top[1]);q.lineTo(top[0]+w0,top[1]);[q.lineTo(fx_(a)*.97+base[0]*.03,fy(a)) for a in np.linspace(1,-1,25)];q.close();c.drawPath(q,Pt('EEF2FF',1,0,10*sc))
    for k in range(34):   # what is still coming, behind it
        a=r.uniform(-.9,.9);v=(r.random()+t*r.uniform(.9,1.5))%1;x0,y0=top[0]+a*w0,top[1];x1,y1=fx_(a*.92),fy(a*.92);x,y=x0+(x1-x0)*v,y0+(y1-y0)*v;d=.13;c.drawLine(x,y,x+(x1-x0)*d,y+(y1-y0)*d,Pt('A9B8EE',.75,r.uniform(5,12)*sc))
    for k in range(9):a=r.uniform(-1,1);c.drawCircle(fx_(a),fy(a)-60*sc,r.uniform(90,170)*sc,Pt('FFFFFF',.55,0,34*sc))
    if on:c.restore()
    G=(.50+.50*min(1.25,w1/620))*sc;L=[]
    for row,(back_,m,rr_,hop) in enumerate(((.30,11,92,30),(.17,15,84,40),(.06,19,70,34),(0.,25,48,22))):
        for i in range(m):a=-1+2*(i+.5*(row%2))/(m-1)+r.uniform(-.03,.03);a=max(-1,min(1,a));L.append((fx_(a)+8*math.sin(t*10+i*2.1),fy(a)-back_*H_*(1-.5*abs(a))-hop*G*abs(math.sin(t*9+i*1.7+row)),(rr_*r.uniform(.72,1.15)*(1-.32*abs(a))+6*math.sin(t*12+i))*G))
    L=[(x,max(y,rd(x)+.25*q),q) for x,y,q in L];puffs(c,L,6*sc)
    for i in range(22):   # bits that got ahead of it
        a=r.uniform(-.9,.9);v=(r.random()+t*1.7)%1;x=fx_(a*(1+.25*v));y=fy(a)+(10+120*v)*sc-130*sc*math.sin(v*math.pi)*r.uniform(.3,1);R_=r.uniform(7,24)*sc;c.drawCircle(x,y,R_,Pt('F6F8FF'));c.drawCircle(x,y,R_,Pt(LN,1,4.5*sc))
def r23(c,t):u=max(0,t-.25);e=u*u*.55+u*.12;c.save();c.clipRect(skia.Rect.MakeLTRB(384,-200,2200,742));aval(c,t,(890,225),230,(930+120*e,262+400*e),250+500*e,sc=.95,on='M');c.restore()
def W_aval(c,t,u):c.save();p=skia.Path();p.addRect(skia.Rect.MakeLTRB(-200,-200,2200,486));c.clipPath(p);p=skia.Path();p.moveTo(960,236);p.lineTo(1062,338);p.lineTo(1062,520);p.lineTo(858,520);p.lineTo(858,338);p.close();c.clipPath(p,skia.ClipOp.kDifference,True);aval(c,t,(1225,66),110,(1270+20*u,150+330*u),150+420*u,sc=.55,on='W');c.restore()
def r24(c,t):   # what was that
    W_aval(c,t,.45+.42*t);hands(c,'W',6.,0);bell_(c,'W',8*math.sin(t*9)*math.exp(-t));crowd(c,'W',t,hush=0,look=None,mouth='dot',brow=.9,turn=0);X,Y,s=at('W',0,-.9);ink.draw(c,X,Y,1.36*s,turn=.4,lid=1.,mouth='dot',brow=1.2,look=(.6,-.9));sled(c,'W',t,-1.1,-.9);flakes(c,t,20)
def r25(c,t):   # lovely evening
    b=.5*q_['half'];[who(c,w_,x,1640+k_,1180,t,turn=tn,lid=bl(t,(.7,),.8),brow=.6,mouth=m,look=lk,lh=lh,rh=(.25,.64),lk='open',rk='open',la=120,ra=62,shadow=0) for w_,x,k_,tn,m,lk,lh in(('LEN',560,40,.35,(.3+.3*abs(math.sin(t*12)),1.,.4) if t<1.0 else 'smile',(.8,0),(-.24,.66)),('LADY',1390,40,-.35,'smile' if t<1.0 else (.3+.3*abs(math.sin(t*12)),1.,.4),(-.8,0),(-.25,.64)))]
def snowbits(c,x,y,t,n=26,v=1100,seed=2,r0=46):
    r=np.random.default_rng(seed);L=[]
    for i in range(n):a=r.uniform(.05,3.09);q=r.uniform(.5,1.)*v;L.append((x+math.cos(a)*q*t,y-math.sin(a)*q*t+1500*t*t,max(4,r.uniform(.4,1.)*r0)))
    puffs(c,L,6)
SNOWY=lambda c,P:[c.drawCircle(*[*P.P(P.h(a,b))],r*P.k,Pt('F6F8FF')) or c.drawCircle(*[*P.P(P.h(a,b))],r*P.k,Pt(LN,1,.006*P.k)) for a,b,r in((-.12,.86,.030),(.02,.95,.036),(.16,.88,.028))]
def r26(c,t):   # out of it
    T=.62;j=7*math.sin(t*64)*min(1,t/T)
    if t<T:snowman(c,960+j,1700,960,t,awake=1,look=(0,-.6),lid=1.,brow=-.9,lean=.6*j)
    else:
        d=t-T;dad.draw(c,960,1290-120*math.sin(min(1,d/.3)*math.pi),1080,turn=0,lid=.9,ang=16,brow=-.5,mouth='flat',look=(0,-.3),lh=(-.34,.66+.1*max(0,1-d*5)),rh=(.34,.66+.1*max(0,1-d*5)),lk='fist',rk='fist',shadow=0);SNOWY(c,dad);snowbits(c,960,620,d,40,1700)
def r27(c,t):   # and up on the one thing in town that is taller than he is
    X1,Y1,s=at('K',-1.5,2.0);X0=at('K',-4.6,2.0)[0];XR,YR,sr=at('K',-.15,2.3,1.50);t1,t2_=.95,1.38;H_=1.74*s
    if t<t1:u=t/t1;x=X0+(X1-X0)*u;dad.draw(c,x,Y1,H_,**{**gait((x-X0)/H_,1,1,age='man'),'lid':.9,'ang':14,'mouth':'flat'});[c.drawCircle(x-90-60*((t*3+j/4)%1),Y1-20*((t*3+j/4)%1),8+20*((t*3+j/4)%1),Pt('FFFFFF',.8*(1-((t*3+j/4)%1)))) for j in range(4)]
    elif t<t2_:u=(t-t1)/(t2_-t1);x,y=fly((X1,Y1),(XR,YR),u,190);dad.draw(c,x,y,H_,side=1,turn=.5,lft=(-.14,.16),rft=(.16,.20),walk=1,lh=(-.28,.74),rh=(.26,.92),lk='fist',rk='fist',lid=.9,ang=14,mouth='dot',lean=12,shadow=0)
    else:d=t-t2_;dad.draw(c,XR,YR,H_,turn=.0,lid=.8,ang=12,brow=-.3,mouth='flat',squash=K([(0,.14),(.06,0)],d,.14),lh=(-.24,.50),rh=(.24,.50),lk='fist',rk='fist',lft=(-.09,0),rft=(.09,0))
    SNOWY(c,dad);flakes(c,t,26)
def cupped(t,m,**k):   # both hands round it, and everything he has got
    return dict(turn=0,lid=.9,ang=10,brow=-.2,mouth=(max(.25,m[0]*1.5),1.25,-.1) if isinstance(m,tuple) else 'flat',look=(0,0),shadow=0,tilt=3*math.sin(t*22),**k)
def r28(c,t):m=cue('oi',.06,t,-.1,'flat');dad.draw(c,960,1960+8*math.sin(t*40),1640,**cupped(t,m,lh=(-.34,.92+.02*math.sin(t*26)),rh=(.34,.92-.02*math.sin(t*26)),lk='open',rk='open',la=100,ra=80,le=-1,re=1));SNOWY(c,dad);word(c,'OI!',330,330,300,'E2263C',t-.06,-10,1.1)
def r29(c,t):   # this way
    XR,YR,sr=at('K',-.15,2.3,1.50);m=cue('run',.06,t,-.1,'flat');a=.03*math.sin(t*24);dad.draw(c,XR,YR,1.74*at('K',-1.5,2.0)[2],turn=-.35,lid=.9,ang=12,brow=-.2,mouth=(max(.2,m[0]*1.5),1.2,-.1) if isinstance(m,tuple) else 'flat',lh=K([(0,(-.24,.60)),(.10,(-.40,.84+a))],t,.14),lk='point',la=180,rh=(.26,.86+a),rk='open',ra=70,re=1,lft=(-.09,0),rft=(.09,0));SNOWY(c,dad)
    for w_,x,y in(('TESS',-2.1,-1.2),('NED',-1.1,-1.6),('ZED',1.3,-1.5),('GRAN',2.2,-1.1)):P,h,_=TOWN[w_];X,Y,s=at('K',x,y);P.draw(c,X,Y,h*s,back=1,turn=0,tilt=-5,shadow=0,lk='relax',rk='relax')
    word(c,'RUN!',1400,300,230,'F6C445',t-.95,8,1.1);flakes(c,t,20)
def r30(c,t):   # oh.  OH
    T=.42
    for j,(w_,x,k_,a,b) in enumerate((('SUKI',230,230,-.5,(-.8,.4)),('FOX',620,30,.5,(.8,.1)),('STAN',1010,60,-.4,(-.8,.1)),('FINN',1370,250,.5,(.6,.6)),('LADY',1710,40,-.5,(-.8,.2)))):d=t-T-.05*j;up=d>0;who(c,w_,x,1560+k_,1060,t,turn=a if not up else .25,lid=.8 if not up else 1.,eye=1. if not up else 1.14,brow=.3 if not up else 1.3,mouth='smile' if not up else (.6,.9,-.1),look=b if not up else (.5,-1.),pitch=0 if not up else .12,tilt=0 if not up else -4,shadow=0)
def r31(c,t):   # and every one of them went left
    L=(('HOLT',3.6,3.4,2.9),('LADY',5.2,3.8,2.7),('FOX',1.9,2.9,3.1),('BEE',6.6,3.1,3.0),('STAN',4.6,2.1,2.5),('NED',.6,2.2,3.3),('KIT',3.0,1.4,3.3),('POST',6.0,1.5,3.2),('ROSA',1.6,.9,3.4),('AYA',4.4,.6,3.2),('GRAN',2.6,0.,3.0),('LEN',5.6,-.3,3.1),('ZED',7.2,.4,3.5))
    for i,(w_,x,y,v) in enumerate(L):P,h,sc=TOWN[w_];xx=x-v*t;X,Y,s=at('G',xx,y);ag='kid' if h<1.4 else 'man' if w_ in('HOLT','STAN','NED','POST','LEN') else 'woman';w=gait(v*t/h+i*.37,-1,1,age=ag);w.update(lid=1.,mouth=(.7,1.,-.1) if i%3 else 'wob',brow=1.1);w.update(dict(lh=(-.22+.04*math.sin(t*20+i),.94),rh=(.10,.96+.03*math.sin(t*22+i)),lk='open',rk='open',ltop=1,rtop=1) if i%4==1 else {});P.draw(c,X,Y,h*s,**w);scarf(c,P,sc,t)
    x=3.4-3.1*t;X,Y,s=at('G',x,-1.0);duke.stand(c,X-1.5*s,Y,.80*s,flip=1,t=t,run=t*2.6,hat=1);bx=X+1.7*s;sledge(c,bx,Y-abs(math.sin(t*16))*.05*s,1.25*s,t);w=gait(3.1*t/1.36,-1,1,age='kid');w.update(lid=1.,mouth='flat',brow=.6,rh=(.24,.48),rk='fist');ink.draw(c,X,Y,1.36*s,**w);scarf(c,ink,'F6C445',t);q=[*ink.P((.24,.48))];c.drawLine(*q,bx-.62*s,Y-.10*s,Pt(LN,1,13));c.drawLine(*q,bx-.62*s,Y-.10*s,Pt('E8C48A',1,7));flakes(c,t,30)
def wall(c,u,t,seed=5):   # the front of it, coming through from the right
    r=np.random.default_rng(seed);X=2500-2900*u;c.drawRect(skia.Rect.MakeLTRB(X+250,-200,4400,1300),Pt('E6ECFF'));L=[(X+r.uniform(0,520)+30*math.sin(t*9+i),r.uniform(-60,1140),r.uniform(90,230)+16*math.sin(t*12+i)) for i in range(54)];L.sort(key=lambda q:-q[0]);puffs(c,L,9)
def r32(c,t):   # here it comes
    aval(c,t,(1500,-40),300,(1420,60+420*min(1,t/.5)),420+700*min(1,t/.6),sc=1.35,tong=.30);wall(c,max(0,(t-.22)/.72),t)
def r33(c,t):   # where the cars were
    d=max(0,1-t/.5);r=np.random.default_rng(6);puffs(c,[(r.uniform(0,1920),r.uniform(430,760)+260*t+900*t*t,r.uniform(60,170)*d+4) for i in range(26)],6) if d>.05 else 0;fl=int(t*5)%2
    for x,y in((408,672),(1900,700)):
        if fl and t>.5:c.drawCircle(x,y,60,Pt('FFC23A',.85,0,22));c.drawCircle(x,y,16,Pt('FFF4C8'))
    word(c,'BEEP',560,470,100,'F6C445',(t-.62) if t>.62 else -1,-8,1.);word(c,'BEEP',1560,430,100,'F6C445',(t-.98) if t>.98 else -1,7,1.);flakes(c,t,46)
HID=(('HOLT',-8.3,2.15),('FOX',-7.75,2.0),('STAN',-5.35,2.2),('BEE',-4.75,2.1),('NED',-8.0,1.1),('LADY',-7.25,1.35),('LEN',-5.0,1.2),('KIT',-7.55,.55),('ROSA',-6.05,1.3),('GRAN',-5.55,.55),('WREN',-4.55,.45),('MUM',-6.65,1.75))   # the side street: behind the red house, out of the way
def stand1(w_,x,y):P,h,sc=TOWN[w_];X,Y,s=at('B',x,y);return P,h*s,sc,X,Y,s
def r31b(c,t):   # round the corner, and down
    T=.66
    for i,(w_,x,y) in enumerate(sorted(HID,key=lambda q:-q[2])):
        P,H_,sc,X,Y,s=stand1(w_,x,y);d=t-.05*(i%4);v=min(1,max(0,d/.52));e=1-(1-v)**2;X+=(1-e)*4.4*s;h=TOWN[w_][1];ag='kid' if h<1.4 else 'man' if w_ in('HOLT','STAN','NED','LEN') else 'woman'
        if v<1:w=gait((e*4.4)/h+i*.31,-1,1,age=ag);w.update(lid=1.,mouth=(.6,1.,-.1) if i%2 else 'wob',brow=1.1);P.draw(c,X,Y,H_,**w);scarf(c,P,sc,t)
        else:k=min(1,max(0,(d-.56)/.10));P.draw(c,X,Y+.30*H_*k,H_,turn=.1*(-1)**i,lid=K([(0,1.),(T,.02)],t,.1),brow=1.2,mouth='wob',squash=.10*k,lh=(-.13,.62+.27*k),rh=(.13,.62+.27*k),lk='flat',rk='flat',la=40,ra=140,ltop=1,rtop=1,le=-1,re=1,tilt=3*math.sin(t*44+i)*k,shadow=0);c.save();c.restore()
    x=-6.1+3.9*(1-min(1,t/.55))**2;X,Y,s=at('B',x,.02);bx=X+.95*s;sledge(c,bx,Y,1.1*s,t);ink.draw(c,X-.15*s,Y-.06*s+.20*s*min(1,max(0,(t-.6)/.1)),1.30*s,turn=.5,lid=K([(0,1.),(T,.02)],t,.1),mouth='flat',brow=1.,lean=K([(0,-10),(T,26)],t,.12),lh=(.10,.50),rh=(.34,.46),lk='flat',rk='flat',lft=(-.10,0),rft=(.10,0),shadow=0);scarf(c,ink,'F6C445',t)
    u=max(0,(t-.74)/.46)
    if u>0:   # it goes past the end of the road, and the edge of it comes round
        r=np.random.default_rng(5);X0=2250-900*min(1,u*1.3);L=[(X0+r.uniform(-60,700)+24*math.sin(t*11+i),r.uniform(-80,980),r.uniform(80,190)+14*math.sin(t*12+i)) for i in range(40)];L.sort(key=lambda q:-q[0]);puffs(c,L,9);[c.drawCircle(X0-300*q+40*math.sin(i),200+110*i,90+60*q,Pt('FFFFFF',.55*min(1,u*2)*(1-q*.6),0,40)) for i in range(8) for q in(0.,.5,1.)];[c.drawCircle(1920-((t*2600+i*311)%2300),(i*197)%1080,5+(i%5)*3,Pt('FFFFFF',.9)) for i in range(50)];c.drawRect(skia.Rect.MakeXYWH(-300,-300,2700,1700),Pt('F2F5FF',min(1,max(0,(u-.55)/.45))))
def heap(c,t,y0,seed,amp=46,r_=(70,120),m=18):r=np.random.default_rng(seed);puffs(c,[(-60+2040*i/(m-1)+r.uniform(-20,20),y0+r.uniform(-amp,amp)*.5,r.uniform(*r_)) for i in range(m)],8);c.drawRect(skia.Rect.MakeXYWH(-300,y0+30,2700,900),Pt('EAF0FF'));[c.drawCircle(r.uniform(0,1920),y0+r.uniform(60,300),r.uniform(3,8),Pt('B9C6EE',.8)) for _ in range(40)]
def r34(c,t):   # one head.  then another.  then all of them
    L=(('FOX',330,700,.42,470),('NED',640,690,.20,500),('MUM',960,680,.58,470),('BEE',1280,695,.50,470),('LEN',1600,700,.30,500))
    def pop_(w_,x,y,t0,H_,i):
        d=t-t0;P,h,sc=TOWN[w_];k=back(min(1,max(0,d/.16)),1.4) if d>0 else 0
        if d<=0:return
        P.draw(c,x,y+.92*H_-.44*H_*k+.10*H_,H_,turn=.10*(-1)**i,lid=1. if d<.5 else bl(d,(.55,),.9),eye=1.08,brow=.9,mouth='dot' if d<.5 else 'smile',look=(.8*math.sin(d*5+i),-.1),shadow=0,tilt=4*math.sin(d*22)*math.exp(-d*6));x0,y0=[*P.P(P.h(0,.98))];a=P.a['R']*H_;puffs(c,[(x0-.50*a,y0+.10*a,.30*a),(x0+.48*a,y0+.12*a,.28*a),(x0,y0-.04*a,.42*a)],6);[c.drawCircle(x+q*(40+220*d),y-60-330*d*(1.1-abs(q)*.5)+700*d*d,9,Pt('FFFFFF')) for q in(-1.,-.5,.1,.6,1.)] if d<.5 else 0
    [pop_(*q,i) for i,q in enumerate(L)];heap(c,t,800,7);M=(('ROSA',470,905,.72,420),('KIT',1180,915,.84,420),('GRAN',1470,900,.66,420));[pop_(*q,i+5) for i,q in enumerate(M)]
    d=t-.06;k=back(min(1,max(0,d/.18)),1.3) if d>0 else 0
    if k:ink.draw(c,760,1620-400*k,640,turn=.35,lid=.75,mouth='flat',look=(.8,.3),brow=.5,shadow=0);x0,y0=[*ink.P(ink.h(0,1.0))];puffs(c,[(x0-44,y0+34,30),(x0+54,y0+26,34)],6)
    heap(c,t,1000,9,40,(80,120));sledge(c,1010,985,330,t);zed(c,870,770,t);flakes(c,t,40)
def clapping(i,t,hi=0):o=abs(math.sin(t*(11+i%3)+i*1.3));return dict(lh=(-.015-.085*o,.53+.05*hi),rh=(.015+.085*o,.53+.05*hi),lk='flat',rk='flat',la=75,ra=105,le=-1,re=1,ltop=1,rtop=1)
def r35(c,t):   # one pair of hands, then all of them.  still out there in the side street, looking back at the square
    t0s=dict(MUM=0.,GRAN=.35,KIT=.30,ROSA=.50,WREN=.45,FOX=.60,NED=.65,LEN=.75,BEE=.80,HOLT=.9,STAN=1.0,LADY=.85)
    for i,(w_,x,y) in enumerate(sorted(HID,key=lambda q:-q[2])):
        P,H_,sc,X,Y,s=stand1(w_,x,y);on=t>t0s[w_];kw=dict(turn=.42,lid=.8 if not on else 'happy',mouth='smile' if not on else (.5+.2*math.sin(t*14+i),1.,.9),look=(.8,-.4),bob=.014*abs(math.sin(t*9+i)) if on else 0);kw.update(clapping(i,t,i%3==0) if on else {});P.draw(c,X,Y,H_,**kw);scarf(c,P,sc,t);x0,y0=[*P.P(P.h(-.1,.98))];a=P.a['R']*H_;puffs(c,[(x0-.3*a,y0+.06*a,.20*a),(x0+.25*a,y0,.26*a)],3)
    X,Y,s=at('B',-6.35,.02);sledge(c,X+.85*s,Y,1.1*s,t);ink.draw(c,X-.35*s,Y-.06*s,1.30*s,turn=.5,lid='happy' if t>1.2 else .7,mouth='smile',look=(.8,-.3),shadow=1,**(clapping(3,t) if t>1.2 else {}));scarf(c,ink,'F6C445',t)
    r=np.random.default_rng(9);[c.drawCircle(r.uniform(0,1920),((r.random()+t*.12)%1)*1100,r.uniform(3,8),Pt('FFFFFF',.9)) for _ in range(40)]
def r36(c,t):   # who
    a=q_['behind']+.12;dad.draw(c,960,1960,1640,turn=K([(0,0),(.16,-.72),(a,.72),(a+.62,0)],t,.2),lid=K([(0,.9),(a+.62,1.)],t),brow=K([(0,.4),(a+.62,1.1)],t),look=(K([(0,0),(.16,-.9),(a,.9),(a+.62,0)],t,.12),0),mouth='flat' if t<a+.66 else 'dot',rh=(.20,.44) if t<a+.90 else (.035,.575),rk='relax' if t<a+.90 else 'flat',ra=None if t<a+.90 else 150,re=1,rtop=1 if t>=a+.90 else 0,shadow=0,tilt=K([(0,0),(a+.62,5)],t));SNOWY(c,dad);flakes(c,t,30)
qk=lambda t0,a,d:(lambda t:(a*math.exp(-max(0,t-t0)*d)*math.sin(t*62)*(t>t0),.8*a*math.exp(-max(0,t-t0)*d)*math.sin(t*71)*(t>t0)))
SHAKE.update(r6=qk(.62,6,7),r14=qk(q_['knee']-.34,5,8),r21=qk(.10,26,1.8),r22=lambda t:(9*math.exp(-t*1.5)*math.sin(t*60),7*math.sin(t*71)*math.exp(-t*1.5)),r23=lambda t:(4*math.sin(t*50),4*math.sin(t*63)),r24=lambda t:(2.5*math.sin(t*50),2.5*math.sin(t*63)),r26=qk(.62,16,3),r27=qk(1.38,11,6),r28=lambda t:(5*math.sin(t*50),4*math.sin(t*63)),r31=lambda t:(4*math.sin(t*50),4*math.sin(t*63)),r31b=lambda t:((5+9*(t>.74))*math.sin(t*52),(4+8*(t>.74))*math.sin(t*63)),r32=lambda t:(12*math.sin(t*54),11*math.sin(t*67)),r33=qk(0,18,3))
C_=lambda *k:sum(q_[x] for x in k)
SH=[(r1,R25(q_['ladder']+.12),'T_E',(1.,960,540),(1.10,960,500),0,0),(r2,R25(q_['notime']+.16),'C_E',(1.25,960,330),(1.5,960,360),0,0),(r3,R25(q_['pairs']+.28),*Z('G_E',1.5,1.56,1000,520,9)),(r4,R25(q_['drawer']+.14),*Z('G_E',1.6,1.72,1000,520,9)),(r5,R25(q_['higher']+.26),'T_E',(1.05,960,520),(1.16,1000,480),0,0),(r6,R25(q_['hammer']+.34),'C_E',(1.15,930,640),(1.30,920,660),0,0),(r7,R25(q_['breathes']+.40),*Z('G_E',1.4,1.46,700,520,9)),(r8,R25(q_['pull']+.10),'G_E',(1.42,900,690),(1.52,1020,690),0,0),(r9,R25(q_['tie']+.12),*Z('G_E',1.5,1.58,900,520,9)),(r10,R25(q_['breathing']+.50),*Z('G_E',1.6,1.72,900,520,10)),(r11,R25(q_['found']+.34+q_['six']+.16),*Z('G_E',1.5,1.58,900,520,9)),(r12,R25(q_['why']+.18),*Z('G_E',1.7,1.76,1100,520,9)),(r13,R25(q_['down']+.18),*Z('G_E',1.6,1.66,900,520,10)),(r14,R25(q_['knee']+.42),*Z('G_E',1.9,1.96,900,760,8)),(r15,R25(q_['eleven']+.18),*Z('G',1.5,1.56,900,520,12)),
(r16,R25(q_['instead']+.12),'G',(1.7,880,700),(1.86,880,690),0,0),(r17,R25(q_['allaft']+.16),'G_E',(1.86,880,690),(1.94,880,690),0,0),(r18,R25(q_['wind']+.36),'G_E',(2.3,880,690),(2.45,900,700),0,0),(r19,.92,*Z('G_E',1.7,1.78,1100,520,9)),(r20,R25(q_['sock']+.16),'C_E',(1.15,930,640),(1.34,910,680),0,0),(r21,1.20,'T_E',(1.12,960,480),(1.05,960,500),0,0),(r22,.72,*Z('G_E',1.4,1.44,900,520,9)),(r23,R25(q_['moves']+.30),'M_E',(1.15,1000,400),(1.05,1000,470),0,0),(r24,R25(q_['outrun']+.16),'W_E',(1.25,1040,480),(1.40,1080,480),0,0),(r25,R25(q_['half']+.14),*Z('G_E',1.4,1.46,1300,520,9)),(r26,R25(1.30),'G_E',(1.,960,540),(1.06,960,540),4,0),(r27,R25(max(2.0,C_('soyour')-1.30+.14)),'K_E',(1.18,760,560),(1.18,960,560),0,0),(r27b:=(lambda c,t:r27(c,2.4+t)),R25(q_['stands']+.10),'K_E',(1.18,960,560),(1.9,935,330),0,0),(r28,R25(q_['oi']+.14),*Z('M_E',1.3,1.36,900,420,9)),(r29,R25(q_['run']+.24),'K_E',(1.30,960,480),(1.38,960,480),0,0),(r30,R25(q_['looksup']+.10),*Z('G_E',1.4,1.46,900,520,9)),(r31,R25(q_['right']+.14),'G_E',(1.06,1010,560),(1.06,930,560),0,0),(r31b,1.24,'B_E',(1.,960,540),(1.06,960,570),0,0),(r32,1.16,'G_E',(1.06,930,560),(1.02,960,540),0,0),(r33,R25(q_['carpark']+.56),'Y_E',(1.02,960,540),(1.10,960,560),0,0),(r34,2.0,'B_E',(1.,960,540),(1.05,960,560),0,0),(r35,R25(q_['clap']+.40),'B_E',(1.,960,540),(1.14,960,580),0,0),(r36,R25(q_['behind']+q_['who']+1.50),*Z('M_E',1.3,1.38,900,420,9))]
r27b.__name__='r27b'
if __name__=='__main__':stage_main('c9')
