"""THE FLOOR IS LAVA.   lava1.py - [shot.frame,..] | run"""
import live;from live import *
Q_=os.environ.get('PD','s1');P_=lambda k:f'{Q_}/{k}'
ink=Pup(**dict(INKH,age='kid',topc='F6C445',cord='E2263C',legc='3E6AD8'));mum=Pup(**MUM);dad=Pup(**dict(DAD,top='tee',topc='8EC8F0',legc='5A7AC8',shoe=('F6F3FA','F6F3FA'),tie=None))
import live as _L;C_=dict(m1=('s1mum',.14,1.58),n1=('s1nar',.20,.90),i1=('s0ink',.86,2.3),n2=('s1nar',1.66,3.22),i2=('s0ink',4.02,5.70),m2=('s1mum',3.02,3.92),n3=('s1nar',4.17,6.82),n4=('s1nar',7.15,7.84),n5=('s1nar',8.45,9.12),n6=('s1nar',9.74,10.56),n7=('s1nar',11.10,12.20),i3=('s0ink',7.08,9.52),i4=('s0ink',10.45,11.78),n8=('s1nar',12.46,15.05),d1=('s0dad',.22,1.60),i5=('s0ink',12.92,14.10),n9=('s1nar',15.40,18.50),n10=('s1nar',18.54,19.94),n11=('s1nar',20.22,21.26),n12=('s1nar',21.61,24.50),n13=('s1nar',24.67,26.88),i6=('s0ink',15.33,17.52),m3=('s1mum',4.54,5.74),n14=('s1nar',27.10,28.09),n15=('s1nar',28.14,29.46),n16=('s1nar',29.56,30.56),i7=('s0ink',18.18,20.72),m4=('s1mum',6.54,7.58),m5=('s1mum',8.27,9.30))
live.CUE.update(C_);CUE.update(C_);D_=lambda k:C_[k][2]-C_[k][1];LV=.15
# ------------------------------------------------ poses
def AIR(sd,u=.5,**k):   # a proper leap: reaching out, then gathering up to land
    a=1-abs(2*u-1);return {**dict(side=sd,walk=1,turn=.62*sd,lean=sd*(20-26*u),tilt=sd*(9-16*u),lft=(sd*(.20+.07*a),.10+.07*a),rft=(-sd*(.25*(1-u)-.10*u),.03+.15*a),lfr=8,rfr=-62*(1-u),lh=(sd*(.34-.06*u),.66+.10*a),rh=(-sd*(.26-.10*u),.60+.22*a),lk='open',rk='open',le=-sd,re=sd,sway=-.9*sd,shadow=0,eye=1.05,lid=1.,brow=.9),**k}
def LAND(u,**k):q=1-outq(u);return {**dict(bob=-.13*q,lh=(-.30-.02*q,.52-.10*q),rh=(.30+.02*q,.52-.10*q),lk='open',rk='open',lean=8*q,sway=.5*q,shadow=0),**k}
def mugd(c,P,h,s=1.,steam=1,t=0.):   # a mug of tea, held by the handle
    p=P.P(h);k=P.k;w=.040*k*s;x,y=p.x()-w*.9,p.y()-w*.35;lw=max(3,.0065*k)
    if steam:
        for j in(0,1):q=skia.Path();q.moveTo(x-w*.3+w*.6*j,y-w*1.3);[q.lineTo(x-w*.3+w*.6*j+w*.22*math.sin(i*.9+t*5+j),y-w*(1.3+.22*i)) for i in range(1,8)];c.drawPath(q,Pt('FFFFFF',.55,w*.20))
    c.drawCircle(x+w*.95,y,w*.62,Pt(LN,1,w*.52));c.drawCircle(x+w*.95,y,w*.62,Pt('4FC0B8',1,w*.26));rr(c,x-w,y-w*1.15,2*w,2.3*w,w*.35,'4FC0B8',lw);c.drawOval(skia.Rect.MakeXYWH(x-w*.86,y-w*1.22,w*1.72,w*.42),Pt('7A4426'));c.drawCircle(x-w*.1,y+w*.1,w*.42,Pt('FFFFFF',.9));P.hand(h,(-.9,.25),'fist',-1,1.0)
def cushion(c,w=.46,col='F0507A',tilt=0.,h=.15):
    c.save();c.rotate(tilt);rr(c,-w,-h,2*w,2*h,h*.9,col,.016);c.drawLine(-w*.72,-h*.45,w*.3,-h*.45,Pt('FFFFFF',.5,.028));c.drawLine(-w*.80,h*.28,w*.80,h*.28,Pt(mix(col,'14066A',.4),.7,.010));[c.drawCircle(q*w,-h*.1,.035,Pt('F6C445')) or c.drawCircle(q*w,-h*.1,.035,Pt(LN,1,.010)) for q in(-1,1)];c.restore()
def glowpool(c,w=.7,a=.9):c.drawOval(skia.Rect.MakeXYWH(-w,-w*.13,2*w,w*.30),Pt('FFF0A0',a,0,.05))
def lilo(c,t):
    for i,col in enumerate(('FF5A8A','FFFFFF','FF5A8A','FFFFFF','FF5A8A')):rr(c,-1.0+.40*i,-.10,.42,.24,.10,col,.014)
    rr(c,-1.22,-.20,.34,.30,.13,'FF5A8A',.014);c.drawLine(-.9,-.05,.9,-.05,Pt('FFFFFF',.55,.022))
def table2(c,sink=0.,tilt=0.):
    c.save();c.rotate(tilt);[rr(c,q*.52-.04,0,.08,.46,.02,'8A5230',.014) for q in(-1,1)];rr(c,-.68,-.07,1.36,.11,.035,'C98A4C',.016);c.drawLine(-.6,-.04,.2,-.04,Pt('FFFFFF',.45,.018));c.restore()
def board(c,tilt=0.):   # an ironing board, which is a surfboard if you believe in yourself
    c.save();c.rotate(tilt);p=skia.Path();p.moveTo(-.80,-.05);p.lineTo(.62,-.05);p.quadTo(.98,-.07,1.02,-.16);p.quadTo(.86,.05,.60,.05);p.lineTo(-.80,.05);p.close();c.drawPath(p,Pt('7AC8F0'));c.save();c.clipPath(p,doAntiAlias=True);[c.drawLine(-.8+.22*i,-.3,-.92+.22*i,.3,Pt('FFFFFF',.8,.05)) for i in range(10)];c.restore();c.drawPath(p,Pt(LN,1,.018));c.restore()
def slipper(c,s=1.,r=0.,col='E2263C'):
    c.save();c.rotate(r);c.scale(s,s);p=skia.Path();p.moveTo(-.13,.02);p.quadTo(-.15,-.03,-.10,-.04);p.lineTo(.01,-.04);p.quadTo(.06,-.10,.13,-.05);p.quadTo(.18,-.01,.15,.02);p.close();c.drawPath(p,Pt(col));c.drawPath(p,Pt(LN,1,.012));rr(c,-.145,.012,.30,.028,.012,'FFFFFF',.010,0);c.drawCircle(.075,-.062,.030,Pt('FFFFFF'));c.drawCircle(.075,-.062,.030,Pt(LN,1,.009));c.restore()
def monster(c,t,h=3.2,mouth=.6,look=(0,0),arm=(0.,0.),w=1.25,cry=0):   # the floor, standing up.  metres, origin at its foot
    L=[];n=15
    for i in range(n+1):a=i/n;y=-h*a;L.append((-(w*(1.05-.42*a**1.4)+.07*math.sin(a*9+t*7)),y))
    for i in range(1,8):a=math.pi*(1-i/8);r=w*.63;L.append((r*math.cos(a)*(1+.05*math.sin(t*9+i)),-h-r*.80*math.sin(a)-.10*abs(math.sin(i*2.1+t*6))))
    for i in range(n,-1,-1):a=i/n;L.append((w*(1.05-.42*a**1.4)+.07*math.sin(a*9-t*7+2),-h*a))
    def smooth(L):
        p=skia.Path();m=len(L);p.moveTo(*L[0])
        for i in range(m-1):a,b=L[i],L[i+1];p.quadTo(a[0],a[1],(a[0]+b[0])/2,(a[1]+b[1])/2)
        p.lineTo(*L[-1]);p.close();return p
    for q,ar in((-1,arm[0]),(1,arm[1])):   # arms that end in big runny hands
        sx,sy=q*w*.72,-h*.68;ex,ey=sx+q*(.95+.25*math.cos(ar)),sy+.35-1.5*ar;mx,my=sx+q*.75,sy+.55-.5*ar;p=skia.Path();p.moveTo(sx,sy);p.quadTo(mx,my,ex,ey)
        for wd,cc in((.56,LN),(.50,'FF6A14')):c.drawPath(p,Pt(cc,1,wd))
        c.drawPath(p,Pt('FFC23A',.85,.12))
        for k in range(4):
            a=-math.pi/2+q*(-.75+.5*k)+(.2*math.sin(t*6+k));fx,fy=ex+.46*math.cos(a),ey+.46*math.sin(a)
            for wd,cc in((.27,LN),(.215,'FF7A1A')):c.drawLine(ex,ey,fx,fy,Pt(cc,1,wd))
        c.drawCircle(ex,ey,.30,Pt('FF7A1A'));c.drawCircle(ex-.06,ey-.06,.12,Pt('FFD84A'))
    p=smooth(L);q=Pt('FFFFFF');q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-h*1.15),skia.Point(0,0)],[C('E2371E'),C('FF7A1A'),C('FFC23A')],[0,.55,1]));c.drawPath(p,q);c.save();c.clipPath(p,doAntiAlias=True)
    for i in range(7):   # bright veins running down
        x=-w+.33*i+.1*math.sin(i*3);z=skia.Path();z.moveTo(x*.7,-h*1.2);[z.lineTo(x*(.7+.35*k/8)+.08*math.sin(k*1.7+i+t*4),-h*1.2+k*h*.16) for k in range(1,9)];c.drawPath(z,Pt('FFE65A',.75,.05+.02*(i%3)))
    c.drawPath(p,Pt('8A1E4A',.45,.42,.12));c.restore();c.drawPath(p,Pt(LN,1,.045))
    ey=-h*1.0;ex=.36
    for q in(-1,1):   # eyes
        e=skia.Path();e.moveTo(q*.10,ey+.10);e.quadTo(q*.30,ey-.30,q*.66,ey-.30);e.quadTo(q*.70,ey+.16,q*.40,ey+.20);e.quadTo(q*.18,ey+.20,q*.10,ey+.10);e.close();c.drawPath(e,Pt('FFFBD0',.9,0,.08));c.drawPath(e,Pt('FFFBD0'));c.drawPath(e,Pt(LN,1,.035));c.drawCircle(q*.40+look[0]*.10,ey+.0+look[1]*.07,.085,Pt(LN));b=skia.Path();b.moveTo(q*.02,ey-.02);b.quadTo(q*.34,ey-.44,q*.80,ey-.50);c.drawPath(b,Pt(LN,1,.14))
    m_=mouth;y0=ey+.36;z=skia.Path();W_=.62;z.moveTo(-W_,y0);z.quadTo(0,y0+.14,W_,y0);z.quadTo(W_*.9,y0+.9*m_,0,y0+1.0*m_+.05);z.quadTo(-W_*.9,y0+.9*m_,-W_,y0);z.close();c.drawPath(z,Pt('3A0838'));c.save();c.clipPath(z,doAntiAlias=True)
    for k in range(7):x=-W_+.18*k;g=skia.Path();g.moveTo(x-.02,y0-.05);g.lineTo(x+.20,y0-.05);g.lineTo(x+.09,y0+.16+.16*m_);g.close();c.drawPath(g,Pt('FFF0A0'));c.drawPath(g,Pt(LN,1,.018))
    c.drawOval(skia.Rect.MakeXYWH(-.34,y0+.72*m_,.68,.5),Pt('FF5A2A'));c.restore();c.drawPath(z,Pt(LN,1,.04))
def glowpl(x,p,w):x.prop(p,lambda c:glowpool(c,w))
arc=lambda a,b,h:(lambda u:np.array([a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u+4*h*u*(1-u)]))
say_=lambda k,a,t,*q:cue(k,a,t,*q)
def sit_(x,t,p,hm,**k):pass
# ------------------------------------------------ shots
SOFA=(-1.35,1.22,.50);SH=[];VO=[]
def shot(nm,d,P,cam,draw,**o):SH.append((nm,d,P,cam,draw,{**dict(lava=LV,depth=1),**o}))
MUMP=(-1.95,1.18,.50)
def mums(x,t,k=None,a=0.,sip=0.,**kw):
    z=dict(turn=.25,lid=.72,brow=.15,mouth=say_(k,a,t,.1,'flat') if k else 'flat',lh=(-.13,.49),lk='relax',rh=(.085+.0*sip,.56+.055*sip),rk='fist',ra=100,re=1,shadow=1);z.update(kw);x.put(mum,MUMP if 'pos' not in kw else kw['pos'],1.66,**{q:v for q,v in z.items() if q!='pos'});X_=x.cam.pt(MUMP if 'pos' not in kw else kw['pos']);c=x.c;c.save();c.translate(X_[0],X_[1]);c.rotate(x.cam.roll);mum.org=V(0,0);mum.rt=0.;mugd(c,mum,z['rh'],1.,1,t);c.restore()
# 1  skim over the lava to Mum, who is having her tea
def a1(c,t,x):
    for i,(px,py,sd) in enumerate(((.6,-2.2,1),(-.9,-.4,2),(.3,.5,3),(-1.9,-1.4,4))):
        u=((t*1.25+.37*i)%1.);X,Y,k,_=x.at((px,py,LV+.05));splash(c,X,Y,.28*k,u,9,sd)
    mums(x,t,'m1',.12,lid=K([(0,.72),(1.15,.45),(1.5,.75)],t),sip=K([(0,0),(1.45,1)],t,.22));embers(c,t,30)
shot('a1',1.95,P_('A'),lambda t:Cam(lerp((1.0,-3.95,.34),(-1.35,-.95,1.25),ease(t/1.35)),lerp((-.5,1.6,.9),(-1.85,1.3,1.42),ease(t/1.35)),lerp(20,27,ease(t/1.3)),lerp(-13,2,outq(t/1.4))),a1);VO+=[('m1','a1',.12)]
# 2  he thinks it is a game.  down his leg, and there goes a slipper
SEAT=(1.72,1.52,.50)
def sat(x,t,**k):   # on top of the telly cabinet, legs over the edge
    z=dict(shadow=0,sit=.0,turn=-.12,lh=(-.20,.36),rh=(.20,.36),lk='flat',rk='flat');z.update(k);return x.put(ink,(1.45,1.44,.16),1.20,**z)
def a2(c,t,x):
    L=t-1.0;g=0<t<1.0
    sat(x,t,lid='happy' if t<.9 else K([(0,1.),(1.9,.9)],t),mouth=(.75+.25*math.sin(t*26),1.2,1.) if t<.72 else say_('i1',-.0,t,1.,'smile') if t<2.25 else 'smile',tilt=K([(0,-6),(.25,7),(.5,-5),(.75,4),(1.2,0)],t,.2),bob=.008*abs(math.sin(t*13))*(t<.9),brow=.6,look=(K([(0,0),(1.0,-.6)],t),0))
    a=3.1
    if t>2.55:
        u=t-2.55;X,Y,k,_=x.at((1.55,1.40,.26));z0=.16-2.3*max(0,u-.38)**2*2.2;
        if z0>-.55:x.prop((1.56,1.38,max(z0,LV-.2)+.06),lambda c:slipper(c,1.,K([(0,0),(.1,14),(.38,-20)],u)+max(0,u-.38)*300))
    if t>3.05:X,Y,k,_=x.at((1.57,1.30,LV));splash(c,X,Y,.42*k,(t-3.05)/.5,13,4);smoke_(c,X,Y,.22*k,(t-3.12)/.7)
    embers(c,t,26)
shot('a2',3.75,P_('A'),lambda t:Cam(lerp(lerp((1.75,-.35,1.15),(1.60,-.55,1.05),t/2.2),(1.62,.05,.62),ease((t-2.15)/.5)),lerp((1.45,1.5,.98),(1.55,1.42,.20),ease((t-2.15)/.45)),lerp(27,30,ease((t-2.1)/.5)),K([(0,-3),(2.2,5)],t,.5)),a2);VO+=[('n1','a2',.0),('i1','a2',.70)];SH[-1]=(SH[-1][0],3.95)+SH[-1][2:];VO+=[('n2','a2',2.98-.62)]
# 3  it is ACTUAL lava
def a3(c,t,x):sat(x,t,lid=1.,eye=K([(0,1.),(.06,1.28)],t),brow=K([(0,.3),(.06,1.5)],t),mouth=say_('i2',.06,t,-.3,'wob') if t>.06 else 'dot',look=(-.1,-.7 if t<.12 else 0),tilt=3*math.sin(t*38)*(t<1.5),lh=K([(0,(-.20,.36)),(.05,(-.33,.71))],t),rh=K([(0,(.20,.36)),(.05,(.33,.71))],t),lk='open',rk='open',sweat=((-.78,.42),(.80,.50)));embers(c,t,34);lines(c,t,540,820,54,640,'FFF0A0',.55) if t<1.45 else None
shot('a3',1.72,P_('A'),lambda t:Cam(lerp((1.45,-1.9,1.1),(1.46,.42,1.04),outq(t/.28)),(1.45,1.5,.96),27,K([(0,-9),(.05,4)],t,.3)),a3,shake=lambda t:.010*(t<1.4));VO+=[('i2','a3',.06)]
def a4(c,t,x):mums(x,t,'m2',.06,sip=K([(0,1),(.02,0),(.62,1)],t,.16),look=(.5,0),lid=.62);embers(c,t,18)
shot('a4',1.18,P_('A'),lambda t:Cam((-1.55+.22*t,-.55,1.52),(-1.95,1.2,1.46),30,-3+5*t),a4);VO+=[('m2','a4',.06)]
# 4  the only safe place: down the whole hall
def b1(c,t,x):
    embers(c,t,40);streaks(c,t,90,18,'FFF0A0',.25,4,6) if t<2.1 else None
    if t>2.05:
        X,Y,k,_=x.at((0,7.9,1.35));u=ease((t-2.05)/.3)
        for j in range(14):a=j*math.pi/7+t*.5;p=skia.Path();p.moveTo(X,Y);p.lineTo(X+1500*math.cos(a-.10),Y+1500*math.sin(a-.10));p.lineTo(X+1500*math.cos(a+.10),Y+1500*math.sin(a+.10));p.close();c.drawPath(p,Pt('FFF6C8',.26*u))
def camb1(t):
    u=ease(t/2.15)**1.15;return Cam(lerp((0,-3.55,1.5),(0,1.1,1.05),u) if t<9 else 0,(0,8.2,1.25),lerp(21,27,u),lerp(0,0,u)+10*math.sin(u*math.pi*2)*(1-u))
shot('b1',2.45,P_('H'),camb1,b1);VO+=[('n3','b1',.0)]
def b2(c,t,x):b1(c,t+2.3,x)
shot('b2',1.20,P_('I'),lambda t:Cam(lerp((0,1.4,1.2),(0,5.2,1.6),outq(t/.5)),(0,8.8,1.75),24,0),b2,glow=.22);VO+=[('n4','b2',.20)]
# 5  so you go
def c1(c,t,x):
    u=(t-.34)/.62;p=arc((-1.2,1.0,.50),(.35,.05,LV+.16),.55)(cl(u))
    if u<0:x.put(ink,(-1.2,1.0,.50),1.2,side=1,walk=1,turn=.6,lean=24*ease(t/.25),bob=-.11*ease(t/.25),lft=(.12,0),rft=(-.10,0),lh=(-.22,.44-.06),rh=(-.28,.40),lk='fist',rk='fist',le=1,re=1,lid=.75,ang=14,brow=-.3,mouth='flat',sway=.4,occ=1)
    else:x.put(ink,p,1.2,occ=0,mouth=(.9,1.1,.4),**AIR(1,cl(u)))
    streaks(c,t,-14,26,'FFFFFF',.5) if u>0 else None;embers(c,t,26)
def camc1(t):u=cl((t-.34)/.62);return Cam(lerp((-.15,-2.1,.48),(.75,-2.15,.42),ease(u)),lerp((-1.15,1.0,1.0),(.10,.3,.86),ease(u)),24,lerp(0,-16,ease(u)))
shot('c1',.90,P_('A'),camc1,c1,slow=1.);VO+=[('n5','c1',.05)]
# 6  cushion one, landing
def raft(x,c,p,t,t0,col,tl,w=.46):   # a cushion on the lava that takes his weight
    d=t-t0;dip=.10*math.exp(-max(0,d)*3.2)*math.cos(max(0,d)*13)*(d>0);a=tl*math.exp(-max(0,d)*2.2)*math.sin(max(0,d)*9+.6)*(d>0);q=(p[0],p[1],p[2]-dip);x.prop((p[0],p[1]-.02,LV),lambda c:glowpool(c,w*1.5,.85));x.prop(q,lambda c:cushion(c,w,col,a));return q,a
C1=(.15,-.25,LV+.10);C2=(1.35,-.75,LV+.10)
def c2(c,t,x):
    q,a=raft(x,c,C1,t,.10,'F0507A',15);u=(t-.72)/.5
    raft(x,c,C2,t,9,'4FC0B8',0)
    if t<.10:x.put(ink,np.add(q,(-.35*(1-t/.10),.1,.14+.5*(1-t/.10))),1.2,mouth=(.8,1.,.2),**AIR(1,.9))
    elif t<.72:x.put(ink,np.add(q,(0,-.01,.13)),1.2,turn2=a*.8,turn=.35,mouth='wob',lid=1.,brow=1.,tilt=-a*.6,**LAND((t-.1)/.35))
    else:x.put(ink,arc(np.add(C1,(0,0,.13)),np.add(C2,(0,0,.13)),.62)(cl(u)),1.2,mouth=(.9,1.,.4),**AIR(1,cl(u)))
    X,Y,k,_=x.at((C1[0],C1[1]-.15,LV));splash(c,X,Y,.36*k,(t-.10)/.5,13,5);embers(c,t,26)
shot('c2',1.05,P_('A'),lambda t:Cam(lerp((-.75,-2.35,.75),(1.25,-2.75,.95),ease(t/1.05)),lerp((.10,-.2,.70),(.95,-.5,.86),ease(t/1.0)),25,lerp(9,-9,ease(t))),c2);VO+=[('n6','c2',.02)]
# 7  cushion two, from the ceiling
C3=(-.55,.05,LV+.10)
def top(c,P,x_,y_,s,rot_,t):   # him from straight above: a round head, a drop of hair, four limbs
    c.save();c.translate(x_,y_);c.rotate(rot_);c.scale(s,s)
    for q,a,l,cc in((-1,-.5,.52,'F6C445'),(1,-.4,.50,'F6C445'),(-1,.9,.55,'3E6AD8'),(1,1.1,.5,'3E6AD8')):
        ex,ey=q*l*math.cos(a),l*math.sin(a)
        for w_,k_ in((.17,LN),(.135,cc)):c.drawLine(q*.08,.06,ex,ey,Pt(k_,1,w_))
        c.drawCircle(ex,ey,.075,Pt(LN));c.drawCircle(ex,ey,.058,Pt(SK if cc[0]=='F' else 'E2263C'))
    rr(c,-.17,-.10,.34,.36,.12,'F6C445',.016);c.drawCircle(0,-.05,.215,Pt(LN));c.drawCircle(0,-.05,.198,Pt(SK));c.drawCircle(-.05,-.10,.09,Pt('FFFFFF',.9));p=skia.Path();p.moveTo(-.02,-.02);p.quadTo(-.16,-.22,-.05,-.34);p.quadTo(.10,-.38,.10,-.24);p.quadTo(.06,-.20,.02,-.24);p.quadTo(-.02,-.14,.07,-.03);p.close();c.drawPath(p,Pt('241C54'));c.drawPath(p,Pt(LN,1,.014));c.restore()
def c3(c,t,x):
    u=cl(t/.62);q=arc(C2,C3,.95)(u)
    for p,col in((C1,'F0507A'),(C2,'4FC0B8'),(C3,'8A5AD8')):
        X,Y,k,_=x.at(p);c.save();c.translate(X,Y);c.scale(k,k);c.rotate(hash(col)%40-20+6*math.sin(t*3));c.drawCircle(0,0,.62,Pt('FFF0A0',.8,0,.08));rr(c,-.42,-.42,.84,.84,.20,col,.018);c.drawLine(-.28,-.28,.1,-.28,Pt('FFFFFF',.6,.04));c.restore()
    X,Y,k,_=x.at((q[0],q[1],LV+.1));c.drawCircle(X,Y,.22*k,Pt('5A1020',.35,0,.05*k));X,Y,k,_=x.at(q)
    if u>=1:splash(c,X,Y,.3*k,(t-.62)/.45,12,8)
    top(c,ink,X,Y,k*1.25*(1+.0*u),-70+40*u+(6*math.sin(t*14) if u>=1 else 0),t);embers(c,t,20)
shot('c3',1.18,P_('C'),lambda t:Cam(lerp((.9,-1.35,3.35),(-.2,-1.0,2.75),ease(t/1.1)),lerp((.85,-.45,0),(-.35,.10,0),ease(t/.8)),25,lerp(-24,14,ease(t/1.1))),c3);VO+=[('n7','c3',.02)]
# 8  don't look down
P3=(C3[0],C3[1],LV+.23)
def wob(t):return 9*math.sin(t*6.3)+4*math.sin(t*11)
def c4(c,t,x):
    a=wob(t);x.prop((C3[0],C3[1],LV),lambda c:glowpool(c,.72));x.prop(C3,lambda c:cushion(c,.46,'8A5AD8',-a*.5))
    lk=t>2.28;x.put(ink,(C3[0],C3[1],LV+.22),1.2,turn2=a*.55,shadow=0,tilt=-a*.5,lid=K([(0,.02)],t) if not lk else 1.,eye=1. if not lk else K([(0,1.),(2.3,1.25)],t),look=(0,-.9) if lk else (0,0),pitch=-.03,brow=1.,mouth=say_('i3',.0,t,-.4,'wob') if not lk else 'dot',lh=(-.30,.60+.05*math.sin(t*9)),rh=(.30,.60-.05*math.sin(t*9)),lk='open',rk='open',lft=(-.04,0),rft=(.05,0 if not(.6<t<1.5) else .07),sweat=((-.80,.40-.3*(t%.8)),(.82,.52-.3*((t+.4)%.8))));embers(c,t,30)
shot('c4',2.62,P_('A'),lambda t:Cam((C3[0]+1.15*math.sin(-.55+.55*t),C3[1]-1.75*math.cos(-.55+.55*t),1.20-.05*t),(C3[0],C3[1],.95),27,4*math.sin(t*3)),c4);VO+=[('i3','c4',.05)]
def c5(c,t,x):   # straight down between his own feet
    X,Y,k,_=x.at((C3[0],C3[1]-.10,LV));
    for i in range(3):u=((t*1.1+.33*i)%1.);r_=.34*k*u;c.drawCircle(X+(-260,300,40)[i],Y+(300,120,-420)[i],max(1,r_),Pt('FFE65A',.9*(1-u),10))
    c.save();c.translate(540,1250);z=1+.05*math.sin(t*9)
    for q in(-1,1):
        c.save();c.translate(q*175,90*math.sin(t*7+q)*.15);c.rotate(q*9);p=skia.Path();p.moveTo(-95,260);p.lineTo(-95,-90);p.quadTo(-90,-215,0,-220);p.quadTo(90,-215,95,-90);p.lineTo(95,260);p.close();c.drawPath(p,Pt('F6F3FA' if q<0 else 'E2263C'));c.drawPath(p,Pt(LN,1,13));c.restore() if 0 else None
        rr(c,-122,70,244,420,50,'3E6AD8',13);c.drawLine(-70,150,-70,330,Pt('FFFFFF',.35,16))
        if q<0:[c.drawLine(-46+46*j,-196+14*abs(j-1),-46+46*j,-150,Pt('CDB6DF',1,8)) for j in range(3)]
        else:c.drawCircle(0,-120,46,Pt('FFFFFF'));c.drawCircle(0,-120,46,Pt(LN,1,11))
        c.restore()
    rr(c,-520,210,1040,620,150,'8A5AD8',14);c.restore();embers(c,t,40)
    if t>.35:words(c,'gulp',790,690,86,'FFFFFF',K([(0,0),(.35,1)],t,.15))
shot('c5',.62,P_('C'),lambda t:Cam((C3[0],C3[1]-.25,lerp(2.9,1.75,outq(t/.5))),(C3[0],C3[1]+.02,0),lerp(17,32,outq(t/.5)),12*math.sin(t*5)),c5)
def c6(c,t,x):x.prop(C3,lambda c:cushion(c,.46,'8A5AD8',3*math.sin(t*30)));x.put(ink,(C3[0],C3[1],LV+.22),1.2,shadow=0,lid=1.,eye=1.22,brow=1.5,look=(0,0),mouth=say_('i4',.04,t,-.5,'wob'),lh=(-.15,.52),rh=(.15,.52),lk='fist',rk='fist',tilt=2*math.sin(t*44),ltop=1,rtop=1,sweat=((-.8,.3),(.8,.45)));embers(c,t,26)
shot('c6',1.28,P_('A'),lambda t:Cam((C3[0]-.15,C3[1]-lerp(1.25,2.3,outq(t/1.2)),1.05),(C3[0],C3[1],.98),lerp(20,34,outq(t/1.2)),-4),c6);VO+=[('i4','c6',.04)]
def fin(x,c,p,s,t,flip=1):
    X,Y,k,_=x.at(p);k*=s;c.save();c.translate(X,Y);c.scale(flip,1);p=skia.Path();p.moveTo(-.34*k,.03*k);p.cubicTo(-.16*k,-.10*k,-.06*k,-.50*k,.20*k,-.62*k);p.cubicTo(.10*k,-.40*k,.16*k,-.14*k,.32*k,.03*k);p.close();q=Pt('FFFFFF');q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-.6*k),skia.Point(0,0)],[C('C8321E'),C('FF8A1E')]));c.drawPath(p,Pt('FFE65A',.8,0,.05*k));c.drawPath(p,q);c.drawPath(p,Pt(LN,1,.030*k));c.drawLine(.02*k,-.34*k,-.14*k,-.06*k,Pt('FFD84A',.9,.03*k));c.drawOval(skia.Rect.MakeXYWH(-.55*k,-.03*k,1.1*k,.14*k),Pt('FFF0A0',.95));c.restore()
def c7(c,t,x):   # something is swimming in it
    a=-2.5+2.9*t;q=(C3[0]+1.15*math.cos(a),C3[1]+.75*math.sin(a),LV);bk=math.sin(a)>0;f=lambda:fin(x,c,q,.95,t,1 if math.sin(a)<0 else -1);f() if bk else None
    x.prop((C3[0],C3[1],LV),lambda c:glowpool(c,.72));x.prop(C3,lambda c:cushion(c,.46,'8A5AD8',4*math.sin(t*7)));x.put(ink,(C3[0],C3[1],LV+.22),1.2,shadow=0,turn=.75*math.cos(a),lid=1.,eye=1.1,look=(.7*math.cos(a),-.5),brow=1.2,mouth='wob' if t<1.35 else 'dot',lh=(-.15,.52),rh=(.15,.52),lk='fist',rk='fist',ltop=1,rtop=1,tilt=3*math.sin(t*30),sweat=((-.8,.3),));None if bk else f();embers(c,t,24)
shot('c7',2.15,P_('A'),lambda t:Cam(lerp((C3[0]+1.3,C3[1]-2.25,.48),(C3[0]-.75,C3[1]-2.35,1.15),ease(t/1.8)),(C3[0],C3[1],.78),26,lerp(-10,8,ease(t/1.8))),c7)
# 9  cushion three... is Dad
DP=lambda t:(-.15+.0*t,-1.15,LV+.14)
def dadl(x,c,p,t,mouth=None,dip=0.,tl=0.):
    X,Y,k,_=x.at((p[0],p[1],p[2]-dip));x.prop((p[0],p[1],LV),lambda c:glowpool(c,1.35));c.save();c.translate(X,Y);c.rotate(x.cam.roll+tl);c.scale(k,k);lilo(c,t);c.restore()
    H_=1.70*k;c.save();c.translate(X+.78*k,Y-.14*k);c.rotate(x.cam.roll+tl);c.rotate(-90);br=math.sin(t*2.6)
    dad.draw(c,0,0,H_,side=1,turn=.30,shadow=0,lid=.02,mouth=mouth or (.30+.28*math.sin(t*5.2),.7,-.2),tilt=3,lean=-2+1.1*br,lft=(-.035,0),rft=(-.030,.235),walk=1,lh=(-.18,.40),rh=(.088,.405),lk='relax',rk='flat',ra=-64,le=1,re=-1,rtop=1,lfr=-4,rfr=-86);c.restore();return X-.62*k,Y-.42*k,k
def zzz(c,X,Y,k,t):
    for i in range(3):u=((t*.7+i/3)%1.);f=skia.Font(LIL,k*(.10+.16*u));c.drawString('Z',X+k*(.1*i+.25*u),Y-k*(.15+.8*u),f,Pt(LN,1-u,k*.04));c.drawString('Z',X+k*(.1*i+.25*u),Y-k*(.15+.8*u),f,Pt('FFFFFF',1-u))
def d1_(c,t,x):
    p=(lerp(-3.0,.10,outq(t/1.9)).item(),-1.15,LV+.14+.02*math.sin(t*3));m=say_('d1',2.62,t,-.2,None) if t>2.62 else None;X,Y,k=dadl(x,c,p,t,m,0,1.6*math.sin(t*2.3));zzz(c,X,Y,k,t) if t<2.6 else None;embers(c,t,24)
shot('d1',4.05,P_('A'),lambda t:Cam(lerp((.35,-3.55,.55),(-.45,-3.15,.95),ease(t/2.4)),lerp((-.9,-1.1,.55),(-.35,-1.15,.48),ease(t/1.6)),lerp(23,31,ease((t-1.4)/.7)),lerp(-7,3,ease(t/2))),d1_);VO+=[('n8','d1',.0),('d1','d1',2.62)]
def d2(c,t,x):
    hit=.46;d=t-hit;dip=.20*math.exp(-max(0,d)*4)*math.cos(max(0,d)*15)*(d>0);p=(-.15,-1.15,LV+.14);X,Y,k=dadl(x,c,p,t,(.9,.9,-.3) if 0<d<.28 else None,dip,-7*math.exp(-max(0,d)*3)*math.sin(max(0,d)*12)*(d>0))
    if t<hit:x.put(ink,arc((-1.5,-.5,.55),(-.05,-1.1,.72),.75)(t/hit),1.2,mouth=say_('i5',-.05,t,-.2,'wob'),**AIR(1,.25+.6*t/hit,lid=.02,brow=1.2))
    elif d<.10:x.put(ink,(-.05,-1.12,.66-.1),1.2,turn=.4,bob=-.16,lh=(-.3,.42),rh=(.3,.42),lk='open',rk='open',shadow=0,lid=.02,mouth='wob')
    else:u=(d-.10)/.5;x.put(ink,(-.05+1.6*u,-1.1+.5*u,.66+3.1*u),1.2,turn2=u*330,mouth=(1.,1.1,.2),**AIR(1,.5))
    if d>0:X2,Y2,k2,_=x.at((-.05,-1.15,.55));[ring(c,X2,Y2,k2*(.2+2.2*q*(1.)),k2*.07*(1-q),'FFFFFF',1-q) for q in(cl(d/.35),) if q<1];words(c,'BOING!',330,620,150,'FFE65A',K([(0,0),(hit,1)],t,.16)) if d<.62 else None
    embers(c,t,22)
shot('d2',1.25,P_('A'),lambda t:Cam(lerp((-.55,-3.45,.85),(.25,-3.7,.80),ease(t)),(lambda u:lerp((-.3,-1.1,.75),(.45,-.9,1.55),u))(ease((t-.5)/.4)),25,lerp(6,-10,ease(t))),d2,shake=lambda t:.03*math.exp(-max(0,t-.46)*7)*(t>.46));VO+=[('i5','d2',-.05 if 0 else .0)]
# 10  the coffee table, for exactly two seconds
TB=(.55,-.35)
def e1(c,t,x):
    s=t-.20;sink=.0 if s<0 else .05+.17*max(0,s-.5)**1.25;tl=0 if s<0 else 4*math.exp(-s*3)*math.sin(s*14)-K([(0,0),(1.15,9),(1.9,20)],s,.5);z=LV+.44-sink;T_=(TB[0],TB[1],z);x.prop((TB[0],TB[1]-.05,LV),lambda c:glowpool(c,1.0));x.occ(x.at((TB[0],TB[1],z))[3],lambda:x.prop(T_,lambda c:table2(c,0,tl)))
    if s<0:x.put(ink,arc((-.3,-.5,2.2),(TB[0],TB[1],z+.07),.1)(t/.20),1.2,mouth=(.9,1.,0),**AIR(1,.9))
    else:
        u=K([(0,0),(1.2,-.22),(1.9,-.42)],s,.4);a=math.radians(-tl);g=(TB[0]+u*math.cos(a),TB[1]-.01,z+.07+u*math.sin(a));run=s>1.1
        x.put(ink,g,1.2,turn2=tl*.35,turn=K([(0,.3),(.9,-.5)],s),lid=1.,eye=1.1,brow=1.2,mouth='wob' if s<1.2 else (.8,1.,-.2),look=(0,-.7) if .6<s<1.5 else (0,0),**{**LAND(s/.4),**(dict(lh=(-.28,.62+.06*math.sin(s*22)),rh=(.28,.62-.06*math.sin(s*22)),lft=(-.05,.05*max(0,math.sin(s*20))),rft=(.06,.05*max(0,-math.sin(s*20)))) if run else {})})
    X,Y,k,_=x.at((TB[0]+.5,TB[1]-.2,LV));splash(c,X,Y,.30*k,(t-.2)/.5,11,6);[splash(c,X-140*i,Y+20*i,.20*k,((t*1.9+.3*i)%1.),7,7+i) for i in range(3) if t>1.2];[smoke_(c,X-170*i,Y,.13*k,((t*.9+.4*i)%1.),4) for i in range(3) if t>.6]
    n=2 if s<1.35 else 1
    if 1.25<t<3.0:words(c,str(n) if t<2.95 else '0',845,560,300,'FFE65A' if n==2 else 'FF5A3A',K([(0,0),(1.25,1)],t,.16) if n==2 else K([(0,.5),(1.55,1)],t,.16))
    embers(c,t,26)
shot('e1',3.02,P_('A'),lambda t:Cam(lerp((1.75,-2.85,1.55),(-.55,-2.75,.72),ease(t/2.9)),lerp((.5,-.3,.95),(.42,-.3,.88),t/2.9),25,lerp(-8,10,ease(t/2.8))),e1,shake=lambda t:.02*math.exp(-abs(t-.24)*9)+.004*(t>1.5));VO+=[('n9','e1',-.0)]
# 11  the lamp
def lampc(c,x,top_,bot,on=1):   # the big pendant, hanging from top_ to bot
    a,b=x.at(top_),x.at(bot);k=b[2];c.drawLine(a[0],a[1],b[0],b[1],Pt(LN,1,.035*k));an=math.degrees(math.atan2(b[0]-a[0],b[1]-a[1]));c.save();c.translate(b[0],b[1]);c.rotate(-an);c.scale(k,k);p=skia.Path();p.moveTo(-.10,-.10);p.lineTo(.10,-.10);p.lineTo(.42,.26);p.quadTo(0,.36,-.42,.26);p.close();c.drawOval(skia.Rect.MakeXYWH(-.40,.16,.80,.30),Pt('FFF6C8',.95,0,.05));c.drawPath(p,Pt('F0668E'));c.drawLine(-.10,-.02,-.30,.20,Pt('FFFFFF',.6,.04));c.drawPath(p,Pt(LN,1,.018));c.restore();return b[0],b[1],k,an
def e2(c,t,x):
    g=.30;s=max(0,t-g);a=math.radians(lerp(-40,48,ease(s/.85)) if 1 else 0);T0=np.array((.35,-.1,4.0));Ln=2.15;B=T0+np.array((Ln*math.sin(a),0,-Ln*math.cos(a)));X,Y,k,an=lampc(c,x,T0,B)
    if t<g:x.put(ink,lerp((-.35,-.35,.35),B-np.array((0,.02,1.62)),ease(t/g)),1.2,mouth=(.9,1.,.2),side=1,walk=1,turn=.5,shadow=0,lh=(.10,1.04),rh=(.02,1.04),lk='open',rk='open',ltop=1,rtop=1,lft=(-.10,.05),rft=(-.24,.06),rfr=-50,lid=1.,brow=1.,sway=-.6)
    elif s<.93:
        c.save();c.translate(X,Y);c.rotate(-an*.75);H_=1.2*k;ink.draw(c,0,1.33*k,H_,side=1,walk=1,turn=.55,shadow=0,lh=(-.10,1.16),rh=(.10,1.16),lk='fist',rk='fist',le=-1,re=1,ltop=1,rtop=1,lback=0,lft=(.20,.16),rft=(.04,.10),lfr=20,rfr=-20,lean=-14,mouth=(1.,1.25,1.),lid='happy',brow=.9,tilt=-6,sway=-1.1);c.restore()
    streaks(c,t,-8,30,'FFFFFF',.55) if .05<s<.95 else None;embers(c,t,22)
shot('e2',1.32,P_('A'),lambda t:(lambda u:Cam(lerp((-.9,-3.6,1.25),(1.1,-3.5,1.45),u),lerp((-.55,-.1,1.35),(1.35,-.1,1.75),u),24,lerp(-20,24,u)))(ease((t-.15)/1.0)),e2);VO+=[('n10','e2',.0)]
def e3(c,t,x):
    u=cl(t/.80);p=arc((0,-3.4,1.0),(0,1.0,1.55),.35)(u);r=np.random.default_rng(6)
    for i in range(13):   # what is left of the door
        a=r.uniform(0,6.28);v=r.uniform(.5,1.5);q=(math.cos(a)*v*(.2+1.2*u),-3.5+(2.0+3.4*r.random())*u,1.25+math.sin(a)*v*(.2+1.0*u)-1.0*u*u);X,Y,k,z=x.at(q)
        if z>.4:c.save();c.translate(X,Y);c.rotate(r.uniform(0,360)+700*u*r.uniform(-1,1));w_,h_=.10*k*r.uniform(.6,1.4),.42*k*r.uniform(.5,1.2);rr(c,-w_,-h_/2,2*w_,h_,.03*k,('E8B23A','D89A2A')[i%2],max(2,.02*k));c.restore()
    x.put(ink,p,1.2,turn2=-10+26*u,turn=.1,shadow=0,lid=1.,eye=1.1,brow=1.3,mouth=(1.,1.25,0),lh=(-.34,.74),rh=(.34,.74),lk='open',rk='open',lft=(-.20,.14),rft=(.20,.10),sway=-.7);lines(c,t,540,860,60,560,'FFFFFF',.6);embers(c,t,20)
    if t<.5:words(c,'CRASH!',540,480,190,'FFE65A',K([(0,.4),(.03,1)],t,.14))
shot('e3',.82,P_('J'),lambda t:Cam((0,lerp(3.4,3.9,t).item(),.95),(0,-3,1.55),lerp(25,21,ease(t/.5)),lerp(-10,6,ease(t/.7))),e3,shake=lambda t:.05*math.exp(-t*6),post=lambda r,c,t:impact(r,1) if t<.034 else impact(r,0) if t<.068 else None)
ST_=lambda n:(.0,7.0+.30*n+.14,.20*(n+1))
def mumst(x,t,k=None,a=0.,n=7,**kw):mums(x,t,k,a,pos=(.15,)+ST_(n)[1:],**kw)
# 12  now the hall
def f1(c,t,x):
    b=t-1.25;y=K([(0,0),(.0,0)],t);z=LV+.02
    x.prop((0,-1.55,LV),lambda c:glowpool(c,1.2)) if t>1.3 else None
    if t<1.35:   # hanging off the top of the door frame by his fingertips
        x.put(ink,(.0,-1.84,1.52+.03*math.sin(t*5)),1.2,turn2=6*math.sin(t*4),back=1,shadow=0,lh=(-.14,1.13),rh=(.14,1.13),lk='fist',rk='fist',ltop=1,rtop=1,lft=(-.05,.02+.06*math.sin(t*8)),rft=(.06,.02-.06*math.sin(t*8)),tilt=5*math.sin(t*3))
    else:
        u=cl((t-1.35)/.30);p=(0,-1.55+.0*u,LV+.10);d=max(0,t-1.65);dz=-.07*math.exp(-d*4)*math.cos(d*16)*(d>0);x.prop((0,-1.5,p[2]+dz),lambda c:(c.scale(.62,1.),board(c,2*math.sin(t*9))));x.put(ink,(0,-1.56,lerp(1.0,LV+.15+dz,inq(u)).item()),1.2,back=1,shadow=0,lft=(-.13,0),rft=(.13,0),bob=-.05-.07*math.exp(-d*5)*(d>0),lh=(-.33,.60+.05*math.sin(t*9)),rh=(.33,.60-.05*math.sin(t*9)),lk='open',rk='open',lean=3*math.sin(t*6),sway=.4*math.sin(t*6))
        X,Y,k,_=x.at((0,-1.75,LV));splash(c,X,Y,.42*k,(t-1.65)/.55,15,9)
    embers(c,t,34)
shot('f1',2.55,P_('H'),lambda t:Cam(lerp((0,-3.75,2.1),(0,-3.35,1.05),ease((t-.95)/.7)),lerp((0,3.0,1.45),(0,3.0,.80),ease((t-.9)/.7)),lerp(19,23,ease((t-.9)/.7)),4*math.sin(t*2)),f1,shake=lambda t:.025*math.exp(-max(0,t-1.65)*7)*(t>1.65));VO+=[('n11','f1',.0),('n12','f1',1.16)]
def surf(x,c,p,t,sd=1,**k):   # riding it, side on, coming along with the camera
    b=.03*math.sin(t*10);x.prop((p[0],p[1],LV),lambda c:glowpool(c,1.3));q=(p[0],p[1],LV+.10+b);r=7*math.sin(t*5)
    X,Y,kk,_=x.at((p[0]-.9*sd,p[1],LV));[splash(c,X,Y,.34*kk,((t*2.6+.25*i)%1.),8,30+i) for i in range(4)];x.prop(q,lambda c:(c.scale(sd,1),board(c,-4-r*.5)));z=dict(side=sd,walk=1,turn=.5*sd,shadow=0,lft=(.17*sd,0),rft=(-.17*sd,0),bob=-.09+.02*math.sin(t*10),lean=sd*(6+r*.5),lh=(.33*sd,.60+.06*math.sin(t*7)),rh=(-.33*sd,.66-.06*math.sin(t*7)),lk='open',rk='open',le=-sd,re=sd,sway=-1.2*sd,lid=.8,ang=8,brow=.2,mouth=(.7,1.25,1.));z.update(k);return x.put(ink,(p[0],p[1]-.01,q[2]+.05),1.2,turn2=-r*.4,**z)
def f2(c,t,x):y=2.6+1.1*t;surf(x,c,(.05+.25*math.sin(t*3),y,0),t,1);streaks(c,t,0,40,'FFFFFF',.55,-4.5 if 0 else 4.5,8);embers(c,t,26)
shot('f2',1.45,P_('K'),lambda t:Cam((-.75+.2*t,-.15+1.7*t,.62+.1*t),(.25,3.3+1.25*t,.85),25,-9+12*ease(t/1.4)),f2)
def f3(c,t,x):   # showing off
    u=cl(t/1.42);y=2.2+2.9*u;z=LV+.15+4*1.15*u*(1-u);X,Y,k,_=x.at((.0,y,z+.55));c.save();c.translate(X,Y);c.rotate(x.cam.roll-360*ease(u));c.translate(0,.55*k);c.save();c.scale(k,k);board(c,-6);c.restore();ink.draw(c,0,-.05*k,1.2*k,side=1,walk=1,turn=.4,shadow=0,lft=(.15,0),rft=(-.15,0),bob=-.12,lean=10,lh=(.05,.36),rh=(-.30,.80),lk='fist',rk='point',lid='happy',mouth=(.9,1.3,1.),brow=.7,sway=-1.);c.restore()
    X,Y,k,_=x.at((0,2.2,LV));splash(c,X,Y,.6*k,t/.6,11,3);streaks(c,t,0,26,'FFFFFF',.45,3.5,8);embers(c,t,24)
shot('f3',1.45,P_('K'),lambda t:Cam((-.85,.1+2.2*t,.50),(.0,2.5+2.6*t,1.25),23,lerp(-14,16,ease(t/1.2))),f3)
def f4(c,t,x):   # Mum is not giving that a ten
    mumst(x,t,None,0,lid=.5,look=(-.3,-.4),brow=K([(0,0),(.35,.6)],t),rh=(.085,.56),lh=K([(0,(-.20,.44)),(.08,(-.20,.70))],t),lk='fist',mouth='smirk' if t>.5 else 'flat')
    X,Y,k,_=x.at((.15,)+ST_(7)[1:]);h=K([(0,.0),(.08,1)],t,.16);cx,cy=X-.34*k,Y-(.72+.66*h)*k;c.save();c.translate(cx,cy);c.rotate(-7+4*math.sin(t*6));c.drawLine(0,0,0,.34*k,Pt(LN,1,.05*k));rr(c,-.20*k,-.22*k,.40*k,.40*k,.05*k,'FFFFFF',.018*k);f=skia.Font(LIL,.36*k);c.drawString('6',-f.measureText('6')/2,.11*k,f,Pt('E2263C'));c.restore();embers(c,t,10)
shot('f4',1.02,P_('T'),lambda t:Cam((-.35+.2*t,6.95,2.42),(.0,9.3,2.55),27,-4+5*t),f4,glow=.22)
# 13  the lava stands up
def brd(x,c,p,t,**k):   # standing on the board, facing us
    x.prop((p[0],p[1],LV),lambda c:glowpool(c,1.0));x.prop((p[0],p[1],LV+.10+.02*math.sin(t*9)),lambda c:(c.scale(.62,1.),board(c,3*math.sin(t*9))));z=dict(shadow=0,lft=(-.11,0),rft=(.11,0),bob=-.05,lh=(-.32,.60),rh=(.32,.62),lk='open',rk='open',tilt=4*math.sin(t*4));z.update(k);x.put(ink,(p[0],p[1]-.01,LV+.15+.02*math.sin(t*9)),1.2,**z)
def g1(c,t,x):
    u=ease((t-.30)/1.15);h=max(.02,2.55*u);p=(.30,1.0,LV-.1);X,Y,k,_=x.at((.30,.9,LV));x.occ(x.at((0,1.0,1))[3],lambda:x.prop(p,lambda c:monster(c,t,h,K([(0,0),(1.40,1.)],t,.25)*.95+.05,(-.5,.7),(K([(0,-.4),(1.3,.35)],t,.4),K([(0,-.4),(1.4,.5)],t,.4)),.98)) if h>.15 else None);[splash(c,X+(i-2)*190,Y,.5*k,((t*1.5+.21*i)%1.),7,50+i) for i in range(5)]
    brd(x,c,(-.52,3.9,0),t,turn=K([(0,.1),(1.35,.6)],t),lid=K([(0,.75),(1.3,1.)],t),look=(K([(0,0),(1.25,.6)],t),K([(0,0),(1.5,.9)],t)),brow=K([(0,.3),(1.3,1.1)],t),mouth='smirk' if t<1.2 else 'dot');embers(c,t,44)
shot('g1',2.45,P_('J'),lambda t:Cam(lerp((.10,6.5,.85),(-.25,6.25,.50),ease(t/2.0)),lerp((-.1,0,1.0),(.05,0,1.95),ease((t-.35)/1.1)),lerp(25,21,ease(t/2)),lerp(6,-7,ease(t/2.2))),g1,shake=lambda t:.022*(t>.35)*(1 if t<1.9 else .4));VO+=[('n13','g1',.04)]
def g2(c,t,x):x.occ(x.at((0,1.6,1))[3],lambda:x.prop((.62,1.6,LV-.5),lambda c:monster(c,t,2.15,.85+.15*math.sin(t*20),(-.6,.6),(.6,.5),1.0)));brd(x,c,(-.28,4.3,0),t,turn=-.1,lid=1.,eye=1.25,brow=1.5,mouth=say_('i6',.04,t,-.5,'wob'),lh=(-.33,.71),rh=(.33,.71),tilt=3*math.sin(t*36),sweat=((-.8,.3),(.8,.45)));embers(c,t,36);lines(c,t,540,980,50,720,'FFF0A0',.5)
shot('g2',2.25,P_('J'),lambda t:Cam(lerp((.05,6.9,.95),(.02,6.15,.88),outq(t/.35)),(.0,1.5,lerp(1.45,1.60,t/2.2).item()),22,K([(0,10),(.05,-5)],t,.3)),g2,shake=lambda t:.012);VO+=[('i6','g2',.04)]
# 14  Mum, on the stairs already
def g3(c,t,x):mumst(x,t,'m3',.10,lid=.6,look=(-.4,-.3),sip=K([(0,0),(1.18,1)],t,.2));embers(c,t,14)
shot('g3',1.62,P_('T'),lambda t:Cam((-.25+.12*t,7.1,2.55),(.12,9.4,2.55),27,3-4*t),g3,glow=.22);VO+=[('m3','g3',.10)]
def g4(c,t,x):   # paddling for his life
    y=1.9+2.0*t;gr=.0+.5*math.sin(t*3);x.occ(x.at((0,y-2.2,1))[3],lambda:x.prop((.15+.1*math.sin(t*7),y-2.15+.35*t,LV-.3),lambda c:monster(c,t*1.5,2.1,.8+.2*math.sin(t*16),(0,.5),(.75+.25*math.sin(t*9),.75-.25*math.sin(t*9)),1.05)))
    brd(x,c,(-.12+.1*math.sin(t*6),y,0),t*1.6,turn=.1,bob=-.20,lean=6*math.sin(t*18),lid=1.,eye=1.15,brow=1.3,mouth=(.9,1.2,-.3),lh=(-.33+.06*math.sin(t*24),.34+.16*math.cos(t*24)),rh=(.33+.06*math.sin(t*24),.34-.16*math.cos(t*24)),lk='flat',rk='flat',sweat=((-.8,.3),(.8,.45)));[splash(c,540+q*260,1500,120,((t*3.2+.5*(q>0))%1.),7,80+q) for q in(-1,1)];streaks(c,t,90,26,'FFF0A0',.4,5,8);embers(c,t,30)
shot('g4',1.60,P_('J'),lambda t:Cam((.35*math.sin(t*4),4.35+2.0*t,.72),(0,1.2+2*t,1.18),22,8*math.sin(t*5.5)),g4,shake=.010)
# 15  you duck
def h1(c,t,x):
    y=2.4+.9*t;u=ease((t-.15)/.55);surf(x,c,(0,y,0),t,1,**(dict(bob=-.24,lean=34,lh=(.20,.34),rh=(-.28,.36),lid=.02,mouth='wob',tilt=10) if t>.16 else {}))
    X=lerp(1750,-1100,u).item();c.save();c.translate(X,760);c.rotate(-8);p=skia.Path();p.moveTo(1700,-120);p.quadTo(700,-260,120,-60)
    for wd,cc in((420,LN),(380,'FF6A14'),(90,'FFC23A')):c.drawPath(p,Pt(cc,1,wd))
    for i in range(4):
        a=math.pi+(-.75+.42*i);ex,ey=120+330*math.cos(a),-40+330*math.sin(a)
        for wd,cc in((190,LN),(156,'FF7A1A')):c.drawLine(120,-40,ex,ey,Pt(cc,1,wd))
        c.drawLine(120+150*math.cos(a),-40+150*math.sin(a),ex,ey,Pt('FFD84A',.9,40))
    c.drawCircle(120,-40,215,Pt('FF7A1A'));c.drawCircle(80,-90,80,Pt('FFD84A'));c.restore();streaks(c,t,0,30,'FFFFFF',.5,4.5,8);embers(c,t,26)
shot('h1',1.02,P_('K'),lambda t:Cam((-.70+.1*t,-.25+1.2*t,.78),(.12,2.9+1.0*t,lerp(1.0,.72,ease(t/.3)).item()),25,lerp(5,-13,ease(t/.8))),h1,shake=lambda t:.018*(.2<t<.8));VO+=[('n14','h1',.0)]
# 16  you run up the wall
def h2(c,t,x):
    d=t*2.6;y=1.6+2.9*t;c_=x.c;X,Y,k,_=x.at((1.22,y,lerp(.75,1.55,outq(t/.5)).item()))
    for i in range(1,6):   # bits of burning wall where his feet were
        a=t-.10*i
        if a>0:X2,Y2,k2,_=x.at((1.28,1.6+2.9*a,lerp(.75,1.55,outq(a/.5)).item()));c.drawCircle(X2,Y2,k2*(.10+.25*(t-a)),Pt('FFC23A',.7*(1-(t-a)/.55),0,8));splash(c,X2,Y2,.16*k2,(t-a)/.5,6,60+i)
    g=gait(d,1,1,age='kid');g.update(lid=.85,ang=12,brow=-.1,mouth=(.8,1.2,.3),shadow=0,lk='fist',rk='fist');c.save();c.translate(X,Y);c.rotate(x.cam.roll-62);ink.draw(c,0,0,1.2*k,**g);c.restore();streaks(c,t,x.cam.roll*.5-10,40,'FFFFFF',.55,4.8,8);embers(c,t,30)
shot('h2',1.55,P_('K'),lambda t:Cam((-.85,-.35+2.55*t,1.05),(1.05,2.3+2.95*t,1.35),23,lerp(0,38,ease(t/.5))),h2,shake=lambda t:.008);VO+=[('n15','h2',.02)]
# 17  and you jump
def h3(c,t,x):
    u=cl((t-.12)/1.95);v=.25*u+.75*ease(u);p=arc((.95,2.6,1.0),(-.35,5.75,.95),.95)(v);my=.6+2.0*u
    x.occ(x.at((0,my,1))[3],lambda:x.prop((.15,my,LV-.15),lambda c:monster(c,t*.5,2.25,1.,(-.3*u,.5),(.85+.1*math.sin(t*3),.95),1.08)))
    x.put(ink,p,1.2,turn2=-16+26*u,shadow=0,turn=K([(0,.5),(.9,-.1)],t,.5),lft=(-.22,.16),rft=(.20,.06),lfr=20,rfr=-30,lh=(-.34,.80),rh=(.32,.84),lk='open',rk='open',lid=1.,eye=1.12,brow=1.3,mouth=(1.,1.25,.2),sway=-1.1,lean=-8)
    r=np.random.default_rng(4)
    for i in range(18):w_=np.array((r.uniform(-1.1,1.1),r.uniform(1.5,6.2),r.uniform(.4,2.6)));X,Y,k,z=x.at(w_+np.array((0,0,.10*t)));s=.05*k*r.uniform(.6,1.8);[c.drawCircle(X,Y,s*q,Pt(cc)) for q,cc in((1.25,LN),(1,('FF8A1E','FFC23A')[i%2]))] if z>.5 else None
shot('h3',2.10,P_('J'),lambda t:(lambda u:Cam(lerp((-.60,7.05,.62),(.35,7.15,.92),u),lerp((.35,3.0,1.45),(-.05,4.0,1.50),u),21,lerp(-15,11,u)))(ease(t/2.1)),h3,slow=.35,post=lambda r,c,t:impact(r,1) if .02<t<.055 else impact(r,0) if .055<=t<.10 else None);VO+=[('n16','h3',.0)]
# 18  made it
def i1_(c,t,x):
    hit=.16;d=t-hit;n=1;p=ST_(n)
    if d<0:x.put(ink,(0,p[1]-.5*(1-t/hit),p[2]+.55*(1-t/hit)),1.2,mouth=(1.,1.1,0),**AIR(1,.8))
    else:x.put(ink,p,1.2,turn=K([(0,.2),(.3,0)],d),lid=1. if d<.45 else 'happy' if t>1.9 else 1.,brow=1.,mouth=say_('i7',.50,t,1.,'smile') if t>.5 else 'wob',**{**LAND(d/.4),**dict(shadow=1),**(dict(lh=(-.26,.94),rh=(.26,.94),lk='fist',rk='fist',ltop=1,rtop=1,bob=.03*abs(math.sin(t*9))) if t>.72 else {})})
    X,Y,k,_=x.at(p);ring(c,X,Y,k*(.1+1.3*cl(d/.3)),k*.05*(1-cl(d/.3)),'FFFFFF',1-cl(d/.3)) if 0<d<.3 else None
    if d>0:[c.drawCircle(X+q*k*(.2+.5*cl(d/.35)),Y-k*.05,k*.10*(1-cl(d/.35)),Pt('FFF6E0',.9)) for q in(-1,1)]
    embers(c,t,16)
    if t>.72:
        r=np.random.default_rng(2)
        for i in range(34):q=t-.72;a=r.uniform(-2.6,-.5);v=r.uniform(500,1500);X2,Y2=540+math.cos(a)*v*q*.8,1100+math.sin(a)*v*q+900*q*q;c.save();c.translate(X2,Y2);c.rotate(q*500*r.uniform(-1,1));c.drawRect(skia.Rect.MakeXYWH(-13,-8,26,16),Pt(('F0507A','F6C445','4FC0B8','FFFFFF','8A5AD8')[i%5]));c.restore()
shot('i1',3.35,P_('T'),lambda t:Cam(lerp((.1,4.65,1.15),(-.15,5.35,1.25),ease(t/2.8)),(.0,7.4,1.05),27,lerp(7,-3,outq(t/.5))),i1_,glow=.22,shake=lambda t:.04*math.exp(-max(0,t-.16)*8)*(t>.16));VO+=[('i7','i1',.42)]
# 19  Mum, above
def i2_(c,t,x):
    mumst(x,t,'m4' if t<1.25 else 'm5',.14 if t<1.25 else 1.66,n=6,lid=K([(0,.75),(1.5,.5)],t),look=(-.1,-.6),sip=K([(0,0),(1.02,1),(1.58,0),(2.75,1)],t,.16),brow=K([(0,.3),(1.6,.0)],t));embers(c,t,10+int(30*cl((t-1.6))))
shot('i2',3.10,P_('T'),lambda t:Cam(lerp((-.2,6.35,1.35),(.05,7.15,2.35),ease(t/2.6)),(.14,9.1,lerp(2.18,2.44,ease(t/2.3)).item()),lerp(25,33,ease((t-1.3)/.5)),-5+5*ease(t/2)),i2_,glow=.22,tint=lambda t:tuple(lerp((1,1,1),(1.12,.86,.74),ease((t-1.7)/.9))));VO+=[('m4','i2',.14),('m5','i2',1.66)]
# 20  ...oh
def i3_(c,t,x):
    g=ease((t-.25)/.55);X,Y,k,_=x.at(ST_(1));c.drawOval(skia.Rect.MakeXYWH(X-.9*k,Y-.10*k,1.8*k,.42*k),Pt('FF8A1E',.95*g,0,.08*k));c.drawOval(skia.Rect.MakeXYWH(X-.6*k,Y-.02*k,1.2*k,.22*k),Pt('FFF0A0',.95*g,0,.05*k));u=cl((t-.82)/.3)
    x.put(ink,(0,ST_(1)[1],ST_(1)[2]+.85*u*(1-.2*u)),1.2,shadow=0,lid=1.,eye=K([(0,1.),(.28,1.3)],t),brow=K([(0,.9),(.28,1.6)],t),look=(0,K([(0,.7),(.28,-.9),(.62,0)],t,.1)),mouth='smile' if t<.25 else 'dot' if t<.80 else (1.,1.3,-.2),**(dict(lh=(-.26,.94),rh=(.26,.94),lk='fist',rk='fist',ltop=1,rtop=1) if t<.3 else dict(lh=(-.15,.55),rh=(.15,.55),lk='fist',rk='fist',ltop=1,rtop=1) if t<.82 else dict(lh=(-.33,.86),rh=(.33,.86),lk='open',rk='open',ltop=1,rtop=1,lft=(-.18,.10),rft=(.18,.10))));[splash(c,X+q*.3*k,Y,.3*k,(t-.82)/.5,10,70+q) for q in(-1,1)];embers(c,t,20+int(40*g));lines(c,t,540,900,50,620,'FFF0A0',.6) if t>.82 else None
shot('i3',1.60,P_('T'),lambda t:Cam(lerp((0,5.55,1.15),(0,6.05,1.15),outq(t/.3)),(0,7.4,1.10+.75*ease((t-.8)/.25)),27,K([(0,0),(.28,5),(.82,-8)],t,.2)),i3_,glow=lambda t:lerp(.3,1.5,ease((t-.2)/.6)).item(),tint=lambda t:tuple(lerp((1.0,1.0,1.0),(1.3,.80,.56),ease((t-.2)/.5))),shake=lambda t:.014*(t>.25))
live.SH=SH;live.VO=VO
if __name__=='__main__':main9(VO,'lava1')
