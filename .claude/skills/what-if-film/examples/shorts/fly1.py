"""THE FLY.   fly1.py - [shot.frame,..] | run"""
import live;from live import *
Q_=os.environ.get('PD','s4');P_=lambda k:f'{Q_}/{k}'
ink=Pup(**dict(INKU,age='kid',topc='3FA06A',logo='F6C445',legc='3E5AB0'));dad=Pup(**DAD);mum=Pup(**MUM)
C_=dict(n1=('s4nar',.22,1.92),n2=('s4nar',2.22,3.76),i1=('s4ink',.14,2.24),n3=('s4nar',4.98,5.88),n4=('s4nar',6.52,7.58),n5=('s4nar',7.90,9.52),n6=('s4nar',9.82,11.28),n7=('s4nar',11.58,13.96),n8=('s4nar',14.28,16.40),d1=('s4dad',.06,1.38),n9=('s4nar',16.78,18.40),n10=('s4nar',18.70,19.86),n11=('s4nar',20.14,21.82),i2=('s4ink',3.42,4.92),n12=('s4nar',22.12,24.02),n13=('s4nar',24.22,25.62),i3=('s4ink',6.06,7.92),n14=('s4nar',25.90,26.86),n15=('s4nar',27.02,28.58),n16=('s4nar',28.86,31.82),m1=('s4mum',.14,.96),i4=('s4ink',8.92,10.12),n17=('s4nar',32.22,34.90),w1=('s4wif',2.36,3.90),f1=('s4fly',2.34,3.84),f2=('s4fly',4.92,6.30))
live.NOCAP|={'i2'};live.CUE.update(C_);CUE.update(C_);say_=lambda k,a,t,*q:cue(k,a,t,*q);SH=[];VO=[]
arc=lambda a,b,h:(lambda u:np.array([a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u+4*h*u*(1-u)]))
NT=dict(tint=(.86,.82,1.08),sat=1.08,ptint=(.98,.96,1.03));DY_=dict()
def shot(nm,d,P,cam,draw,**o):SH.append((nm,d,P,cam,draw,{**NT,**o}))
# ------------------------------------------------ the enemy.  s: pixels for its height
def fly(c,x,y,s,t,rot_=0.,fl=1,lid=.75,ang=14,mouth='smirk',look=(0,0),brow=0.,wing=1,tie=1,arms=None,case=0,apron=0,shades=0,band=0,sad=0):
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(fl*s,s);w=.030
    if wing:   # a blur either side
        f=math.sin(t*90)
        for q in(-1,1):
            for a in((.0,.35,.8) if wing==1 else (.5,)):
                c.save();c.translate(q*.10,-.18);c.rotate(q*(26+46*(a if f>0 else 1-a)));e=skia.Rect.MakeXYWH(-.13,-.78,.26,.72);c.drawOval(e,Pt('D8ECFF',.34 if wing==1 else .8));c.drawOval(e,Pt(LN,.55 if wing==1 else 1,w*.55));c.restore()
    for q in(-1,1):   # legs
        for i in range(2):c.drawLine(q*.14,.22+.06*i,q*(.27+.03*i),.38+.06*i+.02*math.sin(t*16+i+q),Pt(LN,1,w*.9))
    b=skia.Rect.MakeXYWH(-.22,-.12,.44,.56);c.drawOval(b,Pt('4A5AA8' if not apron else '7A4AA8'));c.save();cp=skia.Path();cp.addOval(b);c.clipPath(cp,doAntiAlias=True);[c.drawLine(-.3,.08+.12*i,.3,.08+.12*i,Pt('2F3A7E' if not apron else '5A3080',1,.05)) for i in range(3)];c.drawCircle(-.10,.02,.06,Pt('FFFFFF',.35));c.restore();c.drawOval(b,Pt(LN,1,w))
    if apron:rr(c,-.15,.06,.30,.30,.05,'FFF6E6',w*.7,0);c.drawCircle(0,.18,.04,Pt('F0507A'))
    if tie:p=skia.Path();p.moveTo(-.035,-.02);p.lineTo(.035,-.02);p.lineTo(.055,.20);p.lineTo(0,.27);p.lineTo(-.055,.20);p.close();c.drawPath(p,Pt('E2263C'));c.drawPath(p,Pt(LN,1,w*.6))
    for q in(-1,1):
        h=(arms or {}).get(q,(q*.30,.16));c.drawLine(q*.17,.04,h[0],h[1],Pt(LN,1,.055));c.drawLine(q*.17,.04,h[0],h[1],Pt('6A7AC8' if not apron else '9A6AC8',1,.026));c.drawCircle(h[0],h[1],.045,Pt('F3EAF6'));c.drawCircle(h[0],h[1],.045,Pt(LN,1,w*.6))
    if case:h=(arms or {}).get(1,(.30,.16));rr(c,h[0]-.11,h[1]+.03,.22,.16,.03,'9A5E34',w*.7,0);c.drawLine(h[0]-.04,h[1]+.03,h[0]+.04,h[1]+.03,Pt(LN,1,w));c.drawCircle(h[0],h[1]+.10,.016,Pt('F6C445'))
    hd=skia.Rect.MakeXYWH(-.24,-.50,.48,.44);c.drawOval(hd,Pt('6A7AC8' if not apron else '9A6AC8'));c.drawOval(hd,Pt(LN,1,w))
    for q in(-1,1):   # a great many eyes, in two lots
        ex,ey=q*.185,-.345;c.drawCircle(ex,ey,.175,Pt('E2263C' if not apron else 'F0668E'));c.save();cp=skia.Path();cp.addCircle(ex,ey,.175);c.clipPath(cp,doAntiAlias=True);[c.drawCircle(ex-.15+.075*i+(.037 if j%2 else 0),ey-.14+.066*j,.026,Pt('FFFFFF',.20)) for i in range(5) for j in range(5)];c.drawCircle(ex+.05*look[0],ey+.05*look[1],.062,Pt(LN));c.drawCircle(ex+.05*look[0]-.02,ey+.05*look[1]-.022,.020,Pt('FFFFFF'))
        if lid<1:c.save();c.translate(ex,ey);c.rotate(q*ang);c.drawRect(skia.Rect.MakeXYWH(-.25,-.30,.50,.30-.175+.35*(1-lid)),Pt('5260B0' if not apron else '7E50B0'));c.drawLine(-.25,-.175+.35*(1-lid),.25,-.175+.35*(1-lid),Pt(LN,1,w));c.restore()
        c.restore();c.drawCircle(ex,ey,.175,Pt(LN,1,w));c.drawLine(ex-q*.14,ey-.21-.05*brow+.01*ang*.3,ex+q*.13,ey-.25-.05*brow-(.03 if not sad else -.05),Pt(LN,1,.045))
    if shades:[rr(c,q*.185-.155,-.43,.31,.17,.06,'1F0A3C',w*.8,0) for q in(-1,1)];c.drawLine(-.06,-.38,.06,-.38,Pt(LN,1,w*1.3));[c.drawLine(q*.185-.10,-.34,q*.185-.02,-.41,Pt('FFFFFF',.8,.022)) for q in(-1,1)]
    my=-.125
    if mouth=='smirk':p=skia.Path();p.moveTo(-.07,my);p.quadTo(.0,my+.045,.09,my-.035);c.drawPath(p,Pt(LN,1,w*1.1))
    elif mouth=='flat':c.drawLine(-.06,my,.06,my,Pt(LN,1,w*1.1))
    elif mouth=='sad':p=skia.Path();p.moveTo(-.07,my+.02);p.quadTo(0,my-.035,.07,my+.02);c.drawPath(p,Pt(LN,1,w*1.1))
    elif mouth=='dot':c.drawCircle(0,my,.022,Pt(LN))
    else:
        o=mouth[0] if isinstance(mouth,tuple) else .6;e=skia.Rect.MakeXYWH(-.075*mouth[1],my-.03,.15*mouth[1],.04+.11*o);c.drawOval(e,Pt('3A0838'));c.drawOval(e,Pt(LN,1,w*.8))
    for q in(-1,1):c.drawLine(q*.05,-.49,q*.10,-.62,Pt(LN,1,w*.8));c.drawCircle(q*.10,-.63,.024,Pt(LN))
    if band:c.drawLine(-.23,-.44,.23,-.44,Pt('F6F3FA',1,.05))
    c.restore()
def flyw(x,c,p,sz,t,**k):X,Y,kk,_=x.at(p);fly(c,X,Y,sz*kk,t,**k);return X,Y,sz*kk
def hband(c,t,sway=1.):   # his red headband, tails flying.  after ink has been put
    P=ink;a,b=P.P(P.h(-.93,.36)),P.P(P.h(.93,.36));m=P.P(P.h(0,.47));k=P.k;p=skia.Path();p.moveTo(a);p.quadTo(m.x(),m.y(),b.x(),b.y());c.drawPath(p,Pt(LN,1,.066*k));c.drawPath(p,Pt('E2263C',1,.047*k))
    for i,(l,u) in enumerate(((.34,.02),(.28,.10))):q=skia.Path();q.moveTo(b);q.cubicTo(b.x()+.10*k,b.y()+(-.06+.05*math.sin(t*9+i))*k*sway,b.x()+.20*k,b.y()+(u+.08*math.sin(t*9+1+i))*k*sway,b.x()+l*k,b.y()+(u+.05*math.sin(t*9+2+i))*k*sway);c.drawPath(q,Pt(LN,1,.060*k));c.drawPath(q,Pt('E2263C',1,.042*k))
def paperroll(c,P,h,d=(.5,1),L=.40):   # a rolled newspaper, in the fist
    a=P.P(h);b=P.P((h[0]+d[0]*L,h[1]+d[1]*L));z=P.P((h[0]-d[0]*L*.25,h[1]-d[1]*L*.25));k=P.k;c.drawLine(z,b,Pt(LN,1,.105*k));c.drawLine(z,b,Pt('FBF6EA',1,.085*k));[c.drawLine(z.x()+(b.x()-z.x())*u,z.y()+(b.y()-z.y())*u,z.x()+(b.x()-z.x())*(u+.10),z.y()+(b.y()-z.y())*(u+.10),Pt('8A7AA8',.9,.022*k)) for u in(.1,.3,.5,.7,.86)];P.hand(h,d,'fist',-1)
def dust(c,t,n=40,a=.5,col='E8D8C0'):r=np.random.default_rng(12);[c.drawCircle((r.uniform(0,W)+40*math.sin(t+i))%W,(r.uniform(0,H)-60*t*r.uniform(.3,1))%H,r.uniform(2,7),Pt(col,a*r.uniform(.3,1))) for i in range(n)]
def trail(c,L,col='FFFFFF',w=10):
    for i in range(1,len(L)):c.drawLine(*L[i-1],*L[i],Pt(col,i/len(L)*.9,w*i/len(L)))
ME=(-.9,-.2,.02)
# ------------------------------------------------ shots
def a1(c,t,x):   # one eye
    op=t>.62;x.put(ink,(0,.2,0),1.2,shadow=0,turn=0,lid=.02 if not op else K([(.0,.35),(.06,1.)],t-.62),ang=0 if not op else 10,brow=0 if not op else -.2,mouth='flat',look=(K([(0,0),(.95,-.9),(1.3,.9)],t),0),tilt=0)
    u=(t-.18)/.5
    if 0<u<1:X=lerp(-300,1500,u).item();fly(c,X,980-260*math.sin(u*3.1),620,t,rot_=18)
    u=(t-1.05)/.62
    if 0<u<1:fly(c,lerp(1400,-300,u).item(),1160+200*math.sin(u*5),420,t,rot_=-16,fl=-1)
shot('a1',1.80,P_('rA'),lambda t:Cam((0,lerp(-.70,-.62,t/1.8).item(),.99+.0*t),(0,.2,1.01),30,lerp(-7,5,ease((t-.6)/.15))),a1,soft=2.);VO+=[('n1','a1',.04)]
def a2(c,t,x):   # a stand-off
    x.put(ink,(-1.15,.1,.02),1.2,side=0,turn=.55,lid=.62,ang=14,brow=-.3,mouth='flat',lh=(-.20,.40+.01*math.sin(t*9)),rh=(.20,.40-.01*math.sin(t*9)),lk='open',rk='open',lft=(-.10,0),rft=(.10,0),look=(.6,.1));hband(c,t);flyw(x,c,(1.25,.3,1.02+.04*math.sin(t*7)),.34,t,fl=-1,look=(.5,0));r=ease(t/1.6)
    X,Y,k,_=x.at((lerp(-2.6,2.6,t/1.7).item(),-1.2,.10));c.save();c.translate(X,Y);c.rotate(t*420);sock(c,0,0,.0026*k,0);c.restore()
shot('a2',1.72,P_('rB'),lambda t:Cam(lerp((-.1,-2.9,.34),(.1,-3.3,.42),ease(t/1.7)),(.05,.3,.86),23,lerp(-9,3,ease(t/1.7))),a2);VO+=[('n2','a2',.04)]
def a3(c,t,x):   # we end this.  tonight
    fl=1. if .98<t<1.06 or 1.14<t<1.19 else 0.;x.put(ink,(0,.3,0),1.2,shadow=0,turn=.12,lid=K([(0,.85),(.98,.55)],t),ang=16,brow=-.4,mouth=say_('i1',.06,t,-.5,'flat'),lh=(-.17,.42),rh=(.17,.42),lk='fist',rk='fist',sway=.5*math.sin(t*6),tilt=K([(0,-4),(.98,3)],t));hband(c,t,1.2)
    if fl:c.drawRect(skia.Rect.MakeWH(W,H),Pt('E8F0FF',.55))
shot('a3',2.26,P_('rA'),lambda t:Cam(lerp((.55,-1.25,.34),(-.35,-.85,.60),ease(t/2.1)),(0,.3,lerp(.95,1.02,t/2.2).item()),27,lerp(12,-7,ease(t/2.1))),a3,tint=lambda t:(1.3,1.35,1.6) if .98<t<1.06 or 1.14<t<1.19 else (.80,.77,1.06));VO+=[('i1','a3',.06)]
def slip(c,X,Y,s,r_,col='F2A03A'):
    c.save();c.translate(X,Y);c.rotate(r_);c.scale(s,s);p=skia.Path();p.moveTo(-.50,.06);p.cubicTo(-.58,-.12,-.40,-.20,-.20,-.16);p.cubicTo(.0,-.42,.34,-.36,.50,-.12);p.cubicTo(.60,.02,.54,.10,.44,.12);p.lineTo(-.40,.12);p.close();c.drawPath(p,Pt(col));c.save();c.clipPath(p,doAntiAlias=True);[c.drawLine(.02+.14*i,-.5,.10+.14*i,.2,Pt(mix(col,'FFFFFF',.35),1,.05)) for i in range(4)];c.restore();c.drawPath(p,Pt(LN,1,.035));rr(c,-.52,.08,1.06,.09,.04,'FFFFFF',.026,0);c.drawOval(skia.Rect.MakeXYWH(-.46,-.16,.30,.16),Pt('5A2E1E'));c.drawCircle(.18,-.33,.09,Pt('FFFFFF'));c.drawCircle(.18,-.33,.09,Pt(LN,1,.026));c.restore()
def thr(which):
    def f(c,t,x):   # wind up, whip, and it fills the screen
        r=.26;u=(t-r)/.10;q=-1 if which else 1
        x.put(ink,(0,.4,0),1.2,shadow=0,side=0,turn=K([(0,.1),(.08,q*.6),(r,-q*.3)],t,.10),lid=.7,ang=16,brow=-.4,mouth=(.9,1.2,-.4),lean=K([(0,0),(.08,-q*16),(r,q*20)],t,.10),**({'rh':K([(0,(.17,.44)),(.08,(.30,.86)),(r,(-.02,.56))],t,.08),'rk':'fist','re':1,'lh':(-.28,.56),'lk':'open'} if q>0 else {'lh':K([(0,(-.17,.44)),(.08,(-.30,.86)),(r,(.02,.56))],t,.08),'lk':'fist','le':-1,'rh':(.28,.56),'rk':'open'}),rtop=1,ltop=1);hband(c,t,1.5)
        if t<r:h=ink.P((.30,.86) if q>0 else (-.30,.86));slip(c,h.x()+20*q,h.y()-60,.30*ink.k,-60*q)
        else:v=(t-r)/.42;s=lerp(.3*ink.k,3300,inq(v)).item();slip(c,lerp(540,560,v).item(),lerp(900,1000,v).item(),s,q*(-60+900*v),'F2A03A' if which==0 else '4FC0B8');lines(c,t,540,960,56,480,'FFFFFF',.7)
    return f
shot('b1',.80,P_('rA'),lambda t:Cam(lerp((.3,-1.7,.75),(0,-1.25,.9),ease(t/.3)),(0,.4,.95),25,K([(0,-6),(.08,10),(.26,-10)],t,.12)),thr(0));VO+=[('n3','b1',.0)]
def b2(c,t,x):   # it dodges.  slowly.  on purpose
    u=cl(t/1.6);X,Y,k,_=x.at((.2,.2,1.3));b=ease((u-.18)/.3)*(1-ease((u-.72)/.25));fly(c,X+30*b,Y+120*b,.62*k,t*.35,rot_=-82*b,lid=.55,ang=4,brow=.3,mouth='smirk',look=(0,0),wing=1,arms={-1:(-.42,-.05),1:(.42,-.05)} if b>.3 else None)
    for i in range(6):v=u*1.5-.25-.05*(5-i);slip(c,lerp(1500,-500,v).item(),lerp(560,720,v).item(),330,-420*v,'F2A03A') if i==5 else c.drawOval(skia.Rect.MakeXYWH(lerp(1500,-500,v).item()-160,lerp(560,720,v).item()-90,320,180),Pt('FFE0B0',.10*i))
    for j in range(3):ring(c,lerp(1500,-500,u*1.5-.25-.10*j).item(),640,90+70*j,5,'FFFFFF',.5-.14*j)
shot('b2',1.66,P_('rA'),lambda t:Cam((.2+1.5*math.sin(-.85+.95*t),.2-1.5*math.cos(-.85+.95*t),1.15+.15*t),(.2,.2,1.25),26,lerp(-14,16,t/1.25)),b2,slow=.3);VO+=[('n4','b2',.10)]
shot('b3',1.66,P_('rA'),lambda t:Cam(lerp((-.4,-1.7,.7),(0,-1.2,.92),ease(t/.3)),(0,.4,.95),25,K([(0,6),(.08,-10),(.26,10)],t,.12)),thr(1));VO+=[('n5','b3',.0)]
def b4(c,t,x):   # enjoying this
    a=t*6;X,Y,k=flyw(x,c,(.1+.30*math.sin(a*.5),.3,1.25+.12*abs(math.sin(a))),.60,t,rot_=14*math.sin(a),shades=1,mouth=(.5,1.2),arms={-1:(-.34,-.22-.10*math.sin(a)),1:(.34,-.22+.10*math.sin(a))})
    for i in range(6):q=(t*1.1+i/6)%1;c.save();c.translate(X+(i-2.5)*150+40*math.sin(t*5+i),Y-200-500*q);c.rotate(15*math.sin(t*6+i));c.drawCircle(0,0,20,Pt(('FFE65A','6FE3FF','FF9AD8')[i%3],1-q));c.drawLine(17,0,17,-76,Pt(('FFE65A','6FE3FF','FF9AD8')[i%3],1-q,9));c.drawLine(17,-76,50,-58,Pt(('FFE65A','6FE3FF','FF9AD8')[i%3],1-q,12));c.restore()
    hue=('FF5A8A','5AD8FF','FFE65A','8CF07A')[int(t*2.6)%4];c.saveLayerAlpha(None,52);c.drawRect(skia.Rect.MakeWH(W,H),Pt(hue));c.restore()
shot('b4',1.85,P_('rA'),lambda t:Cam(lerp((.3,-1.3,1.0),(-.2,-1.0,1.25),t/1.5),(.1,.3,1.30),26,9*math.sin(t*6)),b4);VO+=[('n6','b4',.02)]
def b5(c,t,x):   # the score so far
    flyw(x,c,(.95,1.75,1.62),.52,t,wing=.5,lid=.55,mouth='smirk',look=(-.5,.2),arms={-1:(-.34,-.20+.06*math.sin(t*12)),1:(.28,.16)});x.put(ink,(-.55,.4,.02),1.2,turn=.5,lid=.55,ang=10,brow=-.1,mouth='flat',lh=(-.17,.42),rh=(.17,.42),look=(.5,.1));hband(c,t)
    u=K([(0,-420),(.10,0)],t,.2);c.save();c.translate(540,520+u);rr(c,-400,-150,800,300,34,'241C54',16);[c.drawCircle(q*360,p*112,13,Pt('F6C445')) for q in(-1,1) for p in(-1,1)];f=skia.Font(LIL,74);f2_=skia.Font(LIL,190)
    for X,n,v,cc in((-205,'YOU','0','6FE3FF'),(205,'FLY','1' if t<.62 else '2','FF6A7A')):c.drawString(n,X-f.measureText(n)/2,-62,f,Pt(cc));k=1+.5*math.exp(-max(0,t-.62)*12)*(t>.62)*(X>0);c.save();c.translate(X,40);c.scale(k,k);c.drawString(v,-f2_.measureText(v)/2,72,f2_,Pt('FFFFFF'));c.restore()
    c.drawLine(0,-100,0,100,Pt('FFFFFF',.35,8));c.restore()
shot('b5',1.42,P_('rB'),lambda t:Cam(lerp((-1.5,-2.2,.75),(-1.0,-2.5,.85),t/1.4),(.15,1.0,1.18),24,lerp(6,-3,t/1.4)),b5)
# a whole life of training
def tr1(c,t,x):b=.5+.5*math.sin(t*15);x.put(ink,(0,.2,-.02),1.2,shadow=0,turn=.1,lid=.35,ang=14,brow=-.3,mouth=(.5,1.2,-.5),lh=(-.30,.72+.26*b),rh=(.30,.72+.26*b),lk='fist',rk='fist',bob=-.08*(1-b),sweat=((-.8,.3),(.8,.4)),ltop=1,rtop=1);hband(c,t);a,d=ink.P((-.30,.72+.26*b)),ink.P((.30,.72+.26*b));m=(a.y()+d.y())/2;c.drawLine(a.x()-170,m,d.x()+170,m,Pt(LN,1,34));c.drawLine(a.x()-170,m,d.x()+170,m,Pt('C8CCD8',1,20));[rr(c,(a.x()-250 if q<0 else d.x()+170),m-130,80,260,24,'8A5AD8',10) for q in(-1,1)];[ink.hand((q*.30,.72+.26*b),(0,1),'fist',-q) for q in(-1,1)]
def fist_(c):   # knuckles first
    c.drawCircle(0,0,66,Pt('FFFFFF',.28));rr(c,-44,-40,88,80,26,'F6EEF8',8,0);[rr(c,-43+21.5*i,-44,22,44,10,'F6EEF8',7,0) for i in range(4)];rr(c,-34,6,56,26,13,'F6EEF8',7,0)
def tr2(c,t,x):   # a flurry at nothing
    f=int(t*15);x.put(ink,(0,.3,0),1.2,shadow=0,turn=.2,lid=.6,ang=16,brow=-.4,mouth=(.9,1.2,-.4),lh=(-.05+.30*(f%2),.62),rh=(.35-.30*(f%2),.60),lk='fist',rk='fist',ltop=1,rtop=1,tilt=4*(-1)**f);hband(c,t,1.5);r=np.random.default_rng(f)
    for _ in range(6):a_=r.uniform(0,6.28);X,Y=540+math.cos(a_)*r.uniform(300,430),900+math.sin(a_)*r.uniform(330,520);c.save();c.translate(X,Y);q=r.uniform(1.5,2.3);c.scale(q,q);c.rotate(r.uniform(-25,25));fist_(c);c.restore()
    lines(c,t,540,900,44,560,'FFFFFF',.6)
def tr3(c,t,x):   # a catch, blindfold, with chopsticks
    x.put(ink,(0,.3,0),1.2,shadow=0,turn=0,lid=.02,brow=-.2,mouth='flat',rh=K([(0,(.17,.44)),(.18,(.20,.80))],t,.08),rk='fist',re=-1,lh=(-.10,.44),lk='flat',rtop=1);hband(c,t,.5);h=ink.P((.20,.80));[c.drawLine(h.x()+6*q,h.y()+20,h.x()-90+30*q,h.y()-250+30*q,Pt(LN,1,16)) or c.drawLine(h.x()+6*q,h.y()+20,h.x()-90+30*q,h.y()-250+30*q,Pt('E8A85A',1,8)) for q in(-1,1)];ink.hand((.20,.80),(-.3,1),'fist',-1)
    if t>.18:X,Y=h.x()-92,h.y()-270;c.drawCircle(X,Y,34,Pt('F6C445'));c.drawCircle(X,Y,34,Pt(LN,1,8));[c.drawLine(X+math.cos(a)*56,Y+math.sin(a)*56,X+math.cos(a)*92,Y+math.sin(a)*92,Pt('FFFFFF',.95,9)) for a in np.arange(8)*.785]
GOLD=dict(tint=(1.18,.92,.62),sat=.75,ptint=(1.04,.94,.80))
shot('t1',.86,P_('rA'),lambda t:Cam(lerp((.5,-1.9,.5),(.1,-1.5,.7),t/.86),(0,.3,1.05),25,-10),tr1,**GOLD);VO+=[('n7','t1',.0)]
shot('t2',.80,P_('rB'),lambda t:Cam(lerp((-.6,-1.6,1.3),(.1,-1.35,1.1),t/.8),(0,.3,.95),25,10),tr2,shake=.008,**GOLD)
shot('t3',.88,P_('rA'),lambda t:Cam(lerp((0,-1.2,.9),(0,-.9,1.05),t/.88),(0,.3,1.12),26,-5),tr3,**GOLD)
def t4(c,t,x):   # you haven't
    X,Y,k,_=x.at((-1.10,1.18,.60));br=math.sin(t*3.2);c.save();c.translate(X,Y);c.rotate(x.cam.roll-90);ink.rt=0.;ink.draw(c,0,0,1.2*k,side=1,turn=.3,shadow=0,lid=.02,mouth=(.45+.35*br,.8,-.1),tilt=4,lean=1.2*br,lft=(-.035,0),rft=(-.03,.20),walk=1,lh=(-.20,.36),rh=(.09,.40),lk='relax',rk='flat',ra=-64,le=1,re=-1,rtop=1,rfr=-80);c.restore()
    hx,hy,_,_=x.at((-2.10,1.0,.95));bb=.06*k*(1+.8*br);c.drawCircle(hx+.22*k,hy+.05*k,max(3,bb),Pt('BFE8FF',.6));c.drawCircle(hx+.22*k,hy+.05*k,max(3,bb),Pt('FFFFFF',.9,5))
    for i in range(3):u=((t*.6+i/3)%1.);f=skia.Font(LIL,k*(.10+.16*u));[c.drawString('Z',hx+k*(.1*i+.25*u),hy-k*(.15+.8*u),f,Pt(cc,1-u,wd)) for cc,wd in((LN,k*.04),('FFFFFF',0))]
    flyw(x,c,(-.55+.25*math.sin(t*2.2),.9,1.45+.1*math.sin(t*3)),.22,t,fl=-1,look=(.5,.6),lid=.6)
shot('t4',2.18,P_('rA'),lambda t:Cam(lerp((-1.6,-1.5,1.05),(-1.35,-1.15,1.15),t/2.2),(-1.45,1.2,.88),26,0),t4,tint=(.92,.90,1.02),ptint=(1,1,1));VO+=[('n8','t4',.02)]
# he needs a weapon
def d1(c,t,x):
    g=.42;p=(-1.9,1.15,-.02);tk=t>g;x.put(dad,(-1.9,1.20,.04),1.74,shadow=0,sit=.0,turn=K([(0,0),(g+.35,.45)],t),lid=K([(0,.65),(g,1.),(g+.5,.55)],t),brow=K([(0,0),(g,1.1),(g+.5,-.1)],t),mouth=say_('d1',.72,t,-.1,'flat'),look=(K([(0,0),(g+.35,.6)],t),0 if tk else -.6),lh=(-.17,.52),rh=(.17,.52),lk='fist',rk='fist')
    if not tk:news(c,dad,.50,.19,.27)
    u=(t-g+.16)/.42;X0=lerp(-2.6,2.2,u).item()
    if 0<u<1.2:g_=gait(t*6./1.2,1,1,age='kid');g_.update(lid=.7,ang=14,brow=-.2,mouth='flat',shadow=1,rh=(.34,.72),rk='fist');x.put(ink,(X0,.35,.02),1.2,**g_);hband(c,t,1.4);paperroll(c,ink,(.34,.72),(.7,1),.34) if tk else None
    if tk and u>1.:flyw(x,c,(-.75+.1*math.sin(t*5),.9,1.55),.20,t,fl=-1,look=(.6,.3),mouth='smirk')
shot('d1',2.14,P_('rA'),lambda t:Cam(lerp((-1.3,-1.9,1.25),(-1.65,-1.2,1.20),ease((t-.5)/.8)),(-1.75,1.2,1.0),26,lerp(5,-3,t/2)),d1);VO+=[('d1','d1',.72)]
def d2(c,t,x):   # very still.  very still
    h=.95;d=t-h;x.put(dad,(-1.9,1.20,.04),1.74,shadow=0,sit=.0,turn=0,lid=.6 if d<0 else .02 if d<.55 else .45,mouth='flat',brow=K([(0,.0),(.5,.9)],t) if d<0 else -.1,look=(0,.9) if .3<t<h else (0,0),lh=(-.17,.42),rh=(.17,.42),lk='relax',rk='relax',tilt=0 if d<0 else 12*math.exp(-d*4)*math.cos(d*20));q=dad.P(dad.h(0,1.16))
    if d<0:fly(c,q.x(),q.y()+10,.15*dad.k,t,wing=.5,lid=.6,mouth='smirk',look=(.6,0),arms={-1:(-.10,.14+.03*math.sin(t*26)),1:(.10,.14-.03*math.sin(t*26))})
    else:X,Y,k,_=x.at((-1.0,.9,1.75+.3*math.sin(t*5)));fly(c,X,Y,.24*k,t,lid=.5,mouth=(.5,1.2),fl=-1,look=(.6,.3),rot_=10*math.sin(t*9));a,b=dad.P(dad.h(-1.0,-.05)),dad.P(dad.h(1.0,.28));c.drawLine(a,b,Pt('FF9AA8',.85,.16*dad.k*.5)) if d>.12 else None
    w=K([(0,(.30,.80)),(h-.28,(.34,.92)),(h,(-.06,.72))],t,.09);x.put(ink,(-1.05,.80,.02),1.2,turn=-.6,lid=.6 if d<.2 else 1.,ang=16 if d<.2 else 0,brow=-.4 if d<.2 else 1.4,mouth='flat' if d<.2 else 'wob',lh=(-.22,.5),rh=w,rk='fist',lk='open',re=1 if d<0 else -1,rtop=1);hband(c,t);paperroll(c,ink,w,(.3,1) if d<0 else (-1,.34),.44)
    if 0<d<.3:X,Y=q.x(),q.y()+.18*dad.k;[c.drawLine(X+math.cos(a)*60,Y+math.sin(a)*60,X+math.cos(a)*(120+700*d),Y+math.sin(a)*(120+700*d),Pt('FFFFFF',1,16)) for a in np.arange(12)*.5236];words(c,'THWAP!',540,480,200,'FFE65A',K([(0,0),(.0,1)],d,.13))
shot('d2',2.20,P_('rA'),lambda t:Cam(lerp((-1.7,-1.5,1.15),(-1.55,-1.05,1.25),ease(t/.9)),(-1.55,1.1,1.16),26,lerp(3,-3,t/2.2)),d2,shake=lambda t:.03*math.exp(-max(0,t-.95)*8)*(t>.95))
# the curtains go first
def e1(c,t,x):   # one big swing
    u=ease(t/1.05);T0=np.array((.35,.9,3.5));L_=2.1;a=math.radians(lerp(-52,50,u).item());B=T0+np.array((L_*math.sin(a),-.5*math.sin(u*3.1),-L_*math.cos(a)));A_=x.at(T0);X,Y,k,_=x.at(B)
    p=skia.Path();n=9;W1=.34*k;dx,dy=X-A_[0],Y-A_[1];m=math.hypot(dx,dy);nx,ny=-dy/m,dx/m;p.moveTo(A_[0]-nx*W1*.5,A_[1]-ny*W1*.5);p.lineTo(A_[0]+nx*W1*.5,A_[1]+ny*W1*.5);p.quadTo((A_[0]+X)/2+nx*W1,(A_[1]+Y)/2+ny*W1,X+nx*W1*.35,Y+ny*W1*.35);p.lineTo(X-nx*W1*.35,Y-ny*W1*.35);p.quadTo((A_[0]+X)/2-nx*W1*.3,(A_[1]+Y)/2,A_[0]-nx*W1*.5,A_[1]-ny*W1*.5);p.close();c.drawPath(p,Pt('2E9A94'));[c.drawLine(A_[0]+nx*W1*q,A_[1]+ny*W1*q,X+nx*W1*q*.6,Y+ny*W1*q*.6,Pt('1F6A70',1,.02*k)) for q in(-.25,0,.25)];c.drawPath(p,Pt(LN,1,max(4,.016*k)))
    an=math.degrees(math.atan2(dx,dy));c.save();c.translate(X,Y);c.rotate(-an*.8);ink.rt=0.;ink.draw(c,0,1.30*k,1.2*k,side=1,walk=1,turn=.55,shadow=0,lh=(-.06,1.14),rh=(.30,.84),lk='fist',rk='fist',le=-1,ltop=1,lback=0,lft=(.20,.16),rft=(.04,.10),lfr=20,rfr=-20,lean=-14,mouth=(1.,1.25,.4),lid=.7,ang=14,brow=-.3,tilt=-6);hband(c,t,1.6);paperroll(c,ink,(.30,.84),(.6,1),.36);c.restore()
    flyw(x,c,B+np.array((.95,-.1,.55-.5*math.sin(u*3))),.26,t,rot_=20,fl=1,look=(-.7,.2),mouth='smirk',lid=.6);streaks(c,t,-10,24,'FFFFFF',.5) if t<1.05 else None
    if t>1.08:
        v=t-1.08;r=np.random.default_rng(4);X,Y,k,_=x.at((1.9,1.2,1.0));[c.drawCircle(X+r.uniform(-1,1)*k*1.5*outq(v/.4),Y+r.uniform(-1,1)*k*1.2*outq(v/.4),.34*k*r.uniform(.6,1.2)*(1-.5*cl(v/.6)),Pt('E8D8C8',.95*(1-cl(v/.6)))) for _ in range(16)];words(c,'CRASH!',540,600,230,'FFE65A',K([(0,0),(.0,1)],v,.13))
shot('e1',1.68,P_('rA'),lambda t:(lambda u:Cam(lerp((-.9,-3.3,1.2),(1.0,-3.1,1.35),u),lerp((-.7,.7,1.35),(1.3,.8,1.45),u),24,lerp(-18,20,u)))(ease(t/1.05)),e1,shake=lambda t:.05*math.exp(-max(0,t-1.08)*7)*(t>1.08));VO+=[('n9','e1',.0)]
def e2(c,t,x):   # then the kitchen
    r=np.random.default_rng(7);y=-.4
    for i in range(13):   # everything in the air
        a=r.uniform(0,6.28);P0=np.array((r.uniform(-1.7,1.7),r.uniform(-.8,1.8),r.uniform(.6,2.6)));p=P0+np.array((.3*math.sin(t*3+i),0,.5*math.sin(t*4+i*2)));X,Y,k,z=x.at(p);c.save();c.translate(X,Y);c.rotate(t*300*(-1)**i+i*40);s_=k*.17
        if i%3==0:c.drawCircle(0,0,s_,Pt('FFFFFF'));c.drawCircle(0,0,s_,Pt(LN,1,s_*.13));c.drawCircle(0,0,s_*.6,Pt('9AC8F0',1,s_*.12))
        elif i%3==1:c.drawLine(s_*.8,0,s_*2.1,0,Pt(LN,1,s_*.5));c.drawLine(s_*.8,0,s_*2.1,0,Pt('E2463E',1,s_*.28));c.drawCircle(0,0,s_,Pt('5A5A78'));c.drawCircle(0,0,s_,Pt(LN,1,s_*.13));c.drawCircle(-s_*.2,-s_*.2,s_*.35,Pt('8A8AAA'))
        else:rr(c,-s_*.5,-s_*.6,s_,s_*1.2,s_*.2,('F0668E','F6C445')[i%2],s_*.13,0);c.drawCircle(s_*.7,0,s_*.32,Pt(LN,1,s_*.2))
        c.restore()
    a=t*900;X,Y,k,_=x.at((-.1+.3*math.sin(t*6),.1,1.05));c.save();c.translate(X,Y);c.rotate(a*.55);ink.rt=0.;ink.draw(c,0,.6*k,1.2*k,side=1,walk=1,turn=.5,shadow=0,lft=(.22,.14),rft=(-.24,.10),lh=(-.28,.62),rh=(.34,.66),lk='open',rk='fist',lid=.6,ang=14,mouth=(1.,1.25,-.2),brow=-.2);hband(c,t,1.6);paperroll(c,ink,(.34,.66),(1,.4),.40);c.restore()
    flyw(x,c,(.95*math.sin(t*7),-.3,1.35+.5*math.cos(t*9)),.26,t,rot_=40*math.sin(t*7),fl=-1,look=(.5,0));lines(c,t,540,960,40,600,'FFFFFF',.5)
shot('e2',1.60,P_('kK'),lambda t:Cam(lerp((-.7,-3.0,.8),(.7,-2.7,1.5),t/1.35),(0,.3,1.15),24,lerp(-20,24,t/1.35)),e2,shake=.012,tint=(.96,.92,1.06));VO+=[('n10','e2',.0)]
def e4(c,t,x):   # it could be any of them
    Y0=1.12;x.put(ink,(.0,1.15,-.02),1.2,shadow=0,turn=K([(0,-.5),(.55,.5),(1.05,0)],t),lid=St([(0,.5),(1.62,1.)],t),ang=12,brow=K([(0,-.3),(1.62,1.)],t),mouth=St([(0,'flat'),(1.62,'dot')],t),look=(K([(0,-.6),(.55,.6),(1.05,0)],t),-.5),tilt=K([(0,-8),(.55,8),(1.05,0)],t),lh=(-.17,.42),rh=(.17,.42));hband(c,t*.4,.5)
    X,Y,k,_=x.at((0,.45,.66));p=skia.Path();p.moveTo(-.62*k+X,Y-.06*k);p.quadTo(X-.5*k,Y+.42*k,X,Y+.42*k);p.quadTo(X+.5*k,Y+.42*k,X+.62*k,Y-.06*k);p.close();c.drawOval(skia.Rect.MakeXYWH(X-.62*k,Y-.20*k,1.24*k,.30*k),Pt('3E86D8'));r=np.random.default_rng(5);L=sorted([(r.uniform(-.48,.48),r.uniform(-.15,.02)) for _ in range(46)],key=lambda q:q[1])
    for i,(a,b) in enumerate(L):X1,Y1=X+a*k,Y+b*k-.02*k;c.drawOval(skia.Rect.MakeXYWH(X1-.055*k,Y1-.045*k,.11*k,.085*k),Pt('4A2A5E'));c.drawOval(skia.Rect.MakeXYWH(X1-.055*k,Y1-.045*k,.11*k,.085*k),Pt(LN,1,.010*k));c.drawLine(X1-.03*k,Y1-.005*k,X1+.01*k,Y1-.015*k,Pt('8A5AA8',1,.012*k))
    c.drawPath(p,Pt('5AA0F0'));c.drawLine(X-.45*k,Y+.06*k,X-.36*k,Y+.24*k,Pt('FFFFFF',.7,.04*k));c.drawPath(p,Pt(LN,1,.020*k))
    if t>1.25:   # one of them has eyes
        bl_=1.38<t<1.46;X1,Y1=X+.10*k,Y-.07*k;c.drawOval(skia.Rect.MakeXYWH(X1-.07*k,Y1-.055*k,.14*k,.11*k),Pt('4A2A5E'));c.drawOval(skia.Rect.MakeXYWH(X1-.07*k,Y1-.055*k,.14*k,.11*k),Pt(LN,1,.012*k));[(c.drawCircle(X1+q*.030*k,Y1-.01*k,.024*k,Pt('FFFFFF')),c.drawCircle(X1+q*.030*k+.006*k,Y1-.012*k,.011*k,Pt(LN))) if not bl_ else c.drawLine(X1+q*.030*k-.018*k,Y1-.01*k,X1+q*.030*k+.018*k,Y1-.01*k,Pt(LN,1,.010*k)) for q in(-1,1)]
shot('e4',2.15,P_('kK'),lambda t:Cam(lerp((.25,-1.2,1.25),(.05,-.62,1.12),ease((t-.9)/.5)),(0,.8,.86),26,lerp(-4,2,t/2)),e4,tint=(.96,.92,1.06))
def hole(c,X,Y,k,f):   # somebody has been through here
    c.save();c.translate(X,Y);c.scale(k,k);p=f();c.drawPath(p,Pt('140A30'));pe=Pt('8A4A3A',1,.07);pe.setPathEffect(skia.DiscretePathEffect.Make(.06,.03,3));c.drawPath(p,pe);c.drawPath(p,Pt(LN,1,.018));c.restore()
def ihole():p=skia.Path();p.addCircle(0,-.98,.24);p.addOval(skia.Rect.MakeXYWH(-.24,-1.48,.34,.34));p.addRoundRect(skia.Rect.MakeXYWH(-.16,-.82,.32,.52),.08,.08);p.addRoundRect(skia.Rect.MakeXYWH(-.52,-.78,1.04,.15),.07,.07);p.addRoundRect(skia.Rect.MakeXYWH(-.16,-.42,.14,.42),.05,.05);p.addRoundRect(skia.Rect.MakeXYWH(.03,-.42,.14,.42),.05,.05);return skia.Op(p,skia.Path(),skia.kUnion_PathOp) or p
def fhole():p=skia.Path();p.addOval(skia.Rect.MakeXYWH(-.07,-.10,.14,.20));p.addOval(skia.Rect.MakeXYWH(-.26,-.12,.20,.09));p.addOval(skia.Rect.MakeXYWH(.06,-.12,.20,.09));return skia.Op(p,skia.Path(),skia.kUnion_PathOp) or p
def e3(c,t,x):   # then most of the wall
    h=.50;f=.24
    if t>f:X,Y,k,_=x.at((1.42,2.34,1.75));hole(c,X,Y,k,fhole)
    if t>h:X,Y,k,_=x.at((.42,2.34,.50));hole(c,X,Y,k,ihole)
    if t<f:flyw(x,c,lerp((-.6,-.8,1.4),(1.42,2.3,1.75),t/f),.28,t,rot_=30)
    if f<t<f+.12 or h<t<h+.12:None
    if t<h:u=t/h;g=gait(t*8/1.2,1,1,age='kid');g.update(turn=.2,lid=.7,ang=14,brow=-.3,mouth=(1.,1.2,-.3),shadow=1,rh=(.30,.84),rk='fist',back=1 if 0 else 0);x.put(ink,lerp((-1.3,-1.4,.02),(.42,2.25,.3),inq(u)*.6+u*.4),1.2,**g);hband(c,t,1.5);paperroll(c,ink,(.30,.84),(.6,1),.36)
    else:
        v=t-h;r=np.random.default_rng(9);X,Y,k,_=x.at((.42,2.2,1.05))
        for i in range(26):a=r.uniform(0,6.28);d=r.uniform(.4,2.6)*outq(v/.7);s=.10*k*r.uniform(.5,1.5);c.save();c.translate(X+math.cos(a)*d*k,Y+math.sin(a)*d*k*.9+.9*k*v*v);c.rotate(v*500*r.uniform(-1,1));rr(c,-s,-s*.6,2*s,1.2*s,s*.2,('C8603E','F4DDB2')[i%2],max(3,s*.12),0);c.restore()
        [c.drawCircle(X+r.uniform(-1,1)*k*1.5*outq(v/.5),Y+r.uniform(-1,1)*k*1.4*outq(v/.5),.42*k*(1-.3*cl(v)),Pt('E8D8C8',.85*(1-cl(v/.9)))) for _ in range(14)]
shot('e3',1.82,P_('rA'),lambda t:Cam(lerp((-.7,-3.5,1.2),(.45,-1.9,1.25),ease(t/1.2)),lerp((-.2,1,1.0),(.75,2.3,1.25),ease(t/.8)),25,lerp(10,-6,ease(t/1.2))),e3,shake=lambda t:.05*math.exp(-max(0,t-.50)*6)*(t>.50)+.02*math.exp(-max(0,t-.24)*12)*(t>.24),post=lambda r,c,t:impact(r,1) if .50<=t<.534 else impact(r,0) if .534<=t<.57 else None);VO+=[('n11','e3',.0)]
# power
def aura(c,X,Y,k,t,a=1.,col=('FFE65A','FFF6C8')):
    for i in range(26):q=i*.2417+.3*math.sin(t*3);L=(1.05+.55*abs(math.sin(t*17+i*2.4)))*k;w=.16*k;dx,dy=math.cos(q)*.62,-abs(math.sin(q))*1.0;p=skia.Path();bx,by=X+math.cos(q)*.42*k,Y-.42*k-math.sin(q)*.50*k;p.moveTo(bx-w*math.sin(q),by-w*math.cos(q));p.quadTo(bx+math.cos(q)*L*.5,by-math.sin(q)*L*.5-.15*k,bx+math.cos(q)*L*.55,by-math.sin(q)*L*.6-.45*k);p.quadTo(bx+math.cos(q)*L*.3,by-math.sin(q)*L*.4,bx+w*math.sin(q),by+w*math.cos(q));p.close();c.drawPath(p,Pt(col[0],.55*a))
    c.drawCircle(X,Y-.55*k,.95*k,Pt(col[1],.45*a,0,.22*k))
def g1(c,t,x):   # haaaaah
    X,Y,k,_=x.at((0,.3,0));aura(c,X,Y,k*1.0,t,ease(t/.25));x.put(ink,(0,.3,.05+.04*math.sin(t*50)),1.2,shadow=0,turn=0,lid=K([(0,.4),(.2,1.)],t),ang=18,brow=-.6,mouth=(1.,1.45,-.5),lh=(-.27,.36),rh=(.27,.36),lk='fist',rk='fist',lft=(-.12,0),rft=(.12,0),bob=-.05,tilt=2*math.sin(t*60),sway=-1.2*abs(math.sin(t*12)));hband(c,t*1.8,2.)
    r=np.random.default_rng(3);[c.drawRect(skia.Rect.MakeXYWH(r.uniform(0,W),(r.uniform(0,H)-t*900*r.uniform(.5,1.2))%H,r.uniform(10,40),r.uniform(10,34)),Pt(('C8A070','8A5230','FFE65A')[i%3],.95)) for i in range(26)];lines(c,t,540,900,60,620,'FFF6C8',.7);words(c,'HAAAH!',540,460,230*(1+.05*math.sin(t*50)),'FFE65A',K([(0,0),(.05,1)],t,.15))
shot('g1',1.45,P_('rA'),lambda t:Cam(lerp((0,-1.9,.55),(0,-1.15,.80),ease(t/1.3)),(0,.3,1.0),24,4*math.sin(t*40)*.5),g1,shake=.018,tint=(1.0,.86,.62));VO+=[('i2','g1',.04)]
def g2(c,t,x):   # too fast to see
    f=int(t*15);r=np.random.default_rng(f//1+4);n=5;L=[(r.uniform(160,920),r.uniform(380,1400)) for _ in range(n)];trail(c,[(540,960)]+L,'FFE65A',46);trail(c,[(L[0][0]+60,L[0][1]-90)]+[(a+70,b-60) for a,b in L],'FF5A6A',20)
    X,Y=L[-1];ring(c,X,Y,90+260*((t*15)%1),26,'FFFFFF',1-((t*15)%1));[c.drawLine(X+math.cos(a)*80,Y+math.sin(a)*80,X+math.cos(a)*r.uniform(200,420),Y+math.sin(a)*r.uniform(200,420),Pt('FFFFFF',.95,r.uniform(6,18))) for a in np.arange(12)*.5236]
    if f%3==0:ink.rt=0.;ink.draw(c,X-120,Y+380,760,side=1,walk=1,turn=.5,shadow=0,lft=(.22,.14),rft=(-.24,.10),lh=(-.28,.62),rh=(.34,.72),lk='fist',rk='fist',lid=.6,ang=16,mouth=(1.,1.2,-.4),brow=-.4,lean=18);hband(c,t,2.);paperroll(c,ink,(.34,.72),(1,.3),.42);fly(c,X+190,Y-60,230,t,fl=-1,lid=.6,arms={-1:(-.42,.02),1:(.2,-.1)},mouth=(.6,1.))
    lines(c,t,X,Y,50,560,'FFFFFF',.55)
shot('g2',1.40,P_('rC'),lambda t:Cam((.6*math.cos(t*5),-1.9+.4*math.sin(t*5),1.9),(0,.9,1.0),25,60*math.sin(t*3.2)),g2,shake=.03,tint=(.70,.58,.86),post=lambda r,c,t:impact(r,int(t*15)%2) if int(t*30)%14==5 else None)
# one cut
inkB=Pup(**dict(INKU,age='kid',topc='3FA06A',logo='F6C445',legc='F3EAF6',boxers=1))
def g3(c,t,x):
    d=t-1.35;P=inkB if d>0 else ink;x.put(P,(-.55,.3,.02),1.2,side=-1,walk=1,turn=-.55,lid=.02 if d<.35 else 1.,ang=8,brow=-.3 if d<.35 else 1.3,mouth='flat' if d<.35 else 'wob',bob=-.09,lean=-10,lft=(-.24,0),rft=(.20,0),lh=(-.30,.50),rh=(.34,.66),lk='fist',rk='fist',le=1,re=-1,sway=.9,look=(0,0) if d<.35 else (-.2,-.9))
    if P is ink:hband(c,t,1.3);paperroll(c,ink,(.34,.66),(1,.25),.42)
    else:
        h=P.P((.34,.66));X,Y,k,_=x.at((-.55,.28,.02));v=ease(d/.22);rr(c,X-.34*k,Y-(.34*(1-v)+.13)*k,.60*k,.13*k,.05*k,'3E5AB0',.016*k);a=P.P(P.h(.9,.40));q=min(1,d/.5);[(c.save(),c.translate(a.x()-(.1+.5*q)*k*(.6+.4*i),a.y()+(.3+.9*q*q)*k*(.7+.3*i)),c.rotate(300*q*(1-2*i)),rr(c,-.16*k,-.03*k,.32*k,.06*k,.02*k,'E2263C',.012*k,0),c.restore()) for i in(0,1)]
    flyw(x,c,(1.1,.3,1.0),.44,t,wing=.5,fl=1,lid=.3 if t<1.7 else .6,mouth='flat' if t<1.7 else 'smirk',arms={-1:(-.28,.18),1:(.44,-.12)},look=(0,0));X,Y,k,_=x.at((1.1,.28,1.0));c.drawLine(X+.20*k,Y-.05*k,X+.52*k,Y-.22*k,Pt(LN,1,.030*k));c.drawLine(X+.20*k,Y-.05*k,X+.52*k,Y-.22*k,Pt('E4E8F4',1,.014*k))
    if t<.09:c.drawLine(-50,1180,1130,820,Pt('FFFFFF',1,46))
    for i in range(7):q=((t*.25+i/7)%1);c.save();c.translate(((i*210+t*120)%1250)-80,300+1300*q);c.rotate(t*80+i*50);c.drawOval(skia.Rect.MakeXYWH(-16,-8,32,16),Pt('FFB8D0',.95));c.restore()
SUN=dict(tint=(1.15,.62,.50),sat=.80,ptint=(1.0,.88,.84))
shot('g3',2.55,P_('rB'),lambda t:Cam(lerp((.25,-3.2,.42),(.25,-2.7,.50),ease(t/1.3)) if t<1.35 else lerp((.05,-2.4,.55),(-.1,-2.2,.60),t-1.35),(.25 if t<1.35 else .1,.3,.84 if t<1.35 else .78),25,lerp(-5,0,ease(t/1.3))),g3,post=lambda r,c,t:impact(r,1) if t<.034 else impact(r,0) if t<.07 else None,**SUN)
# and then, it lands
def h1(c,t,x):
    u=ease((t-.55)/1.0);x.put(ink,(0,.3,.02),1.2,turn=0,shadow=0,lid=1.,eye=1.05,brow=.8,mouth='dot',lh=(-.28,.60),lk='open',rh=(.30,.84),rk='fist',look=(K([(0,.9),(.9,.2),(1.6,0)],t,.4),K([(0,.9),(1.4,-.3)],t,.4)),sway=.3*math.sin(t*3));hband(c,t*.5,.6);paperroll(c,ink,(.30,.84),(.5,1),.36);n=ink.P(ink.h(0,-.16));a=lerp((900,420),(n.x(),n.y()-.055*ink.k),u);fly(c,a[0]+(1-u)*80*math.sin(t*9),a[1]+(1-u)*40*math.cos(t*7),.13*ink.k,t,wing=1 if u<1 else .5,lid=.6)
shot('h1',2.05,P_('rA'),lambda t:Cam(lerp((.35,-2.1,1.15),(.0,-.95,1.05),ease(t/1.9)),(0,.3,1.03),26,lerp(4,0,ease(t/1.6))),h1);VO+=[('n12','h1',.05)]
def h2(c,t,x):   # right on your nose
    x.put(ink,(0,.3,.02),1.2,turn=0,shadow=0,lid=1.,eye=1.1,brow=.9,mouth='wob' if t<1.4 else say_('i3',1.46,t,0,'flat'),look=(0,0));R_=ink
    for q in(-1,1):e=R_.P(R_.h(q*.385,.02));w=.040*R_.k;c.drawCircle(e.x()-q*.0*R_.k,e.y(),.046*R_.k,Pt(LN));c.drawCircle(e.x()-q*.018*R_.k,e.y()+.014*R_.k,.022*R_.k,Pt('FFFFFF'))
    hband(c,t*.4,.4);n=R_.P(R_.h(0,-.16));fly(c,n.x(),n.y()-.065*R_.k,.155*R_.k*(1+.02*math.sin(t*6)),t,wing=.5,lid=.55 if t<.9 else .75,mouth='smirk',look=(.4*math.sin(t*2.4),0),arms={-1:(-.10,.14+.03*math.sin(t*26)),1:(.10,.14-.03*math.sin(t*26))})
shot('h2',3.42,P_('rA'),lambda t:Cam(lerp((0,-.52,1.03),(0,-.36,1.02),t/3.4),(0,.3,1.015),27,lerp(-3,3,t/3.4)),h2,soft=2.);VO+=[('n13','h2',.04),('i3','h2',1.46)]
def h3(c,t,x):   # a hand comes up
    u=ease((t-.05)/.85);x.put(ink,(0,.3,.02),1.2,turn=0,shadow=0,lid=.55,ang=12,brow=-.3,mouth='flat',rh=lerp((.20,.42),(.30,.70),u),rk='open' if t<.8 else 'fist',re=-1,lh=(-.17,.42),tilt=0);hband(c,t,.6);n=ink.P(ink.h(0,-.16));fly(c,n.x(),n.y()-.055*ink.k,.12*ink.k,t,wing=.5,lid=.9 if t>.6 else .6,mouth='smirk' if t<.8 else 'dot',look=(.8 if t>.5 else 0,0))
shot('h3',1.08,P_('rA'),lambda t:Cam(lerp((0,-1.0,1.0),(.25,-1.25,.92),ease(t)),(0,.3,1.0),26,0),h3);VO+=[('n14','h3',.03)]
def h4(c,t,x):   # as hard as you can
    X,Y,k,_=x.at((0,.3,0));aura(c,X,Y,k*1.05,t,ease(t/.8));w=K([(0,(.30,.70)),(.2,(.36,.66))],t,.3);x.put(ink,(0,.3,.02),1.2,turn=-.3*ease(t/.8),shadow=0,lid=.7,ang=18,brow=-.5,mouth=(.5+.4*cl(t),1.2,-.6),rh=w,rk='fist',re=-1,lh=(-.26,.56),lk='fist',lean=-6*ease(t),lft=(-.12,0),rft=(.14,0),bob=-.04,tilt=3*math.sin(t*40)*cl(t));hband(c,t*1.6,1.8);h=ink.P(w);s=(.05+.20*ease(t/1.3))*ink.k;c.drawCircle(h.x(),h.y(),s*2.2,Pt('FFE65A',.35,0,s*.5));c.drawCircle(h.x(),h.y(),s*1.3,Pt('FFF6C8',.8,0,s*.3));c.save();c.translate(h.x(),h.y());z=1+2.3*ease(t/1.3);c.scale(z,z);c.translate(-h.x(),-h.y());ink.hand(w,(-.4,1),'fist',-1);c.restore()
    n=ink.P(ink.h(ink.t*.42,-.16));fly(c,n.x(),n.y()-.055*ink.k,.13*ink.k,t,wing=.5,lid=1.,ang=0,brow=1.2,mouth='dot',look=(.9,0),sad=1);lines(c,t,h.x(),h.y(),56,560,'FFF6C8',.7)
shot('h4',1.62,P_('rA'),lambda t:Cam(lerp((.25,-1.25,.92),(.5,-1.7,.70),ease(t/1.3)),lerp((0,.3,1.0),(.12,.3,1.0),t),25,lerp(0,-12,ease(t/1.4))),h4,shake=lambda t:.004+.014*ease(t/1.3),tint=lambda t:tuple(lerp((.86,.82,1.08),(1.0,.82,.56),ease(t/.8))));VO+=[('n15','h4',.0)]
def h5(c,t,x):   # bonk
    if t<.16:x.put(ink,(0,.3,.02),1.2,turn=.1,shadow=0,lid=.02,brow=1.2,mouth='wob',rh=(.03,.72),rk='fist',re=-1,rtop=1,lh=(-.26,.56),lk='fist')
    b=t-.10;n=(540,960)
    if b>0:
        for j in range(5):ring(c,*n,1900*outq((b-.06*j)/.6),90-14*j,('FFE65A','FFFFFF','FF9A3A')[j%3],1-cl((b-.06*j)/.6)) if b>.06*j else None
        r=np.random.default_rng(5);[(c.save(),c.translate(n[0]+math.cos(a:=r.uniform(0,6.28))*(d:=r.uniform(300,1600)*outq(b/.7)),n[1]+math.sin(a)*d),c.rotate(b*700*r.uniform(-1,1)),rr(c,-(s:=r.uniform(20,80)),-s*.6,2*s,1.2*s,8,('C8603E','F4DDB2','8A5230','5A86C8')[i%4],7,0),c.restore()) for i in range(44)];lines(c,t,*n,80,260,'FFFFFF',.9,20);words(c,'BONK!',540,900,430,'FFE65A',K([(0,0),(.0,1)],b,.14))
        if b>.62:c.drawRect(skia.Rect.MakeWH(W,H),Pt('FFFFFF',cl((b-.62)/.32)))
shot('h5',1.25,P_('rA'),lambda t:Cam((0,lerp(-1.1,-3.4,outq((t-.10)/.5)).item() if t>.10 else -1.1,1.0),(0,.3,1.0),25,8*math.sin(t*30)*math.exp(-t*3)),h5,shake=lambda t:.10*math.exp(-max(0,t-.10)*2.4)*(t>.10),tint=(1.2,1.1,.9),post=lambda r,c,t:impact(r,1) if .09<t<.14 else impact(r,0) if .14<=t<.26 else None)
RU=dict(tint=(1.,1.,1.),sat=1.,ptint=(.96,.94,1.02))
def i1(c,t,x):   # when the dust settles
    a=1-ease(t/1.6);r=np.random.default_rng(6);x.put(ink,(0,-.4,.02),1.2,turn=0,lid=.95,brow=.6,mouth='dot',lh=(-.17,.42),rh=(.17,.42),tilt=3*math.sin(t*2));hband(c,t*.5,.5);red(c,t)
    x.put(dad,(-1.9,1.20,.04),1.74,shadow=0,sit=.0,turn=.1,lid=.6,mouth='flat',brow=.2,lh=(-.17,.52),rh=(.17,.52),lk='fist',rk='fist',look=(.4,-.1))
    for i in range(20):p=(r.uniform(-4,4),r.uniform(-3.4,2.),r.uniform(0,1.8)+.25*t);X,Y,k,z=x.at(p);c.drawCircle(X,Y,k*r.uniform(.5,1.1)*(1+.3*t),Pt(('D8C8C0','B8A8B8')[i%2],.55*a,0,k*.12)) if z>.4 else None
    if t<.35:c.drawRect(skia.Rect.MakeWH(W,H),Pt('FFFFFF',1-t/.35))
    if t>2.1:X,Y,k,_=x.at((.9,.4,lerp(2.9,.06,cl((t-2.1)/.45)**2).item()));slip(c,X,Y-.05*k,.34*k,(t-2.1)*300 if t<2.55 else 8)
def red(c,t,k=1.):n=ink.P(ink.h(ink.t*.45,-.16));s=.060*ink.k*k*(1+.06*math.sin(t*9));c.drawCircle(n.x(),n.y(),s*1.7,Pt('FF5A5A',.30,0,s*.5));c.drawCircle(n.x(),n.y(),s,Pt('FF5A5A'));c.drawCircle(n.x(),n.y(),s,Pt(LN,1,max(3,.008*ink.k)));c.drawCircle(n.x()-s*.35,n.y()-s*.35,s*.25,Pt('FFFFFF'))
shot('i1',3.5,P_('rR'),lambda t:(lambda u:Cam(lerp((0,-1.5,1.05),(.35,-4.2,1.85),u),lerp((0,-.4,1.02),(0,1.2,1.75),u),lerp(26,21,u),lerp(5,-3,u)))(ease((t-.5)/2.1)),i1,**RU);VO+=[('n16','i1',.12)]
def i2(c,t,x):   # Mum is home
    [rr(c,0,0,0,0,0,'000000',0,0) for _ in ()];x.put(mum,(1.2,-.3,.02),1.66,turn=-.35,lid=.55,ang=0,brow=-.1,mouth=say_('m1',.10,t,-.3,'flat'),lh=(-.20,.36),rh=(.20,.36),lk='fist',rk='fist',tilt=0)
    for q in(-1,1):h=mum.P((q*.20,.36));k=mum.k;X,Y=h.x(),h.y();rr(c,X-.10*k,Y+.02*k,.20*k,.22*k,.02*k,'F6EAD2',.008*k,0);c.drawArc(skia.Rect.MakeXYWH(X-.05*k,Y-.05*k,.10*k,.14*k),180,180,False,Pt(LN,1,.010*k));[c.drawCircle(X+(-.05+.05*i)*k,Y+.01*k,.032*k,Pt(('6DB36A','E2463E','F2A03A')[i])) for i in range(3)];rr(c,X-.10*k,Y+.03*k,.20*k,.21*k,.02*k,'F6EAD2',.008*k,0);mum.hand((q*.20,.36),(0,-1),'fist',q)
shot('i2',1.18,P_('rR'),lambda t:Cam(lerp((.7,-2.2,1.30),(.85,-1.7,1.42),ease(t)),(1.2,-.3,1.34),27,0),i2,**RU);VO+=[('m1','i2',.10)]
def i3(c,t,x):x.put(ink,(-.2,-.3,.02),1.2,turn=.35,shadow=0,lid=.95,brow=1.2,mouth=say_('i4',.12,t,-.2,'wob'),look=(.6,.5),lh=(-.045,.36),rh=(.045,.36),lk='fist',rk='fist',ltop=1,rtop=1,tilt=K([(0,0),(.3,-6)],t));hband(c,t*.4,.4);red(c,t,1.1);dust(c,t)
shot('i3',1.55,P_('rR'),lambda t:Cam((-.05,lerp(-1.75,-1.45,t).item(),1.0),(-.18,-.3,.98),27,2),i3,**RU);VO+=[('i4','i3',.12)]
def j1(c,t,x):   # home time
    u=ease(t/1.9);p=arc((.4,-1.6,1.15),(3.0,2.15,.42),.35)(u);X,Y,k=flyw(x,c,p,lerp(.30,.16,u).item(),t,rot_=10*math.sin(t*5),lid=.45,ang=0,mouth='flat',brow=-.1,case=1,arms={1:(.30,.22),-1:(-.30,.20)},sad=1)
    X,Y,k,_=x.at((3.12,2.20,.28));c.drawCircle(X,Y,.34*k,Pt('FFC84A',.55,0,.10*k));p_=skia.Path();w=.10*k;p_.moveTo(X-w,Y+.16*k);p_.lineTo(X-w,Y);p_.arcTo(skia.Rect.MakeXYWH(X-w,Y-w,2*w,2*w),180,180,False);p_.lineTo(X+w,Y+.16*k);p_.close();c.drawPath(p_,Pt('FFE08A'));c.drawPath(p_,Pt(LN,1,max(4,.02*k)))
shot('j1',2.1,P_('rR'),lambda t:(lambda u:Cam(lerp((.1,-2.9,1.2),(2.75,.75,.45),u),lerp((.6,-1.,1.1),(3.12,2.3,.32),u),lerp(24,26,u),lerp(-8,2,u)))(ease(t/2.0)),j1,**RU);VO+=[('n17','j1',.06)]
HM=dict(tint=(1.,1.,1.),sat=1.,ptint=(1.02,.97,.90))
def wife(x,c,t,p=(-.35,1.35,1.50),**k):flyw(x,c,p,1.15,t,**{**dict(apron=1,tie=0,wing=.5,lid=.85,ang=0,mouth='smirk',brow=.4),**k})
def j2(c,t,x):
    wife(x,c,t,mouth=say_('w1',1.02,t,0,'smirk') if t>1.0 else 'smirk',arms={-1:(-.24,.20),1:(.24,.20)},look=(.6 if t>.5 else 0,0));X,Y,k,_=x.at((-.35,.85,1.02));rr(c,X-.18*k,Y-.14*k,.36*k,.16*k,.05*k,'F6F3FA',.018*k,0);[c.drawPath((lambda p,i:(p.moveTo(X-.08*k+.08*k*i,Y-.18*k),p.quadTo(X-.12*k+.08*k*i+.04*k*math.sin(t*5+i),Y-.30*k,X-.07*k+.08*k*i,Y-.42*k),p)[-1])(skia.Path(),i),Pt('FFFFFF',.6,.025*k)) for i in range(3)]
    if t>.62:u=ease((t-.62)/.45);flyw(x,c,lerp((3.1,.2,1.5),(1.15,.5,1.35),u),1.15,t,fl=1,rot_=6,lid=.40,ang=0,brow=-.2,mouth='flat',case=1,arms={1:(.30,.24),-1:(-.28,.22)},sad=1,wing=1)
shot('j2',2.72,P_('fH'),lambda t:Cam(lerp((.0,-2.7,1.9),(.35,-2.2,1.55),ease(t/2.4)),(.25,1.2,1.35),23,lerp(4,-2,t/2.7)),j2,**HM);VO+=[('w1','j2',1.02)]
def j3(c,t,x):   # don't even ask
    flyw(x,c,(.55,1.4,1.32),1.2,t,wing=.5,fl=-1,lid=K([(0,.35),(.9,.5)],t),ang=0,brow=-.3,sad=1,mouth=say_('f1',.02,t,0,'sad'),arms={1:(.26,.24),-1:(-.26,.24)},look=(0,-.6));X,Y,k,_=x.at((.55,2.6,1.72));c.save();c.translate(X+.26*k,Y+.30*k);c.rotate(4*math.sin(t*3));rr(c,-.15*k,0,.30*k,.21*k,.04*k,'9A5E34',.02*k,0);c.drawLine(-.05*k,0,.05*k,0,Pt(LN,1,.03*k));c.restore()
    wife(x,c,t,(-.75,1.55,1.40),look=(.7,0),mouth='flat',brow=.9,arms={-1:(-.24,.20),1:(.30,-.02+.03*math.sin(t*8))})
shot('j3',1.72,P_('fH'),lambda t:Cam(lerp((.3,-1.3,1.45),(.35,-.9,1.42),t/1.7),(.18,1.5,1.34),25,0),j3,**HM);VO+=[('f1','j3',.02)]
def j4(c,t,x):   # same again tomorrow
    u=(t-1.5)/.42;s=1.2
    if u<=0:flyw(x,c,(.1,.9,1.35),s,t,wing=.5,lid=K([(0,.6),(.95,.75)],t),ang=K([(0,0),(.95,14)],t),brow=0,mouth=say_('f2',.04,t,0,'smirk'),shades=1 if t>1.1 else 0,arms={-1:(-.28,.18),1:(.28,.18)})
    else:fly(c,540+60*math.sin(u*9),lerp(900,960,u).item(),lerp(520,4200,inq(u)).item(),t,shades=1,mouth='smirk')
shot('j4',1.94,P_('fH'),lambda t:Cam(lerp((.1,-1.3,1.35),(.1,-.95,1.38),t/1.5),(.1,.9,1.36),26,lerp(0,6,ease(t/1.4))),j4,**HM);VO+=[('f2','j4',.04)]
live.SH=SH;live.VO=VO
if __name__=='__main__':main9(VO,'fly1')
