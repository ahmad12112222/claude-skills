"""DAD NINJA, clip seven: find him before six.   seventh.py - [shot.frame,..] | smoke | run"""
n7=lambda a,b:('nar7',a,b);o7=lambda a,b:('oma7',a,b);i7=lambda a,b:('ink7',a,b)
CUE_T=dict(sunday=n7(.06,2.31),man=n7(4.07,7.92),arrest=n7(9.15,10.85),tickle=n7(11.98,13.13),len=n7(14.22,16.14),found=i7(.23,.74),wife=('len7',.04,1.77),sorry=i7(3.28,3.83),post=n7(17.24,19.08),who=o7(.13,1.14),twenty=n7(19.89,21.13),tea=n7(22.24,24.13),warm=n7(25.15,25.74),toy=o7(2.67,3.96),half=n7(26.89,29.50),notice=n7(30.28,31.58),quiet=n7(32.64,33.79))
exec(open('snowkit.py').read())
def t1(c,t):hands(c,'W',2+t*.02,2);bell_(c,'W');[(P.draw(c,*at('W',x,-3.2)[:2],h*at('W',x,-3.2)[2],back=1,turn=0,tilt=2*math.sin(t*3+x)),) for P,x,h in((ink,-.5,1.36),(oma,.45,1.34))];flakes(c,t)
def t2(c,t):   # he could be anything
    c.drawRect(skia.Rect.MakeWH(1920,1080),Pt('1A1048',.30));L=(('CDE8F6',lambda:dad.draw(c,0,620,820,turn=.1,lid=.6,mouth='flat',shadow=0)),('F6D88A',lambda:(dad.draw(c,0,420,560,lid=.02,mouth='flat',shadow=0,**_LAMP),_shade(c,0,-130,620))),('B8E0A0',lambda:bushman(c,0,250,420,t)),('F0B8C8',lambda:hatman(c,0,260,560)))
    for j,(col,f) in enumerate(L):card(c,300+440*j,520+(-1)**j*26,410,620,col,t-(.10,.85,1.60,2.35)[j]-.0,f,(-4,3,-2,4)[j])
    word(c,'?',300+440*3,150,1,'F6C445',-1)
def bushman(c,x,y,s,t=0):   # a bush with glasses
    r=np.random.default_rng(5);p=skia.Path()
    for i in range(18):a=i/18*6.283;R=s*(.52+.06*(i%2));P=(x+R*math.cos(a),y-s*.34+R*.82*math.sin(a));(p.moveTo if i==0 else p.lineTo)(*P)
    p.close();q=Pt('3E9A48');q.setPathEffect(skia.CornerPathEffect.Make(s*.10));c.drawPath(p,q);c.save();c.clipPath(p,doAntiAlias=True);[c.drawOval(skia.Rect.MakeXYWH(x+r.uniform(-.5,.5)*s,y-s*.34+r.uniform(-.45,.45)*s,s*.09,s*.055),Pt('7AD06A',.8)) for _ in range(26)];c.restore();q=Pt(LN,1,s*.025);q.setPathEffect(skia.CornerPathEffect.Make(s*.10));c.drawPath(p,q)
    for k in(-1,1):c.drawCircle(x+k*.15*s,y-.40*s,.12*s,Pt('FFFFFF'));c.drawOval(skia.Rect.MakeXYWH(x+k*.15*s-.045*s,y-.47*s,.09*s,.13*s),Pt(LN));c.drawCircle(x+k*.15*s,y-.40*s,.12*s,Pt(LN,1,s*.028))
    c.drawLine(x-.03*s,y-.40*s,x+.03*s,y-.40*s,Pt(LN,1,s*.028));p=skia.Path();p.moveTo(x-.14*s,y-.18*s);p.quadTo(x-.06*s,y-.30*s,x,y-.24*s);p.quadTo(x+.06*s,y-.30*s,x+.14*s,y-.18*s);p.quadTo(x,y-.16*s,x-.14*s,y-.18*s);p.close();c.drawPath(p,Pt('5A3626'));c.drawPath(p,Pt(LN,1,s*.016))
def hatman(c,x,y,s):   # a hatstand with a tie
    c.drawLine(x,y,x,y-.95*s,Pt(LN,1,.075*s));c.drawLine(x,y,x,y-.95*s,Pt('A8622E',1,.050*s));[c.drawLine(x,y-.02*s,x+q*.24*s,y+.05*s,Pt(LN,1,.06*s)) for q in(-1,1)]
    for q,z in((-1,.84),(1,.84),(-1,.62),(1,.62)):c.drawLine(x,y-(z-.06)*s,x+q*.20*s,y-z*s,Pt(LN,1,.05*s));c.drawLine(x,y-(z-.06)*s,x+q*.20*s,y-z*s,Pt('A8622E',1,.030*s))
    dad.draw(c,x,y+1.10*s,1.42*s,turn=0,lid=.9,mouth='flat',shadow=0) if 0 else 0;c.drawOval(skia.Rect.MakeXYWH(x-.34*s,y-.94*s,.28*s,.09*s),Pt('3E4A7A'));rr(c,x-.28*s,y-1.05*s,.16*s,.14*s,.03*s,'3E4A7A',.016*s,0);[c.drawCircle(x+q*.075*s,y-.70*s,.06*s,Pt('FFFFFF')) or c.drawCircle(x+q*.075*s,y-.70*s,.06*s,Pt(LN,1,.016*s)) or c.drawOval(skia.Rect.MakeXYWH(x+q*.075*s-.02*s,y-.735*s,.04*s,.07*s),Pt(LN)) for q in(-1,1)];p=skia.Path();p.addPoly([skia.Point(x-.03*s,y-.55*s),skia.Point(x+.03*s,y-.55*s),skia.Point(x+.05*s,y-.26*s),skia.Point(x,y-.18*s),skia.Point(x-.05*s,y-.26*s)],True);c.drawPath(p,Pt('E2263C'));c.drawPath(p,Pt(LN,1,.018*s))
def scare(c,x,y,s,t,head=1,hy=0.):   # he is not under arrest for anything
    c.drawLine(x,y,x,y-.70*s,Pt(LN,1,.06*s));c.drawLine(x,y,x,y-.70*s,Pt('9A6A3A',1,.038*s));c.drawLine(x-.46*s,y-.66*s,x+.46*s,y-.66*s,Pt(LN,1,.055*s));c.drawLine(x-.46*s,y-.66*s,x+.46*s,y-.66*s,Pt('9A6A3A',1,.034*s))
    for q in(-1,1):[c.drawLine(x+q*.44*s,y-.66*s,x+q*(.52+.02*j)*s,y-(.60+.035*j)*s,Pt('F2C44E',1,.014*s)) for j in range(5)]
    p=skia.Path();p.moveTo(x-.40*s,y-.73*s);p.lineTo(x+.40*s,y-.73*s);p.lineTo(x+.40*s,y-.58*s);p.lineTo(x+.15*s,y-.56*s);p.lineTo(x+.19*s,y-.24*s);p.lineTo(x-.19*s,y-.24*s);p.lineTo(x-.15*s,y-.56*s);p.lineTo(x-.40*s,y-.58*s);p.close();c.drawPath(p,Pt('7A5AB8'));rr(c,x-.02*s,y-.46*s,.13*s,.12*s,.01*s,'F2A03A',.012*s,0);c.drawPath(p,Pt(LN,1,.022*s));[c.drawLine(x+(-.17+.045*j)*s,y-.24*s,x+(-.18+.048*j)*s,y-.17*s,Pt('F2C44E',1,.014*s)) for j in range(8)]
    hx,hyy=x,y-.90*s+hy;c.drawCircle(hx,hyy,.165*s,Pt('E8CFA0'));c.drawCircle(hx,hyy,.165*s,Pt(LN,1,.020*s));[c.drawLine(hx+q*.065*s-.025*s,hyy-.03*s-.025*s,hx+q*.065*s+.025*s,hyy-.03*s+.025*s,Pt(LN,1,.014*s)) or c.drawLine(hx+q*.065*s+.025*s,hyy-.03*s-.025*s,hx+q*.065*s-.025*s,hyy-.03*s+.025*s,Pt(LN,1,.014*s)) for q in(-1,1)];c.drawLine(hx-.07*s,hyy+.07*s,hx+.07*s,hyy+.07*s,Pt(LN,1,.012*s));[c.drawLine(hx+(-.06+.03*j)*s,hyy+.055*s,hx+(-.06+.03*j)*s,hyy+.085*s,Pt(LN,1,.010*s)) for j in range(5)];p=skia.Path();p.moveTo(hx-.03*s,hyy+.0*s);p.lineTo(hx+.11*s,hyy+.03*s);p.lineTo(hx-.02*s,hyy+.045*s);p.close();c.drawPath(p,Pt('F08A3A'));c.drawPath(p,Pt(LN,1,.010*s))
    c.drawOval(skia.Rect.MakeXYWH(hx-.27*s,hyy-.17*s,.54*s,.09*s),Pt('D8A03E'));c.drawOval(skia.Rect.MakeXYWH(hx-.27*s,hyy-.17*s,.54*s,.09*s),Pt(LN,1,.018*s));p=skia.Path();p.moveTo(hx-.13*s,hyy-.13*s);p.lineTo(hx-.07*s,hyy-.32*s);p.lineTo(hx+.09*s,hyy-.30*s);p.lineTo(hx+.13*s,hyy-.13*s);p.close();c.drawPath(p,Pt('E8B44E'));c.drawPath(p,Pt(LN,1,.018*s))
def t3(c,t):   # you are nicked
    X,Y,s=at('F',-13.0,1.9);scare(c,X,Y+10,1.62*s,t);X1,Y1,s1=at('F',-14.15,1.0);ink.draw(c,X1,Y1,1.36*s1,turn=.5,lid=.7,ang=14,mouth='flat',brow=0,look=(.7,.5),rh=(.34,.56),rk='fist',re=-1,rtop=1);scarf(c,ink,'F6C445',t);X2,Y2,s2=at('F',-11.9,1.0);oma.draw(c,X2,Y2,1.34*s2,turn=-.5,lid=.7,ang=14,mouth=(.5,.8,-.2) if math.sin(t*16)>0 else 'flat',brow=0,look=(-.7,.5),lh=(-.30,.66+.03*math.sin(t*10)),lk='point',la=165,le=1,ltop=1);scarf(c,oma,'E2463E',t)
def t3b(c,t):   # it had the right to remain silent
    d=max(0,t-.34);scare(c,960,1560,1500,t,hy=min(520,1500*d*d) if t>.34 else 0);[c.drawCircle(960+math.cos(a)*(90+300*d),700-math.sin(a)*60+500*d*d,8,Pt('F2C44E')) for a in np.arange(9)*.7 if t>.34]
    ink.draw(c,240,1560,1100,turn=.5,lid=1.,mouth='dot' if t>.34 else 'flat',brow=.9,look=(.8,.3 if t<.5 else .9),shadow=0);scarf(c,ink,'F6C445',t)
_GR=[.25,.50,.12,0,.06,.25,.50,.12,0,.07,.26,.50,.14,0,.10,0,0,0,1,0]
_fo=Pup(**dict(STAN,legc='8A8AA0'))
def statue(c,x,y,H_,t,**k):dim(c,_GR);_fo.draw(c,x,y,H_,**{**dict(turn=0,lid=.02,mouth='flat',rh=(.20,.72),rk='flat',ra=70,re=-1,lh=(-.13,.38),lk='fist',shadow=0),**k});c.restore()
_t3=open('third.py').read();exec(_t3[_t3.index("def pigeon("):_t3.index("# ---------------------------------------------------------------- socks")])
def feather(c,x,y,s,r):c.save();c.translate(x,y);c.rotate(r);p=skia.Path();p.moveTo(0,0);p.cubicTo(-.28*s,-.3*s,-.20*s,-.85*s,.05*s,-1.0*s);p.cubicTo(.26*s,-.75*s,.18*s,-.25*s,0,0);p.close();c.drawPath(p,Pt('F0668E'));c.drawPath(p,Pt(LN,1,.05*s));c.drawLine(0,.25*s,.03*s,-.85*s,Pt(LN,1,.04*s));c.restore()
def t4(c,t):
    X,Y,s=at('Q',7.0,3.2,1.27);statue(c,X,Y,1.74*s*1.05,t);h=[*_fo.P(_fo.h(.2,1.35))];pigeon(c,h[0],h[1]+10,70,t,look=1.6);X1,Y1,s1=at('Q',8.15,2.3,.02);q=.05*math.sin(t*22);ink.draw(c,X1,Y1,1.36*s1,turn=-.5,lid=.8,mouth='smirk',look=(-.6,-.9),lh=(-.28,.88+q),lk='fist',le=1,ltop=1,lean=-4);scarf(c,ink,'F6C445',t);z=[*ink.P((-.28,.90+q))];feather(c,z[0],z[1],90,-30+20*math.sin(t*22))
def t4b(c,t):   # nothing
    statue(c,1120,2000,1640,t,turn=-.1,rh=(.17,.40),rk='relax',ra=None);h=[*_fo.P(_fo.h(.3,1.30))];pigeon(c,h[0],h[1]+30,330,t,look=2.4,blink=.45<t<.56);ink.draw(c,330,1560,1080,turn=.5,lid=.7,mouth='flat',look=(.7,-.5),shadow=0);scarf(c,ink,'F6C445',t)
def t5(c,t):   # one good pull.  he has hold of him the whole way over
    X,Y,s=at('B',-7.0,2.45,.40);Hl=1.72*s*.96;Yl=Y+.05*s;X1,Y1,s1=at('B',-5.72,1.75);Hi=1.36*s1;G,P0,T,T2=.34,.62,.92,1.30
    hl=K([(0,(.13,.56)),(G-.04,(.27,.50),.08),(P0,(.40,.56),.18)],t)
    if t<T:
        pull=min(1,max(0,(t-P0)/.26));sx=X+pull*46;len_.draw(c,sx,Yl,Hl,sit=0.,turn=.1+.35*pull,lid=.6 if t<G else 1.,eye=1. if t<G else 1.12,brow=0 if t<G else 1.1,mouth='smile' if t<G else 'dot' if t<P0 else 'wob',lean=11*pull,look=(0,.5) if t<G else (.9,0),lh=(-.17,.47),rh=hl,lk='fist',rk='fist' if t<G else 'flat',rtop=1,re=1,shadow=0);scarf(c,len_,'3E86D8',t)
        if t<G:news(c,len_,.50,.17,.25)
        else:d=t-G;c.save();c.translate(X-60*d-.05*Hl,Yl-.50*Hl+900*d*d);c.rotate(-60*d);rr(c,-.16*Hl,-.12*Hl,.32*Hl,.22*Hl,5,'FBF6EA',5,0);[c.drawLine(-.13*Hl,(-.07+.04*q)*Hl,.13*Hl,(-.07+.04*q)*Hl,Pt('9A92B4',1,5)) for q in range(4)];c.restore()
        px,py=[*len_.P(hl)]
    else:
        u=min(1,(t-T)/(T2-T));e=u*u*(3-2*u);hx,hy=(lambda a:(-.36*math.cos(a),.66+.44*math.sin(a)))(e*math.pi) if e<1 else (.36,.66);hy=hy-.44*max(0,e-.55)/.45;px,py=X1+hx*Hi,Y1-hy*Hi
    hix,hiy=(px-X1)/Hi,(Y1-py)/Hi;rch=t>G-.02
    def inky():
        ink.draw(c,X1,Y1,Hi,turn=-.5 if t<T else K([(0,-.5),(.12,.5)],t-T),lid=.9,ang=12,mouth='flat' if t<T else (.8,1.,.9),brow=.2,lh=(hix,hiy) if rch else K([(0,(-.14,.42)),(.10,(-.26,.60))],t),lk='fist' if rch else 'open',la=170 if not rch else None,le=1 if hix<.1 else -1,ltop=1,rh=(hix+.03,hiy-.02) if t>P0 else (.14,.42),rk='fist',re=-1,rtop=1,lean=K([(0,-4),(P0,13,.12),(T,-4,.10),(T2,16,.10)],t),lft=(-.13,0) if t>P0 else (-.07,0),rft=(.13,0) if t>P0 else (.07,0));scarf(c,ink,'F6C445',t)
    if t>=T:
        rot_=92+192*e;c.save();c.rotate(rot_,px,py);d=t-T2;len_.draw(c,px-.05*Hl,py+.90*Hl,Hl,turn=.2,lid=1. if d<.25 else .9,eye=1.15,brow=1.2,mouth=(1.,1.1,-.5) if d<.10 else 'wob',lh=(-.05,.93) if d<0 else (-.30,.52),rh=(.05,.90),lk='open' if d>0 else 'fist',rk='fist',ltop=1,rtop=1,le=1,re=-1,shadow=0,lft=(-.13-.05*math.sin(t*30)*(d<0),.03),rft=(.13,.03-.05*math.sin(t*30)*(d<0)),walk=1);c.restore();inky()
        if d>0:[c.drawCircle(px+.10*Hl+a*(120+420*min(1,d*3))*1.0,Y1-16-math.sin(min(1,d*2.6)*math.pi)*(70+60*(k%3)),(40-7*(k%4))*(1-min(1,d/.6))+2,Pt('FFFFFF',.95)) for k,a in enumerate(np.linspace(-.3,1.5,11)) if d<.6]
    else:inky()
def t6(c,t):ink.draw(c,960,1740,1400,turn=.1,lid=1.,ang=6,mouth=cue('found',.06,t,.6,'smile'),brow=.7,rh=(.25,.78),rk='point',ra=70,re=-1,shadow=0);scarf(c,ink,'F6C445',t)
def t7(c,t):len_.draw(c,860,1980,1720,turn=-.2,lid=1.,mouth=cue('wife',.06,t,-.5,'flat'),brow=1.,ang=-4,look=(-.5,.1),lh=(-.25,.64),rh=(.22,.60),lk='open',rk='open',la=118,ra=62,le=1,re=-1,tilt=K([(0,0),(.1,-5),(1.0,4)],t),red=.10,shadow=0);scarf(c,len_,'3E86D8',t);sb=[*len_.P(len_.h(0,.86))];p=skia.Path();p.moveTo(sb[0]-170,sb[1]+20);p.cubicTo(sb[0]-170,sb[1]-130,sb[0]+170,sb[1]-130,sb[0]+170,sb[1]+20);p.quadTo(sb[0]+90,sb[1]-20,sb[0]+40,sb[1]+24);p.quadTo(sb[0]-30,sb[1]-16,sb[0]-80,sb[1]+26);p.close();c.drawPath(p,Pt('FFFFFF'));c.drawPath(p,Pt(LN,1,10))
def t8(c,t):ink.draw(c,960,1740,1400,turn=.2,lid=.9,mouth=cue('sorry',.16,t,-.3,'flat'),look=(.5,-.5),brow=.9,tilt=K([(0,0),(.16,6)],t),lh=(-.05,.58),rh=(.05,.58),lk='fist',rk='fist',red=.14,shadow=0);scarf(c,ink,'F6C445',t)
def dlamp(c,x,y,s,a):   # a desk lamp for serious questions
    c.drawLine(x,y,x-.30*s,y-.5*s,Pt(LN,1,.09*s));c.drawLine(x-.30*s,y-.5*s,x,y-.95*s,Pt(LN,1,.09*s));c.drawOval(skia.Rect.MakeXYWH(x-.3*s,y-.06*s,.6*s,.14*s),Pt(LN));c.save();c.translate(x,y-.95*s);c.rotate(a);p=skia.Path();p.moveTo(-.08*s,-.10*s);p.lineTo(-.08*s,.10*s);p.lineTo(.34*s,.28*s);p.lineTo(.34*s,-.28*s);p.close();c.drawPath(p,Pt('3FA06A'));c.drawPath(p,Pt(LN,1,.05*s));q=skia.Path();q.moveTo(.34*s,-.26*s);q.lineTo(1.5*s,-.62*s);q.lineTo(1.5*s,.62*s);q.lineTo(.34*s,.26*s);q.close();c.drawPath(q,Pt('FFF2B0',.5,0,.05*s));c.restore()
def t9(c,t):
    X,Y,s=at('B',-3.75,2.35);oma.draw(c,X,Y,1.34*s,turn=-.5,lid=.6,ang=16,mouth='flat',look=(-.8,-.1),lh=K([(0,(-.14,.36)),(.9,(-.32,.66))],t,.2),lk='point' if t>.9 else 'fist',la=172 if t>.9 else None,le=1,ltop=1,rh=(.16,.52),rk='fist',re=1);scarf(c,oma,'E2463E',t);X2,Y2,_=at('B',-5.75,2.35);dlamp(c,X2,Y2,.9*s,12)
def t10(c,t):   # from inside the postbox
    oma.draw(c,960,1560,1300,turn=-.05,lid=.6,ang=16,mouth=cue('who',.08,t,-.4,'flat'),look=(0,.1),brow=0,tilt=K([(0,0),(.1,-5)],t),lh=(-.28,.72),rh=(.28,.72),lk='flat',rk='flat',la=80,ra=100,le=1,re=-1,shadow=0);scarf(c,oma,'E2463E',t);p=skia.Path();p.addRect(skia.Rect.MakeXYWH(-200,-200,2400,1500));p.addRoundRect(skia.Rect.MakeXYWH(150,210,1620,560),40,40,skia.PathDirection.kCCW);c.drawPath(p,Pt('6A0E18'));c.drawRoundRect(skia.Rect.MakeXYWH(150,210,1620,560),40,40,Pt(LN,1,22));[rr(c,x,830+20*i,300,170,10,'FBF7EC',9,0) for i,x in enumerate((260,720,1240))]
def t11(c,t):   # he is good.  he is very good
    X,Y,s=at('B',-3.75,2.35);oma.draw(c,X,Y,1.34*s,turn=-.5,lid=.45,mouth='flat',brow=.6,look=(-.7,0),tilt=5,lh=(-.10,.60),rh=(.14,.34),lk='flat',ltop=1,sweat=((.6,.5),));scarf(c,oma,'E2463E',t);h=[*oma.P(oma.h(0,1.30))];p=skia.Path();p.moveTo(h[0]-.20*s,h[1]+.10*s);p.cubicTo(h[0]-.18*s,h[1]-.20*s,h[0]+.18*s,h[1]-.20*s,h[0]+.20*s,h[1]+.10*s);p.close();c.drawPath(p,Pt('FFFFFF'));c.drawPath(p,Pt(LN,1,6));X2,Y2,_=at('B',-5.75,2.35);dlamp(c,X2,Y2,.9*s,12);flakes(c,t*3+4,60);clk(c,1560,330,110,2+t*.9)
def clk(c,x,y,r,h):
    c.drawCircle(x,y,r*1.12,Pt(LN));c.drawCircle(x,y,r,Pt('FFFDF6'));[c.drawLine(x+r*.78*math.sin(a),y-r*.78*math.cos(a),x+r*.90*math.sin(a),y-r*.90*math.cos(a),Pt(LN,1,r*.07)) for a in np.arange(12)*math.pi/6]
    for a,l,w in((h*math.pi/6,.48,.11),((h%1)*2*math.pi,.72,.08)):c.drawLine(x,y,x+r*l*math.sin(a),y-r*l*math.cos(a),Pt(LN,1,r*w))
def cup(c,x,y,s,t):
    for q in(-1,0,1):p=skia.Path();p.moveTo(x+q*.22*s,y-.95*s);p.cubicTo(x+(q*.22+.16*math.sin(t*3+q))*s,y-1.2*s,x+(q*.22-.16*math.sin(t*3+q))*s,y-1.45*s,x+q*.24*s,y-1.75*s);c.drawPath(p,Pt('FFFFFF',.75,.07*s,.02*s))
    c.drawOval(skia.Rect.MakeXYWH(x-.75*s,y-.12*s,1.5*s,.24*s),Pt('FBF7FF'));c.drawOval(skia.Rect.MakeXYWH(x-.75*s,y-.12*s,1.5*s,.24*s),Pt(LN,1,.05*s));c.drawArc(skia.Rect.MakeXYWH(x+.25*s,y-.70*s,.45*s,.45*s),-90,180,False,Pt(LN,1,.17*s));c.drawArc(skia.Rect.MakeXYWH(x+.25*s,y-.70*s,.45*s,.45*s),-90,180,False,Pt('4AC0D8',1,.09*s));p=skia.Path();p.moveTo(x-.45*s,y-.85*s);p.lineTo(x+.45*s,y-.85*s);p.quadTo(x+.42*s,y-.05*s,x,y-.03*s);p.quadTo(x-.42*s,y-.05*s,x-.45*s,y-.85*s);p.close();c.drawPath(p,Pt('4AC0D8'));c.drawLine(x-.28*s,y-.66*s,x-.24*s,y-.34*s,Pt('FFFFFF',.8,.06*s));c.drawPath(p,Pt(LN,1,.05*s));c.drawOval(skia.Rect.MakeXYWH(x-.45*s,y-.94*s,.9*s,.18*s),Pt('8A4A1E'));c.drawOval(skia.Rect.MakeXYWH(x-.45*s,y-.94*s,.9*s,.18*s),Pt(LN,1,.05*s))
def t12a(c,t):X,Y,s=at('Q',9.6,2.2,.80);cup(c,X,Y,.15*s*(1+.25*math.exp(-t*12)),t)
def t12b(c,t):X,Y,s=at('Q',7.25,2.95,1.27);cup(c,X,Y,.15*s*(1+.25*math.exp(-t*12)),t)
def t12c(c,t):X,Y,s=at('B',-4.9,3.0,1.57);cup(c,X,Y,.15*s*(1+.25*math.exp(-t*12)),t)
def t12d(c,t):   # still warm
    ink.draw(c,1060,1740,1380,turn=-.15,lid=.75,mouth='flat',look=(-.5,.6),brow=.4,lh=(-.14,.54),rh=(.03,.54),lk='fist',rk='fist',le=-1,re=1,ltop=1,rtop=1,shadow=0);scarf(c,ink,'F6C445',t);q=[*ink.P((-.055,.54))];cup(c,q[0],q[1]+50,170,t);ink.hand((-.145,.53),(.6,.8),'fist',1);ink.hand((.035,.53),(-.6,.8),'fist',-1);oma.draw(c,330,1620,1180,turn=.5,lid=1.,mouth='dot',brow=.9,look=(.8,.4),shadow=0);scarf(c,oma,'E2463E',t)
def t13(c,t):oma.draw(c,960,1740,1400,turn=.3,lid=.5,ang=14,mouth=cue('toy',.08,t,-.4,'flat'),look=(K([(0,-.7),(.7,.8)],t,.2),-.1),brow=0,tilt=K([(0,0),(.1,-4)],t),shadow=0);scarf(c,oma,'E2463E',t)
def t14(c,t):   # everywhere.  they are sitting where Uncle Len was
    for P,x,h,tn,tl,col in((ink,-7.35,1.36,.15,9,'F6C445'),(oma,-6.75,1.34,-.15,-9,'E2463E')):X,Y,s=at('B',x,2.45,.40);P.draw(c,X,Y+.01*s,h*s,sit=0.,turn=tn,lid=K([(0,.5),(1.3,.30)],t,.3),mouth='flat',tilt=tl,brow=.5,bob=-.006+.005*math.sin(t*2.4+x),lh=(-.13,.34),rh=(.13,.34),shadow=0,look=(0,.5));scarf(c,P,col,t)
    flakes(c,t)
def t15(c,t):ink.draw(c,960,1740,1400,turn=K([(0,0),(.5,.35)],t),lid=K([(0,.5),(.5,1.)],t),mouth='flat',look=(K([(0,0),(.5,.9),(1.0,-.9)],t,.1),0),brow=K([(0,.1),(.5,.8)],t),tilt=K([(0,0),(.5,7)],t),rh=K([(0,(.16,.40)),(.5,(.24,.80))],t,.2),rk='flat' if t>.5 else 'relax',ra=70 if t>.5 else None,re=-1,shadow=0);scarf(c,ink,'F6C445',t)
def t16(c,t):   # round the corner, one head above the other
    x0=1120;a=K([(0,0),(.12,1,.20)],t);b=K([(0,0),(.34,1,.20)],t);c.save();c.clipRect(skia.Rect.MakeLTRB(-200,-200,x0+20,1300))
    for P,y,k,hh,col in((oma,1290,b,1180,'E2463E'),(ink,1740,a,1240,'F6C445')):P.draw(c,x0+330-(430 if P is oma else 470)*k,y,hh,turn=-.55,lid=K([(0,.8),(.62,1.)],t),eye=K([(0,1.),(.62,1.12)],t),mouth='flat' if t<.62 else 'dot',look=(-.9,.1),brow=K([(0,.2),(.62,1.1)],t),tilt=-9*k,shadow=0);scarf(c,P,col,t)
    c.restore();c.drawRect(skia.Rect.MakeLTRB(x0,-200,2300,1300),Pt('D9C7AC'));r=np.random.default_rng(3);[c.drawCircle(r.uniform(x0+40,2000),r.uniform(0,1080),r.uniform(3,9),Pt('C2AE92',.8)) for _ in range(60)]
    for j in range(6):w_=210 if j%2 else 320;rr(c,x0-26,-60+200*j,w_,186,18,'EBDDC6',11);c.drawLine(x0+6,-30+200*j,x0+6,90+200*j,Pt('FFFFFF',.7,12))
    for P,k,y in((oma,b,470),(ink,a,835)):   # fingers on the stone
        if k>.6:P.c=c;P.sd=0;P.k=1240;P.lw=10;P.org=V(x0+8,y);P.hand((0,0),(1,.1),'flat',1,1.)
    flakes(c,t,26)
rz=lambda x,y,z0,z1:((z0,x,y),(z1,x,y),0,0)
SHAKE.update(t5=lambda t:((12*math.exp(-(t-1.30)*7)*math.sin(t*80),10*math.exp(-(t-1.30)*7)*math.sin(t*71)) if t>1.30 else (0,0)))
SH=[(t1,R25(q_['sunday']+.16),'W',(1.,960,540),(1.24,960,520),0,0),(t2,R25(q_['man']+.14),*Z('G',1.3,1.36,960,520,10)),(t3,R25(q_['arrest']+.12),'F',(1.05,960,560),(1.14,960,570),0,0),(t3b,.92,*Z('F',1.5,1.54,960,520,7)),(t4,R25(q_['tickle']+.20),'Q',(1.15,860,480),(1.24,860,450),0,0),(t4b,.84,*Z('Q',1.6,1.64,900,300,8)),(t5,R25(q_['len']+.24),'B',(1.10,900,560),(1.16,940,570),0,0),(t6,.82,*Z('B',1.6,1.66,1000,460,9)),(t7,R25(q_['wife']+.16),*Z('B',1.6,1.66,600,460,9)),(t8,.96,*Z('B',1.6,1.64,1100,460,9)),(t9,R25(q_['post']+.10),'B',(1.35,1260,600),(1.46,1260,600),0,0),(t10,R25(q_['who']+.28),*Z('B',1.5,1.56,1300,480,9)),(t11,R25(q_['twenty']+.20),'B',(1.40,1260,600),(1.44,1260,600),0,0),(t12a,.74,'Q',*rz(*[round(v) for v in at('Q',9.6,2.2,.95)[:2]],2.5,2.7)),(t12b,.74,'Q',*rz(*[round(v) for v in at('Q',7.25,2.95,1.45)[:2]],2.4,2.6)),(t12c,.70,'B',*rz(*[round(v) for v in at('B',-4.9,3.0,1.75)[:2]],2.4,2.6)),(t12d,1.0,*Z('Q',1.5,1.56,800,420,9)),(t13,R25(q_['toy']+.24),*Z('B',1.6,1.70,900,460,9)),(t14,R25(q_['half']+.14),'B_E',(1.30,820,640),(1.42,820,650),0,0),(t15,R25(q_['notice']+.16),*Z('B_E',1.6,1.68,700,460,9)),(t16,R25(q_['quiet']+.75),*Z('G_E',1.4,1.44,700,520,9))]
if __name__=='__main__':stage_main('c7')
