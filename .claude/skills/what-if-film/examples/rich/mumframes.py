"""Story frames and cast for the Mum film.   mumframes.py f1 f2 .."""
import sys;A_=sys.argv[1:];sys.argv=['x','none'];from mumtest import *;from rich import _io
_LF=skia.Typeface.MakeFromFile('../fonts/LilitaOne-Regular.ttf');FNT=lambda z:skia.Font(_LF,z)
class Cast(Rich):
    def hair(s,p):
        if s.o.get('hair')!='quiff':return super().hair(p)
        h=s.h;c=s.o['hairc'];dk=mix(c,'14066A',.45);t=s.t*.2;z=s.path([h(-1.03,-.10),h(-1.09,.38),h(-.95,.78),h(-.74,1.00),h(-.74,1.26),h(-.36,1.28),h(-.26,1.56),h(.16,1.42),h(.44,1.70),h(.80,1.40),h(1.06,1.16),h(.98,.86),h(1.10,.42),h(1.03,-.10),h(.93,.22),h(.86+t,.54),h(.62+t,.66),h(.40+t,.88),h(.02+t,.66),h(-.30+t,.86),h(-.62+t,.58),h(-.80+t,.62),h(-.92,.20)],1,.45);s.shape(z,c,edge=.022,w=1.1,inner=lambda:([s.ln([h(-.74+.46*j,.76+.06*j),h(-.56+.46*j,1.02+.08*j),h(-.34+.46*j,1.16+.10*j)],.7,dk) for j in(0,1,2,3) if j<3],s.ln([h(-.50,1.02),h(-.34,1.14)],2.4,mix(c,'FFFFFF',.65),.95)))
GC='E8A42E'
JO=dict(age='woman',build=1,hair='curls',hairc='D8622E',eye='3E9A4A',top='tee',topc='F6F0E4',stripe='5AA0C8',dung=1,legc='3E8A84',shoe=('F6C445','F6C445'),lash=1)
POSY=dict(age='kid',hair='puffs',hairc='D8622E',eye='3E8AD8',top='hoodie',topc='F2B92E',cord='FFFFFF',legc='5A4A8A',shoe=('3E8AD8','3E8AD8'),glasses=1,gc='D8323E')
REX=dict(age='man',hair='quiff',hairc=GC,eye='3E7AD8',top='blazer',topc='E8E4F0',under='F2B93A',tie='D8323E',legc='C99A2E',shoe=('F2B93A','F2B93A'),ears=1,tache=GC,bc='A8741E')
TARQ=dict(age='kid',hair='quiff',hairc=GC,eye='3E7AD8',top='cardi',topc='D8323E',under='F2B93A',legc='F6F0E4',shoe=('F2B93A','F2B93A'),ears=1,bc='A8741E')
TIFF=dict(age='woman',hair='pony',hairc='F6D27A',eye='9A5AD8',band='F0407A',top='hoodie',topc='F0407A',cord=GC,legc='F6F0E4',shoe=(GC,GC),lash=1,bc='A8741E')
PELL=dict(age='man',hair='sides',hairc='8A7A6A',eye='7A6A4A',top='cardi',topc='6A8A6A',under='F6F0E4',legc='5A5048',shoe=('5A4A3A','5A4A3A'),ears=1,glasses=1,gc='4A3A5A',bags=1,bc='6A5A4A')
MUMS=dict(MUM,shoe=('F0A0C0','F0A0C0'))
def bar(c,x,y,w,h,fr=1.,name='',cap=(1,1)):   # her health bar: gold frame, red light, a little gloss
    g=lambda a,b:skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y),skia.Point(0,y+h)],[C(a),C(b)]));R_=skia.Rect(x-h*.22,y-h*.22,x+w+h*.22,y+h*1.22)
    c.drawRoundRect(R_.makeOutset(h*.5,h*.5),h*.6,h*.6,skia.Paint(Color=C('FF2A3A',.45),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,h*.6)));c.drawRoundRect(R_,h*.34,h*.34,g('FFE08A','B8741E'));c.drawRoundRect(R_,h*.34,h*.34,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=max(2.5,h*.09),Color=C(LN)))
    c.drawRect(skia.Rect(x,y,x+w,y+h),skia.Paint(Color=C('3A0820')));c.drawRect(skia.Rect(x,y,x+w*fr,y+h),g('FF5A4A','B80E2E'));c.drawRect(skia.Rect(x,y+h*.14,x+w*fr,y+h*.34),skia.Paint(Color=C('FFFFFF',.35)));c.drawRect(skia.Rect(x,y,x+w,y+h),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=max(2,h*.07),Color=C(LN)))
    for q,cx in zip(cap,(x-h*.1,x+w+h*.1)):
        if q:
            for r_,a,b in((.95,'FFE08A','B8741E'),(.52,'FF7A6A','A80E2E')):z=skia.Path();z.addPoly([skia.Point(cx+h*r_*math.cos(i*math.pi/2),y+h/2+h*r_*math.sin(i*math.pi/2)) for i in range(4)],True);c.drawPath(z,g(a,b));c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=max(2,h*.08),Color=C(LN)))
    if name:
        f=FNT(h*1.5);tw=f.measureText(name);tx=x+w/2-tw/2;ty=y-h*.62;[c.drawString(name,tx,ty+d,f,p) for d,p in((h*.10,skia.Paint(AntiAlias=True,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=h*.40,StrokeJoin=skia.Paint.kRound_Join,Color=C(LN))),(0,skia.Paint(AntiAlias=True,Color=C('FFF2C8'))))]
def pp(c,z,col,lw=3.5,sh=1):
    b=z.getBounds();c.drawPath(z,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(b.left(),b.top()),skia.Point(b.right(),b.bottom())],[C(mix(col,'FFFFFF',.25)),C(col),C(mix(col,'14066A',.35))],[0,.5,1])));c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=lw,Color=C(LN),StrokeJoin=skia.Paint.kRound_Join))
def rr(a,b,c_,d,r):z=skia.Path();z.addRoundRect(skia.Rect(a,b,c_,d),r,r);return z
def radio(c,x,y,k,rot_=0):
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(k,k);z=skia.Path();z.addArc(skia.Rect(-38,-62,38,-2),180,180);c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=11,Color=C(LN)));c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5,Color=C('D8C9A4')));c.drawLine(44,-30,70,-96,skia.Paint(AntiAlias=True,StrokeWidth=4,Color=C(LN)));pp(c,rr(-62,-34,62,40,12),'3E9A94',4);pp(c,rr(8,-22,50,-4,4),'FFE9B8',3);c.drawLine(24,-22,24,-4,skia.Paint(StrokeWidth=3,Color=C('D8323E')));z=skia.Path();z.addCircle(-26,4,25);pp(c,z,'2A2444',4);[c.drawCircle(-26+9*i,4+9*j,2.2,skia.Paint(AntiAlias=True,Color=C('8A84B0'))) for i in(-1,0,1) for j in(-1,0,1)]
    for q in(18,40):z=skia.Path();z.addCircle(q,16,8);pp(c,z,'F2B93A',3)
    c.restore()
def note(c,x,y,k,col='F2B93A'):c.save();c.translate(x,y);c.scale(k,k);c.rotate(10);z=skia.Path();z.addOval(skia.Rect(-14,-9,10,9));z.addRect(skia.Rect(5,-52,10,0));z.addPoly([skia.Point(10,-52),skia.Point(30,-38),skia.Point(28,-24),skia.Point(10,-36)],True);z=skia.Simplify(z);pp(c,z,col,3);c.restore()
def spoon(c,x,y,k,rot_,egg=1):
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(k,k);pp(c,rr(-6,-4,74,4,4),'C8CCD8',3);z=skia.Path();z.addOval(skia.Rect(66,-12,104,10));pp(c,z,'D8DCE8',3)
    if egg:z=skia.Path();z.addOval(skia.Rect(70,-44,102,0));pp(c,z,'FBF2DC',3)
    c.restore()
def sword(c,x,y,k,rot_):c.save();c.translate(x,y);c.rotate(rot_);c.scale(k,k);z=skia.Path();z.addPoly([skia.Point(*q) for q in((-9,0),(9,0),(9,-190),(0,-214),(-9,-190))],True);pp(c,z,'FFE9A8',4);c.drawLine(0,-8,0,-186,skia.Paint(AntiAlias=True,StrokeWidth=3,Color=C('C98A2E')));pp(c,rr(-36,-4,36,9,5),'F2B93A',4);pp(c,rr(-7,9,7,46,4),'8A2A3A',4);z=skia.Path();z.addCircle(0,52,9);pp(c,z,'D8323E',3);c.restore()
def handpt(P,q):   # where a hand ended up on the page
    o=P.P(V(*q));return o.x(),o.y()
def put(me,bg,tint=None,k=1.,**o):
    co,a=sunlit(lay(me.S),**o);co=co*(np.float32(tint) if tint else 1)*k;return bg*(1-a[...,None])+co
def pl(n,blur=0,gain=1.,z=1.,cx=960,cy=540):
    m=cv2.imread(f'../bld/sd/{n}.png');m=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32);x=m/255;g=x.mean(2,keepdims=True);x=np.clip(g+(x-g)*1.08,0,1);m=np.clip(x*gain,0,1)*255;m=cv2.GaussianBlur(m,(0,0),blur) if blur else m;return cam(m,z,cx,cy)[0]
def f1():   # sports day
    bg=pl('field',0,1.08,1.04,960,560);g=lambda m,dx=150,dy=18:castshadow(m,dx,dy,.30,16)
    L=Layer();p=Cast(**POSY);p.draw(L.c,1640,905,470,turn=-.35,look=(-.5,1.),pitch=.06,brow=1.,mouth='dot',lh=(-.20,.44),rh=(.20,.44));bg=put(L,bg,s=.6)
    L=Layer();t=Cast(**PELL);t.draw(L.c,1775,930,600,turn=-.4,mouth='flat',lid=.55,look=(-.6,.2),shadow=1,lh=(-.06,.56),lk='grip',lback=0);x,y=handpt(t,(-.06,.56));pp(L.c,rr(x-34,y-52,x+30,y+30,5),'B8884A',4);pp(L.c,rr(x-28,y-42,x+24,y+22,2),'FBF7EE',3);bg=put(L,bg,s=.6)
    L=Layer();t=Cast(**TIFF);t.draw(L.c,1250,1040,880,turn=-.55,lean=-9,tilt=-6,mouth='grin',lid=.62,look=(-.8,0),ang=7,brow=.1,lh=(-.235,.60),lk='fist',le=1,la=185,rh=(.26,.56),rk='grip',sway=.1);x,y=handpt(t,(.26,.56));bg=shadowed(bg,g(lay(L.S)));bg=put(L,bg,s=.95);L=Layer();spoon(L.c,x-6,y-4,1.05,-12);bg=put(L,bg,s=.5)
    L=Layer();m=Cast(**MUM);m.draw(L.c,880,1050,880,turn=.10,lean=-5,tilt=5,mouth='smile',lid='happy' if 0 else .56,pupil=.5,look=(.3,.0),ang=11,brow=-.05,rh=(.10,.50),rk='grip',lh=(-.20,.46),lk='fist',sway=-.08);x,y=handpt(m,(.10,.50));bg=shadowed(bg,g(lay(L.S)));bg=put(L,bg,s=.95);L=Layer();spoon(L.c,x-6,y-4,1.05,-6);bg=put(L,bg,s=.5)
    L=Layer();k=Cast(**INKU);k.draw(L.c,330,1020,660,turn=.55,lean=17,tilt=8,mouth=(1.,.85,-.9),eye=1.08,pupil=.5,ang=-14,brow=1.3,look=(.7,.1),lft=(-.20,.10),rft=(.22,.02),rh=(.36,.74),rk='fist',lh=(-.30,.60),lk='open',le=1,sweat=((-.62,.52),(-.84,.14)),sway=-.35);x,y=handpt(k,(.36,.74));bg=shadowed(bg,g(lay(L.S)));bg=put(L,bg,s=.8);L=Layer();radio(L.c,x+6,y+30,1.15,10);[note(L.c,x+52+18*(i%2),y-104-62*i,1.05-.12*i) for i in range(3)];bg=put(L,bg,s=.5)
    bg=air(bg,1.,3,.10,24);L=Layer();bar(L.c,250,86,1900,44,1.,'',(1,0));m=lay(L.S);a=m[...,3:]/255;bg=bg*(1-a)+m[...,:3];return bg
def f2():   # thursday
    bg=cam(bgplate('M',1),1.08,980,530)[0];L=Layer();r=np.random.default_rng(2)
    for i in range(16):L.c.drawCircle(1180+r.normal()*200,300-26*i*.9+r.normal()*40,60+8*i,skia.Paint(Color=C('E8E0E8',.10),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26)))
    m=lay(L.S);a=m[...,3:]/255;bg=bg*(1-a)+m[...,:3]
    L=Layer();m=Cast(**MUM);cu(L.c,m,640,500,1560,turn=.34,tilt=-9,lean=-4,mouth=(1.,1.25,.7),lid='happy',brow=.6,lh=(-.02,.60),lk='relax',rh=(.16,.42),sway=-.15);q=m.h(.34+.06,-.20);o=m.P(q)
    for i in range(9):L.c.drawCircle(o.x()+r.normal()*17,o.y()+r.normal()*13,r.uniform(5,13),skia.Paint(AntiAlias=True,Color=C('FFFDF4',.95)))
    z=skia.Path();[z.addCircle(o.x()+dx,o.y()+dy,q) for dx,dy,q in((0,0,24),(-24,8,15),(22,10,17),(4,20,16),(-8,-18,13))];z=skia.Simplify(z);pp(L.c,z,'FFF8E4',2.5);0 and L.c.drawCircle(o.x(),o.y(),22,skia.Paint(AntiAlias=True,Color=C('FFF6DC',.9),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,5)));bg=put(L,bg,s=1.6,shade=.66)
    L=Layer();j=Cast(**JO);cu(L.c,j,1350,540,1560,turn=-.34,tilt=7,lean=3,mouth=(.9,1.2,.7),lid=1.,look=(-.8,.0),brow=.5,lh=(-.262,.845),lk='point',la=172,le=-1,rh=(.17,.50),rk='fist');mm=lay(L.S);bg=shadowed(bg,castshadow(mm,60,30,.3,30));bg=put(L,bg,s=1.6,shade=.66);return air(bg,1.,4,.17,30)
def f4():   # the bar
    bg=pl('square',0,1.45,1.03,960,560);NT=(1.06,.88,.90);o=dict(L=(.1,-1.),rim=1.3,shade=.95,warm=.2,rimc=np.float32([110,190,255]))
    L=Layer();CR_=[dict(age='man',hair='neat',hairc='4A3A5A',top='hoodie',topc='5A6AA8',legc='3A3A5A'),dict(age='woman',hair='bob',hairc='3A5A8A',top='cardi',topc='A85A7A',legc='3A3A5A'),dict(age='man',hair='messy',hairc='8A4A2E',top='tee',topc='5A8A6A',legc='3A3A5A'),dict(age='woman',hair='afro',hairc='4A2C40',top='blazer',topc='1FA89E',legc='5A4A3A'),PELL,dict(age='man',hair='sides',hairc='C8C0D0',top='hoodie',topc='8A6A3A',legc='3A3A5A')]
    for i,(x,y,k) in enumerate(((110,905,520),(290,880,500),(455,900,510),(1480,890,505),(1650,905,520),(1815,890,510))):P=Cast(**CR_[i]);s_=1 if x<900 else -1;P.draw(L.c,x,y,k,turn=.4*s_,look=(.2*s_,1.),pitch=.08,brow=1.1,mouth='dot' if i%2 else (.5,.7,0),lid=1.)
    bg=put(L,bg,tint=NT,k=.86,s=.6,**o)
    L=Layer();j=Cast(**JO);j.draw(L.c,620,960,610,turn=.45,mouth=(.7,.8,0),brow=1.2,look=(.9,.1),pupil=.7,rh=(.13,.47),rk='grip',lh=(-.13,.47),lk='grip');a,b=handpt(j,(-.19,.475)),handpt(j,(.19,.475));pp(L.c,rr(a[0],a[1]-8,b[0],a[1]+8,5),'A8ACB8',4);[pp(L.c,rr(a[0]+14+46*i,a[1]-40,a[0]+56+46*i,a[1]-8,14),('C98A42','8A5A2E','5A3A28','C98A42')[i],3.5) for i in range(5) if i<4];bg=shadowed(bg,castshadow(lay(L.S),10,60,.35,18));bg=put(L,bg,tint=NT,k=.95,s=.8,**o)
    L=Layer();t=Cast(**TARQ);t.draw(L.c,1385,985,480,turn=-.4,mouth='wob',brow=1.2,look=(.6,.6),pitch=.05,lid=1.);R_=Cast(**REX);c=L.c;x0,y0,K=1185,985,700;z=skia.Path();z.moveTo(x0-60,y0-K*.70);z.cubicTo(x0-150,y0-K*.45,x0-190,y0-K*.2,x0-170,y0-K*.05);z.lineTo(x0+190,y0-K*.05);z.cubicTo(x0+180,y0-K*.3,x0+130,y0-K*.5,x0+70,y0-K*.70);z.close();pp(c,z,'B8203A',5)
    R_.draw(c,x0,y0,K,turn=-.45,lean=6,tilt=6,mouth='teeth',ang=-13,brow=1.3,eye=1.08,pupil=.45,look=(-.8,.2),lh=(-.20,.60),rh=(.02,.60),lk='fist',rk='fist',le=-1,re=1,sweat=((.80,.45),(-.70,.60),(.62,.80)),knock=1);x,y=handpt(R_,(-.10,.60));sword(c,x,y+6,1.15,-24);bg=shadowed(bg,castshadow(lay(L.S),-10,60,.35,18));bg=put(L,bg,tint=NT,s=.95,**o)
    L=Layer();m=Cast(**MUMS);m.draw(L.c,900,1055,790,turn=.22,mouth='smile',lid=.60,look=(.7,0),brow=.1,ang=5,tilt=-3,lh=(-.20,.46),rh=(.17,.40),rk='fist',sway=.05);bg=shadowed(bg,castshadow(lay(L.S),0,66,.45,20));bg=put(L,bg,tint=NT,s=1.,**o)
    L=Layer();x,y=handpt(m,(.17,.40));im=cv2.imread('../bld/c1/W.png');bg=bg
    c=L.c;c.save();c.translate(x+6,y+14);c.scale(.62,.62);z=skia.Path();z.addArc(skia.Rect(-62,-16,62,130),180,180);[c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w_,Color=C(q))) for w_,q in((20,LN),(12,'8E2638'))];z=skia.Path();z.moveTo(-92,92);z.cubicTo(-70,40,70,40,92,92);z.cubicTo(128,150,122,206,106,214);z.lineTo(-106,214);z.cubicTo(-122,206,-128,150,-92,92);z.close();pp(c,z,'A82A40',6);z=skia.Path();z.moveTo(-94,94);z.cubicTo(-60,46,60,46,94,94);c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=17,Color=C(LN)));c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9,Color=C('F2B93A')))
    for q in(-1,1):
        z=skia.Path();z.addCircle(q*9,46,10);pp(c,z,'F2B93A',4);e=skia.Rect(q*38-17,112,q*38+17,148);c.drawOval(e.makeOutset(12,10),skia.Paint(Color=C('FFB020',.5),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8)));c.drawOval(e,skia.Paint(AntiAlias=True,Color=C('FFD040')));c.drawOval(skia.Rect(q*38-3,114,q*38+3,146),skia.Paint(AntiAlias=True,Color=C(LN)));c.drawOval(e,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=4,Color=C(LN)))
    c.restore();bg=put(L,bg,tint=NT,s=.5,**o)
    L=Layer();bar(L.c,-60,150,2040,58,1.,'MUM',(0,0));m=lay(L.S);gl=cv2.GaussianBlur(m[...,3]/255,(0,0),60)[...,None];bg=bg+gl*np.float32([30,24,120])*.8;a=m[...,3:]/255;bg=bg*(1-a)+m[...,:3];return air(bg,1.,5,.0001,26)
def f5():   # it runs in the family
    bg=pl('field',7,1.08,1.5,900,520);L=Layer();k=Cast(**INKU);cu(L.c,k,800,600,1500,turn=.12,tilt=-4,mouth='flat',lid=.62,ang=15,brow=-.15,look=(.1,.0),pupil=.7,lh=(-.17,.42),rh=(.17,.42),sway=.06);bg=put(L,bg,s=1.7,shade=.72)
    L=Layer();p=Cast(**POSY);cu(L.c,p,1560,690,1380,turn=-.45,tilt=5,mouth='wob',look=(-.9,.8),brow=1.1,lh=(-.27,.585),lk='open',la=185);x,y=handpt(p,(-.27,.585));bg=shadowed(bg,castshadow(lay(L.S),60,30,.25,30));bg=put(L,bg,s=1.6,shade=.66);L=Layer();radio(L.c,x-215,y+22,2.1,-6);bg=put(L,bg,s=.9)
    bg=air(bg,1.,6,.12,30);L=Layer();bar(L.c,670,88,260,26,1.,'',(1,1));m=lay(L.S);a=m[...,3:]/255;return bg*(1-a)+m[...,:3]
def cast():
    yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None];bg=(np.float32([196,222,244])*(1-yy)+np.float32([150,190,232])*yy)*np.ones((H,W,3),np.float32);bg[int(H*.80):]*=np.float32([.90,.90,.94]);L=Layer();X=[160,425,735,1000,1265,1515,1760]
    Q=[(MUM,930,'MUM','wants one friend',dict(mouth='smile',lid=.62,look=(0,0),lh=(-.17,.42),rh=(.17,.42))),(INKU,720,'INKU','that\'s you',dict(mouth='flat',brow=.6,rh=(.26,.60),rk='fist')),(JO,900,'JO','burns scones',dict(mouth=(.8,1.1,.6),brow=.5,rh=(.06,.55),rk='fist')),(POSY,700,'POSY','notices things',dict(mouth='flat',lid=.7,look=(-.6,0),lh=(-.02,.52),lk='point',la=80)),(REX,960,'SIR REX','"beat" the boss',dict(mouth='grin',lid=.8,brow=.3,lh=(-.105,.50),lk='fist',le=-1)),(TARQ,710,'TARQUIN','believes him',dict(mouth='smirk',lid=.6,ang=7)),(PELL,930,'MR PELL','very tired',dict(mouth='flat',lid=.45))]
    for x,(o,k,n,d,p) in zip(X,Q):P=Cast(**o);P.draw(L.c,x,880,k*.80,turn=.10,**p);(radio(L.c,*[q+e for q,e in zip(handpt(P,(.26,.60)),(4,26))],.9,8) if o is INKU else 0)
    bg=shadowed(bg,castshadow(lay(L.S),60,10,.22,18));bg=put(L,bg,s=.8);L=Layer();c=L.c;f=FNT(38);f2_=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),23)
    for x,(o,k,n,d,p) in zip(X,Q):c.drawString(n,x-f.measureText(n)/2,960,f,skia.Paint(AntiAlias=True,Color=C(LN)));c.drawString(d,x-f2_.measureText(d)/2,996,f2_,skia.Paint(AntiAlias=True,Color=C('5A3A7A')))
    m=lay(L.S);a=m[...,3:]/255;return bg*(1-a)+m[...,:3]
for n in A_:cv2.imwrite(f'mt/F_{n}.jpg',finish_(globals()[n](),3,1.),[1,94])
