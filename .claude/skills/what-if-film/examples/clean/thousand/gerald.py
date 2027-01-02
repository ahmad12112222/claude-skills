"""Gerald.  A tortoise, four hundred and twelve, half-moon glasses, a low opinion of most things."""
from thou import *
GS,GD_,GL='8FAE62','6E8C46','B9CE8A';SH_,SH2='7A4E2E','A8703C'
def gerald(c,x,y,k,t=0,neck=1.,nod=0.,turn=.3,lid=.6,look=(0,0),mouth='flat',brow=0.,ang=0.,glasses=1,arm=None,tilt=0.,blink_=0):   # (x,y) where his tummy meets the table; k ~ pixels for his whole shell width
    c.save();c.translate(x,y);c.scale(k/400,k/400);lw=max(2.6,.191*(k*1.35)**.51*400/k);L=lambda z,w=lw,col=LN_,a=1.:c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(col,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
    def sh(z,col,inner=None,w=lw):
        c.save();c.clipPath(z,doAntiAlias=True);c.drawPaint(skia.Paint(Color=C(col)));c.save();c.translate(-22,-12);L(z,40,mix(col,'1A0A6A',.36),.5);c.restore();inner() if inner else 0;c.restore();L(z,w)
    def cp(p):
        z=skia.Path();z.moveTo(*p[0]);[z.cubicTo(*q) for q in p[1:]];return z
    # back foot, tail, far front foot
    z=cp([(-214,-30),(-250,-34,-270,-12,-262,0),(-240,4,-214,2,-200,-4)]);z.close();sh(z,GD_);z=P_([(118,0),(190,0),(196,-34),(168,-66),(120,-60)]);sh(z,GD_)
    # neck and head, behind the rim of the shell
    sw=3*math.sin(t*1.7);hx,hy=210+34*neck+sw*.4,-150-128*neck+sw+nod*10;nk=skia.Path();nk.moveTo(128,-78);nk.cubicTo(200,-90,198+10*neck,-150,hx-22,hy+56);L(nk,104+2*lw);L(nk,104,GS);c.save();cl=skia.Path();c.restore()
    hl=skia.Path();hl.moveTo(118,-104);hl.cubicTo(172,-112,172+8*neck,-160,hx-52,hy+40);L(hl,13,GL,.85)
    for j in(0,1,2):u=.30+.17*j;bx,by=128+(hx-150)*u*.9,-78+(hy+134)*u*.95;z=skia.Path();z.moveTo(bx+4,by+16);z.quadTo(bx+34,by+24,bx+54,by+6);L(z,4.5,mix(GS,'14062A',.5),.8)
    # shell
    dome=cp([(-226,-40),(-230,-190,-120,-272,-10,-272),(110,-272,176,-170,178,-44)]);dome.close()
    def plates():
        for p in([(-60,-236),(28,-240),(70,-170),(20,-106),(-70,-106),(-112,-168)],[(70,-170),(28,-240),(90,-250),(190,-170),(180,-100),(116,-104)],[(20,-106),(70,-170),(116,-104),(128,-40),(10,-40)],[(-112,-168),(-60,-236),(-130,-250),(-240,-160),(-210,-96),(-158,-106)],[(-158,-106),(-112,-168),(-70,-106),(-62,-40),(-178,-40)]):
            z=P_(p);m=V(*np.mean(p,0));q=P_([tuple(m+(V(*a)-m)*.66) for a in p]);c.drawPath(q,skia.Paint(AntiAlias=True,Color=C(SH2,.95),PathEffect=skia.CornerPathEffect.Make(16)));L(z,6.5)
        z=skia.Path();z.moveTo(-150,-196);z.cubicTo(-120,-236,-70,-254,-30,-256);L(z,15,'F2CFA0',.75)
    sh(dome,SH_,plates);rim=cp([(-240,-50),(-246,-20,-226,-14,-200,-14)]);rim.lineTo(160,-14);rim.cubicTo(196,-14,200,-30,192,-54);rim.cubicTo(120,-34,-160,-34,-240,-50);rim.close();sh(rim,mix(SH2,'FFD9A0',.25))
    # near feet with toenails
    for a in(-150,96):z=cp([(a-44,-26),(a-54,-4,a-50,4,a-34,4)]);z.lineTo(a+40,4);z.cubicTo(a+56,4,a+50,-22,a+38,-30);z.close();sh(z,GS);[fl(c,P_([(a+8+q*17,4),(a+22+q*17,4),(a+15+q*17,-9)]),'F4E8C8',4) for q in(-1,0,1)]
    # head
    c.save();c.translate(hx,hy);c.rotate(tilt);z=skia.Path();z.addOval(skia.Rect(-92,-76,92,78));bk=cp([(40,24),(78,10,116,14,112,40),(106,70,50,78,10,70)]);z=skia.Op(z,bk,skia.PathOp.kUnion_PathOp);sh(z,GS,lambda:(c.drawPath((lambda p:(p.addOval(skia.Rect(-66,-66,8,-34)),p)[1])(skia.Path()),skia.Paint(AntiAlias=True,Color=C(GL,.9),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7)))))
    for q,w in((0,1.),(1,.86)):
        ex,ey=-4+62*q+look[0]*6,-10;r=26*w
        if glasses:z=skia.Path();z.addCircle(-4+62*q,-2,37*w);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.42)));
        e=skia.Path();e.addOval(skia.Rect(ex-r*.78,ey-r,ex+r*.78,ey+r));c.save();l=0. if blink_ else lid;top=ey-r+2*r*(1-l);c.clipRect(skia.Rect(-200,top,200,200));c.drawPath(e,skia.Paint(AntiAlias=True,Color=C(LN_)));c.drawCircle(ex+r*.2+look[0]*3,max(ey-r*.3,top+7)+look[1]*-4,6.5*w,skia.Paint(AntiAlias=True,Color=C('FFFFFF')));c.restore()
        if l<1:z=skia.Path();z.moveTo(ex-r*1.0,top+ang*(.3 if q else -.3));z.lineTo(ex+r*1.0,top+ang*(-.3 if q else .3));L(z,8)
        if glasses:z=skia.Path();z.addCircle(-4+62*q,-2,37*w);L(z,7,'C98A2E')
        b=skia.Path();by=-52-9*brow;b.moveTo(ex-24*w,by+(6 if q else 0)+ang*(.5 if q else -.5));b.lineTo(ex+22*w,by+(0 if q else 6)+ang*(-.5 if q else .5));L(b,13,'F4F0E4')
    if glasses:z=skia.Path();z.moveTo(-41,-4);z.lineTo(-84,-14);L(z,7,'C98A2E')
    if isinstance(mouth,tuple) and mouth[0]>.12:o=mouth[0];z=cp([(44,44),(66,38,92,38,104,42),(100,48+34*o,58,54+34*o,44,44)]);z.close();c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_)));z2=skia.Path();z2.addOval(skia.Rect(58,50+12*o,92,62+26*o));c.save();c.clipPath(z,doAntiAlias=True);c.drawPath(z2,skia.Paint(AntiAlias=True,Color=C('E8708E')));c.restore();L(z,6)
    else:z=skia.Path();z.moveTo(40,52);z.quadTo(70,46 if mouth!='smile' else 62,108,48 if mouth!='smile' else 38);L(z,7.5)
    c.drawCircle(98,22,3.6,skia.Paint(AntiAlias=True,Color=C(LN_)));c.restore()
    if arm:   # a slow arm, reaching.   arm=(dx,dy) of the hand in his own units
        a=V(104,-62);b=V(*arm);z=skia.Path();z.moveTo(*[float(q) for q in a]);z.quadTo(float((a[0]+b[0])/2+10),float(max(a[1],b[1])+18),float(b[0]),float(b[1]));L(z,54+2*lw);L(z,54,GS);d=(b-a)/np.linalg.norm(b-a);n=V(-d[1],d[0]);[fl(c,P_([tuple(b+d*22+n*(q*16-7)),tuple(b+d*22+n*(q*16+7)),tuple(b+d*42+n*q*17)]),'F4E8C8',4) for q in(-1,0,1)]
    c.restore()
def paper(c,x,y,k,r,t=0):   # THE DAILY SHELL
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);b=7*math.sin(t*2)
    for q in(-1,1):z=P_([(0,-150),(q*210,-162+b*q*.3),(q*214,138+b*q*.3),(0,150)]);fl(c,z,'F2E9D2' if q<0 else 'E4D8BC',7)
    F=lambda s:skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),s);I=skia.Paint(AntiAlias=True,Color=C('2A1A5E'));c.drawString('THE DAILY',-196,-112,F(30),I);c.drawString('SHELL',18,-108,F(44),I);c.drawRect(skia.Rect(-194,-92,-24,12),skia.Paint(Color=C('9A8ABF')));pear(c,-108,-40,.62,0,0,5);[c.drawRect(skia.Rect(a,30+20*j,a+w_,38+20*j),skia.Paint(Color=C('8A7AAF',.9))) for a,w_ in((-194,78),(-104,78)) for j in range(5)];[c.drawRect(skia.Rect(a,-84+20*j,a+w_,-76+20*j),skia.Paint(Color=C('8A7AAF',.9))) for a,w_ in((20,80),(114,80)) for j in range(10)];c.restore()
if __name__=='__main__':
    S=skia.Surface(W,H);c=S.getCanvas();m=plate(BL+('ho/G.png' if os.path.exists(BL+'ho/G.png') else 'hz/G.png'),0,1.15);c.clear(skia.Color(120,70,80));gerald(c,520,620,560,1);gerald(c,1350,620,560,1,neck=.5,mouth=(.9,1,0),brow=1,lid=1.,tilt=-8);gerald(c,520,1050,480,2,arm=(300,-150),ang=10,lid=.45);paper(c,1400,880,1.0,-4);cv2.imwrite('z.png',S.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
