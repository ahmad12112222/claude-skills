"""DAD NINJA, clip four: the gap in the window, and school.   fourth.py - [shot.frame,..] | smoke | run"""
n4=lambda a,b:('nar4',a,b);d4_=lambda a,b:('dad3',a,b);i4=lambda a,b:('ink3',a,b)
CUE_T=dict(fri=n4(.03,2.69),every=n4(4.68,5.27),single=n4(6.47,7.05),friday=n4(7.89,8.23),ah=d4_(13.98,14.42),small=d4_(15.65,17.61),gap=i4(7.74,10.04),bel=d4_(18.75,20.59),arm=n4(9.76,11.56),stuck=n4(12.90,14.68),imst=i4(11.16,11.80),hours=n4(15.75,17.17),sand=d4_(25.42,25.89),know=('mum3',2.15,3.33),no=d4_(21.56,21.92),spring=n4(18.35,21.16),ohn=d4_(23.12,24.06),keys=i4(13.14,13.78),prob=n4(21.88,23.86),school=n4(25.11,27.49),inku=('fox',.10,.59),absent=('fox',2.93,3.97),here=i4(14.94,15.59),shame=('fox',5.21,7.91),days=n4(28.31,30.99),front=n4(31.83,32.62),photo=n4(33.58,35.05),smile=('holt',.09,1.38),six=n4(35.85,37.65),bec=n4(38.33,39.96),behind=n4(40.50,41.74),who=('holt',3.10,4.16),row=n4(42.62,44.22),nobody=n4(45.06,46.23),omari=n4(47.07,47.99),none=('omari',.10,1.76),dadq=('omari',2.97,3.93),paper=i4(16.59,17.32),lampq=('omari',5.40,6.98))
PLT=dict(A='r7/A',Z='r7/Z',T='r9/T',D='r9/D',O='r9/O');ALT=dict(A='dp/A',Z='dp/Z',T='op/T',D='op/D',O='op/O');GAM=dict(T=1.40,D=1.45,O=1.05)
Xo=40.
CAMS_=dict(A=((1.0,-5.4,1.30),(1.0,1.2,1.02),28),Z=((1.72,-2.25,1.22),(1.72,.6,1.08),38),T=((.35,-1.45,1.28),(-.35,3.5,1.38),27),D=((.25,3.25,1.62),(0,-1.4,.86),24),O=((Xo,-6.2,1.55),(Xo,2.0,1.62),30))
exec(open('stage.py').read())
from lamp import shade as _shade,head_px as _hpx,LAMP as _LAMP
ink=Pup(**dict(INKH,age='kid',topc='7A4AE0',cord='F6C445',legc='2A2A5E'));bk=Pup(**dict(INKU,age='kid',topc='2F9A78',logo='F6E84A'));fox=Pup(**FOX);holt=Pup(**HOLT);oma=Pup(**OMARI);omaG=Pup(**OMARI);holtG=Pup(**HOLT);inkG=Pup(**dict(INKH,age='kid',topc='7A4AE0',cord='F6C445',legc='2A2A5E'));dcoat=Pup(**dict(DAD,topc='8A5A3A',scarf=1))
KIDS_={k:Pup(**v) for k,v in dict(WREN=WREN,TESS=TESS,AYA=AYA,FINN=FINN,JUN=JUN,ROSA=ROSA,ZED=ZED,KIT=KIT,LULU=LULU,SUKI=SUKI).items()}
Yc=-.18   # just this side of the car
def ring(c,x,y,s,t):   # a bunch of keys
    c.save();c.translate(x,y);c.rotate(14*math.sin(t*13));c.drawCircle(0,0,.20*s,Pt(LN,1,.13*s));c.drawCircle(0,0,.20*s,Pt('D8DCE8',1,.07*s))
    for a,col in((-24,'F6C445'),(8,'C8D0E0'),(34,'F08A5A')):
        c.save();c.rotate(a);p=skia.Path();p.addCircle(0,.42*s,.15*s);p.addRect(skia.Rect.MakeXYWH(-.045*s,.5*s,.09*s,.46*s));p.addRect(skia.Rect.MakeXYWH(.02*s,.74*s,.12*s,.06*s));p.addRect(skia.Rect.MakeXYWH(.02*s,.86*s,.10*s,.06*s));c.drawPath(p,Pt(LN,1,.07*s));c.drawPath(p,Pt(col));c.drawCircle(0,.42*s,.05*s,Pt(LN));c.restore()
    c.restore()
def gapw(c,cm='A',o=.055):   # the front window, down by about a letterbox
    a=at(cm,1.7-.165,-.06,1.262);b=at(cm,1.7+.30,-.06,1.262-o);r=skia.Rect.MakeLTRB(a[0],a[1],b[0],b[1]);c.drawRoundRect(r,5,5,Pt('08041C'));c.drawRoundRect(r,5,5,Pt(LN,1,4 if cm=='A' else 8));return ((a[0]+b[0])/2,(a[1]+b[1])/2,b[0]-a[0])
def keysin(c,cm='A'):x,y,_=at(cm,1.92,-.06,1.06);ring(c,x,y-10,46 if cm=='A' else 96,0)
# ---------------------------------------------------------------- every Friday
def pat(c,x,y,H_,t,P=dad,**k):   # where are they, where are they
    q=int(t*7)%4;L=((-.10,.52),(.12,.52));S_=((-.13,.38),(.13,.38));l,r=(L[0],S_[1]) if q%2 else (S_[0],L[1]);P.draw(c,x,y,H_,**{**dict(turn=.1,lid=1.,brow=.8,mouth='dot',lh=l,rh=r,lk='flat',rk='flat',tilt=4*math.sin(t*14)),**k})
def k1(c,t):
    X,Y,s=at('A',1.62,Yc);H_=1.74*s;gapw(c);keysin(c)
    if t<.95:u=t/.95;x=X-150+0*u;dad.draw(c,x+260-260*min(1,t/.9),Y+30,H_,**{**gait(min(t,.9)*.9,-1),'lid':'happy','mouth':'smile'})
    elif t<1.75:pat(c,X-150,Y+30,H_,t)
    else:dad.draw(c,X-150,Y+30,H_,turn=.6,lid=1.,mouth='dot',brow=1.,look=(.9,0),tilt=K([(1.75,0),(1.80,7)],t),lh=(-.13,.38),rh=(.13,.38),lk='flat',rk='flat')
def k2(c,t):dad.draw(c,960,1980,1720,turn=.2,lid=K([(0,1.),(.40,.4)],t),mouth=cue('ah',.06,t,-.3,'flat'),brow=K([(0,.8),(.4,.1)],t),look=(.7,.1),shadow=0)
def k3a(c,t):X,Y,s=at('A',1.62,Yc);gapw(c);keysin(c);pat(c,X-150,Y+30,1.74*s,t,lid=1.);rain(c,t+3)
def snow(c,t):r=np.random.default_rng(6);[c.drawCircle(r.uniform(0,1920)+30*math.sin(t*3+i),((r.random()+t*.42)%1.05)*1130-30,r.uniform(5,12),Pt('FFFFFF',.95)) for i in range(90)]
def k3b(c,t):X,Y,s=at('A',1.62,Yc);gapw(c);keysin(c);pat(c,X-150,Y+30,1.74*s,t,lid=.7);f=dad.P;p=skia.Path();a,b,d,e=f((-.085,.755)),f((.085,.755)),f((.095,.70)),f((-.095,.70));p.addPoly([a,b,d,e],True);c.drawPath(p,Pt('E2263C'));c.drawPath(p,Pt(LN,1,5));snow(c,t)
def k3c(c,t):X,Y,s=at('A',1.62,Yc);gapw(c);keysin(c);pat(c,X-150,Y+30,1.74*s,t,lid=.35,brow=0,mouth='flat');[c.drawCircle(300+((i*197)%1500)+40*math.sin(t*4+i),200+((i*311)%600)+30*math.sin(t*3+i*2),9,Pt('F6C445')) for i in range(0)]
def k4(c,t):   # you are small
    ink.draw(c,620,1500,1020,turn=.4,lid=.7,mouth='flat',look=(.5,.5),shadow=0);u=t>.80;dad.draw(c,1280,1800,1450,turn=-.3 if not u else .3,lid=.7,mouth=cue('small',.06,t,.2,'smile'),look=(-.5,-.4) if not u else (.7,0),brow=.4,tilt=K([(0,0),(.1,5),(.8,-5)],t),rh=K([(0,(.17,.44)),(.8,(.31,.70))],t,.2),rk='point' if u else 'relax',ra=8 if u else None,re=-1,shadow=0)
def k5(c,t):x,y,w=gapw(c,'Z',.05);keysin(c,'Z');[star(c,x+q*w*.5,y,20+34*abs(math.sin(t*7+q))) for q in(-1,1)];c.drawLine(x-w*.62,y-46,x-w*.62,y+46,Pt('FFFFFF',1,8)) if 0 else 0
def k6(c,t):ink.draw(c,930,1730,1380,turn=.3,lid=.5,mouth=cue('gap',.06,t,-.3,'flat'),look=(.6,.3) if t<1.5 else (-.2,.4),brow=K([(0,.2),(1.4,-.2)],t),tilt=K([(0,0),(.1,-5),(1.45,5)],t),rh=K([(0,(.16,.42)),(1.45,(.24,.64))],t,.2),rk='relax' if t<1.45 else 'open',re=-1,ra=None if t<1.45 else 62,shadow=0)
def k7(c,t):dad.draw(c,960,1990,1720,turn=-.25,lid=.6,mouth=cue('bel',.06,t,.4,'smile'),look=(-.4,-.4),brow=.5,tilt=K([(0,0),(.1,6),(1.2,-3)],t),lh=(-.05,.58),rh=K([(0,(.10,.56)),(1.05,(.25,.68))],t,.2),lk='flat',rk='flat' if t<1.05 else 'open',re=-1,shadow=0)
def k8(c,t):   # one arm
    x,y,w=gapw(c,'A',.06);keysin(c);X,Y,s=at('A',1.58,Yc-.05);H_=1.36*s;up=.02*math.sin(t*16);bk.draw(c,x-150,Y+36,H_,back=1,turn=0,rh=(.31,(Y+36-y)/H_+up*.3),rk='fist',re=1,rtop=0,lh=(-.20,.52),lk='flat',le=1,tilt=9+2*math.sin(t*10),bob=.01*abs(math.sin(t*9)))
    X2,Y2,_=at('A',3.18,Yc);dad.draw(c,X2,Y2+40,1.74*s,turn=-.5,lid=.8,mouth='smile',look=(-.8,-.2),lh=(-.05,.56),rh=(.08,.56),lk='fist',rk='fist')
def legsout(c,cm,t,kick=1.,H_=None):   # the half of him that did not fit
    x,y,w=gapw(c,cm,.10);_,_,s=at(cm,1.7,Yc);H_=H_ or 1.36*s;c.save();c.clipRect(skia.Rect.MakeXYWH(0,y,1920,1200));q=t*9;f=lambda o:(.045*o+.05*kick*math.sin(q+(0 if o>0 else 2.1)),.07+.05*kick*abs(math.sin(q+(0 if o>0 else 2.1))));bk.draw(c,x,y+.40*H_,H_,back=1,turn=0,shadow=0,lft=f(-1),rft=f(1),walk=1,lh=(-.02,.62),rh=(.02,.62));c.restore();r=skia.Rect.MakeXYWH(x-w/2,y-12,w,14);c.drawRoundRect(r,6,6,Pt('2A3348'));c.drawRoundRect(r,6,6,Pt(LN,1,4 if cm=='A' else 7));return x,y,s
def k9(c,t):
    x,y,s=legsout(c,'A',t);X2,Y2,_=at('A',3.18,Yc);dad.draw(c,X2,Y2+40,1.74*s,turn=-.5,lid=.7,mouth='flat',look=(-.8,-.1),brow=.6,lh=(-.05,.56),rh=(.05,.80),lk='fist',rk='fist',rtop=1,re=-1)
def k9b(c,t):x,y,s=legsout(c,'Z',t,.8 if t>.75 else .3);bub(c,x+330,y-190,'mmf',t) if 0 else 0
def moonsky(c,t):r=np.random.default_rng(9);[c.drawCircle(r.uniform(700,1900),r.uniform(0,230),r.uniform(2,5),Pt('FFF6D8',.5+.5*math.sin(t*4+i))) for i in range(16)]
def fold(c,x,y,s):[c.drawLine(*a,*b,Pt(col,1,w)) for w,col in((20,LN),(11,'8AA0C8')) for a,b in(((x-.22*s,y),(x+.20*s,y-.42*s)),((x+.22*s,y),(x-.20*s,y-.42*s)),((x-.24*s,y-.42*s),(x+.24*s,y-.42*s)))]
def sandw(c,x,y,s,r=0):c.save();c.translate(x,y);c.rotate(r);[rr(c,-s,yy,2*s,h_,s*.16,col,s*.07) for yy,h_,col in((-s*.62,s*.42,'E8B870'),(-s*.24,s*.16,'6CC04E'),(-s*.10,s*.16,'E2463E'),(s*.04,s*.14,'F6D84A'),(s*.16,s*.40,'E8B870'))];c.restore()
def k10(c,t):   # three hours
    x,y,s=legsout(c,'A',t,.12);X2,Y2,_=at('A',2.75,Yc-.25);rch=t>1.62;h_=K([(0,(-.10,.56)),(1.62,(-.30,.66))],t,.2);dad.draw(c,X2,Y2+40,1.74*s,turn=-.45,lid=.55,mouth=cue('sand',1.68,t,.2,'flat'),look=(-.7,.1),lh=h_,lk='flat',la=None if not rch else 172,le=1 if rch else -1,ltop=1,rh=(.10,.52),rk='fist',brow=.3);q=[*dad.P(h_)];sandw(c,q[0]-14,q[1]-16,36,-4)
def k11(c,t):   # Mum gets home
    x,y,s=legsout(c,'A',t,.1);X2,Y2,_=at('A',2.75,Yc-.25);d=t-1.42;dad.draw(c,X2,Y2+40,1.74*s,turn=K([(0,-.4),(.45,.5)],t),lid=.9,mouth=cue('no',1.46,t,0,'dot') if t>1.4 else 'dot',look=(.8,0) if t>.4 else (-.7,0),brow=.9,lh=(-.17,.42),rh=(.10,.52),tilt=K([(0,0),(1.46,4)],t));q=[*dad.P((-.17,.42))];sandw(c,q[0]-8,q[1]-6,32,-8)
    u=min(1,t/.40);X3,Y3,_=at('A',4.9-1.05*u,Yc-.3);w=gait(u*1.05/1.66+.1,-1) if t<.40 else dict(turn=-.5);mumO.draw(c,X3,Y3+50,1.66*s,**{**w,'lid':.45,'brow':0,'ang':10,'look':(-.8,0),'mouth':cue('know',.14,t,-.3,'flat')})
mumO=Pup(**MUM)
def k12(c,t):   # by spring
    X,Y,s=at('A',1.62,Yc);H_=1.74*s;xg,yg,w=gapw(c)
    if t<1.75:keysin(c)
    px=at('A',.55,Yc)[0];dad.draw(c,px,Y+30,H_,turn=.4,lid=.7 if t<1.2 else .8,mouth='flat',look=(.8,0),lh=(-.13,.42),rh=(.13,.42)) if t<1.3 else dad.draw(c,px,Y+30,H_,turn=.4,lid=.9,mouth=K([(0,0)],t) if 0 else 'dot',look=(.8,0),brow=.6,rh=(.22,.60),rk='flat',re=-1)
    B0=at('A',3.3,Yc);H2=1.36*s;gx,gy=xg,yg+2
    def letterbox(u,out=0):   # up, over, and down into the slot like a letter.  u: 0 on the ground .. 1 all the way in
        if u<.52:v=u/.52;v=v*v*(3-2*v);x,y=fly((B0[0],B0[1]+36-.5*H2),(gx,gy-.56*H2),v,150);rot_=(-188 if not out else 172)*v;clip=0
        else:v=(u-.52)/.48;x,y=gx,gy-.56*H2+1.16*H2*v**1.15;rot_=-180;clip=1
        c.save()
        if clip:c.clipRect(skia.Rect.MakeLTRB(-400,-400,2400,gy))
        c.rotate(rot_,x,y);f=.05*math.sin(t*40);ink.draw(c,x,y+.5*H2,H2,side=-1 if u<.52 else 0,turn=-.4 if u<.52 else 0,lid=.55,mouth='flat',lh=(-.045,1.02) if clip or u>.2 else (-.24,.80),rh=(.045,1.02) if clip or u>.2 else (-.16,.86),lk='flat',rk='flat',ltop=1,rtop=1,le=1,re=-1,lft=(-.03,.02+f*(clip)),rft=(.03,.02-f*(clip)),lfr=-50,rfr=-50,walk=1,shadow=0,tilt=0);c.restore()
        if clip:c.drawRoundRect(skia.Rect.MakeXYWH(gx-w/2,gy-4,w,9),4,4,Pt(LN))
    def dust(x,y,d):[c.drawCircle(x+q*(20+110*d),y-22*d*abs(q),16*(1-d)+3,Pt('FFFFFF',.8*(1-d),0,4)) for q in(-1.2,-.6,.6,1.2)] if 0<d<1 else 0
    if t<.34:ink.draw(c,B0[0],B0[1]+36,H2,turn=-.4,lid=.5,mouth='flat',look=(-.8,0))
    elif t<.50:q=(t-.34)/.16;ink.draw(c,B0[0],B0[1]+36,H2,side=-1,turn=-.5,lid=.5,mouth='flat',squash=.20*math.sin(q*math.pi*.6),lean=-16*q,lft=(.05,0),rft=(-.09,0),walk=1,lh=(.22,.46),rh=(.28,.50),lk='flat',rk='flat',bob=-.07*q)
    elif t<1.06:u=(t-.50)/.56;letterbox(u);dust(B0[0],B0[1]+30,(t-.50)/.35)
    elif t<1.72:   # and he is in there, going through the pockets
        q=(t-1.06)/.66;sx=gx+.34*w*math.sin(q*9);c.save();c.clipRect(skia.Rect.MakeLTRB(gx-w/2+10,gy+8,gx+w/2-10,gy+.34*s));c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.34,.12,.08,0,.05,.10,.36,.10,0,.09,.08,.14,.46,0,.16,0,0,0,1,0])));ink.draw(c,sx,gy+.98*H2+14*abs(math.sin(t*16)),H2,turn=.5*math.cos(q*9),lid=.6,mouth='flat',shadow=0,lh=(-.20,.66+.06*math.sin(t*22)),rh=(.20,.66-.06*math.sin(t*22)),lk='fist',rk='fist',ltop=1,rtop=1);c.restore();c.drawLine(gx-w*.30,gy+14,gx-w*.44,gy+.30*s,Pt('DDF2FF',.35,16));c.restore()
    elif t<2.20:u=1-(t-1.72)/.48;letterbox(u,1)
    else:
        d=t-2.20;ink.draw(c,B0[0],B0[1]+36,H2,turn=-.4,lid=.5,mouth='flat',look=(-.8,0),squash=K([(0,.20),(.05,0)],d,.16),rh=K([(0,(.20,.40)),(.12,(.20,.64))],d,.16),rk='fist',re=-1,rtop=1);q=[*ink.P(K([(0,(.20,.40)),(.12,(.20,.64))],d,.16))];ring(c,q[0]+2,q[1]-30,54,t);ink.hand(K([(0,(.20,.40)),(.12,(.20,.64))],d,.16),(0,1),'fist',-1);dust(B0[0],B0[1]+30,d/.35)
def k13(c,t):dad.draw(c,960,1980,1720,turn=.3,lid=K([(0,.9),(.62,1.)],t),mouth=cue('ohn',.06,t,-.3,'flat'),brow=K([(0,.4),(.62,1.)],t),look=(.5,0),shadow=0)
def k14(c,t):ink.draw(c,900,1730,1380,turn=.1,lid=.45,mouth=cue('keys',.08,t,-.2,'flat'),brow=-.2,rh=(.24,.74),rk='fist',re=-1,rtop=1,shadow=0);q=[*ink.P((.24,.76))];ring(c,q[0]+6,q[1]-10,230,t);ink.hand((.24,.74),(0,1),'fist',-1)
# ---------------------------------------------------------------- school
def s1(c,t):   # everybody goes in.  nobody notices who is with them
    for i,(k,x0,v,y) in enumerate((('FINN',-3.6,1.5,.4),('ROSA',-2.6,1.3,.2),('LULU',3.4,-1.4,.3),('ZED',2.3,-1.3,.1),('AYA',-4.8,1.5,-.1))):X,Y,s=at('O',Xo+x0+v*t,y);KIDS_[k].draw(c,X,Y,1.34*s,**{**gait(abs(v)*t/1.34+i*.3,1 if v>0 else -1,age='kid'),'lid':'happy' if i%2 else .9,'mouth':'smile'})
    X,Y,s=at('O',Xo-.2,-1.0);ink.draw(c,X,Y,1.36*s,turn=0,lid=.6,mouth='flat',tilt=0);X,Y,s=at('O',Xo-1.9+1.6*t,-1.9);KIDS_['KIT'].draw(c,X,Y,1.34*s,**{**gait(1.6*t/1.34,1,1,age='kid'),'lid':'happy','mouth':(.8,1.,.8)})
ROW=((-1.95,(('JUN',-1.75),('AYA',0),('KIT',1.75))),(-.45,(('WREN',-1.75),('ROSA',0),('FINN',1.75))),(1.05,(('LULU',-1.75),(None,0),('OMARI',1.75))))
def klass(c,t,up=0,look=None,extra=None,**k):   # nine desks, seen from the board
    r=np.random.default_rng(5)
    for y,rw in ROW:
        for n,x in rw:
            X,Y,s=at('D',x,y-.34,0);dz=at('D',x,y+.27,.645)[1] if 0 else at('D',x,y-.27,.65)[1];c.save();c.clipRect(skia.Rect.MakeXYWH(0,-400,1920,dz+400+4));P=ink if n is None else oma if n=='OMARI' else KIDS_[n];q=r.random()*6
            if n is None:P.draw(c,X,Y+.20*s,1.36*s,shadow=0,**{**dict(turn=0,lid=.7,mouth='flat'),**k})
            else:P.draw(c,X,Y+.20*s,1.34*s,shadow=0,turn=.25*math.sin(t*1.7+q),lid=bl(t,(.3+q*.2,),.9),mouth=('flat','smile','dot')[int(q)%3],look=look or (.5*math.sin(t*2+q),0),tilt=4*math.sin(t*2+q),brow=.3)
            c.restore()
    extra and extra()
def s2(c,t):klass(c,t)
def reg(c,P,x,y,s):   # the register
    c.save();c.translate(x,y);c.rotate(-8);rr(c,-.5*s,-.62*s,s,1.24*s,.05*s,'3E6AB8',.035*s);rr(c,-.42*s,-.54*s,.84*s,1.08*s,.03*s,'FBF7EC',.02*s,0);[c.drawLine(-.34*s,(-.38+.14*j)*s,.10*s,(-.38+.14*j)*s,Pt('8A9AC0',1,.022*s)) for j in range(6)];[c.drawLine(.22*s,(-.40+.14*j)*s,.32*s,(-.34+.14*j)*s,Pt('3FA06A' if j!=2 else 'E2263C',1,.03*s)) for j in range(6)];c.restore()
def s3(c,t):fox.draw(c,960,1960,1700,turn=-.1,lid=.8,mouth=cue('inku',.10,t,-.2,'flat'),look=(K([(0,-.7),(.5,.7)],t,.15),.1),brow=.6,tilt=K([(0,0),(.1,-5)],t),lh=(-.12,.50),lk='flat',le=-1,shadow=0);reg(c,fox,*fox.P((-.12,.44)),300);fox.hand((-.14,.40),(.6,1),'fist',1)
def s4(c,t):ink.draw(c,960,1700,1300,turn=0,lid=.6,mouth='flat',rh=(.20,.98),rk='flat',ra=90,re=-1,tilt=0,shadow=0,look=(0,.3))
def s5(c,t):fox.draw(c,960,1960,1700,turn=.15,lid=K([(0,.8),(.35,.02),(.75,.4)],t),mouth=cue('absent',.12,t,-.6,'flat'),brow=.9,ang=-14,look=(.3,-.8),tilt=K([(0,0),(.1,6)],t),lh=(-.12,.50),lk='flat',le=-1,shadow=0);reg(c,fox,*fox.P((-.12,.44)),300);fox.hand((-.14,.40),(.6,1),'fist',1)
def s6(c,t):b=.10*math.sin(t*15);ink.draw(c,960,1700,1300,turn=0,lid=.75,mouth=cue('here',.06,t,0,'flat'),rh=(.24+b*.5,.96),rk='open',ra=90+b*160,re=-1,brow=.3,tilt=2*math.sin(t*15),shadow=0,look=(0,.4))
def s7(c,t):   # a lovely boy
    b=.06+1.10+.30;fox.draw(c,960,1960,1700,turn=-.2,lid=K([(0,.4),(1.3,.02),(2.2,.45)],t),mouth=cue('shame',.08,t,-.6,'flat'),brow=1.1,ang=-18,look=(-.6,.7),tilt=K([(0,0),(.1,-6),(1.4,4)],t),rh=(.07,.60),rk='flat',re=1,rtop=1,shadow=0);x=(t-.9)*60;[c.drawCircle(*[*fox.P(fox.h(-.30,-.10-.55*max(0,min(1,(t-.9)/.9))))],16,Pt('8FD8F2')) or c.drawCircle(*[*fox.P(fox.h(-.30,-.10-.55*max(0,min(1,(t-.9)/.9))))],16,Pt('2E86B8',1,5))] if .9<t<1.9 else 0
def s8(c,t):   # flowers on his desk.  he is sitting behind them
    klass(c,t,look=(0,-.4),lid=.6);X,Y,s=at('D',0,1.05,.65)
    c.save();c.translate(X+150,Y+16);[ (c.drawLine(0,0,dx,-150+abs(dx)*.4,Pt('3FA06A',1,9)),[c.drawCircle(dx+20*math.cos(a),-150+abs(dx)*.4+20*math.sin(a),15,Pt(col)) for a in np.arange(5)*1.256],c.drawCircle(dx,-150+abs(dx)*.4,11,Pt('F6C445'))) for dx,col in((-52,'F0668E'),(0,'FFFFFF'),(50,'8A7AE0'))];p=skia.Path();p.addPoly([skia.Point(-40,-70),skia.Point(40,-70),skia.Point(28,14),skia.Point(-28,14)],True);c.drawPath(p,Pt('4AB0C8'));c.drawPath(p,Pt(LN,1,8));c.restore()
    c.save();c.translate(X-165,Y-26);rr(c,-62,-92,124,136,8,'2A1D55',7,0);rr(c,-48,-78,96,108,4,'BFE0EC',4,0);z=Pup(**INKU);c.save();c.clipRect(skia.Rect.MakeXYWH(-48,-78,96,108));z.draw(c,0,118,170,lid='happy',mouth='smile',shadow=0);c.restore();c.drawLine(24,-96,64,-54,Pt('140A30',1,20));c.restore()
    for q in(-1,1):c.save();c.translate(X+q*262,Y+10);rr(c,-15,-58,30,66,6,'FBF4E6',6,0);f=1+.2*math.sin(t*17+q);c.drawOval(skia.Rect.MakeXYWH(-11,-94*f,22,36*f),Pt('F6A02E'));c.drawOval(skia.Rect.MakeXYWH(-5,-80*f,10,18*f),Pt('FFF2B0'));c.restore()
    n=int(min(112,1+t/1.9*111));f=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),120);S__=f'{n}';w=f.measureText(S__);rr(c,1370,170,330,190,24,'FBF7FF',11,0);rr(c,1370,170,330,52,20,'E2263C',11,0);c.drawString(S__,1535-w/2,335,f,Pt(LN))
def s9(c,t):klass(c,t,look=(0,-.4),lid=.6,mouth='flat')
# ---------------------------------------------------------------- the photo
TIER=((2.35,.94,('JUN','SUKI','WREN','ZED','AYA',None)),(1.75,.62,('TESS','FINN',None,'KIT','ROSA')),(1.15,.30,('LULU','OMARI',None,'H',None,'BRO','INK')))
def group(c,t,mode='set',blink=None,ex=0):   # mode: where he is.  'end' in his seat, 'behind' peeping over Mr Holt
    for ty,tz,nm in TIER:
        n=len(nm);xs=np.linspace(-2.15,2.15,n)
        for i,(k,x) in enumerate(zip(nm,xs)):
            if k is None or k=='BRO':continue
            if k=='INK':
                if mode!='end':continue
                P=inkG
            elif k=='H':continue
            else:P=omaG if k=='OMARI' else KIDS_[k]
            X,Y,s=at('O',Xo+x,ty,tz);q=i*1.7+tz*5;e=(ex+i)%4;P.draw(c,X,Y,1.34*s,turn=.12*math.sin(q),lid=(.02 if (blink is not None and (i+blink)%5==0) else .95 if P is not inkG else .7),mouth='smile' if P is not inkG else 'flat',tilt=3*math.sin(q+t*1.5),shadow=0,brow=.2,lh=(-.14,.30),rh=(.14,.30))
    if mode=='behind':X,Y,s=at('O',Xo+.30,1.0,.20);inkG.draw(c,X,Y-.42*s,1.36*s,turn=0,lid=.7,mouth='flat',shadow=0,tilt=0)
    X,Y,s=at('O',Xo,.55,0);holtG.draw(c,X,Y,1.76*s,turn=0,lid=('happy',.9,.5,1.)[ex%4],mouth=('smile',(.6,.8,.8),'flat',(.9,1.,-.5))[ex%4],lh=(-.06,.50),rh=(.06,.50),lk='fist',rk='fist',tilt=(0,3,-4,6)[ex%4],brow=(.2,.4,-.2,1.)[ex%4])
def flash(c,a):c.drawRect(skia.Rect.MakeXYWH(-200,-200,2400,1500),Pt('FFFFFF',max(0,min(1,a))))
def p1(c,t):group(c,t,'end')
def p2(c,t):holt.draw(c,960,1990,1740,turn=.1,lid='happy' if t>.5 else .9,mouth=cue('smile',.06,t,.8,'smile'),brow=.6,tilt=K([(0,0),(.1,-5),(.8,4)],t),rh=K([(0,(.17,.44)),(.1,(.24,.74))],t,.2),rk='point',ra=90,re=-1,shadow=0);flash(c,1-(t-1.36)/.16) if t>1.36 else 0
def camr(c,x,y,s,f=0):   # a big old camera
    [c.drawLine(x,y,x+q*.55*s,y+1.6*s,Pt(LN,1,.12*s)) for q in(-1,0,1)];[c.drawLine(x,y,x+q*.55*s,y+1.6*s,Pt('A8702E',1,.07*s)) for q in(-1,0,1)];rr(c,x-.55*s,y-.45*s,1.1*s,.8*s,.10*s,'4A3A78',.05*s);c.drawCircle(x,y-.05*s,.26*s,Pt('E8E4F4'));c.drawCircle(x,y-.05*s,.26*s,Pt(LN,1,.05*s));c.drawCircle(x,y-.05*s,.17*s,Pt('1A1040'));c.drawCircle(x-.06*s,y-.11*s,.045*s,Pt('FFFFFF'));rr(c,x+.12*s,y-.68*s,.34*s,.24*s,.04*s,'FFF6D0' if f else 'C8CCE0',.04*s,0)
def p3(c,t):   # six times
    d=.34;k=int(t/d);u=t-k*d;group(c,t,'behind',k,k);k<6 and flash(c,1-u/.13);word(c,f'{min(6,k+1)}',1560,300,200,('F6C445','4AC0D8','F0668E','7AD07A','F2873A','E2263C')[min(5,k)],u if k<6 else .3,6,9)
def snap(c,x,y,w,ex,rot_=0,lamp=0,mode='behind'):   # one print
    c.save();c.translate(x,y);c.rotate(rot_);h=w*.62;rr(c,-w/2-.05*w,-h/2-.05*w,w*1.10,h+.20*w,.02*w,'FFFDF6',.016*w,0);c.save();c.clipRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h));im=skia.Image.fromarray(np.ascontiguousarray(np.dstack([plate('O',0),np.full((H,W,1),255,np.uint8)])),colorType=skia.kBGRA_8888_ColorType) if 'im' not in _im else _im['im'];_im['im']=im;q=w/1420.;c.scale(q,q);c.translate(-960,-560);c.drawImage(im,0,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear));lamp and lampback(c,0.);group(c,.3*ex,mode,ex,ex);c.restore();c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),Pt(LN,1,.010*w));c.restore()
_im={}
def lampback(c,t,peek=0):   # there is a lamp at the back
    X,Y,s=at('O',Xo-3.30,2.55,0);dad.draw(c,X,Y,1.74*s,mouth='flat',**{**_LAMP,'lid':.02 if peek<.5 else 1.,'shadow':1,**(dict(look=(.9,0)) if peek else {})});hx,hy=_hpx(dad);_shade(c,hx,hy-1.74*s*(.045+.235*peek),1.74*s*1.12,0,0)
def p4(c,t):   # in every single one
    c.drawRect(skia.Rect.MakeWH(1920,1080),Pt('2A1D55',.55))
    for i in range(6):
        d=t-.06-.16*i
        if d<0:continue
        u=back(min(1,d/.18),1.4);x,y=390+570*(i%3),300+480*(i//3);snap(c,x,y+(1-u)*500,470,i,(-4,3,-2,4,-3,2)[i],lamp=i==5)
    b=.05+CL_['bec']+.22
    if t>b:
        for i in range(6):d=t-b-.09*i;x,y=390+570*(i%3)+38,300+480*(i//3)-52;(c.drawArc(skia.Rect.MakeXYWH(x-60,y-62,120,120),-90,360*min(1,d/.18),False,Pt('E2263C',1,12))) if d>0 else 0
def p5(c,t):holt.draw(c,1060,1990,1740,turn=-.25,lid=1.,eye=1.1,mouth=cue('who',.06,t,-.6,'flat'),brow=1.2 if t<.5 else .2,ang=0 if t<.5 else 18,look=(-.6,-.3),tilt=K([(0,0),(.1,5),(.55,-6)],t),lh=(-.27,.60),lk='flat',la=160,le=1,ltop=1,red=.18,shadow=0);snap(c,470,760,560,3,-7+2*math.sin(t*20));holt.hand((-.27,.60),(-1,.2),'fist',1)
def p6(c,t):   # his chair, all morning
    group(c,t,'end');X,Y,s=at('O',Xo+2.15,1.15,.30);y=Y-1.62*s-16*abs(math.sin(t*7));p=skia.Path();p.addPoly([skia.Point(X-46,y-60),skia.Point(X+46,y-60),skia.Point(X,y)],True);c.drawPath(p,Pt('E2263C'));c.drawPath(p,Pt(LN,1,10));rr(c,X-17,y-150,34,96,4,'E2263C',10,0);c.drawRect(skia.Rect.MakeXYWH(X-15,y-80,30,24),Pt('E2263C'))
def p7(c,t):   # heads together
    [P.draw(c,x,y,h_,turn=tn,lid=.8,brow=(.9,.2)[i%2],ang=(0,14)[i%2],mouth='flat',look=(tn*-1.2,-.9),tilt=(6,-5,4)[i]+2*math.sin(t*5+i),rh=(.05,.62) if i==1 else None,rk='fist' if i==1 else 'relax',re=1,rtop=1,shadow=0) for i,(P,x,y,h_,tn) in enumerate(((fox,430,1420,1250,.5),(holt,960,1420,1300,.05),(KIDS_['WREN'],1500,1400,1050,-.5)))];snap(c,960,930,700,1,2+math.sin(t*3))
def lens(c,x,y,r):c.drawLine(x+r*.7,y+r*.7,x+r*1.7,y+r*1.7,Pt(LN,1,r*.42));c.drawLine(x+r*.8,y+r*.8,x+r*1.7,y+r*1.7,Pt('A8622E',1,r*.24));c.drawCircle(x,y,r,Pt(LN,1,r*.30));c.drawCircle(x,y,r,Pt('F2C14E',1,r*.16))
def p8(c,t):   # Omari has a magnifying glass
    oma.draw(c,960,1760,1420,turn=.05,lid=1. if t>.4 else .7,ang=0,mouth='flat',brow=.2,look=(.1,-.3),rh=(.09,.72),rk='fist',re=-1,rtop=1,lh=(-.14,.34),tilt=K([(0,0),(.4,-5)],t),shadow=0);x,y=[*oma.P(oma.h(.45,.0))];r=165;c.save();p=skia.Path();p.addCircle(x,y,r);c.clipPath(p,doAntiAlias=True);c.drawCircle(x,y,r,Pt('F4EFFB'));c.drawOval(skia.Rect.MakeXYWH(x-72,y-108,144,216),Pt(LN));c.save();q=skia.Path();q.addOval(skia.Rect.MakeXYWH(x-72,y-108,144,216));c.clipPath(q,doAntiAlias=True);c.drawOval(skia.Rect.MakeXYWH(x-80,y+20,160,110),Pt('D0801E'));c.restore();c.drawCircle(x-24,y-40,28,Pt('FFFFFF'));c.drawCircle(x+26,y+44,14,Pt('FFFFFF'));c.drawLine(x-120,y-140,x+120,y-140,Pt(LN,1,36));c.restore();lens(c,x,y,r)
def p9(c,t):oma.draw(c,960,1760,1420,turn=-.3,lid=.6,ang=12,mouth=cue('none',.08,t,-.2,'flat'),look=(-.6,0),brow=K([(0,.1),(.9,.5)],t),tilt=K([(0,0),(.1,5),(1.0,-4)],t),lh=(-.24,.58),lk='flat',la=160,le=1,shadow=0);x,y=[*oma.P((-.28,.56))];snap(c,x-70,y+10,430,2,-8);oma.hand((-.24,.56),(-1,.3),'fist',1)
def p10(c,t):   # who, him?
    b=.06+CL_['dadq']+.22;oma.draw(c,1330,1700,1300,turn=-.45,lid=.6,ang=10,mouth=cue('dadq',.06,t,-.1,'flat'),look=(-.8,0),brow=.2,tilt=K([(0,0),(.1,5)],t),shadow=0);ink.draw(c,600,1700,1300,turn=.4,lid=bl(t,(.7,),.65),mouth=cue('paper',b,t,0,'flat') if t>b-.03 else 'flat',look=(.7,0),tilt=K([(0,0),(b,-5)],t),brow=K([(0,0),(b,.4)],t),shadow=0)
def p11(c,t):   # wait
    z=1+2.5*(1-(1-min(1,t/1.5))**3);X,Y=at('O',Xo-3.30,2.55,1.15)[:2];w=1250.;q=w/1420.;fx,fy=960+(X-960)*q,560+(Y-560)*q;k=min(1,(z-1)/2.2);c.save();c.translate(960,540);c.scale(z,z);c.translate(-(960+(fx-960)*k),-(540+(fy-540)*k));snap(c,960,560,w,5,0,1);c.restore()
def p12(c,t):   # it looks back
    s_=3.4;X,Y=at('O',Xo-3.30,2.55,1.48)[:2];c.save();c.translate(960,560);c.scale(s_,s_);c.translate(-X,-Y);im=_im.get('im') or (snap(c,-9999,0,10,0),_im['im'])[1];c.drawImage(im,0,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear));lampback(c,t,K([(0,0),(.34,1.)],t,.16));c.restore()
FLAT|=set()
SHAKE.update(p3=lambda t:(0,0))
SH=[(k1,R25(q_['fri']+.10),'A',(1.10,900,580),(1.24,900,600),0,0),(k2,.78,*Z('A',1.7,1.76,500,540,10)),(k3a,R25(q_['every']+.08),'A_R',(1.30,900,610),(1.32,900,610),0,0),(k3b,R25(q_['single']+.06),'A_W',(1.30,900,610),(1.32,900,610),0,0),(k3c,R25(q_['friday']+.30),'A',(1.30,900,610),(1.32,900,610),0,0),(k4,R25(q_['small']+.18),*Z('A',1.5,1.56,1000,540,9)),(k5,.88,'Z',(1.,960,540),(1.42,1010,430),0,0),(k6,R25(q_['gap']+.18),*Z('A',1.7,1.78,500,540,10)),(k7,R25(q_['bel']+.18),*Z('A',1.7,1.78,1300,540,10)),(k8,R25(q_['arm']+.10),'A',(1.30,1080,600),(1.42,1080,600),0,0),(k9,R25(q_['stuck']+.10),'A',(1.42,1080,600),(1.50,1080,600),0,0),(k9b,R25(q_['imst']+.26),'Z',(1.,960,560),(1.06,980,580),0,0),(k10,R25(1.68+q_['sand']+.24),'A_N',(1.36,1040,600),(1.50,1040,600),0,0),(k11,R25(1.46+q_['no']+.24),'A_N',(1.30,1240,600),(1.36,1260,600),0,0),
(k12,R25(max(q_['spring']+.06,2.5)),'A',(1.20,1000,590),(1.24,1000,590),0,0),(k13,R25(q_['ohn']-.10),*Z('A',1.7,1.76,500,540,10)),(k14,R25(q_['keys']+.24),*Z('A',1.7,1.78,1300,540,10)),
(s1,R25(q_['prob']+.12),'O',(1.,960,540),(1.20,960,600),0,0),(s2,R25(q_['school']+.08),'D',(1.,960,540),(1.10,960,600),0,0),(s3,R25(q_['inku']+.34),*Z('T',1.4,1.46,1000,480,8)),(s4,.80,*Z('D',1.6,1.66,960,420,9)),(s5,R25(q_['absent']+.22),*Z('T',1.4,1.46,1000,480,8)),(s6,R25(q_['here']+.24),*Z('D',1.6,1.66,960,420,9)),(s7,R25(q_['shame']+.20),*Z('T',1.46,1.60,1000,480,8)),(s8,R25(q_['days']+.12),'D',(1.02,960,560),(1.16,960,610),0,0),(s9,R25(q_['front']+.16),'D',(1.60,960,700),(1.02,960,560),0,0),
(p1,R25(q_['photo']+.10),'O',(1.06,960,560),(1.20,960,590),0,0),(p2,1.52,*Z('O',1.6,1.66,960,480,8)),(p3,2.20,'O',(1.30,960,590),(1.36,960,590),0,0),(p4,R25(.05+q_['bec']+.22+q_['behind']+.24),*Z('O',1.2,1.24,960,560,12)),(p5,R25(q_['who']+.18),*Z('O',1.6,1.66,700,480,8)),(p6,R25(q_['row']+.12),'O',(1.10,1040,560),(1.62,1330,600),0,0),(p7,R25(q_['nobody']+.10),*Z('T',1.3,1.36,960,480,10)),(p8,R25(q_['omari']+.16),*Z('T',1.5,1.58,1200,480,10)),(p9,R25(q_['none']+.24),*Z('T',1.5,1.58,1200,480,10)),(p10,R25(.06+q_['dadq']+.22+q_['paper']+.30),*Z('T',1.4,1.46,900,480,10)),(p11,R25(q_['lampq']+.36),*Z('T',1.3,1.32,960,480,14)),(p12,1.20,*Z('O',1.6,1.64,500,500,14))]
if __name__=='__main__':stage_main('c4')
