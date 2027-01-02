"""Scene one: the vase.   thA.py - shot:frame.. | seg shot,.. """
from thou import *
from thou import _i,_cr
from mumtest import _x,_y
ORDER=[('A1',1.45),('A2',.95),('A3',1.20),('A4',.64),('A5',1.00),('A6',1.15),('A7',.76),('A8',1.76),('A9',1.45),('A10',1.50),('A11',1.95),('A12',2.64),('A13',2.56),('A14',2.20),('A15',1.24),('A16',.72),('A17',2.52),('A18',1.32),('A19',1.50),('A20',1.96),('A21',2.72)]
VO=[('n1','A1',.10),('n2','A4',.05),('n3','A6',.04),('i1','A8',.86),('n4','A9',.04),('n5','A12',.05),('n6','A13',.05),('n7','A14',.05),('n8','A17',.02),('i2','A18',.16),('n9','A19',.04),('n10','A21',.20)]
T=dict(i=Th(**INKU),r=Th(**RUP),o=Th(**OZ),t=Th(**TIL),f=Th(**FIN))
at=lambda k,x,y,z=0:proj(x,y,z,**CAMS[k]);ring=lambda t,f=11,d=5:math.exp(-t*d)*math.cos(t*f)
def holdpear(P,q,ang=(-.25,.97),bite=0,s=.0016,rot_=0,z=1.05,flip=1,dy=.055):   # the pear sits in the fist: pear first, fingers over it
    def f(c,_):o=P.P(V(q[0]-.002,q[1]+dy));pear(c,o.x(),o.y(),s*P.k*.62,bite,rot_,max(3.,.0055*P.k));P.hand(V(*q),ang,'grip',flip,z)
    return f
# the class, standing about
WA=[(0,-2.5,2.7),(3,-1.75,3.05),(1,-1.05,2.75),(6,-.35,3.1),(4,.30,2.85),(5,2.35,2.55),(8,3.0,2.9),(2,3.55,2.3),(9,2.75,1.9),(11,4.2,2.75),(FIN,2.0,3.15)]
cA=crowd_('A',lambda:bgm('A'),CAMS['A'],WA,lambda j,a,tx:busy_(j,a,tx,900));cAg=crowd_('Ag',lambda:bgm('A'),CAMS['A'],WA,lambda j,a,tx:toward(j,a,tx,330,1.))
def A1(t,i,d):   # in with everybody, and somebody behind you
    im,M=cam(cA(i//4),1.10+.14*t/d,980+60*t,590);s=Scn(im,M,MU);s.refl=.18
    def w(x0,y0,H,v,ph,**k):x,y=x0+v*t,y0;p=stride(v*t/H+ph);p.update(k);X,Y,q=at('A',x,y);return X,Y,H*q,p
    X,Y,H,p=w(-1.95,-.95,1.36,1.10,.13,hy=50,mouth='grin',lid=.60,ang=9,look=(.3,0));s.put(T['r'],X,Y,H,**p)
    q=(.155,.540);X,Y,H,p=w(-.70,-.70,1.28,.80,0,hy=46,mouth='smile',look=(.3,-.5),lid=.85,rh=q,rk='grip',re=-1);s.put(T['i'],X,Y,H,fx=holdpear(T['i'],q),**p)
    s.put(Th(**CLS[7]),110-40*t,1560,1330,hy=150-26*ez(t/.9),by=150,shadow=0,tilt=2*math.sin(t*3),blur=1.4);return s.done()
def A2(t,i,d):   # oops
    h=.40;e=t-h;sk=0 if e<0 else 17*math.exp(-e*9);im,M=cam(bgm('K'),1.10+.06*ez(t/d)+(.05*over(e/.15) if e>0 else 0),960,540,sk*math.sin(e*71),sk*math.cos(e*63)*.7);s=Scn(im,M,MU)
    q=act(t,[(0,0,dict(hy=52,by=40,lean=-5,tilt=-3.,look=(.3,0),lid=.6,brow=.1,hx=-.02,rh=(.08,.60),lh=(-.02,.42),ang=9)),(h-.14,.13,dict(lean=13,tilt=6.,rh=(.262,.590),hx=.03)),(h+.22,.30,dict(lean=1,tilt=-4.,rh=(.14,.44),hy=30,by=24))])
    p=act(t,[(0,0,dict(hy=48,by=40,lean=2,tilt=2.,look=(.3,-.3),lid=.85,brow=.1,rh=(.14,.535),lh=(.02,.42),hx=0.)),(h,.12,dict(lean=26,tilt=-20.,look=(-.2,.5),lid=1.,brow=1.2,rh=(.29,.545),lh=(-.22,.60),hx=.10,hy=8)),(h+.18,.22,dict(hy=62,by=52,tilt=8.))]);X=1010 if e<0 else 1010+520*ez(e/.55)
    s.put(T['i'],X,1270,1200,shadow=0,mouth='smile' if e<0 else (.9,.8,-.1),rk='grip',lk='relax' if e<0 else 'open',sway=0 if e<0 else -.5*ring(e,12,3),cord=0 if e<0 else -.03*ring(e,14,4),fx=holdpear(T['i'],p['rh']),**p)
    s.put(T['r'],610+20*t,1290,1260,shadow=0,mouth='grin' if t<.75 else 'smirk',rk='open',ra=4,rtop=1,**q);return s.done()
WV=[(4,.72,3.0),(8,3.05,2.6),(5,3.85,2.9),(3,.10,2.7),(0,-.35,3.2)]
cV=crowd_('V',lambda:bgm('V'),CAMS['V'],WV,lambda j,a,tx:busy_(j+3,a,tx,900));cVg=crowd_('Vg',lambda:bgm('V'),CAMS['V'],WV,lambda j,a,tx:toward(j,a,tx,960,0))
VX,VY,VK=at('V',1.35,1.02,.985)
def A3(t,i,d):   # it rocks. it thinks about it. it goes
    im,M=cam((cV if t<.18 else cVg)(i//4),1.05+.13*ez(t/d),VX+10,500,4*math.exp(-t*6)*math.sin(t*60));s=Scn(im,M,MU);k=VK*.50/254
    if t<.72:r=9*math.sin(t*17)*(.5+t*.9);px=42*k*(1 if r>0 else -1);x,y=VX+px-px*math.cos(math.radians(r)),VY-abs(px*math.sin(math.radians(r)));X=x
    else:u=(t-.72)/(d-.72);r=12+92*u**1.7;X=VX+42*k+150*u**1.3;y=VY+10+520*u**2.1
    s.prop(lambda c:vase(c,X,y,k,r,5.5));x0=-130+250*over(min(1,t/.16))-240*ez(max(0,t-.30)/.5)
    s.put(T['i'],x0+40,1560,1250,shadow=0,hy=58,by=48,lean=20-30*ez(max(0,t-.2)/.5),tilt=-8,mouth=(.8,.8,-.1),brow=1.2,look=(.3,0),rh=(.25,.62),rk='open',ra=10,lh=(.16,.56));return s.done()
def A4(t,i,d):
    im,M=cam(bgm('V',3),1.9+.12*t/d,VX,800);s=Scn(im,None,MU);z=.92+.08*over(t/.16)
    def f(c):c.save();c.translate(960,540);c.scale(z,z);c.rotate(-1.5);pp(c,rr(-690,-250,690,250,26),'D9CBB4',7);plaque(c,0,0,1180,350,(('VASE',1.25),('about six hundred years old',.86),('maker unknown',.62)),92);c.restore()
    s.prop(f);return s.done()
PZ=dict(INKU);PZ.update(top='jumper',topc='B07A46',cuffc='8A5A30',legc='5A4A3A',shoe=('6A4A2E','6A4A2E'));PT=Th(**PZ)
def A5(t,i,d):   # maker known
    b=plate(f'{BL}ho/viking.png' if os.path.exists(f'{BL}ho/viking.png') else f'{BL}hz/viking.png',2.,1.08,1.);im,M=cam(b,1.25+.05*t/d,700,520,rot_=-1.5+3*t);s=Scn(im,M,(.74,.90,1.0));w=math.sin(t*26)
    s.put(PT,800,1330,1130,shadow=0,turn=.10,tilt=5+3*math.sin(t*9),look=(.15,-.9),lid=.62,brow=.3,mouth='smirk',lean=2*w*.5,lh=(-.118,.47-.012*w),rh=(.118,.47+.012*w),lk='fist',rk='fist')
    def f(c):
        pp(c,rr(610,1000,990,1040,12),'8A5A34',6)
        for j in range(5):x=800+185*math.cos(t*16+j*1.257);c.drawLine(x,1003,x,1037,skia.Paint(AntiAlias=True,StrokeWidth=5,Color=C(LN_,.5)))
        c.save();c.translate(800,1002);c.scale(1+.02*math.sin(t*33),1+.03*math.sin(t*21));vase(c,0,0,1.32,0,6);c.restore()
    s.prop(f);[s.prop(lambda c,P=P:PT.hand(V(*P[0]),P[1],'flat',P[2],1.25) or 0) for P in ()]
    S,c=s.canvas();PT.c=c
    for q,fl_ in((-1,1),(1,-1)):o=V(q*.108,.475+q*.012*w);PT.hand(o,(-q*.35,.94),'relax',fl_,1.25)
    s.over(S);m=s.done();g=m.mean(2,keepdims=True);return m*.55+g*np.float32([.72,.90,1.02])*.45
def arm_(c,a,b,w,col,ang,kind,z=1.,flip=1):   # an arm with no owner in the picture
    P=T['i'];P.c=c;P.k=1000;P._lw=7;a,b=V(*a),V(*b);d=(b-a)/np.linalg.norm(b-a);n=V(-d[1],d[0]);st=skia.Path();st.moveTo(*a);st.lineTo(*b)
    for W_,cl in((w+14,LN_),(w,mix(col,'2A0630',.12))):c.drawPath(st,skia.Paint(AntiAlias=True,Color=C(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=W_,StrokeCap=skia.Paint.kButt_Cap))
    q0,q1=a+n*w*-.20,b+n*w*-.20-d*60;c.drawLine(float(q0[0]),float(q0[1]),float(q1[0]),float(q1[1]),skia.Paint(AntiAlias=True,Color=C(mix(col,'FFFFFF',.6),.4),StrokeWidth=w*.20,StrokeCap=skia.Paint.kRound_Cap))
    z_=P_([b-d*60+n*w*.58,b+n*w*.52,b-n*w*.52,b-d*60-n*w*.58]);fl(c,z_,mix(col,'1A0440',.26),7);[c.drawLine(*[float(v) for v in (*(b-d*54+n*w*q),*(b-d*6+n*w*q))],skia.Paint(AntiAlias=True,Color=C(LN_,.5),StrokeWidth=4)) for q in(-.25,0,.25)]
    c.save();c.translate(float(b[0]+d[0]*w*.30),float(b[1]+d[1]*w*.30));P.org=V(0,0);P.P_=P.P;P.hand(V(0,0),(math.cos(math.radians(ang)),math.sin(math.radians(ang))),kind,flip,z);c.restore()
def A6(t,i,d):   # one hand, an inch off the floor
    h=.44;e=t-h;im,M=cam(bgm('L'),1.10+.05*t/d+(.05*over(e/.14) if e>0 else 0),900,600,0,(0 if e<0 else 12*math.exp(-e*9)*math.sin(e*60)));s=Scn(im,M,MU);s.refl=.18
    for (x,y,o) in((-.55,2.9,0),(.10,2.5,8),(4.4,2.3,4),(5.0,1.7,1)):X,Y,k=at('L',x,y);s.put(Th(**CLS[o]),X,Y,1.28*k,**toward(int(x*3)%7,t*6,X,900,0))
    y=(-260+1120*(t/h)**2) if e<0 else 860-26*math.exp(-e*7)*abs(math.cos(e*13));r=(150-118*t/h) if e<0 else 32-22*ez(e/.4)
    s.prop(lambda c:(c.drawOval(skia.Rect(870-130*min(1,t/h),925,870+150*min(1,t/h),965),skia.Paint(Color=C('20104A',.45*min(1,t/h)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)))))
    u=ez(max(0,t-.14)/(h-.14)) if e<0 else 1.;tx,ty=870-118,y-236;bx,by=-330+(tx+330)*u,(620 if e<0 else ty)+((ty-620)*u if e<0 else 0)
    s.prop(lambda c:(vase(c,870,y,1.50,r,6.5),arm_(c,(bx-1000,by-250),(bx,by),150,'D9203E',16,'grip' if e>-.05 else 'open',1.50) if t>.14 else 0))
    return s.done()
def hand_over(c,x,y,ang,z):P=T['i'];P.c=c;P.k=1000;P._lw=7;P.org=V(0,0);c.save();c.translate(x,y);P.hand(V(0,0),(math.cos(math.radians(ang)),math.sin(math.radians(ang))),'grip',1,z*.8);c.restore()
def A7(t,i,d):   # back where it goes
    im,M=cam(cVg(i//4),1.10+.04*t/d,VX-60,500);s=Scn(im,M,MU);k=VK*.50/254;u=ez(t/.34);y=VY-150*(1-u);e=t-.34;r=-7*(1-u)+(3.5*ring(e,26,8) if e>0 else 0);hy=y-165*k*1.
    X=VX-405;g=t<.50;a=0 if g else ez((t-.50)/.22);hx,hy=VX-64*k-120*a,y-84*k+110*a;q=((hx-X)/1200,(1520-hy)/1200)
    s.put(T['i'],X,1520,1200,shadow=0,hy=56,by=44,tilt=3,lid=.70,brow=.1,look=(.3,0),mouth='flat',lh=(.02,.40),rh=q,rtop=1,re=-1,rk='grip' if g else 'relax',fx=lambda c,P:(vase(c,VX,y,k,r,5.5),P.hand(V(*q),(.85,.25),'grip',1,1.1) if g else 0))
    return s.done()
def A8(t,i,d):   # sorry
    im,M=cam(bgm('K',1.5),1.18+.05*ez(t/d),1040,520);s=Scn(im,M,MU);p=act(t,[(0,0,dict(hy=34,by=-14,tilt=3.,look=(-.2,.1),lid=.8,brow=.1,lh=(-.08,.44),lean=0)),(.08,.26,dict(hy=-48,tilt=-3.)),(.80,.20,dict(tilt=7.,lid=.55,look=(-.7,0),lean=3)),(1.35,.3,dict(tilt=1.,lid=.7))])
    s.put(T['i'],1120,1400,1240,shadow=0,mouth=say('i1',.86,t,.1,'flat'),rh=(.09,.545),rk='grip',fx=holdpear(T['i'],(.09,.545)),sway=.05*math.sin(t*4),**p);s.put(T['r'],330,1640,1520,shadow=0,hy=138+6*math.sin(t*2),by=150,tilt=2*math.sin(t*2.4)-2,blur=.8);return s.done()
def A9(t,i,d):   # and that would be the end of it
    im,M=cam(cAg(i//4),1.12+.08*t/d,960-60*t/d,560);s=Scn(im,M,MU);s.refl=.18;p=stride(.02+t*.66,-1);q=(-.155,.545);p.update(hy=-44,mouth='smile',lid='happy' if .25<t<1.0 else .8,lh=q,lk='grip',le=1);X,Y,k=at('A',.75-.84*t,-.25);H=1.28*k
    x,y,z=at('A',1.35,1.05,.985);s.prop(lambda c:vase(c,x,y,z*.50/254,0,4.5));XX,YY,K=at('A',2.15,.35);s.put(T['r'],XX,YY,1.34*K,hy=-62+8*math.sin(t*4),by=-36,mouth='dot',brow=1.1,look=(-.2,.9),lh=(-.13,.41),rh=(.13,.41));s.put(T['i'],X,Y,H,fx=holdpear(T['i'],q,(.25,.97),flip=-1),**p);return s.done()
WF=[(OZ,-1.35,.95),(TIL,-.45,.55),(RUP,-2.25,1.15),(1,-2.9,.35),(0,-1.9,.10),(4,-1.05,-.15),(7,-.15,-.35),(3,-3.5,-.5),(6,-2.55,-.75),(8,-1.55,-.95),(5,-.6,-1.15),(2,.25,-1.4),(9,-3.2,-1.6),(11,-2.1,-1.8),(10,-1.0,-2.0),(FIN,-3.9,1.0)]
cF=crowd_('F',lambda:bgm('F',.6),CAMS['F'],WF,lambda j,a,tx:toward(j,a,tx,900,1.));cFy=crowd_('Fy',lambda:bgm('F',.6),CAMS['F'],WF,lambda j,a,tx:dict(toward(j,a,tx,860,0,0),lid=1. if j%2 else .74,look=(0,-.3)))
def A10(t,i,d):im,M=cam(cF(i//4),1.20+.34*ez(t/d),960-110*ez(t/d),640,rot_=-1.5+3*t/d);return Scn(im,M,MU).done()
def pbg(b=0):return bgm('P',b,1.0)
def A11(t,i,d):   # that one
    z=1.0+.24*ez(t/d);im,M=cam(pbg(),z,900,470);s=Scn(im,M,MU);p=act(t,[(0,0,dict(hy=-4,by=0,tilt=0.,look=(0,-.1),lid=.8,brow=.1,pitch=0.)),(.34,.16,dict(look=(-.8,.2),lid=1.)),(.62,.42,dict(hy=128,by=40,tilt=-6.,pitch=.08,brow=.9)),(1.50,.26,dict(hy=6,by=6,tilt=3.,lid=1.,look=(0,0),pitch=0.,brow=1.2))]);
    s.put(T['i'],500,1690,1130,shadow=0,mouth='flat' if t<1.1 else 'wob',lh=(-.08,.44),rh=(.09,.545),rk='grip',fx=holdpear(T['i'],(.09,.545)),**p);o=s.done()
    if t<.24:q,_=cam(cF(i//4),1.54,850,640);return whip(Scn(q,None,MU).done(),o,t/.24,1)
    return o
BOY=cv2.imread('../th/boy.png').astype(np.float32)
def framed(z,cx,cy):   # the painting, close enough to see the paint
    if 'fr' not in _i:
        b=np.full((1620,1500,3),(112,111,47),np.float32);b+=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,b.shape[:2]).astype(np.float32),(0,0),2)[...,None]*14;S=skia.Surface(1500,1620);c=S.getCanvas();c.clear(0);c.drawRect(skia.Rect(215,160,1330,1420),skia.Paint(Color=C('0A1020',.55),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26)));m=lay(S);a=m[...,3:]/255;b=b*(1-a)+m[...,:3]
        S=skia.Surface(1500,1620);c=S.getCanvas();c.clear(0);pp(c,rr(190,90,1310,1400,16),'D69A34',8);pp(c,rr(238,138,1262,1352,10),'A86E22',6);pp(c,rr(262,162,1238,1328,8),'E8B24A',6)
        for x,y in((214,114),(1286,114),(214,1376),(1286,1376)):z_=skia.Path();z_.addCircle(x,y,34);pp(c,z_,'F2C45A',6)
        plaque(c,750,1500,620,130,(('BOY WITH PEAR',1.),('1642',.86)),48);m=lay(S);a=m[...,3:]/255;b=b*(1-a)+m[...,:3];b[185:1305,300:1200]=BOY;cv2.rectangle(b,(300,185),(1200,1305),(90,11,30),7);_i['fr']=b
    b=_i['fr'];M=np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]);return cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*np.float32([.90,.95,1.0])
def A12(t,i,d):   # boy with pear. then the date
    u=ez((t-.10)/1.5);z=1.5-.14*u+.05*t/d;im=framed(z,750,1255-625*u);w=np.exp(-((_x-_y*.5+500-t*900)/120)**2)*26;return np.clip(im+w[...,None],0,255)*MT.VG
def A13(t,i,d):   # same. same. same
    k=min(2,int(t/.83));u=t-k*.83;z=(1.75,2.5,2.7)[k]*(1.10-.10*over(u/.16)+.085*u/.83);cx,cy=((765,545),(700,330),(790,985))[k];im=framed(z,cx,cy);L=np.zeros((H,W,3),np.float32);b,_=cam(bgm('K',5),1.3,960,500);s=Scn(b,None,MU)
    Hp=1400*z;q=T['i'];yy=540+Hp*((1560/1400)-(cy-185)/1400)+0;xx=960-(cx-750)*z
    s.put(q,xx,yy,Hp,shadow=0,turn=-.12,tilt=1.2*math.sin(t*6),sway=.10*math.sin(t*6.5),mouth='smile',lid=(.72 if not .40<u<.52 or k else .0),look=(0,0),lh=(-.05,.44),rh=(.045,.525),rk='grip',fx=holdpear(q,(.045,.525),dy=.062));r=s.done();o=im.copy();o[:,W//2:]=r[:,W//2+0:][:, :W//2] if 0 else np.roll(r,0,1)[:,W//4:W//4+W//2];o[:,:W//2]=im[:,W//4:W//4+W//2];o[:,W//2-5:W//2+5]=(90,11,30);return o*MT.VG
def A14(t,i,d):   # twenty-six people
    if t<1.28:im,M=cam(cF(i//4),1.42-.10*t,900,650)
    else:u=t-1.28;im,M=cam(cFy(i//4),1.28+.30*over(min(1,u/.20))+.06*u,880,660,rot_=1.6*ring(u,18,6))
    return Scn(im,M,MU).done()
def A15(t,i,d):   # oz works it out
    z=1.02+.16*over(min(1,max(0,t-.74)/.18));b,M=cam(bgm('F',5),1.35*z,760,520);M=np.float32([[z,0,960-965*z],[0,z,540-470*z]]);s=Scn(b,M,MU);s.put(T['r'],330,1560,1330,shadow=0,hy=46-30*ez((t-.5)/.3),by=20,lid=.7,brow=.3,mouth='flat',tilt=2*math.sin(t*3),lh=(.072,.53),rh=(-.066,.50),lk='fist',rk='fist',blur=1.);s.put(T['t'],1610,1540,1270,shadow=0,hy=-58+36*ez((t-.35)/.3),by=-26,lid=.85,ang=5,mouth='flat',tilt=-4*ez(t/.8),rh=(-.01,.668),rtop=1,rk='fist',lh=(-.06,.50),blur=.8)
    p=act(t,[(0,0,dict(hy=-52,by=-10,tilt=0.,look=(-.2,.6),brow=.5,pitch=.08)),(.24,.15,dict(hy=40,look=(.2,0),pitch=0.)),(.50,.15,dict(hy=-50,look=(-.2,.6),pitch=.08)),(.76,.16,dict(hy=0,by=0,look=(0,0),brow=1.3,tilt=6.,pitch=0.))]);s.put(T['o'],965,1480,1290,shadow=0,mouth='dot' if t<.76 else (min(1.25,(t-.76)*6),1.15,-.1),lh=(-.12,.42),rh=(.12,.42) if t<.76 else (.215,.60),rk='relax' if t<.76 else 'open',ra=None if t<.76 else 30,sway=.3*ring(max(0,t-.76),12,4) if t>.76 else 0,**p);return s.done()
def A16(t,i,d):   # pear halfway
    im,M=cam(pbg(2.),1.75+.06*t/d,700,470);s=Scn(im,None,MU);s.put(T['i'],960,1520,1330,shadow=0,by=0,hy=(-34*ez((t-.16)/.12) if t<.44 else -34+70*ez((t-.44)/.14)),lid=1.,brow=.5,mouth=(.6,.9,0),lh=(-.09,.43),rh=(.045,.655),rk='grip',fx=holdpear(T['i'],(.045,.655),dy=.052));return s.done()
def A17(t,i,d):   # crunch. a good long think
    im,M=cam(pbg(2.),1.81+.10*ez(t/d),700,470);s=Scn(im,None,MU);b=t>.30;e=t-.30;h=act(t,[(0,0,dict(rh=(.045,.655),tilt=0.,look=(0,0),brow=.4,lid=1.,hy=0.,by=0.,pitch=0.)),(.14,.14,dict(rh=(.035,.700),tilt=3.)),(.44,.30,dict(rh=(.10,.53),tilt=-2.)),(1.05,.3,dict(hy=36,look=(.2,1.),brow=.9,tilt=7.,pitch=.10)),(1.75,.3,dict(hy=-38,look=(-.2,1.),tilt=-6.))]);ch=math.sin(t*19)
    s.put(T['i'],960,1520,1330,shadow=0,mouth=(1.1,1.1,0) if t<.30 else ((.10+.10*max(0,ch),.8+.2*ch,-.2) if t<2.2 else 'flat'),lh=(-.06,.44),rk='grip',fx=holdpear(T['i'],h['rh'],bite=b,dy=.052),**h)
    if 0<e<.35:
        r=np.random.default_rng(3);L=[(r.uniform(-1,1),r.uniform(.4,1.3),r.uniform(5,12)) for _ in range(9)];s.prop(lambda c:[fl(c,P_([(985+a*420*e-q,740-b_*520*e+1500*e*e),(985+a*420*e+q,742-b_*520*e+1500*e*e),(985+a*420*e,740-b_*520*e+1500*e*e+q)]),'F7F1CF',3) for a,b_,q in L])
    return s.done()
def A18(t,i,d):   # i don't see it
    im,M=cam(pbg(2.),1.91+.03*t,700,470);s=Scn(im,None,MU);p=act(t,[(0,0,dict(hy=-38,by=0,tilt=-6.,look=(-.2,1.),brow=.9,lid=1.,lh=(-.09,.43),lean=0)),(.06,.22,dict(hy=2,tilt=5.,look=(0,0),brow=.1,lid=.62,lh=(-.235,.55))),(.95,.25,dict(tilt=0.,lh=(-.20,.48)))]);s.put(T['i'],960,1520,1330,shadow=0,mouth=say('i2',.16,t,.1,'flat'),lk='open',la=150 if t>.06 else None,rh=(.10,.53),rk='grip',fx=holdpear(T['i'],(.10,.53),bite=1,dy=.052),**p);return s.done()
WQ=[]
def A19(t,i,d):   # oh well.  off they go
    im,M=cam(bgm('Q'),1.14+.06*t/d,980-90*t,600);s=Scn(im,M,MU);s.refl=.18;L=[(FIN,.9,.9,1.74),(4,1.55,1.5,1.3),(1,2.0,.9,1.34),(0,2.55,1.5,1.27),(2,-.1,1.6,1.33),(3,3.0,.8,1.31),(5,-.8,1.0,1.3),(8,3.5,1.6,1.3),(7,-1.5,1.7,1.26)];P_L=[]
    for j,(o,x,y,hh) in enumerate(L):
        xx=x-.95*t;X,Y,k=at('Q',xx,y);P_L.append(((xx-3.6)**2+(y+2.2)**2,j,o,X,Y,hh*k))
    for _,j,o,X,Y,H in sorted(P_L,reverse=True,key=lambda q:q[0]):
        p=stride(t*.95/1.3+.17*j,-1,0,.9);e=dict(mouth='flat') if j%3 else dict(mouth=(.4+.3*math.sin(t*15+j),1.,.3));e['hy']=(-56,-20,-62,-90,-50,30,-56,-58,-62)[j]+4*math.sin(t*4+j)
        if j==0:e=dict(hy=-40,mouth=(.5+.3*math.sin(t*15),1.,.3),lh=(-.17,.60),lk='point',la=168)
        if j==5:e.update(hy=170-120*ez((t-.3)/.4))
        p.update(e);s.put(Th(**(CLS[o] if isinstance(o,int) else o)),X,Y,H,**p)
    return s.done()
def book(c,x,y,k,r,t):
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);pp(c,rr(-150,-96,150,104,10),'7A2E5A',7);[fl(c,P_([(q*4,-84),(q*138,-90),(q*138,84),(q*4,92)]),'F8F1DC',5) for q in(-1,1)];[c.drawLine(q*22,-58+26*j,q*(118-16*(j%3)),-60+26*j,skia.Paint(AntiAlias=True,Color=C('6A5A9A',.8),StrokeWidth=4)) for q in(-1,1) for j in range(5) if q<0 or j<t*4];c.restore()
def A20(t,i,d):   # not everybody
    b,M=cam(bgm('F',4),1.5,1150,520);s=Scn(b,None,MU);p=act(t,[(0,0,dict(hy=-58,by=-8,tilt=-2.,look=(-.2,0),lid=.9,brow=.1,ang=4,pitch=0.)),(.26,.20,dict(hy=56,look=(.2,.9),tilt=4.,pitch=.08)),(.66,.20,dict(hy=-54,look=(-.2,0),tilt=-3.,lid=.62,ang=9,pitch=0.)),(1.10,.25,dict(hy=4,look=(.05,-1.),tilt=3.,lid=.55,pitch=-.06))]);w=math.sin(t*34) if t>1.25 else 0
    s.put(T['t'],960+20*t,1500,1290,shadow=0,mouth='flat' if t<1.1 else 'smirk',lh=(-.10,.44),rh=(.10+.006*w,.50+.006*w),rk='grip',lk='grip',sway=.12*math.sin(t*3),fx=lambda c,P:(book(c,*(lambda o:(o[0]-40,o[1]-18))(handpt(P,(-.01,.44))),.0009*P.k,-4,max(0,t-1.1)),pen(c,*handpt(P,(.10+.006*w,.50+.006*w)),.0009*P.k),P.hand(V(-.145,.435),(.5,.86),'grip',-1,1.),P.hand(V(.10+.006*w,.50+.006*w),(-.7,.3),'grip',1,1.)),**p)
    if .78<t<1.0:u=(t-.78)/.22;s.prop(lambda c:c.drawPath(star(1095,445,70*math.sin(math.pi*u)),skia.Paint(AntiAlias=True,Color=C('FFFFFF',.95))))
    return s.done()
def star(x,y,r):return P_([(x+(r if i%2==0 else r*.16)*math.cos(i*math.pi/4),y+(r if i%2==0 else r*.16)*math.sin(i*math.pi/4)) for i in range(8)])
def pen(c,x,y,k):c.save();c.translate(x,y);c.scale(k,k);c.rotate(38);fl(c,P_([(-9,-90),(9,-90),(9,40),(0,66),(-9,40)]),'2F8AB8',5);c.restore()
def A21(t,i,d):   # you look sixteen
    z=1.0+.50*ez(t/d)**1.15;im,M=cam(pbg(.6),z,760,500);s=Scn(im,M,MU);p=act(t,[(0,0,dict(hy=-62,by=-10,tilt=-3.,look=(-.2,0),lid=.9,brow=.2)),(.16,.40,dict(hy=0,by=0,tilt=2.,look=(0,-.05))),(1.20,.30,dict(tilt=-5.,lid=.58,brow=.15,look=(0,0)))]);s.put(T['i'],640,1640,1180,shadow=0,mouth='flat' if t<1.25 else 'smirk',lh=(-.05,.45),rh=(.09,.545),rk='grip',fx=holdpear(T['i'],(.09,.545),bite=1),sway=.04*math.sin(t*3),**p);return s.done()
if __name__=='__main__':render_main(globals(),ORDER)
