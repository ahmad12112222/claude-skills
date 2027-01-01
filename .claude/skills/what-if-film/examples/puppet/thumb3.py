"""Bright daylight options: one huge prop with a secret in it, and Dad saying nothing.   thumb3.py c d"""
import sys;src=open('thumb2.py').read().split("\ndef a():")[0];exec(src)
org=Pup(**dict(INKH,age='kid',topc='F2803A',cord='FFFFFF',legc='2A2A5E'))
def starb(c,x,y,r,a=0.):   # a throwing star, steel
    c.save();c.translate(x,y);c.rotate(a);p=skia.Path()
    for i in range(8):q=i*math.pi/4;u=r if i%2==0 else r*.34;(p.moveTo if i==0 else p.lineTo)(u*math.sin(q),-u*math.cos(q))
    p.close();c.drawPath(p,Pt('C9D2E6'));c.save();c.clipPath(p,doAntiAlias=True)
    for i in range(4):q=skia.Path();A_=i*math.pi/2;q.moveTo(0,0);q.lineTo(r*math.sin(A_),-r*math.cos(A_));q.lineTo(r*.34*math.sin(A_+math.pi/4),-r*.34*math.cos(A_+math.pi/4));q.close();c.drawPath(q,Pt('FFFFFF'))
    c.restore();c.drawPath(p,Pt(LN,1,r*.085));c.drawCircle(0,0,r*.13,Pt('3A3F66'));c.drawCircle(0,0,r*.13,Pt(LN,1,r*.06));c.restore()
def arrow(c,pts,w=46,col='FFE02E'):
    (x0,y0),(x1,y1),(x2,y2)=pts;p=skia.Path();p.moveTo(x0,y0);p.quadTo(x1,y1,x2,y2);a=math.atan2(y2-y1,x2-x1);h=skia.Path();L=w*1.9;h.moveTo(x2+L*math.cos(a),y2+L*math.sin(a));h.lineTo(x2+w*1.5*math.cos(a+math.pi/2),y2+w*1.5*math.sin(a+math.pi/2));h.lineTo(x2-w*1.5*math.cos(a+math.pi/2),y2-w*1.5*math.sin(a+math.pi/2));h.close()
    for k,z in((LN,26),(col,0)):c.drawPath(p,Pt(k,1,w+z));q=Pt(k);c.drawPath(h,q);z and c.drawPath(h,Pt(k,1,z))
def sun(im,a=1.):yy,xx=np.mgrid[0:H2,0:W2].astype(np.float32);l=np.exp(-(((xx-250)/900)**2+((yy-40)/700)**2))[...,None]*.30*a;im=im*(1-l)+bgr('FFF6C8')*l;g=im.mean(2,keepdims=True);return np.clip((g+(im-g)*1.22)*1.06,0,255)
def plate_(f,z,cx,cy,bl=0):m=cv2.imread('../bld/'+f).astype(np.float32);m=cv2.resize(m,(W2,H2),interpolation=cv2.INTER_AREA);m=cv2.warpAffine(m,np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]),(W2,H2),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);return cv2.GaussianBlur(m,(0,0),bl) if bl else m
def c_():   # the remote
    im=sun(plate_('r7/A.png',1.35,560,500,3.2))
    def rem_(c):
        c.save();c.translate(1000,570);c.rotate(20);rr(c,-235,-470,470,1020,110,'2E2A6C',20);c.drawLine(-178,-380,-178,120,Pt('9A90F0',.95,22));cols=('F0508A','F6C445','4AC8F0','7AD65A')
        c.drawCircle(0,-340,82,Pt('E2263C'));c.drawCircle(0,-340,82,Pt(LN,1,16));c.drawCircle(-26,-366,18,Pt('FFFFFF',.9))
        for j in range(4):
            for i in range(3):
                x=-140+140*i;y=-180+165*j;k=(i+j*3)
                if k in(3,5,10):
                    c.drawCircle(x,y,62,Pt('120C3A'));c.drawCircle(x,y,62,Pt(LN,1,14));starb(c,x+(-26 if i==0 else 30 if i==2 else 0),y-26,96,14+20*i);c.save();c.translate(x+(70 if i!=0 else -70),y+44);c.rotate(38 if i!=0 else -38);c.drawOval(skia.Rect.MakeXYWH(-56,-20,112,44),Pt(cols[k%4]));c.drawOval(skia.Rect.MakeXYWH(-56,-20,112,44),Pt(LN,1,12));c.restore()
                else:c.drawCircle(x,y,56,Pt(cols[k%4]));c.drawCircle(x,y,56,Pt(LN,1,13));c.drawCircle(x-17,y-19,12,Pt('FFFFFF',.9))
        c.restore();[star(c,x,y,s) for x,y,s in((1290,330,70),(720,560,54),(1120,905,60))]
    im=over(im,lay(rem_),'FFF2A0',30,.55,'FFFFFF',(-7,-7))
    def dadp(c):   # round the edge of the door, saying nothing
        dad.draw(c,1640,1500,1230,turn=-.35,lid=.55,ang=4,mouth='smirk',look=(-.9,.1),brow=.6,browr=1.2,rh=(-.045,.725),rk='point',ra=92,re=1,rtop=1,lean=-9,tilt=-7,shadow=0)
    im=over(im,lay(dadp),None,sh=(20,26));
    def kid_(c):
        w=gait(.12,-1,age='kid');w.update(turn=-.30,lid=.22,ang=0,brow=1.,mouth=(1.05,1.25,0.),lh=(-.30,.70),lk='open',la=120,le=-1,ltop=1,rh=(.365,.57),rk='fist',re=-1,rtop=1,shadow=0,tilt=-6,lean=-3);org.draw(c,442,1066,930,**w)
    im=over(im,lay(kid_),None,sh=(20,26));im=over(im,lay(lambda c:arrow(c,((1500,990),(1330,1040),(1215,930)),44)),sh=(10,14))
    return finish(im,'dad_ninja_3_remote',.18)
def d_():   # behind the fridge
    im=sun(plate_('ra/K.png',1.18,1010,560,2.4),.6);X0,Y0,X1,Y1=900,110,1420,1010
    def room(c):
        r=skia.Rect.MakeLTRB(X0,Y0,X1,Y1);c.drawRoundRect(r,26,26,Pt('5A0F22'));c.save();c.clipRect(r);q=Pt('FFFFFF');q.setShader(skia.GradientShader.MakeRadial(skia.Point(1160,430),620,[C('FF8A2E'),C('B0142E'),C('4A0A26')]));c.drawRect(r,q);[c.drawLine(X0,Y0+260+230*j,X1,Y0+260+230*j,Pt(LN,1,40)) or c.drawLine(X0,Y0+256+230*j,X1,Y0+256+230*j,Pt('8A4A26',1,24)) for j in range(3)]
        for a in(-38,38):   # two swords, crossed
            c.save();c.translate(1160,255);c.rotate(a);rr(c,-15,-150,30,250,8,'E6ECF8',10,0);c.drawLine(-4,-140,-4,80,Pt('FFFFFF',1,7));rr(c,-46,92,92,22,8,'F6C445',9,0);rr(c,-17,112,34,92,10,'E2263C',9,0);c.restore()
        [starb(c,x,y,62,a) for x,y,a in((985,515,10),(1160,500,30),(1335,515,0))];sock(c,1000,715,1.35,-6);sock(c,1120,715,1.35,6);c.save();c.translate(1290,700);remote(c,190);c.restore();c.restore();c.drawRoundRect(r,26,26,Pt(LN,1,22))
        p=skia.Path();p.moveTo(X1,Y0);p.lineTo(X1+300,Y0-50);p.lineTo(X1+300,Y1+50);p.lineTo(X1,Y1);p.close();c.drawPath(p,Pt('F4EFE2'));c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(p,Pt('8A80B8',.5,80,30));c.restore();c.drawPath(p,Pt(LN,1,20));rr(c,X1+30,470,34,190,16,'B8BED6',11);[rr(c,X1+x,y,54,54,8,k,8) for x,y,k in((120,240,'F0508A'),(200,330,'4AC8F0'),(130,420,'F6C445'),(210,760,'7AD65A'))]
    im=over(im,lay(room),'FF8A2E',70,.85)
    im=over(im,lay(lambda c:nin.draw(c,1185,1420,1060,turn=-.3,lid=.9,look=(-.8,0),rh=(-.02,.73),rk='point',ra=92,re=1,rtop=1,lh=(-.20,.50),tilt=-5,sway=.5,shadow=0)),'FFD060',26,.6,'FFE08A',(-9,-7))
    def kid_(c):red.draw(c,455,1600,1290,turn=.42,lid=.5,ang=8,mouth='flat',look=(.95,-.1),brow=.2,browr=1.5,lh=(-.10,.47),rh=(.14,.47),lk='fist',rk='fist',ltop=1,rtop=1,shadow=0,tilt=5);q=[*red.P((.02,.45))];bowl(c,q[0],q[1],150);red.hand((-.10,.455),(.5,1),'fist',1);red.hand((.14,.455),(-.5,1),'fist',-1)
    im=over(im,lay(kid_),None,sh=(20,26),rim='FFB04A',rd=(9,-6));im=over(im,lay(lambda c:arrow(c,((690,150),(800,90),(905,190)),42)),sh=(10,14)) if 0 else im
    return finish(words(im,['DAD?!'],800,1010,235,-6,('FFFFFF','FFE04A')),'dad_ninja_4_behind_the_fridge',.25)
O=[dict(c=c_,d=d_)[k]() for k in AV];s=[cv2.resize(o.astype(np.uint8),(960,540),interpolation=cv2.INTER_AREA) for o in O];cv2.imwrite('z.jpg',np.hstack(s),[1,93])
