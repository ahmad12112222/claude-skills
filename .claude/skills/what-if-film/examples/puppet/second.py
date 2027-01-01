"""DAD NINJA, clip two: the remote, Duke, and the bubble wrap.   second.py - [shot.frame,..]  |  second.py run"""
import sys;AV=sys.argv[:];sys.argv=['x','x']
src=open('first.py').read().split("\nR25=lambda x")[0];exec(src);sys.argv=AV
from dog import duke
nN=lambda a,b:('nar2',a,b);nD=lambda a,b:('dad2',a,b)
CUE=dict(xmas=nN(.07,3.15),easter=nN(4.98,6.76),press=nN(8.23,9.45),nocart=nD(.23,1.24),duke=nN(10.97,13.0),post=nN(14.26,15.71),leaves=nN(16.68,17.34),tues=nN(18.40,19.27),bday=nD(3.15,5.18),asleep=('ink2',.27,1.14),wake=nD(6.51,7.47),first=nN(20.67,21.44),tree=nN(21.66,22.78),second=nN(23.88,24.71),chases=nN(24.95,25.76),trous=nD(8.42,11.08),slow=nN(26.88,27.98),inn=nN(29.22,30.04),stop=nN(30.56,31.03),out=nN(31.85,32.62),step=nN(33.19,33.74),happy=('ink2',2.74,3.52),morning=nN(34.78,36.02),hat=nN(36.28,37.82),never=nN(38.84,40.26),wrap=nN(41.24,43.29),why=('mum2',.21,1.49),what=nD(11.78,12.11),warm=nD(12.41,12.99),no=('mum2',2.89,3.29),dont=('mum2',3.78,4.65),bisc=nN(44.20,45.68),cross=nN(45.93,47.04),hear=nD(13.96,15.47),summer=nN(48.15,48.76),dark=nN(48.99,49.96),well=nN(50.75,51.45),sand=nN(52.09,52.98),think=nN(53.87,55.79),socks=nD(17.70,18.48))
CL_={k:v[2]-v[1] for k,v in CUE.items()}
def cue(k,at,t,*a):f,x,y=CUE[k];return say(f,x,y,at,t,*a)
CAM.update(K=((-.35,-5.9,1.45),(-.35,1.3,1.22),30),D=((1.15,-2.1,.78),(1.62,1.4,.66),36),U=((-2.0,-2.9,1.25),(-1.95,1.4,2.35),32),H=((0,-3.55,1.28),(0,3.0,.92),25),L=((.30,-2.3,.17),(-.02,3.0,.40),27),X=((5.4,1.35,1.12),(-1.2,1.35,1.02),31),J=((-.10,3.2,1.12),(.62,5.4,.95),36),P=((2.0,-7.0,1.55),(2.0,1.5,1.12),17))
at1=at
def at(cm,x,y,z=0.):
    if cm!='P':return at1(cm,x,y,z)
    a,b,k=at1(cm,x,y,z);r=4188/1920;return 2094+(a-960)*r,540+(b-540)*r,k*r
K5=dict(INKU,age='small');ink=Pup(**K5);jam=Pup(**dict(INKH,age='small',topc='E2463E',legc='3E4A9A'));boot=Pup(**dict(INKH,age='small',topc='E2463E',legc='3E4A9A',shoe=('F6C445','F6C445'),well=1));postie=Pup(age='man',hair='peak',hairc='5A3A2A',eye='3E8AE8',top='blazer',topc='D8323E',tie='2A1D55',legc='2E3A6A',shoe=('2A1D55','2A1D55'),ears=1);dbx=Pup(**dict(DAD,legc=SK,boxers=1))
def gk(d,sd=1,run=0,age='small',**k):w=gait(d,sd,run,age=age);w.update(k);return w
def word(c,s,x,y,z,col,t,rot_=0,hold=.8):
    if t<0 or t>hold:return
    e=back(t/.12,2.4) if t<.12 else 1.;f=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),z);w=f.measureText(s);c.save();c.translate(x,y);c.rotate(rot_);c.scale(e,e);c.drawString(s,-w/2,z*.36,f,Pt(LN,1,z*.24));c.drawString(s,-w/2,z*.36,f,Pt('FFFFFF',1,z*.10));c.drawString(s,-w/2,z*.36,f,Pt(col));c.restore()
def santa(c,p):h=p.h;p.c=c;z=p.path([h(-.80,.62),h(-.62,1.18),h(-.05,1.62),h(.66,1.70),h(1.12,1.36),h(1.24,.98),h(1.02,.92),h(.86,1.14),h(.80,.62)],1,.9);p.shape(z,'E2263C',edge=.03);z=p.path([h(-1.0,.50),h(-1.0,.80),h(0,.96),h(1.0,.80),h(1.0,.50),h(0,.64)],1,1.);p.shape(z,'FFFFFF',SKD,edge=.014);z=p.oval(h(1.16,.86),p.a['R']*.22,p.a['R']*.22);p.shape(z,'FFFFFF',SKD,edge=.012)
def bunny(c,p,w=0.):
    h=p.h;p.c=c
    for q in(-1,1):z=p.path([h(q*.16,.92),h(q*.20+w*.3,1.50),h(q*.44+w,1.98),h(q*.66+w,1.86),h(q*.60+w*.4,1.36),h(q*.46,.84)],1,1.);p.shape(z,'FFFFFF',SKD,edge=.016,inner=lambda:p.fill(p.path([h(q*.28,1.06),h(q*.32+w*.4,1.52),h(q*.48+w,1.80),h(q*.50+w*.4,1.36),h(q*.40,1.02)],1,1.),'F6A0C0'))
    p.ln([h(-.62,.78),h(0,1.0),h(.62,.78)],2.0,'F0508A')
def hatprop(c,x,y,s,r=0):c.save();c.translate(x,y);c.rotate(r);duke.c=c;duke.k=s;duke.org=V(0,0);duke.lw=max(2,s*.012);duke.hd=V(0,-.30);duke.tilt=0;duke.a['R']=.27;R=.27;h=duke.h;z=duke.path([h(-.40,.86),h(.02,1.86),h(.42,.86),h(0,.78)],1,.12);duke.shape(z,'F0508A','7A1A6A',edge=.016,inner=lambda:[duke.fill(duke.path([h(-.6,.80+.30*j),h(.6,1.02+.30*j),h(.6,1.15+.30*j),h(-.6,.93+.30*j)],1,0),'F6C445') for j in range(4)]);z=duke.path([h(.02+.17*(1+.35*(i%2))*math.cos(i*math.pi/8),1.88+.17*(1+.35*(i%2))*math.sin(i*math.pi/8)) for i in range(16)],1,.3);duke.shape(z,'35C0D8',edge=.006,w=.9);c.restore()
def fairy(c,t):
    for i in range(26):x=-20+i*80;y=70+46*math.sin(i*.62)+18*math.sin(i*.31);x2=x+80;y2=70+46*math.sin((i+1)*.62)+18*math.sin((i+1)*.31);c.drawLine(x,y,x2,y2,Pt('2E6A4A',1,6));q=('FF5A6A','FFD24A','4AC8F0','7AE07A')[i%4];g=.5+.5*math.sin(t*7+i*1.7);c.drawCircle(x,y+20,34,Pt(q,.55*g,0,14));c.drawCircle(x,y+18,13,Pt(q));c.drawCircle(x,y+18,13,Pt(LN,1,4))
# ---------------------------------------------------------------- the remote
def p1(c,t):   # every single brick, with his eyes shut
    x,y,H_=lying(c,t,'F',snz=.5);bricks(c,t,20,.92,0);D=t*.62+.1;w=gk(D,-1,lid='happy',mouth='smile',tilt=0);w['turn']=-.6;ink.draw(c,1720-t*.62*720,1030,720,**w);santa(c,ink);fairy(c,t)
def p2(c,t):   # his feet.  between, between, between
    for x,y,r,s,q in((180,980,-12,84,1),(560,1010,18,80,3),(1010,985,-8,84,5),(1420,1010,18,82,2),(1790,985,-20,84,0),(360,800,8,56,4),(790,790,-14,54,0),(1240,800,20,56,3),(1650,790,-6,54,1)):
        if s<60:brick(c,x,y,s,BC[q],r)
    X=1500-t*820;ink.draw(c,X,930,1500,**gk(t*820/1500+.05,-1,arm=0,lh=(-.03,.30),rh=(.03,.30)))
    for x,y,r,s,q in((180,980,-12,84,1),(560,1010,18,80,3),(1010,985,-8,84,5),(1420,1010,18,82,2),(1790,985,-20,84,0)):brick(c,x,y+20,s,BC[q],r)
def rem(c,x,y,s,r):c.save();c.translate(x,y);c.rotate(r);rr(c,-.16*s,-.55*s,.32*s,1.0*s,.07*s,'2E2A5C',max(3,.03*s));c.drawCircle(0,-.42*s,.07*s,Pt('E2263C'));[c.drawCircle((-.08+.08*i)*s,(-.22+.12*j)*s,.028*s,Pt(('9A8CE0','F6C445')[(i+j)%2])) for i in range(3) for j in range(3)];c.restore()
def p3(c,t):   # got it
    x,y,H_=lying(c,t,'S',rem=0 if t>.92 else 1,snz=1.);up=t>.92;X,Y=1075,1190;X,Y=LYH[0]+.245*740,LYH[1]+.31*740;px=K([(0,X+255),(.30,X)],t,.24);hh=(-.25+K([(0,0),(.62,.03),(.92,0)],t),.31) if not up else (.16,.80);ink.draw(c,px,Y,740,turn=K([(0,-.5),(.92,.1)],t),lid=St([(0,1.),(1.06,'happy')],t),mouth=St([(0,'dot'),(.94,(.9,1.1,.9))],t),lh=hh if not up else (-.13,.30),rh=(.13,.30) if not up else (.27,.66),lk='grip' if not up else 'fist',rk='fist',le=-1,re=1 if not up else -1,lean=K([(0,-9),(.92,0)],t),bob=K([(0,0),(.92,.10,.16),(1.12,0)],t),sweat=((.5,.6),) if not up else ());bunny(c,ink,.12*math.sin(t*8))
    q=[*ink.P((.262,.665))]
    if up:remH(ink,c,(.27,.66),(.1,1),170,-1,1.,'r')
    if up:[c.drawLine(q[0]+math.cos(a)*90,q[1]-40-math.sin(a)*90,q[0]+math.cos(a)*(90+60*min(1,(t-.92)/.15)),q[1]-40-math.sin(a)*(90+60*min(1,(t-.92)/.15)),Pt('F6C445',1,12)) for a in np.linspace(.2,2.9,7)]
def thumb(c,t):   # one button
    d=K([(0,0),(.95,1.,.07),(1.10,.25)],t,.1);c.save();c.translate(960,600);c.rotate(-7);rr(c,-250,-470,500,1250,90,'2E2A5C',16);c.drawLine(-190,-400,-190,200,Pt('8E84D8',.8,16));q=8*d;c.drawCircle(0,-250+q,96,Pt('8A1024'));c.drawCircle(0,-262+q*2,90,Pt('E2263C' if d<.6 else 'FF6A78'));c.drawCircle(0,-262+q*2,90,Pt(LN,1,13));c.drawCircle(-28,-292+q*2,16,Pt('FFFFFF',.8));[(c.drawRoundRect(skia.Rect.MakeXYWH(-180+130*i,-90+130*j,100,84),24,24,Pt(('9A8CE0','F6C445','6AC8E0')[(i+j)%3])),c.drawRoundRect(skia.Rect.MakeXYWH(-180+130*i,-90+130*j,100,84),24,24,Pt(LN,1,10))) for i in range(3) for j in range(5)];c.restore()
    z=ink;z.c=c;z.k=3600;z.lw=12;z.sd=0;y=338-150*(1-d);tx,ty=930,y+118;hx,hy=tx+330,ty+90;p=skia.Path();p.moveTo(hx+60,hy+10);p.quadTo(1640,hy+60,2100,hy+330);c.drawPath(p,Pt(LN,1,214));c.drawPath(p,Pt(SK,1,190));c.drawPath(p,Pt(SKD,.6,40,20));z.org=V(hx,hy);z.hand((0,0),(-1,.26),'point',-1,z=1.);z.org=V(0,0)
    word(c,'CLICK',470,300,210,'F6C445',t-.97,-10,1.)
def p5(c,t):ink.draw(c,930,1730,1400,turn=0,lid=K([(0,1.),(.5,.42)],t),eye=K([(0,1.2),(.5,1.)],t),brow=K([(0,1.),(.5,-.2)],t),mouth='flat',sway=.03*math.sin(t*4),tilt=0);bunny(c,ink,K([(0,0),(.42,.40)],t,.3));word(c,'.  .  .',1450,420,170,'FFFFFF',t-.12,0,2)
def p4(c,t):h9(c,t)
# ---------------------------------------------------------------- Duke
def dk(c,cm,x,y,m,t,**k):X,Y,s=at(cm,x,y);return getattr(duke,m)(c,X,Y,.86*s,t=t,**k)
def d1(c,t):   # something breathes in there
    X,Y,s=at('D',1.55,1.12,.40);u=K([(0,0),(.7,1.)],t,.3);o=min(1,max(0,(t-.35)/.12))
    if t<1.18:[c.drawOval(skia.Rect.MakeXYWH(X+q*62-34,Y-26*o,68,52*o),Pt('F2B01E',.95)) for q in(-1,1)];[c.drawOval(skia.Rect.MakeXYWH(X+q*62-13,Y-22*o,26,44*o),Pt(LN)) for q in(-1,1)];[c.drawLine(X+q*108,Y-62,X+q*26,Y-22,Pt('1E1220',1,30)) for q in(-1,1)]
    else:d=t-1.18;X,Y,s=at('D',1.55,.95);duke.sit(c,X,Y+40*(1-back(min(1,d/.2)))+20,.98*s,t=t,lid=.55,ang=20,mouth=K([(0,1.),(.30,0)],d),ear=K([(0,.5),(.3,0)],d))
    for q in(-1,1):
        v=(t*1.3)%1
        if t<1.18:c.drawCircle(X+q*(40+90*v),Y+92+20*v,14+34*v,Pt('FFFFFF',.30*(1-v),0,14))
def letters(c,t,x,y,n=12):
    r=np.random.default_rng(7)
    for i in range(n):a=r.uniform(.4,2.7);v=r.uniform(500,1000);X=x+math.cos(a)*v*t*.7;Y=y-math.sin(a)*v*t+900*t*t;c.save();c.translate(X,Y);c.rotate(r.uniform(0,360)+t*400*(r.random()-.5));rr(c,-34,-22,68,44,4,'FFFFFF',4,0);c.drawLine(-34,-22,0,6,Pt(LN,1,3));c.drawLine(34,-22,0,6,Pt(LN,1,3));c.restore()
D2L=0.
def d2(c,t):   # postmen
    X,Y,s=at('K',1.9,.6);H_=1.74*s;j=t-.30;Yb=at('K',.2,.4);dk(c,'K',.55,.35,'stand',t,lid=1.,ang=24,mouth=.45+.55*(math.sin(t*26)>0),bark=max(0,math.sin(t*26)),ear=.5,crouch=.3)
    if j<0:postie.draw(c,X+80,Y,H_,turn=-.3,lid='happy',mouth='smile',rh=(.13,.52),rk='flat',ra=20,lh=(-.02,.52),lk='flat')
    else:u=j/.9;c.save();x,y=X+80+620*u,Y-520*math.sin(min(1,u)*2.4)-40;c.rotate(260*u,x,y-H_*.5);postie.draw(c,x,y,H_,turn=.2,lid=1.,eye=1.2,brow=1.,mouth=(1.,1.1,-.5),lh=(-.34,.92),rh=(.34,.92),lk='open',rk='open',la=120,ra=60,le=1,re=-1,shadow=0,walk=1,lft=(-.16,.05),rft=(.16,.08));c.restore();letters(c,j,X+80,Y-H_*.55)
    if j>=0:word(c,'WOOF!',760,420,170,'F6C445',j,-8)
def dukeK(c,t):dk(c,'K',.55,.35,'stand',t,lid=1.,ang=24,mouth=.45+.55*(math.sin(t*26)>0),bark=max(0,math.sin(t*26)),ear=.5,crouch=.3)
def d3(c,t):   # one leaf.  the camera never leaves him
    tt=t+SH[[q[0] for q in SH].index(d2)][1];dukeK(c,tt);X,Y,s=at('K',1.9,.6);letters(c,tt-.30,X+80,Y-1.74*s*.55) if tt<1.9 else 0;x0,y0,s0=at('K',1.32,.35,1.25);u=min(1,t/1.5);lx=x0+.16*s0*math.sin(t*4.2)+.25*s0*(1-u);ly=y0+.75*s0*u-.10*s0;c.save();c.translate(lx,ly);c.scale(.46,.46);c.rotate(40*math.sin(t*4.2+1));p=skia.Path();p.moveTo(-60,0);p.quadTo(0,-56,72,0);p.quadTo(0,56,-60,0);p.close();c.drawPath(p,Pt('F2873A'));c.drawPath(p,Pt(LN,1,9));c.drawLine(-90,0,50,0,Pt(LN,1,8));c.restore()
def d3_old(c,t):   # one leaf
    x,y=K([(0,0)],t),0;lx=1610-130*math.sin(t*4.2);ly=330+t*330;dk(c,'D',1.05,.55,'stand',t,lid=1.,ang=26,mouth=.4+.6*(math.sin(t*30)>0),bark=max(0,math.sin(t*30)),ear=.6);c.save();c.translate(lx,ly);c.rotate(40*math.sin(t*4.2+1));p=skia.Path();p.moveTo(-60,0);p.quadTo(0,-56,72,0);p.quadTo(0,56,-60,0);p.close();c.drawPath(p,Pt('F2873A'));c.drawPath(p,Pt(LN,1,7));c.drawLine(-90,0,50,0,Pt(LN,1,6));c.restore()
def d4(c,t):   # Tuesdays
    def hold(h,mx):
        P=[duke.P(q) for q in(h(mx-.62,-.30),h(mx+.62,-.30),h(mx+.70,-1.45),h(mx-.70,-1.45))];p=skia.Path();p.addPoly(P,True);c.drawPath(p,Pt('FBF7F0'));c.drawPath(p,Pt(LN,1,9));p=skia.Path();p.addPoly([P[0],P[1],skia.Point(P[1].x()*.72+P[2].x()*.28,P[1].y()*.72+P[2].y()*.28),skia.Point(P[0].x()*.72+P[3].x()*.28,P[0].y()*.72+P[3].y()*.28)],True);c.drawPath(p,Pt('E2263C'));c.drawPath(p,Pt(LN,1,7));f=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),130);m=(P[2]+P[3])*.5;w=f.measureText('TUE');c.save();c.translate((P[0].x()+P[2].x())/2,(P[0].y()+P[2].y())/2+72);c.drawString('TUE',-w/2,30,f,Pt(LN));c.restore()
    duke.sit(c,960,1420,1080,t=t,lid=.62,ang=24,tilt=15*math.sin(t*24)*(t>.12),ear=.35*abs(math.sin(t*24)),hold=hold)
def bushes(c,t,y=0):   # the hedge they hide behind
    r=np.random.default_rng(3)
    for lay,(col,Y) in enumerate((('2E7A3A',880),('3E9A48',960))):
        p=skia.Path();p.moveTo(-60,1200);x=-60;p.lineTo(-60,Y+y)
        while x<2000:w=r.uniform(110,190);p.quadTo(x+w/2,Y+y-r.uniform(90,150),x+w,Y+y+r.uniform(-20,20));x+=w
        p.lineTo(2000,1200);p.close();c.drawPath(p,Pt(col));c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(p,Pt('14506A',.55,70,28));[c.drawOval(skia.Rect.MakeXYWH(r.uniform(0,1920),r.uniform(Y,1080),34,20),Pt('7AD06A',.8)) for _ in range(26)];c.restore();c.drawPath(p,Pt(LN,1,10))
def d5(c,t):   # go on then
    ink.draw(c,560,1400,960,turn=.4,lid=bl(t,(.5,),K([(0,.8),(1.3,1.)],t)),mouth=St([(0,'flat'),(1.3,'dot')],t),look=(.5,K([(0,.4),(1.0,0)],t)),brow=K([(0,0),(1.3,.9)],t),tilt=K([(0,0),(1.3,-6)],t),shadow=0);m='flat'
    dad.draw(c,1290,1760,1400,turn=-.3,lid=K([(0,.7),(.95,.9)],t),brow=K([(0,.2),(.95,.6)],t),mouth=cue('bday',.06,t,.3,'smile'),look=(-.5,-.3),tilt=K([(0,0),(.2,5),(.95,-5)],t),lh=K([(0,(-.2,.42)),(.90,(-.245,.62))],t,.2),lk='fist',le=1,shadow=0,ltop=1);x,y=[*dad.P(K([(0,(-.2,.42)),(.90,(-.245,.62))],t,.2))];hatprop(c,x,y-30,430,-10) if t>.86 else 0;dad.hand(K([(0,(-.2,.42)),(.90,(-.245,.62))],t,.2),(-.2,1),'fist',1) if t>.86 else 0;bushes(c,t)
def d6(c,t):ink.draw(c,930,1730,1400,turn=.35,lid=.8,brow=K([(0,.3),(.1,.9)],t),ang=-14,mouth=cue('asleep',.06,t,-.4,'flat'),look=(.6,.2),tilt=K([(0,0),(.1,-7)],t),shadow=0);bushes(c,t,60)
def d7(c,t):
    (hx,hy),n=dk(c,'D',1.10,.62,'sleep',t,br=.5-.5*math.cos(t*6));snore(c,n[0],n[1],t,1.6);zed(c,hx+40,hy-180,t)
def d8(c,t):dad.draw(c,960,1980,1720,turn=-.3,lid=.6,brow=K([(0,.2),(.08,.8)],t),mouth=cue('wake',.06,t,.3,'smile'),look=(-.6,-.3),tilt=K([(0,0),(.08,6)],t),shadow=0);bushes(c,t,40)
def d9(c,t):   # closer.  closer.
    e=t>.62;(hx,hy),n=dk(c,'K',1.0,.15,'sleep',t,sleep=0 if e else 1,lid=.45,ang=20,look=(-.8,.4));X,Y,s=at('K',-.45+min(t,.6)*.35,.0);w=gk(t*.4,1) if t<.60 else dict(turn=.6,lid=1.,eye=1.2,brow=1.2,mouth='wob',side=1,bob=0);w.update(rh=(.24,.42),rk='fist',re=-1,rtop=1);ink.draw(c,X,Y,1.12*s,**w);x,y=[*ink.P((.24,.42))];hatprop(c,x,y,210,10)
    if e:word(c,'!',X+20,Y-1.45*s,200,'E2263C',t-.62,8)
def run_(c,t,who,x0,v,sd,gap,Hm,yy=-.25,cm='P',age='small',**k):   # somebody running, and Duke not far behind
    x=x0+sd*v*t;X,Y,s=at(cm,x,yy);H_=Hm*s;w=gk(v*t/Hm+.2,sd,1,age);w.update(k);dx=x-sd*gap;DX,DY,_=at(cm,dx,yy-.05);duke.stand(c,DX,DY,.86*s,flip=sd<0,run=(v*t/1.55)%1,t=t,lid=1.,ang=24,mouth=.35+.45*(math.sin(t*22)>0),tongue=0,bark=0);who.draw(c,X,Y,H_,**w)
    for i in range(5):u=(t*2.6+i/5)%1;c.drawCircle(DX-sd*(.50+1.1*u)*s,DY-(.03+.16*u*(1+i%3))*s,(.05+.09*u)*s,Pt('EFE3BC',.42*(1-u),0,14))
    return X,Y,s
def d10(c,t):run_(c,t,ink,5.4,5.0,-1,1.25,1.12,lid=1.,eye=1.12,brow=1.,mouth=(.9+.1*math.sin(t*30),1.1,-.4),sweat=((.7,.5),(.9,.1)));x=5.4-5.0*t;ink.o.get
def d11(c,t):   # up a tree
    X,Y,s=at('U',-1.60,1.35,2.02);j=abs(math.sin(t*8.5));H_=1.12*s;tb=ink.a['tb'];Yb=Y+8;ink.draw(c,X,Yb+(tb-.055)*H_,H_,turn=.35,shadow=0,lid=1.,eye=1.1,brow=1.1,mouth='wob',look=(.5,1.),sit=.10*j,spread=1.1,lh=(-.185,tb-.015),rh=(.185,tb-.015),lk='fist',rk='fist',ltop=1,rtop=1,le=-1,re=1,bob=.010*j,lean=-4*j,sweat=((-.5,.6),(.62,.5)))
    DX,DY,ds=at('U',-.35,1.0,0);c.save();c.rotate(22,1450,1330-330*j);duke.stand(c,1450,1330-330*j,.95*s,flip=1,t=t,lid=1.,ang=24,mouth=.3+.7*j,ear=.6*j,look=(0,1),brow=.4,tilt=0,sha=0);c.restore();word(c,'WOOF!',1480,330,150,'F6C445',(t%.74),8,.5)
def d12(c,t):   # the second time
    X,Y,s=run_(c,t,dad,-3.2,5.2,1,1.30,1.74,yy=-.2,age='man',lid=1.,brow=1.2,mouth=(1.,1.1,-.5),sweat=((-.7,.5),(-.95,.1)))
def d13(c,t):   # not the trousers
    sc=.92+.10*t;duke.stand(c,1990+40*math.sin(t*9),1330,1000,flip=1,t=t,run=(t*2.4)%1,lid=1.,ang=26,mouth=.4+.5*(math.sin(t*22)>0));q=t*2.4*2*math.pi
    dad.draw(c,800,1960+22*abs(math.sin(q)),1500*sc,turn=.25*math.sin(q*.5),lid=1.,eye=1.15,brow=1.3,ang=-14,mouth=cue('trous',.05,t,-.6,(.9,1.1,-.5)),lh=(-.30+.05*math.sin(q),.80+.05*math.cos(q)),rh=(.30+.05*math.sin(q),.80-.05*math.cos(q)),lk='open',rk='open',la=110,ra=70,le=1,re=-1,sweat=((-.72,.45),(.80,.3),(.2,.78)),tilt=6*math.sin(q),shadow=0,sway=.3*math.sin(q))
def d14(c,t):   # the trousers
    u=t*3.2;X,Y,s=at('K',.25+u,-.6);dbx.draw(c,X,Y,1.74*s,**gk(u/1.74+.1,1,1,'man',lid=1.,brow=1.2,mouth=(1.,1.1,-.5)))
    def hold(h,mx):
        for q in(-1,1):z=duke.path([h(mx+q*.04,-.36),h(mx+q*.50,-.40),h(mx+q*(.62+.1*math.sin(t*14)),-1.60),h(mx+q*(.22+.1*math.sin(t*14)),-1.60)],1,.4);duke.shape(z,'4A4470',edge=.012)
        z=duke.path([h(mx-.52,-.26),h(mx+.52,-.26),h(mx+.52,-.44),h(mx-.52,-.44)],1,.4);duke.shape(z,'5A3A2A',edge=.008)
    dk(c,'K',-.6,-.45,'sit',t,lid='x' if 0 else .5,ang=8,hold=hold,tilt=4*math.sin(t*9),ear=.2)
def d15(c,t):   # so you slow down
    ink.draw(c,930,1760,1400,turn=.2,lid=K([(0,.02),(.62,.6)],t),ang=K([(0,0),(.62,8)],t),mouth='flat',brow=K([(0,.3),(.62,-.2)],t),bob=.012*math.sin(t*5),shadow=0,tilt=0)
def d16(c,t,**k):   # in
    b=min(1,t/.72);b=b*b*(3-2*b);(hx,hy),n=dk(c,'D',1.10,.62,'sleep',t,br=b);[c.drawCircle(n[0]+130-150*((t*1.6+i/4)%1),n[1]-10+30*math.sin(i*2),7+9*((t*1.6+i/4)%1),Pt('FFFFFF',.8*(1-((t*1.6+i/4)%1)))) for i in range(4)]
def d17(c,t):   # stop
    X,Y,s=at('K',-.35,-.1);dk(c,'K',1.15,.15,'sleep',t,br=1.);wo=.6*math.sin(t*16);ink.draw(c,X,Y,1.12*s,side=1,turn=.6,lid=1.,mouth='dot',lft=(-.02,0),rft=(.17,.12),rfr=16,lean=wo,lh=(-.20,.40),rh=(.24,.42),lk='flat',rk='fist',la=170,le=-1,re=-1,rtop=1,sweat=((.5,.6),),walk=1);x,y=[*ink.P((.24,.42))];hatprop(c,x,y,210,10)
def d18(c,t):b=1-min(1,t/.75);(hx,hy),n=dk(c,'D',1.10,.62,'sleep',t,br=b*b*(3-2*b));[c.drawCircle(n[0]+20+170*((t*1.5+i/4)%1),n[1]+26*math.sin(i*2),8+22*((t*1.5+i/4)%1),Pt('FFFFFF',.7*(1-((t*1.5+i/4)%1)),0,5)) for i in range(4)]
def d19(c,t):X,Y,s=at('K',-.35,-.1);dk(c,'K',1.15,.15,'sleep',t,br=0.);D=.27*back(min(1,max(0,(t-.12)/.22)),1.1);w=gk(.30+D,1);w.update(rh=(.24,.42),rk='fist',re=-1,rtop=1,lid=.7,mouth='flat');ink.draw(c,X+D*1.12*s,Y,1.12*s,**w);x,y=[*ink.P((.24,.42))];hatprop(c,x,y,210,10)
def d20(c,t):   # happy birthday
    on=t>.52;(hx,hy),n=dk(c,'D',.98,.62,'sleep',t,br=.5+.4*math.sin(t*4),hat=1 if on else 0);hh=K([(0,(.26,.46)),(.30,(.29,.66)),(.52,(.31,.56),.14),(.80,(.16,.40))],t);ink.draw(c,hx-400,1120,820,turn=.6,side=0,lid=.7,mouth=cue('happy',.42,t,.2,'dot'),rh=hh,rk='fist',re=-1,rtop=1,look=(.5,-.6),lean=K([(0,4),(.52,10),(.85,0)],t),shadow=0)
    if not on:x,y=[*ink.P(hh)];hatprop(c,x+30,y+20,380,6)
def d21(c,t):   # Tuesday morning
    if t<.86:(hx,hy),n=dk(c,'D',1.10,.62,'sleep',t,br=.5-.5*math.cos(t*4),hat=1,sleep=1);snore(c,n[0],n[1],t,1.5);zed(c,hx-160,hy-250,t)
    else:
        d=t-.86;X,Y,s=at('D',1.35,.75);duke.sit(c,X,Y+10,.84*s,t=t,hat=1,cross=1 if d>.9 else 0,lid=K([(0,.35),(.35,1.)],d),ang=K([(0,0),(.35,-6)],d),brow=K([(0,0),(.35,.8)],d),look=(K([(0,0),(.38,-1.),(.66,1.),(.92,0)],d,.09),K([(0,0),(.92,1.)],d,.09)),tilt=K([(0,0),(.38,-6),(.66,6),(.92,0)],d),ear=K([(0,0),(.35,.5)],d))
def d22(c,t):   # he never finds out
    X,Y,s=at('K',.9,.3);duke.sit(c,X,Y,.95*s,t=t,hat=1,lid=.42,ang=16,look=(K([(0,.9),(.62,-1.)],t,.12),.1),tilt=K([(0,5),(.62,-5)],t))
    for P,x,h_,sg in((dad,-2.0,1.74,1),(ink,-1.12,1.12,1)):X,Y,s=at('K',x,-.5);P.draw(c,X,Y,h_*s,turn=-.4 if t<.62 else -.7,lid=.9,look=(-.4,.7),mouth='dot',brow=.7,lh=(-.07,.40 if P is dad else .26),rh=(.07,.40 if P is dad else .26),lback=1,rback=1,tilt=4*math.sin(t*7+x),bob=.006*abs(math.sin(t*7)))
    f=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()),70)
    for i,(x,y) in enumerate(((330,360),(620,470))):
        for j in range(2):u=(t*.8+j/2+i*.3)%1;c.drawString('♪',x-60*u+20*math.sin(u*9),y-170*u,f,Pt(LN,1-u,9));c.drawString('♪',x-60*u+20*math.sin(u*9),y-170*u,f,Pt('FFFFFF',1-u))
# ---------------------------------------------------------------- bubble wrap
def roll(c,x,y,r,t):   # the biggest roll in the shop
    c.drawOval(skia.Rect.MakeXYWH(x-r*1.05,y-r*.12,2.2*r,r*.26),Pt('1A1040',.4,0,12));c.drawCircle(x,y-r,r,Pt('CDEBF8'));a=t*220
    for k in(.80,.60):
        n=int(26*k);[c.drawCircle(x+r*k*math.cos(math.radians(a+360*i/n)),y-r+r*k*math.sin(math.radians(a+360*i/n)),r*.070,Pt('FFFFFF',.75)) for i in range(n)]
    n=30;[ (c.drawCircle(x+r*.985*math.cos(math.radians(a+360*i/n)),y-r+r*.985*math.sin(math.radians(a+360*i/n)),r*.085,Pt('E6F7FF')),c.drawCircle(x+r*.985*math.cos(math.radians(a+360*i/n)),y-r+r*.985*math.sin(math.radians(a+360*i/n)),r*.085,Pt('7AB8D8',1,3))) for i in range(n)]
    c.drawCircle(x,y-r,r*.93,Pt(LN,1,5));c.drawCircle(x,y-r,r*.30,Pt('C99A62'));c.drawCircle(x,y-r,r*.30,Pt(LN,1,6));c.drawCircle(x,y-r,r*.18,Pt('6E4A2A'))
def w1(c,t):   # it comes in rolls
    X,Y,s=at('X',0.,-.6+t*1.15);x=300+t*560;H_=880;dad.draw(c,x,960,H_,**{**gk((x-300)/H_,1,0,'man',lid='happy',mouth='smile',lean=12),'lh':(.24,.60),'rh':(.26,.52),'lk':'flat','rk':'flat','la':0,'ra':0,'le':-1,'re':-1,'lback':1});roll(c,x+470,965,215,(x-300)/215*57.3/220);[c.drawCircle(x+150-((t*900+i*97)%900),955+8*math.sin(i),5,Pt('FFFFFF',.8)) for i in range(9)]
def w2(c,t):mum.draw(c,900,1980,1720,turn=.1,lid=K([(0,1.),(.9,.8)],t),brow=K([(0,.6),(.9,1.1)],t),ang=-6,look=(0,K([(0,-1.),(1.2,-.2)],t)),mouth=cue('why',.06,t,-.4,'flat'),tilt=K([(0,0),(.1,-6),(.9,6)],t),rh=K([(0,(.2,.42)),(.1,(.27,.60))],t,.2),rk='open',re=-1,ra=62,shadow=0)
def w3(c,t):a=cue('what',.05,t,.2,'smile');b=cue('warm',.05+CL_['what']+.16,t,.4,'smile');dad.draw(c,960,2030,1720,turn=-.25,lid=K([(0,1.),(.5,.75)],t),brow=K([(0,1.),(.5,.6)],t),mouth=b if t>.05+CL_['what']+.12 else a,look=(-.5,0),tilt=K([(0,-4),(.5,6)],t),lh=(-.24,.66),rh=(.24,.66),lk='open',rk='open',la=115,ra=65,le=1,re=-1,shadow=0)
def w4(c,t):
    b=.05+CL_['no']+.24;m=cue('dont',b,t,-.4,'flat') if t>b-.03 else cue('no',.05,t,-.4,'flat');u=K([(0,0),(b+.55,1)],t,.3);mum.draw(c,900+900*max(0,t-b-.62),1980,1720,turn=K([(0,.1),(b+.60,.6)],t),lid=K([(0,1.),(.05,.02,.1),(b,.35)],t),brow=K([(0,.4),(.05,-.3)],t),mouth=m,tilt=K([(0,0),(.05,8),(b,-3)],t),rh=(.25,.64),rk='flat',ra=90,re=-1,shadow=0,sway=K([(0,0),(b+.6,-.4)],t))
def glow(c,t,x,y,r):c.drawCircle(x,y,r*1.5,Pt('FFE48A',.40,0,r*.5));[c.drawLine(x+math.cos(a+t*.5)*r*1.0,y+math.sin(a+t*.5)*r*1.0,x+math.cos(a+t*.5)*r*1.45,y+math.sin(a+t*.5)*r*1.45,Pt('FFF2B8',.85,r*.09)) for a in np.arange(12)*math.pi/6]
def w5(c,t):   # biscuits
    X,Y,s=at('J',.80,5.30,.92);c.save();c.clipRect(skia.Rect.MakeWH(1,1)) if 0 else 0;[star(c,X+math.cos(a+t)*190*(1+.1*math.sin(t*8+a)),Y+math.sin(a+t)*170,(16+34*abs(math.sin(t*5+a*3)))) for a in np.arange(7)*.9];c.restore()
def w6(c,t):   # it is a very long hall
    X,Y,s=at('H',0,-1.9);jam.draw(c,X,1130,760,back=1,turn=0,shadow=0,lid=1.,bob=.006*math.sin(t*5),tilt=K([(0,0),(.7,5)],t),lk='relax',rk='relax')
def w7(c,t):   # pop
    y=K([(0,-420),(.16,0,.14)],t,.14);z=ink;z.c=c;z.k=3000;z.org=V(960,0);z.lw=11;c.save();c.translate(60,y+40);p=skia.Path();p.moveTo(960,-700);p.lineTo(960,470);c.drawPath(p,Pt(LN,1,300));c.drawPath(p,Pt('3E4A9A',1,276));f=skia.Path();f.moveTo(850,440);f.lineTo(1070,440);f.quadTo(1085,560,1270,620);f.quadTo(1350,660,1320,745);f.lineTo(850,745);f.quadTo(800,600,850,440);f.close();c.drawPath(f,Pt('F6F3FA'));c.save();c.clipPath(f,doAntiAlias=True);c.drawRect(skia.Rect.MakeXYWH(800,470,400,26),Pt('2F7FE0'));c.drawCircle(1300,700,96,Pt('2F7FE0'));c.drawPath(f,Pt('9C86D0',.6,50,20));c.restore();c.drawPath(f,Pt(LN,1,12));c.restore()
    if t>.26:
        v=t-.26;[c.drawLine(1080+math.cos(a)*(250+60*min(1,v/.1)),790-math.sin(a)*120,1080+math.cos(a)*(330+170*min(1,v/.1)),790-math.sin(a)*(190+120*min(1,v/.1)),Pt('FFFFFF',1,18*(1-min(1,v/.4)))) for a in np.linspace(.1,3.0,8)]
    word(c,'POP!',470,420,250,'F0508A',t-.26,-12,1.);word(c,'POP!',1500,300,170,'35C0D8',t-.40,10,1.);word(c,'pop',1600,620,110,'F6C445',t-.50,-6,1.)
def w8(c,t):   # I can hear you
    dadsofa(c,t,'S',0,lid=.55,look=(K([(0,-.5),(.55,.5)],t,.3),.6),mouth=cue('hear',.08,t,-.1,'flat'),tilt=K([(0,0),(.1,3)],t),brow=K([(0,0),(.1,.5)],t),sit=0,**NEWS(.455));news(c,dad,.455)
def dkw(c,t,x,H_,P,d,**k):w=gk(d,1);w['lid']=.7;w.update(k);w['shadow']=0;c.drawOval(skia.Rect.MakeXYWH(x-.24*H_,945,.48*H_,34),Pt('000000',.38,0,10));P.draw(c,x,960,H_,**w)
def w9(c,t):x=360+t*330;dkw(c,t,x,760,jam,t*330/760,mouth='flat',lid=1.)
def w10(c,t):x=560+t*480;c.drawOval(skia.Rect.MakeXYWH(x-330,880,660,56),Pt('000000',.38,0,14));boot.draw(c,x,900,1560,shadow=0,**gk(t*480/1560+.06,1,arm=0,lh=(-.03,.30),rh=(.03,.30)))
def sandw(c,x,y,s,r=0):c.save();c.translate(x,y);c.rotate(r);[rr(c,-s,yy,2*s,h_,s*.16,col,s*.07) for yy,h_,col in((-s*.62,s*.42,'E8B870'),(-s*.24,s*.16,'6CC04E'),(-s*.10,s*.16,'E2463E'),(s*.04,s*.14,'F6D84A'),(s*.16,s*.40,'E8B870'))];c.restore()
def w11(c,t):x=700+t*360;w=gk(t*360/860+.1,1);w.update(lid='happy',mouth='smirk',rh=(.22,.42),rk='flat',ra=70,re=-1,rtop=1,shadow=0);boot.draw(c,x,1010,860,**w);X,Y=[*boot.P((.27,.44))];sandw(c,X,Y-20,72,-6)
def w12(c,t):   # reach
    X,Y,s=at('J',.80,5.30,.92);h_=K([(0,(.10,.45)),(.12,(.30,.80)),(.62,(.10,.60))],t,.18);boot.draw(c,X-430,1210,900,turn=.5,lid=St([(0,1.),(.66,'happy')],t),mouth=St([(0,'dot'),(.66,(.8,1.1,.9))],t),rh=h_,rk='fist',re=-1,rtop=1,lean=K([(0,0),(.12,8),(.62,0)],t),shadow=0)
    if t>.40:q=[*boot.P((h_[0]+.03,h_[1]+.05))];c.drawCircle(q[0]+16,q[1]-16,52,Pt('D99A4A'));c.drawCircle(q[0]+16,q[1]-16,52,Pt(LN,1,9));[c.drawCircle(q[0]+16+a,q[1]-16+b,8,Pt('6A3A1A')) for a,b in((-20,-14),(14,-22),(20,12),(-10,18))]
def tick_(c,x,y,s,u):
    if u<=0:return
    p=skia.Path();p.moveTo(x,y);p.lineTo(x+s*.4*min(1,u*3),y+s*.45*min(1,u*3))
    if u>.33:v=min(1,(u-.33)/.67);p.lineTo(x+s*(.4+.9*v),y+s*(.45-1.25*v))
    c.drawPath(p,Pt('2EA84E',1,s*.26))
def w13(c,t):   # the list again
    c.save();c.rotate(-3,960,540);rr(c,420,-60,1100,1300,40,'E2463E',14);rr(c,500,0,980,1300,20,'FFF8E8',9,0);[c.drawLine(540,330+j*150,1440,330+j*150,Pt('9CC4E8',1,5)) for j in range(6)];[rr(c,470,60+j*150,70,34,17,'C9C2CC',6,0) for j in range(7)];f2=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()),70);f2.setSkewX(-.16);c.drawString("THE LIST",790,170,skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),84),Pt('E2263C'));[c.drawString(s_,580,312+j*150,f2,Pt('2A1A78')) for j,s_ in enumerate(("1. Bubble wrap","2. Socks","3. One angry dog"))];tick_(c,1290,570,70,(t-.10)/.24);tick_(c,1220,270,70,(t-.52)/.24);u=(t-.98)/.3
    if u>0:c.drawOval(skia.Rect.MakeXYWH(560,392,400,110),Pt('E2263C',min(1,u*3),11))
    c.restore();tip=St([(0,(1290,590)),(.34,(1400,480)),(.50,(1220,290)),(.76,(1330,180)),(.96,(940,430))],t);x,y=tip;x+=30*math.sin(t*20)*(t>.96);c.save();c.translate(x,y+4);c.drawLine(12,10,270,215,Pt(LN,1,60));c.drawLine(42,33,270,215,Pt('F6C445',1,40));c.drawLine(12,10,40,32,Pt('F2D6B0',1,34));z=Pup(**DAD);z.c=c;z.k=1500;z.org=V(0,0);z.lw=11;z.a=dict(z.a,hand=.125);sl=skia.Path();sl.moveTo(400,330);sl.lineTo(1300,960);c.drawPath(sl,Pt(LN,1,330));c.drawPath(sl,Pt('B98444',1,306));c.drawLine(500,310,960,630,Pt('E6C08A',.9,22));z.hand((.172,-.150),(-.66,.46),'fist',-1);c.restore()
def w14(c,t):   # just Saturday
    g=K([(0,0),(1.05,1)],t,.2);c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.30,.10,.05,0,.02,.08,.30,.06,0,.02,.06,.10,.40,0,.10,0,0,0,1,0])));dad.draw(c,1450,1240,1060,turn=-.3,lid=.6,ang=10,mouth=St([(0,'flat'),(1.05,'smirk')],t),look=(-.5,-.2),lh=(-.05,.56),rh=(.08,.56),shadow=0,lk='fist',rk='fist');c.restore();[c.drawCircle(*[*dad.P(dad.h(q*.40-.12,.04))],34,Pt('FFFFFF',.55*max(0,1-abs(t-1.2)/.25),0,10)) for q in(-1,1)]
    m=(.35+.35*abs(math.sin(t*13)),.8,.2);jam.draw(c,700,1500,1180,turn=.05,lid='happy',mouth=m if t<1.4 else 'smile',blush=.5,rh=(.06,.44+.02*math.sin(t*13)),rk='fist',re=1,rtop=1,lh=(-.10,.30),tilt=3*math.sin(t*6),shadow=0);x,y=[*jam.P((.05,.485+.02*math.sin(t*13)))];c.drawCircle(x,y,64,Pt('D99A4A'));c.drawCircle(x,y,64,Pt(LN,1,10));[c.drawCircle(x+a,y+b,9,Pt('6A3A1A')) for a,b in((-24,-14),(16,-26),(24,12),(-10,24))];jam.hand((.06,.43+.02*math.sin(t*13)),(0,1),'fist',-1);[c.drawCircle(700+((i*83)%240)-120,900+((t*420+i*57)%260),6,Pt('D99A4A')) for i in range(7)]
def w15(c,t):   # socks
    h_=K([(0,(.20,.50)),(.10,(.215,.74))],t,.2);dad.draw(c,960,2030,1720,turn=-.05,lid=.55,ang=12,brow=-.1,mouth=cue('socks',.14,t,.3,'smirk'),tilt=K([(0,0),(.10,-6)],t),rh=h_,rk='fist',re=-1,rtop=1,shadow=0);x,y=[*dad.P((h_[0],h_[1]-.02))];sock(c,x+6,y+110,1.75,8+5*math.sin(t*7));dad.hand(h_,(0,1),'fist',-1)
Z=lambda P,z0,z1,x,y,b:(P,(z0,x,y),(z1,x,y),b,0);R25=lambda x:round(x*25)/25;q_=CL_
def px(x):return at('P',x,-.25)[0]
SH=[(p1,1.72,'F',(1.02,960,545),(1.08,930,560),0,0),(p2,1.48,*Z('F',1.7,1.78,1250,770,8)),(p3,R25(q_['easter']+.12),'S',(1.05,960,560),(1.12,980,560),0,0),(thumb,R25(q_['press']+.42),*Z('S',1.7,1.8,1100,620,14)),(p4,R25(q_['nocart']+.42),*Z('S',1.5,1.58,760,560,10)),(p5,.92,*Z('S',1.6,1.72,1300,400,10)),
(d1,R25(q_['duke']+.16),'D',(1.,960,540),(1.30,980,600),0,0),(d2,R25(q_['post']+.06),'K',(1.30,1160,640),(1.34,1180,630),0,0),(d3,R25(q_['leaves']+.26),'K',(1.34,1180,630),(2.55,at('K',.80,.35,.50)[0],at('K',.80,.35,.50)[1]),0,0),(d4,R25(q_['tues']+.26),*Z('D',1.5,1.58,700,480,10)),(d5,R25(q_['bday']+.22),*Z('K',1.6,1.66,620,420,9)),(d6,R25(q_['asleep']+.16),*Z('K',2.0,2.08,520,380,11)),(d7,.96,'D',(1.02,960,560),(1.08,960,580),2,0),(d8,R25(q_['wake']+.18),*Z('K',2.0,2.08,760,380,11)),(d9,R25(q_['first']+.20),'K',(1.35,1180,640),(1.42,1190,640),0,0),
(d10,R25(q_['tree']+.10),'P',(1.22,px(5.0),640),(1.22,px(5.0-5.0*(q_['tree']+.10)),640),0,0),(d11,1.10,'U',(1.,960,540),(1.06,960,520),0,0),(d12,R25(q_['second']+q_['chases']+.30),'P',(1.22,px(-3.0),640),(1.22,px(-3.0+5.2*(q_['second']+q_['chases']+.30)),640),0,0),(d13,R25(q_['trous']+.10),*Z('K',1.5,1.7,900,470,12)),(d14,1.40,'K',(1.45,1060,690),(1.62,980,690),0,0),
(d15,R25(q_['slow']+.16),*Z('K',2.0,2.1,520,380,11)),(d16,R25(q_['inn']+.16),'D',(1.02,960,560),(1.04,960,565),2,0),(d17,R25(q_['stop']+.26),'K',(1.35,1120,650),(1.37,1120,650),0,0),(d18,R25(q_['out']+.18),'D',(1.04,960,565),(1.06,960,570),2,0),(d19,R25(q_['step']+.24),'K',(1.37,1120,650),(1.40,1130,650),0,0),(d20,R25(.42+q_['happy']+.22),'D',(1.10,900,600),(1.16,900,600),2,0),
(d21,R25(q_['morning']+q_['hat']+.22),'D',(1.,960,540),(1.14,980,560),1,0),(d22,R25(q_['never']+.26),'K',(1.06,900,570),(1.12,900,570),0,0),
(w1,R25(q_['wrap']+.10),'X',(1.10,960,470),(1.14,1000,470),0,0),(w2,R25(q_['why']+.14),*Z('H',1.5,1.58,700,470,9)),(w3,R25(q_['what']+.16+q_['warm']+.20),*Z('H',1.5,1.58,1250,470,9)),(w4,R25(.05+q_['no']+.24+q_['dont']+.34),*Z('H',1.58,1.64,700,470,9)),(w5,R25(q_['bisc']+.08),'J',(1.,960,540),(1.35,1080,560),0,0),(w6,R25(q_['cross']+.24),'H',(1.45,960,620),(1.0,960,540),0,0),(w7,.96,'L',(1.02,960,560),(1.06,960,570),1,0),(w8,R25(q_['hear']+.22),'S',(1.34,960,425),(1.44,955,415),0,0),
(w9,R25(q_['summer']+q_['dark']+.26),'X_N',(1.10,960,470),(1.14,1010,470),0,0),(w10,R25(q_['well']+.20),*Z('X_N',2.0,2.06,900,800,6)),(w11,R25(q_['sand']+.20),'X_N',(1.30,960,560),(1.34,1010,560),2,0),(w12,1.0,'J_N',(1.,960,540),(1.06,980,540),1,0),(w13,1.44,*Z('J_N',1.6,1.66,500,400,16)),(w14,R25(q_['think']+.26),*Z('H_N',1.5,1.56,860,500,8)),(w15,1.16,*Z('H_N',1.7,1.86,900,480,11))]
import json;json.dump(dict(L=[(q[0].__name__,round(q[1]*FPS)/FPS) for q in SH],CUE=CUE),open('tl2.json','w'))
PLT=dict(F='r3/F',S='r3/S',K='r4/K',D='r4/D',P='r4/P',U='r4/U',H='r5/H',X='r5/X',L='r5/L',J='r5/J');ALT=dict(K='yp/K',D='yp/D',P='yp/P',U='yp/K',H='hp/H',X='hp/X',L='hp/L',J='hp/H')
exec("B={}"+open('lamp.py').read().split("\nB={}")[1].split("def plate(n,bk):")[0])
def plate(n,bk):
    if (n,bk) not in B:
        b=n.split('_')[0];m=cv2.imread('../bld/'+PLT[b]+'.png');m=cv2.imread('../bld/'+ALT[b]+'.png') if m is None else m;m=cv2.resize(m.astype(np.float32)/255,(4188 if b=='P' else W,H),interpolation=cv2.INTER_AREA if m.shape[0]>H else cv2.INTER_CUBIC);m=np.clip((m-.5)*1.07+.495,0,1)**(1.04 if b in'FSKDPU' else 1.42);g=m.mean(2,keepdims=True);m=np.clip(g+(m-g)*1.14,0,1)
        if n.endswith('_N'):g=m.mean(2,keepdims=True);m=(g*.55+m*.45)*np.float32([.62,.34,.27])*(1.15 if b=='X' else 1.);m=np.clip(m,0,1)
        m=cv2.GaussianBlur(m,(0,0),bk) if bk else m;B[n,bk]=(m*255).astype(np.uint8)
    return B[n,bk]
def frame(i,n):
    f,d,P,a,b,bk,_=SH[n];N=round(d*FPS);u=i/max(1,N-1);t=i/FPS;z,cx,cy=[p+(q-p)*u for p,q in zip(a,b)]
    if f is d3:v=min(1,u/.55);v=v*v*(3-2*v);z,cx,cy=[p+(q-p)*v for p,q in zip(a,b)];cx,cy=[(960/z if 0 else 0)+w for w in(cx,cy)]
    if f in(d10,d12):cx+=8*math.sin(t*31);cy+=6*math.sin(t*43)
    if f is d2 and t>.3:cx+=14*math.exp(-(t-.3)*6)*math.sin(t*80)
    if f is w7 and t>.26:cy+=16*math.exp(-(t-.26)*9)*math.sin(t*90)
    cx+=3*math.sin(t*2.1+n)/z;cy+=2.2*math.sin(t*2.9+n*2)/z;big=bk>=5;im=plate(P,bk/z if big else bk);M=np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]);bg=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if P=='P':bg=cv2.blur(bg,(13,1))
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.save()
    if big:q=z/a[0];c.translate(960+2.6*math.sin(t*2.1+n),540+2*math.sin(t*2.9+n));c.scale(q,q);c.translate(-960,-540)
    else:c.concat(skia.Matrix.MakeAll(z,0,960-cx*z,0,z,540-cy*z,0,0,1))
    if f in(p1,) and 0:pass
    f(c,t);c.restore();m=S.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);A=m[...,3:]/255;nt=P.endswith('_N') and f not in(w13,);tint=np.float32([.86,.60,.52]) if nt else np.float32([.96,.985,1.0]);o=m[...,:3]*tint*A+bg*(1-A);o=o*VG+GR[(i+n)%6][...,None];return o.clip(0,255).astype(np.uint8)
def _f(a):return frame(*a)
if __name__=='__main__':
    if sys.argv[1]=='-':
        J=[tuple(int(v) for v in q.split('.')) for q in sys.argv[2].split(',')] if len(sys.argv)>2 else [(n,int(SH[n][1]*FPS*.62)) for n in range(len(SH))];I=[];nm=[q[0].__name__ for q in SH]
        for n,i in J:
            try:m=cv2.resize(frame(i,n),(480,270),interpolation=cv2.INTER_AREA)
            except Exception as e:import traceback;print(n,nm[n],traceback.format_exc()[-300:]);m=np.zeros((270,480,3),np.uint8)
            cv2.putText(m,f'{n}.{i} {nm[n]}',(6,20),0,.55,(0,0,0),4);cv2.putText(m,f'{n}.{i} {nm[n]}',(6,20),0,.55,(255,255,255),1);I.append(m)
        while len(I)%5:I.append(I[0]*0)
        cv2.imwrite('z.jpg',np.vstack([np.hstack(I[i:i+5]) for i in range(0,len(I),5)]),[1,91]);print('total',round(sum(q[1] for q in SH),2),len(SH));sys.exit()
    from multiprocessing import Pool
    J=[(i,n) for n in range(len(SH)) for i in range(round(SH[n][1]*FPS))];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','v2_.mp4'],stdin=subprocess.PIPE);cv2.setNumThreads(1)
    with Pool(4) as q:
        for m in q.imap(_f,J,chunksize=8):p.stdin.write(m.tobytes())
    p.stdin.close();p.wait();print(len(J),'frames',len(SH),'shots',round(len(J)/25,2),'secs')
