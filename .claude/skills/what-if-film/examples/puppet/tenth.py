"""DAD NINJA, clip ten: the roof, and who he is hiding from.   tenth.py - [shot.frame,..] | smoke | run"""
nA=lambda a,b:('narA',a,b);d9=lambda a,b:('dad9',a,b);i9=lambda a,b:('ink9',a,b)
CUE_T=dict(night=nA(.15,1.98),tea=nA(2.60,3.39),remote=nA(3.84,4.76),work=nA(5.33,6.40),chim=nA(7.75,10.22),wave=nA(11.79,12.60),good=nA(13.60,14.83),sat=nA(16.24,17.11),sofa=nA(17.62,18.38),rem=nA(18.64,19.30),four=nA(19.82,21.24),wrap=nA(21.57,23.13),cross=nA(24.58,25.28),take=nA(26.39,27.77),press=nA(28.81,29.79),sock=nA(30.72,31.69),six=nA(32.94,34.19),waited=nA(34.87,36.92),cheer=nA(38.17,39.69),empty=nA(40.65,41.81),she=nA(43.03,44.63),shoes=nA(44.94,45.94),shop=nA(46.19,47.65),pop=nA(48.94,50.22),pick=i9(5.15,6.25),mum=i9(7.52,8.06),room=d9(7.61,10.44),asks=d9(10.78,12.34),years=d9(13.45,14.78),there=d9(15.18,16.65),home=d9(17.80,18.94),oneday=d9(19.27,20.56),whole=d9(20.81,22.65),lamp=d9(23.47,25.10),even=d9(26.30,26.82),hear=d9(27.87,28.79),hide=d9(29.74,31.26),lenhi=('len9',.06,2.42),nice=('mum9',1.37,2.19),turn=('mum9',2.59,3.17))
exec(open('snowkit.py').read())
_first={k:globals()[k] for k in('fam','b2','babyCU','lampman','lampW','cotW')}
PLT.update(R='rf/R',S='rf/S',V='rb/W0',F='rb/F',D='rb/S',O='r3/W',N='r3/N',L='r3/T',T0='r3/T0',BB='r3/B');ALT.clear();GAM.update(R=1.0,S=1.0,V=1.06,F=1.06,D=1.06,O=1.06,N=1.06,L=1.06,T0=1.06,BB=1.06)
CAMS_.update(R=((0,-6.6,3.9),(0,3.2,3.75),28),S=((1.0,-5.2,3.9),(2.0,3.2,3.9),34),V=((.06,-4.05,1.22),(.04,1.2,.96),32),F=((.35,-2.7,.26),(-1.25,1.4,.62),30),D=((-1.55,-1.9,1.02),(-1.75,1.5,.80),38));CAM.update(CAMS_)
ten=Pup(**dict(INKH,age='kid',topc='2F7FE0',cord='FFFFFF',legc='3E4A9A'));dr=Pup(**DAD);dr2=Pup(**DAD)
SL=3.2/5.4
def onroof(cm,x,y):return at(cm,x,y,(y+2.4)*SL+.10)
def cup(c,x,y,s,t,col='F6C445'):
    c.drawArc(skia.Rect.MakeXYWH(x+.28*s,y-.36*s,.42*s,.50*s),-90,180,False,Pt(LN,1,.17*s));c.drawArc(skia.Rect.MakeXYWH(x+.28*s,y-.36*s,.42*s,.50*s),-90,180,False,Pt(col,1,.08*s));rr(c,x-.42*s,y-.5*s,.84*s,.92*s,.16*s,col,.055*s);c.drawLine(x-.26*s,y-.30*s,x-.26*s,y+.12*s,Pt('FFFFFF',.8,.08*s))
    for j in(-1,0,1):p=skia.Path();p.moveTo(x+.2*j*s,y-.62*s);[p.quadTo(x+.2*j*s+.13*s*(-1)**i*math.cos(t*2+j),y-(.72+.22*i)*s,x+.2*j*s,y-(.84+.22*i)*s) for i in range(3)];c.drawPath(p,Pt('FFFFFF',.55,.055*s,.02*s))
def sitters(c,t,cm='R',dk={},ik={},xs=(-.55,.42),y=1.1):   # side by side on the tiles
    X,Y,s=onroof(cm,xs[0],y);dkw=dict(sit=0.,turn=.25,lid=bl(t,(1.1,),.75),mouth='smile',look=(.3,0),lh=(-.10,.52),rh=(.06,.52),lk='fist',rk='fist',shadow=0,bob=.003*math.sin(t*2));dkw.update(dk);H_=1.74*s;c.drawOval(skia.Rect.MakeXYWH(X-.26*H_,Y-.13*H_,.62*H_,.22*H_),Pt('0A0838',.5,0,14));dr.draw(c,X,Y+.10*H_,H_,**dkw);q=[*dr.P((-.02,.525))];cup(c,q[0],q[1],.15*H_,t) if not dk.get('nocup') else 0
    for h_ in((-.10,.52),(.06,.52)):dr.hand(h_,(.3 if h_[0]<0 else -.3,1),'fist',1 if h_[0]<0 else -1) if not dk.get('nocup') else 0
    X,Y,s=onroof(cm,xs[1],y-.05);ikw=dict(sit=0.,turn=-.2,lid=bl(t,(.7,),.8),mouth='flat',look=(-.3,0),lh=(-.10,.42),rh=(.14,.48),lk='relax',rk='fist',shadow=0,bob=.003*math.sin(t*2+1));ikw.update(ik);h=1.36*s;c.drawOval(skia.Rect.MakeXYWH(X-.28*h,Y-.13*h,.66*h,.22*h),Pt('0A0838',.5,0,14));ten.draw(c,X,Y+.10*h,h,**ikw);scarf(c,ten,'F6C445',t);return dr,ten
def stars(c,t):r=np.random.default_rng(3);[star(c,r.uniform(0,1920),r.uniform(0,300),16*max(0,math.sin(t*2+i*1.9)),'FFF6D8') for i in range(9)]
def s1(c,t):stars(c,t);sitters(c,t)
def s2_(c,t):   # tea.  remote
    dr.draw(c,620,1930,1560,turn=.2,lid=K([(0,.7),(.45,.02),(1.0,.7)],t,.12),mouth='smile' if t>1. else 'flat',lh=(-.10,K([(0,.60),(.35,.70),(1.0,.60)],t,.2)),rh=(.06,K([(0,.60),(.35,.70),(1.0,.60)],t,.2)),lk='fist',rk='fist',ltop=1,rtop=1,shadow=0);hy=K([(0,.60),(.35,.70),(1.0,.60)],t,.2);q=[*dr.P((-.02,hy+.005))];cup(c,q[0],q[1],190,t);[dr.hand((a,hy),(-a*6,1),'fist',1 if a<0 else -1) for a in(-.10,.06)]
    T=q_['tea']+.34;ten.draw(c,1380,1680,1280,turn=-.15,lid=.7,mouth='flat',look=(-.2,.6) if t<T+.6 else (.1,.5),rh=(.12,.58),rk='fist',re=1,rtop=1,shadow=0,tilt=K([(0,0),(T+.6,-5)],t));scarf(c,ten,'F6C445',t);q=[*ten.P((.125,.60))];g=[abs(t-T-.2-.28*j)<.06 for j in range(6)];rem(c,q[0]+4,q[1]-64,230,-14);ten.hand((.12,.58),(0,1),'fist',-1);[c.drawLine(q[0]+60+a,q[1]-190-b,q[0]+60+a*1.7,q[1]-190-b*1.7,Pt('F6C445',1,12)) for a,b in((50,60),(75,10),(5,80)) if any(g)]
def s3_(c,t):ten.draw(c,960,1740,1400,turn=-.3,lid=K([(0,.6),(.15,.95)],t),mouth=cue('pick',.14,t,-.1,'flat'),look=(-.7,0),brow=.8,browr=1.1,tilt=K([(0,0),(.15,-5)],t),shadow=0);scarf(c,ten,'F6C445',t)
def dcu(c,t,m,**k):kw=dict(turn=.2,lid=bl(t,(.9,2.3),.7),mouth=m,look=(.2,.2),brow=.5,shadow=0,lh=(-.13,.595),rh=(.09,.595),lk='fist',rk='fist',ltop=1,rtop=1);kw.update(k);dr.draw(c,940,1960,1640,**kw);q=[*dr.P((-.02,.605))];cup(c,q[0],q[1],210,t);[dr.hand((a,.595),(-a*6,1),'fist',1 if a<0 else -1) for a in(-.13,.09)]
def s4_(c,t):dcu(c,t,cue('room',.10,t,.0,'flat'),look=(K([(0,.3),(.6,-.2)],t),.5))
GHOST=[.45,.2,.1,0,.12,.1,.5,.1,0,.14,.1,.2,.6,0,.20,0,0,0,.50,0]
def s5_(c,t):   # everybody is having a lovely time.  he is the one in the middle
    L=((bee,1.66,-1.35,.4,.4),(stan,1.68,1.18,.9,-.4),(gran,1.50,-.75,-.35,.35),(len_,1.72,.80,-.3,-.4),(mum,1.66,1.62,.45,-.5))
    def one(i,P,h,x,y,tn):X,Y,s=at('W0_',x,y);o=abs(math.sin(t*(8+i)+i*2));P.draw(c,X,Y,h*s,turn=tn,lid='happy' if (int(t*1.3)+i)%3==0 else .8,mouth=(.3+.5*o,1.,.8) if (int(t*1.6)+i)%2 else 'smile',look=(.8*np.sign(tn),0),bob=.008*o,rh=(.20+.04*o,.60),rk='open',ra=70,re=-1)
    CAM['W0_']=CAMS_['V'];[one(i,*q) for i,q in enumerate(L) if q[3]>0];X,Y,s=at('W0_',.10,.2);c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(GHOST)));dr2.draw(c,X,Y,1.74*s,turn=K([(0,-.2),(.9,.2)],t),lid=.7,mouth='flat',look=(K([(0,-.6),(.9,.6)],t),0),brow=.6,lh=(-.08,.42),rh=(.08,.42));c.restore();[one(i,*q) for i,q in enumerate(L) if q[3]<=0]
def s6_(c,t):T=q_['asks'];m=cue('years',.06,t,-.2,'flat');m=cue('there',.06+q_['years']+.28,t,-.3,'flat') if t>.06+q_['years']+.26 else m;dcu(c,t,m,look=(0,.9),lid=K([(0,.6),(1.6,.45)],t),brow=.9,tilt=K([(0,0),(1.6,4)],t))
def s7_(c,t):ten.draw(c,960,1740,1400,turn=-.3,lid=.85,mouth='flat',look=(-.7,-.1),brow=1.,shadow=0,tilt=-3);scarf(c,ten,'F6C445',t)
def s8_(c,t):dcu(c,t,cue('home',.08,t,.5,'smile'),look=(.6,0),lid=.9,brow=.7,tilt=K([(0,0),(.1,-4)],t))
def s9_(c,t):
    o=CAM['W'];CAM['W']=CAMS_['V'];fam(c,t);CAM['W']=o
def s10_(c,t):b2(c,t)
def s11_(c,t):dcu(c,t,cue('lamp',.16,t,.5,'smile'),look=(.5,-.1),lid=K([(0,.8),(.9,.6)],t),brow=.9,blush=.25,tilt=K([(0,0),(.16,5)],t))
def s12_(c,t):c.translate(0,70);babyCU(c,t,turn=.4,lid=.45,ang=8,look=(.9,0),mouth='flat' if t<.6 else 'smile')
def s13_(c,t):lampman(c,1000,1330,1080,t,3*math.sin(t*50)*(t>.5),tilt=0)
def s14_(c,t):   # he does not say anything.  he just leans
    u=K([(0,0),(.45,1)],t,.4);stars(c,t);sitters(c,t,xs=(-.50,.36-.16*u),ik=dict(tilt=-15*u,lean=-7*u,lid=K([(0,.8),(.7,.02)],t),mouth='smile',blush=.4),dk=dict(tilt=5*u,look=(.5,.5),lid=.75))
def s15_(c,t):   # somebody has seen him
    st=t>.35;dr.draw(c,960,1960,1640,turn=K([(0,.1),(.35,-.5)],t),lid=.7 if not st else 1.,eye=1. if not st else 1.15,brow=.3 if not st else 1.3,mouth='flat' if not st else 'wob',look=(0,0) if not st else (K([(.35,-.6),(1.2,.9)],t,.08),.5 if t<1.2 else 0),lh=(-.16,.42),rh=(.16,.42),lk='fist',rk='fist',shadow=0,sweat=((-.7,.5),(.75,.3)) if st else (),bob=K([(0,0),(.35,.03,.08),(.5,0)],t))
def s16_(c,t):   # half a second away
    T=1.15;X,Y,s=onroof('S',.95,.95);H_=1.74*s;cx,cy,_=onroof('S',2.75,1.9);a=t>T;dr.draw(c,X,Y+.10*H_*(1-a),H_,**(dict(sit=0.,turn=.5,lid=1.,mouth='flat',look=(.95,0),brow=.9,lh=(-.10,.40),rh=(.14,.40),lk='fist',rk='fist',shadow=0) if not a else dict(side=1,turn=.5,lid=1.,mouth='wob',look=(.95,0),lean=22,lft=(-.10,0),rft=(.20,.05),walk=1,lh=(-.20,.55),rh=(.34,.66),lk='flat',rk='flat',brow=1.1,shadow=0,bob=-.06)));X2,Y2,s2=onroof('S',.15,.9);h=1.36*s2;ten.draw(c,X2,Y2+.10*h,h,sit=0.,turn=.45,lid=.5,ang=8,mouth='flat' if t<1.5 else 'smirk',look=(.9,0),lh=(-.10,.42),rh=(.12,.44),shadow=0);scarf(c,ten,'F6C445',t)
    if .25<t<T+.5:p=skia.Path();x0,y0=X+120,Y-.80*H_;p.moveTo(x0,y0);p.quadTo((x0+cx)/2,y0-190,cx-30,cy-250);q=Pt('F6C445',1,12);q.setPathEffect(skia.DashPathEffect.Make([34,26],-t*160));c.drawPath(p,q)
def s17_(c,t):   # evening
    T=q_['even']+.30;wv=t>T-.1;f=.05*math.sin(t*9);dr.draw(c,960,1960,1640,turn=-.3,lid=1.,brow=1.,mouth=cue('even',.10,t,-.2,'wob') if t<T-.15 else 'teeth' if 0 else 'wob',look=(-.6,.5),rh=(.30+f*.5,.80) if wv else (.16,.44),rk='flat' if wv else 'relax',ra=90+14*math.sin(t*9) if wv else None,re=-1,rtop=1,lh=(-.16,.42),shadow=0,tilt=K([(0,0),(T,5)],t),sweat=((.75,.35),))
def s18_(c,t):   # like a man washing a window
    sitters(c,t,dk=dict(turn=-.3,lid=1.,brow=1.,mouth='wob',look=(-.6,.6),rh=(.26+.05*math.sin(t*7),.90),lh=(-.12,.40),lk='fist',rk='flat',ra=90,re=-1,nocup=1),ik=dict(turn=-.45,lid=.45,ang=10,look=(-.9,.2),mouth='smirk'))
    stars(c,t)
# ---------------------------------------------------------------- Saturday
def rside(c,x,y,s,r):rem(c,x,y,s,r)
def v1(c,t):   # everything, all at once
    x,y,H_=lying(c,t,'D',snz=1.)
def v2(c,t):   # the remote
    h4(c,t+1.3)
def v3(c,t):   # bricks on bubble wrap
    lying(c,t,'F',snz=.5);bricks(c,t+.10,0,1.)
def v4(c,t):X,Y,s=at('V',.95,-1.5);bricks(c,9,20,.9,0);ten.draw(c,X,Y,1.36*s,turn=-.3,lid=K([(0,1.),(.7,.45)],t),ang=10,mouth='flat',look=(-.8,.4),brow=.1,lh=(-.10,.5),rh=(.10,.5));lying(c,t,'V',snz=.45,k_=.4)
def v5(c,t):   # across
    lying(c,t,'F',snz=.5);bricks(c,t,20,.92,0);D=.5+t*.66;Hk=860;X=1830-(D-.5)*Hk*1.55;up=abs(math.sin(2*math.pi*D/.54));w=gait(D*1.1,-1,age='kid');w.update(lid=.6,ang=8,mouth='flat',lh=(-.24,.62+.02*up),rh=(.20,.60-.02*up),lk='flat',rk='flat',lean=5);ten.draw(c,X,1000,Hk,**w)
def v6(c,t):   # thank you
    got=t>.62;x,y,H_=lying(c,t,'D',rem=0 if got else 1,snz=1.);X,Y=LYH[0]+.245*800,LYH[1]+.335*800;hh=K([(0,(-.10,.40)),(.34,(-.25,.335)),(.62,(-.22,.56))],t,.14);ten.draw(c,X,Y,800,turn=K([(0,-.5),(.72,.05)],t),lid=.6,ang=8,mouth=St([(0,'flat'),(.80,'smirk')],t),look=(-.8,.4) if not got else (-.2,.3),lh=hh,rh=(.13,.34),lk='fist' if got else 'grip',rk='relax',le=-1,lean=K([(0,-4),(.34,-9),(.62,0)],t),shadow=0);q=[*ten.P((hh[0],hh[1]+.01))]
    if got:remH(ten,c,(hh[0],hh[1]),(-.12,1),175,1,1.,'l')
def v7(c,t):   # with a sock on
    d=K([(0,0),(.62,1.,.14)],t,.1);c.save();c.translate(960,600);c.rotate(-7);rr(c,-250,-470,500,1250,90,'2E2A5C',16);c.drawLine(-190,-400,-190,200,Pt('8E84D8',.8,16));q=8*d;c.drawCircle(0,-250+q,96,Pt('8A1024'));c.drawCircle(0,-262+q*2,90,Pt('E2263C'));c.drawCircle(0,-262+q*2,90,Pt(LN,1,13));[(c.drawRoundRect(skia.Rect.MakeXYWH(-180+130*i,-90+130*j,100,84),24,24,Pt(('9A8CE0','F6C445','6AC8E0')[(i+j)%3])),c.drawRoundRect(skia.Rect.MakeXYWH(-180+130*i,-90+130*j,100,84),24,24,Pt(LN,1,9))) for i in range(3) for j in range(5)];c.restore()
    x0,y0=925+30*(1-d),330-150*(1-d);p=skia.Path();p.moveTo(x0+10,y0-10);p.cubicTo(x0+240,y0-60,x0+560,y0+200,x0+1150,y0+640);c.drawPath(p,Pt(LN,1,260));c.drawPath(p,Pt('F6C445',1,234));c.drawCircle(x0+10,y0-6,130,Pt(LN));c.drawCircle(x0+10,y0-6,117,Pt('4AC0D8'));[c.drawLine(x0+210+150*j,y0-130+96*j,x0+110+150*j,y0+90+110*j,Pt('FFFFFF',1,40)) for j in range(4)];c.drawArc(skia.Rect.MakeXYWH(x0-80,y0-96,160,160),170,80,False,Pt('FFFFFF',.9,16))
    [c.drawCircle(x0-120-34*j,y0+70+20*j,10+4*j,Pt('FFFFFF',.8*(1-min(1,(t-.72)/.5)),0,4)) for j in range(3) if t>.72]
def v8(c,t):   # and there it is.  six years
    X,Y=1152,732;r=skia.Rect.MakeLTRB(960,576,1342,872);c.save();c.translate(1030,594);c.scale(1.082,1.082);c.translate(-960,-576);c.save();c.clipRRect(skia.RRect.MakeRectXY(r,16,16),doAntiAlias=True);c.drawRect(r,Pt('8AD8F4'));c.drawCircle(1010,620,54,Pt('FFE06A'));[c.drawCircle(960+((90*j-t*120)%520)-40,848+14*(j%2),66,Pt('6AC85A')) for j in range(6)];b=abs(math.sin(t*7));c.save();c.translate(1150,826-70*b);P=ball;c.drawOval(skia.Rect.MakeXYWH(-46,-74,92,84),Pt('F0508A'));c.drawOval(skia.Rect.MakeXYWH(-46,-74,92,84),Pt(LN,1,7));[(c.drawCircle(q*18,-44,13,Pt('FFFFFF')),c.drawCircle(q*18+4,-42,6,Pt(LN)),c.drawOval(skia.Rect.MakeXYWH(q*26-11,-116,22,52),Pt('F0508A')),c.drawOval(skia.Rect.MakeXYWH(q*26-11,-116,22,52),Pt(LN,1,6))) for q in(-1,1)];c.drawArc(skia.Rect.MakeXYWH(-16,-34,32,24),0,180,True,Pt('5A1030'));c.restore();c.drawRect(r,Pt('FFFFFF',max(0,1-t/.25)));c.restore();c.drawRRect(skia.RRect.MakeRectXY(r,16,16),Pt('BFF0FF',.35+.1*math.sin(t*9),30,26));c.restore()
def v9(c,t):   # he has waited a long time
    g=.5+.5*math.sin(t*9);ten.draw(c,960,1740,1400,turn=.25,lid=K([(0,.9),(.5,1.)],t),eye=K([(0,1.),(.5,1.14)],t),mouth=St([(0,'flat'),(.55,'smile'),(1.3,(.5,1.,.9))],t),look=(.5,0),brow=K([(0,.3),(.5,1.)],t),shadow=0,blush=.3);[(c.drawCircle(*[*ten.P(ten.h(a,-.02))],15,Pt('FFFFFF',.9)),) for a in(-.19,.29)]
def v10(c,t):   # here it comes
    ten.draw(c,960,1740,1400,turn=K([(0,.25),(.5,0)],t),lid='happy',mouth=(K([(0,.3),(.9,1.1)],t,.5),1.2,.9),brow=1.,shadow=0,lh=K([(0,(-.14,.40)),(.5,(-.30,.90))],t,.2),rh=K([(0,(.14,.40)),(.5,(.30,.90))],t,.2),lk='fist',rk='fist',tilt=-3)
def v11(c,t):   # oh
    h_=(.26,.70);ten.draw(c,900,1740,1400,turn=K([(0,0),(.2,.45)],t),lid=K([(0,.9),(.3,1.)],t),eye=1.1,mouth=(.5,.9,0.) if t<.3 else 'dot',look=(.9,-.1),brow=1.2,lh=(-.14,.40),rh=h_,rk='open',re=-1,ra=80,rtop=1,shadow=0)
def v12(c,t):ten.draw(c,960,1740,1400,turn=K([(0,.45),(.1,-.5)],t),lid=1.,eye=1.14,mouth=cue('mum',.12,t,-.2,'dot'),look=(-.9,0),brow=1.3,shadow=0)
mw=Pup(**MUM)
def mumstand(c,t,X,Y,H_,**k):
    kw=dict(turn=.15,lid=.55,ang=8,brow=0.,mouth='smirk',look=(.5,0),lh=(-.19,.34),rh=(.19,.34),lk='fist',rk='fist');kw.update(k);mw.draw(c,X,Y,H_,**kw)
    for q,col in((-1,'F6C445'),(1,'4AC0D8')):
        if q==1 and k.get('rh'):x,y=[*mw.P((.245,.34))]
        x,y=[*mw.P((q*.19,.335))];bag(c,x,y+.075*H_,.100*H_,col)
        if q<0:r_=.040*H_;[c.drawCircle(x+a*r_,y+.045*H_-b*r_,r_*.8,Pt(cl)) or c.drawCircle(x+a*r_,y+.045*H_-b*r_,r_*.8,Pt(LN,1,.006*H_)) for a,b,cl in((-.9,.3,'E2463E'),(.8,.2,'5AB45E'))]
def v13(c,t):X,Y,s=at('V',-.15,-1.25);bricks(c,9,20,.9,0);lying(c,t,'V',snz=.45,k_=.4);mumstand(c,t,X,Y,1.66*s);X2,Y2,s2=at('V',1.12,-.95);ten.draw(c,X2,Y2,1.36*s2,turn=-.45,lid=1.,eye=1.1,mouth='dot',brow=1.2,look=(-.9,.0),lh=(-.10,.40),rh=(.10,.40))
def v14(c,t):   # in her work shoes
    c.save();c.translate(0,40);[(lambda x,f:(c.drawLine(x,-200,x,560,Pt(LN,1,150)),c.drawLine(x,-200,x,560,Pt('F2D6C8' if 0 else '4A4A8E',1,126)),(lambda p:(p.moveTo(x-80,540),p.lineTo(x+78,540),p.quadTo(x+110,640,x+f*250,700),p.quadTo(x+f*290,740,x+f*250,760),p.lineTo(x+40,742),p.lineTo(x-34,690),p.lineTo(x-52,780),p.lineTo(x-96,780),p.close(),c.drawPath(p,Pt('E2263C')),c.drawPath(p,Pt(LN,1,13)),c.drawLine(x+f*90,640,x+f*180,690,Pt('FFFFFF',.85,15))))(skia.Path())))(x,1) for x in(760,1080)];c.restore()
    r=np.random.default_rng(4)
    for j in range(3):
        for i in range(15):
            x=60+130*i+(65 if j%2 else 0);y=850+95*j;R=66;c.drawOval(skia.Rect.MakeXYWH(x-R,y-R*.62,2*R,R*1.3),Pt('BCE6FC',.92));c.drawOval(skia.Rect.MakeXYWH(x-R,y-R*.62,2*R,R*1.3),Pt('5AA0CC',1,5));c.drawOval(skia.Rect.MakeXYWH(x-R*.55,y-R*.42,R*.6,R*.3),Pt('FFFFFF',.95))
def v15(c,t):   # with two bags of shopping
    mumstand(c,t,960,1230,980,turn=.05,lh=(-.20,K([(0,.30),(.12,.42)],t,.16)),rh=(.20,K([(0,.30),(.55,.42)],t,.16)),shadow=0,look=(.3,0),tilt=3)
def v16(c,t):   # not one
    X,Y,s=at('V',-.15,-1.25);bricks(c,9,20,.9,0);lying(c,t,'V',snz=0 if t>.5 else .45,k_=.4);mumstand(c,t,X,Y,1.66*s);X2,Y2,s2=at('V',1.12,-.95);ten.draw(c,X2,Y2,1.36*s2,turn=-.45,lid=1.,eye=1.1,mouth='dot',brow=1.2,look=(0,1.),lh=(-.10,.40),rh=(.10,.40))
def v17(c,t):   # nice.  my turn
    b=.12+q_['nice']+.30;m=cue('turn',b,t,.6,'smirk') if t>b-.03 else cue('nice',.12,t,.5,'smirk');h_=K([(0,(.16,.40)),(b-.15,(.25,.70))],t,.18);mw.draw(c,960,1980,1720,turn=K([(0,.3),(b,.05)],t),lid=K([(0,.6),(b,.5)],t),ang=10,brow=.1,browr=K([(0,.2),(b,1.)],t),mouth=m,look=(.5,0),tilt=K([(0,0),(.12,5),(b,-4)],t),rh=h_,rk='fist',re=-1,rtop=1,shadow=0)
    if t>b-.15:q=[*mw.P((h_[0],h_[1]+.01))];rem(c,q[0]+4,q[1]-96,330,10);mw.hand(h_,(0,1),'fist',-1)
def v18(c,t):   # he sits up like toast
    u=K([(0,0),(.05,1)],t,.16);X,Y,H_=dadsofa(c,t,'D',0,x=-1.25,lid=1.,eye=1.18,brow=1.4,mouth=cue('hear',.42,t,-.3,'dot'),look=(.9,-.2),turn=.45,lh=(-.14,.42),rh=(.16,.42),lk='fist',rk='fist',sit=0,bob=.05*(1-min(1,t/.2)),sweat=((-.7,.5),(.75,.3)) if t>.5 else ())
def v19(c,t):ten.draw(c,960,1740,1400,turn=K([(0,-.4),(.18,-.5),(.95,.3)],t,.12),lid=K([(0,1.),(.95,.9)],t),mouth='dot',look=(K([(0,-.9),(.45,.9),(.9,-.9)],t,.08),0),brow=1.1,shadow=0)
def v20(c,t):   # the truth
    T=q_['hide']+.45;u=min(1,max(0,(t-T)/.16));dr.draw(c,960,1960,1640,turn=K([(0,.4),(.10,-.15)],t),lid=.9 if t<T else .02,brow=1.3,mouth=cue('hide',.12,t,-.3,'wob') if t<T else 'flat',look=(K([(0,.9),(.12,0),(.9,.9),(1.2,0)],t,.08),0),lh=(-.13,.56),rh=(.13,.56),lk='fist',rk='fist',ltop=0,sweat=((-.72,.5),(.78,.32)) if t<T else (),shadow=0)
    if t>T-.05:q=[*dr.P(dr.h(0,.15))];_shade(c,q[0],q[1]-900*(1-u*u)-90,1640,0,4*math.sin(t*18)*math.exp(-max(0,t-T-.16)*6)*(u>=1))
def v21(c,t):   # click
    X,Y,s=at('V',-2.05,.9);bricks(c,9,20,.9,0);H_=1.74*s;dr2.draw(c,X,Y,H_,lid=.02,mouth='flat',**{**_LAMP});q=[*dr2.P(dr2.h(0,.15))];_shade(c,q[0],q[1]-.06*H_,H_);X1,Y1,s1=at('V',-.15,-1.25);b=t>.5;mumstand(c,t,X1,Y1,1.66*s1,turn=-.35 if b else .3,look=(-.8,0) if b else (.6,0),lid=.45);X2,Y2,s2=at('V',1.12,-.95);ten.draw(c,X2,Y2,1.36*s2,turn=-.4,lid=.45,ang=8,mouth='flat',look=(-.8,0),lh=(-.10,.40),rh=(.10,.40));word(c,'click',X+210,Y-.95*H_,120,'F6C445',t-.95,8,1.)
W0_=(1.,960,540)
SHAKE.update(v18=lambda t:(5*math.exp(-t*7)*math.sin(t*62),9*math.exp(-t*7)*math.sin(t*55)))
SH=[(s1,R25(q_['night']+.24),'R',(1.10,960,560),(1.62,990,640),0,0),(s2_,R25(q_['tea']+.34+q_['remote']+.30+q_['work']+.24),*Z('R',1.4,1.46,800,420,9)),(s3_,R25(q_['pick']+.34),*Z('R',1.6,1.66,1000,400,9)),(s4_,R25(1.10),*Z('R',1.5,1.55,700,400,9)),(s5_,R25(q_['room']-1.0+.36+q_['asks']+.20),'O',(1.12,1000,560),(1.24,1000,560),0,0),(s6_,R25(q_['years']+.28+q_['there']+.34),*Z('R',1.55,1.66,700,400,9)),(s7_,.84,*Z('R',1.6,1.64,1000,400,9)),(s8_,R25(q_['home']+.22),*Z('R',1.5,1.55,700,400,9)),(s9_,R25(q_['oneday']+.22),'O',(1.10,960,560),(1.22,900,580),0,0),(s10_,R25(q_['whole']+.18),*Z('N',1.0,1.10,960,540,7)),(s11_,R25(q_['lamp']+.36),*Z('R',1.6,1.70,700,400,9)),(s12_,.92,*Z('BB',1.1,1.16,960,540,6)),(s13_,1.0,'L',(1.,960,540),(1.14,990,480),2,0),(s14_,1.9,'R',(2.1,990,690),(2.3,985,680),0,0),
(s15_,R25(q_['lenhi']+.30),*Z('R',1.5,1.56,700,400,9)),(s16_,R25(q_['chim']+.14),'S',(1.15,960,620),(1.25,1020,620),0,0),(s17_,R25(q_['even']+.34+q_['wave']+.16),*Z('R',1.5,1.55,700,400,9)),(s18_,R25(q_['good']+.44),'R',(2.0,960,680),(1.5,980,620),0,0),
(v1,R25(q_['sat']+.20+q_['sofa']+.14),'D',(1.05,960,540),(1.20,900,560),0,0),(v2,R25(q_['rem']+.18),*Z('D',1.7,1.8,1100,620,11)),(v3,R25(q_['four']+.16),'F',(1.,960,540),(1.06,960,560),0,0),(v4,R25(q_['wrap']+.20),'V',(1.02,960,560),(1.14,960,580),0,0),(v5,R25(q_['cross']+.66),'F',(1.02,960,540),(1.06,940,550),0,0),(v6,R25(q_['take']+.20),'D',(1.05,960,560),(1.14,1000,580),0,0),(v7,R25(q_['press']+.50+q_['sock']+.20),*Z('D',1.7,1.8,1100,620,14)),(v8,R25(q_['six']+.20),'T0',(1.,1000,560),(1.30,1100,640),0,0),(v9,R25(q_['waited']+.24),*Z('T0',1.2,1.28,500,480,9)),(v10,R25(q_['cheer']+.10),*Z('V',1.5,1.62,1000,480,9)),(v11,R25(q_['empty']+.34),*Z('V',1.5,1.5,1000,480,9)),(v12,R25(q_['mum']+.40),*Z('V',1.5,1.54,600,480,9)),(v13,R25(q_['she']+.16),'V',(1.02,960,560),(1.16,940,600),0,0),(v14,R25(q_['shoes']+.14),*Z('V',1.6,1.66,960,700,9)),(v15,R25(q_['shop']+.16),*Z('V',1.5,1.56,900,480,9)),(v16,R25(q_['pop']+.50),'V',(1.16,940,600),(1.24,940,610),0,0),(v17,R25(.12+q_['nice']+.30+q_['turn']+.34),*Z('V',1.5,1.58,900,480,9)),(v18,R25(.42+q_['hear']+.24),'D',(1.0,960,500),(1.05,1000,490),0,0),(v19,1.40,*Z('V',1.5,1.54,600,480,9)),(v20,R25(q_['hide']+1.20),*Z('D',1.5,1.56,900,480,9)),(v21,1.9,'V',(1.10,880,580),(1.02,960,540),0,0)]
if __name__=='__main__':stage_main('c10')
