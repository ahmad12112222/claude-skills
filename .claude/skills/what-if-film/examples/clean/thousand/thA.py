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
def busy(j,w,tx):sg=1 if tx<1100 else -1;return dict(turn=.30*sg,look=(.5*sg,.5),mouth='smile' if j%3 else (.5+.3*w,.9,.4),brow=.15)
def gasp(j,w,tx):sg=1 if tx<1050 else -1;return dict(turn=.22*sg,look=(.45*sg,-.1),mouth='dot' if j%2 else (.55,.7,0),brow=1.,**(dict(lh=(-.05,.63),rh=(.06,.62)) if j%3==1 else {}))
WA=[(0,-2.5,2.7),(3,-1.75,3.05),(1,-1.05,2.75),(6,-.35,3.1),(4,.30,2.85),(5,2.35,2.55),(8,3.0,2.9),(2,3.55,2.3),(9,2.75,1.9),(11,4.2,2.75),(FIN,2.0,3.15)]
cA=crowd_('A',lambda:bgm('A'),CAMS['A'],WA,busy);cAg=crowd_('Ag',lambda:bgm('A'),CAMS['A'],WA,gasp)
def A1(t,i,d):   # in with everybody, and somebody behind you
    im,M=cam(cA(i//4),1.08+.10*t/d,900+40*t,600);s=Scn(im,M,MU);s.refl=.16;u=t*1.02;cm=CAMS['A']
    def w(n,x0,y0,H,v,**k):x,y=x0+v*t,y0+.16*t;p=gait(v*t/H+.10*(n=='r'),1,0,arm=.8);p.update(k);X,Y,q=at('A',x,y);return X,Y,H*q,p
    X,Y,H,p=w('r',-2.62,-.95,1.34,1.50,mouth='grin',lid=.62,ang=9,look=(.6,0),rh=(.16,.56+.10*min(1,t/d)),rk='open');s.put(T['r'],X,Y,H,**p)
    X,Y,H,p=w('i',-1.10,-.75,1.28,.95,mouth='smile',look=(.3,-.4),lid=.8,rh=(.19,.585),rk='grip',re=-1);s.put(T['i'],X,Y,H,fx=holdpear(T['i'],(.19,.585)),**p)
    s.put(Th(**CLS[7]),150-34*t,1500,1300,back=1,turn=.3,shadow=0,tilt=2*math.sin(t*3),lh=(-.17,.38),rh=(.18,.40),blur=1.6);return s.done()
def A2(t,i,d):   # oops
    h=.40;e=t-h;sk=0 if e<0 else 17*math.exp(-e*9);im,M=cam(bgm('K'),1.10+.06*ez(t/d)+(.05*over(e/.15) if e>0 else 0),960,540,sk*math.sin(e*71),sk*math.cos(e*63)*.7);s=Scn(im,M,MU)
    q=act(t,[(0,0,dict(turn=.35,lean=-6,tilt=-4.,look=(.7,0),lid=.6,brow=.1,hx=-.02,rh=(.10,.56),lh=(-.12,.46),ang=9)),(h-.14,.13,dict(lean=14,tilt=8.,rh=(.235,.585),hx=.03)),(h+.26,.35,dict(lean=2,tilt=-3.,rh=(.16,.46)))])
    p=act(t,[(0,0,dict(turn=.45,lean=2,tilt=2.,look=(.6,-.2),lid=.85,brow=.1,rh=(.13,.55),lh=(-.10,.44),hx=0.)),(h,.13,dict(lean=24,tilt=-16.,look=(.7,.4),lid=1.,brow=1.2,rh=(.27,.60),lh=(-.25,.66),hx=.10))]);X=1030 if e<0 else 1030+430*ez(e/.55)
    s.put(T['i'],X,1290,1180,shadow=0,mouth='smile' if e<0 else (.9,.8,-.1),rk='grip',lk='relax' if e<0 else 'open',sway=0 if e<0 else -.5*ring(e,12,3),cord=0 if e<0 else -.03*ring(e,14,4),fx=holdpear(T['i'],p['rh']),**p)
    s.put(T['r'],640+20*t,1300,1230,shadow=0,mouth='grin' if t<.75 else 'smirk',rk='open',ra=8,**q);return s.done()
WV=[(4,.72,3.0),(8,3.05,2.6),(5,3.85,2.9),(3,.10,2.7),(0,-.35,3.2)]
cV=crowd_('V',lambda:bgm('V'),CAMS['V'],WV,busy);cVg=crowd_('Vg',lambda:bgm('V'),CAMS['V'],WV,gasp)
VX,VY,VK=at('V',1.35,1.02,.985)
def A3(t,i,d):   # it rocks. it thinks about it. it goes
    im,M=cam((cV if t<.18 else cVg)(i//4),1.05+.13*ez(t/d),VX+10,500,4*math.exp(-t*6)*math.sin(t*60));s=Scn(im,M,MU);k=VK*.50/254
    if t<.72:r=9*math.sin(t*17)*(.5+t*.9);px=42*k*(1 if r>0 else -1);x,y=VX+px-px*math.cos(math.radians(r)),VY-abs(px*math.sin(math.radians(r)));X=x
    else:u=(t-.72)/(d-.72);r=12+92*u**1.7;X=VX+42*k+150*u**1.3;y=VY+10+520*u**2.1
    s.prop(lambda c:vase(c,X,y,k,r,5.5));x0=-130+250*over(min(1,t/.16))-240*ez(max(0,t-.30)/.5)
    s.put(T['i'],x0+40,1560,1250,shadow=0,turn=.5,lean=20-30*ez(max(0,t-.2)/.5),tilt=-8,mouth=(.8,.8,-.1),brow=1.2,look=(.9,0),rh=(.22,.64),rk='open',lh=(-.12,.5));return s.done()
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
    for (x,y,o) in((-.55,2.9,0),(.10,2.5,8),(4.4,2.3,4),(5.0,1.7,1)):X,Y,k=at('L',x,y);s.put(Th(**CLS[o]),X,Y,1.28*k,turn=-.2,mouth='dot',brow=1.,look=(-.4,-.6),**CLP)
    y=(-260+1120*(t/h)**2) if e<0 else 860-26*math.exp(-e*7)*abs(math.cos(e*13));r=(150-118*t/h) if e<0 else 32-22*ez(e/.4)
    s.prop(lambda c:(c.drawOval(skia.Rect(870-130*min(1,t/h),925,870+150*min(1,t/h),965),skia.Paint(Color=C('20104A',.45*min(1,t/h)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)))))
    u=ez(max(0,t-.14)/(h-.14)) if e<0 else 1.;tx,ty=870-118,y-236;bx,by=-330+(tx+330)*u,(620 if e<0 else ty)+((ty-620)*u if e<0 else 0)
    s.prop(lambda c:(vase(c,870,y,1.50,r,6.5),arm_(c,(bx-1000,by-250),(bx,by),150,'D9203E',16,'grip' if e>-.05 else 'open',1.50) if t>.14 else 0))
    return s.done()
def hand_over(c,x,y,ang,z):P=T['i'];P.c=c;P.k=1000;P._lw=7;P.org=V(0,0);c.save();c.translate(x,y);P.hand(V(0,0),(math.cos(math.radians(ang)),math.sin(math.radians(ang))),'grip',1,z*.8);c.restore()
def A7(t,i,d):   # back where it goes
    im,M=cam(cVg(i//4),1.10+.04*t/d,VX-60,500);s=Scn(im,M,MU);k=VK*.50/254;u=ez(t/.34);y=VY-150*(1-u);e=t-.34;r=-7*(1-u)+(3.5*ring(e,26,8) if e>0 else 0);hy=y-165*k*1.
    X=VX-405;g=t<.50;a=0 if g else ez((t-.50)/.22);hx,hy=VX-64*k-120*a,y-84*k+110*a;q=((hx-X)/1200,(1520-hy)/1200)
    s.put(T['i'],X,1520,1200,shadow=0,turn=.32,tilt=4,lid=.70,brow=.1,look=(.8,0),mouth='flat',lh=(-.10,.44),rh=q,rtop=1,re=-1,rk='grip' if g else 'relax',fx=lambda c,P:(vase(c,VX,y,k,r,5.5),P.hand(V(*q),(.85,.25),'grip',1,1.1) if g else 0))
    return s.done()
def A8(t,i,d):   # sorry
    im,M=cam(bgm('K',1.5),1.18+.05*ez(t/d),1040,520);s=Scn(im,M,MU);p=act(t,[(0,0,dict(turn=-.30,tilt=3.,look=(-.7,.1),lid=.8,brow=.1,lh=(-.05,.46),lean=0)),(.10,.30,dict(tilt=-3.)),(.80,.20,dict(tilt=7.,lid=.55,look=(-.7,0),lean=3)),(1.35,.3,dict(tilt=1.,lid=.7))])
    s.put(T['i'],1120,1400,1240,shadow=0,mouth=say('i1',.86,t,.1,'flat'),rh=(.09,.545),rk='grip',fx=holdpear(T['i'],(.09,.545)),sway=.05*math.sin(t*4),**p);s.put(T['r'],330,1620,1480,shadow=0,back=1,turn=.3,tilt=2*math.sin(t*2.4)-2,lh=(-.16,.40),rh=(.17,.42),blur=.8);return s.done()
def A9(t,i,d):   # and that would be the end of it
    im,M=cam(cAg(i//4),1.12+.05*t/d,960,560);s=Scn(im,M,MU);s.refl=.16;p=gait(.02+t*.62,-1,0,arm=.7);p.update(mouth='smile',lid='happy' if .25<t<1.0 else .7,tilt=3*math.sin(t*8.5),lh=(-.17,.57),lk='grip',le=1);X,Y,k=at('A',.55-.78*t,-.05-.08*t);H=1.28*k
    x,y,q=at('A',1.35,1.05,.985);s.prop(lambda c:vase(c,x,y,q*.50/254,0,4.5));s.put(T['i'],X,Y,H,fx=holdpear(T['i'],(-.17,.57),(.25,.97),flip=-1),**p)
    X,Y,k=at('A',1.95,.15);s.put(T['r'],X,Y,1.34*k,turn=-.35,mouth='dot',brow=1.1,look=(.5,.9),lh=(-.05,.46),rh=(.05,.45),tilt=-5);return s.done()
WF=[(OZ,-1.35,.95),(TIL,-.45,.55),(RUP,-2.25,1.15),(1,-2.9,.35),(0,-1.9,.10),(4,-1.05,-.15),(7,-.15,-.35),(3,-3.5,-.5),(6,-2.55,-.75),(8,-1.55,-.95),(5,-.6,-1.15),(2,.25,-1.4),(9,-3.2,-1.6),(11,-2.1,-1.8),(10,-1.0,-2.0),(FIN,-3.9,1.0)]
def up_(j,w,tx):return dict(turn=.12*(1 if tx<960 else -1),look=(.25*(1 if tx<960 else -1),1.15),pitch=.10,brow=.9,mouth='dot' if j%2 else (.6+.1*w,.75,0),**(dict(rh=(.06,.63)) if j%5==3 else {}))
def you_(j,w,tx):return dict(turn=.10*(1 if tx<960 else -1),look=(.15*(1 if tx<960 else -1),-.35),pitch=-.03,brow=.55,ang=-3,mouth='flat' if j%3 else 'dot',lid=1. if j%2 else .82)
cF=crowd_('F',lambda:bgm('F',.6),CAMS['F'],WF,up_);cFy=crowd_('Fy',lambda:bgm('F',.6),CAMS['F'],WF,you_)
def A10(t,i,d):im,M=cam(cF(i//4),1.20+.34*ez(t/d),960-110*ez(t/d),640,rot_=-1.5+3*t/d);return Scn(im,M,MU).done()
def pbg(b=0):return bgm('P',b,1.16)
def A11(t,i,d):   # that one
    z=1.0+.24*ez(t/d);im,M=cam(pbg(),z,900,470);s=Scn(im,M,MU);p=act(t,[(0,0,dict(turn=.0,tilt=0.,look=(0,-.1),lid=.8,brow=.1)),(.45,.25,dict(look=(-.8,.2),lid=1.)),(1.0,.4,dict(look=(.2,1.1),tilt=5.,brow=.9,turn=.25))]);
    s.put(T['i'],500,1690,1130,shadow=0,mouth='flat' if t<1.1 else 'dot',lh=(-.05,.45),rh=(.09,.545),rk='grip',fx=holdpear(T['i'],(.09,.545)),**p);o=s.done()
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
    z=1.02+.16*over(min(1,max(0,t-.74)/.18));b,M=cam(bgm('F',5),1.35*z,760,520);M=np.float32([[z,0,960-965*z],[0,z,540-470*z]]);s=Scn(b,M,MU);s.put(T['r'],330,1560,1290,shadow=0,turn=.25,lid=.7,brow=.3,look=(.5,0),mouth='flat',tilt=2*math.sin(t*3),blur=1.2,**CLP);s.put(T['t'],1600,1540,1230,shadow=0,turn=-.25,lid=.8,ang=5,look=(-.5,0),mouth='flat',tilt=-4*ez(t/.8),blur=1.,**CLP)
    p=act(t,[(0,0,dict(turn=.05,tilt=0.,look=(-.9,.5),brow=.5)),(.26,.10,dict(look=(.9,.2))),(.52,.10,dict(look=(-.9,.5))),(.76,.16,dict(look=(0,0),brow=1.3,tilt=6.))]);s.put(T['o'],965,1480,1290,shadow=0,mouth='dot' if t<.76 else (min(1.25,(t-.76)*6),1.15,-.1),lh=(-.05,.45),rh=(.10,.60) if t<.76 else (.16,.55),sway=.3*ring(max(0,t-.76),12,4) if t>.76 else 0,**p);return s.done()
def A16(t,i,d):   # pear halfway
    im,M=cam(pbg(2.),1.75+.06*t/d,700,470);s=Scn(im,None,MU);s.put(T['i'],960,1520,1330,shadow=0,turn=0,lid=1.,brow=.5,look=((-.9 if .18<t<.45 else .9 if t>=.45 else 0),0),mouth=(.6,.9,0),lh=(-.06,.44),rh=(.045,.655),rk='grip',fx=holdpear(T['i'],(.045,.655),dy=.052));return s.done()
def A17(t,i,d):   # crunch. a good long think
    im,M=cam(pbg(2.),1.81+.10*ez(t/d),700,470);s=Scn(im,None,MU);b=t>.30;e=t-.30;h=act(t,[(0,0,dict(rh=(.045,.655),tilt=0.,look=(0,0),brow=.4,lid=1.)),(.14,.14,dict(rh=(.035,.700),tilt=3.)),(.44,.30,dict(rh=(.10,.53),tilt=-2.)),(1.15,.3,dict(look=(.5,1.1),brow=.9,tilt=7.)),(1.85,.3,dict(look=(-.5,1.1),tilt=-6.))]);ch=math.sin(t*19)
    s.put(T['i'],960,1520,1330,shadow=0,turn=0,mouth=(1.1,1.1,0) if t<.30 else ((.10+.10*max(0,ch),.8+.2*ch,-.2) if t<2.2 else 'flat'),lh=(-.06,.44),rk='grip',fx=holdpear(T['i'],h['rh'],bite=b,dy=.052),**h)
    if 0<e<.35:
        r=np.random.default_rng(3);L=[(r.uniform(-1,1),r.uniform(.4,1.3),r.uniform(5,12)) for _ in range(9)];s.prop(lambda c:[fl(c,P_([(985+a*420*e-q,740-b_*520*e+1500*e*e),(985+a*420*e+q,742-b_*520*e+1500*e*e),(985+a*420*e,740-b_*520*e+1500*e*e+q)]),'F7F1CF',3) for a,b_,q in L])
    return s.done()
def A18(t,i,d):   # i don't see it
    im,M=cam(pbg(2.),1.91+.03*t,700,470);s=Scn(im,None,MU);p=act(t,[(0,0,dict(tilt=-6.,look=(-.5,1.1),brow=.9,lid=1.,lh=(-.06,.44),lean=0)),(.06,.22,dict(tilt=5.,look=(0,0),brow=.1,lid=.62,lh=(-.235,.55))),(.95,.25,dict(tilt=0.,lh=(-.20,.48)))]);s.put(T['i'],960,1520,1330,shadow=0,turn=0,mouth=say('i2',.16,t,.1,'flat'),lk='open',la=150 if t>.06 else None,rh=(.10,.53),rk='grip',fx=holdpear(T['i'],(.10,.53),bite=1,dy=.052),**p);return s.done()
WQ=[(OZ,.35,1.5),(RUP,-.9,1.1),(1,-1.5,1.9),(0,-.4,2.3),(4,-2.2,1.2),(7,-2.8,2.2),(3,-3.5,1.5),(6,-4.1,2.5),(8,-4.6,1.3)]
def shr(j,w,tx):return dict(turn=.45*(-1 if j%2 else 1),look=(.6*(-1 if j%2 else 1),0),mouth='flat' if j%2 else (.5+.3*w,.9,.3),brow=.5,tilt=6*(-1)**j,**(dict(lh=(-.20,.52+.02*w),rh=(.20,.52+.02*w),lk='open',rk='open',la=150,ra=30) if j%2==0 else {}))
cQ=crowd_('Q',lambda:bgm('Q'),CAMS['Q'],WQ,shr)
def A19(t,i,d):   # oh well
    im,M=cam(cQ(i//4),1.18+.07*t/d,760+150*t,600);s=Scn(im,M,MU);s.refl=.16;p=gait(t*.60,-1,0,arm=.9);p.update(mouth=(.5+.3*math.sin(t*15),1.,.3),look=(-.6,0));X,Y,k=at('Q',1.6-.75*t,.35);s.put(T['f'],X,Y,1.76*k,**p);return s.done()
def book(c,x,y,k,r,t):
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);pp(c,rr(-150,-96,150,104,10),'7A2E5A',7);[fl(c,P_([(q*4,-84),(q*138,-90),(q*138,84),(q*4,92)]),'F8F1DC',5) for q in(-1,1)];[c.drawLine(q*22,-58+26*j,q*(118-16*(j%3)),-60+26*j,skia.Paint(AntiAlias=True,Color=C('6A5A9A',.8),StrokeWidth=4)) for q in(-1,1) for j in range(5) if q<0 or j<t*4];c.restore()
def A20(t,i,d):   # not everybody
    b,M=cam(bgm('F',4),1.5,1150,520);s=Scn(b,None,MU);p=act(t,[(0,0,dict(turn=-.30,tilt=-2.,look=(-.6,0),lid=.9,brow=.1,ang=4)),(.28,.16,dict(look=(.3,1.1),turn=.1,tilt=4.)),(.66,.16,dict(look=(-.7,0),turn=-.25,tilt=-3.,lid=.62,ang=9)),(1.10,.25,dict(look=(.05,-1.),tilt=3.,turn=-.05,lid=.55))]);w=math.sin(t*34) if t>1.25 else 0
    s.put(T['t'],960+20*t,1500,1290,shadow=0,mouth='flat' if t<1.1 else 'smirk',lh=(-.10,.44),rh=(.10+.006*w,.50+.006*w),rk='grip',lk='grip',sway=.12*math.sin(t*3),fx=lambda c,P:(book(c,*(lambda o:(o[0]-40,o[1]-18))(handpt(P,(-.01,.44))),.0009*P.k,-4,max(0,t-1.1)),pen(c,*handpt(P,(.10+.006*w,.50+.006*w)),.0009*P.k),P.hand(V(-.145,.435),(.5,.86),'grip',-1,1.),P.hand(V(.10+.006*w,.50+.006*w),(-.7,.3),'grip',1,1.)),**p)
    if .78<t<1.0:u=(t-.78)/.22;s.prop(lambda c:c.drawPath(star(1095,445,70*math.sin(math.pi*u)),skia.Paint(AntiAlias=True,Color=C('FFFFFF',.95))))
    return s.done()
def star(x,y,r):return P_([(x+(r if i%2==0 else r*.16)*math.cos(i*math.pi/4),y+(r if i%2==0 else r*.16)*math.sin(i*math.pi/4)) for i in range(8)])
def pen(c,x,y,k):c.save();c.translate(x,y);c.scale(k,k);c.rotate(38);fl(c,P_([(-9,-90),(9,-90),(9,40),(0,66),(-9,40)]),'2F8AB8',5);c.restore()
def A21(t,i,d):   # you look sixteen
    z=1.0+.50*ez(t/d)**1.15;im,M=cam(pbg(.6),z,760,500);s=Scn(im,M,MU);p=act(t,[(0,0,dict(turn=-.35,tilt=-3.,look=(-.8,0),lid=.9,brow=.2)),(.16,.34,dict(turn=-.05,tilt=2.,look=(0,-.05))),(1.20,.30,dict(tilt=-5.,lid=.58,brow=.15,look=(0,0)))]);s.put(T['i'],640,1640,1180,shadow=0,mouth='flat' if t<1.25 else 'smirk',lh=(-.05,.45),rh=(.09,.545),rk='grip',fx=holdpear(T['i'],(.09,.545),bite=1),sway=.04*math.sin(t*3),**p);return s.done()
if __name__=='__main__':render_main(globals(),ORDER)
