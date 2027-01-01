"""Shared by the snowy clips: cameras, scarves, clock hands, the bell, the sledge, the townspeople."""
PLT=dict(W='rt/W',G='rt/G',T='rt/T',B='rt/B',Q='rt/Q',F='rt/F',M='rt/M',C='rt/C');ALT={k:'tp/'+k for k in PLT};GAM={k:1.10 for k in PLT}
CAMS_=dict(W=((0,-14.5,2.5),(0,8,3.9),25),G=((0,-6.4,1.20),(0,6,2.55),26),T=((-.9,-.6,1.2),(.3,9.3,5.5),27),B=((-6.3,-2.9,1.35),(-6.3,4,1.32),29),Q=((7.9,-2.6,1.45),(7.9,4.2,1.72),29),F=((-13.2,-3.2,1.3),(-13.2,3.4,1.35),29),M=((4,-6,2.2),(15,60,20),33),C=((0,1.9,5.2),(0,9.6,6.15),38))
exec(open('stage.py').read())
_t=open('fifth.py').read();exec(_t[_t.index("def card(c"):_t.index("def evid(")]);_t=open('first.py').read()
from lamp import shade as _shade,head_px as _hpx,LAMP as _LAMP
ink=Pup(**dict(INKH,age='kid',topc='C8323E',cord='F6C445',legc='2A2A5E'));oma=Pup(**OMARI)
def scarf(c,P,col='F6C445',t=0,d2=None):   # wound once round the neck, with a tail
    if P.sd:return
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
