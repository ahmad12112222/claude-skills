"""The paintings on the museum wall.  Flat, with the same navy line."""
import sys;sys.argv=['x'];from rig import *;from rig import Rig as Toi;import cv2
D='../th/'
def cv(w,h,bg):S=skia.Surface(w,h);c=S.getCanvas();c.clear(C(bg));return S,c
def P_(pts,cl=1):z=skia.Path();z.moveTo(*pts[0]);[z.lineTo(*q) for q in pts[1:]];z.close() if cl else 0;return z
def fl(c,z,col,w=7,a=1.):c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(col,a)));(c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join)) if w else 0)
def blur(c,z,col,a,s):c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(col,a),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,s)))
def save(S,n,age=.10):
    m=S.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].astype(np.float32);h,w=m.shape[:2];r=np.random.default_rng(3);n_=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.2)*9+cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),40)*260;y,x=np.mgrid[0:h,0:w];v=1-.34*np.clip(np.hypot((x/w-.5)*1.5,(y/h-.5)*1.5)-.35,0,1);m=(m*(1-age)+np.float32([90,150,190])*age+n_[...,None]*.6)*v[...,None];cv2.imwrite(D+n,m.clip(0,255).astype(np.uint8))
def pear(c,x,y,s,bite=0,rot=0,lw=7):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);z=skia.Path();z.moveTo(0,-62);z.cubicTo(26,-62,26,-30,34,-6);z.cubicTo(44,18,50,62,0,62);z.cubicTo(-50,62,-44,18,-34,-6);z.cubicTo(-26,-30,-26,-62,0,-62);z.close();fl(c,z,'A9C23A',0);c.save();c.clipPath(z,doAntiAlias=True);e=skia.Path();e.addOval(skia.Rect(-4,-40,70,90));blur(c,e,'6E8E1E',.55,14);e=skia.Path();e.addOval(skia.Rect(-30,-4,-14,34));blur(c,e,'F4F7B8',.9,4)
    if bite:
        for a,b,r in((40,-22,20),(46,4,19),(30,-6,16)):e=skia.Path();e.addCircle(a,b,r);fl(c,e,'F7F1CF',0)
        c.restore();c.save()
    c.restore();c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=lw/s*1.,StrokeJoin=skia.Paint.kRound_Join))
    z=skia.Path();z.moveTo(0,-62);z.quadTo(2,-80,14,-90);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('5A3A1E'),Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeCap=skia.Paint.kRound_Cap));z=skia.Path();z.moveTo(6,-76);z.quadTo(34,-104,56,-82);z.quadTo(32,-66,6,-76);z.close();fl(c,z,'5E9A32',lw/s*.8);c.restore()
def ruff(c,x,y,r,n=17,sq=.42):   # a big pleated collar
    for k in range(n):a=2*math.pi*k/n;e=skia.Path();X,Y=x+r*.80*math.cos(a),y+r*.80*sq*math.sin(a);e.addOval(skia.Rect(X-r*.27,Y-r*.27*.9,X+r*.27,Y+r*.27*.9));fl(c,e,'F7F2E6' if k%2 else 'E6DECF',6)
if __name__=='__main__':
    S,c=cv(900,1120,'4A3428');g=skia.Path();g.addOval(skia.Rect(160,80,760,820));blur(c,g,'8A6A44',.9,120)
    o=dict(INKU);o.update(top='jumper',topc='2E3A34',cuffc='F7F2E6');P=Toi(**o)
    P.draw(c,450,1560,1400,shadow=0,turn=-.12,tilt=0,mouth='smile',lid=.72,look=(0,0),lh=(-.05,.44),rh=(.045,.525),rk='grip',lk='relax')
    q=P.P(P.hd);x,y=q.x(),q.y();R=P.a['R']*P.k;ruff(c,x,y+R*1.0,R*.92,19,.34);   # collar, then the head again on top of it
    P.head(dict(mouth='smile',lid=.72,look=(0,0)));q=P.P(V(.045,.525));hx,hy=q.x(),q.y();pear(c,hx-16,hy-92,1.45,0,8);P.hand(V(.045,.525),(-.35,.94),'grip',1,1.05);save(S,'boy.png',.08)
    S,c=cv(1300,820,'F0B868');g=P_([(0,0),(1300,0),(1300,420),(0,420)]);blur(c,g,'5A8AA8',.9,110);z=skia.Path();z.addCircle(940,300,74);fl(c,z,'FFE9A8',0)
    for q,col in((470,'6A7A9A'),(540,'4E6A7A'),(640,'3E5A4E')):r=np.random.default_rng(q);X=np.linspace(-20,1320,15);z=P_([(-20,840)]+[(a,q-150*abs(math.sin(a*.004+q))*r.uniform(.5,1.1)) for a in X]+[(1320,840)]);fl(c,z,col,6)
    z=P_([(560,840),(640,640),(700,560),(720,560),(760,640),(860,840)]);fl(c,z,'E8B060',6)
    for a in(120,210,1080,1180,1240):z=skia.Path();z.addOval(skia.Rect(a-26,470+a%70,a+26,700));fl(c,z,'2A4A36',6)
    save(S,'hills.png')
    S,c=cv(1100,800,'2E5A78');z=P_([(0,520)]+[(x,520+18*math.sin(x*.03)) for x in range(0,1101,20)]+[(1100,800),(0,800)]);fl(c,z,'1E3E5E',7);z=P_([(250,520),(860,500),(770,650),(360,660)]);fl(c,z,'8A5230',8);z=P_([(545,520),(560,120),(575,520)]);fl(c,z,'5A3420',6);z=P_([(580,140),(800,440),(580,470)]);fl(c,z,'F2E4C4',8);z=P_([(540,170),(360,430),(540,470)]);fl(c,z,'D8C49A',8);z=P_([(560,120),(660,90),(560,60)]);fl(c,z,'C8443A',6)
    for k in range(3):z=P_([(0,600+k*70)]+[(x,600+k*70+16*math.sin(x*.025+k*2)) for x in range(0,1101,20)],0);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('7AA8BE',.8),Style=skia.Paint.kStroke_Style,StrokeWidth=7))
    save(S,'ship.png')
    S,c=cv(1000,1240,'5A2A30');g=skia.Path();g.addOval(skia.Rect(140,100,860,900));blur(c,g,'A85A3E',.8,130)   # the brave sir godfrey, and a barrel nobody ever mentions
    o=dict(age='man',hair='neat',hairc='E0B040',eye='3E6AA8',top='jumper',topc='8E97A8',legc='6A7080',shoe=('5A6070','5A6070'),tache='C8922E');P=Toi(**o);P.draw(c,470,1200,1060,shadow=0,turn=.2,tilt=-4,mouth='grin',lid=.7,ang=8,lh=(-.17,.47),lk='fist',rh=(.20,.66),rk='grip',re=1);q=P.P(P.tr((.20,.66)));hx,hy=q.x(),q.y();z=P_([(hx-9,hy-20),(hx+13,hy-20),(hx+90,hy-470),(hx+62,hy-500),(hx+36,hy-470)]);fl(c,z,'E6EAF2',7);z=P_([(hx-50,hy-34),(hx+62,hy-16),(hx+58,hy+6),(hx-54,hy-12)]);fl(c,z,'E8B03A',7);P.hand(P.tr((.20,.66)),(.1,1),'grip',1,1.)
    z=P_([(740,930),(930,930),(960,1060),(925,1200),(745,1200),(710,1060)]);fl(c,z,'9A5E2E',9);[fl(c,P_([(712+a,y),(958-a,y),(958-a,y+26),(712+a,y+26)]),'4A4458',6) for y,a in((970,12),(1140,12))];save(S,'godfrey.png')
    S,c=cv(900,700,'3E4A3A');z=P_([(0,470),(900,450),(900,700),(0,700)]);fl(c,z,'7A4A2E',7);z=skia.Path();z.addOval(skia.Rect(240,430,680,560));fl(c,z,'C8B89A',8)
    for x,y,col in((340,410,'D8443A'),(440,380,'E8A83A'),(545,410,'8AB03A')):z=skia.Path();z.addCircle(x,y,78);fl(c,z,col,8)
    z=P_([(700,480),(700,240),(725,190),(725,130),(765,130),(765,190),(790,240),(790,480)]);fl(c,z,'2E5A4A',8);save(S,'fruit.png')
    S,c=cv(820,1060,'2E3A5A');o=dict(age='woman',hair='bun',hairc='8A4A2A',eye='5A8A4A',top='cardi',topc='7A3A6A',legc='3A3450',shoe=('3A3450','3A3450'),lash=1);P=Toi(**o);P.draw(c,410,1500,1330,shadow=0,turn=.25,mouth='flat',lid=.5,lh=(-.05,.5),rh=(.05,.52));save(S,'lady.png')
    I=[cv2.resize(cv2.imread(D+k+'.png'),(480,int(480*cv2.imread(D+k+'.png').shape[0]/cv2.imread(D+k+'.png').shape[1]))) for k in('boy','godfrey','lady','hills','ship','fruit')];H_=max(i.shape[0] for i in I);cv2.imwrite('z.png',np.hstack([np.vstack([i,np.zeros((H_-i.shape[0],480,3),np.uint8)]) for i in I]))
