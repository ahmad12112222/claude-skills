"""Shared by the snowy clips: cameras, scarves, clock hands, the bell, the sledge, the townspeople."""
PLT=dict(W='rt/W',G='rt/G',T='rt/T',B='rt/B',Q='rt/Q',F='rt/F',M='rt/M',C='rt/C');ALT={k:'tp/'+k for k in PLT};GAM={k:1.10 for k in PLT}
CAMS_=dict(W=((0,-14.5,2.5),(0,8,3.9),25),G=((0,-6.4,1.20),(0,6,2.55),26),T=((-.9,-.6,1.2),(.3,9.3,5.5),27),B=((-6.3,-2.9,1.35),(-6.3,4,1.32),29),Q=((7.9,-2.6,1.45),(7.9,4.2,1.72),29),F=((-13.2,-3.2,1.3),(-13.2,3.4,1.35),29),M=((4,-6,2.2),(15,60,20),33),C=((0,1.9,5.2),(0,9.6,6.15),38))
exec(open('stage.py').read())
_t=open('fifth.py').read();exec(_t[_t.index("def card(c"):_t.index("def evid(")]);_t=open('first.py').read()
from lamp import shade as _shade,head_px as _hpx,LAMP as _LAMP
ink=Pup(**dict(INKH,age='kid',topc='C8323E',cord='F6C445',legc='2A2A5E'));oma=Pup(**OMARI)
def scarf(c,P,col='F6C445',t=0,d2=None):   # wound once round the neck, with a tail
    if P.sd:   # side on: a band round the neck and the tail blowing out behind
        a=P.a;sh,R,q=a['sh'],a['R'],-P.sd;d2=d2 or mix(col,'FFFFFF',.45);P.c=c;f=.018*math.sin(t*13);z=P.path([P.tr((q*R*.30,sh+.020)),P.tr((q*(R*.55+.10),sh-.004+f)),P.tr((q*(R*.55+.19),sh-.030-f)),P.tr((q*(R*.55+.17),sh-.075-f)),P.tr((q*(R*.50+.08),sh-.050+f)),P.tr((q*R*.30,sh-.034))],1,.8);P.shape(z,col,edge=.012,w=.95)
        z=P.path([P.tr((-R*.56,sh+.030)),P.tr((-R*.50,sh-.030)),P.tr((0,sh-.046)),P.tr((R*.50,sh-.030)),P.tr((R*.56,sh+.030)),P.tr((0,sh+.020))],1,.9);P.shape(z,col,edge=.014,w=1.,inner=lambda:[P.ln([P.tr((u*R,sh+.05)),P.tr((u*R*.9,sh-.05))],2.0,d2) for u in(-.3,.2)]);return
    a=P.a;sh,R=a['sh'],a['R'];d2=d2 or mix(col,'FFFFFF',.45);P.c=c;tl=.03*math.sin(t*6);z=P.path([P.tr((.030,sh-.005)),P.tr((.105,sh-.010)),P.tr((.110+tl,sh-.17)),P.tr((.040+tl,sh-.175))],1,.4);P.shape(z,col,edge=.012,w=.95,inner=lambda:[P.ln([P.tr((.03+tl*q,sh-.17*q)),P.tr((.115+tl*q,sh-.17*q))],2.0,d2) for q in(.55,.85)])
    z=P.path([P.tr((-R*.78,sh+.030)),P.tr((-R*.66,sh-.022)),P.tr((0,sh-.046)),P.tr((R*.66,sh-.022)),P.tr((R*.78,sh+.030)),P.tr((R*.45,sh+.040)),P.tr((0,sh+.016)),P.tr((-R*.45,sh+.040))],1,.9);P.shape(z,col,edge=.014,w=1.,inner=lambda:[P.ln([P.tr((q*R,sh+.05)),P.tr((q*R*.9,sh-.05))],2.0,d2) for q in(-.5,0,.5)])
def hands(c,cm,h,m,k=1.):   # the time on the tower
    X,Y,s=at(cm,0,8.16,6.95);r=.70*s*k
    for a,l,w in((h*math.pi/6,.50,.105),(m*math.pi/30,.80,.075)):c.drawLine(X,Y,X+r*l*math.sin(a),Y-r*l*math.cos(a),Pt(LN,1,r*w))
    c.drawCircle(X,Y,r*.10,Pt('E2263C'));c.drawCircle(X,Y,r*.10,Pt(LN,1,r*.03));return X,Y,r
def bell_(c,cm,a=0.,ham=0.):   # hanging in the arch
    X,Y,s=at(cm,0,8.9,5.86);k=s;c.save();c.translate(X,Y);c.drawLine(-.62*k,0,.62*k,0,Pt(LN,1,.14*k));c.drawLine(-.62*k,0,.62*k,0,Pt('8A5226',1,.09*k));c.rotate(a);c.drawLine(0,0,0,.16*k,Pt(LN,1,.12*k));c.drawCircle(0,.94*k,.085*k,Pt('8A5A1E'));c.drawCircle(0,.94*k,.085*k,Pt(LN,1,.03*k));p=skia.Path();p.moveTo(-.16*k,.14*k);p.cubicTo(-.34*k,.20*k,-.28*k,.60*k,-.46*k,.80*k);p.lineTo(.46*k,.80*k);p.cubicTo(.28*k,.60*k,.34*k,.20*k,.16*k,.14*k);p.close();c.drawPath(p,Pt('E8AE30'));c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(p,Pt('8A4A10',.55,.16*k,.06*k));c.drawLine(-.14*k,.30*k,-.20*k,.62*k,Pt('FFF4C8',.9,.05*k));c.drawLine(-.5*k,.70*k,.5*k,.70*k,Pt('B87A1E',1,.03*k));c.restore();c.drawPath(p,Pt(LN,1,.035*k));c.drawLine(0,.82*k,0,.92*k,Pt(LN,1,.10*k));c.drawLine(0,.80*k,0,.92*k,Pt('B87A1E',1,.055*k));c.drawCircle(0,.94*k,.085*k,Pt('8A5A1E'));c.drawCircle(0,.94*k,.085*k,Pt(LN,1,.03*k));c.restore();return X,Y,k
pip=Pup(**dict(PIP,topc='F0508A',top='hoodie',cord='FFFFFF',dung=0))
def sledge(c,x,y,s,t,sleep=1,flip=0):   # s = pixels for its length
    c.save();c.translate(x,y);c.drawOval(skia.Rect.MakeXYWH(-.56*s,-.03*s,1.12*s,.09*s),Pt('2A3A7A',.30,0,.02*s))
    for dy,col in((-.02,'7A4A22'),(0,'A8682E')):p=skia.Path();p.moveTo(-.50*s,dy*s);p.lineTo(.40*s,dy*s);p.cubicTo(.60*s,dy*s,.62*s,(-.24+dy)*s,.48*s,(-.24+dy)*s);c.drawPath(p,Pt(LN,1,.060*s));c.drawPath(p,Pt(col,1,.036*s))
    [(c.drawLine(q*s,-.02*s,q*s,-.16*s,Pt(LN,1,.050*s)),c.drawLine(q*s,-.02*s,q*s,-.16*s,Pt('A8682E',1,.028*s))) for q in(-.34,0,.30)];rr(c,-.48*s,-.205*s,.90*s,.065*s,.02*s,'D8924A',.014*s)
    b=.008*math.sin(t*2.6);c.save();c.rotate(-90,-.40*s,-.33*s);pip.draw(c,-.40*s,-.33*s+.02*s,.86*s,turn=.25,lid=.02 if sleep else 1.,mouth='flat' if sleep else 'dot',shadow=0,tilt=4) if 0 else 0;c.restore()
    H_=.84*s;c.save();c.rotate(90,.40*s,-.30*s);c.restore();c.save();c.translate(.36*s,-.29*s);c.rotate(-90);pip.draw(c,0,0,H_,turn=-.25,lid=.02 if sleep else 1.,mouth=(.35,.5,0.) if sleep else 'dot',shadow=0,lh=(-.10,.40),rh=(.10,.40));c.restore()
    p=skia.Path();p.moveTo(-.02*s,-.20*s);p.cubicTo(-.06*s,(-.52-b*4)*s,.44*s,(-.50-b*3)*s,.46*s,-.20*s);p.close();c.drawPath(p,Pt('3E6AC8'));c.save();c.clipPath(p,doAntiAlias=True);[c.drawLine((-.1+.12*j)*s,-.6*s,(-.1+.12*j)*s,0,Pt('F6D04A',.9,.018*s)) for j in range(6)];[c.drawLine(-.1*s,(-.44+.11*j)*s,.6*s,(-.44+.11*j)*s,Pt('E2463E',.8,.018*s)) for j in range(3)];c.drawPath(p,Pt('14066A',.4,.08*s,.03*s));c.restore();c.drawPath(p,Pt(LN,1,.016*s));c.restore();return x-.36*s,y-.40*s
ned=Pup(**dict(HOLT,hair='peak',hairc='5A3A2A',hatc='2F4A9A',topc='2F4A9A',tie='2A1D55',legc='2F3560',tache=None,eye='3E8A6A'));post_=Pup(age='man',hair='peak',hairc='5A3A2A',eye='3E8AE8',top='blazer',topc='D8323E',tie='2A1D55',legc='2E3A6A',shoe=('2A1D55','2A1D55'),ears=1)
TOWN=dict(FOX=(Pup(**FOX),1.66,'F6C445'),HOLT=(Pup(**HOLT),1.76,'E2463E'),LADY=(Pup(**LADY),1.62,'4AC0D8'),NED=(ned,1.78,'FBF7FF'),POST=(post_,1.74,'F6C445'),MUM=(Pup(**MUM),1.66,'4AC0D8'),GRAN=(gran,1.50,'E2463E'),BEE=(bee,1.66,'F6C445'),LEN=(len_,1.72,'3E86D8'),STAN=(stan,1.68,'E2463E'),WREN=(Pup(**WREN),1.34,'E2463E'),TESS=(Pup(**TESS),1.34,'4AC0D8'),AYA=(Pup(**AYA),1.34,'F0668E'),FINN=(Pup(**FINN),1.34,'E2463E'),JUN=(Pup(**JUN),1.34,'F6C445'),ROSA=(Pup(**ROSA),1.34,'4AC0D8'),ZED=(Pup(**ZED),1.34,'B8F04A'),KIT=(Pup(**KIT),1.34,'F6C445'),LULU=(Pup(**LULU),1.34,'F6C445'),SUKI=(Pup(**SUKI),1.34,'8A5AC8'))
def who(c,k,x,y,H_,t=0,**kw):P,h,sc=TOWN[k];P.draw(c,x,y,H_ if H_>20 else h*H_,**kw);scarf(c,P,sc,t) if not kw.get('back') else None;return P
SHH=lambda q,sd=1:dict(rh=(.03,.70 if q else .66),rk='point',ra=90,re=-1,rtop=1)
def flakes(c,t,n=46,al=.9):r=np.random.default_rng(12);[c.drawCircle((r.uniform(0,1920)+40*math.sin(t*1.4+i)),((r.random()+t*r.uniform(.05,.11))%1.05)*1130-30,r.uniform(3,8),Pt('FFFFFF',al)) for i in range(n)]

def ball(c,x,y,r,lw):
    c.drawCircle(x,y,r,Pt('F4F7FF'));p=skia.Path();p.addCircle(x,y,r);c.save();c.clipPath(p,doAntiAlias=True);c.drawCircle(x-.16*r,y-.18*r,r*1.06,Pt('8E9FDC',.75,r*.34,r*.13));[c.drawCircle(x+a*r,y+b*r,r*.045,Pt('C3CEF2')) for a,b in((.35,-.35),(-.10,.42),(.52,.12),(-.5,-.05))];c.drawArc(skia.Rect.MakeXYWH(x-r*.78,y-r*.78,1.56*r,1.56*r),196,46,False,Pt('FFFFFF',1,r*.075));c.restore();c.drawCircle(x,y,r,Pt(LN,1,lw))
def snowman(c,x,y,s,t=0,awake=0,look=(0,0),mouth=None,br=0.,lean=0.,brow=0.,arms=(0,0),shoes=0,lid=1.):   # s = pixels a metre.  there is somebody in it
    lw=max(2.,.016*s);c.save();c.translate(x,y);c.drawOval(skia.Rect.MakeXYWH(-.60*s,-.10*s,1.35*s,.20*s),Pt('1A1040',.40,0,.03*s))
    if shoes:[(c.drawOval(skia.Rect.MakeXYWH(q*.17*s-.14*s,-.075*s,.28*s,.13*s),Pt('6E4326')),c.drawOval(skia.Rect.MakeXYWH(q*.17*s-.14*s,-.075*s,.28*s,.13*s),Pt(LN,1,lw))) for q in(-1,1)]
    ball(c,0,-.38*s,.42*s,lw);c.rotate(lean);b=.022*br
    for q,a in zip((-1,1),arms):x0,y0=q*.28*s,-1.02*s;x1,y1=q*(.66*s),-1.02*s-(.16+a*.42)*s;L=[(x0,y0,x1,y1),(x1-q*.10*s,y1+(y0-y1)*.25,x1-q*.02*s,y1-.13*s),(x1-q*.05*s,y1+(y0-y1)*.12,x1+q*.12*s,y1+.05*s)];[c.drawLine(*l,Pt(LN,1,.050*s)) for l in L];[c.drawLine(*l,Pt('8A5A34',1,.026*s)) for l in L]
    ball(c,0,-1.00*s,(.32+b)*s,lw);hx=.0;hy=-(1.50+b*1.2)*s
    z=skia.Path();w=.050*s;z.moveTo(-.035*s,-1.25*s);z.lineTo(.035*s,-1.25*s);z.lineTo(.085*s,-.84*s+b*s);z.lineTo(0,-.76*s+b*s);z.lineTo(-.085*s,-.84*s+b*s);z.close();c.drawPath(z,Pt('E2263C'));c.save();c.clipPath(z,doAntiAlias=True);[c.drawLine(-.2*s,(-1.16+.13*j)*s,.2*s,(-1.24+.13*j)*s,Pt('FF8A96',.9,.022*s)) for j in range(4)];c.restore();c.drawPath(z,Pt(LN,1,lw))
    ball(c,0,hy,.255*s,lw);z=skia.Path();z.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-.075*s,-1.30*s,.15*s,.085*s),.03*s,.03*s));c.drawPath(z,Pt('E2263C'));c.drawPath(z,Pt(LN,1,lw));c.save();c.translate(hx,hy)
    for q in(-1,1):   # coal, or not coal.  he forgot to take his glasses off
        ex,ey=q*.100*s,-.045*s
        if awake:c.drawCircle(ex,ey,.072*s,Pt('FFFFFF'));px,py=ex+look[0]*.030*s,ey+look[1]*.026*s;c.drawCircle(px,py,.040*s,Pt('2E8A5A'));c.drawCircle(px,py,.026*s,Pt(LN));c.drawCircle(px-.012*s,py-.014*s,.012*s,Pt('FFFFFF'));(c.save(),c.clipPath((lambda p:(p.addCircle(ex,ey,.074*s),p)[1])(skia.Path())),c.drawRect(skia.Rect.MakeXYWH(ex-.1*s,ey-.1*s,.2*s,(.03+.15*(1-lid))*s),Pt('F4F7FF')),c.drawLine(ex-.1*s,ey+(-.07+.15*(1-lid))*s,ex+.1*s,ey+(-.07+.15*(1-lid))*s,Pt(LN,1,lw)),c.restore()) if lid<1 else 0
        else:c.drawCircle(ex,ey,.040*s,Pt(LN));c.drawCircle(ex-.012*s,ey-.014*s,.010*s,Pt('8A80D0'))
        c.drawCircle(ex,ey,.088*s,Pt(LN,1,.018*s));c.drawLine(ex-.05*s,ey-(.125+.03*brow)*s-q*.014*s,ex+.05*s,ey-(.125+.03*brow)*s+q*.014*s,Pt('5A3A26',1,.030*s)) if awake else 0
    c.drawLine(-.014*s,-.045*s,.014*s,-.045*s,Pt(LN,1,.018*s))
    if isinstance(mouth,tuple) and mouth[0]>.06:z=skia.Rect.MakeXYWH(-.055*mouth[1]*s,.118*s,.11*mouth[1]*s,(.02+.085*mouth[0])*s);c.drawOval(z,Pt('5A1030'));c.drawOval(z,Pt(LN,1,lw*.9))
    elif awake:c.drawLine(-.045*s,.150*s,.045*s,.150*s,Pt(LN,1,lw*1.1))
    else:[c.drawCircle(a*s,b_*s,.014*s,Pt(LN)) for a,b_ in((-.09,.128),(-.045,.150),(0,.156),(.045,.150),(.09,.128))]
    z=skia.Path();z.moveTo(0,.085*s);z.cubicTo(-.05*s,.050*s,-.11*s,.070*s,-.135*s,.115*s);z.cubicTo(-.08*s,.122*s,-.04*s,.122*s,0,.108*s);z.cubicTo(.04*s,.122*s,.08*s,.122*s,.135*s,.115*s);z.cubicTo(.11*s,.070*s,.05*s,.050*s,0,.085*s);z.close();c.drawPath(z,Pt('5A3A26'));c.drawPath(z,Pt(LN,1,lw*.8))
    z=skia.Path();z.moveTo(-.01*s,.00*s);z.lineTo(.21*s,.055*s);z.lineTo(-.01*s,.075*s);z.quadTo(-.05*s,.035*s,-.01*s,.00*s);z.close();q=Pt('F0802E');c.drawPath(z,q);[c.drawLine(a*s,.022*s,(a+.008)*s,.040*s,Pt('B8501A',1,.010*s)) for a in(.05,.10)];c.drawPath(z,Pt(LN,1,lw));c.restore();c.restore()
    a=math.radians(lean);return lambda u,v:(x+(u*math.cos(a)-v*math.sin(a))*s,y+(u*math.sin(a)+v*math.cos(a))*s)
def puffs(c,L,ln=7,a=1.):   # a cloud of snow made of balls, outlined as one thing
    [c.drawCircle(x,y,r+ln,Pt(LN,a)) for x,y,r in L];[c.drawCircle(x,y,r,Pt('AEBBEA',a)) for x,y,r in L];[(c.drawCircle(x-.10*r,y-.14*r,r*.86,Pt('F6F8FF',a)),c.drawCircle(x-.34*r,y-.40*r,r*.16,Pt('FFFFFF',a))) for x,y,r in L]
def sockb(c,x,y,r,col='F6C445',rot_=0.,lw=None):   # a pair of socks, rolled up
    lw=lw or max(2.,r*.11);c.save();c.translate(x,y);c.rotate(rot_);p=skia.Path();p.addOval(skia.Rect.MakeXYWH(-r,-.82*r,2*r,1.64*r));c.drawPath(p,Pt(col));c.save();c.clipPath(p,doAntiAlias=True);[c.drawLine(-1.2*r,(-.5+.5*j)*r,1.2*r,(-.7+.5*j)*r,Pt('FFFFFF',.9,.16*r)) for j in range(3)];c.drawPath(p,Pt('14066A',.35,.4*r,.16*r));c.restore();c.drawPath(p,Pt(LN,1,lw));c.drawArc(skia.Rect.MakeXYWH(-.75*r,-.62*r,1.1*r,1.24*r),-60,150,False,Pt(LN,1,lw*.8));c.restore()
