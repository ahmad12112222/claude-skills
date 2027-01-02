"""Scene two: the wish and the rule.   thB.py - shot:frame.. | seg shot,.. """
from gerald import *
from thou import _i,_cr
from mumtest import _x,_y
ORDER=[('B1',1.70),('B2',1.46),('B3',.96),('B4',1.56),('B5',1.72),('B6',1.32),('B7',1.44),('B8',2.64),('B9',1.66),('B10',3.28),('B11',1.50),('B12',2.66),('B13',1.74),('B14',1.60),('B15',2.84),('B16',2.56),('B17',2.06),('B18',1.12),('B19',3.00),('B20',1.40)]
VO=[('p1','B1',.04),('g1','B3',.26),('p2','B4',.03),('g2','B6',.08),('i3','B7',.06),('p3','B8',.02),('p4','B8',1.06),('p5','B9',.01),('p6','B10',.02),('i4','B11',.06),('g3','B13',.08),('p7','B14',.03),('g4','B16',.06),('i5','B18',.06),('p8','B19',.04)]
I_=Th(**dict(INKU));IB=Th(**dict(INKU,bag='2F6AA8'));EV=(.845,.895,1.0);HC=dict(W=dict(e=(-1.7,-3.0,1.60),g=(.75,1.9,1.18),ln=24),G=dict(e=(-.15,-.55,1.02),g=(.72,1.75,1.03),ln=42))
at=lambda k,x,y,z=0:proj(x,y,z,**HC[k]);ring=lambda t,f=11,d=5:math.exp(-t*d)*math.cos(t*f)
def hb(k,blur=0,gain=1.50,sat=1.0):return plate(f'{BL}ho/{k}.png',blur,gain,sat)
def smp(L,cl=1,k=0):   # a soft line through points on the page
    L=[V(*q) for q in L];n=len(L);z=skia.Path()
    if cl:
        m=[(L[i]+L[(i+1)%n])/2 for i in range(n)];z.moveTo(*[float(v) for v in m[-1]]);[z.quadTo(float(L[i][0]),float(L[i][1]),float(m[i][0]),float(m[i][1])) for i in range(n)];z.close()
    else:
        z.moveTo(*[float(v) for v in L[0]]);[z.quadTo(float(L[i][0]),float(L[i][1]),float((L[i]+L[i+1])[0]/2),float((L[i]+L[i+1])[1]/2)) for i in range(1,n-1)];z.lineTo(*[float(v) for v in L[-1]])
    return z
def old(k,blur=0,gain=1.08):return plate(f'{BL}ho/{k}.png',blur,gain,1.)
def bag(c,x,y,k,open_=1,r=0):   # a blue school bag, brand new, with a pear on it
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k)
    if open_:fl(c,P_([(-140,-236),(140,-236),(124,-300),(-124,-300)]),'1E3F70',8)
    z=rr(-160,-250,160,0,46);c.save();c.clipPath(z,doAntiAlias=True);c.drawPaint(skia.Paint(Color=C('2F6AA8')));c.drawRect(skia.Rect(86,-260,170,10),skia.Paint(Color=C('1A3A78',.55)));c.drawRoundRect(skia.Rect(-138,-226,-116,-120),10,10,skia.Paint(Color=C('FFFFFF',.34)));c.restore();c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=8));z=rr(-116,-130,116,-18,24);fl(c,z,'3E82C4',7);pear(c,0,-72,.62,0,0,6);[fl(c,rr(q*92-16,-258,q*92+16,-150,6),'E8A83A',6) for q in(-1,1)];c.restore()
def sword_(c,x,y,k,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,P_([(-22,0),(22,0),(20,360),(0,410),(-20,360)]),'D8DEEC',8);c.drawLine(0,14,0,360,skia.Paint(AntiAlias=True,Color=C('8A93B0'),StrokeWidth=7));fl(c,rr(-92,-26,92,6,12),'E8A83A',8);fl(c,rr(-17,-128,17,-22,8),'7A3A2A',8);z=skia.Path();z.addCircle(0,-146,26);fl(c,z,'D8344A',8);c.restore()
def gz(c,x,y,k):   # the soft shadow he sits in
    c.drawOval(skia.Rect(x-.62*k,y-.05*k,x+.60*k,y+.06*k),skia.Paint(Color=C('1A0820',.55),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.03*k)))
def B1(t,i,d):   # three weeks earlier
    im,M=cam(hb('W'),1.16+.10*ez(t/d),900+30*t,600);s=Scn(im,M,EV);X,Y,k=at('W',-.50,.10);w=t*5.2;u=(math.sin(w)+1)/2;q=(.195-.05*(1-u),.49+.09*(1-u))
    bx,by,bk=at('W',.28,.38,.735);s.prop(lambda c:(gz(c,bx,by,bk*.42),bag(c,bx,by,bk*.00118,1)));gx,gy,gk=at('W',.92,.62,.735);s.prop(lambda c:(gz(c,gx,gy,gk*.42),gerald(c,gx,gy,gk*.40,t,neck=.55,lid=.5),paper(c,gx+gk*.16,gy-gk*.16,gk*.00088,-4,t)))
    def f(c,P):
        x,y=handpt(P,q)
        if (w%6.283)>1.57 and (w%6.283)<4.71 or 1:c.save();c.translate(x,y-18);c.rotate(-14+20*u);pp(c,rr(-44,-58,44,34,6),('C8443A','3E8A5A','E8A83A')[int((w+1.57)/6.283)%3],4);c.restore();P.hand(V(*q),(.3,.9),'grip',1,1.05)
    s.put(I_,X,Y,1.28*k,hy=52-14*(1-u),by=40,tilt=3*math.sin(w),lean=3+4*(1-u),mouth='smile',lid=.9,look=(.7,-.5),rh=q,rk='grip',lh=(.10,.46),sway=.1*math.sin(w),fx=f,**dict());return s.done()
def B2(t,i,d):   # it won't go in
    im,M=cam(hb('G',1.),1.08+.05*t/d,960,560,2*math.sin(t*38)*(.2<t<.9));s=Scn(im,M,EV);bx,by=920,1010;p=0 if t<.16 else ez((t-.16)/.26) if t<.72 else 1-1.16*over((t-.72)/.16);dn=150*min(1,p);sq=1-.05*max(0,p)
    s.prop(lambda c:(gz(c,bx,by,620),sword_(c,bx+20,by-720+dn,1.16,0)));s.prop(lambda c:(c.save(),c.translate(bx,by),c.scale(1/sq,sq),c.translate(-bx,-by),bag(c,bx,by,1.75,0),c.restore()))
    if t<.80:y=by-720+dn-205;S,c=s.canvas();armd(c,(bx-620,y-300),(bx-58,y-14),128,26,'flat',1.35);armd(c,(bx+700,y-300),(bx+98,y-14),128,154,'flat',1.35,-1);s.over(S)
    else:u=(t-.80);s.put(I_,420+40*over(min(1,u/.2)),1560,1180,shadow=0,hy=52-50*ez((u-.28)/.2),by=26,tilt=-6,mouth='flat',lid=.55,look=(.1,.1),lh=(-.115,.42),rh=(.115,.42),lk='fist',rk='fist')
    return s.done()
def armd(c,a,b,w,ang,kind,z=1.,flip=1):   # a red sleeve from off screen
    P=I_;P.c=c;P._k0=getattr(P,'k',1000);P.k=1000;P._lw=7;P.org=V(0,0);a,b=V(*a),V(*b);dd=(b-a)/np.linalg.norm(b-a);n=V(-dd[1],dd[0]);st=skia.Path();st.moveTo(*[float(v) for v in a]);st.lineTo(*[float(v) for v in b])
    for W_,cl in((w+14,LN_),(w,'B81B36')):c.drawPath(st,skia.Paint(AntiAlias=True,Color=C(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=W_))
    q0,q1=a-n*w*.2,b-n*w*.2-dd*60;c.drawLine(*[float(v) for v in (*q0,*q1)],skia.Paint(AntiAlias=True,Color=C('F2A0A8',.45),StrokeWidth=w*.2,StrokeCap=skia.Paint.kRound_Cap));fl(c,P_([tuple(b-dd*60+n*w*.58),tuple(b+n*w*.52),tuple(b-n*w*.52),tuple(b-dd*60-n*w*.58)]),'8A1838',7)
    c.save();c.translate(float(b[0]+dd[0]*w*.3),float(b[1]+dd[1]*w*.3));P.hand(V(0,0),(math.cos(math.radians(ang)),-math.sin(math.radians(ang)) if 0 else math.sin(math.radians(ang))*-1),kind,flip,z);c.restore()
GX,GY=830,985
def table_g(t,z0,z1,d,cx=960,cy=560,r=0):im,M=cam(hb('G'),z0+(z1-z0)*ez(t/d),cx,cy,rot_=r);return Scn(im,M,EV)
def B3(t,i,d):   # no
    s=table_g(t,1.06,1.12,d);u=ez((t-.10)/.16);ly=250*u-26*ring(max(0,t-.26),20,7)*(t>.26);m=say('g1',.26,t,0,'flat');s.prop(lambda c:(gz(c,GX,GY,900),gerald(c,GX,GY,900,t,neck=.9,lid=.52,ang=8,look=(.5,0),mouth=m),paper(c,GX+430,GY-430+ly,1.62,-3+3*u,t)));return s.done()
def B4(t,i,d):   # that's gerald
    s=table_g(t,1.02,1.42,d,1080,500);b=.42<t<.54;s.prop(lambda c:(gz(c,GX,GY,900),gerald(c,GX,GY,900,t,neck=.9+.10*math.sin(t*2),lid=.55,ang=3,look=(-.6 if t<.9 else .2,0),brow=.3*(t>.9),tilt=-4*ez((t-.85)/.3),blink_=b),paper(c,GX+470,GY-150,1.62,2,t)));return s.done()
def bonnet(c,x,y,k,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k)
    for j in range(13):a=math.radians(178+14.6*j);z=skia.Path();z.addCircle(112*math.cos(a),100*math.sin(a)+14,27);fl(c,z,'FFFFFF',6)
    z=skia.Path();z.addArc(skia.Rect(-104,-92,104,116),176,188);z.close();fl(c,z,'F7B8CC',7);[fl(c,P_([(-86,40),(-86+q*46,18),(-86+q*50,66)]),'E8607E',5) for q in(-1,1)];z=skia.Path();z.addCircle(-86,41,10);fl(c,z,'E8607E',5);c.restore()
def B5(t,i,d):   # he's the baby
    s=table_g(t,1.06,1.10,d);u=over(min(1,max(0,t-.62)/.18));pt=abs(math.sin(max(0,t-.9)*11))*(t>.9);im=s
    p=act(t,[(0,0,dict(tilt=0.,lean=0,hx=0.)),(.10,.30,dict(tilt=8.,lean=7,hx=.02)),(.9,.2,dict(tilt=11.))]);X=270+110*ez(t/.34);s.put(I_,X,1630,1260,shadow=0,hy=54-26*ez((t-.62)/.2),by=34,mouth=(.8,1.1,.5) if t>.62 else 'smile',lid='happy' if t>.66 else .8,look=(.2,0),lh=(.04,.46),rh=(.14,.47),**p)
    def f(c):
        gz(c,GX+190,GY,800);gerald(c,GX+190,GY,800,t,neck=.75-.04*pt,lid=.42 if t>.62 else .8,ang=10 if t>.62 else 0,look=(.0,0) if t>.62 else (-.9,.3),brow=.1)
        if t>.56:hx,hy=GX+190+2*(210+25.5+1.2*math.sin(t*1.7)),GY+2*(-150-96+3*math.sin(t*1.7));bonnet(c,hx-10,hy-46-420*(1-u),2.0,-6)
    s.prop(f);return s.done()
def gcu(t,d,key,at_,z0,z1,cy=430,cx=1130,bg=None,r=0,**k):   # Gerald, closer
    if bg:
        z=z0+(z1-z0)*ez(t/d);b,_=cam(hb(bg,3.),1.25+.10*ez(t/d),980,500);s=Scn(b,np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]),EV)
    else:s=table_g(t,z0,z1,d,cx,cy,r)
    m=say(key,at_,t,0,'flat');s.prop(lambda c:(gz(c,GX-60,GY+20,1000),gerald(c,GX-60,GY+20,1000,t,mouth=m,nod=(m[0]*.9 if isinstance(m,tuple) else 0),**k)));return s
def B6(t,i,d):return gcu(t,d,'g2',.08,1.10,1.46,neck=.9,lid=.55,ang=6,look=(-.7,.1),brow=.2,tilt=3*math.sin(t*5)).done()
def B7(t,i,d):   # i've never finished
    im,M=cam(hb('I',1.),1.22+.06*t/d,900,520);s=Scn(im,M,EV);p=act(t,[(0,0,dict(hy=48,by=24,tilt=3.,look=(.2,-.1),lid=.9,brow=.4)),(.55,.22,dict(hy=8,tilt=-5.,look=(.1,-.9),brow=.9)),(1.05,.25,dict(hy=46,look=(.2,0),tilt=2.))]);s.put(IB,960,1560,1290,shadow=0,mouth=say('i3',.06,t,-.1,'sad'),lh=(-.05,.45),rh=(.05,.44),sway=.06*math.sin(t*4),cord=.006*math.sin(t*4),**p);return s.done()
# ---------------------------------------------------------------- three schools
def desk_(c,x,y,k,col='8A5A34'):c.save();c.translate(x,y);c.scale(k,k);[fl(c,rr(q*170-16,0,q*170+16,300,6),mix(col,'14066A',.2),8) for q in(-1,1)];fl(c,rr(-230,-34,230,8,10),col,8);c.restore()
def slate(c,x,y,k,r,tx,col='3A3A52',ink='FFFFFF'):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);pp(c,rr(-110,-84,110,84,10),'A8703C',7);fl(c,rr(-90,-64,90,64,4),col,5);F=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),60);c.drawString(tx,-F.measureText(tx)/2,22,F,skia.Paint(AntiAlias=True,Color=C(ink)));c.restore()
ERA=dict(v=dict(INKU,top='jumper',topc='B07A46',cuffc='8A5A30'),p=dict(INKU,top='jumper',topc='5A6A8A',cuffc='D8D0BC'),f=dict(INKU,top='blazer',topc='8A3E6A',tie=None,under='FBF7FF',btn='F2C14E'));EP={k:Th(**v) for k,v in ERA.items()}
VIK=dict(age='man',hair=None,eye='3A6A9A',top='jumper',topc='7A4A3A',legc='5A4A3A',shoe=('4A3226','4A3226'));VK=Th(**VIK)
def helm(c,P,beard='D8742A'):
    o=P.P(P.hd);x,y,R=o.x(),o.y(),P.a['R']*P.k;c.save();c.translate(x,y);c.rotate(P.tilt);b=[(-R*.92,-R*.02),(-R*1.02,R*.5),(-R*.72,R*1.15),(-R*.36,R*1.05),(-R*.18,R*1.55),(0,R*1.20),(R*.2,R*1.6),(R*.38,R*1.05),(R*.74,R*1.18),(R*1.02,R*.5),(R*.92,-R*.02),(R*.62,R*.28),(R*.22,R*.20),(0,R*.30),(-R*.22,R*.20),(-R*.62,R*.28)];z=smp([V(*q) for q in b],1,.5);fl(c,z,beard,P.lw);[c.drawLine(q*R,R*.45,q*R*1.05,R*.95,skia.Paint(AntiAlias=True,Color=C('8A3E14'),StrokeWidth=P.lw*.6)) for q in(-.6,-.2,.25,.62)]
    for q in(-1,1):z=smp([V(q*R*.80,-R*.62),V(q*R*1.35,-R*.78),V(q*R*1.52,-R*1.45),V(q*R*1.62,-R*.72),V(q*R*1.28,-R*.36),V(q*R*.92,-R*.34)],1,.7);fl(c,z,'F4E6C4',P.lw)
    z=skia.Path();z.addArc(skia.Rect(-R*1.06,-R*1.28,R*1.06,R*.50),180,180);z.close();fl(c,z,'9AA4BC',P.lw);fl(c,rr(-R*1.12,-R*.52,R*1.12,-R*.28,R*.08),'E8A83A',P.lw);z=skia.Path();z.addOval(skia.Rect(-R*.66,-R*1.08,-R*.36,-R*.66));c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.5)));c.restore()
def axe(c,x,y,k,r):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,rr(-13,-330,13,120,6),'7A4A2C',8);z=P_([(10,-310),(120,-350),(150,-250),(120,-150),(10,-200)]);fl(c,z,'C8D0E0',8);c.restore()
def B8(t,i,d):   # vikings
    im,M=cam(old('viking'),1.12+.05*t/d+(.05*over((t-1.28)/.16) if t>1.28 else 0),860,560,(9*math.exp(-(t-1.28)*7)*math.sin(t*70)) if t>1.28 else 0);s=Scn(im,M,(.94,.97,1.0));e=t-1.20;h=act(t,[(0,0,dict(hy=4,tilt=4.,look=(.1,-1.),lid=.8,brow=.2,lean=4,pitch=-.05)),(1.30,.10,dict(hy=52,tilt=-5.,look=(.2,.9),lid=1.,brow=1.3,lean=-3,pitch=.08)),(2.0,.2,dict(hy=0,look=(0,0),lid=.6,brow=.1,tilt=2.,pitch=0.))]);w=math.sin(t*22) if t<1.2 else 0
    if e>0:
        X=1900-560*over(min(1,e/.18));q=(-.21,.60);s.put(VK,X,1400,1190,hy=-44,by=-30,tilt=-9,lean=-8,lid=.8,ang=8,look=(-.2,-.6),mouth='flat',lh=(-.16,.44),rh=(.21,.66),rk='grip',shadow=.4,fx=lambda c,P:(helm(c,P),axe(c,*handpt(P,(.21,.66)),1.0,10+3*math.sin(t*5)),P.hand(V(.21,.66),(-.2,.97),'grip',1,1.1)))
    s.put(EP['v'],720,1290,1010,by=0,mouth='smile' if t<1.28 else 'dot' if t<2.0 else 'flat',lh=(-.10,.47),rh=(.07+.008*w,.475),rk='grip',lk='flat',**h);s.prop(lambda c:(desk_(c,720,860,1.15),slate(c,735,800,.95,-3,'A B C'),pen_(c,790+8*w,772,.8)));return s.done()
def pen_(c,x,y,k):c.save();c.translate(x,y);c.scale(k,k);c.rotate(30);fl(c,P_([(-7,-76),(7,-76),(7,24),(0,42),(-7,24)]),'F4E6C4',5);c.restore()
DOC=Th(age='man',hair=None,eye='C8A83A',top='blazer',topc='2A2434',tie=None,under='2A2434',legc='2A2434',shoe=('1A1424','1A1424'),btn='8A7A5A')
def beak(c,P):
    o=P.P(P.hd);x,y,R=o.x(),o.y(),P.a['R']*P.k;c.save();c.translate(x,y);c.rotate(P.tilt);z=skia.Path();z.addOval(skia.Rect(-R*1.06,-R*1.02,R*1.06,R*1.08));fl(c,z,'E4D6B4',P.lw);z=smp([V(-R*.42,-R*.02),V(-R*1.3,R*.34),V(-R*2.1,R*1.02),V(-R*1.25,R*.92),V(-R*.30,R*.66),V(R*.14,R*.34)],1,.7);fl(c,z,'CDBB90',P.lw);[c.drawLine(-R*.55-R*.3*j,R*.18+R*.16*j,-R*.48-R*.3*j,R*.70+R*.04*j,skia.Paint(AntiAlias=True,Color=C(LN_,.6),StrokeWidth=P.lw*.6)) for j in range(3)]
    for q in(-.48,.34):z=skia.Path();z.addCircle(q*R,-R*.16,R*.27);fl(c,z,'2E5A4A',P.lw);z=skia.Path();z.addCircle(q*R-R*.08,-R*.26,R*.07);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.9)))
    fl(c,rr(-R*1.55,-R*.78,R*1.55,-R*.56,R*.1),'1E1828',P.lw);fl(c,rr(-R*.86,-R*1.62,R*.86,-R*.70,R*.14),'2A2236',P.lw);c.drawRect(skia.Rect(-R*.86,-R*.98,R*.86,-R*.80),skia.Paint(Color=C('6A5A3A')));c.restore()
def B9(t,i,d):   # the plague
    im,M=cam(old('plague',0,1.25),1.12+.06*t/d,860,560);s=Scn(im,M,(.72,.96,.97));u=ez((t-.30)/.45);p=act(t,[(0,0,dict(hy=52,by=0,tilt=0.,look=(.2,.6),lid=1.,brow=.9)),(.55,.2,dict(tilt=-7.)),(1.05,.15,dict(hy=0,look=(0,0),lid=.6,brow=.2,tilt=0.))]);X=720-70*u
    s.put(DOC,1210+5*math.sin(t*3),1380,1230,hy=-20,by=-32,blank=1,tilt=-7+5*math.sin(t*4),lean=-5,lh=(-.20,.56),lk='point',la=168,rh=(.13,.44),fx=beak);s.put(EP['p'],X,1290,1010,mouth='wob',lh=(-.08,.47),rh=(.08,.47),**p);s.prop(lambda c:(desk_(c,X,860,1.15),slate(c,X+20,800,.95,-3,'A B C')))
    y=np.exp(-((_y-900)/230)**2)*(.30+.10*np.sin(_x/260+t*1.4)+.07*np.sin(_x/120-t*2));s.im=s.im*(1-y[...,None])+np.float32([120,190,176])*y[...,None];return s.done()
NAP=Th(age='man',hair=None,eye='3A3A7A',top='blazer',topc='26408E',tie=None,under='FBF7F0',legc='F4EEDC',shoe=('1A1424','1A1424'),btn='F2C14E',tache='4A3226')
def bicorne(c,P,sc=1.):
    o=P.P(P.hd);x,y,R=o.x(),o.y(),P.a['R']*P.k;c.save();c.translate(x,y);c.rotate(P.tilt);c.scale(sc,sc);z=smp([V(-R*1.55,-R*.42),V(-R*1.30,-R*.98),V(-R*.62,-R*1.62),V(0,-R*1.84),V(R*.62,-R*1.62),V(R*1.30,-R*.98),V(R*1.55,-R*.42),V(R*.8,-R*.66),V(0,-R*.76),V(-R*.8,-R*.66)],1,.8);fl(c,z,'1E2450',P.lw);z=smp([V(-R*1.42,-R*.50),V(-R*.6,-R*1.44),V(0,-R*1.64),V(R*.6,-R*1.44),V(R*1.42,-R*.50)],0,.8);c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,Color=C('E8B03A'),StrokeWidth=P.lw*1.3))
    for r,col in((.27,'2E4EA8'),(.18,'FBF7F0'),(.09,'D8343E')):z=skia.Path();z.addCircle(0,-R*1.18,R*r);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(col)))
    z=skia.Path();z.addCircle(0,-R*1.18,R*.27);c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,Color=C(LN_),StrokeWidth=P.lw*.8));c.restore()
def flag_(c,x,y,k,t,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,rr(-7,-330,7,60,4),'E8B03A',6);f=lambda u:9*math.sin(u*5-t*13)*u
    for j,col in enumerate(('2E4EA8','FBF7F0','D8343E')):q=[(7+62*(j+a/4),-322+f((j+a/4)/3)) for a in range(5)];fl(c,P_(q+[(a,b+150) for a,b in q[::-1]]),col,0)
    q=[(7+186*a/12,-322+f(a/12)) for a in range(13)];c.drawPath(P_(q+[(a,b+150) for a,b in q[::-1]]),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,Color=C(LN_),StrokeWidth=7,StrokeJoin=skia.Paint.kRound_Join));c.restore()
MOB=[dict(CLS[j],age=a,bag=None) for j,a in((0,'woman'),(2,'man'),(3,'man'),(7,'woman'),(8,'man'),(11,'woman'))]
def B10(t,i,d):   # it was going really well
    h=1.62;e=t-h;im,M=cam(old('france'),1.10+.05*t/d+(.06*over(e/.16) if e>0 else 0),860,560,0 if e<0 else 10*math.exp(-e*6)*math.sin(e*60));s=Scn(im,M,(.94,.97,1.0))
    if e>0:
        for j,o in enumerate(MOB):x=(150,390,1010,1230,1560,1790)[j];u=over(min(1,max(0,e-.03*j)/.2));b=abs(math.sin(t*9+j*1.3));s.put(Th(**o),x,1180+300*(1-u)-22*b,860,hy=(50,-30,-20,-58,20,-46)[j]+10*math.sin(t*5+j),by=(24,0,-8,-30,6,-24)[j],mouth=(.7+.4*b,1.1,.4),lid='happy' if j%2 else 1.,brow=.5,rh=(.17,.80+.02*b),rk='grip',lh=(-.10,.46),shadow=.3,fx=lambda c,P,j=j:(flag_(c,*handpt(P,(.17,.80)),.80,t+j,4*math.sin(t*7+j)),P.hand(V(.17,.80),(-.1,1),'grip',1,1.)))
        u=over(min(1,e/.2));s.put(NAP,1380,1560-260*(1-u),1180,hy=-30+34*ez((e-.9)/.25),by=-26,tilt=-8+3*math.sin(t*12),lean=-4,mouth=(.9+.3*math.sin(t*17),1.25,.1),ang=8,look=(-.5,.3),lh=(-.20,.80),lk='point',la=100,rh=(.02,.50),rk='flat',shadow=.3,fx=lambda c,P:bicorne(c,P))
    p=act(t,[(0,0,dict(hy=6,by=0,tilt=-3.,look=(.1,-.6),lid=.85,brow=.3)),(.45,.25,dict(hy=-22,tilt=6.,look=(.2,.1),lid=.7,brow=.6)),(h+.02,.10,dict(hy=54,tilt=-4.,look=(.2,.6),lid=1.,brow=1.2)),(h+.40,.14,dict(hy=-50)),(h+.85,.16,dict(hy=0,look=(0,0),lid=.55,brow=.1,tilt=3.))]);hat=e>.72
    def f(c,P):
        if hat:bicorne(c,P,.72+.10*ring(e-.72,18,6))
    s.put(EP['f'],720,1290,1010,mouth=('smile' if t<h else 'dot' if e<.85 else 'flat'),lh=(-.10,.47),rh=(.10,.50),rk='grip',lk='flat',fx=f,**p);s.prop(lambda c:(desk_(c,720,860,1.15,'A8703C'),slate(c,800 if t<h else 800,760-60*over(min(1,max(0,t-.5)/.2)),1.0,5,'A+','F8F2E0','C8343E')));return s.done()
# ---------------------------------------------------------------- the photo, the mark, four years
def photo():
    if 'ph' not in _i:
        S=skia.Surface(1500,1000);c=S.getCanvas();c.clear(C('BFAE8E'));g=skia.Path();g.addRect(skia.Rect(0,620,1500,1000));c.drawPath(g,skia.Paint(Color=C('9A8868')));[fl(c,rr(120+330*q,90,330+330*q,420,8),'8A7A62',6) for q in range(4)]
        for r_,(y,n,H_) in enumerate(((820,7,560),(1050,6,640))):
            for j in range(n):
                if (r_,j)==(1,3):continue
                o=CLS[(j*5+r_*4)%12];Th(**dict(o,bag=None,top='jumper',topc=('7A6A5A','9A8A72','5A4E44')[j%3],stripe=None,check=None)).draw(c,130+205*j+110*r_,y,H_,shadow=0,mouth='flat' if j%3 else 'smile',lid=.9,lh=(-.05,.45),rh=(.05,.44))
        m=lay(S)[...,:3].copy();S2=skia.Surface(1500,1000);c=S2.getCanvas();c.clear(0);Th(**dict(INKU,top='jumper',topc='6A5A4A')).draw(c,855,1050,640,shadow=0,tilt=-22,lid=0.,mouth=(1.2,1.3,0),lh=(-.05,.45),rh=(.05,.60));q=lay(S2);q=cv2.blur(cv2.blur(q,(61,9)),(27,13));a=q[...,3:]/255;m=m*(1-a)+q[...,:3];g=m.mean(2,keepdims=True);m=(g*.92+m*.08)*np.float32([.66,.88,1.02])+np.float32([10,14,16]);n_=np.random.default_rng(2).normal(0,7,m.shape[:2])[...,None];m=m+n_;yy,xx=np.mgrid[0:1000,0:1500];m*=(1-.35*np.clip(np.hypot(xx/1500-.5,yy/1000-.5)*1.6-.45,0,1))[...,None];_i['ph']=cv2.copyMakeBorder(m.astype(np.float32),46,120,46,46,cv2.BORDER_CONSTANT,value=(196,222,238))
    return _i['ph']
def B11(t,i,d):   # i want the photo
    im,M=cam(hb('G',7.),1.3,960,500);s=Scn(im,None,EV);p=photo();z=.94+.10*ez(t/d);u=over(min(1,t/.2));cx,cy=790-60*ez((t-.5)/.8),640;r=math.radians(-4+1.5*math.sin(t*2));c_,s_=math.cos(r)*z,math.sin(r)*z;A_=np.float32([[c_,-s_,0],[s_,c_,0]]);A_[:,2]=V(960,560+500*(1-u))-A_[:,:2]@V(cx,cy);P_2=cv2.warpAffine(p,A_,(W,H),flags=cv2.INTER_LINEAR);a=cv2.warpAffine(np.ones(p.shape[:2],np.float32),A_,(W,H))[...,None];sh=cv2.GaussianBlur(a[...,0],(0,0),22)[...,None];s.im=s.im*(1-.5*np.roll(sh,(18,14),(0,1)));s.im=s.im*(1-a)+P_2*a*np.float32([.84,.93,1.0])
    o=A_[:,:2]@V(30,760)+A_[:,2];q=A_[:,:2]@V(1560,800)+A_[:,2];S,c=s.canvas();armd(c,(-260,1330),(min(140,float(o[0])-20),900),150,40,'grip',1.7);armd(c,(2200,1330),(max(1790,float(q[0])+10),900),150,140,'grip',1.7,-1);s.over(S);return s.done()
def B12(t,i,d):   # see you next year
    im,M=cam(hb('I',2.),1.12+.40*ez(t/d),980,500);s=Scn(im,M,EV);p=act(t,[(0,0,dict(hy=4,by=4,tilt=-3.,look=(0,-1.),lid=.85,brow=.9,pitch=-.06)),(.95,.4,dict(hy=40,by=14,tilt=4.,look=(.2,.8),lid=.95,pitch=.06)),(2.0,.35,dict(hy=12,look=(.1,.3),lid=.8,tilt=6.,pitch=0.))]);s.put(I_,980,1620,1400,shadow=0,mouth=say('i4',-1.44,t,.2,'smile'),lh=(-.05,.45),rh=(.05,.44),sway=.04*math.sin(t*2.4),cord=.004*math.sin(t*2.4),**p);return s.done()
def B13(t,i,d):return gcu(t,d,'g3',.08,1.50,1.78,500,1230,'R',neck=1.-.16*ez(t/1.2),lid=.72,ang=-7,look=(-.7,.1),brow=.9,tilt=5).done()
def B14(t,i,d):   # four hundred years of pencil
    im,M=cam(hb('D'),1.10+.34*ez(t/d),470,520);s=Scn(im,M,EV);u=ez((t-.25)/.7);x=450+190*u;y=547-3*math.sin(t*31)*(0<u<1);s.prop(lambda c:c.drawLine(450,547,float(x),547,skia.Paint(AntiAlias=True,Color=C('1A1030'),StrokeWidth=8)));S,c=s.canvas();P=I_
    c.save();c.translate(x,y);c.rotate(-36);fl(c,P_([(0,0),(34,-13),(230,-13),(230,13),(34,13)]),'F2B93A',6);fl(c,P_([(0,0),(34,-13),(34,13)]),'F4DCB0',5);fl(c,P_([(230,-13),(262,-13),(262,13),(230,13)]),'E8708E',6);c.restore()
    c.save();c.translate(x+150,y-92);c.scale(1.15,1.15);z=skia.Path();z.moveTo(1500,40);z.quadTo(420,190,26,-6);[c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(q),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)) for q,w in((LN_,110),(GS,94))];[fl(c,P_([(-26,-34+30*q),(-26,-12+30*q),(-58,-20+30*q)]),'F4E8C8',5) for q in(0,1,2)];c.restore();s.over(S);return s.done()
AGE=[dict(age='kid',hair='curt',hairc='8A4A2A',top='hoodie',topc='4A8A5A',cord='FFFFFF',legc='3A4680',shoe=('F6F3FA',)*2),dict(age='man',hair='curt',hairc='8A4A2A',top='jumper',topc='4A8A5A',legc='3A4680',shoe=('F6F3FA',)*2),dict(age='man',hair='curt',hairc='8A4A2A',top='blazer',topc='4A6A5A',tie='C8443E',legc='3A3450',shoe=('5A3A2A',)*2,tache='8A4A2A'),dict(age='man',hair='sides',hairc='C8C0CC',top='blazer',topc='5A6A5A',tie='8A3E3E',legc='3A3450',shoe=('5A3A2A',)*2,tache='C8C0CC',glasses=1)]
AP=[Th(**a) for a in AGE]
def B15(t,i,d):   # about four years anywhere, and then people start to notice
    k=min(3,int(t/.50));u=t-k*.50;im,M=cam(plate('../bld/ft/A.png',1.5,(1.06,1.0,.94,1.02)[k]),1.14+.035*t+(.06*(1-over(u/.14))),900+14*t,560);s=Scn(im,M,(.945,.97,1.));pop=1+.05*ring(u,24,9);H_=(960,1075,1105,1085)[k];lk=k==3 and t>1.95
    s.put(AP[k],1190,1230,H_*pop,hy=(-16,-30,-52,-50)[k]-(10*ez((t-1.95)/.2) if k==3 else 0),by=(-6,-10,-18,-24)[k],mouth='smile' if k<2 else 'flat' if k==2 else ('flat' if not lk else 'dot'),look=(-.1,0) if k<2 else (-.2,-.3),lid=1. if k<2 or lk else .7,brow=.2+.45*k,lean=-6 if lk else 0,sway=.08*math.sin(t*5),tilt=-4*(k>1)+1.6*math.sin(t*5.2),**(dict(lh=(-.05,.46),rh=(.06,.45)) if k<2 else dict(lh=(.066,.520),rh=(-.060,.492),lk='fist',rk='fist') if k==2 else dict(lh=(-.03,.66),lk='fist',rh=(.05,.50))))
    s.put(I_,720,1230,1010,hy=(4 if not(lk and t>2.3) else 4+48*ez((t-2.3)/.16)),by=4,mouth='smile',lid=1.,look=(.1,.1),brow=.1+(.7 if lk and t>2.3 else 0),lh=(-.145,.41),rh=(.145,.41),sway=.08*math.sin(t*4.4),cord=.006*math.sin(t*4.4),tilt=2+1.4*math.sin(t*4.4));return s.done()
def B16(t,i,d):return gcu(t,d,'g4',.06,1.45,2.20,355,1265,'R',neck=.95+.12*ez(t/2),lid=.58,ang=11,look=(-.5,0),brow=0.,tilt=-3+2*math.sin(t*3)).done()
def B17(t,i,d):   # that night. like venice
    s=table_g(t,1.04,1.14,d,960-40*ez(t/d),560);m=say('g4',-2.50,t,0,'flat');p=act(t,[(0,0,dict(hy=54,tilt=2.,look=(.2,0),brow=.6,lid=1.)),(.75,.3,dict(hy=14,tilt=-5.,look=(.1,-1.),brow=1.)),(1.5,.3,dict(hy=52,tilt=0.,look=(.2,0),lid=.85))]);s.put(I_,370,1600,1230,shadow=0,by=26,mouth='sad' if t<1.5 else 'flat',lh=(-.05,.45),rh=(.06,.45),**p);s.prop(lambda c:(gz(c,GX+230,GY,780),gerald(c,GX+230,GY,780,t,neck=.8,lid=.6,ang=6,look=(-.8,.1),mouth=m,nod=m[0]*.8 if isinstance(m,tuple) else 0)));return s.done()
def B18(t,i,d):
    im,M=cam(hb('I',2.),1.46+.04*t,980,480);s=Scn(im,M,EV);p=act(t,[(0,0,dict(hy=46,by=14,tilt=3.,look=(.2,0),lid=.85,brow=.6)),(.3,.3,dict(hy=22,tilt=-3.,look=(.2,-.7)))]);s.put(I_,980,1700,1500,shadow=0,mouth=say('i5',.06,t,-.2,'sad'),lh=(-.05,.45),rh=(.05,.44),**p);return s.done()
def B19(t,i,d):   # you shake on it. it takes a while
    s=table_g(t,1.0,1.10,d,980,600);u=min(1,t/2.50);u=.10+.90*u;ax=.0;tgt=V(1330,720);a0=V(GX-130+104*1.9,GY-70);hx,hy=a0[0]+(tgt[0]-a0[0]-58)*u,a0[1]+(tgt[1]-a0[1])*u-40*math.sin(u*3.1);e=t-2.55;sh=18*math.sin(e*15)*math.exp(-e*3) if e>0 else 0
    p=act(t,[(0,0,dict(hy=-50,tilt=-2.,look=(-.2,0),lid=.9,brow=.3,pitch=0.)),(.7,.3,dict(hy=10,tilt=-8.,look=(-.1,1.),lid=.7,pitch=.10)),(1.3,.35,dict(hy=-30,tilt=8.,look=(-.2,-.6),lid=.38,brow=.5,pitch=0.)),(2.44,.10,dict(hy=-52,tilt=-3.,lid=1.,brow=1.,look=(-.2,0)))]);X,Y,H_=1660,1640,1260;q=((tgt[0]+34-X)/H_,(Y-tgt[1]-sh)/H_)
    s.put(I_,X,Y,H_,shadow=0,by=-26,mouth='smile' if t<.9 or t>2.5 else ((.9,1.,0) if 1.35<t<1.95 else 'flat'),rh=(.10,.44),lh=q,ltop=1,lk='open' if t<2.5 else 'grip',la=168,**p);k=1.9*400;A=(((hx-(GX-130))/1.9),((hy+sh-GY)/1.9));s.prop(lambda c:(gz(c,GX-130,GY,k),gerald(c,GX-130,GY,k,t,neck=.85,lid=.6,look=(.6,0),ang=2,arm=A,mouth='flat')))
    if t>=2.5:S,c=s.canvas();I_.c=c;I_.hand(V(*q),(-.98,-.1),'grip',-1,1.05);s.over(S)
    return s.done()
def B20(t,i,d):   # monday
    im,M=cam(hb('I'),1.10+.10*ez(t/d),820-120*ez(t/d),540);s=Scn(im,M,EV);g=np.exp(-((_x-170)/330)**2)*.55*ez((t-.35)/.35);p=stride(.05+t*.42,-1);p.update(mouth='smile',lid='happy' if t>.9 else .9,hy=-52+70*ez((t-.85)/.2),look=(0,0));X=1160-370*t;s.put(IB,X,1180,900,**p);s.im=s.im*(1-g[...,None]*.8)+np.float32([190,232,255])*g[...,None];return s.done()
if __name__=='__main__':render_main(globals(),ORDER)
