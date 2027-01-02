"""Scene three: first day.   thC.py - shot:frame.. | seg shot,.. """
from thA import *
from thA import _i,_cr,_x,_y
import thA,thB
from thB import smp
ORDER=[('C1',1.55),('C2',1.60),('C3',2.50),('C4',1.45),('C5',2.55),('C6',1.40),('C7',1.40),('C8',1.84),('C9',.66),('C10',.74),('C11',1.05),('C12',2.10),('C13',1.45),('C14',1.95),('C15',2.05),('C16',2.20),('C17',1.65),('C18',1.75),('C19',1.30),('C20',1.40),('C21',1.00),('C22',.64),('C23',1.85),('C24',2.35),('C25',1.40),('C26',1.75),('C27',1.25),('C28',1.25),('C29',1.35),('C30',1.65),('C31',1.25),('C32',2.45),('C33',2.40),('C34',1.55),('C35',1.65),('C36',2.25),('C37',1.50),('C38',1.95),('C39',1.75),('C40',1.00),('C41',2.20),('C42',1.80),('C43',1.30),('C44',1.55),('C45',2.70)]
VO=[('q1','C1',.12),('q2','C2',.03),('q3','C3',.16),('q4','C4',.14),('q5','C5',.03),('q6','C6',.04),('q7','C8',.03),('q8','C9',.06),('q9','C10',.06),('q10','C11',.08),('q11','C12',.05),('q12','C13',.04),('q13','C14',.10),('q14','C15',.05),('q15','C16',.02),('q16','C17',.06),('q17','C18',.08),('q18','C19',.08),('q19','C20',.05),('q20','C21',.12),('q21','C23',.42),('q22','C24',.03),('q23','C25',.04),('q24','C26',.06),('q25','C27',.22),('q26','C28',.08),('q27','C29',.04),('q28','C31',.06),('q29','C32',.06),('q30','C33',.03),('q31','C34',.04),('q32','C36',.04),('q33','C37',.14),('q34','C38',.04),('q35','C40',.08),('q36','C41',.02),('q37','C42',.03),('q38','C43',.05),('q39','C44',.34)]
K3=dict(FA=dict(e=(1.4,-15.5,1.55),g=(-.1,4.5,3.05),ln=27),FB=dict(e=(-1.9,4.2,1.35),g=(.35,14.5,2.35),ln=30),HA=dict(e=(1.25,-4.3,1.45),g=(-.55,3.2,1.20),ln=25),HS=dict(e=(.75,-1.65,1.18),g=(-2.1,-.35,1.10),ln=29),HH=dict(e=(-1.25,-.72,1.10),g=(-2.2,-.60,1.04),ln=40),HB=dict(e=(-1.5,-3.4,1.32),g=(1.2,3.5,1.30),ln=30),HW=dict(e=(1.35,-1.2,1.30),g=(-1.9,1.7,1.45),ln=38),
 OA=dict(e=(-1.35,-2.75,1.52),g=(.35,1.9,1.22),ln=27),OS=dict(e=(.35,-1.25,1.50),g=(-.30,2.6,1.52),ln=33),OK=dict(e=(.9,2.5,1.45),g=(-.9,-2.6,1.30),ln=30),OT=dict(e=(.30,-.30,1.75),g=(-.02,.62,1.08),ln=34),CA=dict(e=(-4.6,-4.1,1.60),g=(.6,2.3,1.20),ln=26),CC=dict(e=(1.9,.15,1.45),g=(-.9,3.3,1.32),ln=30),CS=dict(e=(-.1,.60,1.42),g=(0,3.6,1.48),ln=34),CK=dict(e=(.5,3.9,1.50),g=(-.6,-1.8,1.15),ln=27),CT=dict(e=(-1.9,-2.1,1.25),g=(1.6,2.9,1.25),ln=36))
p3=lambda k,x,y,z=0:proj(x,y,z,**K3[k]);
def s3(k,b=0,g=1.,sa=1.06):   # the painting; and if the first stone is in it, the handprint goes in the stone
    q=('s3',k,b,g,sa)
    if q not in _i:
        f=f'{BL}s3/{k}.png';m=plate(f if os.path.exists(f) else next(q_ for q_ in(f'{BL}{d}/{k[1]}.png' for d in(('sz2','sz5') if k[0]=='O' else ('sz3','sz6'))) if os.path.exists(q_)) ,0,g,sa)
        if k in('HA','HS','HH'):m=printed(m,k)
        _i[q]=cv2.GaussianBlur(m,(0,0),b) if b else m
    return _i[q].copy()
def printed(m,k):   # pressed into wet stone: dark inside, a shadow under the top edge, light along the bottom one
    N=900;u=230;S=skia.Surface(N,N);c=S.getCanvas();c.clear(0);bent(c,N*.46,N*.60,u,0,1,skin='FFFFFF',lw=0);a=(S.toarray(colorType=skia.kBGRA_8888_ColorType)[...,3]/255.).astype(np.float32);a=cv2.GaussianBlur(a,(0,0),2.5)
    P=[(y,z) for y,z in((-1,-1),(1,-1),(1,1),(-1,1))];r=.088/(.86*u)*N/2;src=np.float32([[0,N],[N,N],[N,0],[0,0]]);o=((N*.5-N*.46)*r*2/N,(N*.60-N*.5)*r*2/N);dst=np.float32([proj(-2.148,-.60+o[0]+y*r,1.02+o[1]+z*r,**K3[k])[:2] for y,z in P]);M=cv2.getPerspectiveTransform(src,dst);w=lambda z:cv2.warpPerspective(z,M,(W,H),flags=cv2.INTER_AREA)[...,None]
    sh=cv2.GaussianBlur(1-np.roll(a,(26,20),(0,1)),(0,0),12)*a;hi=np.clip(np.roll(a,(9,7),(0,1))-a,0,1);ed=np.clip(a-cv2.erode(a,np.ones((9,9))),0,1);A,B,C_,D=w(a),w(sh),w(hi),w(ed)
    m=m*(1-.44*A)*(1-.42*B);m=m*(1-.45*D)+np.float32([60,26,44])*.45*D;return np.clip(m+C_*58,0,255)
DAY=(.955,.975,1.);WARM=(.93,.965,1.)
SEC=Th(age='woman',hair='bob',hairc='8A5AB0',eye='3A6A8A',top='cardi',topc='2F9A94',under='FBF2DC',legc='4A3A5A',shoe=('7A2E3A',)*2,glasses=1,gc='C8343E',lash=1,bc='5A3A7A')
BEL=Th(age='woman',hair='bun',hairc='E4DEEC',eye='4A7AB0',top='jumper',topc='6FB4D8',legc='5A5484',shoe=('FBF7FF',)*2,lash=1,bc='9A90A8',wide=1.16,rosy=1)
DOT=Th(age='woman',hair='bun',hairc='E8963A',eye='4A7AB0',top='jumper',topc='E88AA4',legc='5A5484',shoe=('FBF7FF',)*2,lash=1,bc='A0581E',rosy=1)
IB=Th(**dict(INKU,bag='3E6AB8'));I,OZP,TI,RU,FI=T['i'],T['o'],T['t'],T['r'],T['f'];PK=dict(lh=(-.058,.440),rh=(.058,.440),lk='fist',rk='fist')
def pocket(c,P):q=[(-.088,.384),(-.064,.506),(.064,.506),(.088,.384)];fl(c,P_([(P.P(V(*v)).x(),P.P(V(*v)).y()) for v in q]),mix('D9203E','14062A',.12),P.lw)
def apron(name,badge=1,kid=0):   # a pinny, a white cap, and a badge with a name on it
    def f(c,P):
        o=lambda x,y:P.P(P.tr(V(P.barrel(x,0,.104)[0],y)));L=[o(-.55,.66),o(.55,.66),o(.62,.52),o(.98,.50),o(1.02,.34),o(-1.02,.34),o(-.98,.50),o(-.62,.52)];fl(c,P_([(q.x(),q.y()) for q in L]),'FBF7F0',P.lw);a,b=o(-.95,.505),o(.95,.505);c.drawLine(a.x(),a.y(),b.x(),b.y(),skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=P.lw*.8))
        if badge:
            q=o(.28,.615);w=P.k*.036;c.save();c.translate(q.x(),q.y());c.rotate(-4);fl(c,rr(-w,-w*.42,w,w*.42,w*.12),'F6D04A',P.lw*.7);F=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),w*.52);F.setSize(min(w*.52,w*.52*1.64*w/F.measureText(name)));c.drawString(name,-F.measureText(name)/2,w*.15,F,skia.Paint(AntiAlias=True,Color=C('3A1E5A')));c.restore()
        R=P.a['R']*P.k;h=lambda x,y:P.P(P.h(x,y));L=[h(-.62,.70),h(-.70,1.06),h(-.34,1.30),h(.10,1.34),h(.52,1.22),h(.70,.98),h(.62,.70),h(0,.84)];z=skia.Path();z.moveTo(L[0]);z.cubicTo(h(-.95,1.05),h(-.55,1.45),h(0,1.34));z.cubicTo(h(.55,1.45),h(.95,1.05),L[6]);z.quadTo(h(0,.96),L[0]);z.close()
        if abs(P.hy)<75:fl(c,z,'FFFFFF',P.lw);[c.drawLine(*h(x,.92+.03*(1-abs(x))),*h(x*1.12,1.12),skia.Paint(AntiAlias=True,Color=C('B8B0D0'),StrokeWidth=P.lw*.6)) for x in(-.3,0,.3)]
    return f
def front(s,bg,poly,grow=0):   # a counter in the picture goes back over the legs of whoever is behind it
    M=np.vstack([s.M,[0,0,1]]);P=(np.c_[np.float32(poly),np.ones(len(poly))]@M.T)[:,:2];m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[P.round().astype(np.int32)],1.,cv2.LINE_AA);m=cv2.GaussianBlur(m,(0,0),.9)[...,None];s.im=s.im*(1-m)+bg*m
def big(c,a,b,w,col,ang,kind,z=3.,flip=1,lw=11,skin=None):   # one enormous arm
    P=I if skin is None else Th(**dict(INKU,skin=skin));P.c=c;P.k=1000;P._lw=lw;a,b=V(*a),V(*b);d=(b-a)/np.linalg.norm(b-a);n=V(-d[1],d[0]);st=skia.Path();st.moveTo(*a);st.lineTo(*b)
    for W_,cl in((w+2*lw,LN_),(w,mix(col,'2A0630',.10))):c.drawPath(st,skia.Paint(AntiAlias=True,Color=C(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=W_,StrokeCap=skia.Paint.kButt_Cap))
    q0,q1=a+n*w*-.22,b+n*w*-.22-d*w*.5;c.drawLine(*map(float,(*q0,*q1)),skia.Paint(AntiAlias=True,Color=C(mix(col,'FFFFFF',.6),.4),StrokeWidth=w*.18,StrokeCap=skia.Paint.kRound_Cap));z_=P_([b-d*w*.34+n*w*.58,b+n*w*.52,b-n*w*.52,b-d*w*.34-n*w*.58]);fl(c,z_,mix(col,'1A0440',.24),lw)
    c.save();c.translate(float(b[0]+d[0]*w*.16),float(b[1]+d[1]*w*.16));P.org=V(0,0);P.hand(V(0,0),(math.cos(math.radians(ang)),math.sin(math.radians(ang))),kind,flip,z);c.restore()
def bent(c,x,y,k,r,pinky=1,skin='F6EEF8',lw=11):   # his hand, held up, little finger and all
    c.save();c.translate(x,y);c.rotate(r);F=[([(-.44,-.3),(-.64,-1.45)],.46),([(-.06,-.3),(-.10,-1.72)],.47),([(.33,-.3),(.42,-1.55)],.46),([(.66,-.2),(.86,-.80),(1.38,-1.12)] if pinky else [(.66,-.2),(.98,-1.15)],.42),([(-.5,.25),(-1.30,-.30)],.50)]
    for e,cl in((2*lw/k,LN_),(0,skin)):
        q=skia.Paint(AntiAlias=True,Color=C(cl),Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
        for L,w in F:
            z=skia.Path();z.moveTo(L[0][0]*k,L[0][1]*k);[z.lineTo(a*k,b*k) for a,b in L[1:]];q.setStrokeWidth((w+e)*k);c.drawPath(z,q)
        c.drawOval(skia.Rect((-.86-e/2)*k,(-.80-e/2)*k,(.86+e/2)*k,(.86+e/2)*k),skia.Paint(AntiAlias=True,Color=C(cl)))
    for x0,x1 in((-.27,-.33),(.13,.14),(.50,.58)):c.drawLine(x0*k,-.62*k,x1*k,-.98*k,skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=lw*.8,StrokeCap=skia.Paint.kRound_Cap))
    c.restore()
def chips(c,x,y,k,n=9,sd=1,steam=None):
    r=np.random.default_rng(sd)
    for j in range(n):a,b=r.uniform(-46,46)*k,-r.uniform(0,26)*k*(1-abs(j/n-.5));c.save();c.translate(x+a,y+b);c.rotate(r.uniform(-60,60));fl(c,rr(-26*k,-6.5*k,26*k,6.5*k,3*k),('F6CE5A','F2BE44','FADC7A')[j%3],max(2.5,4*k));c.restore()
def trayd(c,x,y,k,col='D8443A',sd=1,full=1,r=0):   # a tray, a plate, a heap of chips, a cup
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,rr(-118,-10,118,12,9),col,6);c.drawRoundRect(skia.Rect(-104,-6,-30,-1),3,3,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.4)))
    fl(c,smp([V(-78,-26),V(-52,-10),V(38,-10),V(62,-26)],1,.4),'FFFFFF',5.5);chips(c,-8,-30,1.0,11,sd) if full else 0;fl(c,rr(74,-58,104,-10,5),'8CCBF0',5.5);c.restore()
def steam(s,x,y,t,k=1.,n=3,a=.34):
    S,c=s.canvas()
    for j in range(n):
        u=(t*.6+j/n)%1;X=x+(j-(n-1)/2)*44*k;z=skia.Path();z.moveTo(X,y-120*k*u);z.cubicTo(X+30*k*math.sin(t*3+j),y-120*k*u-40*k,X-30*k*math.sin(t*3+j),y-120*k*u-80*k,X+10*k,y-120*k*u-130*k);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('FFFFFF',a*math.sin(math.pi*u)),Style=skia.Paint.kStroke_Style,StrokeWidth=20*k,StrokeCap=skia.Paint.kRound_Cap,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7*k)))
    s.over(S,(1,1,1))
def old_(m,a=.55):g=m.mean(2,keepdims=True);return m*(1-a)+g*np.float32([.72,.90,1.03])*a
def up_(t,a,d=.16):return over(max(0,min(1,(t-a)/d)))
# ---------------------------------------------------------------- the front
GO=[(5,-.75,-11.2,1.0),(1,.95,-9.6,1.1),(7,-.9,-7.6,.9),(4,.55,-6.2,1.05),(9,-.35,-3.6,.9),(2,.85,-1.2,1.),(0,-.7,1.6,.95),(3,.4,4.2,1.)]
def C1(t,i,d):   # in they all go
    im,M=cam(s3('FA'),1.06+.13*ez(t/d),950-20*t,585);s=Scn(im,M,DAY)
    for o,x,y,v in GO[::-1]:y+=v*t*1.25;X,Y,k=p3('FA',x,y);w=walkf(t+o*.17,1.9);w.update(lh=(-.13,.42),rh=(.13,.42)) if o%2 else 0;s.put(Th(**dict(CLS[o],bag=CLS[o].get('bag') or ('3E8AC0','E8A83A','D8443A','4E9A5E')[o%4])),X,Y,1.30*k,**dict(w,back=1,by=180,hy=180+(34*math.sin(t*3+o) if o%3==0 else 0)))
    X,Y,k=p3('FA',.28,-12.35+.95*t);s.put(IB,X,Y,1.28*k,**dict(walkf(t,1.7),back=1,by=180,hy=180-34*ez((t-.7)/.35)));return s.done()
def C2(t,i,d):   # he was here for the opening
    u=ez(t/d);im,M=cam(s3('FB'),1.10+.10*u,930,440+40*(1-u));s=Scn(im,M,DAY);p=act(t,[(0,0,dict(hy=150,pitch=.16,tilt=-4.)),(.72,.22,dict(hy=28,pitch=0.,tilt=5.)),(1.15,.16,dict(hy=150,pitch=.14,tilt=-3.))]);b=p.pop('hy')
    s.put(IB,560,1500,1130,shadow=0,by=150,hy=b,mouth='smirk',lid=.62,brow=.5,look=(.1,.2),sway=.06*math.sin(t*5),**p);return s.done()
# ---------------------------------------------------------------- the hall
WH=[(1,-1.25,2.0),(5,-.55,2.5),(8,.9,3.2),(2,1.45,2.2),(0,-.95,4.3),(4,.25,4.9),(11,1.3,5.8),(3,-.5,6.8),(9,.6,8.0),(10,-1.2,8.8)]
cHA=crowd_('HA',lambda:s3('HA'),K3['HA'],WH,lambda j,a,tx:busy_(j,a,tx,1000),tint=DAY,refl=.16)
def C3(t,i,d):   # through the door, past the coats
    im,M=cam(cHA(i//2),1.05+.12*ez(t/d),930-130*ez(t/d),560);s=Scn(im,M,DAY);s.refl=.18;u=t/d;e=max(0,t-1.55)
    def W_(P,x,y,H_,v,ph,**k):X,Y,q=p3('HA',x,y);w=walkf(t+ph,1.8);w.update(k);s.put(P,X,Y,H_*q,**w)
    W_(Th(**dict(CLS[7],bag='E8A83A')),1.25,1.2-1.5*t,1.30,1,.2,hy=-20,mouth=(.5+.4*math.sin(t*14),1,.3));W_(Th(**dict(CLS[6])),.75,1.35-1.5*t,1.34,1,.5,hy=24,mouth='smile')
    x,y=-.10-.34*t,-2.55+.62*t;X,Y,q=p3('HA',x,y);w=dict(walkf(t,1.75),back=1) if 0 else dict(stride(.05+t*.62,-1),by=-58);w.update(hy=-30-60*ez((t-.25)/.3)+78*ez((t-1.1)/.3)-70*ez(e/.3),mouth='smile' if t<1.6 else 'flat',lid=.9,brow=.1+.8*ez(e/.3),look=(-.1,.3));s.put(IB,X,Y,1.28*q,**w);return s.done()
def C4(t,i,d):   # and in the stone, a handprint
    u=ez(t/d);im,M=cam(s3('HH',0,1.0),1.16+.50*u,PX+30,PY-60,rot_=-3+3*u);s=Scn(im,M,DAY);g=np.exp(-((_x-_y*.5+700-t*1500)/220)**2)*20;s.im=s.im+g[...,None];return s.done()
ST=[(6,-.35,1.6),(5,-1.15,2.3),(8,-.2,2.9)]
def stone(t,z,cx,cy):im,M=cam(s3('HS'),z,cx,cy);s=Scn(im,M,DAY);s.refl=.16;return s
def C5(t,i,d):   # the founder's. nobody knows who he was
    s=stone(t,1.10+.07*t/d,1080,540);a=dict(mouth=say('q5',.03,t,.3,'smile'));p=act(t,[(0,0,dict(hy=-52,by=-26,tilt=-3.,lh=(-.20,.60),rh=(.05,.50),look=(-.3,.1),brow=.3)),(.42,.20,dict(hy=40,by=10,tilt=5.,look=(.3,0),lh=(-.17,.66))),(1.35,.24,dict(hy=8,by=0,tilt=-6.,brow=1.2,lh=(-.215,.56),rh=(.215,.56),look=(0,.2))),(2.1,.2,dict(hy=44,by=14,tilt=3.,brow=.6))])
    s.put(TI,1235,1540,1130,shadow=0,lk='point' if t<1.35 else 'open',la=165 if t<1.35 else 110,rk='grip' if t<1.35 else 'open',ra=70,sway=.10*math.sin(t*5),**a,**p)
    h=act(t,[(0,0,dict(hy=-58,tilt=2.,brow=.4,lid=.9)),(1.5,.16,dict(hy=-20,tilt=-3.,brow=.8,lid=1.)),(2.05,.2,dict(hy=-48,tilt=3.))]);s.put(IB,1655,1600,1190,shadow=0,by=-34,mouth='flat' if t<1.5 else 'wob',look=(-.3,0) if t<1.5 else (.5,.2),lh=(-.135,.42),rh=(.135,.42),sway=.05*math.sin(t*3),**h);return s.done()
def C6(t,i,d):   # everyone tries it, for luck
    im,M=cam(s3('HB',3.),1.14+.10*ez(t/d),980,500);s=Scn(im,M,DAY);s.put(Th(**CLS[2]),1660,1270,980,shadow=0,hy=-60,by=-30,mouth='smile',blur=3);p=act(t,[(0,0,dict(hy=-22,tilt=-6.,lid=1.)),(.55,.18,dict(hy=14,tilt=6.)),(1.05,.16,dict(hy=-8,tilt=-3.))]);s.put(TI,930,1560,1400,shadow=0,by=-6,mouth=say('q6',.04,t,.4,'smile'),brow=.9,lh=(-.235,.585+.014*math.sin(t*9)),lk='open',la=120,rh=(.045,.50),rk='grip',sway=.14*math.sin(t*6),fx=hold((.045,.50),'book','D8643E'),**p);return s.done()
def C7(t,i,d):   # that is not good news
    z=1.16+.30*ez(t/d);im,M=cam(s3('HW',3.),z,930,470);s=Scn(im,M,DAY);p=act(t,[(0,0,dict(hy=-26,tilt=2.,lid=.9,brow=.5,look=(-.3,0))),(.45,.12,dict(hy=-4,lid=1.,brow=1.2,look=(0,.0),tilt=-2.)),(.86,.14,dict(look=(.8,-.2),tilt=3.))]);g=max(0,math.sin(max(0,t-.62)*9))*(.62<t<.97)
    s.put(I,940,1600,1400,shadow=0,mouth='smile' if t<.45 else 'wob',squash=.02*g,sweat=((.62,.34-.25*max(0,t-.5)),) if t>.5 else (),lh=(-.07,.46),rh=(.07,.46),lk='fist',rk='fist',cord=.004*math.sin(t*9),**p);return s.done()
QU=[1,0,8,4,5,2,3,11,9,7]
def C8(t,i,d):   # twenty-six people. one after another
    s=stone(t,1.02+.07*t/d,960,540);st=.46;n=int(t/st);u=t/st-n;mv=ez(min(1,u/.34));pr=ez(max(0,min(1,(u-.28)/.22)))*(1-ez(max(0,(u-.80)/.2)))
    for j in range(6,-1,-1):
        o=QU[(n+j)%10];g=j-mv+(0 if j else 0);x,y=(-1.52+.40*g,-.26+.46*g) if g>=0 else (-1.45,-.26-2.2*-g);X,Y,q=p3('HS',x,y)
        if g<0:s.put(Th(**CLS[o]),X,Y+80,1.30*q,hy=70,by=60,mouth='smile' if n%2 else 'sad',lid='happy' if n%2 else .8,bob=.02*abs(math.sin(u*9)));continue
        at_=j==1 and mv>.9 or (j==0 and mv<.1);k=dict(hy=-62,by=-52,mouth='flat',bob=.012*abs(math.sin(u*math.pi*3))*(u<.34),tilt=3*math.sin(j*2.1+t*4),lh=(-.13,.42),rh=(.13,.42))
        if j==1:k.update(lh=(-.13-.19*pr,.42+.37*pr),lk='open' if pr>.2 else 'relax',la=100,mouth='open' if 0 else ('dot' if pr>.5 else 'smile'),brow=.9*pr)
        s.put(Th(**CLS[o]),X,Y+80,1.30*q,**k)
    return s.done()
PX,PY=proj(-2.148,-.60,1.02,**K3['HH'])[:2]
def press(t,d,z,col,skin,sz):
    im,M=cam(s3('HH'),1.24+.05*t/d,PX+20,PY-50,0,0 if t<.14 else 10*math.exp(-(t-.14)*12)*math.sin(t*70));s=Scn(im,M,DAY);u=ez(min(1,t/.14));y=PY+20+420*(1-u)
    def f(c):
        if u>.9:c.drawOval(skia.Rect(PX-60*z,y-60*z+30,PX+80*z,y+70*z+30),skia.Paint(Color=C('201040',.38),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16)))
        big(c,(PX+260,1900+y-PY),(PX+6*z,y+46*z),sz,col,96,'open',z,-1,12,skin)
    s.prop(f);return s
def C9(t,i,d):return press(t,d,6.0,'7A5A3A','F2E2DC',330).done()
def C10(t,i,d):return press(t,d,1.95,'E8709A',None,104).done()
def C11(t,i,d):   # jam
    im,M=cam(s3('HH'),1.24,PX+60,PY-30);s=Scn(im,M,DAY);u=ez(max(0,(t-.22)/.55));r=5*math.sin(t*50)*(0<u<.9);dx,dy=250*u,130*u;J='D82E5A'
    def f(c):
        for a,b,w in((-105,-215,50),(-20,-260,56),(80,-230,52),(190,-170,44),(-180,-40,54),(0,0,160),(-50,70,90)):c.drawOval(skia.Rect(PX+a-w,PY+b-w*.8,PX+a+w,PY+b+w*.8),skia.Paint(AntiAlias=True,Color=C(J,.92)))
        big(c,(PX+560,1700),(PX+dx+10,PY+dy+170),210,'F2A93C',98,'open',3.7,-1,10)
        for a,b in((-105,-250),(-20,-290),(80,-255),(185,-170),(-165,-30),(20,20)):
            if u>.03:z=skia.Path();x0,y0,x1,y1=PX+a,PY+b+40,PX+a+dx,PY+b+dy+30;z.moveTo(x0,y0);z.quadTo((x0+x1)/2+r*3,(y0+y1)/2+60*math.sin(math.pi*u)+r*4,x1,y1);[c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(q),Style=skia.Paint.kStroke_Style,StrokeWidth=w*(1-.55*u),StrokeCap=skia.Paint.kRound_Cap)) for q,w in((LN_,36),(J,20),('FF9AB4',6))]
    s.prop(f);return s.done()
def C12(t,i,d):   # a bent little finger
    u=ez(t/.9);im,M=cam(s3('HH'),1.26+.80*u+.06*t/d,PX+20+190*u,PY-50-130*u);s=Scn(im,M,DAY);v=ez(min(1,max(0,t-.15)/.3));x,y=PX+448+9*math.sin(t*9)+300*(1-v),PY-112+500*(1-v)+6*math.cos(t*9);s.prop(lambda c:big(c,(x+420,y+430),(x+16,y+30),92,'E0A526',146,'point',1.45,-1,6));return s.done()
def C13(t,i,d):   # oh. that little finger
    im,M=cam(s3('HW',5.),1.18+.09*t/d,930,500);s=Scn(im,np.float32([[1+.03*t/d,0,-22*t/d],[0,1+.03*t/d,-14*t/d]]),DAY);h=.86;q=act(t,[(0,0,dict(hy=10,by=6,pitch=-.05,look=(.4,-.5),brow=.9,tilt=4.)),(h-.10,.10,dict(hy=-40,look=(-.5,0),tilt=-3.)),(h+.08,.14,dict(hy=-14,brow=.3,tilt=2.))]);s.put(I,560,1560,1330,shadow=0,mouth='dot' if t<h else 'smile',lid=1. if t<h else .9,sway=.06*math.sin(t*6),lh=(-.07,.46),lk='fist',rh=(.10,.40),**q)
    v=ez(max(0,(t-h)/.16));y=430+900*v;wg=1 if .30<t<.72 else 0;k=150*(1+.05*ring(t,16,6))
    def f(c):
        c.save();a,b=V(1480,1700+900*v),V(1290,y+250);dd=(b-a)/np.linalg.norm(b-a);st=skia.Path();st.moveTo(*a);st.lineTo(*b);[c.drawPath(st,skia.Paint(AntiAlias=True,Color=C(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=w)) for cl,w in((LN_,262),('D9203E',240))];n=V(-dd[1],dd[0]);c.drawLine(*map(float,(*(a-n*-60),*(b-n*-60-dd*90))),skia.Paint(AntiAlias=True,Color=C('FF8A9A',.45),StrokeWidth=40,StrokeCap=skia.Paint.kRound_Cap));bent(c,1262,y+90,k,-8+3*math.sin(t*26)*wg);fl(c,P_([b-dd*100+n*138,b+n*128,b-n*128,b-dd*100-n*138]),'A8183A',11);c.restore()
    s.prop(f);return s.done()
def C14(t,i,d):   # i'm all right for luck, thanks
    im,M=cam(cHA(i//2),1.50+.06*t/d,1000,560);s=Scn(im,None,DAY);p=act(t,[(0,0,dict(hy=40,tilt=3.,look=(.2,0),lid=.85)),(.95,.22,dict(hy=14,tilt=-4.,look=(.1,0),lid=.8)),(1.62,.16,dict(hy=48,look=(.6,0),lid=.9))]);s.put(I,650,1500,1290,shadow=0,by=12,mouth=say('q13',.10,t,.5,'smile'),brow=.2,sweat=((-.66,.42-.14*t),) if t>.5 else (),sway=.05*math.sin(t*4),cord=.004*math.sin(t*5),fx=pocket,**PK,**p)
    q=act(t,[(0,0,dict(hy=-48,tilt=-3.,lid=1.,look=(-.2,0),brow=.2)),(.9,.3,dict(tilt=6.,lid=.62,look=(-.2,-.9),brow=.5)),(1.55,.2,dict(look=(-.3,.1)))]);s.put(TI,1330,1530,1320,shadow=0,by=-26,mouth='flat',ang=5,lh=(-.05,.50),lk='grip',rh=(.06,.63),rk='fist',fx=hold((-.05,.50),'book','D8643E',flip=-1),**q);return s.done()
# ---------------------------------------------------------------- the office
CNT=[p3('OA',-2.85,1.0,1.105)[:2],p3('OA',2.85,1.0,1.105)[:2],(1980,1100),(-60,1100)]
def C15(t,i,d):   # first problem
    b,M=cam(s3('OA'),1.06+.12*ez(t/d),940,600);s=Scn(b.copy(),M,DAY);X,Y,q=p3('OA',.74,1.55);p=act(t,[(0,0,dict(hy=-20,tilt=0.,look=(0,-.6),lid=.7,pitch=-.05)),(.55,.2,dict(hy=-34,tilt=-5.,look=(-.2,-.1),lid=.9,pitch=0.))]);s.put(SEC,X,Y,1.62*q,shadow=0,by=-14,mouth='smile' if t>.6 else 'flat',lh=(-.10,.60),lk='flat',rh=(.06,.655+.014*math.sin(t*16)),rk='grip',**p)
    front(s,b,CNT);X,Y,q=p3('OA',-.95,-.62);s.refl=.16;s.put(IB,X,Y,1.28*q,by=164,hy=150-22*ez((t-1.1)/.2)+10*math.sin(t*2),mouth='flat',brow=.9,bob=.010*abs(math.sin(t*7)),sway=.08*math.sin(t*7),lh=(-.08,.46),rh=(.08,.46));return s.done()
def C16(t,i,d):   # he has practised this
    k=min(2,int(t/.73));u=t-.73*k;e=.06*(1-over(u/.14))
    if k==1:return thB.gcu(u,.73,'g3',.0,1.50,1.60,500,1230,'R',neck=.95,lid=.50 if u<.5 else .25,ang=2,look=(-.5,0),brow=.2,tilt=2).done()
    im,M=cam(thB.hb('I',2.) if k==0 else thB.hb('G',3.),1.16+e+.05*u,960,500);s=Scn(im,M,thB.EV);w=math.sin(u*22)
    if k==0:s.put(I,950,1600,1380,shadow=0,hy=-10+8*w,by=0,pitch=.06,tilt=3*w,look=(0,1.),lid=.9,brow=.9,mouth=(.5+.4*abs(w),1.,.1),rh=(.20,.70+.02*w),rk='point',ra=82,lh=(-.05,.46),lk='fist')
    else:s.put(I,950,1600,1380,shadow=0,hy=0,by=0,tilt=-7+3*w,lid='happy',mouth=(.9,1.1,.3),brow=1.,lh=(-.19,.78+.02*w),rh=(.19,.78-.02*w),lk='fist',rk='fist',bob=.02*abs(w),sway=.2*w)
    return s.done()
def okk(t,d,z0=1.46,z1=1.56,cx=1040,b=1.2):
    bg,M=cam(s3('OK',b),z0+(z1-z0)*ez(t/d),cx,560);return Scn(bg.copy(),M,DAY),bg
KF=[p3('OK',2.85,.16,1.105)[:2],p3('OK',-2.85,.16,1.105)[:2],(1980,1100),(-60,1100)];KI=[[(178,622),(502,622),(502,830),(178,830)],[(160,400),(203,395),(247,645),(205,645)],[(288,372),(328,370),(338,650),(300,650)],[(428,398),(470,398),(442,650),(400,650)],[(500,382),(540,388),(493,640),(452,640)]]
def kinku(s,bg,t,**k):X,Y,q=p3('OK',-.10,-.28);s.put(IB,X+14,Y-165,1.38*q,shadow=0,sway=.05*math.sin(t*4),cord=.004*math.sin(t*5),**k);front(s,bg,KF);[front(s,bg,[(760+a/4,520+b/4) for a,b in q]) for q in KI]
def C17(t,i,d):   # the fourth of may... ten
    s,bg=okk(t,d);p=act(t,[(0,0,dict(hy=10,tilt=0.,look=(.1,.2),lid=.95,brow=.3)),(.70,.14,dict(hy=-16,tilt=-5.,look=(-.5,.8),brow=.9)),(1.06,.12,dict(hy=12,tilt=4.,look=(.1,.1),brow=1.1,lid=1.))]);kinku(s,bg,t,by=4,mouth=say('q16',.06,t,.4,'smile'),lh=(-.145,.42),rh=(.145,.42),**p);return s.done()
SFX=[p3('OS',-2.85,1.0,1.105)[:2],p3('OS',2.85,1.0,1.105)[:2],(1980,1100),(-60,1100)]
def sec(t,d,i,z0=1.14,z1=1.24,fore=1,fx=None,**k):
    bg,M=cam(s3('OS',.8),z0+(z1-z0)*ez(t/d),880,480);s=Scn(bg.copy(),M,DAY);X,Y,q=p3('OS',-.12,1.62);s.put(SEC,X,Y,1.66*q,shadow=0,fx=fx,**k);front(s,bg,SFX)
    if fore:s.put(I,1560,1640,1180,shadow=0,hy=-148,by=-150,tilt=2*math.sin(t*3),blur=1.8)
    return s
pen=lambda q,a=-38:(lambda c,P:(lambda o:(c.save(),c.translate(o.x(),o.y()),c.rotate(a),c.scale(P.k/1100,P.k/1100),fl(c,P_([(-70,-8),(44,-8),(66,0),(44,8),(-70,8)]),'3E8AC0',5),c.restore(),P.hand(V(*q),(-.35,.92),'grip',-1,1.)))(P.P(V(*q))))
def C18(t,i,d):   # two thousand and ten?
    p=act(t,[(0,0,dict(hy=8,tilt=0.,look=(0,-.8),lid=.72,pitch=-.06,brow=.1)),(.10,.16,dict(hy=18,pitch=-.03,look=(.2,.5),lid=1.,brow=1.1)),(1.2,.2,dict(tilt=6.))]);return sec(t,d,i,by=6,mouth=say('q17',.08,t,0,'flat'),lh=(-.09,.575),lk='flat',rh=(.08,.60),rk='grip',fx=pen((.08,.60)),**p).done()
def C19(t,i,d):   # yes. that one
    s,bg=okk(t,d,1.60,1.72);p=act(t,[(0,0,dict(hy=10,tilt=3.,brow=1.1,lid=1.,look=(.1,.1))),(.10,.10,dict(pitch=-.10,tilt=-2.)),(.28,.14,dict(pitch=0.,tilt=2.,lid='happy' if 0 else .9)),(.62,.10,dict(pitch=-.08)),(.78,.14,dict(pitch=0.))]);kinku(s,bg,t,by=4,mouth=say('q18',.08,t,.5,'grin' if t>1.15 else 'smile'),sweat=((-.74,.20-.14*t),),lh=(-.145,.42),rh=(.145,.42),**p);return s.done()
def C20(t,i,d):   # any allergies
    w=math.sin(t*24)*(t<.5);return sec(t,d,i,1.20,1.26,by=6,hy=6+16*ez((t-.35)/.2),pitch=-.05+.05*ez((t-.35)/.2),look=(0,-.8+1.1*ez((t-.35)/.2)),lid=.75+.15*ez((t-.35)/.2),tilt=-3+6*ez((t-.3)/.4),mouth=say('q19',.05,t,.3,'smile'),brow=.5,lh=(-.09,.575),lk='flat',rh=(.05+.012*w,.585),rk='grip',fx=pen((.05+.012*w,.585))).done()
def C21(t,i,d):   # arrows
    s,bg=okk(t,d,1.86,1.94);kinku(s,bg,t,by=4,hy=6,tilt=0,lid=.72,look=(.1,.1),brow=.0,mouth=say('q20',.12,t,0,'flat'),lh=(-.145,.42),rh=(.145,.42));return s.done()
def C22(t,i,d):   # thunk
    b=plate(f'{BL}ho/viking.png' if os.path.exists(f'{BL}ho/viking.png') else f'{BL}hz/viking.png',1.5,1.08,1.);h=.20;e=t-h;im,M=cam(b,1.10,900,540,0 if e<0 else 22*math.exp(-e*10)*math.sin(e*80));s=Scn(im,M,(.74,.90,1.));q=1.4*ring(max(0,e),40,7) if e>0 else 0
    s.put(PT,930,1450,1130,shadow=0,hy=8 if e<0 else -6,lid=1. if e>0 else .8,mouth='smile' if e<0 else 'dot',brow=1.2 if e>0 else .2,sway=.5*q,lh=(-.05,.46),rh=(.05,.46));o=PT.h(.45,1.34);o=PT.P(o);x=o.x()+(0 if e>=0 else (e/h)*-1500*1);y=o.y()-(0 if e>=0 else -(e/h)*160)
    def f(c):
        c.save();c.translate(x,y);c.rotate(-8+q*6);c.drawLine(-60,0,330,0,skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=24));c.drawLine(-60,0,326,0,skia.Paint(AntiAlias=True,Color=C('B07A46'),StrokeWidth=12));[fl(c,P_([(250+g,0),(300+g,-34),(340+g,-34),(292+g,0),(340+g,34),(300+g,34)]),'D8443A',6) for g in(0,38)];fl(c,P_([(-130,0),(-60,-24),(-60,24)]),'A8B0C0',6);c.restore()
        if e<0:[c.drawLine(x+380,y+a,x+900,y+a+50,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.6),StrokeWidth=7)) for a in(-30,0,30)]
    s.prop(f);return old_(s.done(),.45)
def C23(t,i,d):   # i'll put nuts
    w=math.sin(t*26)*(t>1.05);p=act(t,[(0,0,dict(hy=22,look=(.2,.1),lid=1.,tilt=0.,brow=.4,pitch=0.)),(.20,.05,dict(lid=.3)),(.27,.05,dict(lid=1.)),(.36,.12,dict(tilt=-4.,brow=.9)),(.95,.22,dict(hy=4,look=(0,-.9),lid=.7,pitch=-.06,tilt=2.))]);return sec(t,d,i,1.22,1.34,by=6,mouth=say('q21',.42,t,0,'flat'),lh=(-.09,.575),lk='flat',rh=(.05+.012*w,.585),rk='grip',fx=pen((.05+.012*w,.585)),**p).done()
HF=next((f for f in('Caveat','Patrick Hand','Kalam','Comic Neue','Comic Sans MS') if skia.FontMgr.RefDefault().matchFamily(f).count()),'Inter')
def form(c,t0,write=0,t=0):
    F=lambda z,b=1:skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold() if b else skia.FontStyle.Normal()),z);P0=skia.Paint(AntiAlias=True,Color=C('3A1E5A'));c.drawRect(skia.Rect(-600,-600,620,690),skia.Paint(Color=C('20104A',.35),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26)));fl(c,rr(-620,-640,600,660,12),'FFFBF0',9);fl(c,rr(-620,-640,600,-520,12),'2F8A78',9);c.drawString('HOBBLETON SCHOOL',-570,-556,F(54),skia.Paint(AntiAlias=True,Color=C('FFFFFF')))
    G=skia.Font(skia.Typeface(HF,skia.FontStyle.BoldItalic()),74);ink=skia.Paint(AntiAlias=True,Color=C('2A4AA8'))
    for j,(a,b) in enumerate((('Name','Inku'),('Date of birth','4 May 2010'),('Allergies','nuts'),('Previous school',''))):
        y=-390+215*j;c.drawString(a,-570,y,F(44),P0);c.drawLine(-570,y+112,550,y+112,skia.Paint(AntiAlias=True,Color=C('B8A8C8'),StrokeWidth=6));c.drawString(b,-540,y+94,G,ink)
        if j==2:c.drawString('arrows',-300,y+94,G,ink);c.drawLine(-310,y+72,-40,y+62,skia.Paint(AntiAlias=True,Color=C('D8343E'),StrokeWidth=12,StrokeCap=skia.Paint.kRound_Cap))
    y=-390+645;s_='it burned down';n=int(write*len(s_)+.001);c.drawString(s_[:n],-540,y+94,G,ink);x=-540+G.measureText(s_[:n]);return x,y+80
def paper(t,d,z0,z1,cx,cy,wr,hand):
    im,M=cam(s3('OT',7.),1.15,960,520);s=Scn(im,None,DAY);z=z0+(z1-z0)*ez(t/d)
    def f(c):
        c.save();c.translate(960,540);c.scale(z,z);c.rotate(-4+1.2*math.sin(t*2));c.translate(-cx,-cy);x,y=form(c,t,wr,t)
        if hand is not None:
            X,Y=(x+6,y+7*math.sin(t*47)*(0<wr<1)) if wr>0 else (-430+hand[0],y+hand[1]);c.save();c.translate(X,Y);c.rotate(-52);fl(c,P_([(0,0),(40,-15),(330,-15),(330,15),(40,15)]),'F2B93A',8);fl(c,P_([(0,0),(40,-15),(40,15)]),'F4DCB0',6);c.restore();big(c,(X+900,Y+900),(X+190,Y-70),210,'D9203E',-150+360,'grip',2.5,-1,10)
        c.restore()
    s.prop(f);return s.done()
def C24(t,i,d):u=ez((t-.9)/.6);return paper(t,d,.90,1.16,-10-70*u,-60+330*u,0,(330+40*math.sin(t*3),20-60*abs(math.sin(t*4))) if t>1.1 else None) if 1 else 0
def C25(t,i,d):return paper(t,d,1.34,1.46,-120,330,max(.001,min(1,(t-.08)/.98)),(0,0))
def C26(t,i,d):   # oh, how awful
    p=act(t,[(0,0,dict(hy=8,tilt=0.,brow=.8,lid=1.)),(.08,.14,dict(hy=18,tilt=-7.,brow=1.5)),(1.12,.14,dict(hy=22,tilt=5.,lean=3))]);return sec(t,d,i,1.16,1.30,by=8,mouth=say('q24',.06,t,-.2,'sad'),lh=(-.110,.745),rh=(.110,.745),le=1,re=-1,ltop=1,rtop=1,lk='flat',rk='flat',**p).done()
def C27(t,i,d):   # twice
    s,bg=okk(t,d,1.66,1.80);p=act(t,[(0,0,dict(hy=8,tilt=0.,look=(.1,.1),lid=.9,brow=.5)),(.20,.14,dict(hy=-14,tilt=-3.,look=(-.5,.3),brow=.7)),(.90,.14,dict(hy=10,look=(.1,0),tilt=3.,lid=.8))]);kinku(s,bg,t,by=4,mouth=say('q25',.22,t,-.1,'flat'),lh=(-.145,.42),rh=(.145,.42),**p);return s.done()
# ---------------------------------------------------------------- lunch
WC=[(0,-3.9,-.05),(5,-2.9,-.05),(3,-3.5,-1.2),(8,-1.55,1.15),(1,-.7,1.25),(6,.2,1.35),(11,1.05,1.45),(4,2.1,-.05),(9,3.1,0.),(7,1.9,-1.25),(2,3.3,-1.2),(10,-4.6,1.4)]
def eat(j,a,tx):
    if 3<=j<=6:return dict(hy=42+14*math.sin(a+j),by=44,mouth='flat' if j%2 else (.4+.3*math.sin(2*a+j),1,.2),lh=(-.01,.50),rh=(.13,.50),lk='grip',rk='grip',fx=lambda c,P:trayd(c,P.P(V(.07,.515)).x(),P.P(V(.07,.515)).y(),P.k/900,('D8443A','3E8AC0','E8A83A','4E9A5E')[j%4],j,0))
    return busy_(j,a,tx,960)
cCA=crowd_('CA',lambda:s3('CA'),K3['CA'],WC,eat,tint=WARM,refl=.14)
def C28(t,i,d):   # lunch
    im,M=cam(cCA(i//2),1.04+.16*ez(t/d),960+130*ez(t/d),600);s=Scn(im,M,WARM);s.refl=.16;X,Y,q=p3('CA',-1.9+.50*t,-1.15+.62*t);s.put(IB,X,Y,1.28*q,**dict(walkf(t,1.9),by=150,hy=128+40*math.sin(t*3),back=1));s.put(Th(**CLS[2]),1830+30*t,1480,1180,shadow=0,hy=-120,by=-130,blur=2.2);return s.done()
CF=[p3('CS',-3.85,3.22,1.025)[:2],p3('CS',3.45,3.22,1.025)[:2],(1980,1100),(-60,1100)]
def ckk(t,d,z0,z1,cx=1000,cy=520,b=1.):bg,M=cam(s3('CK',b),z0+(z1-z0)*ez(t/d),cx,cy);return Scn(bg.copy(),M,WARM),bg
def C29(t,i,d):   # four pounds twenty
    im,M=cam(s3('CT',2.5),1.10+.08*ez(t/d),900,500);s=Scn(im,M,WARM);w=math.sin(t*24)*(.15<t<.85);p=act(t,[(0,0,dict(hy=16,by=6,pitch=-.10,tilt=5.,look=(.2,-.8),brow=.5)),(.85,.16,dict(pitch=-.02,tilt=-3.,brow=1.,look=(.2,-.5)))]);u=up_(t,.86)
    s.put(Th(**CLS[11]),300,1420,1130,shadow=0,hy=44,by=30,lid=.6,mouth='flat',blur=1.6);s.put(I,960,1560,1340,shadow=0,mouth='wob' if t<.86 else 'smile',lh=(-.058,.440),lk='fist',rh=(.060+.014*w,.455+.10*u),rk='fist' if t<.86 else 'flat',sway=.1*w,cord=.01*w,fx=(lambda c,P:pocket(c,P)) if t<.86 else None,**p);return s.done()
COIN=[(-250,40,92,'B87A4A','1644'),(-60,-36,104,'C8CCD8','1066'),(140,36,84,'B87A4A','1805'),(300,-26,96,'E0B04A','1411'),(60,96,72,'A86A3E','1703')]
def coins(c,t,sc=1.,sp=0):
    for j,(x,y,r,col,tx) in enumerate(COIN):
        e=max(0,t-.05*j);yy=y-240*(1-over(min(1,e/.18)));c.save();c.translate(x,yy);c.rotate((-14,8,-5,12,-9)[j]+10*ring(e,18,8));z=skia.Path();z.addOval(skia.Rect(-r,-r*.90,r,r*.90));fl(c,z,col,8);z=skia.Path();z.addOval(skia.Rect(-r*.80,-r*.71,r*.80,r*.71));c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(mix(col,'14062A',.35)),Style=skia.Paint.kStroke_Style,StrokeWidth=5));dk=skia.Paint(AntiAlias=True,Color=C(mix(col,'14062A',.45)));c.drawCircle(0,-r*.10,r*.26,dk);c.drawPath(P_([(-r*.24,-r*.28),(-r*.24,-r*.54),(-r*.11,-r*.40),(0,-r*.58),(r*.11,-r*.40),(r*.24,-r*.54),(r*.24,-r*.28)]),dk);F=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),r*.34);c.drawString(tx,-F.measureText(tx)/2,r*.50,F,dk);c.drawArc(skia.Rect(-r*.68,-r*.60,r*.68,r*.60),190,60,False,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.6),Style=skia.Paint.kStroke_Style,StrokeWidth=r*.10,StrokeCap=skia.Paint.kRound_Cap));c.restore()
def palm(c,x,y,k,t,lw=11):   # a hand held out flat, seen from above
    c.save();c.translate(x,y);c.rotate(90-6+2*math.sin(t*3));st=skia.Path();st.moveTo(0,.6*k);st.lineTo(0,9*k);[c.drawPath(st,skia.Paint(AntiAlias=True,Color=C(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=w)) for cl,w in((LN_,2.0*k+2*lw),('D9203E',2.0*k))];c.restore();c.save();c.translate(x,y);bent(c,0,0,k,-96+2*math.sin(t*3),1,lw=lw);c.restore()
def C30(t,i,d):   # it is all from before the war
    im,M=cam(s3('CA',7.),1.3,960,560);s=Scn(im,None,WARM);z=1.02+.08*ez(t/d);s.prop(lambda c:(c.translate(960,540),c.scale(z,z),c.translate(-960,-540),big(c,(2500,900),(1260,600),400,'D9203E',184,'open',5.6,1,12),c.translate(1050,525),c.scale(.92,.92),coins(c,t)));return s.done()
def C31(t,i,d):   # which war
    im,M=cam(s3('CT',2.5),1.20+.05*t/d,900,480);s=Scn(im,M,WARM);p=act(t,[(0,0,dict(hy=12,pitch=-.06,tilt=-3.,look=(.1,-.7))),(.25,.2,dict(hy=-20,tilt=6.,pitch=.05,look=(-.6,.9))),(.85,.2,dict(hy=10,tilt=-5.,look=(.4,.9)))]);q=(.045,.690);s.put(I,960,1600,1400,shadow=0,by=4,mouth='flat',brow=.9,lh=(-.058,.440),lk='fist',rh=q,rk='fist',rtop=1,**p);return s.done()
def C32(t,i,d):   # is that a PIRATE coin
    u=over(min(1,t/.20));im,M=cam(s3('CT',2.),1.12+.05*t/d+.05*ez((t-1.3)/.2),900,500);s=Scn(im,M,WARM);X=1400+620*(1-u);p=act(t,[(0,0,dict(hy=-50,by=-34,lean=-9,tilt=-5.,look=(-.3,-.6),brow=.9)),(.95,.14,dict(hy=-34,tilt=6.,look=(-.3,.1),lean=-5)),(1.32,.10,dict(brow=1.6,tilt=-6.,lean=-12))]);g=t>1.32
    s.put(OZP,X,1560,1350,shadow=0,mouth=say('q29',.06,t,.3,'smile'),eye=1.0+.16*up_(t,1.32),lh=(-.19,.58+.02*math.sin(t*20)*g) if not g else (-.17,.735),rh=(.10,.47) if not g else (.17,.735),lk='point' if not g else 'open',rk='fist' if not g else 'open',la=165 if not g else 110,ra=70,ltop=1,rtop=1,sway=.16*ring(t,13,3)+.1*math.sin(t*12)*g,bob=.014*abs(math.sin(t*13))*g,**p)
    q=act(t,[(0,0,dict(hy=10,tilt=3.,look=(.1,-.6),brow=.4)),(.14,.10,dict(hy=46,tilt=-7.,look=(.3,.2),brow=1.3,lean=-5)),(1.5,.2,dict(hy=36,tilt=-2.,brow=.9,lean=-2))]);h=(.215,.560);s.put(I,690,1570,1320,shadow=0,by=14,re=-1,mouth='smile' if t<.14 else 'dot' if t<1.5 else 'wob',lh=(-.06,.46),lk='fist',rh=h,rk='flat',ra=8,rtop=1,sway=.1*ring(max(0,t-.14),12,4),fx=lambda c,P:(lambda o:(c.save(),c.translate(o.x()+26,o.y()-52),c.scale(.36,.36),coins(c,9),c.restore()))(P.P(V(*h))),**q);return s.done()
def C33(t,i,d):   # and he's paid for both of you
    bg,M=cam(s3('CC'),1.14+.10*ez(t/d),820,600);s=Scn(bg.copy(),M,WARM);X,Y,q=p3('CC',-.02,3.72);s.put(BEL,X,Y,1.60*q,shadow=0,hy=24,by=10,mouth='smile',lid=.85,lh=(-.10,.52),rh=(.10,.52),fx=apron('Mrs Bell',0),tilt=2*math.sin(t*4))
    front(s,bg,[p3('CC',-3.85,3.22,1.03)[:2],p3('CC',3.45,3.22,1.03)[:2],(2100,1100),(-60,1100)]);h=.42;u=ez(min(1,max(0,t-.18)/.24));X,Y,q=p3('CC',-.05,1.98);XI,YI,qi=p3('CC',-.80,2.02)
    w=act(t,[(0,0,dict(hy=-60,tilt=2.,look=(-.3,0),brow=.9)),(.5,.2,dict(hy=-56,tilt=-3.)),(1.3,.3,dict(hy=-14,tilt=4.,brow=.3,look=(.2,-.4)))]);z=ez((t-.95)/.35);s.put(IB,XI,YI+10,1.28*qi,by=150-96*z,hy=100-62*z,mouth='dot' if t<1.4 else 'smile',lh=(-.10,.50),rh=(.11,.50),lk='grip' if z>.5 else 'fist',rk='grip' if z>.5 else 'fist',brow=1.,look=(.2,0),tilt=2*math.sin(t*3),fx=(lambda c,P:(trayd(c,P.P(V(.02,.515)).x(),P.P(V(.02,.515)).y(),P.k/780,'3E8AC0',3),P.hand(V(-.10,.50),(.2,.95),'grip',1,1.),P.hand(V(.11,.50),(-.2,.95),'grip',-1,1.))) if z>.5 else None)
    s.put(OZP,X,Y+10,1.30*q,by=-150+110*z,hy=-96+70*z,mouth='grin' if t<1.1 else 'smile',lid='happy' if t>1.2 else 1.,lh=(-.10-.08*u*(1-z),.44+.16*u),rh=(.12,.44+.06*z),lk='open' if u*(1-z)>.5 else 'grip',la=150,bob=.016*abs(math.sin(t*9))*(t>1.),brow=.8,fx=(lambda c,P:trayd(c,P.P(V(.01,.515)).x(),P.P(V(.01,.515)).y(),P.k/780,'D8443A',5)) if z>.5 else None);return s.done()
cCK=crowd_('CK',lambda:s3('CK',1.2),K3['CK'],[(0,-2.6,-.1),(5,-1.8,-.1),(3,1.4,-.1),(8,2.3,-.1),(4,-2.4,-2.4),(1,1.9,-2.4),(7,.2,-3.0),(2,-.9,-3.4)],lambda j,a,tx:busy_(j+1,a,tx,960),tint=WARM,refl=0)
def carry(P,x,y,H_,t,ph,s,tr,sd,sw,**k):w=dict(walkf(t+ph,1.8),lh=(-.115,.50),rh=(.115,.50),lk='grip',rk='grip',lean=0);w.update(k);s.put(P,x,y,H_,fx=lambda c,Q:(trayd(c,Q.P(V(0,.520)).x(),Q.P(V(0,.520)).y()+3*math.sin(t*11),Q.k/820,tr,sd,1,1.5*math.sin(t*11+ph)),Q.hand(V(-.115,.505),(.25,.95),'grip',1,1.),Q.hand(V(.115,.505),(-.25,.95),'grip',-1,1.)),**w)
def table(c,y=872,col='F8EED8'):   # a long canteen table, close to us
    pp(c,P_([(-80,y),(2000,y-26),(2000,y+150),(-80,y+190)]),col,9);pp(c,P_([(-80,y+190),(2000,y+150),(2000,1300),(-80,1300)]),'2F8A78',9);c.drawLine(-60,y+28,1980,y+4,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.8),StrokeWidth=12))
def two(t,d,z0,z1,cx,cy,Ik,Ok,key=None,bite=0):
    im,M=cam(cCA(int(t*FPS)//2) if key is None else s3(key,1.5),z0+(z1-z0)*ez(t/d),cx,cy);return Scn(im,M,WARM)
def C34(t,i,d):   # you can get me tomorrow
    im,M=cam(cCK(i//2),1.10,1000,540);s=Scn(im,None,WARM);g=.90+.10*t/d;m=say('q31',.04,t,.5,'smile');carry(OZP,1270,1190+40*t,1090*g,t,.5,s,'D8443A',5,0,0 if 0 else 0) if 0 else None
    carry(OZP,1290,1230+60*t,1080*g,t,.5,s,'D8443A',5,0,hy=-34+50*ez((t-.9)/.2),by=-8,mouth=m,brow=.6,lid=1. if t<.9 else 'happy');carry(I,700,1230+60*t,1060*g,t,0,s,'3E8AC0',3,0,hy=40+6*math.sin(t*4),by=8,mouth='smile' if t>.7 else 'dot',brow=.8,look=(.2,0));return s.done()
TB2=lambda c,t:(table(c),trayd(c,640,985,1.75,'3E8AC0',3),trayd(c,1330,968,1.75,'D8443A',5))
def chipin(c,P,q,a=-20):o=P.P(V(q[0]+.006,q[1]+.040));c.save();c.translate(o.x(),o.y());c.rotate(a+90);k=P.k/1100;fl(c,rr(-34*k,-9*k,34*k,9*k,4*k),'F6CE5A',5*k);c.restore();P.hand(V(*q),(-.2,.95),'grip',-1,1.)
def seat(s,t,Ik,Ok,Ix=640,Ox=1330,fI=None,fO=None):s.put(I,Ix,1420,1180,shadow=0,fx=fI,**Ik);s.put(OZP,Ox,1420,1210,shadow=0,fx=fO,**Ok);s.prop(lambda c:TB2(c,t));steam(s,620,900,t,.9);steam(s,1310,880,t+.4,.9)
def C35(t,i,d):   # do you like chips
    im,M=cam(cCA(i//2),1.30+.05*ez(t/d),1020,620);s=Scn(im,np.float32([[1+.05*ez(t/d),0,-48*ez(t/d)],[0,1+.05*ez(t/d),-20*ez(t/d)]]),WARM);m=say('q31',-1.51,t,.5,'smile');p=act(t,[(0,0,dict(hy=-10,tilt=3.,brow=.6)),(.65,.16,dict(hy=-44,tilt=-7.,brow=1.2,lean=-4))]);q=(-.190,.600);seat(s,t,dict(hy=38,by=14,tilt=2+2*math.sin(t*3),mouth='smile',brow=.6,look=(.2,0),lh=(-.05,.44),rh=(.06,.44)),dict(by=-12,mouth=m,lh=q,lk='grip',ltop=1,rh=(.10,.44),look=(-.2,0),sway=.1*math.sin(t*8),**p),fO=lambda c,P:chipin(c,P,q));return s.done()
def C36(t,i,d):   # when potatoes arrived
    b=plate(f'{BL}ho/viking.png' if os.path.exists(f'{BL}ho/viking.png') else f'{BL}hz/viking.png',2.,1.10,1.);im,M=cam(b,1.15+.14*ez(t/d),900,520);s=Scn(im,M,(.74,.90,1.));g=np.exp(-(((_x-960)/620)**2+((_y-600)/560)**2))*(.30+.20*ez((t-.3)/.5));s.im=s.im+np.float32([110,200,250])*g[...,None]*.5
    j=ez((t-1.15)/.25);w=math.sin(t*15)*j;q=.445+.075*ez(t/.6)
    s.put(BOYP,960,1420,1240,shadow=0,hy=0,by=0,pitch=-.07*(1-j)+.05*j,tilt=-4+2*w,look=(0,-1.+.9*j),lid=1. if j<.5 else 'happy',brow=1.5,mouth='dot' if j<.5 else (.9,1.1,-.1),lh=(-.085,q),rh=(.085,q),lk='flat',rk='flat',bob=.006*w,sway=.1*w,sweat=[(a,-.20-((t*1.6+b)%1)*.8) for a in(-.50,.50) for b in(0,.5)] if j>.4 else (),fx=lambda c,P:(ruff(c,P) if 0 else 0,potato(c,*((lambda o:(o.x(),o.y()))(P.P(V(0,q+.088)))),P.k/1100*1.45),P.hand(V(-.078,q),(.45,.9),'flat',1,1.05),P.hand(V(.078,q),(-.45,.9),'flat',-1,1.05)));return old_(s.done(),.40)
BOYP=Th(**dict(INKU,top='jumper',topc='5A4A6A',cuffc='3A2E4A',legc='4A3E34',shoe=('3A2A22',)*2))
def potato(c,x,y,k):
    fl(c,smp([V(x-84*k,y+4*k),V(x-60*k,y-52*k),V(x+8*k,y-62*k),V(x+76*k,y-38*k),V(x+86*k,y+20*k),V(x+36*k,y+58*k),V(x-46*k,y+52*k)],1,1.),'D2A062',7*k);[c.drawOval(skia.Rect(x+a*k-7*k,y+b*k-4*k,x+a*k+7*k,y+b*k+4*k),skia.Paint(AntiAlias=True,Color=C('8A5A34'))) for a,b in((-40,-10),(6,22),(40,-16),(-10,-34),(52,18))];c.drawOval(skia.Rect(x-54*k,y-42*k,x-14*k,y-24*k),skia.Paint(AntiAlias=True,Color=C('FFF0C0',.7)))
def C37(t,i,d):   # they're all right
    im,M=cam(s3('CT',3.),1.20+.06*t/d,960,480);s=Scn(im,M,WARM);q=(.055,.655);p=act(t,[(0,0,dict(hy=14,tilt=0.,look=(.2,-.2),lid=.9)),(.12,.16,dict(hy=30,tilt=-4.,look=(.3,0),lid=.7)),(1.05,.2,dict(hy=-22,tilt=4.,look=(-.5,.3),lid=.9))]);s.put(I,930,1560,1400,shadow=0,by=6,brow=.3+.8*ez((t-1.05)/.2),mouth=say('q33',.14,t,0,'flat' if t<1.1 else 'wob'),lh=(-.05,.45),rh=q,rk='grip',rtop=1,sweat=((-.44,-.24-.5*max(0,t-1.15)),) if t>1.1 else (),fx=lambda c,P:chipin(c,P,q,-12),**p);return s.done()
def C38(t,i,d):   # four hours
    im,M=cam(cCA(i//2),1.30,1020,620);s=Scn(im,np.float32([[1.02,0,-20],[0,1.02,-16]]),WARM);w=math.sin(t*15);q=(-.15,.74);lf=t>.9;seat(s,t,dict(hy=34,by=14,tilt=(3*w if lf else -3),mouth=(.75+.2*w,1.1,.4) if lf else 'smile',lid='happy' if lf else 1.,brow=.8,bob=.008*w*lf,lh=(-.05,.44),rh=(.06,.47),rk='fist',sway=.1*w*lf),dict(hy=-34,by=-14,tilt=-4+3*w*lf,mouth=(.5+.4*abs(math.sin(t*12)),1.1,.4),lid='happy' if lf else 1.,brow=1.2,lh=(-.215,.555+.03*math.sin(t*10)),lk='open',la=125,rh=(.215,.555-.03*math.sin(t*10)),rk='open',ra=55,bob=.010*w*lf,sway=.12*w));return s.done()
def C39(t,i,d):   # and you've got a friend
    im,M=cam(s3('CT',3.),1.14+.08*ez(t/d),960,500);s=Scn(im,M,WARM);s.put(OZP,1390,1560,1370,shadow=0,hy=-20+10*math.sin(t*2),by=-10,mouth=(.45+.4*abs(math.sin(t*11)),1.,.4),lid='happy',lh=(-.11,.48),rh=(.205,.56),rk='open',ra=55,sway=.12*math.sin(t*9),tilt=3*math.sin(t*5),blur=.6);p=act(t,[(0,0,dict(hy=46,tilt=3.,look=(.3,0),brow=.4,lid=1.)),(.62,.3,dict(hy=8,tilt=-4.,look=(0,-.2),lid=.9,brow=.9)),(1.25,.2,dict(hy=14,tilt=2.))]);s.put(I,680,1570,1380,shadow=0,by=10,mouth='smile',lh=(-.05,.45),rh=(.06,.45),sway=.05*math.sin(t*3),**p);return s.done()
def C40(t,i,d):   # then you look up
    z=1.24+.20*ez(t/.5)+.07*t;im,M=cam(s3('CT',4.),z,960,470);s=Scn(im,M,WARM);p=act(t,[(0,0,dict(pitch=-.10,look=(0,-.9),lid=.6,brow=.3,tilt=3.)),(.18,.14,dict(pitch=.02,look=(0,.1),lid=1.,brow=.6,tilt=0.)),(.60,.10,dict(brow=1.3))]);s.put(I,960,1560,1400,shadow=0,hy=6,by=0,mouth='smile' if t<.6 else 'dot',lh=(-.05,.45),rh=(.06,.45),**p);return s.done()
def spoon(c,P,q,t,n=5,drop=1):   # a big serving spoon, stopped
    o=P.P(V(*q));k=P.k/1100;c.save();c.translate(o.x(),o.y());c.rotate(-16);fl(c,rr(-10*k,-250*k,10*k,70*k,8*k),'C8D0DC',6*k);fl(c,smp([V(-62*k,-280*k),V(0,-246*k),V(62*k,-280*k),V(48*k,-330*k),V(-48*k,-330*k)],1,1.),'D8E0EA',6*k);chips(c,0,-320*k,1.15*k,9,4);c.restore();P.hand(V(*q),(.1,.98),'grip',-1,1.05)
def bell(t,d,z0,z1,cx,cy,i,P=BEL,nm='Mrs Bell',plate_=None,drop=1,**k):
    bg,M=cam(s3('CS') if plate_ is None else plate_,z0+(z1-z0)*ez(t/d),cx,cy);s=Scn(bg.copy(),M,WARM);X,Y,q=p3('CS',.02,3.80);h=(.235,.680);ap=apron(nm);s.put(P,X,Y,1.64*q,shadow=0,lh=(-.11,.56),lk='flat',rh=h,rk='grip',rtop=1,fx=lambda c,Q:(ap(c,Q),spoon(c,Q,h,t)),**k);front(s,bg,CF);X,Y,_=p3('CS',.28,3.35,1.10)
    for j in range(3):
        u=(t*1.15+j*.37)%1.15
        if drop and u<.62:s.prop(lambda c:(c.save(),c.translate(X+150+22*j,Y-440+900*u*u),c.rotate(200*u+50*j),fl(c,rr(-40,-10,40,10,4),'F6CE5A',5),c.restore()))
    steam(s,760,790,t,1.3,4);return s
def C41(t,i,d):   # the spoon in the air
    s=bell(t,d,1.10,1.24,970,570,i,hy=0,by=0,tilt=0.,mouth='dot',lid=1.,brow=1.1,look=(0,-.1));
    for x,o,hh in((310,10,1120),(1660,3,1090)):s.put(Th(**CLS[o]),x,1620,hh,shadow=0,hy=(118 if x<900 else -118)+12*math.sin(t*3+x),by=(140 if x<900 else -140),tilt=3*math.sin(t*2+x),mouth='flat',blur=1.6)
    return s.done()
def C42(t,i,d):   # like she's seen a ghost
    q=.02*math.sin(t*34);return bell(t,d,1.75,2.30,985,585,i,hy=1,by=0,tilt=40*q*.4,mouth=(.30+.05*math.sin(t*20),.9,-.1) if t>.5 else 'dot',lid=1.,brow=1.5,eye=.96,look=(.10*math.sin(t*9),0),drop=0).done()
def C43(t,i,d):   # mrs bell
    im,M=cam(s3('CS',9.),1.4,960,540);s=Scn(im,None,WARM);z=1.0+.10*ez(t/d)
    def f(c):
        c.translate(960,540);c.scale(z,z);c.drawRect(skia.Rect(-1100,-700,1100,700),skia.Paint(Color=C('FBF7F0')));[c.drawLine(x,-700,x-60,700,skia.Paint(AntiAlias=True,Color=C('E4DCEC'),StrokeWidth=16)) for x in(-720,-380,420,780)];c.rotate(-4+1.2*math.sin(t*5));c.drawRect(skia.Rect(-500,-190,520,250),skia.Paint(Color=C('20104A',.28),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,24)));fl(c,rr(-510,-220,510,220,40),'F6D04A',12);c.drawRoundRect(skia.Rect(-474,-184,474,184),26,26,skia.Paint(AntiAlias=True,Color=C('B8861E'),Style=skia.Paint.kStroke_Style,StrokeWidth=7));F=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),170);G=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),46);p=skia.Paint(AntiAlias=True,Color=C('3A1E5A'));c.drawString('Mrs Bell',-F.measureText('Mrs Bell')/2,76,F,p);c.drawString('HAPPY TO HELP',-G.measureText('HAPPY TO HELP')/2,146,G,p);c.drawOval(skia.Rect(-440,-164,-240,-134),skia.Paint(AntiAlias=True,Color=C('FFFFFF',.75)))
    s.prop(f);return s.done()
def C44(t,i,d):   # and your stomach drops
    u=ez(t/1.0);im,M=cam(s3('CT',3.),1.75-.55*u,960,500);s=Scn(im,None,(WARM[0]+.03,WARM[1],WARM[2]));z=1400+230*u;p=act(t,[(0,0,dict(lid=1.,brow=1.3,tilt=0.)),(.9,.12,dict(look=(-.7,0),tilt=-3.)),(1.2,.10,dict(look=(0,0),tilt=0.))]);s.put(I,960,1560+120*u,z,shadow=0,hy=0,by=0,mouth='wob' if t>.3 else 'dot',squash=.03*ez(t/.5),sweat=((.66,.40-.3*t),(-.62,.5-.34*t)),lh=(-.05,.45),rh=(.05,.45),lk='fist',rk='fist',**p);v=(((_x-960)/1100)**2+((_y-540)/700)**2).clip(0,1)*.55*u;s.im=s.im*(1-v[...,None])+np.float32([70,20,40])*v[...,None];return s.done()
def C45(t,i,d):   # nineteen fifty-six
    b=old_(s3('CS'),.55);f=max(0,1-t/.16);s=bell(t,d,1.34+.10*f,1.58,1000,575,i,DOT,'Dot',b,drop=0,hy=-4+6*math.sin(t*2),by=0,tilt=4+2*math.sin(t*3),mouth='smile' if t<1.5 else (.5+.3*abs(math.sin(t*9)),1.,.5),lid='happy' if t>1.5 else 1.,brow=.8,look=(0,0),bob=.008*abs(math.sin(t*5)));m=old_(s.done(),.42);r=np.random.default_rng(i//2);m=m+r.normal(0,5,(H//2,W//2)).repeat(2,0).repeat(2,1)[...,None]
    if (i//3)%7==2:x=int(r.integers(200,1700));m[:,x:x+3]+=46
    v=(((_x-960)/1150)**2+((_y-540)/760)**2).clip(0,1)**1.5*.55;m=m*(1-v[...,None]);return m*(1-f)+255*f
if __name__=='__main__':render_main(globals(),ORDER,'sg4')
