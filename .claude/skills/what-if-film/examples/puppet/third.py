"""DAD NINJA, clip three: socks, and hide and seek.   third.py - [shot.frame,..] | smoke | run"""
n3=lambda a,b:('nar3',a,b);d3_=lambda a,b:('dad3',a,b);i3=lambda a,b:('ink3',a,b)
CUE_T=dict(wash=n3(.07,2.51),up=n3(4.41,5.73),down=n3(7.32,8.28),back=d3_(.12,1.79),thru=i3(.24,1.23),open=d3_(3.13,3.96),gut=n3(9.74,11.35),pig=n3(12.84,14.45),onmum=n3(15.99,17.44),martin=('mum3',.27,.95),aug=n3(18.95,21.90),shuts=n3(23.38,24.72),ohno=d3_(5.28,6.32),first=n3(26.20,28.02),fill=n3(28.69,29.92),hm=d3_(7.54,7.79),rains=n3(31.42,33.31),shop=n3(34.35,35.24),coats=n3(36.80,38.20),chang=n3(39.53,41.01),diff=n3(42.35,43.98),how=i3(3.01,4.46),keep=d3_(9.01,9.87),week=n3(45.26,47.12),stop=n3(48.33,49.56),wind=n3(50.70,52.74),walks=n3(53.85,54.82),four=n3(55.63,56.52),lady=n3(57.64,59.25),say1=n3(60.30,61.67),say2=n3(62.07,63.30),giveup=d3_(11.21,12.75),found=i3(5.75,6.26))
PLT=dict(B='r6/B',N='r6/N',M='r6/M',G='r6/G',S='r8/S',C='r8/C',W='r8/W',K='r4/K',L='r3/S');ALT=dict(B='bp/B',N='bp/N',M='bp/M',G='bp/G',S='cp/S',C='cp/C',W='cp/W');GAM=dict(S=1.16,C=1.16,W=1.12)
wx,wz,Yb,Xw=.95,3.55,3.2,40.
CAMS_=dict(B=((-.4,-7.6,1.35),(-.4,3.0,2.32),25),N=((wx,-.55,wz+1.25),(wx,4.12,wz-.06),38),M=((wx,-.55,wz+1.25),(wx,4.12,wz-.06),38),G=((-1.6,-3.0,4.7),(-1.2,2.7,4.95),40),S=((-3.55,-1.9,1.20),(-3.55,2.6,1.18),30),C=((1.75,-1.9,1.25),(1.75,3.0,1.28),28),W=((Xw,-6.3,1.50),(Xw,.3,1.52),29))
exec(open('stage.py').read())
K7=dict(INKU,age='small');ink=Pup(**dict(K7,topc='3A7A9A',logo='F6E84A'));rk_=Pup(**dict(INKH,age='small',topc='F2BE3C',cord='E2263C',legc='3E4A9A'));mumO=Pup(**dict(MUM));ldy=Pup(**LADY);SC=('F6F3FA','F0668E','4AC0D8','F6C445','7AD07A')
def sck(c,x,y,s,r,col=None):
    if not col or col=='F6F3FA':sock(c,x,y,s,r);return
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(C(col).toColor() if hasattr(C(col),'toColor') else C(col),skia.BlendMode.kModulate)));sock(c,x,y,s,r);c.restore()
def basket(c,x,y,s,n=5):
    r=np.random.default_rng(4);[sck(c,x+s*r.uniform(-.42,.42),y-s*r.uniform(.56,.86),s/260,r.uniform(-60,60),SC[i%5]) for i in range(n)]
    p=skia.Path();p.moveTo(x-.60*s,y-.55*s);p.lineTo(x+.60*s,y-.55*s);p.lineTo(x+.47*s,y);p.quadTo(x,y+.06*s,x-.47*s,y);p.close();c.drawPath(p,Pt('E0A858'));c.save();c.clipPath(p,doAntiAlias=True);[c.drawLine(x-.7*s,y-.11*s*j,x+.7*s,y-.11*s*j,Pt('A8702E',1,.018*s)) for j in range(6)];[c.drawLine(x+(-.55+.11*j)*s,y-.6*s,x+(-.44+.088*j)*s,y,Pt('A8702E',.7,.014*s)) for j in range(11)];c.drawPath(p,Pt('7A3A2A',.45,.10*s,.05*s));c.restore();c.drawPath(p,Pt(LN,1,.022*s));c.drawRoundRect(skia.Rect.MakeXYWH(x-.64*s,y-.62*s,1.28*s,.11*s),.05*s,.05*s,Pt('EEC078'));c.drawRoundRect(skia.Rect.MakeXYWH(x-.64*s,y-.62*s,1.28*s,.11*s),.05*s,.05*s,Pt(LN,1,.020*s))
def deck(c,x,y,s,fr=0):   # a deckchair: two crossed frames and a strip of cloth slung between them
    bar=lambda a,b,w=.060:(c.drawLine(x+a[0]*s,y-a[1]*s,x+b[0]*s,y-b[1]*s,Pt(LN,1,(w+.026)*s)),c.drawLine(x+a[0]*s,y-a[1]*s,x+b[0]*s,y-b[1]*s,Pt('C98A4C',1,w*s)))
    if not fr:
        c.drawOval(skia.Rect.MakeXYWH(x-.62*s,y-.05*s,1.25*s,.13*s),Pt('0A3020',.45,0,.02*s));bar((.46,0),(-.34,.46));bar((-.30,0),(.48,1.02));bar((.20,0),(.36,.84),.045)
        p=skia.Path();p.moveTo(x+.47*s,y-1.00*s);p.cubicTo(x+.30*s,y-.62*s,x+.14*s,y-.20*s,x-.06*s,y-.24*s);p.quadTo(x-.20*s,y-.27*s,x-.33*s,y-.45*s);[c.drawPath(p,Pt(k,1,w*s)) for w,k in((.150,LN),(.122,'E2463E'),(.046,'F6F0E4'))]
def reclin(c,X,Y,over=None,tx=0.,**k):   # lying back in it, feet on the grass
    A_=34;H1=900;tb=dad.a['tb'];hx,hy=X-.02*760,Y-.335*760;r_=math.radians(A_);oy=(tb+.02)*H1
    W2B=lambda wx_,wy_:((lambda u,v:((u*math.cos(r_)+v*math.sin(r_))/H1,tb+.02-(-u*math.sin(r_)+v*math.cos(r_))/H1))(wx_-hx,wy_-hy))
    f1,f2=W2B(X-.60*760,Y-8),W2B(X-.47*760,Y+6);kw=dict(side=-1,turn=-.42,walk=1,lft=f1,rft=f2,lfr=A_,rfr=A_,rback=0,shadow=0);kw.update(k);c.save();c.rotate(A_,hx,hy);dad.draw(c,hx,hy+oy,H1,**kw);over and over();c.restore()
def pigeon(c,x,y,s,t,blink=0,look=0,hat=0):
    P=lambda a,b:(x+a*s,y-b*s);E=lambda a,b,w,h,col,ln=.022:(c.drawOval(skia.Rect.MakeXYWH(x+(a-w)*s,y-(b+h)*s,2*w*s,2*h*s),Pt(col)),c.drawOval(skia.Rect.MakeXYWH(x+(a-w)*s,y-(b+h)*s,2*w*s,2*h*s),Pt(LN,1,ln*s)))
    [c.drawLine(*P(q,.16),*P(q,0),Pt('F08A5A',1,.035*s)) for q in(-.06,.08)];p=skia.Path();p.moveTo(*P(-.34,.38));p.lineTo(*P(-.68,.30));p.lineTo(*P(-.62,.18));p.lineTo(*P(-.26,.22));p.close();c.drawPath(p,Pt('6A72A0'));c.drawPath(p,Pt(LN,1,.022*s));E(0,.36,.38,.24,'9AA4CC');E(-.10,.38,.22,.13,'7A84B4');by=.02*math.sin(t*9);hx,hy=.28,.70+by;p=skia.Path();p.moveTo(*P(.10,.50));p.lineTo(*P(.16,.72+by));p.lineTo(*P(.40,.72+by));p.lineTo(*P(.38,.42));p.close();c.drawPath(p,Pt('5AB49A'));c.drawPath(p,Pt(LN,1,.020*s));E(hx,hy,.17,.16,'8E98C4');p=skia.Path();p.moveTo(*P(hx+.15,hy+.02));p.lineTo(*P(hx+.30,hy-.04));p.lineTo(*P(hx+.14,hy-.08));p.close();c.drawPath(p,Pt('F6C445'));c.drawPath(p,Pt(LN,1,.018*s))
    if blink:c.drawLine(*P(hx+.02,hy+.02),*P(hx+.11,hy+.02),Pt(LN,1,.03*s))
    else:c.drawCircle(*P(hx+.06,hy+.03),.055*s,Pt('FFFFFF'));c.drawCircle(*P(hx+.06,hy+.03),.055*s,Pt(LN,1,.012*s));c.drawCircle(*P(hx+.06+.02*math.cos(look),hy+.03+.02*math.sin(look)),.028*s,Pt(LN))
    return P(hx,hy+.12)
# ---------------------------------------------------------------- socks
def a1(c,t):   # a mountain of washing with legs
    x=560+t*300;y=1010;H_=640;w=gait((x-560)/H_+.1,1);dad.draw(c,x,y,H_,**{**w,'lh':(.20,.42),'rh':(.30,.40),'lk':'flat','rk':'flat','la':0,'ra':0,'le':-1,'re':-1,'shadow':1});r=np.random.default_rng(8);bx=x+150;by=y-300;wob=8*math.sin(t*9)
    for i,(dx,dy,q,col) in enumerate(((0,-20,150,'F6C445'),(60,-120,135,'4AB0C8'),(-40,-150,125,'F0668E'),(30,-240,115,'F6F0E4'),(-20,-320,95,'E2463E'),(20,-392,70,'7AC86A'))):
        X,Y=bx+dx+wob*(i*.5),by+dy;p=skia.Path();n=9
        for k in range(n):a=2*math.pi*k/n;R=q*(1+.14*math.sin(i*3+k*2.3));P=(X+R*1.12*math.cos(a),Y+R*.62*math.sin(a));(p.moveTo if k==0 else p.lineTo)(*P)
        p.close();pp=Pt(col);pp.setPathEffect(skia.CornerPathEffect.Make(46));c.drawPath(p,pp);pl=Pt(LN,1,10);pl.setPathEffect(skia.CornerPathEffect.Make(46));c.drawPath(p,pl);c.drawLine(X-q*.5,Y+q*.05,X+q*.2,Y+q*.22,Pt(LN,.5,5))
    sck(c,bx-80+wob,by-300,.55,25);sck(c,bx+110+wob,by-190,.55,-30,'F0668E')
    if t>1.0:u=(t-1.0)/.8;sck(c,bx-170-60*u,min(y-20,by-150+700*u*u),.6,120*u)
def a2(c,t):
    X,Y,s=at('N',wx,3.82,wz-.12);u=min(1,t/.3);[star(c,X+math.cos(a+t)*330,Y+math.sin(a+t)*130,(14+30*abs(math.sin(t*5+a*3)))) for a in np.arange(7)*.9]
def a3(c,t):   # downstairs, and staying there
    X,Y=960,1010;deck(c,X,Y,760);reclin(c,X,Y,lid=.45,mouth='smile',look=(-.5,-.2),lh=(.20,.92),rh=(.13,.86),lk='relax',rk='relax',le=-1,re=-1,lback=1,rback=1,bob=.003*math.sin(t*2.4));basket(c,X+520,Y+20,300)
def a4(c,t):dad.draw(c,900,1960,1700,turn=.3,lid=K([(0,.6),(1.1,.75)],t),mouth=cue('back',.06,t,.1,'flat'),look=(.6,0),brow=K([(0,0),(1.1,.6)],t),tilt=K([(0,0),(.1,5),(1.1,-4)],t),rh=K([(0,(.18,.44)),(1.0,(.245,.66))],t,.2),rk='fist',re=-1,lh=(-.10,.50),lk='fist',shadow=0);h_=K([(0,(.18,.44)),(1.0,(.245,.66))],t,.2);q=[*dad.P(h_)];sck(c,q[0]+8,q[1]+110,1.5,6+4*math.sin(t*7),'F0668E') if t>.9 else 0;dad.hand(h_,(0,1),'fist',-1) if t>.9 else 0
def a5(c,t):ink.draw(c,960,1760,1400,turn=-.3,lid=1.,mouth=cue('thru',.06,t,-.2,'flat'),look=(-.4,.9),brow=.8,ang=-6,tilt=K([(0,0),(.1,-6)],t),rh=(.15,.40),rk='fist',re=-1,shadow=0)
def a6(c,t):dad.draw(c,960,1980,1700,turn=.25,lid=.65,mouth=cue('open',.06,t,.3,'smile'),look=(.5,.4),brow=.5,tilt=K([(0,0),(.1,7)],t),lh=(-.25,.62),rh=(.25,.62),lk='open',rk='open',la=118,ra=62,le=1,re=-1,shadow=0)
def a7(c,t):   # the gutter
    X,Y,s=at('G',-1.0,Yb-.50,4.95);T=.62
    if t<T:u=t/T;x,y=fly((300,1250),(X,Y-10),u,420);sck(c,x,y,1.0,t*900)
    else:d=t-T;sck(c,X,Y+46+8*math.exp(-d*6)*math.cos(d*30),1.0,8+16*math.exp(-d*4)*math.cos(d*11));[c.drawLine(X+math.cos(a)*90,Y-math.sin(a)*70,X+math.cos(a)*(90+90*min(1,d/.1)),Y-math.sin(a)*(70+80*min(1,d/.1)),Pt('FFFFFF',max(0,1-d/.3),14)) for a in np.linspace(.3,2.8,6)]
def a8(c,t):   # Gerald
    X,Y,s=at('G',-1.3,Yb-.50,4.98);T=.66;x,y=pigeon(c,X,Y,430,t,blink=t>T and (t-T)<.16,look=0 if t<T else 1.6)
    if t<T:u=t/T;a,b=fly((1700,1300),(x,y-10),u,460);sck(c,a,b,.95,-t*800)
    else:d=t-T;c.save();c.rotate(6*math.exp(-d*5)*math.sin(d*28),x,y);sck(c,x+10,y+8,.95,100);c.restore()
def a9(c,t):   # Mum comes home
    X,Y,s=at('B',-2.35,2.0);u=min(1,t/.85);T=.80;x=X+40+110*u;y=Y+150*u;H_=1.66*s*1.15;w=gait(u*.55+.05,1) if t<T else {};hx=x+4;mumO.draw(c,x,y,H_,**({**w,'lh':(-.14,.30),'rh':(.16,.30)} if t<T else dict(turn=.1,lid=.02,mouth='flat',lh=(-.17,.30),rh=(.17,.30),lk='fist',rk='fist')))
    for q in(-1,1):bx=x+q*.165*H_;by=y-.30*H_;rr(c,bx-34,by+6,68,78,8,('F6C445','E2463E')[q>0],5);c.drawLine(bx-14,by+8,bx,by-12,Pt(LN,1,5));c.drawLine(bx+14,by+8,bx,by-12,Pt(LN,1,5))
    f=[*mumO.P(mumO.h(0,.0))]
    if t<T:v=max(0,(t-.15)/(T-.15));a,b=fly((X+1000,Y+500),f,v,380);sck(c,a,b,.42,t*900) if v>0 else 0
    else:sck(c,f[0],f[1]+6,.46,4)
def a10(c,t):
    mumO.draw(c,900,1980,1720,turn=.1,lid=K([(0,.02),(.12,.42)],t,.1),ang=18,brow=-.4,mouth=cue('martin',.30,t,-.5,'flat'),look=(.6,.1),shadow=0,sway=.05*math.sin(t*3));f=[*mumO.P(mumO.h(-.10,1.02))];sck(c,f[0],f[1]+60,1.7,-62)
def a11(c,t):   # nobody here but a newspaper
    X,Y=960,1010;deck(c,X,Y,760);u=K([(0,.34),(.16,0)],t,.14);reclin(c,X,Y,lambda:news(c,dad,.60-u,.155,.24),side=0,turn=-.2,lid=1.,mouth='dot',brow=1.,sweat=((.72,.5),),look=(-.4,.3),lback=0,**NEWS(.60-u,.155));basket(c,X+520,Y+20,300)
def a12(c,t):   # from the end of the garden
    T=.62;k=t%.86;w=K([(0,-1),(.30,-1.3),(.42,1.)],k,.10);hh=(.27+.03*w,.44+.26*(w>0)+.04*abs(w));ink.draw(c,620,1230,900,turn=.75,back=0,side=0,lid=.7,ang=8,mouth='flat',look=(.9,.7),rh=hh,rk='fist',re=-1,rtop=1,lh=(-.18,.34),lean=7*w,bob=-.02*abs(w),shadow=1);tx,ty,_=at('B',wx,Yb,wz-.1);p=[*ink.P(hh)]
    if k<.40:sck(c,p[0]+6,p[1]-30,.8,20*math.sin(t*20),SC[int(t/.86)%5])
    for j in range(4):
        d=t-(.42+.86*j)
        if 0<d<.55:u=d/.55;x,y=fly((900,560),(tx,ty),u,170);sck(c,x,y,.8*(1-.72*u),d*1100,SC[j%5]);[c.drawCircle(x-26*q*(1-u),y+16*q*(1-u),9*(1-u)+2,Pt('FFFFFF',.5)) for q in(1,2,3)]
def dr_(c,cm,j,sx=0):X,Y,s=at(cm,wx+sx,3.84,wz-.10);return X,Y,s
def indrawer(c,x,d,col,sz=1.05,r0=150):   # over the front, down behind it, and gone.  d: seconds since it got there
    u=d/.17;y=505+230*u*u
    if u<1.15:c.save();c.clipRect(skia.Rect.MakeXYWH(-400,-400,2700,997));sck(c,x,y,sz*(1-.18*min(1,u)),r0+60*u,col);c.restore()
    if .10<d<.55:v=(d-.10)/.45;[c.drawCircle(x+q*(26+70*v),592-34*v,13*(1-v)+2,Pt('FFFFFF',.8*(1-v),0,3)) for q in(-1.3,-.5,.5,1.3)]
def a12b(c,t):   # in, in, in
    for j,(dx,col) in enumerate(((-.16,'F6F3FA'),(.12,'F0668E'),(-.02,'4AC0D8'),(.20,'F6C445'),(-.22,'7AD07A'))):
        d=t-.06-.24*j;X=960+dx*420
        if 0<=d<.20:u=d/.20;sck(c,X+(1-u)*300*(-1)**j,505-430*(1-u),1.05+.5*(1-u),150-400*(1-u),col)
        elif d>=.20:indrawer(c,X,d-.20,col)
def inroom(c,f):   # only what the window lets you see
    a=at('N',wx-.56,Yb,wz+.56);b=at('N',wx+.56,Yb,wz-.56);c.save();c.clipRect(skia.Rect.MakeLTRB(a[0],a[1],b[0],b[1]));f();c.restore()
def a13(c,t):   # he comes up the stairs for this
    X,Y,s=at('N',wx-.34,4.0,wz-1.72);inroom(c,lambda:dad.draw(c,X+K([(0,-260),(.12,0)],t,.16),Y,1.74*s*1.02,turn=.4,lid=.6,mouth='smirk',look=(.8,-.4),rh=(.22,.62),rk='flat',re=-1,shadow=0))
def a13b(c,t):
    X,Y,s=at('M',wx-.34,4.0,wz-1.72);inroom(c,lambda:dad.draw(c,X,Y,1.74*s*1.02,turn=.3 if t<.45 else 0,lid=.6 if t<.45 else .75,mouth='smirk',look=(.6,-.4) if t<.45 else (0,-.2),rh=(.20,.56) if t<.45 else (.10,.40),rk='flat',re=-1,shadow=0));word(c,'THUNK',1330,420,130,'F6C445',t-.02,8,.6)
def a14(c,t):dad.draw(c,960,1980,1720,turn=0,lid=K([(0,.5),(.1,1.)],t),brow=K([(0,0),(.1,1.)],t),mouth=cue('ohno',.10,t,-.2,'flat'),lh=(-.22,.70),rh=(.22,.70),lk='flat',rk='flat',la=80,ra=100,le=1,re=-1,tilt=0,shadow=0)
def a15(c,t):   # first sock: the knob
    X,Y,s=at('M',wx+.2,4.06,wz-.21);T=.62
    if t<T:u=t/T;x,y=fly((200,1300),(X,Y),u,520);sck(c,x,y,1.15,t*1000)
    else:d=t-T;[c.drawLine(X+math.cos(a)*50,Y-math.sin(a)*50,X+math.cos(a)*(50+110*min(1,d/.08)),Y-math.sin(a)*(50+110*min(1,d/.08)),Pt('FFFFFF',max(0,1-d/.35),16)) for a in np.linspace(0,2*math.pi,9)];sck(c,X+60*d,Y+900*d*d,1.15,d*300);word(c,'PING!',X+260,Y-170,120,'F6C445',d,8,.7)
def a15b(c,t):   # second sock: the drawer
    T=.55
    if t<T:u=t/T;x,y=fly((1750,1300),(960,505),u,620);sck(c,x,y,1.05+.9*(1-u),150-900*(1-u),'F0668E')
    else:d=t-T;indrawer(c,960,d,'F0668E');[star(c,960+math.cos(a+t)*230,560+math.sin(a+t)*110,(10+34*abs(math.sin(t*7+a*3)))*min(1,max(0,d-.14)*6)) for a in np.arange(6)*1.05]
def a16(c,t):dad.draw(c,960,1980,1720,turn=.1,lid=.7,mouth=cue('hm',.10,t,.2,'smirk'),brow=K([(0,0),(.1,.7)],t),look=(.2,.6),tilt=K([(0,0),(.1,-6)],t),lh=(-.06,.55),rh=(.09,.55),lk='fist',rk='fist',shadow=0)
# ---------------------------------------------------------------- hide and seek
def brolly(c,x,y,s,col='E2463E'):
    c.drawLine(x,y,x,y-.92*s,Pt(LN,1,.05*s));p=skia.Path();p.moveTo(x-.85*s,y-.72*s);p.cubicTo(x-.8*s,y-1.45*s,x+.8*s,y-1.45*s,x+.85*s,y-.72*s);[p.quadTo(x+(.85-.425*j-.21)*s,y-.86*s,x+(.85-.425*(j+1))*s,y-.72*s) for j in range(4)];p.close();c.drawPath(p,Pt(col));c.save();c.clipPath(p,doAntiAlias=True);[c.drawPath((lambda q:(q.moveTo(x,y-1.3*s),q.lineTo(x+(-.85+.425*j)*s,y-.6*s),q.lineTo(x+(-.85+.425*(j+1))*s,y-.6*s),q.close(),q)[-1])(skia.Path()),Pt('F6F0E4')) for j in(1,3)];c.restore();c.drawPath(p,Pt(LN,1,.045*s));c.drawLine(x,y-1.26*s,x,y-1.38*s,Pt(LN,1,.05*s))
def b1(c,t):   # rain
    X,Y,s=at('W',Xw,-2.6);x=300+t*430;H_=1.74*s*1.25;w=gait((x-300)/H_+.1,1,1);w['lean']=6;dad.draw(c,x,Y,H_,**{**w,'rh':(.15,.62),'rk':'fist','re':-1,'rtop':1});p=[*dad.P((.15,.64))];c.drawLine(p[0],p[1]+30,p[0],p[1]-190,Pt(LN,1,15));brolly(c,p[0],p[1]-110,330);H2=1.2*s*1.25;w=gait((x-300)/H2+.4,1,1,age='small');rk_.draw(c,x-230,Y+20,H2,**{**w,'lid':'happy','mouth':'smile'});rain(c,t)
    for i in range(10):u=(t*3+i*.37)%1;q=(i*233)%1900;c.drawOval(skia.Rect.MakeXYWH(q-40*u,Y+30+(i%4)*24-8*u,80*u,16*u),Pt('E8F4FC',.7*(1-u),4))
def cshape(c,x,y,s,col,k=0,peek=0):   # one coat on the rail, big and near
    c.drawLine(x,y-.05*s,x,y-.16*s,Pt('8A8AA0',1,.02*s));p=skia.Path();p.moveTo(x-.10*s,y);p.quadTo(x-.30*s,y+.02*s,x-.33*s,y+.20*s);p.lineTo(x-.37*s,y+.86*s);p.lineTo(x-.24*s,y+.88*s);p.lineTo(x-.23*s,y+.44*s);p.lineTo(x-.27*s,y+1.25*s);p.quadTo(x,y+1.31*s,x+.27*s,y+1.25*s);p.lineTo(x+.23*s,y+.44*s);p.lineTo(x+.24*s,y+.88*s);p.lineTo(x+.37*s,y+.86*s);p.lineTo(x+.33*s,y+.20*s);p.quadTo(x+.30*s,y+.02*s,x+.10*s,y);p.close()
    q=Pt(col);q.setPathEffect(skia.CornerPathEffect.Make(.05*s));c.drawPath(p,q);c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(p,Pt(mix(col,'14066A',.5),.55,.14*s,.05*s));c.drawLine(x-.20*s,y+.16*s,x-.24*s,y+.42*s,Pt('FFFFFF',.55,.022*s));c.restore();q=Pt(LN,1,.018*s);q.setPathEffect(skia.CornerPathEffect.Make(.05*s));c.drawPath(p,q);c.drawLine(x,y+.10*s,x,y+1.26*s,Pt(LN,.8,.010*s));[c.drawCircle(x+.045*s,y+(.30+.20*j)*s,.018*s,Pt('FBF4E6')) for j in range(4)];p=skia.Path();p.moveTo(x-.10*s,y);p.lineTo(x,y+.14*s);p.lineTo(x+.10*s,y);p.lineTo(x+.05*s,y-.03*s);p.lineTo(x-.05*s,y-.03*s);p.close();c.drawPath(p,Pt(mix(col,'14066A',.35)));c.drawPath(p,Pt(LN,1,.014*s))
COL_=('E2463E','F2B632','3E78C8','3FA06A','8A5AC0','F08AA8','E8783A','2F9AA8')
def b2(c,t):   # counting
    x=560+t*1150;ink_=rk_;H2=560;w=gait((x-560)/H2+.2,1,1,age='small');rk_.draw(c,x,900,H2,**{**w,'lid':1.,'mouth':'smile'}) if x<1900 else 0;dad.draw(c,420,1180,1050,turn=.1,lid=.02,mouth='smile',lh=(-.05,.78),rh=(.05,.78),lk='flat',rk='flat',la=80,ra=100,ltop=1,rtop=1,le=-1,re=1,shadow=0)
    for j,s_ in enumerate(('1','2','3')):word(c,s_,700+150*j,300-40*j,150,('F6C445','4AC0D8','F0668E')[j],t-.10-.28*j,-8+8*j,1.2)
def rail(c,t,op,hide,y=150,s=700,jig=0):
    c.drawLine(-50,y-118,2000,y-118,Pt(LN,1,34));c.drawLine(-50,y-118,2000,y-118,Pt('D9A03E',1,22));hide()
    for j in range(8):x=140+235*j;d=x-960;off=(1 if d>0 else -1)*op*max(0,260-abs(d)*.35) if op else 0;cshape(c,x+off,y+(6*math.sin(t*20+j) if jig else 0),s,COL_[j%8])
def b3(c,t):   # in the coats
    op=K([(0,0),(.55,1.)],t,.16);def_=lambda:rk_.draw(c,960,1330,1050,turn=0,lid=1.,eye=1.1,brow=1.,mouth='dot' if t>.55 else 'smile',shadow=0) if t>.5 else None;rail(c,t,op,def_)
    if t>.40:h_=min(1,(t-.40)/.15);dad.draw(c,1640-60*h_,1700,1350,turn=-.5,lid=.7,mouth='smile',look=(-.8,-.2),lh=(-.28,.62),lk='flat',le=1,ltop=1,shadow=0)
def b4(c,t):   # in the changing room
    X,Y,s=at('C',1.92,3.3);q=[at('C',x,3.0,z) for x,z in((1.42,2.16),(2.38,.05))];c.save();c.clipRect(skia.Rect.MakeLTRB(q[0][0],q[0][1],q[1][0],q[1][1]+20));rk_.draw(c,X,Y,1.2*s,turn=0,lid=K([(0,.02),(.62,1.)],t),brow=1.,mouth=St([(0,'smile'),(.62,'wob')],t),lh=(-.05,.62),rh=(.05,.62) ,lk='flat',rk='flat',shadow=0) if t<.62 else rk_.draw(c,X,Y,1.2*s,turn=.2,lid=1.,eye=1.1,brow=1.,mouth='dot',look=(.6,.9),shadow=0);c.restore()
    if t>.45:u=K([(.45,0),(.46,1)],t,.16);D=at('C',3.0,3.6,0);c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,1920,at('C',3.0,3.0,2.20)[1]));dad.draw(c,at('C',2.75,3.5)[0],at('C',2.9,3.5,1.02-.0)[1]+(1-u)*300,1.74*s,turn=-.4,lid=.7,mouth='smile',look=(-.6,-.9),shadow=0);c.restore();[c.drawRoundRect(skia.Rect.MakeXYWH(at('C',2.75+.24*q_h,3,2.2)[0]-22,at('C',2.9,3,2.2)[1]-20+(1-u)*200,44,44),20,20,Pt(SK)) or c.drawRoundRect(skia.Rect.MakeXYWH(at('C',2.75+.24*q_h,3,2.2)[0]-22,at('C',2.9,3,2.2)[1]-20+(1-u)*200,44,44),20,20,Pt(LN,1,6)) for q_h in(-1,1)] if u>.9 else 0
def b5(c,t):   # a different coat
    b=.02*math.sin(t*5);f=t>.95;s=900;c.save();c.rotate(1.5*math.sin(t*30)*(t>.9 and t<1.1),960,500);cshape(c,960,230,s,'2F9AA8');E=[(960+q*72,330) for q in(-1,1)];p=skia.Path();p.addOval(skia.Rect.MakeXYWH(960-150,262,300,130));c.drawPath(p,Pt('140A30'));c.drawPath(p,Pt(LN,1,14))
    for x,y in E:bl_=.12 if .30<t<.42 else 1;c.drawOval(skia.Rect.MakeXYWH(x-34,y-42*bl_,68,84*bl_),Pt('FFFFFF'));c.drawOval(skia.Rect.MakeXYWH(x-18+(12*math.sin(t*4) if not f else 10),y-26*bl_,38,54*bl_),Pt('8A4FF0'));c.drawCircle(x-6+(12*math.sin(t*4) if not f else 10),y-12*bl_,8,Pt('FFFFFF'))
    c.restore()
    if t>.70:u=K([(.70,0),(.71,1)],t,.2);dad.draw(c,1720-120*u,1700,1350,turn=-.5,lid=.6,mouth='smirk',look=(-.8,-.1),lh=(-.30,.66),lk='point',la=172,le=1,ltop=1,shadow=0)
def b6(c,t):rk_.draw(c,960,1760,1400,turn=.3,lid=.9,ang=16,mouth=cue('how',.06,t,-.5,'flat'),look=(.6,.4),brow=0,tilt=K([(0,0),(.1,-6),(.9,5)],t),lh=(-.22,.62),rh=(.22,.62),lk='open',rk='open',la=115,ra=65,le=1,re=-1,shadow=0)
def b7(c,t):dad.draw(c,960,1980,1720,turn=-.3,lid=.6,mouth=cue('keep',.10,t,.2,'smirk'),look=(-.5,-.3),brow=.2,tilt=K([(0,0),(.1,5)],t),lh=(-.05,.55),rh=(.08,.55),lk='fist',rk='fist',shadow=0)
def b8(c,t):   # Duke thinks about it too
    X,Y,s=at('K',-.5,-.2);DX,_,_=at('K',.75,-.2);duke.sit(c,DX,Y,.92*s,t=t,lid=.6,ang=2,look=(.2,.9),tilt=K([(0,0),(.9,-7)],t),hat=1);ink.draw(c,X,Y,1.12*s*1.05,sit=0,turn=.2,lid=.7,mouth='flat',look=(.4,.8),rh=(.06,.56),rk='fist',re=1,rtop=1,tilt=K([(0,0),(.9,7)],t));d=int(min(6,t/.26));[(rr(c,560+118*j,70,96,96,14,'FBF7FF',7,0),c.drawString('MTWTFSS'[j],590+118*j,140,skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),56),Pt('E2263C' if j>4 else LN)),tick_(c,575+118*j,125,46,1.) if j<=d else 0) for j in range(7)]
def manq(c,P,x,y,H_,**k):P.draw(c,x,y,H_,blank=1,shadow=0,**k)
mA=Pup(**dict(TESS,hair=None,ears=0,topc='E2463E',top='blazer',tie='F6C445'));mB=Pup(**dict(LULU,hair=None,ears=0,topc='F6D04A',top='cardi',legc='E8783A'))
def display(c,t,still=1,xi=0.,**k):
    X,Y,s=at('W',Xw-1.35,.85,.70);manq(c,mA,X,Y,1.45*s,lh=(-.22,.62),lk='flat',la=140,le=1,rh=(.17,.36));X,Y,s=at('W',Xw+1.35,.85,.70);manq(c,mB,X,Y,1.45*s,lh=(-.17,.36),rh=(.24,.58),rk='flat',ra=20,re=-1);X,Y,s=at('W',Xw+xi,.85,.70);k={**dict(turn=0,lid=1.,mouth='flat',rh=(.27,.62),rk='flat',ra=8,re=-1,lh=(-.17,.34),bob=0),**k};rk_.draw(c,X,Y,1.42*s,shadow=0,**k)
    a,b=at('W',Xw-2.3,0,2.65),at('W',Xw+2.3,0,.69);c.save();c.clipRect(skia.Rect.MakeLTRB(a[0],a[1],b[0],b[1]));[c.drawLine(a[0]+w_*(b[0]-a[0]),b[1]+30,a[0]+(w_+.18)*(b[0]-a[0]),a[1]-30,Pt('FFFFFF',.16,q)) for w_,q in((.08,70),(.17,24),(.70,46))];c.restore()
def b9(c,t):   # he climbs in
    x=K([(0,-2.3),(.02,0)],t,.50) if 0 else -1.0+min(1,t/.75)*1.0;w=gait(min(1,t/.75)*.8,1,age='small') if t<.75 else {};display(c,t,xi=x,**({**w,'turn':.6} if t<.75 else {}))
def b10(c,t):display(c,t,lid=1. if not 1.2<t<1.3 else 1.)
def b11(c,t):   # four times
    display(c,t);d=.60;k=int(t/d);u=(t%d)/d;sd=1 if k%2==0 else -1;X0,Y,s=at('W',Xw,-1.6);H_=1.74*s*1.05;x=X0-sd*(1150-2300*u);w=gait(u*2300/H_*.9+.1,sd,1 if k>1 else 0);w['lean']=(4,4,9,12)[min(k,3)];ex=[{},dict(rh=(.13*sd,.80),rk='flat',re=-sd,rtop=1),dict(brow=1.,lid=1.),dict(brow=1.2,lid=1.,mouth='wob',sweat=((-.7,.5),(.2,.8)))][min(k,3)];w.update(ex);dad.draw(c,x,Y,H_,**w);word(c,f'{min(k,3)+1}',X0+600,330,190,('F6C445','4AC0D8','F0668E','E2263C')[min(k,3)],t-k*d,6,.7)
def b12(c,t):   # how much is this one
    rk_.draw(c,760,1560,1250,turn=0,lid=1.,mouth='flat',look=(K([(0,0),(1.05,.9)],t,.1),0),rh=(.27,.62),rk='flat',ra=6,re=-1,lh=(-.17,.34),shadow=0,sweat=((-.62,.55),) if t>1.05 else ());ldy.draw(c,1420,1900,1500,turn=-.5,lid=K([(0,.6),(.9,1.)],t),mouth=K([(0,0)],t) if 0 else St([(0,'smile'),(.9,'flat')],t),look=(-.8,-.5),brow=.6,lh=(-.30,.60),lk='flat',la=170,le=1,ltop=1,rh=(.10,.52),tilt=K([(0,0),(.4,6),(.9,-6)],t),shadow=0);q=[*rk_.P((.20,.42))];c.save();c.translate(q[0]+30,q[1]+40);c.rotate(10*math.sin(t*6));c.drawLine(0,-40,0,0,Pt(LN,1,6));rr(c,-62,0,124,86,12,'FBF7F0',8,0);f=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),50);c.drawString('£12',-46,60,f,Pt('E2263C'));c.restore()
def b13(c,t):   # not in there either
    op=.8*abs(math.sin(t*9));rail(c,t,0,lambda:None,jig=1);x=960+430*math.sin(t*5.2);dad.draw(c,x,1500,1200,turn=.6*math.cos(t*5.2),lid=1.,brow=1.,mouth='wob',sweat=((-.72,.5),(.74,.35)),lh=(-.30,.72),rh=(.30,.72),lk='open',rk='open',la=110,ra=70,le=1,re=-1,shadow=0,tilt=6*math.cos(t*5.2))
def b13b(c,t):dad.draw(c,960,1980,1720,turn=0,lid=K([(0,1.),(.8,.5)],t),brow=K([(0,1.),(.8,.4)],t),mouth='wob' if t<.8 else 'flat',look=(K([(0,-.9),(.35,.9),(.8,0)],t,.1),0),sweat=((-.72,.5),(.74,.35)),tilt=K([(0,0),(.8,5)],t),shadow=0)
def b14(c,t):
    if t>1.05:u=K([(1.05,0),(1.06,1)],t,.22);rk_.draw(c,1500,1900-470*u,1150,turn=-.5,lid=.7,mouth='smirk',look=(-.8,.3),shadow=0)
    dad.draw(c,740,1980,1720,turn=0,lid=K([(0,.4),(.75,.55)],t),mouth=cue('giveup',.08,t,-.5,'flat'),brow=.5,tilt=K([(0,0),(.1,-5),(.75,5)],t),lh=(-.24,.62),rh=(.24,.62) if t<1.1 else (.17,.44),lk='open',rk='open' if t<1.1 else 'relax',la=115,ra=65 if t<1.1 else None,le=1,re=-1,shadow=0)
def b15(c,t):
    J=t-.62;dad.draw(c,740,1980-(260*math.sin(min(1,J/.34)*math.pi) if J>0 else 0),1720,turn=0 if J<0 else .3,lid=.5 if J<0 else 1.,eye=1. if J<0 else 1.2,brow=0 if J<0 else 1.3,mouth='flat' if J<0 else (1.,1.1,-.5),lh=(-.17,.44) if J<0 else (-.30,.84),rh=(.17,.44) if J<0 else (.30,.84),lk='relax' if J<0 else 'open',rk='relax' if J<0 else 'open',la=None if J<0 else 115,ra=None if J<0 else 65,shadow=0);rk_.draw(c,1500,1430,1150,turn=-.5,lid=.7,mouth=cue('found',.06,t,.4,'smirk'),look=(-.8,.3),shadow=0)
def b16(c,t):   # the list
    c.save();c.rotate(-3,960,540);rr(c,420,-60,1100,1300,40,'E2463E',14);rr(c,500,0,980,1300,20,'FFF8E8',9,0);[c.drawLine(540,330+j*150,1440,330+j*150,Pt('9CC4E8',1,5)) for j in range(6)];[rr(c,470,60+j*150,70,34,17,'C9C2CC',6,0) for j in range(7)];f2=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()),66);f2.setSkewX(-.16);c.drawString("THE LIST",790,170,skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),84),Pt('E2263C'));[c.drawString(s_,570,312+j*150,f2,Pt('2A1A78')) for j,s_ in enumerate(("1. Bubble wrap","2. Socks","3. One angry dog","4. Hide and seek","5. A very small gap"))];tick_(c,1220,270,66,1);tick_(c,1290,570,66,1);tick_(c,960,420,66,(t-.10)/.24);tick_(c,1270,720,66,(t-.48)/.24);u=(t-.92)/.3
    if u>0:c.drawOval(skia.Rect.MakeXYWH(540,836,810,120),Pt('E2263C',min(1,u*3),11))
    c.restore();tip=St([(0,(960,440)),(.34,(1040,350)),(.46,(1270,740)),(.72,(1350,650)),(.90,(1340,880))],t);x,y=tip;x+=30*math.sin(t*20)*(t>.92);c.save();c.translate(x,y+4);c.drawLine(12,10,270,215,Pt(LN,1,60));c.drawLine(42,33,270,215,Pt('F6C445',1,40));c.drawLine(12,10,40,32,Pt('F2D6B0',1,34));z=Pup(**DAD);z.c=c;z.k=1500;z.org=V(0,0);z.lw=11;z.a=dict(z.a,hand=.125);sl=skia.Path();sl.moveTo(400,330);sl.lineTo(1300,960);c.drawPath(sl,Pt(LN,1,330));c.drawPath(sl,Pt('B98444',1,306));z.hand((.172,-.150),(-.66,.46),'fist',-1);c.restore()
SHAKE.update(a8=lambda t:(0,0),b15=lambda t:((14*math.exp(-(t-.62)*7)*math.sin(t*80),0) if t>.62 else (0,0)))
SH=[(a1,R25(q_['wash']+.12),'B',(1.05,960,560),(1.10,1000,570),0,0),(a2,R25(q_['up']+.12),'N',(1.,960,540),(1.24,960,560),0,0),(a3,R25(q_['down']+.20),*Z('B',1.6,1.66,1200,760,8)),(a4,R25(q_['back']+.18),*Z('B',1.8,1.88,1300,700,10)),(a5,R25(q_['thru']+.14),*Z('B',1.8,1.88,500,560,10)),(a6,R25(q_['open']+.18),*Z('B',1.8,1.88,1300,700,10)),(a7,R25(q_['gut']+.10),'G',(1.,960,540),(1.08,1000,520),0,0),(a8,R25(q_['pig']+.24),'G',(1.05,960,520),(1.16,1020,440),0,0),(a9,R25(q_['onmum']+.12),'B',(1.75,760,770),(1.86,760,760),0,0),(a10,1.24,*Z('B',2.0,2.1,600,640,10)),(a11,.64,*Z('B',1.6,1.66,1200,760,8)),
(a12,1.72,'B',(1.0,960,540),(1.08,1000,520),0,0),(a12b,R25(q_['aug']+.16-1.72),'N',(1.10,960,560),(1.24,960,590),0,0),(a13,.62,'N',(1.10,960,560),(1.14,960,570),0,0),(a13b,R25(q_['shuts']+.14-.62),'M',(1.14,960,570),(1.20,960,580),0,0),(a14,R25(q_['ohno']+.20),*Z('B',1.8,1.88,1300,700,10)),(a15,R25(q_['first']-.40),'M',(1.05,960,560),(1.16,1000,560),0,0),(a15b,R25(.36+.62+q_['fill']+.12),'N',(1.12,960,560),(1.26,960,590),0,0),(a16,.80,*Z('B',1.8,1.88,1300,700,10)),
(b1,R25(q_['rains']+.12),'W_R',(1.0,960,560),(1.05,1000,570),0,0),(b2,1.12,'S',(1.,960,540),(1.05,980,540),0,0),(b3,R25(q_['coats']+.16),*Z('S',1.6,1.7,900,560,9)),(b4,R25(q_['chang']+.16),'C',(1.30,1010,480),(1.42,1040,440),0,0),(b5,R25(q_['diff']+.12),*Z('S',1.6,1.7,1000,560,9)),(b6,R25(q_['how']+.12),*Z('S',1.7,1.78,700,560,10)),(b7,R25(q_['keep']+.26),*Z('S',1.7,1.78,1200,560,10)),(b8,R25(q_['week']+.14),'K',(1.40,900,640),(1.46,900,630),0,0),
(b9,R25(q_['stop']+.14),'W',(1.36,960,590),(1.42,960,590),0,0),(b10,R25(q_['wind']+.10),'W',(1.42,960,590),(1.78,960,600),0,0),(b11,2.40,'W',(1.20,960,590),(1.22,960,590),0,0),(b12,R25(q_['lady']+.18),*Z('W',1.8,1.88,960,560,9)),(b13,R25(q_['say1']+.06),*Z('S',1.6,1.7,900,560,9)),(b13b,R25(q_['say2']+.16),*Z('C',1.7,1.8,1200,480,10)),(b14,R25(q_['giveup']+.26),*Z('C',1.8,1.84,1200,480,10)),(b15,1.12,*Z('C',1.84,1.9,1200,480,10)),(b16,1.44,*Z('S',1.6,1.66,500,400,16))]
if __name__=='__main__':stage_main('c3')
