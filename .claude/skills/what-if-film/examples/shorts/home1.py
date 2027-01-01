"""SIXTY SECONDS TO GET HOME.   home1.py - [shot.frame,..] | run"""
import os
import live;from live import *
_s=open('sneeze1.py').read();_d=open('doors1.py').read()
P4=lambda k:f's4/{k}';P2=lambda k:f's2/{k}';P3=lambda k:f's3/{k}';WA='+'.join(P2(k) for k in('sW','sE','sA'))
HD=dict(INKH,age='kid',topc='F0507A',cord='FFFFFF',legc='2A3A8E');ink=Pup(**HD);inkB=Pup(**dict(HD,boxers=1,legc='F3EAF6'));mum=Pup(**MUM);nan=Pup(**GRAN);cop=Pup(age='man',hair='peak',hairc='3A2A2A',hatc='2F4A9A',eye='3E8A6A',top='blazer',topc='2F4A9A',tie='2A1D55',legc='2F3560',shoe=('2A1D55','2A1D55'),ears=1)
bride=Pup(age='woman',hair='long',hairc='8A3A2A',eye='3FA06A',top='cardi',topc='FFFFFF',legc='FFFFFF',shoe=('F0668E','F0668E'),lash=1);groom=Pup(age='man',hair='neat',hairc='2A2442',eye='3E8AE8',top='blazer',topc='2A2A5E',tie='F0668E',legc='2A2A5E',shoe=('2A1D55','2A1D55'),ears=1);vic=Pup(age='man',hair='sides',hairc='D8D2E0',eye='6A7A9A',glasses=1,top='cardi',topc='2A2140',legc='2A2140',shoe=('2A2140','2A2140'),ears=1)
def kit(h,hc,e,tc,st):return Pup(age='kid',hair=h,hairc=hc,eye=e,top='tee',short=1,topc=tc,stripe=st,legc='FFFFFF',shoe=('2A1D55','2A1D55'),ears=1)
TM=[kit('afro','3A2230','E08A1E','E2263C','FFFFFF'),kit('pony','E8C04A','1E9BE0','E2263C','FFFFFF'),kit('messy','C24A22','38B06A','E2263C','FFFFFF'),kit('bob','3A5AA8','E0447A','E2263C','FFFFFF'),kit('curls','5A3226','D98A16','3E6AD8','F6C445'),kit('neat','2C2438','C8761E','3E6AD8','F6C445')]
def cut_(t,a,b):return t[t.index(a):t.index(b)]
exec(cut_(_s,"def pm(P,c","def wheel(c,x"));exec(cut_(_s,"def skate(c","def poo(c"));exec(cut_(_d,"def veil(c,P","def bub(c,t"));exec("def crowdw"+_d.split("def crowdw")[1].split("def b5(c,t,x)")[0])
drv=Pup(age='man',hair='messy',hairc='F2A93C',eye='3FA06A',top='tee',topc='3E62B8',legc='2A2140',ears=1);exec(cut_(_s,'def wheel(c,x','def bus_front(c'));exec(cut_(_s,'def piano(c','def mattr(c'));_t=open('third.py').read();exec(_t[_t.index('def pigeon('):_t.index('# ---------------------------------------------------------------- socks')])
C_=dict(n1=('s5nar',.06,2.72),n2=('s5nar',3.58,5.18),i1=('s4ink',11.18,12.24),n3=('s5nar',5.90,6.42),i2=('s4ink',13.28,14.20),n4=('s5nar',7.26,8.50),i3=('s4ink',15.02,17.36),n5=('s5nar',9.26,9.84),n6=('s5nar',10.54,12.10),n7=('s5nar',12.62,13.54),i4=('s4ink',18.06,18.90),n8=('s5nar',14.06,14.72),n9=('s5nar',15.34,16.98),n10=('s5nar',17.74,18.02),n11=('s5nar',18.78,20.22),i5=('s4ink',19.58,20.82),n12=('s5nar',20.46,21.26),n13=('s5nar',21.56,22.74),n14=('s5nar',23.34,24.02),n15=('s5nar',24.06,24.66),n16=('s5nar',25.26,26.36),n17=('s5nar',26.65,27.56),n18=('s5nar',27.78,28.72),n19=('s5nar',28.86,29.78),n20=('s5nar',30.82,31.22),i6=('s4ink',21.92,22.82),i7=('s4ink',23.58,25.06),m1=('s4mum',5.34,6.42),m2=('s4mum',7.58,8.58),n21=('s5nar',32.18,34.02))
live.CUE.update(C_);CUE.update(C_);say_=lambda k,a,t,*q:cue(k,a,t,*q);SH=[];VO=[];CLK={}
arc=lambda a,b,h:(lambda u:np.array([a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u+4*h*u*(1-u)]))
def clock(c,v,t,pop=0.):   # the time left, always there, always going
    hot=v<=10;x,y=540,250;k=1+.35*math.exp(-t*9)*pop+(.03*math.sin(t*20) if hot else 0);c.save();c.translate(x,y);c.scale(k,k);rr(c,-172,-92,344,176,58,'E2263C' if hot else '241C54',16,0);rr(c,-150,-70,300,132,42,'FFFFFF' if hot else '140A30',0,0);f=skia.Font(LIL,118);s=f'0:{int(max(0,math.ceil(v))):02d}';c.drawString(s,-f.measureText(s)/2,40,f,Pt('E2263C' if hot else 'FFE65A'));c.restore()
def shot(nm,d,P,cam,draw,ck=None,pop=0,**o):
    if ck is not None:
        def post(r,c,t,p0=o.get('post')):
            q=p0(r,c,t) if p0 else None;clock(c,ck[0]+(ck[1]-ck[0])*min(1,t/d),t,pop);return q
        o['post']=post
    SH.append((nm,d,P,cam,draw,o))
# ------------------------------------------------ things, in metres
def trol(c,t,spin=0.,back=0):   # a shopping trolley, side on, going right
    w=.026
    for x in(-.30,.34):a=t*40;c.drawCircle(x,-.07,.07,Pt('2A2140'));c.drawCircle(x,-.07,.028,Pt('FFFFFF'));c.drawLine(x+.05*math.cos(a),-.07+.05*math.sin(a),x-.05*math.cos(a),-.07-.05*math.sin(a),Pt('8A84A8',1,.014))
    for a,b in(((-.44,-.20),(.40,-.20)),((-.34,-.20),(-.50,-.80)),((.40,-.20),(.34,-.13)),((-.36,-.20),(-.30,-.13))):c.drawLine(*a,*b,Pt(LN,1,.055));c.drawLine(*a,*b,Pt('B8BED4',1,.030))
def basket_(c):
    p=skia.Path();p.moveTo(-.50,-.80);p.lineTo(.58,-.72);p.lineTo(.46,-.30);p.lineTo(-.38,-.30);p.close();c.drawPath(p,Pt('D8DCEC',.72))
    for i in range(1,8):u=i/8;c.drawLine(-.50+1.08*u,-.80+.08*u,-.38+.84*u,-.30,Pt('8A90B0',1,.016))
    for i in range(1,4):u=i/4;c.drawLine(-.50+.12*u,-.80+.50*u,.58-.12*u,-.72+.42*u,Pt('8A90B0',1,.016))
    c.drawPath(p,Pt(LN,1,.030));c.drawLine(-.50,-.80,-.66,-.86,Pt(LN,1,.07));c.drawLine(-.50,-.80,-.66,-.86,Pt('E2263C',1,.042))
def tfront(c,t):   # coming at you
    for q in(-1,1):rr(c,q*.24-.035,-.15,.07,.15,.03,'2A2140',.012,0);c.drawLine(q*.24,-.14,q*.26,-.30,Pt(LN,1,.045))
def bfront(c):
    p=skia.Path();p.moveTo(-.36,-.76);p.lineTo(.36,-.76);p.lineTo(.28,-.28);p.lineTo(-.28,-.28);p.close();c.drawPath(p,Pt('D8DCEC',.70));[c.drawLine(-.36+.72*i/8,-.76,-.28+.56*i/8,-.28,Pt('8A90B0',1,.016)) for i in range(1,8)];[c.drawLine(-.36+.08*u,-.76+.48*u,.36-.08*u,-.76+.48*u,Pt('8A90B0',1,.016)) for u in(.25,.5,.75)];c.drawPath(p,Pt(LN,1,.030))
WORN=[]   # what he has picked up on the way
def worn(c,P,t,W_):
    k=P.k;R=lambda x,y:P.P(P.h(x,y))
    if 'veil' in W_:
        a=R(0,.86);p=skia.Path();s_=math.sin(t*9);p.moveTo(R(-.72,.62));p.quadTo(R(-1.15,.2),skia.Point(a.x()-.30*k+.03*k*s_,a.y()+.62*k));p.quadTo(skia.Point(a.x()-.1*k,a.y()+.56*k),skia.Point(a.x()+.02*k,a.y()+.34*k)) if 0 else p.lineTo(skia.Point(a.x()-.17*k,a.y()+.60*k+.02*k*s_));p.quadTo(R(-1.02,.0),R(-.42,.80));p.close();c.drawPath(p,Pt('FFFFFF',.78));c.drawPath(p,Pt(LN,1,.008*k));[(c.drawCircle(R(x,.84-.10*abs(x)),.030*k,Pt(cc)),c.drawCircle(R(x,.84-.10*abs(x)),.030*k,Pt(LN,1,.007*k))) for x,cc in((-.62,'F0668E'),(-.34,'FFFFFF'),(-.05,'F0668E'),(.25,'FFFFFF'),(.52,'F0668E'))]
    if 'medal' in W_:a,b=P.P((-.06,.60)),P.P((.06,.60));m=P.P((.0,.40));c.drawLine(a,m,Pt(LN,1,.030*k));c.drawLine(b,m,Pt(LN,1,.030*k));c.drawLine(a,m,Pt('3E6AD8',1,.018*k));c.drawLine(b,m,Pt('3E6AD8',1,.018*k));c.drawCircle(m,.050*k,Pt('F6C445'));c.drawCircle(m,.050*k,Pt(LN,1,.009*k));f=skia.Font(LIL,.055*k);c.drawString('1',m.x()-f.measureText('1')/2,m.y()+.020*k,f,Pt(LN))
    if 'pants' in W_:   # somebody's enormous pants, worn as a hat
        L=[R(-1.02,.40),R(1.02,.40),R(1.10,.98),R(.52,1.18),R(.0,.96),R(-.52,1.18),R(-1.10,.98)];p=skia.Path();p.moveTo(L[0]);p.quadTo(R(0,.58),L[1]);[p.lineTo(q) for q in L[2:4]];p.quadTo(R(.22,1.05),L[4]);p.quadTo(R(-.22,1.05),L[5]);p.lineTo(L[6]);p.close();c.drawPath(p,Pt('FFF6F8'));c.save();c.clipPath(p,doAntiAlias=True);[c.drawCircle(R(x,y),.022*k,Pt('F0507A')) for x in(-.8,-.4,0,.4,.8) for y in(.62,.90,1.14)];c.restore();c.drawPath(p,Pt(LN,1,.010*k));p=skia.Path();p.moveTo(R(-1.02,.47));p.quadTo(R(0,.65),R(1.02,.47));c.drawPath(p,Pt('F0507A',1,.016*k))
def cup(c,P,h,t=0):
    q=P.P(h);k=P.k*.9;X,Y=q.x(),q.y()-.05*k;p=skia.Path();p.moveTo(X-.11*k,Y-.20*k);p.lineTo(X+.11*k,Y-.20*k);p.quadTo(X+.10*k,Y-.03*k,X+.02*k,Y-.01*k);p.lineTo(X+.02*k,Y+.06*k);p.lineTo(X+.07*k,Y+.09*k);p.lineTo(X-.07*k,Y+.09*k);p.lineTo(X-.02*k,Y+.06*k);p.lineTo(X-.02*k,Y-.01*k);p.quadTo(X-.10*k,Y-.03*k,X-.11*k,Y-.20*k);p.close();[c.drawArc(skia.Rect.MakeXYWH(X+a*k,Y-.18*k,.09*k,.11*k),0,360,False,Pt(LN,1,.032*k)) or c.drawArc(skia.Rect.MakeXYWH(X+a*k,Y-.18*k,.09*k,.11*k),0,360,False,Pt('F6C445',1,.016*k)) for a in(-.17,.08)];c.drawPath(p,Pt('F6C445'));c.drawPath(p,Pt(LN,1,.012*k));c.drawLine(X-.06*k,Y-.16*k,X-.05*k,Y-.07*k,Pt('FFFFFF',.9,.018*k));P.hand(h,(0,1),'fist',1 if h[0]<0 else -1)
def ride(x,c,p,t,W_=(),scream=1,roll=0.,mouth=None,**k):   # him in the trolley, side on, going right
    b=.025*math.sin(t*34);q=(p[0],p[1],p[2]+b);X,Y,kk,_=x.at(q);c.save();c.translate(X,Y);c.rotate(x.cam.roll+roll);c.drawOval(skia.Rect.MakeXYWH(-.62*kk,-.05*kk,1.24*kk,.13*kk),Pt('140A40',.4,0,.03*kk));c.save();c.scale(kk,kk);trol(c,t);c.restore();ink.rt=0.
    z=dict(side=1,walk=1,turn=.55,shadow=0,lft=(.16,.20),rft=(.04,.18),lean=-8,lh=(-.20,.90),rh=(.28,.90),lk='open',rk='open',lid=1.,eye=1.12,brow=1.3,mouth=(1.,1.25,-.1),sway=-1.1,tilt=4*math.sin(t*12));z.update(k);
    if mouth is not None:z['mouth']=mouth
    ink.draw(c,-.05*kk,-.10*kk,1.2*kk,**z);worn(c,ink,t,W_);cup(c,ink,z['rh'],t) if 'cup' in W_ else None;c.save();c.scale(kk,kk);basket_(c);c.restore();c.restore();return X,Y,kk
def ridef(x,c,p,t,W_=(),mouth=(1.,1.25,-.1),**k):   # the same, head on
    b=.02*math.sin(t*34);q=(p[0],p[1],p[2]+b);X,Y,kk,_=x.at(q);c.save();c.translate(X,Y);c.rotate(x.cam.roll+4*math.sin(t*9));c.drawOval(skia.Rect.MakeXYWH(-.5*kk,-.06*kk,1.0*kk,.15*kk),Pt('140A40',.4,0,.03*kk));c.save();c.scale(kk,kk);tfront(c,t);c.restore();ink.rt=0.
    z=dict(turn=.05,shadow=0,lid=1.,eye=1.15,brow=1.4,lh=(-.30,.86+.03*math.sin(t*20)),rh=(.30,.86-.03*math.sin(t*20)),lk='open',rk='open',mouth=mouth,sway=.5*math.sin(t*8),sweat=((-.85,.3),(.85,.45)));z.update(k);ink.draw(c,0,-.14*kk,1.2*kk,**z);worn(c,ink,t,W_);cup(c,ink,z['rh'],t) if 'cup' in W_ else None;c.save();c.scale(kk,kk);bfront(c);c.restore();c.restore();return X,Y,kk
def phone(c,x,y,s,t,who='MUM',txt=('Home in 1 min.','Hope you did','the dishes x'),t0=.25,rot_=0.):
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(s,s);rr(c,-300,-560,600,1120,74,'2A2150',16,0);rr(c,-268,-500,536,1000,44,'8AD0F0',6,0);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-268,-500,536,1000),44,44),doAntiAlias=True);c.drawCircle(-120,330,300,Pt('6FBF5A'));c.drawCircle(190,400,280,Pt('5AAA48'));c.drawCircle(150,-330,70,Pt('FFF0A0'));f=skia.Font(LIL,110);c.drawString('5:59',-f.measureText('5:59')/2,-250,f,Pt('FFFFFF'));c.restore();rr(c,-70,-534,140,18,9,'140A30',0,0)
    if t>t0:
        k=back((t-t0)/.22,2.4);c.save();c.scale(k,k);rr(c,-246,-170,492,330,46,'FFFFFF',9,0);c.drawCircle(-186,-106,40,Pt('F0668E'));c.drawCircle(-186,-106,40,Pt(LN,1,7));f=skia.Font(LIL,44);c.drawString(who[0],-186-f.measureText(who[0])/2,-90,f,Pt('FFFFFF'));f=skia.Font(LIL,52);c.drawString(who,-126,-86,f,Pt(LN));f=skia.Font(LIL,56);[c.drawString(s_,-214,-8+62*i,f,Pt('3A2A6E')) for i,s_ in enumerate(txt)];c.restore()
    c.restore()
# ------------------------------------------------ shots
def a1(c,t,x):   # the message
    u=ease((t-1.35)/.45);x.put(ink,(1.0,1.1,0),1.2,turn=-.12,shadow=0,lid=1.,eye=K([(0,1.),(1.6,1.2)],t),brow=K([(0,.3),(1.6,1.5)],t),mouth='dot' if t>1.5 else 'smile',look=(0,-.8 if t<2.1 else 0),lh=(-.17,.42),rh=(.13,.56),rk='fist',tilt=-3)
    if u<1:phone(c,lerp(540,700,u).item(),lerp(900,1500,u).item(),lerp(1.45,.62,u).item(),t,t0=.18,rot_=lerp(-5,10,u).item()+2.2*math.sin(t*40)*(.18<t<.55));c.save();c.restore()
    else:phone(c,700,1500,.62,t,t0=-1,rot_=10)
shot('a1',3.05,P2('sP'),lambda t:Cam(lerp((1.05,-.9,1.1),(.95,-.45,1.02),ease(t/2.5)),(1.0,1.1,.98),26,lerp(4,-4,ease(t/2.6))),a1,soft=2.,ck=(60,60),pop=1);VO+=[('n1','a1',.08)]
def dishes(c,x,t,n=26,lean=0.,p=(-2.3,2.55,.93)):
    X,Y,k,_=x.at(p);r=np.random.default_rng(3);c.save();c.translate(X,Y);h=0.
    for i in range(n):
        a=lean*i*i*.0012+.02*math.sin(t*9+i*.5)*i/n;w=(.20 if i%5 else .13)*r.uniform(.8,1.1)*k;th=(.035 if i%5 else .10)*k;xx=a*k*3+r.uniform(-.02,.02)*k
        if i%5:c.drawOval(skia.Rect.MakeXYWH(xx-w,-h-th*1.5,2*w,th*2.),Pt(('FFFFFF','F6EAD2','BFE4F4','FFD8E0')[i%4]));c.drawOval(skia.Rect.MakeXYWH(xx-w,-h-th*1.5,2*w,th*2.),Pt(LN,1,max(3,.008*k)));c.drawCircle(xx+w*.4,-h-th*.4,w*.14,Pt(('8A5A2E','6DB36A','E2463E')[i%3]))
        else:rr(c,xx-w*.5,-h-th,w,th*1.05,w*.2,('F0668E','3E86D8','F6C445')[i%3],max(3,.008*k),0);c.drawCircle(xx+w*.62,-h-th*.5,w*.26,Pt(LN,1,max(4,.012*k)))
        h+=th*.82
    c.restore();return X,Y-h,k
def a2(c,t,x):   # no
    X,Y,k=dishes(c,x,t,30,.5+1.2*ease(t/1.6));r=np.random.default_rng(2)
    for i in range(7):q=t*1.3+i;F_=(X+(.35*math.sin(q*2.1+i))*k,Y+(.45+.3*math.cos(q*1.7+i*2))*k);c.drawCircle(*F_,.012*k,Pt(LN));c.drawOval(skia.Rect.MakeXYWH(F_[0]-.022*k,F_[1]-.024*k,.02*k,.012*k),Pt('FFFFFF',.9))
    for i in range(3):p=skia.Path();x0=X+(-.25+.25*i)*k;p.moveTo(x0,Y-.05*k);[p.lineTo(x0+.04*k*math.sin(j*.8+t*4+i),Y-.05*k-.05*k*j) for j in range(1,9)];c.drawPath(p,Pt('8CC04A',.75,.022*k))
shot('a2',1.72,P4('kS'),lambda t:Cam(lerp((-2.5,.85,1.0),(-1.75,.55,1.95),ease(t/1.6)),lerp((-2.3,2.6,1.15),(-2.2,2.6,1.70),ease(t/1.5)),25,lerp(-9,7,ease(t/1.6))),a2,ck=(59,58));VO+=[('n2','a2',.04)]
def a3(c,t,x):   # oh no.  oh.
    X,Y,k,_=x.at((1.95,1.3,0));c.save();c.translate(X,Y);c.rotate(x.cam.roll);c.scale(k,k);trol(c,0);basket_(c);c.restore();g=ease((t-1.15)/.2)*(t<1.6);c.drawCircle(X,Y-.5*k,.9*k,Pt('FFF6C8',.4*g,0,.2*k))
    x.put(ink,(1.0,1.2,0),1.2,turn=K([(0,0),(1.18,.6)],t),lid=K([(0,1.),(1.5,.62)],t),eye=1.1,ang=K([(0,0),(1.5,14)],t),brow=K([(0,1.5),(1.5,-.2)],t),mouth=say_('i1',.04,t,-.5,'dot' if t<1.5 else 'smirk'),look=(K([(0,0),(1.18,.7)],t),0),lh=(-.17,.42),rh=(.17,.42))
shot('a3',1.85,P2('sP'),lambda t:Cam(lerp((.95,-.15,1.05),(1.45,-.95,.95),ease((t-.9)/.4)),lerp((1.0,1.2,.98),(1.45,1.25,.80),ease((t-.9)/.4)),26,lerp(-5,5,ease(t/1.6))),a3,soft=1.,ck=(58,57));VO+=[('i1','a3',.04)]
def a4(c,t,x):   # in
    u=cl((t-.10)/.42);X0=-1.6+(0 if t<.52 else 5.2*(t-.52)**1.35)
    if t<.52:X,Y,k,_=x.at((-1.6,-1.4,0));c.save();c.translate(X,Y);c.scale(k,k);trol(c,0);c.restore();x.put(ink,arc((-3.1,-1.4,.0),(-1.62,-1.38,.12),.75)(u),1.2,side=1,walk=1,turn=.6,lean=16,lft=(.22,.12),rft=(-.22,.05),lh=(.32,.72),rh=(-.28,.66),lk='open',rk='open',mouth=(.9,1.2,.5),lid=.9,brow=.5,sway=-.8);c.save();c.translate(X,Y);c.scale(k,k);basket_(c);c.restore()
    else:ride(x,c,(X0,-1.4,0),t,mouth=(.9,1.3,.8),brow=.6);streaks(c,t,0,30,'FFFFFF',.55,5,8)
shot('a4',1.55,WA,lambda t:Cam((-1.5+(0 if t<.5 else 4.6*(t-.5)**1.3),-4.6,.72),(-1.35+(0 if t<.5 else 5.2*(t-.5)**1.3),-1.3,.85),24,lerp(7,-9,ease(t))),a4,bg='7CC4EC',ck=(57,54))
def a5(c,t,x):   # downhill, apparently
    y0=(4.6-5.4*t);r=np.random.default_rng(4)
    x.put(cop,(y0-1.9,-.1+.9*ease(t/.5),0),1.78,turn=-.2,lid=1.,brow=1.2,mouth=(.9,1.1,-.3),lh=(-.33,.80),rh=(.33,.80),lk='open',rk='open',turn2=-30*ease(t/.6));x.put(nan,(y0-2.8,-2.9-.6*ease(t/.6),0),1.50,turn=.2,lid=1.,brow=1.2,mouth=(.8,1.1,-.3),lh=(-.30,.70),rh=(.30,.70),lk='open',rk='open',turn2=18*ease(t/.6))
    ridef(x,c,(y0,-1.5,0),t,mouth=say_('i2',.28,t,-.3,(1.,1.25,-.1)));[(c.save(),c.translate(*(x.at((y0-.4+r.uniform(-1,1),-1.5+r.uniform(-1,1),r.uniform(.1,1.8)))[:2])),c.rotate(t*700+i*50),c.drawOval(skia.Rect.MakeXYWH(-18,-9,36,18),Pt(('6DB36A','F2B632','F0668E')[i%3])),c.restore()) for i in range(16)];streaks(c,t,90,20,'FFFFFF',.45,5,7)
shot('a5',1.92,P2('sB'),lambda t:Cam((1.2-4.9*t*1.0,-1.35+.3*math.sin(t*3),.62),(7.2-5*t,-1.5,1.15),22,8*math.sin(t*4.5)),a5,ck=(54.2,52.6),shake=.010);VO+=[('i2','a5',.28)]
def a6(c,t,x):   # rules are rules
    X,Y,k,_=x.at((2.9,1.6,.1));c.drawLine(X,Y,X,Y-2.3*k,Pt(LN,1,.14*k));c.drawLine(X,Y,X,Y-2.3*k,Pt('5A6080',1,.09*k));rr(c,X-.24*k,Y-3.35*k,.48*k,1.15*k,.12*k,'2A2150',.03*k,0);gr=t>2.72
    for i,(cc,on) in enumerate((('FF3A3A',not gr),('F6C445',0),('4FE07A',gr))):
        y=Y-3.13*k+.35*i*k;c.drawCircle(X,y,.34*k,Pt(cc,.35,0,.10*k)) if on else None;c.drawCircle(X,y,.135*k,Pt(cc if on else mix(cc,'14066A',.72)));c.drawCircle(X,y,.135*k,Pt(LN,1,.02*k))
    nx=-.9+.62*t if t<2.72 else -.9+.62*2.72+.62*(t-2.72);g=gait(nx*.9,1,0,age='woman');g.update(lid='happy',mouth='smile',lean=14);
    X0=-1.35 if t<2.80 else -1.35+16*(t-2.80)**2
    b=.0;X,Y,k2=ride(x,c,(X0,-1.4,0),0 if t<2.8 else t,turn=.15,lean=0,sway=.15*math.sin(t*2),lid=K([(0,1.),(.5,.5)],t) if t<2.72 else 1.,ang=0,eye=1.,brow=K([(0,.9),(.5,.1)],t) if t<2.72 else 1.3,mouth='flat' if t<2.72 else (1.,1.25,-.1),look=(K([(0,.5),(1.3,-.3),(1.9,.6)],t),K([(0,0),(1.3,.9),(1.9,0)],t)),lh=(-.10,.80),rh=(.22,.76+.03*(math.sin(t*22)>0)*(t<2.7)),lk='flat',rk='point' if t<2.7 else 'open',tilt=0 if t<2.7 else 6) if 0 else ride(x,c,(X0,-1.4,0),0 if t<2.8 else t)
    x.put(nan,(nx,-2.0,0),1.50,**g);h=nan.P((.0,.40)) if 0 else None;streaks(c,t,0,24,'FFFFFF',.5*(t>2.85),5,8)
def a6b(c,t,x):   # him, waiting
    ridef(x,c,(0.6,-1.4,0),0,turn=K([(0,0),(.55,.4)],t),mouth='flat',lid=.5,eye=1.,brow=.1,look=(K([(0,-.5),(.55,.5)],t),0),lh=(-.28,.52),rh=(.28,.52+.03*(math.sin(t*24)>0)),lk='flat',rk='flat',sway=0,sweat=());X,Y,k,_=x.at((.6,-1.4,0))
shot('a6',1.55,WA,lambda t:Cam(lerp((.2,-5.6,1.25),(.3,-5.3,1.3),t/1.5),(.55,-1.2,1.35),24,0),a6,bg='7CC4EC',ck=(52.6,51.7),pop=1)
shot('a6b',1.05,P2('sA'),lambda t:Cam((.6,-3.2,.98),(.6,-1.4,.95),26,0),a6b,ck=(51.7,51.1))
def a7(c,t,x):a6(c,t+2.30,x)
shot('a7',1.15,WA,lambda t:Cam((.3,-5.3,1.3),(.55+.9*max(0,t-.5)**2,-1.2,1.35),24,0),a7,bg='7CC4EC',ck=(51.1,50.3))
# fifty: a wedding
def b1(c,t,x):
    x.put(vic,(-.2,11.4,.32),1.74,turn=0,lid=1.,mouth='dot',brow=1.,lh=(-.06,.50),rh=(.06,.50),lk='flat',rk='flat',ltop=1,rtop=1);x.put(groom,(-.75,9.8,0),1.78,turn=.1,lid=1.,mouth='dot',brow=1.);x.put(bride,(.55,9.6,0),1.66,turn=-.1,lid=1.,mouth='dot',brow=1.1);veil(c,bride);crowdw(c,t,x);y=-1.6+4.2*t
    if 1:X,Y,k,_=x.at((0,y,0));c.save();c.translate(X,Y);c.rotate(x.cam.roll+5*math.sin(t*10));ink.rt=0.;ink.draw(c,0,-.14*k,1.2*k,back=1,turn=0,shadow=0,lh=(-.31,.84),rh=(.31,.84),lk='open',rk='open',sway=.6*math.sin(t*9),tilt=5*math.sin(t*9));c.save();c.scale(k,k);tfront(c,t);bfront(c);c.restore();c.restore()
    r=np.random.default_rng(5);[(c.save(),c.translate(*(x.at((r.uniform(-1.6,1.6),y+r.uniform(-.5,1.8),r.uniform(.3,2.4)-.3*t))[:2])),c.rotate(t*300+i*40),c.drawOval(skia.Rect.MakeXYWH(-13,-7,26,14),Pt(('F0668E','FFFFFF','FFB8D0')[i%3])),c.restore()) for i in range(26)];streaks(c,t,90,16,'FFFFFF',.35,5,7)
shot('b1',2.0,P3('wC'),lambda t:Cam((.1*math.sin(t*5),-3.9+4.0*t,1.35+.1*math.sin(t*7)),(0,8.5,1.25),23,6*math.sin(t*4)),b1,ck=(50,47),pop=1,shake=.008);VO+=[('n3','b1',.0),('n4','b1',.62)]
def b2(c,t,x):   # sorry.  congratulations
    hit=.42;y=7.6+3.2*t;gone=t>hit;X0=(-.85-1.2*ease((t-hit+.15)/.3),9.8,0);x.put(groom,X0,1.78,turn=.4,lid=1.,mouth=(.9,1.1,-.2),brow=1.3,lh=(-.33,.80),rh=(.33,.80),lk='open',rk='open',turn2=-22*ease((t-hit+.15)/.3))
    sp=360*ease((t-hit)/.9)*(t>hit);x.put(bride,(.75,9.7,0),1.66,turn=math.cos(math.radians(sp))*.3,back=1 if 90<sp<270 else 0,lid=1.,mouth=(.9,1.2,-.2),brow=1.3,lh=(-.32,.72),rh=(.32,.72),lk='open',rk='open');veil(c,bride)
    ck_=lerp((.1,11.2,1.38),(-.6,9.0,.2),inq((t-hit)/.6)) if gone else (.1,11.2,1.38);X,Y,k,_=x.at(ck_);c.save();c.translate(X,Y);c.rotate(0 if not gone else 200*(t-hit))
    for i,(w,h) in enumerate(((.38,.24),(.29,.22),(.20,.20))):rr(c,-w*k,-(.24*(i+1))*k,2*w*k,h*k,.05*k,'FFFFFF',.016*k,0);[c.drawCircle((-w+.06+2*(w-.06)*j/5)*k,-(.24*i+.03)*k,.035*k,Pt('F0668E')) for j in range(6)]
    c.restore()
    if y<11.3:ridef(x,c,(0,y if 0 else lerp(7.2,10.9,ease(t/1.5)).item(),0),t,('veil',) if gone else (),mouth=say_('i3',.30,t,-.1,(1.,1.25,0)))
    r=np.random.default_rng(5)
    if gone:[c.drawCircle(540+r.uniform(-1,1)*900*outq((t-hit)/.6),900+r.uniform(-1,.6)*900*outq((t-hit)/.6)+400*(t-hit)**2,r.uniform(8,30),Pt(('FFFFFF','FFD8E8','F0668E')[i%3],1-cl((t-hit)/1.2))) for i in range(44)]
shot('b2',2.80,P3('wC'),lambda t:Cam(lerp((.25,4.6,1.0),(-.2,5.6,1.15),ease(t/2.2)),(0,9.6,1.15),24,lerp(-10,8,ease(t/1.5))),b2,ck=(47,41),shake=lambda t:.04*math.exp(-max(0,t-.42)*5)*(t>.42),post=lambda r,c,t:impact(r,1) if .42<=t<.454 else None);VO+=[('i3','b2',.30)]
# forty: a football match
def ball(c,X,Y,s,a):
    c.save();c.translate(X,Y);c.rotate(a);c.drawCircle(0,0,s,Pt('FFFFFF'));cp=skia.Path();cp.addCircle(0,0,s);c.save();c.clipPath(cp,doAntiAlias=True)
    for i in range(6):q=i*1.2566;R_=0 if i==5 else .78*s;p=skia.Path();[(p.moveTo if j==0 else p.lineTo)(R_*math.cos(q)+.30*s*math.cos(j*1.2566+q),R_*math.sin(q)+.30*s*math.sin(j*1.2566+q)) for j in range(5)];p.close();c.drawPath(p,Pt('2A2150'))
    c.restore();c.drawCircle(0,0,s,Pt(LN,1,s*.14));c.restore()
def runner(x,P,p,t,sd,ph=0.,**k):g=gait(t*4.2/1.35+ph,sd,1,age='kid');g.update(lid=1.,brow=.9,mouth=(.7,1.1,.2));g.update(k);return x.put(P,p,1.35,**g)
def c1(c,t,x):
    x.put(TM[5],(0,7.4,0),1.35,turn=0,lid=1.,brow=.9,mouth='dot',lh=(-.33,.72),rh=(.33,.72),lk='open',rk='open',bob=-.05+.02*math.sin(t*8));L=[(4.6,-3.4+2.2*t,1,0),(3.4,2.8-2.*t,-1,1),(5.6,1.4+1.8*t,1,2)]
    for y,px,sd,i in sorted(L,reverse=1):runner(x,TM[(i*2)%6],(px,y,0),t,sd,i*.3)
    X0=-5.2+5.6*t;ride(x,c,(X0,2.2,0),t,('veil',),mouth=(.9,1.3,.2));runner(x,TM[3],(X0+1.9,1.7,0),t,1,.2,mouth=(1.,1.1,-.3),look=(-.6,0));streaks(c,t,0,24,'FFFFFF',.45,5,8)
shot('c1',2.55,P4('gF'),lambda t:Cam((-3.6+4.3*t,-2.6,.85),(-3.4+4.9*t,2.6,1.0),23,lerp(-8,8,t/2.2)),c1,bg='5DBB49',ck=(41,37),pop=1);VO+=[('n5','c1',.0),('n6','c1',.0)]
VO[-2]=('n5','c1',.0);VO[-1]=('n6','c1',.60)
def c2(c,t,x):   # off the front of the trolley, and in
    h=.34;u=(t-h)/.50;ridef(x,c,(-.15,lerp(-1.4,.6,ease(t/1.2)).item(),0),t,('veil',),mouth=(1.,1.25,0) if t<.8 else 'dot',lk='open') if 0 else None
    X0=lerp(-3.4,-1.0,ease(t/.5)).item();ky=K([(0,0),(.9,1)],t);x.put(TM[5],(lerp(.1,-1.9,ease((t-h)/.35)).item(),7.5,.5*ease((t-h)/.3)*(1-ease((t-h-.3)/.3))),1.35,turn2=-62*ease((t-h)/.3),turn=-.2,lid=1.,brow=1.,mouth=(.8,1.1,-.3),lh=(-.33,.84),rh=(.20,.96),lk='open',rk='open')
    B=arc((-.45,2.4,.55),(1.9,8.9,1.9),.75)(cl(u)) if u>0 else lerp((4.6,1.2,.9),(-.45,2.4,.55),t/h);ride(x,c,(X0,2.4,0),t,('veil',),mouth=(1.,1.2,0) if t<.9 else 'dot')
    for i in range(7):q=arc((-.45,2.4,.55),(1.9,8.9,1.9),.75)(cl(u-.05*i)) if u-.05*i>0 else None;None if q is None or u>1 else (lambda A_:c.drawCircle(A_[0],A_[1],.13*A_[2],Pt('FFFFFF',.35-.045*i)))(x.at(q))
    X,Y,k,_=x.at(B);ball(c,X,Y,.14*k,t*900)
    if t>h and t<h+.25:X,Y,k,_=x.at((-.45,2.4,.55));[c.drawLine(X+math.cos(a)*.2*k,Y+math.sin(a)*.2*k,X+math.cos(a)*(.3+2.*(t-h))*k,Y+math.sin(a)*(.3+2.*(t-h))*k,Pt('FFFFFF',1,.05*k)) for a in np.arange(10)*.628];words(c,'DONK!',300,760,130,'FFE65A',K([(0,0),(.0,1)],t-h,.12))
    if u>1:words(c,'GOAL!',540,560,280,'FFE65A',K([(0,0),(.0,1)],t-h-.5,.14));r=np.random.default_rng(3);[(c.save(),c.translate(r.uniform(0,W),-60+(t-h-.5)*r.uniform(500,1300)),c.rotate(t*400+i*30),c.drawRect(skia.Rect.MakeXYWH(-12,-8,24,16),Pt(('F0507A','F6C445','4FC0B8','FFFFFF')[i%4])),c.restore()) for i in range(50)]
shot('c2',1.97,P4('gF'),lambda t:Cam(lerp((-1.6,-1.9,.60),(-.4,-1.6,.95),ease(t/1.2)),lerp((-.8,3.0,.9),(.9,8.,1.35),ease((t-.3)/.5)),lerp(23,27,ease((t-.4)/.5)),lerp(8,-7,ease(t/1.2))),c2,ck=(37,34),shake=lambda t:.02*math.exp(-max(0,t-.34)*7)*(t>.34)+.02*math.exp(-max(0,t-.84)*5)*(t>.84));VO+=[('n7','c2',.70)]
def c3(c,t,x):   # I scored?
    b=.06*abs(math.sin(t*10));[x.put(TM[i],((-1.5+1.0*i),1.9+.3*(i%2),.1*abs(math.sin(t*10+i))),1.35,turn=(.4,.2,-.2,-.4)[i],lid='happy',mouth=(1.,1.25,1.),lh=(-.28,.92),rh=(.28,.92),lk='fist',rk='fist',ltop=1,rtop=1) for i in range(4)]
    x.put(ink,(0,1.1,1.12+b),1.2,turn=K([(0,-.3),(.5,.3)],t),sit=.0,shadow=0,lid=1.,eye=1.1,brow=1.3,mouth=say_('i4',.10,t,.8,'smile'),lh=(-.28,.56),lk='open',rh=(.28,.84+.03*math.sin(t*12)),rk='fist',rtop=1);worn(c,ink,t,('veil','medal'));cup(c,ink,(.28,.84+.03*math.sin(t*12)))
    [x.put(TM[i],(q*.42,1.05,-.02+b),1.35,turn=-q*.1,lid='happy',mouth=(1.,1.25,1.),lh=(-.13 if q>0 else -.20,.98 if q>0 else .5),rh=(.13 if q<0 else .20,.98 if q<0 else .5),lk='flat',rk='flat') for i,q in((0,-1),(1,1))];r=np.random.default_rng(3);[(c.save(),c.translate(r.uniform(0,W),(r.uniform(0,H)+t*r.uniform(300,800))%H),c.rotate(t*400+i*30),c.drawRect(skia.Rect.MakeXYWH(-12,-8,24,16),Pt(('F0507A','F6C445','4FC0B8','FFFFFF')[i%4])),c.restore()) for i in range(44)]
shot('c3',1.75,P4('gF'),lambda t:Cam((.9*math.sin(-.5+.8*t),-1.55,.75),(0,1.3,1.45),24,-5+9*t),c3,ck=(34,31));VO+=[('i4','c3',.10)]
# thirty: washing
def sheetd(c,x,p0,w,h,col,t,pat=0,open_=0.):
    n=10;T_=[];B=[]
    for i in range(n+1):u=i/n;wv=.05*math.sin(u*9+t*7);T_.append(x.at((p0[0]+w*u,p0[1]+wv*.3,p0[2]-.06*math.sin(u*math.pi)))[:2]);B.append(x.at((p0[0]+w*u+.10*math.sin(t*6),p0[1]+wv-.5*open_*math.sin(u*math.pi),p0[2]-h+.04*math.sin(u*14+t*8)))[:2])
    p=skia.Path();p.moveTo(*T_[0]);[p.lineTo(*q) for q in T_[1:]];[p.lineTo(*q) for q in B[::-1]];p.close();c.drawPath(p,Pt(col));c.save();c.clipPath(p,doAntiAlias=True);k=x.at(p0)[2]
    if pat==1:[c.drawCircle(T_[0][0]+(.16+.32*i)*k,T_[0][1]+(.2+.32*j)*k,.07*k,Pt('FFFFFF',.9)) for i in range(7) for j in range(6)]
    if pat==2:[c.drawLine(T_[0][0]+(.1+.24*i)*k,T_[0][1]-50,T_[0][0]+(.1+.24*i)*k,T_[0][1]+2*k,Pt('FFFFFF',.85,.09*k)) for i in range(10)]
    [c.drawLine(*T_[i],*B[i],Pt(mix(col,'14066A',.35),.35,.03*k)) for i in range(2,n,3)];c.restore();c.drawPath(p,Pt(LN,1,max(4,.016*k)))
def d1(c,t,x):
    y=.95;z=1.92;x0=-7.6+6.6*t;c.drawLine(*x.at((-9,y,z))[:2],*x.at((0,y,z))[:2],Pt(LN,1,7));cut=lambda a:cl((x0+.6-a)/.5)
    sheetd(c,x,(-7.4,y+.05,z),1.5,1.15,'F6C445',t,1);ride(x,c,(x0,y-.02,0),t,('veil','medal','cup'),mouth=(1.,1.2,-.2),eye=1.,lid=1. if x0<-5.2 else .02);sheetd(c,x,(-5.6,y-.08,z),1.6,1.2,'4FC0D8',t,2,1.2*cut(-5.6)*(x0<-3.6));sheetd(c,x,(-3.7,y-.08,z),1.1,1.0,'F0668E',t,1,1.2*cut(-3.7));streaks(c,t,0,24,'FFFFFF',.5,5,8)
    for i in range(12):r=np.random.default_rng(i);X,Y,k,_=x.at((x0-.4-r.uniform(0,1.6),y-.2,r.uniform(.4,2.)));c.save();c.translate(X,Y);c.rotate(t*500+i*60);rr(c,-.05*k,-.02*k,.10*k,.04*k,.01*k,'E8C080',3,0);c.restore()
shot('d1',1.17,P4('bW'),lambda t:Cam((-6.6+5.2*t,-2.5,.95),(-6.5+5.7*t,1.,1.0),24,lerp(7,-9,t)),d1,ck=(30,27),pop=1);VO+=[('n8','d1',.0)]
def d2(c,t,x):   # wearing it
    x0=-7.2+2.6*t;X,Y,k=ride(x,c,(x0,.4,0),t,('veil','medal','pants','cup'),lid=K([(0,.02),(.5,1.)],t),eye=1.05,mouth='wob' if t<.9 else 'flat',brow=.9,tilt=5*math.sin(t*6),look=(.0,.9 if .6<t<1.2 else 0));[sheetd(c,x,(a,1.6,1.9),.9,.9,cc,t,i%2+1) for i,(a,cc) in enumerate(())];streaks(c,t,0,26,'FFFFFF',.5,5,8)
shot('d2',2.13,P4('bW'),lambda t:Cam((-7.0+2.6*t,-1.45,.95),(-7.05+2.6*t,.45,.90),25,6*math.sin(t*4)),d2,ck=(27,21));VO+=[('n9','d2',.0)]
def d3(c,t,x):   # hitching a lift
    X0=-2.2+6.2*t;b=.03*math.sin(t*24);x.prop((X0+8.0,-1.0,b*.5),lambda c:bus_side(c,t*24,face=dict(mouth='smile')));x.prop((X0+4.2,-1.05,4.05+.68),lambda c:piano(c,0,1,t));A_=x.at((X0+4.6,-1.05,5.45));pigeon(c,A_[0],A_[1],.42*A_[2],t)
    for i in range(5):a=(t*1.3+i/5)%1;c.save();c.translate(A_[0]+(a*.9-.4)*A_[2],A_[1]-(.3+.9*a)*A_[2]);c.drawCircle(0,0,.06*A_[2],Pt(LN));c.drawLine(.05*A_[2],0,.05*A_[2],-.24*A_[2],Pt(LN,1,.03*A_[2]));c.drawLine(.05*A_[2],-.24*A_[2],.17*A_[2],-.18*A_[2],Pt(LN,1,.04*A_[2]));c.restore()
    X,Y,k=ride(x,c,(X0-.55,-1.4,0),t,('veil','medal','pants','cup'),lh=(.34,.66),lk='fist',mouth=(.9,1.35,1.),lid='happy',brow=.8,lean=-16);q=ink.P((.34,.66)) if 0 else None;streaks(c,t,0,40,'FFFFFF',.6,6,9)
shot('d3',2.05,WA,lambda t:Cam((-2.0+5.9*t,-5.6,1.5),(-1.4+6.1*t,-1.1,lerp(1.1,1.9,ease(t/1.5)).item()),23,lerp(-9,7,t/1.7)),d3,bg='7CC4EC',ck=(21,20),shake=.006)
# twenty: the dog
def e1(c,t,x):
    x0=-3.0+5.4*t;DX,DY,k,_=x.at((x0-1.55+.35*ease((t-.7)/.5),-1.42,0));duke.stand(c,DX,DY,.95*k,run=(t*2.6)%1,t=t,lid=1.,ang=24,mouth=.4+.5*(math.sin(t*22)>0));ride(x,c,(x0,-1.4,0),t,('veil','medal','pants','cup'),turn=-.1,look=(-.9,0),mouth=(1.,1.25,-.3),brow=1.4);streaks(c,t,0,34,'FFFFFF',.55,5,8)
    if .25<t<.9:words(c,'WOOF!',330,620,170,'FFE65A',K([(0,0),(.25,1)],t,.14))
shot('e1',2.30,WA,lambda t:Cam((-3.2+5.0*t,-4.7,.70),(-3.3+5.3*t,-1.4,.85),23,lerp(9,-8,t/1.9)),e1,bg='7CC4EC',ck=(20,15),pop=1,shake=.006);VO+=[('n10','e1',.0),('n11','e1',.48)]
def e2(c,t,x):   # not my trousers
    d=t-.34;x0=1.2+.9*min(t,.4);b=d>0
    if not b:DX,DY,k,_=x.at((x0-1.15+.5*t,-1.42,0));duke.stand(c,DX,DY,.95*k,run=(t*2.6)%1,t=t,lid=1.,ang=24,mouth=1.);ride(x,c,(x0,-1.4,0),t,('veil','medal','pants','cup'),turn=-.1,mouth=(1.,1.25,-.3),brow=1.4)
    else:
        rx=x0+3.2*d;X,Y,k,_=x.at((x0-.6-.5*d,-1.42,0));duke.sit(c,X,Y,.86*k,t=t,lid=.5,ang=20,mouth=.1,tilt=12*math.sin(t*18));rr(c,X-.10*k,Y-.66*k+10*math.sin(t*18),.34*k,.15*k,.05*k,'2A3A8E',.016*k);rr(c,X-.06*k,Y-.60*k+10*math.sin(t*18),.12*k,.36*k,.04*k,'2A3A8E',.016*k);rr(c,X+.10*k,Y-.60*k+10*math.sin(t*18),.12*k,.34*k,.04*k,'2A3A8E',.016*k)
        g=gait(t*4.6/1.2,1,1,age='kid');g.update(turn=.3,lid=1.,eye=1.15,brow=1.4,mouth=say_('i5',.36,t,-.3,'wob'),lh=(.02,.36),rh=(-.04,.36),lk='flat',rk='flat',ltop=1,rtop=1);x.put(inkB,(rx,-1.35,0),1.2,**g);worn(c,inkB,t,('veil','medal','pants'))
    if b and d<.4:words(c,'RRRIP!',640,560,180,'FFE65A',K([(0,0),(.0,1)],d,.13))
shot('e2',1.75,WA,lambda t:Cam((1.5+1.7*t,-4.3,.75),(1.35+2.1*t,-1.4,.82),24,lerp(-7,6,t/1.7)),e2,bg='7CC4EC',ck=(15,11),shake=lambda t:.03*math.exp(-max(0,t-.34)*8)*(t>.34));VO+=[('i5','e2',.36)]
def e3(c,t,x):   # he is wearing them
    X0=-.8+4.4*t;DX,DY,k,_=x.at((X0-2.4+3.2*ease(t/1.2),-.35,0));k*=1.05;duke.stand(c,DX,DY,.95*k,run=(t*2.6)%1,t=t,lid=.8,ang=-6,mouth=.5,tongue=1)
    c.save();c.translate(DX-.30*k,DY-.62*k);c.rotate(-8+8*math.sin(t*16));rr(c,-.30*k,-.18*k,.46*k,.16*k,.05*k,'2A3A8E',.016*k);[rr(c,-.72*k,-.17*k+.15*q*k+.03*k*math.sin(t*18+q),.50*k,.12*k,.05*k,'2A3A8E',.016*k) for q in(0,1)];c.restore()
    g=gait(t*4.4/1.2,1,1,age='kid');g.update(turn=.45,lid=K([(0,1.),(.75,.6)],t),brow=K([(0,1.2),(.75,-.1)],t),mouth=(1.,1.2,-.2) if t<.75 else 'flat',look=(.6 if t>.6 else 0,0));x.put(inkB,(X0,-1.5,0),1.2,**g);worn(c,inkB,t,('veil','medal','pants'));streaks(c,t,0,26,'FFFFFF',.5,5,8)
shot('e3',1.70,WA,lambda t:Cam((-.6+4.4*t,-4.8,.8),(-.6+4.5*t,-1.4,.90),28,lerp(6,-6,t/1.4)),e3,bg='7CC4EC',ck=(11,10))
# ten: the roofs
RZ=lambda X:7.0   # the ridge
def f1(c,t,x):   # along the rooftops, straight at us, with the dog behind
    def RZ(q):u=cl((q-5.0)/1.3);return 6.34+.50*u+(.75*math.sin(math.pi*u) if 0<u<1 else 0)
    X0=3.6+3.9*t;D_=X0-1.9;DX,DY,k,_=x.at((D_,6.05,RZ(D_)));duke.stand(c,DX,DY,.95*k,run=(t*2.6)%1,t=t,lid=1.,ang=10,mouth=.5,tongue=1);g=gait(t*4.6/1.2,1,1,age='kid');g.update(turn=.30,lid=1.,eye=1.12,brow=1.3,mouth=(1.,1.25,-.2),shadow=0);x.put(inkB,(X0,5.95,RZ(X0)),1.2,**g);worn(c,inkB,t,('veil','medal','pants'));cup(c,inkB,g['rh'],t)
    r=np.random.default_rng(8);[(lambda A_:(c.save(),c.translate(A_[0],A_[1]),c.rotate(t*600+i*50),rr(c,-.08*A_[2],-.05*A_[2],.16*A_[2],.10*A_[2],.01*A_[2],('E8703A','F29A5A')[i%2],3,0),c.restore()))(x.at((X0-.3-r.uniform(0,1.3),5.7-r.uniform(0,.9),RZ(X0-.6)-r.uniform(0,1.1)+.5*abs(math.sin(t*9+i))))) for i in range(11)];lines(c,t,540,800,26,620,'FFFFFF',.45)
shot('f1',1.75,P4('sQ'),lambda t:Cam(lerp((11.2,3.1,7.0),(13.3,2.9,8.2),ease(t/1.6)),lerp((5.0,5.5,7.0),(7.7,5.45,7.25),t/1.7),25,lerp(9,-8,t/1.7)),f1,ck=(10,7.4),pop=1);VO+=[('n12','f1',.0),('n13','f1',.90)]
def f2(c,t,x):   # a gap.  slowly
    u=cl(t/1.65);v=.3*u+.7*ease(u);p=arc((-3.9,5.6,7.0),(1.9,5.4,6.6),1.5)(v);DX,DY,k,_=x.at(arc((-5.2,5.7,7.0),(.6,5.5,6.6),1.2)(v));c.save();c.translate(DX,DY);c.rotate(-14+30*u);duke.stand(c,0,0,.95*k,run=.25,t=t*.3,lid=1.,ang=0,mouth=.5,tongue=1,sha=0);c.restore()
    x.put(inkB,p,1.2,turn2=-14+26*u,side=1,walk=1,turn=.5,shadow=0,lft=(.27,.15),rft=(-.27,.12),lfr=10,rfr=-40,lh=(.33,.80),rh=(-.28,.86),lk='open',rk='fist',lid=1.,eye=1.1,brow=1.3,mouth=(1.,1.3,.4),sway=-1.2);worn(c,inkB,t*.4,('veil','medal','pants'));cup(c,inkB,(-.28,.86))
shot('f2',1.75,WA,lambda t:Cam(lerp((-2.4,-2.4,4.6),(.3,-2.2,4.9),ease(t/1.45)),lerp((-3.0,5.4,7.7),(.9,5.4,7.9),ease(t/1.45)),31,lerp(-13,12,ease(t/1.45))),f2,bg='7CC4EC',ck=(7.4,5.4),slow=.4)
# five: window
def g1(c,t,x):
    h=.62;d=t-h;X,Y,k,_=x.at((-2.05,2.92,1.62))
    if d<0:u=t/h;q=(540,960);s=lerp(.02,.16,inq(u)).item();c.save();c.translate(X,Y-.1*k);c.rotate(-20);ink_=inkB;ink_.rt=0.;ink_.draw(c,0,s*2.2*k,s*5*k,turn=0,shadow=0,lid=1.,eye=1.2,brow=1.5,mouth=(1.,1.3,-.2),lh=(-.33,.84),rh=(.33,.84),lk='open',rk='open',lft=(-.2,.1),rft=(.2,.1));worn(c,ink_,t,('veil','pants'));c.restore()
    else:
        p=lerp((-2.05,2.6,1.3),(-1.2,-.3,.55),outq(d/.5));x.put(inkB,p,lerp(1.1,1.2,d).item(),turn2=-30-300*outq(d/.7),turn=0,shadow=0,lid=.02,brow=1.3,mouth=(1.,1.3,-.2),lh=(-.33,.84),rh=(.33,.84),lk='open',rk='open',lft=(-.2,.1),rft=(.2,.1));r=np.random.default_rng(3)
        for i in range(34):a=r.uniform(0,6.28);s=r.uniform(20,90);q=outq(d/.6)*r.uniform(200,1100);c.save();c.translate(X+math.cos(a)*q,Y+math.sin(a)*q+700*d*d);c.rotate(d*600*r.uniform(-1,1)+i*40);p_=skia.Path();p_.moveTo(0,-s);p_.lineTo(s*.5,s*.4);p_.lineTo(-s*.4,s*.2);p_.close();c.drawPath(p_,Pt('D8F4FF',.9));c.drawPath(p_,Pt(LN,1,6));c.restore()
        words(c,'SMASH!',540,620,230,'FFE65A',K([(0,0),(.0,1)],d,.13));lines(c,t,X,Y,44,360,'FFFFFF',.7) if d<.4 else None
shot('g1',2.25,P4('kN'),lambda t:Cam(lerp((-1.8,-.1,1.25),(-1.6,-1.0,1.15),ease((t-.6)/.4)),(-1.95,2.6,1.40),25,lerp(-5,8,ease(t/1.3))),g1,ck=(5,4),pop=1,shake=lambda t:.06*math.exp(-max(0,t-.62)*6)*(t>.62),post=lambda r,c,t:impact(r,1) if .62<=t<.654 else impact(r,0) if .654<=t<.69 else None);VO+=[('n14','g1',.0),('n15','g1',.98)]
# four plates, three cups, two pans, one spoon
def foam(c,t,n=22):r=np.random.default_rng(9);[(c.drawCircle(X:=r.uniform(0,W)+40*math.sin(t*3+i),Y:=(r.uniform(0,H)-t*r.uniform(200,600))%H,s:=r.uniform(10,46),Pt('FFFFFF',.35)),c.drawCircle(X,Y,s,Pt('FFFFFF',.95,5)),c.drawCircle(X-s*.35,Y-s*.35,s*.18,Pt('FFFFFF'))) for i in range(n)]
def wash(k_):
    def f(c,t,x):
        n=4-k_;f_=int(t*30);a=t*26;x.put(inkB,(-2.2,1.75,0),1.2,turn=.1*math.sin(a),shadow=0,lid=.8,ang=12,brow=-.2,mouth=(.8,1.2,-.3),lh=(-.26+.10*math.sin(a),.62+.10*math.cos(a)),rh=(.26+.10*math.sin(a+2),.62+.10*math.cos(a+2)),lk='fist',rk='fist',ltop=1,rtop=1,tilt=5*math.sin(a*.7));worn(c,inkB,t,('veil','medal','pants'));foam(c,t)
        for i in range(n):
            u=(t*3.2+i/n)%1;X=540+math.cos(u*6.28)*380;Y=880+math.sin(u*6.28)*330;c.save();c.translate(X,Y);c.rotate(t*900+i*80)
            if k_==0:c.drawCircle(0,0,118,Pt('FFFFFF'));c.drawCircle(0,0,118,Pt(LN,1,14));c.drawCircle(0,0,72,Pt('8AC0F0',1,13))
            if k_==1:rr(c,-62,-70,124,140,26,('F0668E','F6C445','4FC0B8')[i],13,0);c.drawArc(skia.Rect.MakeXYWH(44,-38,66,76),-90,180,False,Pt(LN,1,22));c.drawArc(skia.Rect.MakeXYWH(44,-38,66,76),-90,180,False,Pt(('F0668E','F6C445','4FC0B8')[i],1,8))
            if k_==2:c.drawLine(90,0,300,0,Pt(LN,1,58));c.drawLine(90,0,300,0,Pt('E2463E',1,34));c.drawCircle(0,0,128,Pt('5A5A78'));c.drawCircle(0,0,128,Pt(LN,1,15));c.drawCircle(-26,-26,46,Pt('8A8AAA'))
            if k_==3:c.rotate(-t*900);c.rotate(20*math.sin(t*9));c.drawLine(0,0,0,300,Pt(LN,1,50));c.drawLine(0,0,0,300,Pt('D8DCEC',1,26));c.drawOval(skia.Rect.MakeXYWH(-64,-170,128,190),Pt('D8DCEC'));c.drawOval(skia.Rect.MakeXYWH(-64,-170,128,190),Pt(LN,1,14));c.drawOval(skia.Rect.MakeXYWH(-34,-140,40,80),Pt('FFFFFF'))
            c.restore()
        words(c,str(n),880,520,300,('FFE65A','6FE3FF','FF9AD8','8CF07A')[k_],K([(0,0),(.02,1)],t,.13))
    return f
for i,(k,d) in enumerate((('n16',1.20),('n17',1.06),('n18',1.08),('n19',1.10))):shot(f'w{i+1}',d,P4('kN'),(lambda i:lambda t:Cam((-2.2+1.75*math.sin((-.45,.45,-.30,.28)[i]*(1-1.5*t)),1.75-1.75*math.cos((-.45,.45,-.30,.28)[i]*(1-1.5*t)),(1.3,.8,1.2,1.0)[i]),(-2.2,1.8,.95),25,(-12,12,-9,5)[i]+14*t))(i),wash(i),ck=(4-i*.8,4-(i+1)*.8));VO+=[(k,f'w{i+1}',.0)]
# zero
def h1(c,t,x):
    u=outq(t/.34);p=lerp((1.9,.2,.5),(-1.35,1.15,.02),u);d=t-.34
    if d<0:x.put(inkB,p,1.2,turn2=-60*(1-u),side=-1,walk=1,turn=-.5,shadow=0,lft=(-.2,.1),rft=(.1,.12),lh=(-.33,.7),rh=(.2,.8),lk='open',rk='open',lid=1.,mouth=(1.,1.2,0));worn(c,inkB,t,('veil','medal','pants'));streaks(c,t,180,20,'FFFFFF',.5,5,8)
    else:sitB(x,c,t,lid=1.,eye=1.1,brow=1.2,mouth='wob',bob=-.03*math.exp(-d*6)*math.cos(d*20))
def sitB(x,c,t,**k):   # on the sofa, as if he had been there all day
    x.put(inkB,(-1.35,1.16,.17),1.2,**{**dict(shadow=0,sit=.0,turn=0,lh=(-.20,.36),rh=(.20,.36),lk='flat',rk='flat'),**k});worn(c,inkB,t,('veil','medal','pants'));X,Y,k_,_=x.at((-.72,1.1,.56));c.save();c.translate(0,0);inkC=ink;inkC.rt=0.;inkC.k=1.2*k_;inkC.org=V(X,Y);inkC.lw=max(1.4,.0088*inkC.k);inkC.c=c;cupS(c,X,Y,1.05*k_);c.restore()
def cupS(c,X,Y,k):
    p=skia.Path();p.moveTo(X-.11*k,Y-.29*k);p.lineTo(X+.11*k,Y-.29*k);p.quadTo(X+.10*k,Y-.12*k,X+.02*k,Y-.10*k);p.lineTo(X+.02*k,Y-.03*k);p.lineTo(X+.07*k,Y);p.lineTo(X-.07*k,Y);p.lineTo(X-.02*k,Y-.03*k);p.lineTo(X-.02*k,Y-.10*k);p.quadTo(X-.10*k,Y-.12*k,X-.11*k,Y-.29*k);p.close();[c.drawArc(skia.Rect.MakeXYWH(X+a*k,Y-.27*k,.09*k,.11*k),0,360,False,Pt(LN,1,.030*k)) or c.drawArc(skia.Rect.MakeXYWH(X+a*k,Y-.27*k,.09*k,.11*k),0,360,False,Pt('F6C445',1,.014*k)) for a in(-.17,.08)];c.drawPath(p,Pt('F6C445'));c.drawPath(p,Pt(LN,1,.012*k))
shot('h1',1.05,P4('rA'),lambda t:Cam(lerp((-.6,-2.5,.9),(-1.2,-1.5,1.0),ease(t/.5)),(-1.3,1.2,.85),25,lerp(-8,0,outq(t/.5))),h1,ck=(.8,0),pop=1,shake=lambda t:.03*math.exp(-max(0,t-.34)*8)*(t>.34));VO+=[('n20','h1',.42)]
def h2(c,t,x):   # oh.  hi, Mum
    m='i6' if t<1.25 else 'i7';sitB(x,c,t,lid=K([(0,1.),(.9,.6)],t),eye=1.05,brow=K([(0,1.3),(.9,.3)],t),turn=.35,look=(.6,0),mouth=say_(m,.10 if m=='i6' else 1.36,t,.3,'smile'),sweat=((-.85,.0-.25*(t%.9)),),lh=(-.20,.36),rh=K([(0,(.20,.36)),(.2,(.28,.66)),(.9,(.20,.36))],t),rk='open',tilt=K([(0,0),(1.3,-6)],t))
shot('h2',3.33,P4('rA'),lambda t:Cam(lerp((-1.5,-.95,1.0),(-1.05,-.55,1.02),ease(t/2.8)),(-1.32,1.2,.93),26,lerp(3,-3,t/2.9)),h2);VO+=[('i6','h2',.10),('i7','h2',1.36)]
MP=(2.72,-.60,.02)
def mums(x,c,t,up=0.,**k):   # in her armchair, behind the paper
    x.put(mum,(2.66,-.72,.06),1.66,**{**dict(shadow=0,sit=.0,turn=-.30,lid=.5,mouth='flat',lh=(-.17,.56-.0*up),rh=(.17,.56),lk='fist',rk='fist'),**k});news(c,mum,lerp(.74,.50,up).item(),.20,.28)
def j1(c,t,x):
    u=ease((t-.10)/.35);mums(x,c,t,u,mouth=say_('m1' if t<1.45 else 'm2',.40 if t<1.45 else 1.72,t,-.1,'flat'),look=(-.4 if t>1.4 else 0,.0 if t>1.4 else -.6),lid=K([(0,.5),(1.45,.62)],t),brow=K([(0,0),(1.5,.7)],t),turn=K([(0,-.3),(1.45,-.45)],t),tilt=K([(0,0),(1.5,4)],t))
shot('j1',3.15,P4('rB'),lambda t:Cam(lerp((.20,-2.35,1.05),(.75,-2.0,1.12),ease(t/2.5)),(2.64,-.66,1.06),26,lerp(-3,2,t/2.8)),j1);VO+=[('m1','j1',.40),('m2','j1',1.72)]
def j2(c,t,x):   # she has been home the whole time
    sitB(x,c,t,lid=1.,turn=.3,mouth=St([(0,'smile'),(1.05,'dot')],t),brow=K([(0,.3),(1.05,1.4)],t),eye=K([(0,1.),(1.05,1.15)],t),look=(.6,0));mums(x,c,t,1.,lid=.6,mouth='smirk',look=(-.5,0));X,Y,k,_=x.at((.35,.1,.44));mg=K([(0,0)],t);rr(c,X-.10*k,Y-.14*k,.18*k,.17*k,.03*k,'4FC0B8',.010*k,0);X,Y,k,_=x.at((.75,-.9,.02));duke.sit(c,X,Y,.80*k,t=t,lid=.45,ang=0,mouth=.1,hat=0)
shot('j2',2.25,P4('rA'),lambda t:Cam(lerp((.80,-3.9,1.35),(.92,-4.75,1.60),ease(t/1.5)),lerp((.1,.2,.85),(.80,.2,.90),ease(t/1.2)),19.5,lerp(3,0,t/1.9)),j2,bg='A4622C');VO+=[('n21','j2',.02)]
def j3(c,t,x):   # bzz
    u=ease((t-.45)/.25);mums(x,c,t,1.,lid=1. if t>1.0 else .6,eye=K([(0,1.),(1.05,1.25)],t),brow=K([(0,.1),(1.05,1.5)],t),mouth=St([(0,'flat'),(1.05,'dot')],t),look=(-.1,-.9 if t<1.5 else 0),turn=-.1)
    if t<1.95:phone(c,lerp(820,560,u).item(),lerp(2400,1180,u).item(),.95,t,'DAD',('Home in 1 min.','Hope you both','did the dishes x'),.72,-6+3*math.sin(t*44)*(.72<t<1.0))
shot('j3',2.85,P4('rB'),lambda t:Cam(lerp((.75,-2.0,1.12),(1.15,-1.75,1.15),ease(t/1.9)),(2.64,-.66,1.12),27,lerp(2,-4,ease(t/1.8))),j3)
live.SH=SH;live.VO=VO
if __name__=='__main__':main9(VO,'home1')
