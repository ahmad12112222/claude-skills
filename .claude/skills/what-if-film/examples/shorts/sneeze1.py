"""YOU SNEEZE, AND THE WHOLE WORLD STOPS.   sneeze1.py - [shot.frame,..] | run"""
import live;from live import *
_t=open('third.py').read();exec(_t[_t.index("def pigeon("):_t.index("# ---------------------------------------------------------------- socks")])
Q_=os.environ.get('PD','s2');P_=lambda k:f'{Q_}/{k}'
ink=Pup(**dict(INKH,age='kid',topc='F2542A',cord='FFFFFF',legc='2A3A8E'));nan=Pup(**dict(GRAN,topc='E85A9A'));cop=Pup(age='man',hair='peak',hairc='3A2A2A',hatc='2F4A9A',eye='3E8A6A',top='blazer',topc='2F4A9A',tie='2A1D55',legc='2F3560',shoe=('2A1D55','2A1D55'),ears=1)
ice=Pup(age='man',hair='curls',hairc='C8562E',eye='5A7AD8',top='tee',topc='4FC0B8',stripe='FFFFFF',legc='8A5A3A',shoe=('F6F3FA','F6F3FA'),ears=1);sky=Pup(age='kid',hair='pony',hairc='2FB8A8',eye='E0447A',top='hoodie',topc='8A5AD8',cord='F6C445',legc='2A2140',shoe=('F6C445','F6C445'),band='F6C445',lash=1);baker=Pup(age='man',hair='sides',hairc='8A5A3A',eye='C8761E',tache='8A5A3A',top='cardi',topc='FFFFFF',legc='5A7AC8',shoe=('7A4A32','7A4A32'),ears=1);drv=Pup(age='man',hair='messy',hairc='F2A93C',eye='3FA06A',top='tee',topc='3E62B8',legc='2A2140',ears=1);lady=Pup(**LADY)
C_=dict(i1=('s0ink',23.35,24.97),n1=('s2nar',.06,2.72),i2=('s0ink',26.45,27.32),n2=('s2nar',3.10,5.32),n3=('s2nar',5.42,6.56),n4=('s2nar',6.86,8.60),n5=('s2nar',9.10,11.72),i3=('s0ink',28.32,29.82),n6=('s2nar',12.30,13.64),n7=('s2nar',14.24,15.26),n8=('s2nar',15.42,16.96),n9=('s2nar',17.82,18.70),n10=('s2nar',18.78,20.66),n11=('s2nar',21.26,23.10),i4=('s0ink',30.95,32.78),n12=('s2nar',23.74,24.52),n13=('s2nar',25.23,26.68),n14=('s2nar',27.26,28.16),n15=('s2nar',28.45,34.02),n16=('s2nar',34.12,34.95),i5=('s0ink',34.08,35.62),i6=('s0ink',36.48,37.08),i7=('s0ink',38.30,39.38),g1=('s2nan',.15,2.04),g2=('s2nan',3.62,5.28),n17=('s2nar',35.66,37.52),n18=('s2nar',37.74,39.42),n19=('s2nar',40.14,41.95),i8=('s0ink',21.95,23.30))
live.NOCAP|={'i1','i7'};live.CUE.update(C_);CUE.update(C_);say_=lambda k,a,t,*q:cue(k,a,t,*q);SH=[];VO=[];WA='+'.join(P_(k) for k in('sW','sE','sA'))
def shot(nm,d,P,cam,draw,**o):SH.append((nm,d,P,cam,draw,o))
FZ=dict(sat=.48,tint=(.80,.95,1.18));_lm=(.299,.587,.114)
def _mx(s,tr):return [v for k in range(3) for v in ([(_lm[j]*(1-s)+(s if j==k else 0))*tr[k] for j in range(3)]+[0,0])]+[0,0,0,1,0]
def fz(c,f,k=1.):   # everybody but him goes the colour of a held breath
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(_mx(1-.44*k,(1-.14*k,1-.02*k,1+.14*k)))));f();c.restore()
_r=np.random.default_rng(31);MO=np.c_[_r.uniform(-9,12,420),_r.uniform(-5,5,420),_r.uniform(.2,5.5,420)]
def motes(c,x,a=.9):   # dust, stopped in the air.  it really hangs there as you fly past
    for i,p in enumerate(MO):
        X,Y,k,z=x.at(p)
        if .5<z<12 and -40<X<1120 and -40<Y<1960:s=max(1.5,k*.011*(1+(i%3)*.5));c.drawCircle(X,Y,s*2.6,Pt('FFFFFF',.20*a));c.drawCircle(X,Y,s,Pt('FFFFFF',a))
# ------------------------------------------------ things, in metres
def pm(P,c,x,y,H_,**k):c.save();c.translate(x,y);c.scale(.005,.005);P.draw(c,0,0,H_*200,**k);c.restore()   # a person inside something drawn in metres
def duck(c,t=0,wk=0,eye=1,fl=1,s=1.):   # a duckling, about 22 cm of opinion
    c.save();c.scale(fl*s,s);b=.008*math.sin(t*14)*wk
    for q in(-1,1):c.drawLine(.03*q,-.05,.03*q+.02*wk*math.sin(t*14+q),-.004,Pt('F2862A',1,.016));c.drawLine(.03*q,-.004,.03*q+.035,-.004,Pt('F2862A',1,.014))
    p=skia.Path();p.moveTo(-.13,-.10);p.quadTo(-.10,-.02,.0,-.03);p.quadTo(.10,-.03,.10,-.11);p.quadTo(.06,-.16,-.02,-.14);p.quadTo(-.09,-.12,-.13,-.10);p.close();c.drawPath(p,Pt('FFD83A'));c.drawPath(p,Pt(LN,1,.011));p=skia.Path();p.moveTo(-.06,-.10);p.quadTo(-.02,-.05,.05,-.09);c.drawPath(p,Pt('E8A82A',1,.014))
    c.drawCircle(.07,-.20+b,.068,Pt('FFD83A'));c.drawCircle(.07,-.20+b,.068,Pt(LN,1,.011));p=skia.Path();p.moveTo(.125,-.215+b);p.quadTo(.19,-.20+b,.195,-.185+b);p.quadTo(.16,-.165+b,.125,-.175+b);p.close();c.drawPath(p,Pt('F2862A'));c.drawPath(p,Pt(LN,1,.008))
    if eye:c.drawCircle(.090,-.215+b,.015,Pt(LN));c.drawCircle(.095,-.220+b,.005,Pt('FFFFFF'))
    else:c.drawLine(.075,-.212+b,.105,-.212+b,Pt(LN,1,.009))
    c.drawLine(.05,-.262+b,.03,-.30+b,Pt(LN,1,.010));c.restore()
def wheel(c,x,y,r,a):
    c.drawCircle(x,y,r,Pt('2A2140'));c.drawCircle(x,y,r,Pt(LN,1,.05));c.drawCircle(x,y,r*.56,Pt('E4E0F0'));c.drawCircle(x,y,r*.56,Pt(LN,1,.03));[c.drawCircle(x+r*.34*math.cos(a+k*1.2566),y+r*.34*math.sin(a+k*1.2566),.04,Pt(LN)) for k in range(5)]
def bus_side(c,a=0.,drive=1,face=None,pian=0.,t=0.):   # front at x=0, going right, 7.4 m long
    L=7.4;c.drawOval(skia.Rect.MakeXYWH(-L,-.10,L+.2,.26),Pt('140A40',.40,0,.07));rr(c,-L,-4.05,L,3.70,.34,'E2263C',.06);c.drawRect(skia.Rect.MakeXYWH(-L+.05,-2.36,L-.1,.26),Pt('F6EAD2'));c.drawLine(-L+.05,-2.36,-.05,-2.36,Pt(LN,1,.035));c.drawLine(-L+.05,-2.10,-.05,-2.10,Pt(LN,1,.035))
    for i in range(6):
        x=-L+.28+1.10*i;rr(c,x,-3.72,.94,.98,.12,'BFE8F6',.04,0);p=skia.Path();p.moveTo(x+.16,-2.82);p.lineTo(x+.50,-3.64);p.lineTo(x+.68,-3.64);p.lineTo(x+.34,-2.82);p.close();c.drawPath(p,Pt('FFFFFF',.55))
        if i<5:rr(c,x,-1.92,.94,.86,.12,'BFE8F6',.04,0);p=skia.Path();p.moveTo(x+.16,-1.14);p.lineTo(x+.46,-1.84);p.lineTo(x+.62,-1.84);p.lineTo(x+.32,-1.14);p.close();c.drawPath(p,Pt('FFFFFF',.55))
    rr(c,-.98,-3.72,.80,.98,.12,'BFE8F6',.04,0);rr(c,-1.55,-1.95,1.30,1.02,.14,'D6F2FA',.045,0);c.save();c.clipRect(skia.Rect.MakeXYWH(-1.53,-1.93,1.26,.98));pm(drv,c,-.92,.35,2.05,**{**dict(turn=.5,lid=.8,mouth='smile',shadow=0,lh=(.16,.52),rh=(.20,.52),lk='fist',rk='fist',look=(.3,0)),**(face or {})});c.restore();c.drawLine(-.52,-.98,-.34,-1.30,Pt(LN,1,.05))
    for x in(-L+1.45,-1.55):c.drawArc(skia.Rect.MakeXYWH(x-.66,-1.10,1.32,1.32),180,180,True,Pt(LN));wheel(c,x,-.44,.48,a)
    c.drawCircle(-.10,-.86,.13,Pt('FFF0A0'));c.drawCircle(-.10,-.86,.13,Pt(LN,1,.035));rr(c,-L+.3,-.98,1.2,.20,.05,'F6C445',.02,0);f=skia.Font(LIL,.42);mt(c,'MARKET STREET  7',-5.7,-2.155,.20);c.drawLine(-L+.3,-3.94,-.5,-3.94,Pt('FFFFFF',.5,.06))
def bus_front(c,t=0.,face=None,shake=0.):   # 2.5 m wide, coming at you
    c.drawOval(skia.Rect.MakeXYWH(-1.5,-.14,3.0,.34),Pt('140A40',.45,0,.08));[rr(c,q*.98-.20,-.62,.40,.62,.08,'2A2140',.04,0) for q in(-1,1)];rr(c,-1.30,-4.10,2.60,3.72,.30,'E2263C',.06);rr(c,-1.10,-3.72,2.20,1.05,.14,'BFE8F6',.045,0);rr(c,-1.10,-2.16,2.20,1.14,.14,'D6F2FA',.05,0);c.save();c.clipRect(skia.Rect.MakeXYWH(-1.08,-2.14,2.16,1.10));pm(drv,c,.38,.30,2.15,**{**dict(turn=-.1,lid=.02,mouth=(.95,1.2,.1),shadow=0,lh=(-.22,.50),rh=(.10,.60),lk='fist',rk='open',tilt=8),**(face or {})});c.restore()
    for X0,Y0 in((-.9,-2.72),(-.9,-1.10)):
        p=skia.Path();p.moveTo(X0,Y0);p.lineTo(X0+.5,Y0-.90);p.lineTo(X0+.85,Y0-.90);p.lineTo(X0+.35,Y0);p.close();c.drawPath(p,Pt('FFFFFF',.45))
    rr(c,-.78,-2.60,1.56,.36,.06,'241C54',.035,0);mt(c,'7  NOWHERE',-.66,-2.325,.27,'FFD84A');c.drawLine(-.9,-1.06,-.2,-1.30,Pt(LN,1,.04));[c.drawCircle(q*.92,-.78,w_,Pt(cc)) for q in(-1,1) for w_,cc in((.20,LN),(.165,'FFF6C8'))];rr(c,-.52,-.94,1.04,.30,.06,'C8CCE0',.035,0);[c.drawLine(-.42+.14*i,-.90,-.42+.14*i,-.68,Pt(LN,1,.025)) for i in range(7)];rr(c,-.36,-.56,.72,.20,.04,'F6C445',.03,0);mt(c,'DUCK 1',-.27,-.405,.17)
def piano(c,rot_=0.,keys=0.,t=0.):   # an upright, 1.5 m wide, origin in its middle
    c.save();c.rotate(rot_);[rr(c,q*.66-.06,.40,.12,.28,.03,'5A2E1E',.02,0) for q in(-1,1)];rr(c,-.78,-.66,1.56,1.12,.06,'8A4A2A',.030);rr(c,-.84,-.74,1.68,.13,.04,'A85A32',.026,0);rr(c,-.62,-.50,.56,.34,.03,'743A20',.018,0);rr(c,.06,-.50,.56,.34,.03,'743A20',.018,0);rr(c,-.84,-.06,1.68,.24,.03,'A85A32',.026,0)
    for i in range(14):d=.03 if keys and math.sin(t*30+i*2.3)>.3 else 0;rr(c,-.77+.11*i,-.03+d,.10,.17,.012,'FFFDF6',.010,0)
    [c.drawRect(skia.Rect.MakeXYWH(-.69+.11*i,-.03,.055,.10),Pt(LN)) for i in range(13) if i%7 not in(2,6)];c.drawLine(-.66,-.62,.3,-.62,Pt('FFFFFF',.35,.03));[c.drawCircle(q*.34-.06,-.40,.035,Pt('F6C445')) for q in(-1,1)];c.restore()
def mattr(c,sq=0.,w=1.0,fold=0.):   # a mattress, seen from the side
    h=.30*(1-sq);rr(c,-w*(1+sq*.25),-h,2*w*(1+sq*.25),h,min(.12,h*.45),'F6F3FA',.026);[c.drawLine(-w*.86+.215*w*i,-h*.92,-w*.86+.215*w*i,-h*.08,Pt('9AC0E8',1,.045)) for i in range(9)];rr(c,-w*(1+sq*.25),-h,2*w*(1+sq*.25),h,min(.12,h*.45),'F6F3FA',.026,0) if 0 else c.drawRoundRect(skia.Rect.MakeXYWH(-w*(1+sq*.25),-h,2*w*(1+sq*.25),h),min(.12,h*.45),min(.12,h*.45),Pt(LN,1,.026))
def skate(c,a=0.):rr(c,-.36,-.11,.72,.05,.025,'F0507A',.014,0);[c.drawCircle(q*.24,-.04,.042,Pt('FFF6C8')) or c.drawCircle(q*.24,-.04,.042,Pt(LN,1,.013)) for q in(-1,1)]
def poo(c,s=1.,st=0.):
    p=skia.Path();p.moveTo(0,-.17*(1+st));p.cubicTo(.03,-.08,.10,-.05,.10,.03);p.cubicTo(.10,.10,-.10,.10,-.10,.03);p.cubicTo(-.10,-.05,-.03,-.08,0,-.17*(1+st));p.close();c.save();c.scale(s,s);c.drawPath(p,Pt('FFFFFF'));c.save();c.clipPath(p,doAntiAlias=True);c.drawCircle(.05,.07,.09,Pt('D8D2EC'));c.drawCircle(.02,.02,.03,Pt('8AA08A'));c.restore();c.drawPath(p,Pt(LN,1,.018));c.drawCircle(-.035,.01,.018,Pt('FFFFFF'));c.restore()
def cone(c,x,y,s,lick=0,rot_=0):
    c.save();c.translate(x,y);c.rotate(rot_);p=skia.Path();p.moveTo(-.28*s,-.1*s);p.lineTo(.28*s,-.1*s);p.lineTo(0,.75*s);p.close();c.drawPath(p,Pt('E8A85A'));c.drawPath(p,Pt(LN,1,.05*s));[c.drawLine(-.18*s+.12*s*i,-.06*s,-.06*s+.06*s*i,.42*s,Pt('B8743A',1,.025*s)) for i in range(4)]
    if not lick:[(c.drawCircle(a*s,b*s,q*s,Pt(cc)),c.drawCircle(a*s,b*s,q*s,Pt(LN,1,.05*s)),c.drawCircle(a*s-.09*s,b*s-.1*s,.06*s,Pt('FFFFFF',.9))) for a,b,q,cc in((0,-.28,.33,'F0668E'),(0,-.72,.27,'FFF3DC'))]
    c.restore()
def wrl(x,p,f,**k):x.prop(p,f,**k)
def fly_pigeon(c,x,p,s,t,up=1.,fl=1):   # wings out, mid-beat
    X,Y,k,_=x.at(p);c.save();c.translate(X,Y);c.scale(fl*k*s/100,k*s/100)
    for q in(-1,1):z=skia.Path();z.moveTo(-10,-42);z.quadTo(-30*q-10,-42-75*up,-44,-60-95*up*(1 if q<0 else .8));z.quadTo(30,-80-50*up,26,-44);z.close();c.drawPath(z,Pt('7A84B4' if q<0 else '9AA4CC'));c.drawPath(z,Pt(LN,1,3.))
    pigeon(c,0,0,100,t);c.restore()
# the street's people, all stuck
LVb=.1;NP=(1.1,3.0,LVb);PI=(1.1,3.0,6.3);DK=[(2.15-.46*i,-1.52+.05*(-1)**i,0.) for i in range(6)]+[(-1.18,-1.50,0.)];BX=(-1.9,-1.35,0.)
def nan_(x,p=NP,t=0.,t2=0.,**k):return x.put(nan,p,1.50,turn2=t2,**{**dict(turn=-.25,lid='happy',mouth='smile',lh=(-.19,.36),rh=(.17,.42),lk='fist',rk='fist'),**k})
def bag(c,P,h,s,col='F2B632'):q=P.P(h);X,Y=q.x(),q.y();c.drawArc(skia.Rect.MakeXYWH(X-.10*s,Y-.02*s,.20*s,.22*s),180,180,False,Pt(LN,1,.022*s));rr(c,X-.17*s,Y+.10*s,.34*s,.30*s,.04*s,col,.014*s)
def crowd(c,x,who='cisbl',froz=1,t=0.,st=0):
    def f():
        if 'b' in who:x.put(baker,(5.2,3.9,LVb),1.72,turn=-.4,lid=1.,mouth=(.7,1.,.5),lh=(-.30,.62),rh=(.12,.52),lk='open',rk='flat',occ=1)
        if 'l' in who:x.put(lady,(-3.6,3.6,LVb),1.66,turn=.4,lid=.6,mouth='smile',lh=(-.18,.40),rh=(.24,.70),rk='point',occ=1)
        if 'c' in who:x.put(cop,(3.0,2.95,LVb),1.78,turn=-.3,lid=.9,mouth=(.5,1.,0),lh=(-.15,.44),rh=(.30,.72),lk='fist',rk='flat',brow=.3)
        if 'i' in who:x.put(ice,(-1.9,2.85,LVb),1.76,turn=.25,lid='happy',mouth=(.8,1.1,.6),lh=(-.16,.40),rh=(.13,.60),rk='fist',lk='relax');q=ice.P((.13,.60));cone(c,q.x()+6,q.y()-.07*ice.k,.10*ice.k);ice.hand((.13,.60),(0,1),'fist',-1)
        if 's' in who:
            x.prop((-.35,1.1,.62),lambda c:(c.rotate(-24),skate(c))) if not st else None;x.put(sky,(-.30,1.1,.80),1.28,shadow=0,side=1,walk=1,turn=.5,lft=(.10,.06),rft=(-.16,.10),lean=-10,lh=(.28,.78),rh=(-.30,.72),lk='open',rk='open',mouth=(.9,1.2,.8),lid=1.,sway=-.9)
    fz(c,f) if froz else f()
def busd(c,x,froz=1,dx=0.,a=.3,face=None):f=lambda:x.prop((BX[0]+dx,BX[1],0),lambda c:bus_side(c,a,face=face));fz(c,f) if froz else f()
# ------------------------------------------------ shots
T_=24.55-23.35
def a1(c,t,x):   # the sneeze
    b=t-T_;a=ease(t/1.0);tl=lerp(0,-20,a).item() if b<0 else K([(0,-20),(.0,20),(.35,4)],b,.10);y=.05 if b<0 else 0
    x.put(ink,(.9,1.9,LVb),1.2,turn=.1,shadow=0,tilt=-tl*.3,hd=(0,.020*a if b<0 else -.03*(b<.3)),pitch=.16*a if b<0 else -.12*(b<.3),lid=K([(0,.8),(.5,.35)],t) if b<0 else .02 if b<.45 else 1.,brow=lerp(.2,1.5,a).item() if b<0 else -.2 if b<.45 else 1.1,mouth=(.25+.75*a,.9,-.2) if b<0 else (1.,1.5,-.4) if b<.30 else 'dot',lh=lerp((-.16,.42),(-.26,.66),a) if b<0 else (-.30,.34),rh=lerp((.16,.42),(.06,.66),a) if b<0 else (.30,.34),rk='open' if b<0 else 'fist',lk='open' if b<0 else 'fist',rtop=1,lean=-7*a if b<0 else 16*math.exp(-max(0,b)*5),sway=-.6 if b<0 else 1.2*math.exp(-max(0,b)*4),sweat=())
    q=ink.P(ink.h(ink.t*.45,-.45));X,Y=q.x(),q.y()
    if t<T_:[c.drawCircle(X+300*math.cos(i*2.4+t*3)*(1-a*.5),Y-60+260*math.sin(i*1.7+t*2)*(1-a*.5),5+2*(i%3),Pt('FFF6C8',.8)) for i in range(12)];words(c,'AHH...',540,440,lerp(90,200,a).item(),'FFFFFF',1.,-.08)
    if 0<b<.5:
        r=np.random.default_rng(3);[c.drawCircle(X+math.cos(z:=r.uniform(0,6.28))*(v:=r.uniform(300,1500)*outq(b/.5)),Y+math.sin(z)*v,r.uniform(5,22)*(1-b/.5),Pt('E8F8FF',.9)) for _ in range(70)];lines(c,t,X,Y,70,330,'FFFFFF',.9,18);words(c,'CHOO!',540,520,330,'FFE65A',K([(0,0),(.0,1)],b,.14))
    if b>.08:[ring(c,X,Y,2400*outq((b-.08-.07*j)/.42),60-16*j,'FFFFFF',1-cl((b-.08-.07*j)/.42)) for j in range(3) if b>.08+.07*j]
shot('a1',1.86,P_('sP'),lambda t:Cam(lerp((.95,.10,1.02),(.90,.72,1.06),ease(t/1.15)) if t<T_ else lerp((.9,.55,1.0),(.9,-.25,1.10),outq((t-T_)/.4)),(.9,1.9,1.02),27,lerp(0,-9,ease(t/1.1)) if t<T_ else 7*math.exp(-(t-T_)*5)),a1,soft=2.4,shake=lambda t:.004*(t>.7)+.045*math.exp(-max(0,t-T_)*6)*(t>T_),sat=lambda t:lerp(1,.40,ease((t-T_-.2)/.3)).item(),tint=lambda t:tuple(lerp((1,1,1),(.80,.95,1.18),ease((t-T_-.2)/.3))),post=lambda r,c,t:impact(r,1) if T_<=t<T_+.034 else impact(r,0) if T_+.034<=t<T_+.10 else None);VO+=[('i1','a1',.0)]
ME=(.0,2.2,LVb)
def world(c,x,t,me=None,who='cislb',ducks=1,bus=1,st=0):
    X=x;fz(c,lambda:nan_(X,NP,t));crowd(c,x,who,1,t,st);me() if me else None
    if bus:busd(c,x)
    if ducks:fz(c,lambda:[X.prop(p,lambda c:duck(c,0,1,fl=1)) for p in DK[::-1]])
    for i,(p,s) in enumerate((((-2.6,.6,2.5),.42),((2.3,.9,2.9),.40),((3.9,-.2,2.2),.44))):fz(c,lambda:fly_pigeon(c,x,p,s,0,(1.,.3,-.4)[i],(1,-1,1)[i]))
    motes(c,x)
def me_(x,t,**k):return lambda:x.put(ink,ME,1.2,**{**dict(turn=K([(0,0),(.5,.6),(1.2,-.6),(2.,0)],t),lid=1.,brow=1.,mouth='dot',look=(K([(0,0),(.5,.6),(1.2,-.6),(2.,0)],t),0),lh=(-.17,.44),rh=(.17,.44)),**k})
def a2(c,t,x):world(c,x,t,me_(x,t))
shot('a2',2.85,WA,lambda t:(lambda u:Cam(lerp((.1,.6,1.05),(2.3,-6.2,1.85),u),lerp((0,2.2,1.0),(.3,2.0,1.45),u),lerp(27,25,u),lerp(9,-3,u)))(ease((t-.10)/1.9)),a2,depth=1,**FZ,bg='6FA2CC');VO+=[('n1','a2',.0)]
def a3(c,t,x):
    fz(c,lambda:x.put(ice,(-.75,2.95,LVb),1.76,turn=.25,lid='happy',mouth=(.8,1.1,.6),lh=(-.16,.40),rh=(.13,.60),rk='fist'));x.put(ink,(.25,2.1,LVb),1.2,turn=K([(0,.5),(.55,-.3)],t),lid=1.,eye=1.08,brow=1.1,mouth=say_('i2',.10,t,-.1,'dot'),lh=(-.17,.44),rh=K([(0,(.17,.44)),(.08,(.27,.68))],t),rk='open',tilt=5*math.sin(t*5));motes(c,x)
shot('a3',1.15,P_('sP'),lambda t:Cam((.25+1.1*math.sin(-.7+1.2*t),2.1-1.75*math.cos(-.7+1.2*t),1.12),(.22,2.2,1.0),27,-5+8*t),a3,**FZ);VO+=[('i2','a3',.10)]
def a4(c,t,x):   # nose to nose with a bus
    fz(c,lambda:x.prop((-1.9,-1.35,0),lambda c:bus_front(c,0)));x.put(ink,(-.95,-1.95,0),1.2,side=-1 if 0 else 0,turn=-.2,lid=.9,brow=.8,mouth='smirk' if t>1. else 'dot',look=(.6,.1),rh=K([(0,(.17,.44)),(.5,(.30,.66)),(.72,(.25,.62)),(.9,(.30,.66)),(1.1,(.25,.62))],t,.08),rk='point',re=-1,tilt=4*math.sin(t*4));motes(c,x)
    for q in(.55,.95):
        if 0<t-q<.2:words(c,'tink',700,900,70,'FFFFFF',1)
shot('a4',2.38,P_('sC'),lambda t:Cam(lerp((5.4,-2.2,.55),(1.35,-1.75,.95),ease(t/1.5)),lerp((-1.9,-1.3,2.0),(-1.9,-1.55,1.35),ease(t/1.6)),25,lerp(-12,4,ease(t/1.8))),a4,**FZ);VO+=[('n2','a4',.03)]
def a5(c,t,x):
    a=720*outq((t-.35)/.8)*(t>.35);p=(.95,1.5,1.55)
    fz(c,lambda:[fly_pigeon(c,x,q,.42,0,u,f) for q,u,f in(((-.2,2.6,2.2),.4,1),((2.0,2.9,2.5),-.3,-1),((.2,3.4,3.0),1.,1))]);X,Y,k,_=x.at(p);c.save();c.translate(X,Y-.16*k);c.rotate(a);c.translate(-X,-(Y-.16*k));fz(c,lambda:fly_pigeon(c,x,p,.44,0,1.,-1));c.restore();x.put(ink,(.35,1.7,LVb),1.2,turn=.45,lid=.95,brow=.9,mouth='smile' if t>.4 else 'dot',look=(.6,.5),rh=K([(0,(.20,.50)),(.22,(.30,.78)),(.45,(.24,.62))],t,.1),rk='point',re=-1,lh=(-.17,.42));motes(c,x)
shot('a5',1.25,P_('sP'),lambda t:Cam(lerp((1.6,-.7,1.0),(.5,-.55,1.5),ease(t/1.1)),(.65,1.8,1.35),26,lerp(8,-6,ease(t))),a5,**FZ);VO+=[('n3','a5',.0)]
PO=(-.05,2.15,2.25)
def a6(c,t,x):   # not even that
    fz(c,lambda:fly_pigeon(c,x,(PO[0]+.05,PO[1]+.1,3.05),.50,0,1.,1));x.put(ink,(.28,2.35,LVb),1.2,turn=-.45,lid=1.,eye=1.1,brow=1.,mouth=K([(0,0),(1.,0)],t) and 'dot' or 'wob',look=(-.6,.9),pitch=.10,tilt=-6,lh=(-.14,.50),rh=(.17,.44),lk='fist');x.prop(PO,lambda c:(c.rotate(3*math.sin(t*2)),poo(c,1.05)));X,Y,k,_=x.at(PO);[c.drawLine(X+math.cos(a)*.22*k,Y+math.sin(a)*.22*k,X+math.cos(a)*.34*k,Y+math.sin(a)*.34*k,Pt('FFFFFF',.9,.018*k)) for a in np.arange(8)*.785+t];motes(c,x)
shot('a6',1.85,'s2/sA+s2/sU',lambda t:Cam(lerp((.75,.45,1.15),(-.55,.75,1.45),ease(t/1.7)),lerp((.15,2.4,1.5),(.02,2.3,2.15),ease(t/1.3)),lerp(24,33,ease(t/1.5)),lerp(-8,10,ease(t/1.7))),a6,**FZ,bg='6FA2CC');VO+=[('n4','a6',.02)]
# the sensible thing
def b1(c,t,x):   # moustache
    p=(1.1,2.9,LVb);fz(c,lambda:x.put(cop,p,1.78,turn=-.05,lid=.9,mouth='flat',lh=(-.15,.44),rh=(.15,.44),brow=.3));u=cl((t-.12)/.45);R_=cop
    a=R_.h(-.42,-.20);P=[R_.P(R_.h(q*.42*1.0,-.30+.16*abs(q)**1.5*(-1)+.10*(abs(q)>.8)+.03)) for q in np.linspace(-1,1,25)];n=int(24*u)
    for i in range(n):w=.030*R_.k*(1.1-abs(i-12)/14);c.drawLine(P[i].x(),P[i].y(),P[i+1].x(),P[i+1].y(),Pt(LN,1,w*1.3))
    if u>=1:[c.drawCircle(R_.P(R_.h(q*.50,-.20)).x(),R_.P(R_.h(q*.50,-.20)).y(),.022*R_.k,Pt(LN,1,.014*R_.k)) for q in(-1,1)]
    q=P[min(24,n)];x.put(ink,(1.72,2.35,.42),1.2,turn=-.6,lid=.6,ang=10,mouth='smirk',look=(-.6,.1),lh=(-.30,.72),lk='point',le=1,rh=(.2,.4));c.drawLine(q.x(),q.y(),q.x()+70,q.y()+46,Pt(LN,1,30));c.drawLine(q.x()+12,q.y()+8,q.x()+70,q.y()+46,Pt('E2263C',1,19));motes(c,x,.6)
shot('b1',.95,P_('sP'),lambda t:Cam(lerp((.2,.9,1.3),(1.15,.95,1.52),outq(t/.28)),(1.32,2.8,1.42),25,lerp(-16,3,outq(t/.28))),b1,**FZ);VO+=[('n5','b1',.02)]
def b2(c,t,x):   # somebody else's ice cream
    fz(c,lambda:x.put(ice,(-1.2,2.9,LVb),1.76,turn=.25,lid='happy',mouth=(.8,1.1,.6),lh=(-.16,.40),rh=(.13,.60),rk='fist'));q=ice.P((.13,.60));lk=t>.34;fz(c,lambda:(cone(c,q.x()+6,q.y()-.07*ice.k,.10*ice.k,lick=lk),ice.hand((.13,.60),(0,1),'fist',-1)))
    x.put(ink,(-.45,2.5,LVb+.02+.10*(t<.34)),1.2,turn=-.5,lid=St([(0,.9),(.34,'happy')],t),mouth=(1.,1.35,.4) if t<.34 else (.3+.3*abs(math.sin(t*22)),1.,.6),look=(-.5,.2),tilt=K([(0,-12),(.34,6)],t,.1),lh=(-.17,.42),rh=(.17,.42),brow=.9)
    if t>.34:m=ink.P(ink.h(-.2,-.42));[c.drawCircle(m.x()+a,m.y()+b,w,Pt(cc)) for a,b,w,cc in((-34,14,20,'F0668E'),(26,24,16,'FFF3DC'),(0,-18,13,'F0668E'))]
    motes(c,x,.6)
shot('b2',.88,P_('sP'),lambda t:Cam(lerp((.9,.6,1.2),(-.75,.75,1.18),outq(t/.28)),(-.8,2.7,1.15),26,lerp(18,-4,outq(t/.28))),b2,**FZ)
def b3(c,t,x):   # everybody swaps hats
    fz(c,lambda:x.put(lady,(-.1,2.9,LVb),1.66,turn=.1,lid=.6,mouth='smile',lh=(-.18,.40),rh=(.18,.40)));x.put(ink,(.85,2.45,LVb),1.2,turn=-.2,lid='happy',mouth=(.9,1.3,1.),lh=(-.17,.42),rh=(.28,.80),rk='open',tilt=5*math.sin(t*9));q=ink.P(ink.h(0,.92));k=ink.k*.17;u=K([(0,-3.),(.16,0)],t,.14);c.save();c.translate(q.x(),q.y()+u*60);c.rotate(-8);c.drawOval(skia.Rect.MakeXYWH(-1.35*k,-.28*k,2.7*k,.56*k),Pt('F2D28A'));c.drawOval(skia.Rect.MakeXYWH(-1.35*k,-.28*k,2.7*k,.56*k),Pt(LN,1,.07*k));p=skia.Path();p.moveTo(-.72*k,-.06*k);p.cubicTo(-.7*k,-.98*k,.7*k,-.98*k,.72*k,-.06*k);p.close();c.drawPath(p,Pt('F2D28A'));c.drawPath(p,Pt(LN,1,.07*k));c.drawLine(-.70*k,-.16*k,.70*k,-.16*k,Pt('E2263C',1,.16*k));c.restore()
    h=lady.P(lady.h(0,.90));fz(c,lambda:pigeon(c,h.x()-10,h.y()-30,.34*lady.k*.9,0));motes(c,x,.6)
shot('b3',.95,P_('sP'),lambda t:Cam(lerp((-1.4,.7,1.3),(.42,.55,1.2),outq(t/.28)),(.42,2.7,1.16),25,lerp(-18,4,outq(t/.28))),b3,**FZ)
def b4(c,t,x):   # best day ever
    a=8*math.sin(t*6);fz(c,lambda:x.put(cop,(1.25,3.0,LVb),1.78,turn=-.1,lid=.9,mouth='flat',lh=(-.15,.44),rh=(.15,.44)));x.put(ink,(.45,2.1,LVb+.05*abs(math.sin(t*8))),1.2,turn=.05,lid='happy',brow=.9,mouth=say_('i3',.08,t,1.,'smile'),lh=(-.30,.86),rh=(.28,.72),lk='fist',rk='fist',ltop=1,tilt=a*.5);q=ink.P((.28,.72));cone(c,q.x()+4,q.y()-.10*ink.k,.13*ink.k,0,8);ink.hand((.28,.72),(0,1),'fist',-1);h=ink.P(ink.h(.25,.95));fz(c,lambda:pigeon(c,h.x(),h.y(),.30*ink.k,0))
    for q_ in(-1,1):e=ink.P(ink.h(ink.t*.42+q_*.38,.04));w=.062*ink.k;rr(c,e.x()-w,e.y()-w*.62,2*w,1.3*w,w*.4,'241C54',4,0);c.drawLine(e.x()-w*.5,e.y()+w*.1,e.x()-w*.1,e.y()-w*.3,Pt('FFFFFF',.9,6))
    motes(c,x)
shot('b4',1.66,P_('sP'),lambda t:Cam(lerp((.45,.9,.55),(.45,-.35,.80),ease(t/1.5)),(.5,2.3,1.08),25,16*math.sin(t*2.6)),b4,**FZ);VO+=[('i3','b4',.08)]
# then you look up
def c1(c,t,x):
    x.put(ink,(.55,2.0,LVb),1.2,turn=.1,lid=St([(0,'happy'),(.30,1.)],t),eye=K([(0,1.),(.45,1.15)],t),brow=K([(0,.6),(.45,1.3)],t),mouth=St([(0,'smile'),(.5,'dot')],t),look=(0,K([(0,0),(.35,.95)],t)),pitch=K([(0,0),(.4,.14)],t),lh=(-.17,.42),rh=(.17,.42));fz(c,lambda:x.prop(PI,lambda c:piano(c,14)));motes(c,x)
shot('c1',1.52,'s2/sA+s2/sU',lambda t:(lambda u:Cam(lerp((.55,.35,1.15),(.85,.75,1.0),u),lerp((.55,2.2,1.05),(1.05,3.0,5.9),u),lerp(27,34,u),lerp(0,11,u)))(ease((t-.62)/.5)),c1,**FZ,bg='6FA2CC');VO+=[('n6','c1',.0)]
def c2(c,t,x):   # a piano
    fz(c,lambda:x.prop(PI,lambda c:piano(c,14)));X,Y,k,_=x.at((1.1,3.0,7.1));X2,Y2,k2,_=x.at((1.1,3.0,9.35));fz(c,lambda:([c.drawLine(X+q*.5*k,Y+.3*k,X,Y-.25*k,Pt(LN,1,.05*k)) for q in(-1,1)],c.drawLine(X,Y-.25*k,X+.1*k,Y-.7*k,Pt(LN,1,.05*k)),c.drawLine(X2,Y2,X2+.12*k2,Y2+.9*k2,Pt(LN,1,.04*k2))));motes(c,x)
shot('c2',1.10,'s2/sA+s2/sU',lambda t:Cam(lerp((1.5,1.3,2.9),(.55,1.2,4.2),ease(t/1.0)),lerp((1.1,3.0,6.2),(1.1,3.0,6.4),t),lerp(24,29,ease(t)),lerp(14,-10,ease(t/1.0))),c2,**FZ,bg='6FA2CC');VO+=[('n7','c2',.03)]
def c3(c,t,x):
    fz(c,lambda:(nan_(x,NP,t),bag(c,nan,(-.19,.36),nan.k*.9),x.prop(PI,lambda c:piano(c,14))));X,Y,k,_=x.at(NP);u=ease((t-.8)/.3)
    c.save();c.translate(X,Y);c.scale(1,.32);c.drawCircle(0,0,.95*k*(1+.05*math.sin(t*10)),Pt('140A40',.42*u,0,.04*k));c.drawCircle(0,0,.95*k*(1+.05*math.sin(t*10)),Pt('FF3A3A',u,.07*k));c.restore()
    for j in range(3):y0=4.9-.9*j-((t*2)%1)*.0;A_=x.at((1.1,2.9,y0));z=A_[2];p=skia.Path();p.moveTo(A_[0]-.20*z,A_[1]-.1*z);p.lineTo(A_[0],A_[1]+.12*z);p.lineTo(A_[0]+.20*z,A_[1]-.1*z);c.drawPath(p,Pt(LN,1,.16*z));c.drawPath(p,Pt('FF4A3A',.95 if int(t*7)%3==j else .55,.09*z))
    motes(c,x)
shot('c3',1.72,P_('sA'),lambda t:(lambda u:Cam(lerp((1.5,-1.0,4.6),(1.45,-.55,1.35),u),lerp((1.1,3.0,6.0),(1.1,3.0,1.25),u),25,lerp(-9,5,u)))(ease((t-.12)/.75)),c3,**FZ);VO+=[('n8','c3',.02)]
def c4(c,t,x):   # a bus, and what is in front of it
    fz(c,lambda:nan_(x,NP,t));busd(c,x);fz(c,lambda:[x.prop(p,lambda c:duck(c,0,1)) for p in DK[::-1]]);motes(c,x)
    if t>1.75:
        for i,p in enumerate(DK):
            if t>1.75+.09*i:X,Y,k,_=x.at((p[0],p[1],.44));words(c,str(i+1),X,Y,46+.10*k,'FFE65A',K([(0,0),(.0,1)],t-1.75-.09*i,.12))
shot('c4',3.05,WA,lambda t:(lambda u:Cam(lerp((-5.6,-5.2,1.9),(.9,-4.5,.62),u),lerp((-4.0,-1.4,1.9),(.55,-1.3,.42),u),lerp(22,26,u),lerp(-7,3,u)))(ease((t-.25)/1.5)),c4,**FZ,bg='6FA2CC');VO+=[('n9','c4',.03),('n10','c4',1.0)]
def nose(c,t,g,P=None):   # it has started
    P=P or ink;X=P.P(P.h(P.t*.47,-.24));w=.030*P.k*(1+.25*g*abs(math.sin(t*19)));dx=.010*P.k*math.sin(t*31)*g;c.drawCircle(X.x()+dx,X.y(),w*1.35,Pt('FF8A9A',.65*g));p=skia.Path();p.moveTo(X.x()+dx-w*.5,X.y()+w*.25);p.quadTo(X.x()+dx,X.y()-w*.5,X.x()+dx+w*.5,X.y()+w*.25);c.drawPath(p,Pt(LN,.9,max(3,.007*P.k)));[c.drawCircle(X.x()+dx+w*2.6*math.cos(a+t*4),X.y()+w*2.2*math.sin(a+t*4),w*.16,Pt('FFE65A',g)) for a in np.arange(5)*1.2566]
def c5(c,t,x):
    g=ease((t-.5)/.5);x.put(ink,(.7,2.1,LVb),1.2,turn=.05,shadow=0,lid=K([(0,1.),(.9,.55)],t),brow=K([(0,.9),(.9,1.4)],t),mouth=St([(0,'dot'),(1.,'wob')],t),look=(0,-.5*g),lh=(-.17,.42),rh=(.17,.42),tilt=2*math.sin(t*20)*g);nose(c,t,g);motes(c,x,.6)
shot('c5',1.90,P_('sP'),lambda t:Cam(lerp((.95,.1,1.15),(.72,1.28,1.02),ease(t/1.6)),(.7,2.1,lerp(1.0,.98,t).item()),lerp(25,30,ease(t/1.5)),lerp(-5,7,ease(t/1.6))),c5,soft=1.5,**FZ);VO+=[('n11','c5',.02)]
def c6(c,t,x):x.put(ink,(.7,2.1,LVb),1.2,turn=.25*math.sin(t*9),lid=1.,eye=1.22,brow=1.5,mouth=say_('i4',.05,t,-.4,'wob'),look=(.5*math.sin(t*9),0),lh=(-.33,.70+.04*math.sin(t*26)),rh=(.33,.70-.04*math.sin(t*26)),lk='open',rk='open',tilt=5*math.sin(t*18),sweat=((-.8,.3),(.8,.45)));nose(c,t,.7);motes(c,x);lines(c,t,540,860,50,640,'FFFFFF',.6)
shot('c6',1.96,P_('sA'),lambda t:Cam(lerp((.7,1.1,1.05),(.8,-1.6,1.0),outq(t/.5)),(.7,2.1,.98),25,K([(0,-10),(.06,5)],t,.3)),c6,shake=.008,**FZ);VO+=[('i4','c6',.05)]
# Nan first
def run_(x,d,y,t,sd=1,x0=0.,sp=4.2,**k):
    g=gait(d*sp/1.2 if 0 else t*sp/1.2,sd,1,age='kid');g.update(lid=.95,brow=.9,mouth=(.8,1.2,-.2),shadow=1);g.update(k);return x.put(ink,(x0+sd*sp*t,y,LVb),1.2,**g)
def d1(c,t,x):
    fz(c,lambda:(crowd(c,x,'bc',0),nan_(x,(2.6,3.0,LVb),t),bag(c,nan,(-.19,.36),nan.k*.9)));run_(x,0,2.7,t,1,-2.4,5.2);motes(c,x);streaks(c,t,0,30,'FFFFFF',.5,5,7)
shot('d1',.88,WA,lambda t:Cam((-2.0+4.6*t,.25,1.0),(-1.75+4.95*t,2.75,1.0),25,-7+12*t),d1,depth=1,**FZ,bg='6FA2CC');VO+=[('n12','d1',.0)]
def d2(c,t,x):   # she weighs more than she looks
    go=ease((t-1.05)/.45);nx=1.1+.10*math.sin(t*6)*(t<1.05)+2.6*go*go;tl=K([(0,0),(.25,7),(.6,4),(.85,10),(1.05,3)],t,.14)
    fz(c,lambda:(x.prop((nx,3.0,LVb),lambda c:skate(c)) if t>.55 else None,nan_(x,(nx,3.0,LVb+(.11 if t>.55 else 0)),t,tl),bag(c,nan,(-.19,.36),nan.k*.9)));px=1.1-.60 if t<1.12 else 1.1-.55+.5*go
    sl=(t*7)%1.;x.put(ink,(px,2.95,LVb),1.2,side=1,walk=1,turn=.6,lean=K([(0,24),(1.05,36),(1.25,16)],t),bob=-.07,lft=(-.08-.16*sl,.05*math.sin(sl*math.pi)),rft=(-.26+.16*((sl+.5)%1.),.0),lfr=-20,rfr=-40,lh=(.235,.60),rh=(.225,.48),lk='flat',rk='flat',le=-1,re=-1,rback=0,lid=.02 if t<1.05 else 1.,brow=-.2,mouth='wob' if t<1.05 else (.8,1.2,.6),sweat=((-.6,.5),(.2,.75)));X,Y,k,_=x.at((px-.3,2.9,LVb));[c.drawCircle(X-.1*k*i-.2*k*((t*3+.3*i)%1),Y-.05*k,.07*k*(1-((t*3+.3*i)%1)),Pt('FFFFFF',.85)) for i in range(4) if t<1.1];streaks(c,t,0,20,'FFFFFF',.5*go,5,7);motes(c,x)
shot('d2',1.72,WA,lambda t:Cam(lerp((.0,-.6,.75),(1.5,-.9,1.15),ease(t/1.5)),lerp((.75,3.0,.90),(1.7,3.0,.95),ease((t-.9)/.6)),26,lerp(-8,5,ease(t/1.5))),d2,**FZ,bg='6FA2CC');VO+=[('n13','d2',.0)]
# mattress
def d3(c,t,x):
    p0=8.2-6.0*t
    if t<.95:g=gait(t*5.2/1.2,-1,1,age='kid');g.update(lh=(-.16,.92),rh=(.12,.92),lk='flat',rk='flat',lid=.9,brow=.5,mouth=(.9,1.2,0),shadow=1,le=-1,re=1,ltop=1,rtop=1);x.put(ink,(p0,2.6,LVb),1.2,**g);b=.05*math.sin(t*26);x.prop((p0,2.58,LVb+1.27+b),lambda c:(c.rotate(5*math.sin(t*18)),mattr(c,0,1.0)))
    else:
        u=cl((t-.95)/.28);m=arc2((2.5,2.6,1.3),(1.1,2.9,LVb),.4)(u);x.prop(m,lambda c:mattr(c,.35*math.exp(-max(0,t-1.23)*9)*(t>1.23),1.0));x.put(ink,(2.75,2.6,LVb),1.2,turn=-.5,lean=-12,lh=(-.32,.72),rh=(-.24,.80),lk='open',rk='open',lid=1.,mouth=(.8,1.1,.5))
        X,Y,k,_=x.at((1.1,2.8,LVb));[c.drawCircle(X+q*k*(.9+.8*cl((t-1.23)/.3)),Y,.16*k*(1-cl((t-1.23)/.3)),Pt('FFFFFF',.9)) for q in(-1,1)] if t>1.23 else None
    motes(c,x);streaks(c,t,180,26,'FFFFFF',.5,5,7) if t<.95 else None
arc2=lambda a,b,h:(lambda u:np.array([a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u+4*h*u*(1-u)]))
shot('d3',1.50,WA,lambda t:Cam(lerp((7.3,-.45,1.15),(2.0,-1.1,1.1),ease(t/1.05)),lerp((7.7,2.6,1.05),(1.75,2.8,.85),ease(t/1.05)),25,lerp(9,-5,ease(t/1.1))),d3,depth=1,**FZ,bg='6FA2CC');VO+=[('n14','d3',.0)]
# ducklings, one to six
WD=[29.32,30.16,30.96,31.68,32.32,32.96,34.05]
def stack(c,P,n,t):   # however many he has so far
    S_=[(P.h(.0,.96),0),(P.h(-.55,.74),-18),(P.h(.55,.74),18)];k=P.k/1.2
    for i in range(n):
        if i<3:q=P.P(S_[i][0]);r_=S_[i][1];X,Y=q.x(),q.y()
        else:q=P.P(((-.33,.0,.33)[i-3]*1.0,(.70,.33,.70)[i-3]));r_=0;X,Y=q.x(),q.y()-(.02*P.k)
        c.save();c.translate(X,Y+4*math.sin(t*12+i));c.rotate(r_);c.scale(k,k);fz(c,lambda:duck(c,0,0,1,1 if i%2 else -1,1.15),.5);c.restore()
def e0(c,t,x):
    fz(c,lambda:([x.prop(p,lambda c:duck(c,0,1)) for p in DK[::-1]]));busd(c,x);d=t/.5;x.put(ink,lerp((2.6,-3.2,0),(1.75,-2.35,0),ease(t/.35)),1.2,turn=-.5,bob=-.05*ease(t/.3),lid=1.,brow=.8,mouth=(.7,1.1,.2),look=(-.5,-.5),lh=(-.28,.44),rh=(.28,.50),lk='open',rk='open',lean=-8);motes(c,x)
shot('e0',.90,WA,lambda t:Cam(lerp((3.4,-5.4,.9),(2.2,-5.0,.55),ease(t/.8)),lerp((1.2,-1.0,.7),(1.4,-1.0,.55),ease(t/.8)),26,lerp(8,-4,ease(t))),e0,**FZ,bg='6FA2CC');VO+=[('n15','e0',.0)]
ANG=[((.9,-4.0,.5),8,.0),((2.9,-3.1,1.9),-12,.3),((.2,-3.4,.28),14,-.2),((2.4,-3.9,.9),-9,.2),((1.3,-3.3,2.4),6,0),((1.2,-4.3,.62),0,0)]
def mk(i):
    def f(c,t,x):
        fz(c,lambda:[x.prop(p,lambda c:duck(c,0,1)) for p in DK[i+1:6][::-1]]);p=DK[i];up=K([(0,0),(.08,1)],t,.16);me=(p[0]+.42,p[1]-.05,0);pos=[dict(lh=(-.30,.30),rh=(.2,.5)),dict(lh=(-.26,.94),rh=(.26,.5)),dict(lh=(-.26,.5),rh=(.26,.94)),dict(lh=(-.33,.66),rh=(.24,.6)),dict(lh=(-.33,.66),rh=(.13,.36)),dict(lh=(-.33,.66),rh=(.33,.66))][i]
        x.put(ink,me,1.2,turn=(-.4,.3,-.3,.4,0,0)[i],lid=(1.,.9,1.,.9,.6,1.)[i],brow=.9,mouth=((.6,1.,.6),'smile',(.8,1.2,.4),'smirk','wob','wob')[i],lk='flat',rk='flat',la=90 if i>2 else None,ra=90 if i==5 else None,ltop=i in(1,),rtop=i in(2,),bob=-.03+.03*up,tilt=(0,4,-4,3,-3,0)[i],look=(0,.5) if i in(1,2) else (0,0));stack(c,ink,i+(1 if t>.12 else 0),t);X,Y,k,_=x.at((p[0]+.42,p[1],1.35));words(c,str(i+1),540+(-300 if i%2 else 300),560,300,('FFE65A','6FE3FF','FF9AD8','8CF07A','FFB04A','FFE65A')[i],K([(0,0),(.05,1)],t,.13));motes(c,x,.7)
    return f
for i in range(6):
    e_,ro,dx=ANG[i];shot(f'e{i+1}',WD[i+1]-WD[i] if i<5 else 1.06,P_('sD') if i in(1,4) else WA,(lambda e_,ro,i:lambda t:Cam(lerp(np.array(e_)+np.array((.25*(-1)**i,-.25,.05)),e_,outq(t/.3)),(DK[i][0]+.36,DK[i][1],.72 if i not in(1,4) else .75),27,ro+6*(t-.3)))(e_,ro,i),mk(i),**FZ,bg='6FA2CC')
def f1(c,t,x):x.put(ink,(1.6,-.2,0),1.2,turn=K([(0,0),(.2,.6),(.55,-.6)],t),lid=1.,eye=1.1,brow=1.2,mouth='dot',look=(K([(0,0),(.2,.7),(.55,-.7)],t),-.2),lh=(-.33,.66),rh=(.33,.66),lk='flat',rk='flat',la=90,ra=90);stack(c,ink,6,t);motes(c,x)
shot('f1',1.10,P_('sA'),lambda t:Cam((1.6+1.3*math.sin(-.5+1.1*t),-.2-2.1*math.cos(-.5+1.1*t),1.1),(1.6,-.2,.95),26,-4+6*t),f1,**FZ);VO+=[('n16','f1',.08)]
D7=(-1.18,-1.50,0.)
def f2(c,t,x):   # oh, there he is
    fz(c,lambda:x.prop((-1.9,-1.35,0),lambda c:bus_front(c,0)));fz(c,lambda:x.prop(D7,lambda c:duck(c,0,1,1,1,1.3)),.3);X,Y,k,_=x.at((D7[0],D7[1],.16));u=cl((t-.75)/.25);ring(c,X,Y,k*(1.2-.85*ease(u)),.03*k,'FF4A3A',u) if u>0 else None;words(c,'quack.',X+.55*k if k<900 else 760,Y-.35*k if k<900 else 700,70,'FFFFFF',K([(0,0),(.95,1)],t,.14)) if t>.95 else None;motes(c,x)
shot('f2',1.45,P_('sC'),lambda t:(lambda u:Cam(lerp((6.4,-2.6,1.7),(.35,-1.62,.16),u),lerp((1.,-1.5,1.3),(-1.7,-1.45,.42),u),lerp(25,28,u),lerp(18,-4,u)))(ease(t/.85)),f2,**FZ)
def f3(c,t,x):   # not now
    g=1.;x.put(ink,(1.6,-.2,0),1.2,turn=0,shadow=0,lid=K([(0,.7),(.9,.15)],t),brow=1.4,mouth=say_('i5',.04,t,-.2,'wob'),pitch=.10*ease(t/1.3),tilt=3*math.sin(t*24),rh=(.045,.70) if t>.55 else (.2,.5),rk='fist',re=1,rtop=1,lh=(-.2,.42),lean=-5*ease(t),sweat=((-.8,.3),(.85,.45)));nose(c,t,1.) if t<.55 else None;motes(c,x,.6)
shot('f3',1.50,P_('sA'),lambda t:Cam(lerp((1.75,-1.9,1.0),(1.6,-1.12,1.02),ease(t/1.3)),(1.6,-.2,.98),28,lerp(5,-9,ease(t/1.4))),f3,soft=1.5,shake=lambda t:.004+.006*ease(t/1.4),**FZ);VO+=[('i5','f3',.04)]
def f4(c,t,x):   # the dive
    u=cl(t/1.25);v=.35*u+.65*ease(u);p=arc2((2.9,-1.9,.10),(-.72,-1.62,.02),.55)(v);fz(c,lambda:x.prop((-1.9,-1.35,0),lambda c:bus_side(c,.3)));
    if u<.93:fz(c,lambda:x.prop(D7,lambda c:duck(c,0,1,1,1,1.3)),.3)
    X,Y,k,_=x.at((p[0]+.55,p[1],p[2]+.24));c.save();c.translate(X,Y);c.rotate(x.cam.roll-78-8*math.sin(u*3));ink.draw(c,0,0,1.2*k,side=-1,walk=1,turn=-.45,shadow=0,lid=1.,eye=1.1,brow=1.,mouth=say_('i6',.62,t,.2,(1.,1.2,.2)),lft=(.05,.06),rft=(.16,-.02),lfr=-60,rfr=-70,lh=(-.10,1.02),rh=(.04,1.06),lk='open',rk='open',ltop=1,rtop=1,le=-1,re=-1,tilt=34,sway=1.2);c.restore()
    if u>=.93:x.prop((D7[0]+.05,D7[1]-.05,.10),lambda c:duck(c,0,1,1,1,1.3))
    motes(c,x);streaks(c,t,180,24,'FFFFFF',.45,2.5,8)
shot('f4',1.40,WA,lambda t:Cam(lerp((2.6,-4.9,.55),(-.35,-4.3,.50),ease(t/1.3)),lerp((1.9,-1.6,.85),(-.65,-1.5,.55),ease(t/1.25)),26,lerp(-12,9,ease(t/1.3))),f4,slow=.5,**FZ,bg='6FA2CC');VO+=[('i6','f4',.62)]
TS=.52
def f5(c,t,x):   # AAAH-CHOO
    b=t-TS;fz(c,lambda:x.prop((-1.9,-1.35,0),lambda c:bus_side(c,.3)),1-cl(b/.1)) if b<.12 else None;x.put(ink,(-.05,-1.6,0),1.2,turn=-.1,shadow=0,bob=-.15,lid=.3 if b<0 else .02,brow=1.5 if b<0 else -.2,pitch=.15 if b<0 else -.12,mouth=(.8,1.,-.2) if b<0 else (1.,1.5,-.4),lh=(-.13,.42),rh=(.13,.42),lk='flat',rk='flat',lean=-8 if b<0 else 14,tilt=3*math.sin(t*30));q=ink.P((.0,.43));c.save();c.translate(q.x(),q.y());c.scale(ink.k/1.2,ink.k/1.2);duck(c,t,0,1,1,1.3);c.restore()
    m=ink.P(ink.h(0,-.45));X,Y=m.x(),m.y()
    if b>0:r=np.random.default_rng(3);[c.drawCircle(X+math.cos(z:=r.uniform(0,6.28))*(v:=r.uniform(300,1500)*outq(b/.5)),Y+math.sin(z)*v,r.uniform(5,22)*(1-cl(b/.5)),Pt('E8F8FF',.9)) for _ in range(70)];lines(c,t,X,Y,70,300,'FFFFFF',.9,18);words(c,'CHOO!',540,480,340,'FFE65A',K([(0,0),(.0,1)],b,.14));[ring(c,X,Y,2400*outq((b-.07*j)/.45),64-16*j,'FFE65A',1-cl((b-.07*j)/.45)) for j in range(3) if b>.07*j]
    motes(c,x) if b<0 else None
shot('f5',1.12,P_('sA'),lambda t:Cam(lerp((-.05,-3.0,.75),(-.05,-2.45,.85),ease(t/.5)) if t<TS else lerp((-.05,-2.6,.85),(0,-4.2,1.0),outq((t-TS)/.4)),(-.05,-1.6,.80),26,-6 if t<TS else 6*math.exp(-(t-TS)*5)),f5,shake=lambda t:.05*math.exp(-max(0,t-TS)*5)*(t>TS)+.006*(t<TS),sat=lambda t:lerp(.40,1.08,ease((t-TS)/.18)).item(),tint=lambda t:tuple(lerp((.80,.95,1.18),(1,1,1),ease((t-TS)/.18))),post=lambda r,c,t:impact(r,1) if TS<=t<TS+.034 else impact(r,0) if TS+.034<=t<TS+.10 else None);VO+=[('i7','f5',.0)]
# and everything happens at once
def h1(c,t,x):   # the bus goes by
    X0=-4.5+13*t;run=t>.0;x.put(ink,lerp((.4,-2.6,0),(1.2,-4.3,LVb),ease(t/.45)),1.2,turn2=-40*(1-ease(t/.45)),turn=-.3,lid=.02,brow=1.3,mouth='wob',shadow=0,lh=(-.13,.42),rh=(.13,.42),lk='flat',rk='flat',bob=-.12);q=ink.P((0,.43));c.save();c.translate(q.x(),q.y());c.scale(ink.k/1.2,ink.k/1.2);duck(c,t,1,1,1,1.3);c.restore()
def h1b(c,t,x):
    X0=-3.+14.5*t;x.prop((X0,-1.0,0),lambda c:(c.rotate(-2*math.sin(t*20)),bus_side(c,t*30,face=dict(mouth=(.9,1.2,.8),lid='happy'))));h1(c,t,x);streaks(c,t,0,44,'FFFFFF',.6,6,9);r=np.random.default_rng(8);[(c.save(),c.translate(*(x.at((r.uniform(-2,3)+6*t,-1.9+r.uniform(-.5,.5),r.uniform(.2,2.4)))[:2])),c.rotate(900*t+i*50),c.drawOval(skia.Rect.MakeXYWH(-16,-8,32,16),Pt(('6DB36A','F2B632','F0668E')[i%3])),c.restore()) for i in range(14)]
shot('h1',.92,WA,lambda t:Cam(lerp((.6,-6.9,.9),(1.9,-7.1,1.25),ease(t/.8)),(.9+.8*t,-1.2,1.55),25,lerp(8,-9,ease(t/.8))),h1b,shake=lambda t:.03*(1-t),bg='7CC4EC')
def h2(c,t,x):   # the piano meets the mattress
    hit=.34;d=t-hit;sq=.62*math.exp(-max(0,d)*5)*abs(math.cos(max(0,d)*13))*(d>0) if d<.16 else max(0,.62*(1-(d-.10)/.2));z=LVb+.30*(1-sq)+.66;y=lerp(4.6,z,inq(t/hit)).item() if d<0 else z if d<.18 else z+9.5*(d-.18)
    x.prop((1.1,3.0,LVb),lambda c:mattr(c,max(0,min(.66,sq)),1.05));x.prop((1.1,2.95,y),lambda c:piano(c,14*(1-cl(t/hit)) if d<.18 else 160*(d-.18),d>0,t))
    X,Y,k,_=x.at((1.1,2.9,LVb+.2))
    if d>0:lines(c,t,X,Y-200,44,420,'FFFFFF',.7) if d<.2 else None;[c.drawCircle(X+math.cos(a)*k*1.6*outq(d/.4),Y-math.sin(a)*k*.9*outq(d/.4),.15*k*(1-cl(d/.4)),Pt('FFFFFF',.95)) for a in np.linspace(0,math.pi,11)];words(c,'BOING!',540,560,250,'FFE65A',K([(0,0),(hit,1)],t,.15));r=np.random.default_rng(5);[c.drawCircle(X+r.uniform(-1,1)*k*1.8*d*2,Y-k*(2.6*d*r.uniform(.5,1.2)-3*d*d),.03*k,Pt('FFFFFF')) for _ in range(24)]
shot('h2',.90,P_('sA'),lambda t:Cam(lerp((.3,-1.2,.50),(.75,-1.0,.75),ease(t/.5)),(1.1,3.0,lerp(1.15,1.9,ease((t-.5)/.4)).item()),25,lerp(-9,8,ease(t/.8))),h2,shake=lambda t:.06*math.exp(-max(0,t-.34)*7)*(t>.34))
def h3(c,t,x):   # up, over, and after the bus
    u=cl(t/.95);p=arc2((1.1,2.9,3.0),(4.9,-1.0,4.05),3.0)(u);X0=3.4+5.2*t;x.prop((X0+2.8,-1.0,0),lambda c:bus_side(c,t*26,face=dict(mouth='smile')));x.prop(p,lambda c:piano(c,400*u,1,t));streaks(c,t,-60+100*u,22,'FFFFFF',.5,4,7)
    for i in range(6):
        X,Y,k,_=x.at(arc2((1.1,2.9,3.0),(4.9,-1.0,4.05),3.0)(max(0,u-.08*i-.05)));c.save();c.translate(X+30*math.sin(i*2+t*9),Y-20);c.rotate(20*math.sin(t*8+i));f=skia.Font(LIL,90);n_=('♪');c.drawCircle(0,0,16,Pt(LN));c.drawLine(13,0,13,-58,Pt(LN,1,8));c.drawLine(13,-58,40,-44,Pt(LN,1,10));c.restore()
shot('h3',1.0,WA,lambda t:(lambda u:Cam(lerp((1.2,-7.0,1.6),(3.6,-7.3,2.2),u),lerp((1.3,2.5,3.6),(5.4,-.9,3.2),u),lerp(23,23,u),lerp(-10,8,u)))(ease(t/.95)),h3,bg='7CC4EC')
def h4(c,t,x):   # chord
    X0=5.2+1.2*t;b=.10*math.exp(-t*6)*math.cos(t*26);x.prop((X0,-1.0,-b*.3),lambda c:bus_side(c,t*6,face=dict(look=(0,.9),brow=1.3,mouth='dot')));x.prop((X0-3.6,-1.05,4.05+.68-b),lambda c:piano(c,0,t<.8,t));X,Y,k,_=x.at((X0-3.2,-1.05,5.45-b));pigeon(c,X,Y,.42*k,t) if t>.28 else None;[(lambda a:(c.save(),c.translate(X+(a*.9-.4)*k,Y-(.3+.9*((t*1.1+a)%1))*k),c.drawCircle(0,0,.06*k,Pt(LN)),c.drawLine(.05*k,0,.05*k,-.24*k,Pt(LN,1,.03*k)),c.drawLine(.05*k,-.24*k,.17*k,-.18*k,Pt(LN,1,.04*k)),c.restore()))(i/5) for i in range(5)]
shot('h4',1.10,WA,lambda t:Cam(lerp((3.0,-7.2,3.0),(3.4,-6.4,3.9),ease(t/.9)),lerp((2.4,-1,3.6),(2.9,-1,4.6),ease(t/.9)),25,lerp(7,-3,ease(t))),h4,shake=lambda t:.05*math.exp(-t*8),bg='7CC4EC')
def h5(c,t,x):   # the rest of the street
    x.put(cop,(1.9,2.95,LVb),1.78,turn=-.2,lid=.7,mouth='flat',brow=K([(0,0),(.45,1.)],t),look=(0,-.8),lh=(-.15,.44),rh=K([(0,(.15,.44)),(.35,(.10,.72))],t,.14),rk='point',rtop=1);P=[cop.P(cop.h(cop.t*.45+q*.42,-.27-.16*abs(q)**1.5+.10*(abs(q)>.8))) for q in np.linspace(-1,1,25)];[c.drawLine(P[i].x(),P[i].y(),P[i+1].x(),P[i+1].y(),Pt(LN,1,.040*cop.k*(1.1-abs(i-12)/14))) for i in range(24)];cop.hand((.10,.72),(-.3,1),'point',-1) if t>.45 else None
    x.put(ice,(.15,2.9,LVb),1.76,turn=.1,lid=1.,mouth=St([(0,(.8,1.1,.6)),(.25,'sad')],t),look=(.3,-.5),brow=K([(0,.3),(.3,1.1)],t),lh=(-.16,.40),rh=(.16,.58),rk='fist');q=ice.P((.16,.58));cone(c,q.x()+6,q.y()-.07*ice.k,.10*ice.k,1);ice.hand((.16,.58),(0,1),'fist',-1);d=cl(t/.3);x.put(sky,(-1.15,2.0,LVb+.5*(1-inq(d))),1.28,turn=.2,sit=0. if d>=1 else None,shadow=0,lid=1. if d<1 else .5,mouth='dot' if d<1 else 'flat',lh=(-.26,.5),rh=(.26,.5),lk='open',rk='open') if d<1 else x.put(sky,(-1.15,2.0,-.18),1.28,turn=.2,sit=0.,shadow=0,lid=.55,mouth='flat',brow=-.2,lh=(-.2,.36),rh=(.2,.36))
shot('h5',1.12,P_('sA'),lambda t:Cam(lerp((-.6,-1.9,1.3),(1.1,-1.55,1.4),ease(t/1.0)),lerp((-.3,2.9,1.1),(1.1,2.9,1.25),ease(t/1.0)),25,lerp(-6,4,ease(t))),h5)
NF=(4.75,2.9,LVb)
def i1(c,t,x):x.prop((NF[0]+.12*math.sin(t*1.5),NF[1],LVb),lambda c:skate(c));nan_(x,(NF[0]+.12*math.sin(t*1.5),NF[1],LVb+.11),t,2*math.sin(t*2),mouth=say_('g1',.06,t,1.,'smile'),lid=St([(0,1.),(.5,'happy')],t),brow=.8,tilt=5*math.sin(t*3),rh=K([(0,(.17,.42)),(.5,(.25,.66))],t),rk='open');bag(c,nan,(-.19,.36),nan.k*.9)
shot('i1',1.98,WA,lambda t:Cam(lerp((3.9,.3,1.3),(4.6,.55,1.38),ease(t/1.6)),(4.75,2.9,1.22),27,lerp(-4,3,t/1.9)),i1,bg='7CC4EC');VO+=[('g1','i1',.06)]
def i2(c,t,x):d=.25*t+2.6*max(0,t-.85)**2;x.prop((NF[0]+d,NF[1],LVb),lambda c:skate(c));nan_(x,(NF[0]+d,NF[1],LVb+.11),t,-3-5*cl(t-.9),mouth=say_('g2',.04,t,0,'flat'),lid=1.,brow=1.,look=(-.5,0),turn=-.4,lh=(-.20,.40),rh=(.17,.42),sway=-.5*cl(t-.8));bag(c,nan,(-.20,.40),nan.k*.9);crowd(c,x,'b',0)
shot('i2',1.85,WA,lambda t:Cam((4.0+.2*t,-1.9,1.4),(5.3+.5*t,2.9,1.15),25,2),i2,depth=1,bg='7CC4EC');VO+=[('g2','i2',.04)]
def j1(c,t,x):   # saved the street
    crowd(c,x,'cb',0);x.put(lady,(-2.6+.9*t,3.5,LVb),1.66,**{**gait(t*.9/1.66,1,age='woman'),'lid':.6,'mouth':'smile'});x.put(ink,ME,1.2,turn=.1,lid=K([(0,.9),(1.9,.6)],t),ang=6,brow=.2,mouth='smirk',lh=(-.155,.40),rh=(.155,.40),lk='fist',rk='fist',le=-1,re=1,sway=.5+.3*math.sin(t*5),tilt=-4)
    for i in range(7):a=i/7*6.28+t*1.1;p=(ME[0]+.85*math.cos(a),ME[1]-.15+.55*math.sin(a),LVb);(x.prop(p,lambda c:duck(c,t,1,1,1 if math.sin(a)<0 else -1)))
shot('j1',1.98,P_('sA'),lambda t:Cam(lerp((-1.5,-.4,.45),(.9,-.6,.75),ease(t/1.9)),(ME[0]+.02,ME[1],.95),25,lerp(-7,5,ease(t/1.9))),j1,depth=1);VO+=[('n17','j1',.02)]
def j2(c,t,x):x.put(ink,ME,1.2,turn=-.15,lid=.62,brow=.3,mouth='smirk' if t<1.15 else 'smile',look=(K([(0,0),(.5,-.5),(1.1,.4)],t),0),lh=(-.155,.40),rh=(.155,.40),lk='fist',rk='fist',le=-1,re=1,sway=.4*math.sin(t*3),tilt=3*math.sin(t*2));q=ink.P(ink.h(.05,.98));c.save();c.translate(q.x(),q.y());c.scale(ink.k/1.2,ink.k/1.2);duck(c,t,1,1,-1,1.25);c.restore()
shot('j2',1.80,P_('sP'),lambda t:Cam(lerp((.5,.0,.95),(.05,.60,1.04),ease(t/1.7)),(0,2.2,1.04),27,lerp(4,-3,t/1.8)),j2);VO+=[('n18','j2',.0)]
def j3(c,t,x):   # one thing
    u=ease((t-.95)/.35);z=lerp(2.9,1.55,inq((t-1.25)/.72)).item();fly_pigeon(c,x,(PO[0]+.3+.9*t,PO[1]+.2,3.35),.50,t,math.sin(t*16),1);x.prop((0,2.15,z),lambda c:poo(c,1.15,.5*cl((t-1.2)/.5)));x.put(ink,ME,1.2,turn=0,lid=1.,eye=K([(0,1.),(1.05,1.18)],t),brow=K([(0,.4),(.95,1.4)],t),mouth=St([(0,'smile'),(1.0,'dot')],t),look=(0,K([(0,0),(.95,.95)],t)),pitch=K([(0,0),(.95,.15)],t),lh=(-.17,.42),rh=(.17,.42))
shot('j3',1.98,'s2/sA+s2/sU',lambda t:(lambda u:Cam(lerp((.35,.55,1.0),(-.15,.95,1.15),u),lerp((0,2.2,1.0),(0,2.2,1.75),u),27,lerp(0,-7,u)))(ease((t-.85)/.45)),j3,bg='7CC4EC',slow=.5);VO+=[('n19','j3',.0)]
def j4(c,t,x):   # splat
    hit=.07;d=t-hit;x.put(ink,ME,1.2,turn=0,shadow=0,lid=.02 if d<.5 else .5,brow=1. if d<.5 else -.2,mouth='wob' if d<.5 else 'flat',pitch=.12 if d<0 else K([(0,.12),(.0,-.06),(.25,0)],max(0,d),.1),lh=(-.17,.42),rh=(.17,.42),tilt=0)
    if d>0:splat(c,t)
def splat(c,t,k=1.):
    q=ink.P(ink.h(ink.t*.45,-.14));X,Y=q.x(),q.y();s=.085*ink.k*k;p=skia.Path();n=18;r=np.random.default_rng(2)
    for i in range(n):a=i*2*math.pi/n;R=s*(1.25 if i%2 else .72)*r.uniform(.8,1.2);P=(X+R*math.cos(a)*1.15,Y+R*math.sin(a)*.85);(p.moveTo if i==0 else p.lineTo)(*P)
    p.close();pp=Pt('FFFFFF');pp.setPathEffect(skia.CornerPathEffect.Make(s*.6));pl=Pt(LN,1,max(4,.010*ink.k));pl.setPathEffect(skia.CornerPathEffect.Make(s*.6));c.drawPath(p,pp);c.drawPath(p,pl);c.drawCircle(X+s*.2,Y+s*.1,s*.25,Pt('B8C4A8'));dr=min(1,t/1.2)*s*1.4;c.drawLine(X-s*.5,Y+s*.5,X-s*.5,Y+s*.6+dr,Pt(LN,1,s*.52));c.drawLine(X-s*.5,Y+s*.4,X-s*.5,Y+s*.6+dr,Pt('FFFFFF',1,s*.36))
shot('j4',.95,P_('sP'),lambda t:Cam(lerp((0,.9,1.05),(0,1.15,1.05),outq(t/.2)),(0,2.2,1.03),27,0),j4,soft=1.5,shake=lambda t:.03*math.exp(-max(0,t-.07)*9)*(t>.07),post=lambda r,c,t:impact(r,1) if .066<=t<.1 else None)
def j5(c,t,x):   # oh no, again
    a=ease(t/1.35);x.put(ink,(.9,1.9,LVb),1.2,turn=.1,shadow=0,hd=(0,.006*a),pitch=.05*a,lid=K([(0,1.),(.3,.8)],t),brow=lerp(.6,1.2,a).item(),mouth=say_('i8',.0,t,-.2,'wob'),lh=(-.16,.42),rh=(.16,.42),tilt=2*math.sin(t*22));splat(c,t+1.);[c.drawCircle(540+300*math.cos(i*2.4+t*3),800+260*math.sin(i*1.7+t*2),5+2*(i%3),Pt('FFF6C8',.8*a)) for i in range(12)]
shot('j5',1.30,P_('sP'),lambda t:Cam(lerp((.9,.42,1.05),(.95,.20,1.03),ease(t/1.3)),(.9,1.9,1.02),27,lerp(5,0,ease(t))),j5,soft=2.4,shake=lambda t:.003*cl(t));VO+=[('i8','j5',.0)]
live.SH=SH;live.VO=VO
if __name__=='__main__':main9(VO,'sneeze1')
