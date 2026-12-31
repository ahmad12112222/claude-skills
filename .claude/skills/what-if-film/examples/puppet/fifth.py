"""DAD NINJA, clip five: Omari works it out.   fifth.py - [shot.frame,..] | smoke | run"""
n5=lambda a,b:('nar5',a,b);o5=lambda a,b:('oma5',a,b);i5=lambda a,b:('ink5',a,b);d5_=lambda a,b:('dad5',a,b)
CUE_T=dict(sat=n5(.02,2.65),pop=n5(4.56,5.96),foro=n5(7.59,8.19),why=o5(.10,1.26),socks=o5(2.91,5.30),dog=o5(6.05,8.02),gap=o5(8.72,10.25),hat=o5(11.0,13.54),justs=i5(.17,1.46),ninja=o5(14.40,16.69),laugh=n5(9.65,12.13),deckc=n5(13.60,15.82),corner=n5(17.28,19.20),lamp=o5(17.73,19.22),always=i5(2.79,3.31),plug=o5(20.36,21.22),silent=n5(20.78,23.51),shade=n5(24.90,27.11),dadq=i5(4.49,4.93),areyou=i5(6.11,6.93),part=d5_(.15,.78))
PLT=dict(A='r7/A',X='r5/X',H='r5/H',L='r5/L',W='r3/W0',T='r3/T0',S='r3/S',F='r3/F',B='r6/B');ALT=dict(W='r3/W',T='r3/T');GAM=dict(X=1.42,H=1.42,L=1.42)
CAMS_=dict(A=((1.0,-5.4,1.30),(1.0,1.2,1.02),28),B=((-.4,-7.6,1.35),(-.4,3.0,2.32),25))
exec(open('stage.py').read())
_t=open('third.py').read();exec(_t[_t.index("def deck(c"):_t.index("def reclin(")]);from lamp import shade as _shade,head_px as _hpx,LAMP as _LAMP
ink=Pup(**dict(INKH,age='kid',topc='2F9AA8',cord='F6C445',legc='2A2A5E'));oma=Pup(**OMARI);LN_=LN
def pk(c,x,y,H_,sd):   # his school bag
    p=skia.Rect.MakeXYWH(x-(.17 if sd>0 else -.03)*H_,y-.56*H_,.14*H_,.24*H_);c.drawRoundRect(p,.05*H_,.05*H_,Pt('F2873A'));c.drawRoundRect(p,.05*H_,.05*H_,Pt(LN,1,.011*H_));q=skia.Rect.MakeXYWH(p.x()+.02*H_,p.y()+.13*H_,.10*H_,.08*H_);c.drawRoundRect(q,.02*H_,.02*H_,Pt('D8662A'));c.drawRoundRect(q,.02*H_,.02*H_,Pt(LN,1,.008*H_))
def c1(c,t):   # up the path
    u=min(1,t/2.0);x,y,s=at('A',-.6-1.85*u,1.0+1.5*u,.02+.16*max(0,(u-.8)/.2));H_=1.34*s;w=gait(u*1.9,-1,age='kid') if u<1 else dict(back=1,turn=0,rh=(.12,.80+.03*math.sin(t*30)),rk='fist',re=1,rtop=0);pk(c,x,y,H_,-1) if u<1 else 0;oma.draw(c,x,y,H_,**({**w,'lid':.9,'mouth':'smile'} if u<1 else w));pk(c,x+.07*H_,y,H_,1) if u>=1 else 0
def puff(c,x,y,k,t,col='F0508A'):word(c,'POP!',x,y,86,col,t,k,.42)
def c2(c,t):   # one of them has done this before
    v=300;xi=820+v*t;H_=700;ink.draw(c,xi,960,H_,**{**gait(v*t/H_+.1,1,age='kid'),'lid':.6,'mouth':'flat'});xo=330+v*t;d=v*t/H_;oma.draw(c,xo,966,H_,**{**gait(d+.35,1,age='kid'),'lid':1.,'mouth':'dot','brow':.8,'look':(.3,-.8)})
    for j in range(5):q=t-(.12+.40*j);puff(c,xo+90*(-1)**j-60,880-60*(j%2),(-10,8)[j%2],q,('F0508A','35C0D8','F6C445')[j%3]) if q>0 else 0
def c3(c,t):   # and one of them has not
    y=K([(0,-420),(.14,0,.12)],t,.12);c.save();c.translate(60,y+40);p=skia.Path();p.moveTo(960,-700);p.lineTo(960,470);c.drawPath(p,Pt(LN,1,300));c.drawPath(p,Pt('7A5238',1,276));f=skia.Path();f.moveTo(820,470);f.lineTo(1100,470);f.quadTo(1120,560,1290,610);f.quadTo(1400,650,1390,745);f.lineTo(820,745);f.close();q=Pt('E2263C');q.setPathEffect(skia.CornerPathEffect.Make(40));c.drawPath(f,q);q=Pt(LN,1,12);q.setPathEffect(skia.CornerPathEffect.Make(40));c.drawPath(f,q);rr(c,806,704,596,48,20,'FBF7FF',10,0);[c.drawLine(1090+46*j,540+16*j,1140+46*j,500+22*j,Pt('FFFFFF',1,13)) for j in range(3)];c.restore()
    [word(c,'POP!',*p_,t-d,r_,1.) for p_,d,r_ in(((430,380,230,'F0508A'),.14,-12),((1500,280,190,'35C0D8'),.22,10),((330,720,130,'F6C445'),.32,8),((1640,560,120,'7AC86A'),.40,-6))]
def c4(c,t):oma.draw(c,960,1740,1400,turn=-.3,lid=.8,ang=8,mouth=cue('why',.06,t,-.3,'flat'),look=(-.6,.3),brow=K([(0,.2),(.7,.9)],t),tilt=K([(0,0),(.1,6)],t),shadow=0)
def c5(c,t):ink.draw(c,960,1740,1400,turn=.2,lid=bl(t,(.42,),.6),mouth='flat',look=(0,.9) if t<.45 else (.5,0),brow=K([(0,0),(.45,.4)],t),lh=(-.20,.46) if t<.45 else (-.26,.56),rh=(.20,.46) if t<.45 else (.26,.56),lk='open' if t>.45 else 'relax',rk='open' if t>.45 else 'relax',la=130 if t>.45 else None,ra=50 if t>.45 else None,le=1,re=-1,shadow=0)
# ---------------------------------------------------------------- the board of evidence in his head
def nstar(c,x,y,r,rot_):
    c.save();c.translate(x,y);c.rotate(rot_);p=skia.Path()
    for i in range(8):a=math.pi/4*i;R=r if i%2==0 else r*.34;(p.moveTo if i==0 else p.lineTo)(R*math.cos(a),R*math.sin(a))
    p.close();c.drawPath(p,Pt('AEB8D8'));c.save();c.clipPath(p,doAntiAlias=True);c.drawCircle(-r*.4,-r*.4,r*.7,Pt('E8EEFF',.9,0,r*.2));c.restore();c.drawPath(p,Pt(LN,1,r*.09));c.drawCircle(0,0,r*.15,Pt(LN));c.restore()
def card(c,x,y,w,h,col,t,f,rot_=0):   # a card slams on to the wall
    if t<0:return
    e=1+.8*math.exp(-t*16);c.save();c.translate(x,y);c.rotate(rot_);c.scale(e,e);rr(c,-w/2,-h/2,w,h,22,'FFFDF6',12,0);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2+18,-h/2+18,w-36,h-36),12,12),doAntiAlias=True);c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),Pt(col));f();c.restore();c.drawCircle(0,-h/2+4,20,Pt('E2263C'));c.drawCircle(0,-h/2+4,20,Pt(LN,1,7));c.restore()
def arrow(c,x,y,t):
    if t>0:u=back(min(1,t/.14),1.8);c.save();c.translate(x,y);c.scale(u,u);p=skia.Path();p.moveTo(-90,-26);p.lineTo(20,-26);p.lineTo(20,-70);p.lineTo(100,0);p.lineTo(20,70);p.lineTo(20,26);p.lineTo(-90,26);p.close();c.drawPath(p,Pt('E2263C'));c.drawPath(p,Pt(LN,1,12));c.restore()
def evid(c,t,A_,B_,t2,ca,cb):
    card(c,520,420,560,560,ca,t-.02,A_,-4);arrow(c,960,430,t-t2+.10);card(c,1400,420,560,560,cb,t-t2,B_,4)
def c6(c,t):
    evid(c,t,lambda:sock(c,0,20,2.6,8*math.sin(t*6)),lambda:([c.drawLine(-300,-120+70*j,300,-150+70*j,Pt('FFFFFF',.5,10)) for j in range(4)],nstar(c,0,0,170,t*700)),1.28,'8AD0E8','F2A02E');oma.draw(c,960,1790,1180,turn=.1*math.sin(t*3),lid=1.,ang=6,mouth=cue('socks',.05,t,-.1,'dot'),look=(-.6 if t<1.28 else .6,-.8),brow=.6,rh=(.24,.72),rk='point',ra=70,re=-1,rtop=1,shadow=0)
_gd=Pup(**dict(HOLT,hair='peak',hatc='3A4A8A',topc='3A4A8A',legc='2F3560',tache='5A3A2A',hairc='5A3A2A'))
def c7(c,t):
    evid(c,t,lambda:duke.sit(c,0,300,430,t=t,lid=.6,ang=20),lambda:(_gd.draw(c,0,560,760,turn=0,lid=K([(0,.4),(1.0,.4)],t),ang=16,mouth='flat',lh=(-.06,.56),rh=(.06,.56),lk='fist',rk='fist',shadow=0)),.76,'9AD87A','C8A0E8');oma.draw(c,960,1790,1180,turn=.1,lid=1.,ang=6,mouth=cue('dog',.05,t,-.1,'dot'),look=(-.6 if t<.76 else .6,-.8),brow=.8,lh=(-.24,.72),lk='point',la=110,le=1,ltop=1,shadow=0)
def door(c):rr(c,-130,-190,260,520,10,'5A6070',12);[c.drawCircle(0,60,r_,Pt(col,1,w_)) for r_,col,w_ in((74,'2A2140',22),(74,'D8DCE8',10))];[c.drawLine(0,60,70*math.cos(a),60+70*math.sin(a),Pt('D8DCE8',1,12)) for a in(t_*2.1 for t_ in range(3))]
def c8(c,t):
    def gp():rr(c,-240,-120,480,300,30,'E8503E',12);rr(c,-180,-70,360,180,16,'2A3348',10,0);rr(c,-180,-70,360,34,8,'08041C',8,0);ink.o;c.save();c.clipRect(skia.Rect.MakeXYWH(-300,-52,600,400));bk5.draw(c,0,90,330,back=1,turn=0,shadow=0,lft=(-.05,.10),rft=(.05,.06),walk=1);c.restore()
    evid(c,t,gp,lambda:door(c),.70,'BFE0F0','F6D04A');oma.draw(c,960,1790,1180,turn=.1,lid=1.,mouth=cue('gap',.05,t,.1,'dot'),look=(-.6 if t<.7 else .6,-.8),brow=1.,lh=(-.27,.80),rh=(.27,.80),lk='open',rk='open',la=115,ra=65,le=1,re=-1,shadow=0)
bk5=Pup(**dict(INKU,age='kid',topc='2F9A78',logo=None))
def c9(c,t):   # for the DOG
    z=t>1.72;oma.draw(c,700,1740 if not z else 1800,1380 if not z else 1500,turn=.2,lid=1.,eye=1. if not z else 1.12,mouth=cue('hat',.05,t,-.1,'dot'),look=(.4,-.4),brow=1.1,lh=(-.15,.80),rh=(.15,.80),lk='open',rk='open',la=75,ra=105,ltop=1,rtop=1,le=-1,re=1,tilt=5*math.sin(t*5),shadow=0);card(c,1420,470,640,640,'F08AA8',t-.30,lambda:duke.sit(c,0,310,440,t=t,hat=1,cross=1,look=(0,1),ang=-8,brow=.6,lid=1.),5);(word(c,'?!',1700,160,170,'F6C445',t-1.75,8,2.))
def c10(c,t):ink.draw(c,960,1740,1400,turn=-.25,lid=.5,mouth=cue('justs',.06,t,-.2,'flat'),look=(-.6,0),brow=0,tilt=K([(0,0),(.1,-4)],t),shadow=0)
def c11(c,t):b=.05+CL_['ninja']*.44;oma.draw(c,960,1740+K([(0,0),(b,60)],t,.2),1400+K([(0,0),(b,220)],t,.2),turn=.2,lid=K([(0,.7),(b,1.)],t),ang=6,mouth=cue('ninja',.05,t,-.2,'flat'),look=(.5,0),brow=K([(0,.3),(b,.9)],t),tilt=K([(0,0),(.1,-4),(b,4)],t),shadow=0)
def c12(c,t):   # ha
    X,Y,s=at('S',-1.75,1.0);k=abs(math.sin(t*13));ink.draw(c,X,Y+.10*s+10*k,1.36*s*1.05,sit=.0,turn=.15*math.sin(t*4),lid='happy',mouth=(.7+.4*k,1.1,.9),tilt=-9+5*math.sin(t*9),lh=(-.06,.42),rh=(.08,.42),lk='flat',rk='flat',red=.12,bob=-.01*k,shadow=0);[c.drawCircle(X+q*(150+60*((t*2+i*.5)%1)),Y-560-60*math.sin(((t*2+i*.5)%1)*3.1),13,Pt('8FD8F2')) for i in(0,1) for q in(-1,1)];word(c,'HA',480,300,130,'F6C445',(t-.1)%.6,-12,.5);word(c,'HA',1480,260,110,'F0668E',(t-.4)%.6,10,.5)
def c13(c,t):   # it was not even close
    X,Y=960,1010;j=16*math.sin(t*26);c.save();c.rotate(8*math.sin(t*11),X,Y-200);c.save();c.rotate(-32,X,Y-260);dad.draw(c,X-60,Y-40+j,820,turn=.2,lid=1.,brow=1.2,mouth='wob',lh=(-.30,.80+.04*math.sin(t*20)),rh=(.30,.60),lk='open',rk='open',la=120,ra=40,le=1,re=-1,lft=(-.15,.12),rft=(.16,.06),walk=1,sweat=((-.7,.5),(.75,.3)),shadow=0);c.restore()
    for a,b_ in(((-420,60),(330,-520)),((-300,-430),(420,30)),((-470,-160),(120,-640))):c.drawLine(X+a[0],Y+a[1],X+b_[0],Y+b_[1],Pt(LN,1,62));c.drawLine(X+a[0],Y+a[1],X+b_[0],Y+b_[1],Pt('C98A4C',1,42))
    p=skia.Path();p.moveTo(X-350,Y-470);p.cubicTo(X-250,Y-120,X+60,Y-520,X+360,Y-110);c.drawPath(p,Pt(LN,1,130));c.drawPath(p,Pt('E2463E',1,106));c.drawPath(p,Pt('F6F0E4',1,40));c.restore();word(c,'TWANG!',1530,250,130,'F6C445',(t-.2)%1.0,8,.7)
def lampat(c,cm,t,jit=0,lift=0.,**k):
    X,Y,s=at(cm,1.40,1.42);dad.draw(c,X+jit,Y,1.74*s,**{**dict(lid=.02,mouth='flat'),**_LAMP,**k});hx,hy=_hpx(dad);_shade(c,hx,hy-1.74*s*(.045+lift),1.74*s*1.12,0,jit*.5);return X,Y,s
def c14(c,t):   # that corner
    lampat(c,'W',t);X,Y,s=at('W',-.65,.55);ink.draw(c,X,Y,1.36*s,turn=.4,lid=.8,mouth='smile' if t<.8 else 'flat',look=(-.5,0) if t<.8 else (.9,0));X,Y,s=at('W',.10,.30);oma.draw(c,X,Y,1.34*s,turn=.5,lid=.9,mouth='flat',look=(.9,0),brow=.5,rh=K([(0,(.14,.34)),(.55,(.34,.66))],t,.2),rk='point' if t>.55 else 'relax',ra=4 if t>.55 else None,re=-1,rtop=1)
def c15(c,t):oma.draw(c,960,1740,1400,turn=.35,lid=.6,ang=12,mouth=cue('lamp',.05,t,-.2,'flat'),look=(.8,0),brow=K([(0,.1),(.9,.6)],t),tilt=K([(0,0),(.1,-5),(1.0,4)],t),shadow=0)
def c16(c,t):ink.draw(c,960,1740,1400,turn=-.1,lid=.7,mouth=cue('always',.10,t,0,'flat'),look=(-.4,0),tilt=K([(0,0),(.1,4)],t),brow=.3,shadow=0)
def c17(c,t):oma.draw(c,960,1800,1500,turn=.35,lid=1.,mouth=cue('plug',.06,t,-.2,'dot'),look=(.8,.7),brow=1.,tilt=K([(0,0),(.1,-4)],t),shadow=0)
def c18(c,t):lampat(c,'T',t,jit=(3*math.sin(t*50) if 1.7<t<2.0 else 0),sweat=()) ;X,Y,s=at('T',1.40,1.42);d=(t-1.0)/.9;0<d<1.2 and (c.drawCircle(X+.115*1.74*s,Y-1.74*s*.70+500*d*d,15,Pt('8FD8F2')),c.drawCircle(X+.115*1.74*s,Y-1.74*s*.70+500*d*d,15,Pt('2E86B8',1,5)))
def c19(c,t):   # off it comes
    u=K([(0,0),(.55,1.)],t,.5);X,Y,s=at('T',1.40,1.42);H_=1.74*s;up=t>.40;lh=(-.128+u*-.09,.418+u*.50) if up else (-.128,.418);rh=(.128+u*.09,.418+u*.50) if up else (.128,.418);dad.draw(c,X,Y,H_,turn=0,lid=.02 if u<.7 else K([(0,.6),(1.5,1.)],t),brow=.5,mouth='flat',lh=lh,rh=rh,lk='flat' if up else 'fist',rk='flat' if up else 'fist',le=1 if u>.5 else -1,re=-1 if u>.5 else 1,look=(-.6,.2));hx,hy=_hpx(dad);_shade(c,hx,hy-H_*(.045+.30*u),H_*1.12,4*math.sin(t*9)*(u>.1))
def c20(c,t):
    b=.95;oma.draw(c,1400,1700,1240,turn=-.05,lid=1.,eye=1.15,mouth=(.6,1.1,0.),brow=1.2,look=(.2,-.1),lh=(-.10,.74),rh=(.10,.74),lk='flat',rk='flat',la=70,ra=110,ltop=1,rtop=1,le=-1,re=1,shadow=0);ink.draw(c,660,1720,1320,turn=.15,lid=1.,mouth=cue('areyou',b,t,-.2,'dot') if t>b-.03 else cue('dadq',.12,t,-.1,'dot'),look=(.3,-.2),brow=K([(0,1.),(b,.5)],t),tilt=K([(0,0),(b,-6)],t),shadow=0)
def c21(c,t):   # well
    dad.draw(c,900,1980,1720,turn=-.15,lid=K([(0,.9),(.30,.55),(1.25,.5)],t),mouth=cue('part',.42,t,.1,'flat'),look=(K([(0,-.6),(.22,.6),(.40,-.5)],t,.08),0),brow=K([(0,.7),(.40,.2)],t),tilt=K([(0,0),(.42,5)],t),rh=(.27,.56),rk='fist',re=-1,shadow=0);q=[*dad.P((.27,.56))];_shade(c,q[0]+190,q[1]-10,1500,12);dad.hand((.27,.56),(.2,1),'fist',-1)
def c22(c,t):   # thud
    u=min(1,t/.42);ink.draw(c,620,1500,1060,turn=.4 if t<.5 else .7,lid=1. if t<.5 else .7,mouth='dot',look=(.8,.4),brow=.6,shadow=0);c.save();c.rotate(86*u*u,1330,1500);oma.draw(c,1330,1500,1060,turn=0,lid=1.,eye=1.15,mouth='flat',brow=1.2,lh=(-.17,.36),rh=(.17,.36),shadow=0);c.restore();word(c,'THUD',1300,760,150,'F6C445',t-.44,-6,1.)
SHAKE.update(c9=lambda t:((12*math.exp(-(t-1.72)*8)*math.sin(t*90),0) if t>1.72 else (0,0)),c22=lambda t:((0,16*math.exp(-(t-.42)*9)*math.sin(t*80)) if t>.42 else (0,0)))
SH=[(c1,R25(q_['sat']+.10),'A',(1.55,560,640),(1.75,520,600),0,0),(c2,1.86,'X',(1.05,980,500),(1.09,1040,500),0,0),(c3,.90,'L',(1.02,960,560),(1.06,960,570),1,0),(c4,R25(q_['why']+.22),*Z('H',1.5,1.58,700,470,9)),(c5,.96,*Z('H',1.5,1.56,1250,470,9)),(c6,R25(q_['socks']+.18),*Z('W',1.4,1.46,1000,380,12)),(c7,R25(q_['dog']+.14),*Z('W',1.4,1.46,900,380,12)),(c8,R25(q_['gap']+.18),*Z('W',1.4,1.46,1000,380,12)),(c9,R25(q_['hat']+.30),*Z('W',1.4,1.5,900,380,12)),(c10,R25(q_['justs']+.20),*Z('S',1.7,1.76,600,420,10)),(c11,R25(q_['ninja']+.36),*Z('W',1.7,1.86,1100,420,10)),(c12,R25(q_['laugh']+.12),'S',(1.,960,560),(1.06,960,560),0,0),(c13,R25(q_['deckc']+.12),*Z('B',1.6,1.7,1200,760,7)),(c14,R25(q_['corner']+.12),'W',(1.10,960,570),(1.20,1080,570),0,0),(c15,R25(q_['lamp']+.12),*Z('W',1.7,1.8,900,420,10)),(c16,R25(q_['always']+.26),*Z('S',1.7,1.76,600,420,10)),(c17,R25(q_['plug']+.24),*Z('W',1.7,1.8,900,420,10)),(c18,R25(q_['silent']+.20),'T',(1.,960,540),(1.20,960,640),0,0),(c19,R25(q_['shade']+.20),'T',(1.10,960,470),(1.22,960,420),0,0),(c20,R25(.95+q_['areyou']+.22),*Z('S',1.6,1.66,700,420,10)),(c21,1.72,*Z('T',1.5,1.56,1000,440,10)),(c22,1.10,*Z('W',1.3,1.32,800,480,9))]
if __name__=='__main__':stage_main('c5')
