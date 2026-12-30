"""Special effects and fully drawn shots."""
import comp as M,sys
globals().update({k:v for k,v in vars(M).items() if not k.startswith('__')})
_C={}
def cached(k,f):
    if k not in _C:_C[k]=f()
    return _C[k]
def pt(MM,x,y,W,H):return MM[0,0]*x*W+MM[0,1]*y*H+MM[0,2],MM[1,0]*x*W+MM[1,1]*y*H+MM[1,2]
def poly(o,p,c,a=1):   # clean filled shape
    H,W=o.shape[:2];p=np.float32(p);x0,y0=np.floor(p.min(0)).astype(int)-1;x1,y1=np.ceil(p.max(0)).astype(int)+2;x0,y0=max(0,x0),max(0,y0);x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0:return o
    m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(m,[((p-[x0,y0])*16).astype(np.int32)],255,cv2.LINE_AA,4);m=(m.astype(np.float32)/255*a)[...,None];o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-m)+rgb(c)*m;return o
def ipoly(o,p,c,ink='241A38',w=3):
    o=poly(o,p,c);cv2.polylines(o,[(np.float32(p)*16).astype(np.int32)],True,tuple(float(v) for v in rgb(ink)),max(1,int(w)),cv2.LINE_AA,4);return o
@fx
def smash(o,t,n,q,W,H,MM):   # a ball goes through the window
    u=W/1920;t0=1.38;x0,y0=pt(MM,.54,.27,W,H);d=t-t0
    if t<t0:
        g=max(0,(t-1.12)/(t0-1.12))
        if g>0:x=-.05*W+(x0+.05*W)*g;y=.75*H+(y0-.75*H)*g-math.sin(math.pi*g)*.05*H;r=(150-104*g)*u;cv2.circle(o,(int(x),int(y)),int(r+5*u),tuple(float(v) for v in rgb('241A38')),-1,cv2.LINE_AA);cv2.circle(o,(int(x),int(y)),int(r),tuple(float(v) for v in rgb('E2574C')),-1,cv2.LINE_AA);cv2.ellipse(o,(int(x-r*.3),int(y-r*.35)),(int(r*.34),int(r*.2)),-35,0,360,tuple(float(v) for v in rgb('FFB0A0')),-1,cv2.LINE_AA)
        # until then the glass is whole
        return o
    r=np.random.default_rng(5)
    for i in range(34):
        a=r.uniform(0,6.283);v=r.uniform(250,900)*u;x=x0+math.cos(a)*v*d;y=y0+math.sin(a)*v*d*.7+900*u*d*d;s=r.uniform(8,34)*u;b=a+d*r.uniform(-9,9)
        if y<H*1.05 and d<1.4:o=ipoly(o,[(x+s*math.cos(b+z)*k,y+s*math.sin(b+z)*k) for z,k in((0,1),(2.0,.7),(3.6,1.05))],'E4F8FF' if i%3 else '9ADCF6','4A7AB0',2*u)
    return impact(o,t,t0,W,H,.54,.27)
def smash_back(o,t,n,q,W,H,MM):
    if t<1.38:o[:]=warp(cached('b04w',lambda:plate('b04w',W,H)[0]),MM,W,H)
    return o
smash.back=smash_back
def line(o,a,b,c,w,ink=None):
    W=o.shape[1]
    if ink:o=line(o,a,b,ink,w+6*W/1920)
    cv2.line(o,(int(a[0]*16),int(a[1]*16)),(int(b[0]*16),int(b[1]*16)),tuple(float(v) for v in rgb(c)),max(1,int(w)),cv2.LINE_AA,4);return o
@fx
def growlines(o,t,n,q,W,H,MM):
    for g in q['gl']:
        d=t-g
        if 0<=d<.45:
            r=np.random.default_rng(int(g*10))
            for i in range(12):
                x=(.5+(i-5.5)*.036+r.uniform(-.01,.01))*W
                if abs(i-5.5)<2.5:continue
                e=ease(d/.4);y0=H*(1.0-.75*e+r.uniform(-.08,.08));l=H*.22*(1-e)+4;o=line(o,(x,y0),(x,y0+l),'FFF2C8',5*W/1920)
            o=dust(o,t,g,.5*W,.93*H,.7,W,7,1.0,.4,.9,int(g*7))
    return o
@fx
def tallest(o,t,n,q,W,H,MM):   # the tallest man there ever was, as a chalk shape
    return o
def tallest_back(o,t,n,q,W,H,MM):
    a=ease((t-.3)/.4)
    if a<=0:return o
    im=cached('tall',lambda:silh(W));x,y=pt(MM,.335,.955,W,H);h=q.get('th',.80)*H*MM[0,0];return put(o,im,x,y-h/2,h/im.shape[0],0,a*.92)
tallest.back=tallest_back
def silh(W):   # suit, glasses, very long legs (our own drawing)
    S=1000;m=np.zeros((S,420),np.uint8);P=lambda *p:np.int32(p)
    cv2.ellipse(m,(210,62),(36,48),0,0,360,255,-1,cv2.LINE_AA);cv2.fillPoly(m,[P((192,96),(228,96),(230,140),(190,140))],255,cv2.LINE_AA);cv2.fillPoly(m,[P((190,132),(230,132),(296,156),(304,200),(286,520),(134,520),(116,200),(124,156))],255,cv2.LINE_AA)
    cv2.fillPoly(m,[P((124,156),(100,190),(84,380),(80,520),(106,530),(118,390),(140,230))],255,cv2.LINE_AA);cv2.fillPoly(m,[P((296,156),(320,190),(336,380),(340,520),(314,530),(302,390),(280,230))],255,cv2.LINE_AA);cv2.fillPoly(m,[P((140,510),(280,510),(284,970),(224,970),(212,600),(196,970),(136,970))],255,cv2.LINE_AA);cv2.ellipse(m,(160,978),(44,18),0,0,360,255,-1);cv2.ellipse(m,(260,978),(44,18),0,0,360,255,-1)
    c=np.zeros((S,420,3),np.float32)+rgb('8E86C0');big=cv2.dilate(m,np.ones((9,9)));e=(cv2.subtract(big,cv2.erode(m,np.ones((3,3)))).astype(np.float32)/255)[...,None];c=c*(1-e)+rgb('FFFFFF')*e;a=big.astype(np.float32)/255;return np.dstack([c*a[...,None],a])
@fx
def videopage(o,t,n,q,W,H,MM):   # a made-up video page round the picture, before he points at you
    if t<4.05:
        k=ease(t/.25);c=rgb('F4F0FA');u=W/1920;b=np.zeros((H,W,3),np.float32)+c;w,h=int(W*.80),int(H*.80);x=(W-w)//2;y=int(H*.05);b[y:y+h,x:x+w]=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA);cv2.rectangle(b,(x,y),(x+w,y+h),tuple(float(v) for v in rgb('241A38')),max(2,int(5*u)))
        f=min(1,.30+t*.05);yb=y+h+int(22*u);cv2.line(b,(x,yb),(x+w,yb),tuple(float(v) for v in rgb('C8C0DC')),int(10*u));cv2.line(b,(x,yb),(int(x+w*f),yb),tuple(float(v) for v in rgb('E8503E')),int(10*u));cv2.circle(b,(int(x+w*f),yb),int(13*u),tuple(float(v) for v in rgb('E8503E')),-1,cv2.LINE_AA)
        done=t>2.55;p=1-.12*math.exp(-((t-2.55)/.07)**2);bw,bh=int(330*u*p),int(76*u*p);cx,cy=x+w-int(170*u),yb+int(68*u);im=np.zeros((bh*2,bw*2),np.uint8);r=bh;cv2.rectangle(im,(r,0),(bw*2-r,bh*2),255,-1);cv2.circle(im,(r,r),r-1,255,-1,cv2.LINE_AA);cv2.circle(im,(bw*2-r-1,r),r-1,255,-1,cv2.LINE_AA);m=cv2.resize(im,(bw,bh),interpolation=cv2.INTER_AREA).astype(np.float32)/255;b=put(b,np.dstack([(rgb('8A82A8') if done else rgb('E8503E'))*m[...,None],m]),cx,cy);b=put(b,text('Subscribed' if done else 'Subscribe',36*u,'FFFFFF','FFFFFF',0),cx,cy);b=put(b,text('What if you grew an inch every time you lied?',38*u,'241A38','241A38',0),x+470*u,cy)
        return b
    return speed(o,t,W,H,.5,.45,.7) if t<4.4 else o
@fx
def tyres(o,t,n,q,W,H,MM):return dust(o,t,1.0,.66*W,.90*H,.8,W,8,1.1,.3,1.0,2)
def star(o,x,y,r,c='FFFFFF',a=1):
    for b,k in((0,1),(math.pi/4,.45)):
        p=[(x+r*k*(1 if i%2==0 else .10)*math.cos(b+i*math.pi/4),y+r*k*(1 if i%2==0 else .10)*math.sin(b+i*math.pi/4)) for i in range(8)];o=poly(o,p,c,a)
    return o
@fx
def glint(o,t,n,q,W,H,MM):
    d=t-.62;return star(o,.515*W,.36*H,90*W/1920*math.sin(math.pi*d/.4)) if 0<d<.4 else o
@fx
def drips(o,t,n,q,W,H,MM):
    u=W/1920
    for i,(x,y1,p) in enumerate(((.20,.80,.0),(.37,.86,.35),(.62,.80,.6),(.80,.86,.2))):
        f=((t*1.25+p)%1);y=(f*f*y1);X,Y=pt(MM,x,y,W,H)
        if f<.93:cv2.ellipse(o,(int(X),int(Y)),(int(6*u),int(15*u)),0,0,360,tuple(float(v) for v in rgb('BFEFFF')),-1,cv2.LINE_AA)
        else:
            for s_ in(-1,1):cv2.ellipse(o,(int(X+s_*18*u),int(Y-10*u)),(int(6*u),int(6*u)),0,0,360,tuple(float(v) for v in rgb('BFEFFF')),-1,cv2.LINE_AA)
    return o
from giants import GV,heli
import giants
@fx
def ruler(o,t,n,q,W,H,MM):   # measuring line beside him
    v=GV(q,t,W,H);u=W/1920;k=ease((t-.15)/.9);x,y0,s=v(.52,.0);_,y1,_=v(.52,1.78*k);o=line(o,(x,y0),(x,y1),'FFFFFF',6*u,'241A38')
    for i in range(int(17.8*k)+1):
        _,y,_=v(0,i*.1);w=(34 if i%5==0 else 18)*u;o=line(o,(x-w,y),(x,y),'FFFFFF',5*u,'241A38')
    if k>.02:o=put(o,text(f'{int(3417*k):,} ft',112*u,'FFD75E' if k>=1 else 'FFFFFF'),x+330*u,max(y1+30*u,90*u),1+(.18*math.exp(-(t-1.05)*9) if t>1.05 else 0))
    return o
@fx
def tower(o,t,n,q,W,H,MM):   # the tallest building there is, as a plain stepped needle
    v=GV(q,t,W,H);u=W/1920;k=ease((t-.1)/.7);x,yb,s=v(.86,.02);h=1.365*s;y=lambda f:yb+(1-k)*h*1.05-f*h;X=lambda f:x+f*s
    P=[];st=[(.150,0),(.150,.16),(.125,.16),(.125,.30),(.105,.30),(.105,.44),(.082,.44),(.082,.56),(.060,.56),(.060,.68),(.040,.68),(.040,.78),(.022,.78),(.018,.90),(.004,1)]
    L=[(X(-a),y(b)) for a,b in st];R=[(X(a*.92),y(b*.985 if b<1 else 1)) for a,b in reversed(st)];o=ipoly(o,L+R,'B8A8D8','241A38',5*u);o=poly(o,[(X(.02),y(0))]+[(X(a*.92),y(b*.985 if b<1 else 1)) for a,b in st]+[(X(.0),y(1))],'7A5EA0',.8)
    for i in range(34):
        f=.02+i*.026;w=next(a for a,b in st if b>=f)*.9;o=line(o,(X(-w),y(f)),(X(w*.85),y(f)),'5A3E86',1.5*u)
    d=t-1.2
    if d>0:
        g=ease(d/.35);_,yc,_=v(0,1.365);a=v(.86,0)[0];b=v(.05,0)[0]
        for i in range(int(14*g)):o=line(o,(a-(a-b)*i/14,yc),(a-(a-b)*(i+.55)/14,yc),'FFD75E',7*u,'241A38')
        o=put(o,text('2,717 ft',84*u,'FFFFFF'),a+20*u+(0),yc-70*u,.6+.4*g+.15*math.exp(-d*9))
    return giants.sea(o,v,.05,t,W,H,('E88A7A','A85A94','5A3A86'),1,.96)
@fx
def flies(o,t,n,q,W,H,MM):
    v=GV(q,t,W,H);far=t<1.9;u=W/1920
    for i,(x,z,a,sp) in enumerate(((.30,1.60,.10,2.6),(-.34,1.68,.12,2.2),(.02,1.90,.16,1.9),(-.30,1.34,.08,2.9))):
        X,Y,s=v(x+(a if i else a*.35)*math.sin(t*sp*(1 if far else .45)+i*2),z+.03*math.sin(t*(3 if far else 1.6)+i));k=s/W
        o=heli(o,X,Y,(.62 if i else .85)*(k*.62 if far else k*1.15),t+i,W,1 if math.cos(t*sp*(1 if far else .45)+i*2)>0 else -1,c2=('F2C14E','E2574C','F2C14E','6AB0E0')[i])
    return o
@fx
def stars(o,t,n,q,W,H,MM):
    for i,(x,y,t0) in enumerate(((.18,.30,.32),(.82,.26,.42),(.74,.62,.55),(.26,.66,.65))):
        d=t-t0
        if 0<d<.5:o=star(o,x*W,y*H,(70-10*i)*W/1920*math.sin(math.pi*d/.5),'FFE9A0')
    return o
def debris(o,t,t0,x,y,W,H,n=40,sp=1.,cs=('8A4A3E','C07A4E','5A2A3E'),seed=1,up=1.,s=1.):   # chunks thrown out, three shades, ink edge
    d=t-t0
    if d<0 or d>2.2:return o
    r=np.random.default_rng(seed);u=W/1920
    for i in range(n):
        a=r.uniform(-math.pi*.95,-.05*math.pi);v=r.uniform(500,1900)*u*sp;X=x+math.cos(a)*v*(1-math.exp(-d*2.2))/2.2*1.6;Y=y+math.sin(a)*v*up*(1-math.exp(-d*2.2))/2.2*1.5+900*u*d*d;z=r.uniform(8,46)*u*s*(1 if i%4 else 1.7);b=r.uniform(0,6)+d*r.uniform(-7,7)
        if Y>H*1.1:continue
        P=[(X+z*k*math.cos(b+g),Y+z*k*math.sin(b+g)) for g,k in((0,1),(1.1,.8),(2.3,1.05),(3.5,.75),(4.8,.95))];o=ipoly(o,P,cs[i%len(cs)],'1B1026',3*u);o=poly(o,[P[2],P[3],P[4],(X,Y)],'2A1430',.45)
    return o
@fx
def burst(o,t,n,q,W,H,MM):   # the stage cannot hold him
    x,y=.62*W,.80*H
    if t>=.62:o=speed(o,t,W,H,.62,.5,.55*max(0,1-(t-.62)/.6),'FFF0D0');o=dust(o,t,.62,x,y,1.5,W,16,2.0,1.0,1.8,4,('F6DCC8','C89AA0','7A4A72'));o=debris(o,t,.62,x,y,W,H,46);o=dust(o,t,.72,x,y+60*W/1920,1.3,W,12,2.6,.5,1.8,9,('F6DCC8','C89AA0','7A4A72'))
    elif t>.26:o=growl(o,t,.26,x,W,H)
    return o
def growl(o,t,g,x,W,H):
    r=np.random.default_rng(3)
    for i in range(10):
        d=((t-g)*3+r.random())%1;X=x+(i-4.5)*46*W/1920*(1 if abs(i-4.5)>1.5 else 3);o=line(o,(X,H*(.86-.6*d)),(X,H*(.98-.6*d)),'FFF2C8',5*W/1920)
    return o
@fx
def roofburst(o,t,n,q,W,H,MM):
    x,y=.5*W,.93*H;o=dust(o,t,.05,x,y,1.9,W,16,2.2,1.0,1.6,3,('FFE0C4','D89A9A','7E4A80'));o=debris(o,t,.05,x,y,W,H,40,1.1,('B0563E','D88A5A','6A3A5E'),3);return dust(o,t,1.05,x,H*.97,1.6,W,14,3.2,.35,1.3,8,('FFE0C4','D89A9A','7E4A80'))
@fx
def cars_(o,t,n,q,W,H,MM):return o
@fx
def roadcrack(o,t,n,q,W,H,MM):
    d=t-.72;u=W/1920
    if d<0:return o
    x0,y0=pt(MM,.40,.86,W,H);r=np.random.default_rng(12);k=1-math.exp(-d*9);n_=11
    for i in range(n_):
        a=math.pi*2*i/n_+r.uniform(-.2,.2);P=[(x0,y0)];L=r.uniform(500,1100)*u*k;x,y=x0,y0
        for j in range(6):b=a+r.uniform(-.5,.5);x+=math.cos(b)*L/6;y+=math.sin(b)*L/6*.30;P.append((x,y))
        A=[(p[0]-(4+14*(1-j/6))*u,p[1]) for j,p in enumerate(P)];B=[(p[0]+(4+14*(1-j/6))*u,p[1]+3*u) for j,p in enumerate(P)];o=poly(o,A+B[::-1],'1C1430');o=poly(o,[(p[0]+6*u,p[1]+4*u) for p in B]+B[::-1],'A89AC0',.5)
    o=debris(o,t,.72,x0,y0,W,H,34,.8,('6A6488','8E86AC','4A4470'),6);o=dust(o,t,.72,x0,y0,1.3,W,14,2.6,.5,1.3,5,('E8D4DC','B498B4','705A8A'))
    return o
@fx
def whisper(o,t,n,q,W,H,MM):
    u=W/1920;r=np.random.default_rng(2)
    if t<1.1:
        for i in range(3):
            p=(t*1.6+i/3)%1;cv2.ellipse(o,(int(.33*W),int(.45*H)),(int((60+260*p)*u),int((50+220*p)*u)),0,130,230,(1.,1.,1.),max(1,int((1-p)*9*u)),cv2.LINE_AA)
        return o
    d=t-1.1
    for i in range(110):
        x0=(r.uniform(0,.30) if i%3 else r.uniform(.72,1))*W;y0=r.uniform(.05,.9)*H;v=r.uniform(200,800)*u*(1 if x0<.5*W else -1);x=x0+v*d;y=y0+r.uniform(-250,50)*u*d+800*u*d*d;s=r.uniform(8,30)*u;b=d*r.uniform(-9,9)+i
        if y<H:o=ipoly(o,[(x+s*math.cos(b+z)*k,y+s*math.sin(b+z)*k) for z,k in((0,1),(2.0,.7),(3.6,1.05))],'F4FBFF' if i%3 else '9ADCF6','4A5AA0',2*u)
    return o
@fx
def zzz(o,t,n,q,W,H,MM):
    for i in range(3):
        p=(t*.45+i/3)%1;o=put(o,text('Z',(60+60*p)*W/1920,'DCE6FF','18224E'),(.60+.09*p+.012*math.sin(p*9))*W,(.36-.26*p)*H,1,.15*math.sin(p*7),min(1,p*5)*(1-ease((p-.75)/.25)))
    return o
@fx
def bigeye(o,t,n,q,W,H,MM):return o
def bigeye_back(o,t,n,q,W,H,MM):   # what is outside her window
    u=W/1920;j=cached('pj',lambda:json.load(open(f'{M.PL}/{n}.json')));P=np.float32(j['win'])*W/M.PW_[n];x0,y0=P.min(0);x1,y1=P.max(0);w,h=x1-x0,y1-y0
    def eye(look,lid):   # drawn big and then fitted in the frame
        S=2;im=np.zeros((int(h*S),int(w*S),3),np.float32)+rgb('E8E4F4');hh,ww=im.shape[:2];c=lambda a:tuple(float(v) for v in rgb(a));cx,cy=ww*.50,hh*.52
        cv2.ellipse(im,(int(ww*1.05),int(hh*.6)),(int(ww*.34),int(hh*1.1)),0,0,360,c('9A8FBC'),-1,cv2.LINE_AA);R=ww*.60
        E=[(cx+R*.80*math.cos(a),cy+R*.44*math.sin(a)*(1 if math.sin(a)>0 else .92)) for a in np.linspace(0,6.283,80)];im=poly(im,E,'FFFFFF');ix,iy=cx+look[0]*ww*.10,cy+look[1]*hh*.10;m=np.zeros((hh,ww),np.uint8);cv2.fillPoly(m,[np.int32(E)],255,cv2.LINE_AA);k=im.copy()
        cv2.circle(k,(int(ix),int(iy)),int(R*.36),c('4A4868'),-1,cv2.LINE_AA);cv2.circle(k,(int(ix),int(iy)),int(R*.33),c('8A88A8'),-1,cv2.LINE_AA);cv2.ellipse(k,(int(ix),int(iy-R*.06)),(int(R*.33),int(R*.26)),0,180,360,c('6A688C'),-1,cv2.LINE_AA);cv2.circle(k,(int(ix),int(iy)),int(R*.19),c('17142A'),-1,cv2.LINE_AA);
        for i in range(26):a=i*math.tau/26;cv2.line(k,(int(ix+R*.21*math.cos(a)),int(iy+R*.21*math.sin(a))),(int(ix+R*.30*math.cos(a)),int(iy+R*.30*math.sin(a))),c('5A587C'),max(1,int(R*.008)),cv2.LINE_AA)
        cv2.circle(k,(int(ix-R*.12),int(iy-R*.15)),int(R*.085),c('FFFFFF'),-1,cv2.LINE_AA);cv2.circle(k,(int(ix+R*.12),int(iy+R*.13)),int(R*.04),c('FFFFFF'),-1,cv2.LINE_AA)
        im=np.where(m[...,None]>127,k,im);ly=cy-R*.44*.92+lid*R*.8;L=[(cx-R*.90,cy-R*.10),(cx-R*.5,ly-R*.02+R*.06),(cx,ly),(cx+R*.5,ly+R*.08),(cx+R*.90,cy-R*.04)]
        T=np.array([(x,y) for x,y in zip(np.interp(np.linspace(0,4,60),range(5),[p[0] for p in L]),np.interp(np.linspace(0,4,60),range(5),[p[1] for p in L]))]);T[:,1]=np.convolve(np.pad(T[:,1],6,'edge'),np.ones(13)/13,'valid')
        im=poly(im,list(map(tuple,T))+[(cx+R*.95,-hh*.1),(cx-R*.95,-hh*.1)],'E8E4F4');cv2.polylines(im,[np.int32(T)],False,c('17142A'),max(2,int(R*.055)),cv2.LINE_AA)
        for g in(.52,.60):cv2.ellipse(im,(int(cx),int(cy+R*.06)),(int(R*.7),int(R*g)),0,35,145,c('B4AACE'),max(1,int(R*.016)),cv2.LINE_AA)
        return cv2.resize(im,(max(2,int(math.ceil(w))),max(2,int(math.ceil(h)))),interpolation=cv2.INTER_AREA)
    t2=t-1.9;look=(0,-.2) if t2<0 else (.0,.75);lid=.04 if not (2.9<t<3.0) else .8;im=eye(look,lid)
    e=1-math.exp(-max(0,t-1.10)*9);cw=w/2*(1-e*.86);yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]].astype(np.float32);fold=.5+.5*np.sin(xx/w*math.pi*(20+22*e));cu=rgb('F2B84A')*(1-fold[...,None])+rgb('C87A4A')*fold[...,None];cu=np.where((fold<.03)[...,None],rgb('6A3A34'),cu);mk=((xx<cw)|(xx>w-cw))[...,None];ed=((abs(xx-cw)<3*u)|(abs(xx-w+cw)<3*u))[...,None];im=np.where(mk,cu,im);im=np.where(ed,rgb('3A1E2E'),im)
    bar=5*u;im=np.where(((abs(xx-w/2)<bar*2.1)|(abs(yy-h/2)<bar*2.1))[...,None]&~mk,rgb('4A3A66'),im);im=np.where(((abs(xx-w/2)<bar*1.5)|(abs(yy-h/2)<bar*1.5))[...,None]&~mk,rgb('F8F2FA'),im)
    F=np.zeros((H,W,4),np.float32);X0,Y0=int(x0),int(y0);F[Y0:Y0+im.shape[0],X0:X0+im.shape[1],:3]=im;F[Y0:Y0+im.shape[0],X0:X0+im.shape[1],3]=1;f=warp(F,MM_plate(q,t,W,H),W,H,cv2.BORDER_CONSTANT);o[:]=o*(1-f[...,3:])+f[...,:3];return o
def MM_plate(q,t,W,H):z=kf(q['zoom'],t)+.004;return zm(1+(z-1)*.72,*q.get('c',(.5,.5)),W,H)
bigeye.back=bigeye_back

@fx
def steps(o,t,n,q,W,H,MM):
    v=GV(q,t,W,H)
    for i in range(1,8):
        X,Y,_=v(-1.5+.45*i+.1,.03);o=dust(o,t,i*.62+.12,X,Y+.06*H,.45,W,7,1.6,.3,.8,i,('FFE8D0','D8A8B0','8A5A8A'))
    return o
@fx
def hudwait(o,t,n,q,W,H,MM):
    if .8<t<2.1:
        k=1+.05*math.sin(t*12);o=put(o,text('?',90*W/1920,'FFD75E'),(64+380)*W/1920,76*W/1920,k)
    return o
@fx
def mapmark(o,t,n,q,W,H,MM):return o
@fx
def tripods(o,t,n,q,W,H,MM):   # television cameras in the crowd
    u=W/1920
    for i,(x,y,s) in enumerate(((.16,.80,1.0),(.42,.88,1.25),(.70,.80,1.0),(.90,.90,1.3))):
        X,Y=pt(MM,x,y,W,H);s*=u*MM[0,0]
        for a in(-46,0,46):o=line(o,(X,Y),(X+a*s,Y+260*s),'3A3A52',9*s,'17142A')
        B=[(X-58*s,Y-66*s),(X+58*s,Y-66*s),(X+58*s,Y+6*s),(X-58*s,Y+6*s)];o=ipoly(o,B,'4A4A66','17142A',5*s);o=ipoly(o,[(X-46*s,Y-92*s),(X+20*s,Y-92*s),(X+20*s,Y-66*s),(X-46*s,Y-66*s)],'6A6A88','17142A',4*s);cv2.circle(o,(int(X),int(Y-30*s)),int(27*s),tuple(float(a) for a in rgb('17142A')),-1,cv2.LINE_AA);cv2.circle(o,(int(X),int(Y-30*s)),int(18*s),tuple(float(a) for a in rgb('5A8AC0')),-1,cv2.LINE_AA);cv2.circle(o,(int(X-6*s),int(Y-36*s)),int(6*s),(1.,1.,1.),-1,cv2.LINE_AA)
        if math.sin(t*6+i)>0:cv2.circle(o,(int(X+44*s),int(Y-54*s)),int(7*s),tuple(float(a) for a in rgb('FF4A3A')),-1,cv2.LINE_AA)
    return o
@fx
def kneecrack(o,t,n,q,W,H,MM):
    v=GV(q,t,W,H);u=W/1920
    for j,(t0,x,z) in enumerate(((.55,-.105,.44),(1.3,.115,.42))):
        d=t-t0
        if d<0:continue
        X,Y,_=v(x,z)
        if d<.35:
            for i in range(10):a=i*.628;r0,r1=(90+260*d)*u,(150+520*d)*u;o=line(o,(X+r0*math.cos(a),Y+r0*math.sin(a)),(X+r1*math.cos(a),Y+r1*math.sin(a)),'FFFFFF',(12*(1-d/.35)+1)*u,'E8503E')
    return o
@fx
def underwater(o,t,n,q,W,H,MM):
    m=np.zeros((H//4,W//4),np.float32);yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);k=4*1920/W;w=np.sin(xx*k*.012+2*np.sin(yy*k*.009+t*1.1))+np.sin(yy*k*.015+1.7*np.sin(xx*k*.008-t*.9)+1);m=(abs(w)<.13).astype(np.float32);m=cv2.resize(blur(m,.8),(W,H))[...,None];o=o*.80+rgb('3AA0C8')*.20;return o+(rgb('D8F8FF')-o)*m*.42
@fx
def confetti(o,t,n,q,W,H,MM):
    r=np.random.default_rng(4);u=W/1920
    for i in range(90):
        x=(r.random()+.03*math.sin(t*2+i))*W;y=((r.random()+t*r.uniform(.25,.5))%1.1-.05)*H;s=r.uniform(8,17)*u;a=t*r.uniform(2,7)+i;c=math.cos(a*1.3);o=poly(o,[(x+s*math.cos(a),y+s*math.sin(a)*c),(x-s*.5*math.sin(a),y+s*.5*math.cos(a)),(x-s*math.cos(a),y-s*math.sin(a)*c),(x+s*.5*math.sin(a),y-s*.5*math.cos(a))],('E23B6E','F2C14E','4AB6C8','FFFFFF','8A6AD0')[i%5])
    return o
def splash(o,x,y,s,d,W,c=('DDF6FF','7CC8E8','3A86B8'),n=26,seed=2):   # a crown of water: curved tongues, drops, foam at the foot
    if d<0 or d>1.25:return o
    r=np.random.default_rng(seed);u=s*W/1920;al=1-ease((d-.75)/.5);b=o.copy() if al<1 else None
    for lay in(2,1,0):
        for i in range(n):
            a=(i/(n-1)-.5)*2+r.uniform(-.05,.05);v=(560+460*r.random())*(1-.55*abs(a))*(1-.10*lay);h=(v*d-430*d*d)*u*1.6;X=x+a*(130+430*d)*u;w=(26+22*r.random())*u*(1-d/1.9)*(1+.35*lay)
            if h>4:
                L=[];R=[]
                for k in range(7):q=k/6;cx=X+a*(20+90*d)*u*q*q;ww=w*(1-q)**.55*(1-.25*math.sin(q*3.1));L.append((cx-ww,y-h*q));R.append((cx+ww,y-h*q))
                o=poly(o,L+R[::-1],c[lay])
                if lay==0:o=poly(o,[(p[0]+w*.35,p[1]) for p in L]+[(p[0]-w*.35,p[1]) for p in R[::-1]],'FFFFFF',.55)
            if lay==0 and h>0:cv2.circle(o,(int(X+a*110*u),int(y-h*1.13)),max(1,int((6+10*r.random())*u)),tuple(float(q) for q in rgb(c[i%2])),-1,cv2.LINE_AA)
    for i in range(12):a=(i/11-.5)*2;o=puff(o,x+a*(190+420*d)*u,y+(6-10*(i%2))*u,(46+26*r.random())*u*(.6+.5*min(1,d*4)),1,W,i,('FFFFFF','CDEFFC','7CC0E0'))
    return o if b is None else b*(1-al)+o*al
@fx
def wavesplash(o,t,n,q,W,H,MM):
    x,y=pt(MM,.5,.53,W,H);
    for j,(t0,s) in enumerate(((.9,.55),(1.6,1.0))):
        for sx in(-.12,.12):o=splash(o,x+sx*W*(1 if j==0 else 1.9),y+.09*H,s,t-t0,W,seed=j+3)
    return o
@fx
def growrush(o,t,n,q,W,H,MM):
    v=GV(q,t,W,H);X,Y,k=v(0,.03);o=splash(o,X,Y+.02*H,.9,t-.1,W);o=splash(o,X,Y+.02*H,1.2,t-.6,W,seed=5);r=np.random.default_rng(int(t*15))
    if t<1.5:
        for i in range(16):x=r.uniform(0,1)*W;y=r.uniform(-.1,1)*H;l=r.uniform(.15,.4)*H;o=line(o,(x,y),(x,y+l),'FFF4DC',r.uniform(2,6)*W/1920)
    return o
@fx
def gale(o,t,n,q,W,H,MM):
    u=W/1920
    for j,(yy,R,sp) in enumerate(((.99,120,.55),(1.05,170,.95))):   # one low bank of dust rolling along the ground
        for i in range(26):
            x=(((i*.6180)%1)*1.4+t*sp)%1.4-.2;o=M.puff(o,x*W,(yy+.03*math.sin(i*2.1+t*3))*H,R*(.75+.45*((i*.37)%1))*u*min(1,.3+t*2.5),1,W,i+j,('FFE8D4','E0B4AC','9A6A92'))
    r=np.random.default_rng(3)
    for i in range(26):
        x=((r.random()+t*r.uniform(.9,1.7))%1.3-.15)*W;y=(r.random()+.06*math.sin(t*5+i))*H;l=r.uniform(100,320)*u;o=line(o,(x-l,y+l*.05),(x,y),'FFFFFF',r.uniform(2,5)*u)
    for i in range(16):
        x=((r.random()+t*r.uniform(.6,1.2))%1.3-.15)*W;y=(r.random()*.8+.08*math.sin(t*4+i))*H;s=r.uniform(14,30)*u;a=t*9+i;o=ipoly(o,[(x+s*math.cos(a),y+s*math.sin(a)),(x+s*math.cos(a+1.9),y+s*math.sin(a+1.9)*.7),(x+s*math.cos(a+3.14),y+s*math.sin(a+3.14)),(x+s*math.cos(a+5),y+s*math.sin(a+5)*.7)],('FFFFFF','F2C14E','E23B6E')[i%3],'2A1C3C',2*u)
    return o
@fx
def punchcloud(o,t,n,q,W,H,MM):   # the cloud deck he comes up through
    v=GV(q,t,W,H);k=1-math.exp(-max(0,t-.18)*4)
    for i in range(11):
        x=-1.35+i*.27;s=1 if x>0 else -1;f=max(0,1-abs(x)/.8);sd=15+i%5;X,Y,z=v(x+s*f*k*.55,.86+.05*math.sin(i*2.)-.05*k,1.);im=giants.cl(sd);o=paste(o,im,X,Y-f*k*(1-k)*.5*H,.72*z/im.shape[1],0,1)
    return o
@fx
def bigft(o,t,n,q,W,H,MM):
    d=t-.55;u=W/1920
    if d>0:o=put(o,text('3,417 ft',190*u,'FFD75E'),.25*W,.26*H,min(1,d/.07)*(1+.35*math.exp(-d*9)*math.cos(d*18)))
    return o

@fx
def headless(o,t,n,q,W,H,MM):return o
@fx
def dropfall(o,t,n,q,W,H,MM):   # one enormous drop of ink
    u=W/1920;im=cached('bigdrop',bigdrop);t0=1.15;d=t-t0
    if d>0:y=(-.42+.15*d*d+.02*d)*H;s=(.35+.42*d)*1.25;o=paste(o,im,.5*W,y,s*W/1920,.03*math.sin(t*5))
    return o
def bigdrop():
    S=700;m=np.zeros((S,S),np.uint8);P=[(350+0,40)]+[(350+190*math.cos(a),440+190*math.sin(a)) for a in np.linspace(-.42,math.pi+.42,60)];cv2.fillPoly(m,[np.int32(P)],255,cv2.LINE_AA);m=m.astype(np.float32)/255;c=np.zeros((S,S,3),np.float32)+rgb('15101F');yy,xx=np.mgrid[0:S,0:S].astype(np.float32);d=np.hypot(xx-350,yy-440);r=((d>150)&(d<172)&(xx>380)&(yy>380))[...,None];c=np.where(r,rgb('4A4468'),c);h=np.zeros((S,S),np.float32);cv2.ellipse(h,(270,400),(24,62),24,0,360,1,-1,cv2.LINE_AA);cv2.circle(h,(300,500),12,1,-1,cv2.LINE_AA);c=c+(1-c)*h[...,None];big=cv2.dilate(m,np.ones((9,9)));return np.dstack([c,big])
@fx
def inksplat(o,t,n,q,W,H,MM):   # it lands on him
    u=W/1920;im=cached('bigdrop',bigdrop);t0=.42;d=t-t0
    if d<0:return paste(o,im,.5*W,(-.55+1.0*(t/t0)**2*.95)*H,1.35*W/1920)
    r=np.random.default_rng(8);K='15101F'
    for i in range(34):
        a=(i/33-.5)*2;v=(500+700*r.random())*(1-.3*abs(a));x=.5*W+a*(200+900*d)*u;y=.52*H-(v*d-900*d*d)*u;s=(12+44*r.random())*u*max(.3,1-d*.5)
        if y<H*1.1:cv2.ellipse(o,(int(x),int(y)),(int(s),int(s*1.35)),a*40,0,360,tuple(float(q) for q in rgb(K)),-1,cv2.LINE_AA);cv2.circle(o,(int(x-s*.3),int(y-s*.4)),max(1,int(s*.2)),(.85,.85,.95),-1,cv2.LINE_AA)
    if d<.55:
        k=1-math.exp(-d*14);f=1-ease((d-.15)/.40);P=[]
        for i in range(56):a=i/56*6.283;R=(420+(190 if i%4==0 else 30*math.sin(i*2.3)))*u*k*(.02+.98*f);P.append((.5*W+R*1.15*math.cos(a),.50*H+R*math.sin(a)*(1 if math.sin(a)<0 else 1.0)))
        o=poly(o,P,K,1)
    k=ease(d/.2);cv2.ellipse(o,(int(.5*W),int(.97*H)),(int(620*u*k),int(90*u*k)),0,0,360,tuple(float(q) for q in rgb(K)),-1,cv2.LINE_AA);cv2.ellipse(o,(int(.42*W),int(.955*H)),(int(180*u*k),int(12*u*k)),0,0,360,tuple(float(q) for q in rgb('5A5478')),-1,cv2.LINE_AA);return o
@fx
def blots(o,t,n,q,W,H,MM):return o
@fx
def live(o,t,n,q,W,H,MM):
    u=W/1920;on=math.sin(t*9)>-.3;im=np.zeros((int(110*u),int(300*u),4),np.float32);im[...,:3]=rgb('E02A3A' if on else '7A1A2E');im[...,3]=1;o=put(o,im,.86*W,.12*H);cv2.rectangle(o,(int(.86*W-150*u),int(.12*H-55*u)),(int(.86*W+150*u),int(.12*H+55*u)),tuple(float(q) for q in rgb('1B1530')),int(7*u));return put(o,text('LIVE',72*u,'FFFFFF','FFFFFF',0),.86*W,.12*H)
@fx
def tvframe(o,t,n,q,W,H,MM):   # through the television camera
    o=live(o,t,n,q,W,H,MM);u=W/1920
    for sx,sy in((0,0),(1,0),(0,1),(1,1)):
        x=(.04 if not sx else .96)*W;y=(.24 if not sy else .93)*H;o=line(o,(x,y),(x+(1-2*sx)*110*u,y),'FFFFFF',7*u);o=line(o,(x,y),(x,y+(1-2*sy)*90*u),'FFFFFF',7*u)
    return o
@fx
def bigsplash(o,t,n,q,W,H,MM):
    x,y=.5*W,.565*H;d=t-.25;u=W/1920
    if d<0:return speed(o,t,W,H,.5,.6,.5)
    P=o.copy();
    for i in range(4):
        p=d*.8-i*.16
        if p>0:cv2.ellipse(o,(int(x),int(y-20*u)),(int((160+900*p)*u),int((18+70*p)*u)),0,0,360,tuple(float(a) for a in rgb('FFF6E4')),max(1,int(9*(1-min(1,p*.7))*u)),cv2.LINE_AA)
    o=splash(o,x,y,1.75,d,W,seed=4,n=34);o=splash(o,x,y,1.2,d-.14,W,seed=9,n=26);o=splash(o,x,y,.8,d-.5,W,seed=12,n=22);r=np.random.default_rng(3)
    for i in range(60):
        a=r.uniform(-1,1);v=r.uniform(500,1500);X=x+a*900*d*u;Y=y-(v*d-700*d*d)*u;s=r.uniform(4,15)*u
        if Y<y:cv2.circle(o,(int(X),int(Y)),int(s)+1,tuple(float(q) for q in rgb(('FFFFFF','BFEFFF')[i%2])),-1,cv2.LINE_AA)
    yb=int(pt(MM,.5,.585,W,H)[1]);o[yb:]=P[yb:];return o
@fx
def fuse(o,t,n,q,W,H,MM):   # the truth runs along the shore
    u=W/1920;p=t/3.2
    for i,(y,hh) in enumerate(((.60,.05),(.70,.10),(.52,.02))):
        x=(p*1.25-.08-.06*i)*W;Y=y*H+math.sin(t*9+i)*.02*H;X0=max(0,x-900*u);P=[(X0+(x-X0)*k/30,Y+math.sin(k*.9+i+t*2)*14*u*(1-k/30)) for k in range(31)]
        for k in range(30):o=line(o,P[k],P[k+1],'FFE08A' if i==1 else 'FFC45E',(5+15*k/30)*u,'8A3A2A')
        o=star(o,x,Y,(120+30*math.sin(t*40))*u,'FFF6D0');o=star(o,x,Y,(70+20*math.sin(t*33))*u,'FFFFFF')
        r=np.random.default_rng(int(t*30)+i)
        for j in range(8):a=r.uniform(2.2,4.1);d=r.uniform(30,190)*u;cv2.circle(o,(int(x+math.cos(a)*d),int(Y+math.sin(a)*d*.8)),max(1,int(r.uniform(3,8)*u)),tuple(float(q) for q in rgb('FFD75E')),-1,cv2.LINE_AA)
    return o
@fx
def fallrush(o,t,n,q,W,H,MM):   # clouds and streaks go up past him
    u=W/1920;r=np.random.default_rng(6);sp=q.get('spd',1.)
    for i in range(6):
        p=((t*(.75+.12*(i%3))*sp+i/6)%1);x=(.02+.96*((i*.41)%1))*W;x=(.02+.05*(i%3) if i%2 else .98-.05*(i%3))*W;im=giants.cl(11+i%6);o=paste(o,im,x,(1.35-1.8*p)*H,(.86+.12*(i%3))*W/1920)
    for i in range(34):
        p=(r.random()+t*r.uniform(1.4,2.6)*sp)%1.3;x=r.random()*W;l=r.uniform(.10,.30)*H;y=(1.15-1.3*p)*H;o=line(o,(x,y),(x,y+l),'FFF4DC',r.uniform(2,6)*u)
    return o
@fx
def bigcount(o,t,n,q,W,H,MM):   # numbers called out, big
    u=W/1920
    for a,b,s,x,y,z,c in q['cnt']:
        d=t-a
        if 0<=d and t<b:o=put(o,text(s,z*u,c),x*W,y*H,min(1,.3+d/.09)*(1+.30*math.exp(-d*10)*math.cos(d*20)))
    return o
@fx
def landrush(o,t,n,q,W,H,MM):
    o=speed(o,t,W,H,.5,.5,.65,'FFF4DC');return o
@fx
def mute(o,t,n,q,W,H,MM):
    d=t-1.9;u=W/1920
    if d>0:
        x,y=.80*W,.30*H;k=min(1,d/.08)*(1+.3*math.exp(-d*10)*math.cos(d*20));S=lambda p:[(x+a*k*u,y+b*k*u) for a,b in p];o=ipoly(o,S([(-90,-34),(-40,-34),(20,-90),(20,90),(-40,34),(-90,34)]),'FFFFFF','1B1530',8*u);o=line(o,(x+50*k*u,y-42*k*u),(x+134*k*u,y+42*k*u),'FF5A4A',18*u*k,'1B1530');o=line(o,(x+134*k*u,y-42*k*u),(x+50*k*u,y+42*k*u),'FF5A4A',18*u*k,'1B1530')
    return o
@fx
def shade(o,t,n,q,W,H,MM):   # his shadow slides over them
    k=ease(t/1.0);yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None];a=ss(k*1.5-yy,.0,.25)*.42;return o*(1-a)+o*rgb('4A3A7A')*a
@fx
def knees(o,t,n,q,W,H,MM):
    v=GV(q,t,W,H);X,Y,k=v(0,.02);return splash(o,X,Y+.05*H,1.6,t-1.85,W,seed=5,n=36)
@fx
def pencil(o,t,n,q,W,H,MM):return o
@fx
def endcard(o,t,n,q,W,H,MM):
    d=t-.65;u=W/1920
    if d>0:
        o=put(o,text('How tall',150*u,'FFFFFF'),.30*W,.33*H,min(1,.3+d/.1)*(1+.2*math.exp(-d*9)*math.cos(d*18)))
        d2=t-1.05
        if d2>0:o=put(o,text('would you be?',150*u,'FFD75E'),.30*W,.50*H,min(1,.3+d2/.1)*(1+.2*math.exp(-d2*9)*math.cos(d2*18)))
    if t>4.3:o=o*(1-ease((t-4.3)/.85))
    return o
@fx
def scroll(o,t,n,q,W,H,MM):return o

@fx
def landlight(o,t,n,q,W,H,MM):return o
@fx
def shade2(o,t,n,q,W,H,MM):return o
def shade2_back(o,t,n,q,W,H,MM):o[:]=o*rgb('C8B0E0')*.86;return o
shade2.back=shade2_back
@fx
def shout(o,t,n,q,W,H,MM):
    if t<2.9:o=speed(o,t,W,H,.5,.42,.55)
    return o
@fx
def shoutl(o,t,n,q,W,H,MM):
    o=fallrush(o,t,n,q,W,H,MM);return speed(o,t,W,H,.5,.45,.45) if t>.15 else o

@fx
def ripples(o,t,n,q,W,H,MM):
    u=W/1920;x,y=pt(MM,.5,.5,W,H)
    return o
def ripples_back(o,t,n,q,W,H,MM):
    u=W/1920
    for i in range(4):
        p=(t*.28+i/4)%1;cv2.ellipse(o,(int(.5*W),int(.52*H)),(int((300+560*p)*u),int((330+420*p)*u)),0,0,360,tuple(float(a) for a in rgb('D8F6FF')),max(1,int((1-p)*9*u)),cv2.LINE_AA)
    return o
ripples.back=ripples_back
@fx
def shootup(o,t,n,q,W,H,MM):
    x,y=pt(MM,.57,.95,W,H)
    if 1.1<t<1.75:o=growl(o,t,1.1,x,W,H)
    if t>=1.75:o=speed(o,t,W,H,.57,.9,.5*max(0,1-(t-1.75)/.6));o=dust(o,t,1.75,x,y,1.3,W,14,2.2,.7,1.5,3,('5A5078','3A3056','1E1732'));o=debris(o,t,1.75,x,y,W,H,26,.9,('8A5A5A','B07A6A','4A2E48'),9)
    return o

@fx
def letter(o,t,n,q,W,H,MM):   # her envelope, never opened
    u=W/1920;x,y=pt(MM,.150,.475,W,H);z=MM[0,0]
    def dr(d,w,h):d.rectangle([0,0,w-1,h-1],fill='#F4E6C8',outline='#3A2438',width=8);d.polygon([(4,4),(w-5,4),(w/2,h*.56)],fill='#E4CFA6',outline='#3A2438',width=7)
    im=cached('env2',lambda:giants.pil(dr,560,380));return paste(giants.shadowed(o,im,x,y,.36*u*z,-.12,W),im,x,y,.36*u*z,-.12)
