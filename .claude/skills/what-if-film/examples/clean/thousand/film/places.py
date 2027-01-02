"""Everywhere the film goes, and the things that live there."""
from dirx import *
from dirx import _i,_cr,_x,_y
def hb(k,blur=0,gain=1.80,sat=.98):return plate(f'{BL}ho/{k}.png',blur,gain,sat)
K4=dict(LW=dict(e=(-3.3,-3.5,1.75),g=(.35,3.2,1.45),ln=24),LB=dict(e=(.15,-.35,1.50),g=(-.10,3.9,1.72),ln=31),LK=dict(e=(.55,3.35,1.72),g=(-.75,-2.4,.95),ln=25),LD=dict(e=(-.9,2.55,1.22),g=(-.9,-2.8,1.12),ln=42),LN=dict(e=(1.4,-.6,1.55),g=(6.6,.35,1.85),ln=30),
 YW=dict(e=(.6,-1.2,1.65),g=(-.2,12.5,2.15),ln=27),YB=dict(e=(-1.9,4.9,1.15),g=(-2.7,9.0,.98),ln=36),YK=dict(e=(-4.9,11.3,1.5),g=(1.2,4.2,1.1),ln=26),TT=dict(e=(-.5,-7.6,2.25),g=(.15,4.2,2.15),ln=30),TM=dict(e=(-.45,-1.9,1.95),g=(.35,4.6,1.95),ln=29),TA=dict(e=(.6,5.9,2.25),g=(-.35,-7.0,1.15),ln=25),TL=dict(e=(3.2,-3.4,3.0),g=(6.5,.2,3.55),ln=33),TF=dict(e=(.25,1.05,1.55),g=(.35,5.6,1.62),ln=30),
 UW=dict(e=(-1.5,-5.6,1.45),g=(-.9,2.2,1.45),ln=30),UG=dict(e=(-1.25,-.55,1.95),g=(-1.25,2.7,.62),ln=30),UP=dict(e=(-1.2,3.9,1.75),g=(-.4,-7.5,.95),ln=28),UC=dict(e=(-.9,-3.2,1.25),g=(-1.1,4.0,1.35),ln=38),OW=dict(e=(-3.4,-5.4,1.55),g=(.7,3.6,2.35),ln=25),OH=dict(e=(-.25,-1.5,1.05),g=(.62,2.6,.80),ln=36),OF=dict(e=(3.5,-3.2,1.5),g=(-4.5,8.5,1.3),ln=27),
 DW=dict(e=(1.5,-6.4,1.55),g=(-.15,1.4,1.45),ln=30),DM=dict(e=(.55,-1.75,1.35),g=(-.06,.55,.55),ln=38),DD=dict(e=(-1.0,-2.9,1.35),g=(.25,1.0,1.10),ln=38),PO=dict(e=(.35,-3.1,1.52),g=(-.05,3.0,1.22),ln=27),PK=dict(e=(-.5,4.3,1.35),g=(.12,-.6,1.28),ln=34),VW=dict(e=(-.9,-5.6,1.75),g=(.35,8,2.0),ln=25))
for _k in('OW','OH','OF'):K4['ON'+_k[1]]=K4[_k]
SKN_={'L':'sz7','T':'sz8','Y':'sz9','D':'sz10','U':'sz11','O':'sz12','V':'sz13','P':'sz14'}
def s4(k,b=0,g=1.,sa=1.06):
    f=f'{BL}s4/{k}.png'
    if not os.path.exists(f):
        import glob;c=[f'{BL}{SKN_[k[0]]}/{k[1:]}.png']+sorted(glob.glob(f'{BL}{SKN_[k[0]]}/*.png'));f=next(q for q in c if os.path.exists(q))
    return plate(f,b,g,sa)
def night(m,k=.50,col=(1.25,.80,.58)):return m*k*np.float32(col)+np.float32([26,10,8])
def eve(m,k=.80,col=(.78,.90,1.10)):return m*k*np.float32(col)+np.float32([10,4,8])
NT=(.92,.70,.60)
# ---------------------------------------------------------------- writing on the board
def board(key,name,draw,blur=0):
    q=('bd',key,name,blur)
    if q not in _i:
        m=s4(key);S=skia.Surface(1860,710);c=S.getCanvas();c.clear(0);draw(c);a=lay(S);src=np.float32([[0,0],[1860,0],[1860,710],[0,710]]);dst=np.float32([proj(-.55+x*1.86,3.865,1.98+z*.71,**K4[key])[:2] for x,z in((-1,1),(1,1),(1,-1),(-1,-1))]);M=cv2.getPerspectiveTransform(src,dst);w=cv2.warpPerspective(a,M,(W,H),flags=cv2.INTER_AREA);al=w[...,3:]/255;m=m*(1-al*.92)+w[...,:3]*.92;_i[q]=cv2.GaussianBlur(m,(0,0),blur) if blur else m
    return _i[q].copy()
def chalk(c,s,x,y,z,col='F6F4EC',cen=0):F=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),z);c.drawString(s,x-(F.measureText(s)/2 if cen else 0),y,F,skia.Paint(AntiAlias=True,Color=C(col)))
def cl(c,P,w=9,col='F6F4EC',cl_=0):c.drawPath(smp(P,cl_),skia.Paint(AntiAlias=True,Color=C(col),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def cknight(c,x,y,k=1.,stink=0,col='F6F4EC'):
    q=lambda L:[(x+a*k,y+b*k) for a,b in L];c.drawCircle(x,y-210*k,46*k,skia.Paint(AntiAlias=True,Color=C(col),Style=skia.Paint.kStroke_Style,StrokeWidth=9));cl(c,q([(-46,-214),(46,-214)]),8,col);cl(c,q([(0,-164),(0,-60)]),10,col);cl(c,q([(0,-60),(-40,20)]),10,col);cl(c,q([(0,-60),(40,20)]),10,col);cl(c,q([(0,-130),(-64,-90)]),10,col);cl(c,q([(0,-130),(70,-150)]),10,col);cl(c,q([(70,-150),(96,-290)]),9,'F6D46A');cl(c,q([(54,-170),(92,-158)]),9,'F6D46A')
    if stink:[cl(c,q([(a,-280),(a+18,-310),(a-14,-345),(a+10,-380)]),8,'A8E87A') for a in(-70,-10,50)]
def cbeast(c,x,y,k=1.):q=lambda L:[(x+a*k,y+b*k) for a,b in L];cl(c,q([(-150,0),(-170,-150),(-90,-250),(60,-250),(160,-150),(150,0)]),11,'F7A8B4');cl(c,q([(-90,-240),(-130,-330),(-60,-270)]),10,'F7A8B4');cl(c,q([(60,-245),(110,-330),(110,-240)]),10,'F7A8B4');[c.drawCircle(x+a*k,y-170*k,15*k,skia.Paint(AntiAlias=True,Color=C('F6D46A'))) for a in(-50,40)];cl(c,q([(-90,-90)]+[(-90+30*j,-90+(28 if j%2 else 0)) for j in range(1,7)]),9)
# ---------------------------------------------------------------- props
def barrel(c,x,y,k,eyes=None,look=0,lid=1.,holes=1,legs=None):   # foot at (x,y), 300 units tall
    c.save();c.translate(x,y);c.scale(k,k)
    if legs is not None:[(fl(c,rr(q*34-17+legs*q*14,-20,q*34+17+legs*q*14,26,8),'2E2450',7),fl(c,rr(q*36-28+legs*q*14,18,q*36+26+legs*q*14,42,12),'F4F0FA' if q>0 else 'E2303E',7)) for q in(-1,1)]
    z=smp([(-104,-4),(-138,-150),(-104,-296),(104,-296),(138,-150),(104,-4)],1,0);c.save();c.clipPath(z,doAntiAlias=True);c.drawPaint(skia.Paint(Color=C('A8683A')));[c.drawPath(smp([(q*.8,0),(q*1.15,-150),(q*.8,-300)],0),skia.Paint(AntiAlias=True,Color=C('7A4626'),Style=skia.Paint.kStroke_Style,StrokeWidth=6)) for q in(-88,-46,0,46,88)];c.drawRect(skia.Rect(66,-310,150,10),skia.Paint(Color=C('3A1440',.30)));c.drawRoundRect(skia.Rect(-112,-250,-94,-60),9,9,skia.Paint(AntiAlias=True,Color=C('FFE0B0',.35)))
    for yy in(-244,-60):c.drawRect(skia.Rect(-150,yy-16,150,yy+16),skia.Paint(Color=C('6A7088')));c.drawLine(-150,yy-16,150,yy-16,skia.Paint(Color=C(LN_),StrokeWidth=6));c.drawLine(-150,yy+16,150,yy+16,skia.Paint(Color=C(LN_),StrokeWidth=6))
    c.restore();c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=9))
    if eyes:
        fl(c,rr(-84,-196,84,-118,38),'1A0E2A',8)
        for q in(-1,1):
            X=q*36+look*12
            if lid>.15:
                e=skia.Path();e.addOval(skia.Rect(X-22,-157-26*lid,X+22,-157+26*lid));c.drawPath(e,skia.Paint(AntiAlias=True,Color=C('FFFFFF')));c.drawOval(skia.Rect(X-11+look*7,-157-15*min(1,lid),X+11+look*7,-157+15*min(1,lid)),skia.Paint(AntiAlias=True,Color=C('2A1A6A')));c.drawCircle(X-4+look*7,-163,4,skia.Paint(AntiAlias=True,Color=C('FFFFFF')))
            else:c.drawLine(X-20,-157,X+20,-157,skia.Paint(AntiAlias=True,Color=C('FFFFFF'),StrokeWidth=7,StrokeCap=skia.Paint.kRound_Cap))
    c.restore()
def pencil(c,x,y,k,r=0,half=0):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,rr(-120 if not half else 0,-13,110,13,4),'F2B93A',6);(fl(c,P_([(-120,-13),(-164,0),(-120,13)]),'F4DCB0',5) if not half else fl(c,P_([(0,-13),(-14,-5),(-4,2),(-16,8),(0,13)]),'F4DCB0',5));fl(c,rr(110,-13,138,13,5),'E8708E',5);c.restore()
def deskf(c,x0=-60,x1=1980,y=890,paper_=1,pen=1):   # the front edge of a school desk, close to us
    fl(c,P_([(x0,y),(x1,y-10),(x1+30,y+70),(x0-30,y+84)]),'D2A062',9);fl(c,P_([(x0-30,y+84),(x1+30,y+70),(x1+30,y+260),(x0-30,y+260)]),'3E8A7A',9);c.drawLine(x0+20,y+14,x1-30,y+4,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.55),StrokeWidth=9))
    if paper_:xm=(x0+x1)/2;fl(c,P_([(xm-190,y+8),(xm+120,y+4),(xm+160,y+56),(xm-180,y+62)]),'FFFBF0',7);[c.drawLine(xm-150+j*4,y+20+12*j,xm+(100 if j<2 else 0),y+17+12*j,skia.Paint(AntiAlias=True,Color=C('8A7AC0'),StrokeWidth=5)) for j in range(3)]
def book(c,x,y,k,col='8A3A4A',r=0,band=0,title=('THE BOY','WHO KEEPS','TURNING UP'),open_=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);[fl(c,rr(-196+6*j,-250+5*j,206+2*j,258-3*j,8),'FBF2DC',5) for j in(1,0)];fl(c,rr(-210,-262,190,250,14),col,9);c.drawRect(skia.Rect(-206,-256,-168,246),skia.Paint(Color=C('3A1440',.30)));z=rr(-130,-150,160,70,8);fl(c,z,'FBF2DC',7);F=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),33);[c.drawString(t,15-F.measureText(t)/2,-94+46*j,F,skia.Paint(AntiAlias=True,Color=C('3A1E5A'))) for j,t in enumerate(title)];[fl(c,rr(a,b,a+44,b+34,4),q,5) for a,b,q in((120,-262-18,'F6D46A'),(60,-262-12,'A8D8F0'),(178,-40,'F7A8B4'))]
    if band:z=skia.Path();z.moveTo(-214,150);z.quadTo(-10,172,194,146);[c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(q),Style=skia.Paint.kStroke_Style,StrokeWidth=w)) for q,w in((LN_,46),('2F8AB8',30))]
    c.restore()
def phone_(c,x,y,k,r=0,t=0,txt_='GERALD'):c.save();c.translate(x,y);c.rotate(r+2*math.sin(t*40));c.scale(k,k);fl(c,rr(-130,-240,130,240,36),'2E2A48',9);z=rr(-108,-206,108,206,14);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('7AD0A0')));F=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),44);c.drawString(txt_,-F.measureText(txt_)/2,-120,F,skia.Paint(AntiAlias=True,Color=C('FFFFFF')));c.drawCircle(0,110,42,skia.Paint(AntiAlias=True,Color=C('3EB060')));c.restore()
def sheetc(c,P,col='F4F0FA'):   # a white sheet over something large
    z=smp(P,1);fl(c,z,col,9);xs=[q[0] for q in P];ys=[q[1] for q in P];x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys);c.save();c.clipPath(z,doAntiAlias=True);[c.drawPath(smp([(x0+(x1-x0)*a,y0+(y1-y0)*.25),(x0+(x1-x0)*(a+.02),y0+(y1-y0)*.6),(x0+(x1-x0)*(a-.02),y1)],0),skia.Paint(AntiAlias=True,Color=C('A89AC8',.7),Style=skia.Paint.kStroke_Style,StrokeWidth=7)) for a in(.18,.36,.55,.73,.88)];c.drawRect(skia.Rect(x0+(x1-x0)*.72,y0,x1,y1),skia.Paint(Color=C('6A5AA0',.20)));c.restore()
def suitcase(c,x,y,k,r=0):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);z=skia.Path();z.addRoundRect(skia.Rect(-50,-250,50,-180),20,20);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=30));c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('7A4A2A'),Style=skia.Paint.kStroke_Style,StrokeWidth=14));fl(c,rr(-180,-200,180,0,26),'A8643A',9);[fl(c,rr(q*110-16,-200,q*110+16,0,2),'7A4228',6) for q in(-1,1)];[fl(c,rr(q*110-20,-120,q*110+20,-86,5),'E8B03A',5) for q in(-1,1)];[fl(c,rr(a,b,a+58,b+40,5),q,5) for a,b,q in((-60,-170,'F6D46A'),(20,-110,'A8D8F0'),(-50,-70,'F7A8B4'))];c.restore()
# ---------------------------------------------------------------- the room full of desks
DESK=[(x,y) for y in(.9,-.55,-2.0) for x in(-2.6,-.9,.8)]
def CLASS(key,who,drop=.24):   # who: desk number -> (person, pose first, pose keys...)
    L=[];cm=K4[key];o=sorted(who,key=lambda j:-math.hypot(DESK[j][0]-cm['e'][0],DESK[j][1]-cm['e'][1]));front_=cm['e'][1]>1
    for j in o:
        x,y=DESK[j];P,*K=who[j];X,Y,q=proj(x,y-.55,-drop,**cm);L.append(A(P,X,Y,1.30*q,*K,ph=j*1.7))
        if front_:hs=[hull(K4,key,(x,y,.64),(.49,.28,.11))];hs=[h.tolist() for h in hs];xs=[a for a,b in hs[0]];yb=max(b for a,b in hs[0]);L.append(FR(*hs))
        else:L.append(FR(hull(K4,key,(x,y-.82,.70),(.22,.02,.12)).tolist()))
    return L
EV_=thB.EV
LC=Th(age='woman',hair='bob',hairc='F0D07A',eye='3A8A6A',top='blazer',topc='6A2A6E',under='F4E6C8',legc='3A2450',shoe=('2A1A3A',)*2,lash=1,bc='9A6A1E',btn='F2C14E')
PHO=Th(age='man',hair='curls',hairc='3A2A3A',eye='5A3A2A',top='tee',topc='F2C24A',legc='3E5A8A',shoe=('D8443A',)*2,bc='2A1A2A')
FINP=(FI,);KIDS=[Th(**q) for q in CLS]

def pframe(name,title,year,z0=1.,z1=1.2):   # a painting in a gold frame, close
    def f(t,i,d):
        q=('pf',name)
        if q not in _i:
            b=np.full((1620,1500,3),(112,111,47),np.float32);S=skia.Surface(1500,1620);c=S.getCanvas();c.clear(0);pp(c,rr(190,90,1310,1400,16),'D69A34',8);pp(c,rr(238,138,1262,1352,10),'A86E22',6);pp(c,rr(262,162,1238,1328,8),'E8B24A',6);plaque(c,750,1500,700,130,((title,1.),(year,.86)),46);m=lay(S);a=m[...,3:]/255;b=b*(1-a)+m[...,:3];p=cv2.imread(f'../th/{name}.png');h,w=p.shape[:2];s=max(900/w,1120/h);p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA).astype(np.float32);y=(p.shape[0]-1120)//2;x=(p.shape[1]-900)//2;b[185:1305,300:1200]=p[y:y+1120,x:x+900];cv2.rectangle(b,(300,185),(1200,1305),(90,11,30),7);_i[q]=b
        z=z0+(z1-z0)*ez(t/d);cy=1000-430*ez(min(1,t/(.7*d)));return cv2.warpAffine(_i[q],np.float32([[z,0,960-750*z],[0,z,540-cy*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*MT.VG
    return f
def skim(a):   # a picture from an array, for drawing with
    a=np.ascontiguousarray(a.clip(0,255).astype(np.uint8));return skia.Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGBA),colorType=skia.kRGBA_8888_ColorType)
def im_(c,a,x,y,w,r=0,border=14,sh=1):   # a photo stuck down at (x,y), w wide
    k=id(a);q=('im',k)
    if q not in _i:_i[q]=skim(a)
    m=_i[q];h=w*m.height()/m.width();c.save();c.translate(x,y);c.rotate(r)
    if sh:c.drawRect(skia.Rect(-w/2-border+8,-h/2-border+12,w/2+border+12,h/2+border+16),skia.Paint(Color=C('20104A',.30),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    if border:fl(c,rr(-w/2-border,-h/2-border,w/2+border,h/2+border,4),'FBF6E8',6)
    c.drawImageRect(m,skia.Rect(-w/2,-h/2,w/2,h/2),skia.SamplingOptions(skia.FilterMode.kLinear));c.drawRect(skia.Rect(-w/2,-h/2,w/2,h/2),skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=5));c.restore()
def spread(c,t,r=0):   # the scrapbook, open
    c.save();c.translate(960,560);c.rotate(r);fl(c,rr(-860,-470,860,490,22),'8A3A4A',11);[fl(c,rr(-830+6*j,-450+4*j,-6,466-4*j,8),'F6EACB',6) for j in(0,1,2)];[fl(c,rr(6,-450+4*j,830-6*j,466-4*j,8),'F6EACB',6) for j in(0,1,2)];[c.drawLine(q*26,-440,q*26,456,skia.Paint(Color=C('8A6A4A',.35),StrokeWidth=30,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12))) for q in(-1,1)];c.restore()
def cap_(c,s,x,y,z=44,col='3A1E5A'):F=skia.Font(skia.Typeface('Inter',skia.FontStyle.BoldItalic()),z);c.drawString(s,x-F.measureText(s)/2,y,F,skia.Paint(AntiAlias=True,Color=C(col)))
def still(name,f,w=900,h=1120):   # paint something once, keep it
    q=('st',name)
    if q not in _i:_i[q]=f(w,h)
    return _i[q]
def sepia(m,a=1.):g=m.mean(2,keepdims=True);return m*(1-a)+(g*np.float32([.70,.90,1.05])+8)*a
def old_pic(kind):
    def f(w,h):
        S=skia.Surface(w,h);c=S.getCanvas();c.clear(C('E2CFA0' if kind!='blur' else 'B8A888'));r=np.random.default_rng(3)
        if kind=='med':   # fourteen hundreds: ink and a bit of gold
            fl(c,rr(40,40,w-40,h-40,20),'C8A24A',8);fl(c,rr(80,80,w-80,h-80,12),'EAD9B0',6);[fl(c,smp([(x,860),(x+60,700),(x+150,640),(x+240,720),(x+300,860)],0),'8AA860',6) for x in(90,300,520)];c.drawRect(skia.Rect(84,850,w-84,h-84),skia.Paint(Color=C('9AB06A')));Th(**dict(INKU,top='jumper',topc='8A3A3A',cuffc='6A2A2A',legc='4A4A3A',shoe=('5A3A2A',)*2)).draw(c,w/2,1000,760,hy=30,by=20,mouth='flat',lh=(-.05,.45),rh=(.19,.66),rk='grip',shadow=0);o=(w/2+.19*760,1000-.70*760);fl(c,rr(o[0]-9,o[1]-90,o[0]+9,o[1]+70,5),'7A4A2A',6);fl(c,smp([(o[0]-30,o[1]-90),(o[0],o[1]-190),(o[0]+30,o[1]-90)],1),'F28A2E',6);barrel(c,230,1010,.62,1);F=skia.Font(skia.Typeface('Inter',skia.FontStyle.BoldItalic()),58);c.drawString('a boy, no name',w/2-F.measureText('a boy, no name')/2,170,F,skia.Paint(AntiAlias=True,Color=C('5A2A2A')))
        if kind=='horse':
            c.clear(C('A8C8D8'));c.drawRect(skia.Rect(0,760,w,h),skia.Paint(Color=C('8AA860')));B='8A5A3A';[fl(c,rr(x,760,x+56,1010,18),B,9) for x in(250,330,560,640)];fl(c,smp([(200,560),(260,480),(560,470),(720,520),(720,720),(560,800),(300,800),(200,720)],1),B,10);fl(c,smp([(640,560),(700,330),(800,250),(900,330),(890,400),(790,430),(760,620)],1),B,10);fl(c,P_([(770,270),(790,190),(820,262)]),B,8);fl(c,smp([(690,360),(720,270),(780,240),(740,360),(720,520),(670,520)],1),'3A2A2A',8);c.drawCircle(826,318,10,skia.Paint(AntiAlias=True,Color=C(LN_)));fl(c,smp([(210,560),(120,620),(110,800),(170,780),(230,640)],1),'3A2A2A',8);Th(**dict(INKU,top='blazer',topc='2A4A8A',tie='FFFFFF')).draw(c,440,960,700,hy=24,by=20,mouth='smile',lid=.6,lh=(.02,.46),rh=(.10,.50),lk='fist',rk='fist',shadow=0);fl(c,smp([(300,560),(440,520),(590,560),(570,700),(440,720),(310,700)],1),B,0);fl(c,smp([(360,560),(440,535),(530,560),(520,640),(370,640)],1),'B8343E',8)
        m=lay(S)[...,:3].copy();n=r.normal(0,5,m.shape[:2])[...,None];return sepia(m,.45)+n
    return still(kind,f)
FRT=Th(age='woman',hair='bob',hairc='2A2A3A',eye='5A3A2A',top='jumper',topc='F4F0FA',stripe='2A4A9A',legc='2A2A4A',shoe=('D8343E',)*2,lash=1)
PET=Th(age='man',hair='flat',hairc='8A5A2A',eye='3A6A4A',top='hoodie',topc='3A7AD0',cord='FFFFFF',legc='2A3A6A',shoe=('F6F3FA',)*2,ears=1,wide=1.15)
CAR=Th(age='man',hair='sides',hairc='8A8296',eye='4A5A7A',top='jumper',topc='5A6A7A',legc='3A3A4A',shoe=('3A2A22',)*2,tache='8A8296',ears=1)
def beret(c,P):h=lambda x,y:P.P(P.h(x,y));fl(c,smp([(h(a,b).x(),h(a,b).y()) for a,b in((-.95,.72),(-1.12,1.02),(-.3,1.34),(.72,1.26),(1.05,.92),(.5,.80))],1,1),'C8283E',P.lw);o=h(-.05,1.36);c.drawCircle(o.x(),o.y(),P.k*.012,skia.Paint(AntiAlias=True,Color=C(LN_)))
def violin(c,P,t):   # under the chin, and a bow that means it
    o=P.P(V(-.02,.66));k=P.k/1100;c.save();c.translate(o.x(),o.y());c.rotate(-18);c.scale(k,k);fl(c,rr(60,-14,330,14,6),'3A2432',7);fl(c,smp([(-130,-62),(-60,-84),(0,-46),(60,-70),(120,-50),(128,0),(120,50),(60,70),(0,46),(-60,84),(-130,62),(-150,0)],1),'B8602E',9);[c.drawLine(-60,y,320,y*.4,skia.Paint(AntiAlias=True,Color=C('FBF2DC'),StrokeWidth=4)) for y in(-9,0,9)];fl(c,rr(-40,-22,-24,22,3),'3A2432',4);x=110*math.sin(t*3.2);c.rotate(74);fl(c,rr(-190+x,-46,230+x,-34,4),'7A4226',6);c.drawLine(-180+x,-26,220+x,-26,skia.Paint(AntiAlias=True,Color=C('FFFFFF'),StrokeWidth=6));c.restore()
def skull(c,x,y,k,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,smp([(-110,-20),(-120,-120),(-60,-200),(60,-200),(120,-120),(110,-20),(70,10),(62,70),(-62,70),(-70,10)],1,.95),'F0E6CC',9);[fl(c,smp([(q*50-34,-60),(q*50,-98),(q*50+34,-60),(q*50+20,-20),(q*50-24,-20)],1),'3A2440',7) for q in(-1,1)];fl(c,P_([(0,-26),(16,6),(-16,6)]),'3A2440',5);[c.drawLine(-36+24*j,24,-36+24*j,66,skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=6)) for j in range(4)];c.restore()
def notes(c,t,x,y,n=5,col='5A3AA0',k=1.):
    for j in range(n):u=(t*.45+j/n)%1;X=x+(60*j-120)+40*math.sin(t*2+j*2);Y=y-420*u;a=math.sin(math.pi*u);c.drawOval(skia.Rect(X-20*k,Y-14*k,X+16*k,Y+14*k),skia.Paint(AntiAlias=True,Color=C(col,a)));c.drawLine(X+14*k,Y,X+14*k,Y-74*k,skia.Paint(AntiAlias=True,Color=C(col,a),StrokeWidth=7*k))
def tear(c,t,x,y,k=1.):u=(t*.9)%1;z=skia.Path();Y=y+170*u*k;z.moveTo(x,Y-26*k);z.quadTo(x+22*k,Y+10*k,x,Y+20*k);z.quadTo(x-22*k,Y+10*k,x,Y-26*k);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('8ACCF4',1-u*.4)));c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_,1-u),Style=skia.Paint.kStroke_Style,StrokeWidth=4))
FINK=plate
def field(b=0):return plate(f'{BL}ft/A.png',b,1.04)
def hand_up(c,x,y,n,k=120,flip=1,r=0,lw=10):   # a hand showing n fingers, palm to us
    F=[([(-.44,-.3),(-.58,-1.55)],.46),([(-.06,-.3),(-.08,-1.74)],.47),([(.33,-.3),(.42,-1.60)],.46),([(.66,-.2),(.94,-1.25)],.42)];T_=([(-.5,.25),(-1.30,-.30)],.50);U=F[:min(n,4)]+([T_] if n>=5 else []);c.save();c.translate(x,y);c.rotate(r);c.scale(flip,1)
    for e,cc in((2*lw/k,LN_),(0,'F6EEF8')):
        q=skia.Paint(AntiAlias=True,Color=C(cc),Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap)
        for (L,w) in U:q.setStrokeWidth((w+e)*k);c.drawLine(L[0][0]*k,L[0][1]*k,L[1][0]*k,L[1][1]*k,q)
        c.drawOval(skia.Rect((-.86-e/2)*k,(-.80-e/2)*k,(.86+e/2)*k,(.86+e/2)*k),skia.Paint(AntiAlias=True,Color=C(cc)))
    [c.drawLine((-.62+.36*j)*k,-.30*k,(-.36+.36*j)*k,-.30*k,skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=lw*.7,StrokeCap=skia.Paint.kRound_Cap)) for j in range(n,4)] if n<4 else 0;c.restore()
def sheep(c,x,y,k,f=1,t=0):c.save();c.translate(x,y);c.scale(k*f,k);[fl(c,rr(a,-50,a+18,0,5),'3A2A40',6) for a in(-60,-20,24,56)];fl(c,smp([(100*math.cos(a)*(1+.10*math.cos(6*a)),-100+62*math.sin(a)*(1+.10*math.cos(6*a))) for a in np.linspace(0,6.28,30,endpoint=False)],1),'FBF6EE',8);fl(c,smp([(86,-160),(150,-170),(176,-120),(150,-76),(100,-90)],1),'3A2A40',7);c.drawCircle(140,-130+2*math.sin(t*3),8,skia.Paint(AntiAlias=True,Color=C('FFFFFF')));c.restore()
def javelin(c,x,y,k,r):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,rr(-330,-9,250,9,6),'E8B03A',6);fl(c,P_([(250,-15),(330,0),(250,15)]),'C8D0E0',6);fl(c,rr(-40,-13,50,13,5),'D8343E',5);c.restore()
def tomato(c,x,y,k):c.save();c.translate(x,y);c.scale(k,k);fl(c,smp([(-90,0),(-76,-70),(0,-84),(76,-70),(90,0),(60,70),(0,84),(-60,70)],1),'E23A34',9);c.drawOval(skia.Rect(-58,-50,-18,-24),skia.Paint(AntiAlias=True,Color=C('FFFFFF',.7)));fl(c,smp([(0,-70),(50,-96),(20,-78),(48,-50),(8,-66),(0,-40),(-10,-66),(-48,-50),(-20,-78),(-50,-96)],1,.3),'4E9A4A',6);c.restore()
def plist(c,x,y,k,t,items,r=0):   # a very long list
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,rr(-190,-250,190,1200,8),'FFFBF0',8);F=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),31);c.drawString('THINGS YOU SAID',-160,-192,F,skia.Paint(AntiAlias=True,Color=C('C8343E')))
    for j,s in enumerate(items):c.drawString(s,-160,-130+56*j,F,skia.Paint(AntiAlias=True,Color=C('3A1E5A')))
    c.restore()
HBELL=lambda nm='Mrs Bell':apron(nm)
def LIE(P,x,y,H_,ang,blank=None,**k):   # somebody asleep on the floor, under a blanket
    def f(s,t,i,d):
        def g(c):
            c.save();c.translate(x,y);c.rotate(ang);P.draw(c,0,H_*.5,H_,shadow=0,**{**dict(lid=0.,mouth='smile',hy=0,lh=(-.05,.45),rh=(.05,.45)),**k,'bob':.003*math.sin(t*1.6)});c.restore()
            if blank:
                b=1+.012*math.sin(t*1.6+x);a=math.radians(ang);ux,uy=math.cos(a),math.sin(a);vx,vy=-uy,ux;q=lambda u,v:(x+ux*u*H_+vx*v*H_*b,y+uy*u*H_+vy*v*H_*b);z=smp([q(-.19,-.13),q(0,-.155),q(.19,-.13),q(.22,.20),q(.20,.52),q(0,.55),q(-.20,.52),q(-.22,.20)],1);fl(c,z,blank,8);c.save();c.clipPath(z,doAntiAlias=True);[c.drawPath(P_([q(-.3,w),q(.3,w),q(.3,w+.05),q(-.3,w+.05)]),skia.Paint(AntiAlias=True,Color=C('FFFFFF',.35))) for w in(0.,.16,.32,.48)];c.restore();c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=8))
        s.prop(g)
    return f
def helmet(c,x,y,k,fruit=1,r=0,name=0):   # upside down, holding bananas
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k)
    if fruit:[(c.save(),c.translate(a,b),c.rotate(w),fl(c,smp([(-90,0),(-40,-46),(40,-46),(92,-6),(40,-14),(-40,-10)],1),'F6D03A',7),c.restore()) for a,b,w in((-50,-60,-14),(40,-72,8),(0,-96,-4))];fl(c,(lambda z:(z.addCircle(96,-58,42),z)[1])(skia.Path()),'D8343E',7)
    for q in(-1,1):fl(c,smp([(q*150,10),(q*210,-10),(q*256,-80),(q*262,-150),(q*225,-90),(q*160,-44)],1),'F4E6C4',8)
    z=smp([(-170,-30),(-160,90),(-80,170),(0,188),(80,170),(160,90),(170,-30)],1);fl(c,z,'A8B0C4',9);fl(c,rr(-182,-46,182,0,10),'E8A83A',8);fl(c,rr(-22,-4,22,176,6),'E8A83A',7);c.drawRoundRect(skia.Rect(-140,30,-118,110),10,10,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.6)))
    if name:F=skia.Font(skia.Typeface('Inter',skia.FontStyle.BoldItalic()),44);c.save();c.rotate(-6);F.setSize(35);c.drawString('BJORN',30,84,F,skia.Paint(AntiAlias=True,Color=C('5A6078')));c.restore()
    c.restore()
def umbrella(c,x,y,k,r=0):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,P_([(-26,-190),(26,-190),(10,150),(-10,150)]),'2A2440',8);z=skia.Path();z.moveTo(0,-190);z.lineTo(0,-262);z.arcTo(skia.Rect(-44,-306,0,-262),0,-180,False);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=24));c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('E8B03A'),Style=skia.Paint.kStroke_Style,StrokeWidth=11));fl(c,rr(-34,-150,34,-128,5),'E8B03A',5);c.restore()
def stand(c,x,y,k):c.save();c.translate(x,y);c.scale(k,k);fl(c,P_([(-90,-250),(90,-250),(74,0),(-74,0)]),'3E8A9A',9);[c.drawLine(-84+5*j,-200+62*j,84-5*j,-200+62*j,skia.Paint(AntiAlias=True,Color=C('E8D4A0'),StrokeWidth=12)) for j in range(3)];c.restore()
def bin_(c,x,y,k):c.save();c.translate(x,y);c.scale(k,k);fl(c,P_([(-110,-260),(110,-260),(88,0),(-88,0)]),'8A93A8',9);[c.drawLine(-62+42*j,-240,-52+35*j,-20,skia.Paint(AntiAlias=True,Color=C('5A6078'),StrokeWidth=8)) for j in range(4)];fl(c,rr(-122,-284,122,-250,10),'A8B0C4',8);c.restore()
def island(t,i,d,who=None):
    q=('isl',)
    if q not in _i:
        b=np.zeros((H,W,3),np.float32);y=np.linspace(0,1,H)[:,None,None];b[:]=np.float32([236,190,120])*(1-y)+np.float32([250,232,200])*y;b[640:]=np.float32([190,150,60]);S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);[c.drawLine(x,y_,x+120,y_,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.5),StrokeWidth=6)) for x,y_ in((120,720),(420,860),(1500,760),(1660,930),(200,1000),(1250,1020))];fl(c,smp([(480,860),(700,720),(960,680),(1230,720),(1450,860),(960,930)],1),'F2DCA0',10);fl(c,smp([(1160,740),(1190,560),(1240,400),(1280,404),(1236,560),(1216,748)],1),'A8683A',9);[fl(c,smp([(1262,400),(1262+u*.5,400+v*.5-40),(1262+u,400+v),(1262+u*.5,400+v*.5+14)],1),'4E9A4A',8) for u,v in((-230,60),(-190,-90),(20,-170),(210,-80),(230,70),(-90,150),(110,150))];[fl(c,(lambda z:(z.addCircle(a,b_,20),z)[1])(skia.Path()),'7A4A2A',6) for a,b_ in((1240,424),(1284,432))];m=lay(S);a=m[...,3:]/255;_i[q]=b*(1-a)+m[...,:3]
    return ST(_i[q],(1.04,1.12,960,600),A(Th(**dict(INKU,top='tee',topc='F4F0E4',cuffc='E8E0CC',legc='8A7A5A')),880,830,560,dict(hy=-20,lid=.7,g='clasp'),(.5,dict(hy=14)),mouth='flat',shadow=.3),tint=(.95,.97,1.))(t,i,d)
HOL=lambda k_=620,dx=0,dy=0,**g:(lambda t,d:(lambda c,P:(lambda o:(gerald(c,o.x()-40+dx,o.y()+60+dy,k_,t,**{**dict(neck=.8,lid=1.,turn=.3,look=(.3,-.2),mouth='flat'),**g}),P.hand(V(-.150,.545),(.6,.8),'grip',1,1.05),P.hand(V(.150,.545),(-.6,.8),'grip',-1,1.05)))(P.P(V(0,.52)))))
def ghead(c,x,y,k,t,flip=1,**g):   # just his head, its middle at (x,y); k = how wide, about
    n=g.pop('neck',1.3);s=k/200*400;hx,hy=210+34*n,-150-128*n;c.save();c.translate(x,y);c.scale(flip,1);u=s/400;c.clipRect(skia.Rect(-120*u,-140*u,190*u,86*u));gerald(c,-hx*u,-hy*u,s,0,neck=n,**g);c.restore()
def hatb(c,x,y,k,r=0):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,smp([(-92,0),(-96,-70),(-60,-124),(0,-136),(60,-124),(96,-70),(92,0)],1),'2E2A4A',9);fl(c,rr(-96,-30,96,-4,4),'C8343E',7);fl(c,smp([(-160,2),(-130,-16),(130,-16),(160,2),(130,22),(-130,22)],1),'2E2A4A',9);c.drawRoundRect(skia.Rect(-66,-108,-44,-50),9,9,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.35)));c.restore()
def tache_(c,x,y,k,r=0):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,smp([(0,12),(-36,24),(-84,4),(-104,-34),(-66,-16),(-30,-20),(0,-8),(30,-20),(66,-16),(104,-34),(84,4),(36,24)],1),'5A3A2A',7);c.restore()
def gman(c,x,y,k,t,hat=(0,0,0),tac=(0,0,0),coat=1.,lid=.6,look=(.3,0),mouth='flat',brow=.2,ang=0.,h=500,sleeve=0.,flip=1,tilt=0.,head=1):   # Mr Inku senior.  foot at (x,y)
    c.save();c.translate(x,y);c.scale(k*flip,k);sw=7*math.sin(t*2.3);top=-h
    if head:ghead(c,20+sw,top-62,190,t,1,lid=lid,look=look,mouth=mouth,brow=brow,ang=ang,tilt=tilt,neck=1.4)
    if coat>0:
        P=[(-96+sw*.6,top+24),(0+sw,top+6),(110+sw*.6,top+24),(150,top+150),(160,-120),(206,-4),(20,16),(-176,-4),(-142,-120),(-136,top+150)];z=smp(P,1);fl(c,z,'8A6A3E',10);c.save();c.clipPath(z,doAntiAlias=True);c.drawRect(skia.Rect(70,top-20,260,30),skia.Paint(Color=C('3A1440',.24)));[c.drawPath(smp([(a,top+190),(a+14,-150),(a-8,0)],0),skia.Paint(AntiAlias=True,Color=C('5A3E22',.8),Style=skia.Paint.kStroke_Style,StrokeWidth=7)) for a in(-90,-30,44)];c.drawRect(skia.Rect(-200,top+232,240,top+266),skia.Paint(Color=C('5A3E22')));c.restore();fl(c,rr(-26,top+224,34,top+274,6),'E8B03A',7);c.drawLine(4,top+30,4,-10,skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=7));[c.drawCircle(-20,top+110+92*j,10,skia.Paint(AntiAlias=True,Color=C('3A2414'))) for j in range(4) if top+110+92*j<-30]
        [fl(c,P_([(q*10+sw*.5,top+18),(q*84+sw*.5,top-4),(q*104,top+70),(q*30,top+84)]),'A07E4E',8) for q in(-1,1)]
        for q in(-1,1):a=q*(132);fl(c,smp([(a-26*q,top+50),(a+34*q,top+60),(a+60*q+20*sleeve*q,top+190),(a+44*q+40*sleeve*q,top+300-60*sleeve),(a-8*q+40*sleeve*q,top+300-60*sleeve),(a-16*q,top+190)],1),'7A5C34',9)
    hx,hy,hr=hat;hatb(c,16+sw+hx,top-122+hy,.86,hr+2*math.sin(t*2));mx,my,mr=tac;tache_(c,92+sw+mx,top-36+my,.50,180+mr);c.restore()
def chair_(c,x,y,k,f=1):c.save();c.translate(x,y);c.scale(k*f,k);[fl(c,rr(a,-170,a+18,0,5),'5A3A2A',7) for a in(-120,92)];[fl(c,rr(-128,-420,-106,-160,6),'7A4E34',7)];fl(c,rr(-140,-196,130,-164,10),'D2A062',8);[fl(c,rr(-136,-400+70*j,-98,-360+70*j,6),'D2A062',6) for j in range(3)];c.restore()
def goat(c,x,y,k,t,f=1):c.save();c.translate(x,y);c.scale(k*f,k);[fl(c,rr(a,-90,a+20,0,5),'E8DCC8',7) for a in(-90,-54,40,76)];fl(c,smp([(-130,-120),(-110,-200),(0,-210),(110,-200),(126,-120),(60,-76),(-80,-76)],1),'F8F2E4',9);fl(c,smp([(90,-190),(110,-290),(170,-310),(214,-262),(196,-224),(140,-200)],1),'F8F2E4',9);[fl(c,smp([(128+q*20,-300),(112+q*20,-360),(86+q*20,-376),(108+q*20,-346),(146+q*20,-302)],1),'B8A078',6) for q in(0,1)];c.drawCircle(168,-272,8,skia.Paint(AntiAlias=True,Color=C(LN_)));fl(c,P_([(186,-226),(200,-226),(192,-180+4*math.sin(t*9))]),'E0D4BC',5);c.restore()
MUM_=Th(age='woman',hair='bun',hairc='4A2E3A',eye='7A4FE0',top='jumper',topc='8A5A4A',legc='5A4A3A',shoe=('5A3A2A',)*2,lash=1);DAD_=Th(age='man',hair='messy',hairc='4A2E3A',eye='7A4FE0',top='jumper',topc='5A6A4A',legc='4A3E34',shoe=('5A3A2A',)*2,tache='4A2E3A')
GRW=[dict(age='man',hair='curt',hairc='5A3A2A',top='blazer',topc='4A5A8A',tie='D8443A',legc='3A3450',shoe=('3A2A22',)*2),dict(age='woman',hair='long',hairc='8A4A2A',band='2F8A8A',top='cardi',topc='E8709A',legc='4A4484',shoe=('7A2E3A',)*2,lash=1),dict(age='man',hair='sides',hairc='C8C0CC',top='jumper',topc='6FA86A',legc='4A4450',shoe=('3A2A22',)*2,glasses=1,tache='C8C0CC',ears=1),dict(age='woman',hair='bob',hairc='2E2A4A',top='jumper',topc='F2C24A',legc='3A3450',shoe=('F6F3FA',)*2,lash=1),dict(age='man',hair='afro',hairc='2A1E2A',top='tee',topc='E07A2E',legc='3E5A8A',shoe=('F6F3FA',)*2),dict(age='woman',hair='bun',hairc='B8B0C4',top='cardi',topc='8A6AB8',legc='4A4450',shoe=('5A3A2A',)*2,glasses=1,lash=1),dict(age='man',hair='cap',hairc='4A3A2A',hatc='3E7AC0',top='hoodie',topc='C84A4A',legc='3A3A4A',shoe=('5A3A2A',)*2)]
def CR2(name,key,base,who,f,tint=(1,1,1),drop=0.,n=12,blur=0,shadow=0,front=None):   # a crowd in a set: (spec, x, y).  twelve drawings a second
    cm=K4.get(key) or K3.get(key)
    def get(i):
        i=i*2//2;k=(name,i%n)
        if k not in _cr:
            s=Scn(base(),None,tint);a=2*math.pi*(i%n)/n
            for d,j,(o,x,y) in sorted([((q[1]-cm['e'][0])**2+(q[2]-cm['e'][1])**2,j,q) for j,q in enumerate(who)],key=lambda z:-z[0]):
                X,Y,q=proj(x,y,-drop,**cm);hh={'man':1.70,'woman':1.62}.get(o.get('age'),1.30)*(1+.04*math.sin(j*2.7));s.put(Th(**o),X,Y,hh*q,shadow=shadow,bob=.003*math.sin(a+j),sway=.05*math.sin(a+j),**_hg(f(j,a,X)))
            if front:z_=np.zeros((H,W),np.float32);cv2.fillPoly(z_,[np.int32([proj(*p,**cm)[:2] for p in front]+[(W+50,H+50),(-50,H+50)])],1.,cv2.LINE_AA);z_=z_[...,None];s.im=s.im*(1-z_)+base()*z_
            m=s.im.clip(0,255).astype(np.uint8);_cr[k]=cv2.GaussianBlur(m,(0,0),blur) if blur else m
        return _cr[k].astype(np.float32)
    return lambda i:get(i//2)
from dirx import _hg
def clap(j,a,X,to=960):w=math.sin(2*a+j*1.7);d=max(-50,min(50,(to-X)/8.));return dict(hy=d+3*w,by=d*.5,lid='happy' if j%3 else 1.,mouth=(.5+.4*abs(w),1.,.4) if j%2 else 'grin',lh=(-.045-.030*abs(w),.60),rh=(.045+.030*abs(w),.60),lk='flat',rk='flat',la=70,ra=110,tilt=3*w)
def watch(j,a,X,to=960,g=0):w=math.sin(a+j*1.9);d=max(-50,min(50,(to-X)/8.));return dict(hy=d+2*w,by=d*.5,lid=(.8,1.,.9)[j%3],brow=(1.1 if g else .2),mouth=('dot' if g else ('flat','smile','flat')[j%3]),g=('clasp','fists','fold')[j%3] if not g else ('gasp','cheeks','clasp')[j%3],tilt=2*w)
def _cast(c):
    fl(c,P_([(-300,0),(-300,-560),(-250,-560),(-250,-610),(-190,-610),(-190,-560),(-130,-560),(-130,-610),(-70,-610),(-70,-560),(-10,-560),(-10,-610),(50,-610),(50,-560),(110,-560),(110,-610),(170,-610),(170,-560),(230,-560),(230,-610),(300,-610),(300,0)]),'9AA0BC',11)
    for a in(-360,300):fl(c,P_([(a-50,0),(a-50,-760),(a-62,-760),(a-62,-830),(a-28,-830),(a-28,-790),(a+12,-790),(a+12,-830),(a+48,-830),(a+48,-790),(a+88,-790),(a+88,-830),(a+122,-830),(a+122,-760),(a+110,-760),(a+110,0)]),'AAB0CC',11);fl(c,P_([(a-70,-830),(a+30,-1030),(a+130,-830)]),'D8443A',10);fl(c,rr(a+6,-640,a+54,-540,24),'3A2A5A',8)
    fl(c,P_([(-100,0),(-100,-220),(-70,-290),(0,-320),(70,-290),(100,-220),(100,0)]),'5A3A3A',10);[c.drawLine(-100+40*j,-6,-100+40*j,-270,skia.Paint(AntiAlias=True,Color=C(LN_,.5),StrokeWidth=6)) for j in range(1,5)];r_=np.random.default_rng(4);[fl(c,rr(a_,b_,a_+54,b_+24,4),'8A90AE',5) for a_,b_ in zip(r_.uniform(-280,220,14),r_.uniform(-520,-60,14)) if not(-130<a_<100 and b_>-340)]
def castle(c,x,y,k,r=0,split=0.):   # painted plywood, taller than a house.  leans by r; split puts a half down on each side
    if not split:c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);_cast(c);c.restore();return
    for q in(-1,1):c.save();c.translate(x+q*split*215,y-40*split);c.rotate(q*split*82);c.scale(k,k);c.clipRect(skia.Rect(-470,-1100,0,60) if q<0 else skia.Rect(0,-1100,470,60));_cast(c);z=P_([(0,60),(-14*q,-120),(10*q,-260),(-16*q,-420),(0,-620)],0);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=14));c.restore()
def beasth(c,P,t,sad=1):   # the head Oz made himself
    o=P.P(P.hd);k=P.a['R']*P.k/100.;c.save();c.translate(o.x(),o.y());c.rotate(P.tilt);c.scale(k,k)
    for q in(-1,1):fl(c,smp([(q*84,-90),(q*130,-130),(q*168,-196),(q*130,-176),(q*64,-130)],1),'F4E6C4',8);fl(c,smp([(q*100,-60),(q*200,-50),(q*218,-4),(q*150,16),(q*100,-10)],1),'9A6A4A',8)
    fl(c,smp([(-118,-60),(-96,-136),(0,-158),(96,-136),(118,-60),(112,40),(70,128),(0,146),(-70,128),(-112,40)],1),'B8805A',10);fl(c,smp([(-20,-154),(-50,-210),(-10,-186),(6,-226),(26,-184),(60,-204),(30,-150)],1,.5),'5A3A2A',7);fl(c,smp([(-84,70),(-60,36),(0,26),(60,36),(84,70),(64,122),(0,136),(-64,122)],1),'F0B0A0',8);[c.drawOval(skia.Rect(q*30-9,66,q*30+9,90),skia.Paint(AntiAlias=True,Color=C(LN_))) for q in(-1,1)]
    for q in(-1,1):fl(c,(lambda z:(z.addOval(skia.Rect(q*46-30,-56,q*46+30,10)),z)[1])(skia.Path()),'FFFFFF',7);c.drawCircle(q*46+4,-10,11,skia.Paint(AntiAlias=True,Color=C(LN_)));c.drawLine(q*20,-78+(0 if sad else 10),q*78,-60-(0 if sad else 22),skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=11,StrokeCap=skia.Paint.kRound_Cap))
    z=skia.Path();z.moveTo(-36,116);z.quadTo(0,96,36,116);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=8,StrokeCap=skia.Paint.kRound_Cap));c.restore()
def tail_(c,P,t):a=P.P(V(.10,.36));k=P.k/1000;z=smp([(a.x(),a.y()),(a.x()+150*k,a.y()+120*k),(a.x()+290*k,a.y()+90*k+20*math.sin(t*4)),(a.x()+380*k,a.y()-20*k+30*math.sin(t*4))],0);[c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(q),Style=skia.Paint.kStroke_Style,StrokeWidth=w*k,StrokeCap=skia.Paint.kRound_Cap)) for q,w in((LN_,64),('9A6A4A',46))]
def card(c,P,sw=None,t=0,hl=1):   # cardboard armour, and a wooden sword if he is holding one
    o=lambda x,y:(lambda q:(q.x(),q.y()))(P.P(P.tr(V(P.barrel(x,0,.112)[0],y))));fl(c,P_([o(-.95,.655),o(.95,.655),o(1.05,.44),o(.5,.38),o(0,.34),o(-.5,.38),o(-1.05,.44)]),'C8CEDC',P.lw*1.1);a,b=o(0,.62),o(0,.42);c.drawLine(*a,*b,skia.Paint(AntiAlias=True,Color=C('D8443A'),StrokeWidth=P.k*.028));a,b=o(-.5,.55),o(.5,.55);c.drawLine(*a,*b,skia.Paint(AntiAlias=True,Color=C('D8443A'),StrokeWidth=P.k*.028))
    if hl:h=lambda x,y:(lambda q:(q.x(),q.y()))(P.P(P.h(x,y)));fl(c,smp([h(-1.10,.05),h(-1.14,.7),h(-.6,1.18),h(0,1.28),h(.6,1.18),h(1.14,.7),h(1.10,.05),h(.94,.34),h(0,.42),h(-.94,.34)],1,.9),'C8CEDC',P.lw*1.2);fl(c,smp([h(-.1,1.22),h(-.26,1.72),h(.1,1.98),h(.42,1.74),h(.16,1.22)],1),'D8343E',P.lw)
    if sw:q,r,f=sw;p=P.P(V(*q));k=P.k/1000;c.save();c.translate(p.x(),p.y());c.rotate(r);c.scale(k,k);fl(c,P_([(-20,0),(20,0),(18,-330),(0,-380),(-18,-330)]),'D8B87A',8);fl(c,rr(-80,-8,80,20,8),'A8703A',8);fl(c,rr(-14,16,14,90,6),'7A4A2A',7);c.restore();P.hand(V(*q),(0,1),'grip',f,1.05)
def limo(c,x,y,k,t=0):   # the nose at x; it goes on for a very long time to the right
    c.save();c.translate(x,y);c.scale(k,k);L=5200;fl(c,smp([(0,-120),(20,-210),(200,-240),(520,-250),(700,-400),(L-700,-400),(L-420,-250),(L,-220),(L,-60),(0,-60)],1,0),'3A2A5A',11);fl(c,smp([(620,-250),(760,-370),(L-760,-370),(L-520,-250)],1,0),'8AC8E8',8);[c.drawRect(skia.Rect(980+420*j,-376,1006+420*j,-246),skia.Paint(Color=C('3A2A5A'))) for j in range(9)]
    c.drawRoundRect(skia.Rect(60,-196,L-60,-176),10,10,skia.Paint(AntiAlias=True,Color=C('8A7AC0',.8)));fl(c,rr(-10,-170,60,-120,10),'FFF2B0',7);fl(c,rr(-34,-110,120,-70,10),'C8D0E0',7)
    for wx in [300]+[900+900*j for j in range(5)]:
        for r,cc in((96,'2A2440'),(52,'C8D0E0'),(18,'3A3454')):z=skia.Path();z.addCircle(wx,-60,r);fl(c,z,cc,9)
    c.restore()
def plan(c,t,d):c.translate(960,540);c.rotate(-2);fl(c,rr(-620,-440,620,440,10),'3A6AA8',11);[c.drawLine(-600+60*j,-430,-600+60*j,430,skia.Paint(Color=C('FFFFFF',.14),StrokeWidth=3)) for j in range(21)];[c.drawLine(-610,-420+60*j,610,-420+60*j,skia.Paint(Color=C('FFFFFF',.14),StrokeWidth=3)) for j in range(15)];chalk(c,'CAR PARK 2',0,-320,110,'FFFFFF',1);chalk(c,'(for when Car Park 1 is full)',0,-240,52,'F6D46A',1);[(c.drawLine(-520+130*j,-160,-520+130*j,40,skia.Paint(AntiAlias=True,Color=C('FFFFFF'),StrokeWidth=7)),c.drawLine(-520+130*j,160,-520+130*j,360,skia.Paint(AntiAlias=True,Color=C('FFFFFF'),StrokeWidth=7))) for j in range(9)];n=int(min(8,t/.09));[fl(c,rr(-500+130*j,-130,-410+130*j,20,16),('D8443A','F4F0E8','E8B03A','4E9A5E')[j%4],6) for j in range(n)];[fl(c,rr(-500+130*j,190,-410+130*j,340,16),('E8B03A','4E9A5E','D8443A','F4F0E8')[j%4],6) for j in range(int(max(0,min(8,(t-.7)/.09))))]
def envel(c,x,y,k,r=0):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fl(c,rr(-200,-130,200,130,8),'FFFBF0',9);c.drawPath(P_([(-196,-126),(0,30),(196,-126)],0),skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=7));z=skia.Path();z.addCircle(0,26,36);fl(c,z,'6A2A6E',7);F=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),40);c.drawString('C',-F.measureText('C')/2,40,F,skia.Paint(AntiAlias=True,Color=C('F2C14E')));c.restore()
def key_(c,x,y,k,r=0):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);z=skia.Path();z.addOval(skia.Rect(-210,-90,-30,90));z.addOval(skia.Rect(-164,-44,-76,44));z.setFillType(skia.PathFillType.kEvenOdd);fl(c,rr(-40,-22,230,22,8),'E0A52E',9);fl(c,rr(150,10,186,86,6),'E0A52E',8);fl(c,rr(200,10,232,66,6),'E0A52E',8);fl(c,z,'E0A52E',9);fl(c,rr(-34,-36,0,36,6),'C88A1E',7);c.drawLine(10,-9,140,-9,skia.Paint(AntiAlias=True,Color=C('FFF0B0',.9),StrokeWidth=7));c.restore()
def holein(out,b=10):   # from inside the hole: dark, and a bright way out
    q=('hole',id(out))
    if q not in _i:
        m=cv2.GaussianBlur(out,(0,0),b);e=((_x-1180)/520)**2+((_y-500)/(360+30*np.sin(_x/90)))**2;a=np.clip((1.12-e)/.16,0,1)[...,None];dk=np.float32([34,18,30])*(.6+.4*np.clip(1.9-e,0,1))[...,None];n=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(H,W)).astype(np.float32),(0,0),9)[...,None]*90;m=m*a+(dk+n*.5).clip(4,80)*(1-a);S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);[c.drawPath(smp([(x0,-20),(x0+40,120+h*.5),(x0+10,h)],0),skia.Paint(AntiAlias=True,Color=C('5A3A2A'),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)) for x0,h,w in((240,260,22),(480,180,14),(820,220,18),(1200,120,16),(1560,250,22),(1760,190,14))];l=lay(S);k=l[...,3:]/255;_i[q]=m*(1-k)+l[...,:3]
    return _i[q].copy()
WSIT=lambda cams,key,P,x,H_,*K,z=.60,y=-.34,**k:(lambda s,t,i,d:(lambda X,Y,q:A(P,X,Y,H_*q,*K,**k)(s,t,i,d))(*proj(x,y,z,**cams[key])))
def stone_open(s,t,a,glow=1.,tinn=1,key='HS'):   # the first stone, swinging on a hinge nobody knew it had.  a in degrees
    bg=s.bg0;cm=K3[key];x0,y0,y1,z0,z1=-2.15,-1.22,.02,.54,1.56;M=np.vstack([s.M,[0,0,1]]);Q=lambda P:np.float32([[float(v) for v in (M@np.r_[proj(*p,**cm)[:2],1.])[:2]] for p in P]);A0=Q([(x0,y0,z1),(x0,y1,z1),(x0,y1,z0),(x0,y0,z0)]);r=math.radians(a);e=(x0+(y1-y0)*math.sin(r),y0+(y1-y0)*math.cos(r));A1=Q([(x0,y0,z1),(e[0],e[1],z1),(e[0],e[1],z0),(x0,y0,z0)]);src=s.im.copy()
    k=np.zeros((H,W),np.float32);cv2.fillPoly(k,[A0.round().astype(np.int32)],1.,cv2.LINE_AA);k=k[...,None];s.im=s.im*(1-k)+np.float32([30,16,26])*k;c_=A0.mean(0);q_=(A0[2][1]-A0[1][1])/470.;g=np.exp(-(((_x-c_[0])/(260*q_))**2+((_y-c_[1]-60*q_)/(200*q_))**2))[...,None]*glow*min(1,a/40);s.im=s.im+np.float32([60,150,220])*g*k*.9
    if tinn:s2=s.M;s.M=np.float32([[1,0,0],[0,1,0]]);s.prop(lambda c:tin(c,c_[0]+10,A0[2][1]-26,.62*(A0[2][1]-A0[1][1])/420,0));s.M=s2
    LN1=lambda A:(lambda S:(S.getCanvas().clear(0),S.getCanvas().drawPath(P_([tuple(map(float,q)) for q in A]),skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=6,StrokeJoin=skia.Paint.kRound_Join)),lay(S))[2])(skia.Surface(W,H));l=LN1(A0);al=l[...,3:]/255;s.im=s.im*(1-al)+l[...,:3];H_=cv2.getPerspectiveTransform(A0,A1);w=cv2.warpPerspective(src,H_,(W,H));m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[A1.round().astype(np.int32)],1.,cv2.LINE_AA);m=m[...,None];s.im=s.im*(1-m)+w*(1-.35*min(1,a/80))*m
    l=LN1(A1);al=l[...,3:]/255;s.im=s.im*(1-al)+l[...,:3]
def tin(c,x,y,k,open_=0):   # a very old tin.  foot at (x,y)
    c.save();c.translate(x,y);c.scale(k,k);fl(c,rr(-190,-200,190,0,16),'7A8AA0',10);c.drawRect(skia.Rect(100,-196,186,-4),skia.Paint(Color=C('3A1440',.25)));[c.drawOval(skia.Rect(a,b,a+w,b+w*.6),skia.Paint(AntiAlias=True,Color=C('B8703E',.8))) for a,b,w in((-170,-40,50),(60,-60,70),(-60,-170,40),(120,-170,46))];pear(c,0,-92,.62,0,0,7)
    if open_:c.save();c.translate(-190,-200);c.rotate(-128);fl(c,rr(0,-34,300,0,10),'8A9AB0',9);c.restore()
    else:fl(c,rr(-204,-236,204,-188,12),'8A9AB0',10)
    c.restore()
def cbox(c,x,y,k,t=0):   # everything she owns, apparently
    c.save();c.translate(x,y);c.scale(k,k);[fl(c,smp([(60,-180),(60+u,-260+v),(70+u*1.4,-330+v),(80+u*.4,-250)],1),'5AA84E',7) for u,v in((-50,20),(0,-20),(50,10),(86,60))];fl(c,rr(30,-190,110,-120,6),'D8743E',7);fl(c,smp([(-130,-130),(-140,-220),(-80,-268),(-10,-220),(-20,-130)],1),'C8D0E0',8);fl(c,smp([(-20,-190),(34,-230),(40,-214),(-16,-160)],1),'C8D0E0',7);z=skia.Path();z.moveTo(-116,-240);z.cubicTo(-120,-320,-30,-320,-36,-236);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=20));c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('3A3454'),Style=skia.Paint.kStroke_Style,StrokeWidth=9));fl(c,P_([(-180,-140),(180,-140),(160,40),(-160,40)]),'C8965A',10);fl(c,P_([(-180,-140),(-214,-84),(-150,-70),(-120,-140)]),'B8864A',8);fl(c,P_([(180,-140),(214,-84),(150,-70),(120,-140)]),'B8864A',8);c.drawLine(0,-136,0,36,skia.Paint(AntiAlias=True,Color=C('A8743E'),StrokeWidth=14));c.restore()
def train(c,t,d):
    for y in(900,940):c.drawLine(-50,y,2000,y,skia.Paint(Color=C('5A5468'),StrokeWidth=12))
    X=2100-2600*min(1,t/(.75*d))**.8;[(fl(c,rr(X+j*760,420,X+j*760+720,860,40),('3E6AB0','4A7AC0')[j%2],11),[fl(c,rr(X+j*760+60+150*k,490,X+j*760+170+150*k,640,16),'FFF0B0',8) for k in range(4)],c.drawRect(skia.Rect(X+j*760+6,700,X+j*760+714,726),skia.Paint(Color=C('F6D46A'))),[fl(c,(lambda z:(z.addCircle(X+j*760+w_,880,50),z)[1])(skia.Path()),'2A2440',9) for w_ in(140,580)]) for j in range(5)]
def clockf(c,h,m,x=960,y=540,k=1.):   # a school clock
    c.save();c.translate(x,y);c.scale(k,k);O=lambda r:(lambda z:(z.addCircle(0,0,r),z)[1])(skia.Path());fl(c,O(380),'7A2E3A',14);fl(c,O(330),'FBF6E8',8);P=lambda w:skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)
    [c.drawLine((262 if j%3==0 else 285)*math.sin(j*math.pi/6),-(262 if j%3==0 else 285)*math.cos(j*math.pi/6),310*math.sin(j*math.pi/6),-310*math.cos(j*math.pi/6),P(18 if j%3==0 else 10)) for j in range(12)];a=2*math.pi*(h+m/60)/12;c.drawLine(0,0,165*math.sin(a),-165*math.cos(a),P(28));a=2*math.pi*m/60;c.drawLine(0,0,250*math.sin(a),-250*math.cos(a),P(18));c.drawCircle(0,0,20,skia.Paint(AntiAlias=True,Color=C('D8343E')));c.restore()
def HAO(b=0):   # the whole hall, with the stone open at the end of the coats
    q=('hao',b)
    if q not in _i:s=Scn(s3('HA'),None);s.bg0=s3('HA');stone_open(s,0,74,1.,0,'HA');m=s.im.clip(0,255);_i[q]=cv2.GaussianBlur(m,(0,0),b) if b else m
    return _i[q].copy()
def HSO(b=0,tinn=1,a=80):   # the hall with the stone standing open
    q=('hso',b,tinn,a)
    if q not in _i:s=Scn(s3('HS'),None);s.bg0=s3('HS') if not hasattr(s,'bg0') else s.bg0;stone_open(s,0,a,1.,tinn);m=s.im.clip(0,255);_i[q]=cv2.GaussianBlur(m,(0,0),b) if b else m
    return _i[q].copy()
def boxfx(t,d):return lambda c,P:(lambda o:(cbox(c,o.x(),o.y()+.03*P.k,1.0*P.k/1000,t),P.hand(V(-.155,.43),(.4,.9),'grip',1,1.05),P.hand(V(.155,.43),(-.4,.9),'grip',-1,1.05)))(P.P(V(0,.44)))
BOXH=dict(lh=(-.155,.43),rh=(.155,.43),lk='grip',rk='grip')
def docu(c,t=0,w=1):   # one old page that gives a whole school away.  1100 x 1500, its middle at 0,0
    fl(c,P_([(-520,-690),(-180,-704),(210,-690),(516,-700),(528,-200),(512,320),(524,690),(140,704),(-260,690),(-516,698),(-506,140),(-526,-300)]),'EBD9A8',11);F=skia.Font(skia.Typeface('Inter',skia.FontStyle.BoldItalic()),74);p=skia.Paint(AntiAlias=True,Color=C('3A2A5A'));[c.drawString(s,-F.measureText(s)/2,y,F,p) for s,y in(('This school belongs',-480),('to anybody',-380),('who wants to learn',-280),('something.',-180),('For ever.',-20))]
    F=skia.Font(skia.Typeface('Inter',skia.FontStyle.BoldItalic()),150);c.drawString('Inku',-300,400,F,p);c.drawPath(smp([(-320,440),(-100,462),(60,436)],0),skia.Paint(AntiAlias=True,Color=C('3A2A5A'),Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeCap=skia.Paint.kRound_Cap));pear(c,230,350,1.25,0,8,9);[c.drawOval(skia.Rect(a,b,a+q,b+q*.7),skia.Paint(AntiAlias=True,Color=C('B8924A',.35))) for a,b,q in((-470,-660,150),(330,540,130),(-440,520,90))]
def holef(m,b=8):   # looking out of the hole, when what is outside is moving
    q='holef'
    if q not in _i:z=np.zeros((H,W,3),np.float32);a=holein(z+255.,1.);_i[q]=(holein(z,1.),)
    dk=_i[q][0];e=((_x-1180)/520)**2+((_y-500)/(360+30*np.sin(_x/90)))**2;a=np.clip((1.12-e)/.16,0,1)[...,None];return cv2.GaussianBlur(m,(0,0),b)*a+dk*(1-a)+0
def schair(c,x,y,k,r=0):   # a little wooden school chair, seen from the back, with a name scratched in it
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);[fl(c,rr(a,-230,a+26,0,6),'8A5A36',8) for a in(-150,124)];fl(c,P_([(-170,-262),(170,-262),(196,-220),(-196,-220)]),'D2A062',9);[fl(c,rr(a,-560,a+28,-240,8),'A8703E',8) for a in(-164,136)];fl(c,smp([(-182,-540),(-170,-590),(0,-604),(170,-590),(182,-540),(176,-410),(0,-398),(-176,-410)],1,.9),'D2A062',10);c.drawLine(-150,-566,150,-566,skia.Paint(AntiAlias=True,Color=C('FFE8C0',.7),StrokeWidth=8,StrokeCap=skia.Paint.kRound_Cap))
    L=dict(I=[[(0,0),(0,90)]],N=[[(0,90),(0,0),(52,90),(52,0)]],K=[[(0,0),(0,90)],[(50,0),(2,46),(54,90)]],U=[[(0,0),(0,62),(9,84),(27,92),(45,84),(54,62),(54,0)]]);X=-112
    for ch in'INKU':
        for p in L[ch]:
            for w,cc in((15,'6A4020'),(6,'3A2010')):c.drawPath(P_([(X+a,-546+b) for a,b in p],0),skia.Paint(AntiAlias=True,Color=C(cc),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
        X+=34 if ch=='I' else 74
    c.restore()
def knees(c,x,y,k):   # sat in a hole, arms round his knees
    c.save();c.translate(x,y);c.scale(k,k);[fl(c,smp([(q*40-90,300),(q*70-96,-20),(q*80-40,-110),(q*80+40,-110),(q*70+96,-20),(q*40+90,300)],1,.9),'2E2450',11) for q in(-1,1)];[fl(c,smp([(q*250,120),(q*236,-20),(q*150,-60),(0,-10),(-q*50,10),(-q*46,70),(0,86),(q*130,60)],1,.9),'C81E3C',11) for q in(1,-1)];fl(c,smp([(-20,20),(40,8),(92,30),(86,74),(20,84),(-24,62)],1),'F6EEF8',9);[c.drawLine(18+22*j,26,14+22*j,62,skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=6,StrokeCap=skia.Paint.kRound_Cap)) for j in range(1,3)];c.restore()
def upside(bg,cam_,*acts,**k):   # somebody hanging into the picture the wrong way up
    f=ST(bg[::-1,::-1].copy(),cam_,*acts,**k);return lambda t,i,d:f(t,i,d)[::-1,::-1].copy()
def leaves(c,P):
    for a,b,r,q in((-.55,.95,20,'5AA84E'),(.2,1.14,-30,'E8A83A'),(.72,.72,50,'5AA84E'),(-.1,.82,10,'8AB84A')):o=P.P(P.h(a,b));k=P.k/1000;c.save();c.translate(o.x(),o.y());c.rotate(r);c.scale(k,k);fl(c,smp([(-44,0),(0,-22),(46,0),(0,22)],1),q,7);c.drawLine(-40,0,40,0,skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=4));c.restore()
def camera_(c,x,y,k,r=0):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);O=lambda a,b,z_:(lambda z:(z.addCircle(a,b,z_),z)[1])(skia.Path());fl(c,rr(-50,-150,60,-90,12),'3A3454',8);fl(c,rr(-170,-110,170,110,26),'3A3454',10);c.drawRect(skia.Rect(-165,-40,165,50),skia.Paint(Color=C('5A5478')));fl(c,O(0,10,92),'C8D0E0',9);fl(c,O(0,10,68),'2A2440',8);c.drawCircle(-20,-12,18,skia.Paint(AntiAlias=True,Color=C('8AC8F0')));fl(c,rr(96,-92,146,-62,6),'F6D46A',6);c.restore()
def marks(c,new=0.,glow=0):   # the door post: a thousand years in one place, and then this
    c.drawRect(skia.Rect(444,536,640,560),skia.Paint(Color=C('0A0414')))
    if new>0:y=511;c.drawLine(446,y,446+190*new,y-2*math.sin(new*9),skia.Paint(AntiAlias=True,Color=C('1A1030'),StrokeWidth=6.5,StrokeCap=skia.Paint.kRound_Cap))
def GDOOR(c,t,px,py,r=-8,lid=.6,wob=0,gl=0):   # stood on the suitcase, pencil in his mouth, doing what he has always done
    X,Y=px+40+497,py+352;suitcase(c,X,Y+262,1.3);c.save();c.translate(X,0);c.scale(-1,1);gerald(c,0,Y,600,t,neck=1.05,lid=lid,look=(.6,.1),glasses=gl,turn=.3);c.restore();pencil(c,px,py+wob,1.15,r)
