"""Giant scenes: painted layers in world units around the character, crowds of drawn people, chalk drawings."""
import comp as M,sky,os
globals().update({k:v for k,v in vars(M).items() if not k.startswith('__')})
from sky import heap
WARM=dict(dark='6A3A82',a='9A4A8A',b='D8627E',c='F6927A',d='FFC48E',rim='FFF0CC',ink='4A2460');DAYP=dict(dark='8A92D0',a='A8B0E4',b='C8CEF2',c='E4E6FA',d='FFFDF6',rim='FFFFFF',ink='6A74B4');NIGHT=sky.PAL
_G={}
def cached(k,f):
    if k not in _G:_G[k]=f()
    return _G[k]
def cl(seed,pal='warm',kind='pile'):
    f=f'cache/cl_{seed}_{pal}_{kind}.npy';os.makedirs('cache',exist_ok=True)
    def mk():
        if not os.path.exists(f):a=heap(seed,900,600,16,kind,light=(-.55,-.7,.45),pal=dict(warm=WARM,day=DAYP,night=NIGHT)[pal]);np.save(f+f'.{os.getpid()}.npy',a.astype(np.float16));os.replace(f+f'.{os.getpid()}.npy',f)
        return np.load(f).astype(np.float32)
    return cached(f,mk)
SPR=['AYO','MILO','DEV','LEI','NOOR','THEO','INES','TANK','BADCUT']
def spr(w,i,back=0):
    k=(w,i,back)
    def mk():
        p=f'{"zb" if back else "zf"}_{w}_{i:04d}_c.png';p=next((d+p for d in('spr/',M.FG+'/') if os.path.exists(d+p)),None)
        im=cv2.imread(p,-1)[...,[2,1,0,3]].astype(np.float32)/255;return im
    return cached(k,mk)
HV=(0,.42,.20,.66,.82)
def dressed(w,i,back,v):   # the same body in other colours, so nobody in a crowd wears the same thing twice; skin and dark hair stay
    im=spr(w,i,back)
    if not v:return im
    def mk():
        a=spr(w,0,back)[...,3];ys=np.where(a.max(1)>.5)[0];y0=int(ys[0]+.195*(ys[-1]-ys[0]));hsv=cv2.cvtColor(im[...,:3].copy(),cv2.COLOR_RGB2HSV);h,s_,v_=hsv[...,0]/360,hsv[...,1],hsv[...,2]
        skin=((h<.105)|(h>.97))&(s_>.18)&(s_<(.71 if w=='AYO' else .80))|((w=='LEI')&((h<.15)|(h>.90))&(v_>.45));m=~skin&(v_>.16);xs=np.where(a[ys[0]:ys[0]+max(4,int(.05*(ys[-1]-ys[0])))].max(0)>.5)[0];cx=int(xs.mean());hw=int(.075*(ys[-1]-ys[0]));m[:y0,max(0,cx-hw):cx+hw]=False;m=m&~((w=='MILO')&(h>.08)&(h<.19));grey=m&(s_<.26)&(v_<.62);col=m&~grey&(s_>=.12)
        h=np.where(col,(h+HV[v])%1,np.where(grey,(HV[v]+.12)%1,h));s2=np.where(grey,.42,s_);gn=col&(h>.22)&(h<.60)&(s_>.55);s2=np.where(gn,s_*.72,s2);v_=np.where(gn,v_*.86,v_);o=im.copy();o[...,:3]=cv2.cvtColor(np.dstack([h*360,s2,v_]).astype(np.float32),cv2.COLOR_HSV2RGB);return o
    return cached((w,i,back,'v',v),mk)
def person(o,w,i,x,y,h,back=0,al=1,tint=None,ta=0,flip=0,rot=0,v=0):   # feet at x,y; h = height of a grown-up in pixels
    im=dressed(w,i,back,v)
    if flip:im=im[:,::-1].copy()
    s=h/1.78*2.6/im.shape[0];return paste(o,im,x,y-(1.3-.10)*h/1.78,s,rot,al,tint,ta)
CF={'look':2,'cheer':3,'shock':5,'whisper':6,'calm':7,'run':8,'laugh':9,'up':1,'stand':0}
def crowd(o,t,rows,W,H,seed=1,dx=0,dy=0,sc=1):   # rows from far to near: y (feet), size, gap, mood(s), back, tint, amount
    for j,(y,h,gap,md,bk,tn,ta) in enumerate(rows):
        r=np.random.default_rng(seed*10+j);n=int(1.5/gap)+3;CT={};par=.6+.4*j/max(1,len(rows)-1)
        bag=[]
        for i in range(n):
            if len(bag)<3:bag=bag+[SPR[k] for k in r.permutation(len(SPR)) if SPR[k] not in bag[-3:]]
            x=(-.25+i*gap+r.uniform(-.3,.3)*gap);w=bag.pop(0);m=md if isinstance(md,str) else md[r.integers(len(md))];p=r.uniform(0,6.28);yy=y+r.uniform(-.006,.006);m='shock' if w=='NOOR' and m in('whisper','run') else m;f=CF[m];b=0;fl=r.random()<.5;hh=h*r.uniform(.92,1.06)
            if m=='cheer':b=-abs(math.sin(t*7+p))*.035*h;f=3 if math.sin(t*7+p)>0 else 4
            elif m=='run':b=-abs(math.sin(t*9+p))*.05*h;f=8 if math.sin(t*9+p)>0 else 10;x+=(-1 if fl else 1)*t*.16*(.7+.6*r.random());
            else:b=math.sin(t*1.7+p)*.004*h
            CT[w]=CT.get(w,j*2+1)+1;X=((x-.5)*sc+.5+dx*par)*W;o=person(o,w,min(f,1) if bk else f,X,((yy+b-.5)*sc+.5+dy*par)*H,hh*H*sc,bk,1,tn,ta,fl and not bk,v=CT[w]%5)
    return o
def gc(q,t):   # where the big camera is: x, z, width in his own units
    K=q['gc'];a=[kf([(k[0],k[1][i]) for k in K],t) for i in range(3)];return a
class GV:   # turns world places into the picture
    def __init__(s,q,t,W,H):s.x,s.z,s.w=gc(q,t);s.W,s.H=W,H;s.dx,s.dy,_=shk(q,t,W)
    def __call__(s,x,z,p=1.,ref=None):   # p = how much nearer than him the thing is
        k=s.W/s.w;return s.W/2+(x-s.x*p)*k+s.dx,s.H/2-(z-s.z*p)*k+s.dy,k
def city(o,v,x,z,h,al=1,tint='D87A90',ta=.25,p=.8):
    im=cached('city',lambda:rd4(f'{M.PL}/SKY_fg.png'));
    def crop():
        ys=np.where(im[...,3].max(1)>.5)[0];xs=np.where(im[...,3].max(0)>.5)[0];return im[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1].copy()
    c=cached('cityc',crop);X,Y,k=v(x,z+h/2,p);return paste(o,c,X,Y,h*k/c.shape[0],0,al,tint,min(.8,ta+.27))
def sea(o,v,z,t,W,H,col=('E88A7A','A85A94','5A3A86'),front=0,al=1,p=1.):   # water up to height z
    _,y,k=v(0,z,p);y0=max(0,int(y))
    if y0>=H:return o
    n=H-y0;g=np.linspace(0,1,n,dtype=np.float32)[:,None,None]*min(1,n/(H*.5));c=rgb(col[0])*(1-np.clip(g*2.2,0,1))+rgb(col[1])*np.clip(g*2.2,0,1);q=np.clip(g*2.2-1,0,1);c=c*(1-q)+rgb(col[2])*q
    if front:a=np.clip(np.arange(n,dtype=np.float32)/(6*W/1920),0,1)[:,None,None]*al
    else:a=al
    o[y0:]=o[y0:]*(1-a)+c*a;r=np.random.default_rng(7+front)
    for i in range(int(90)):
        d=r.random()**1.7;yy=y0+3+d*n;xx=((r.random()+t*.012*(1+d*2)*(1 if i%2 else -1))%1.1-.05)*W;l=(14+90*d)*W/1920*r.uniform(.5,1.3);tw=.5+.5*math.sin(t*2.2+i);b=(2+5*d)*W/1920
        o=poly_(o,[(xx-l,yy),(xx-l*.3,yy-b),(xx+l*.4,yy-b*.6),(xx+l,yy),(xx+l*.3,yy+b*.5),(xx-l*.4,yy+b*.4)],'FFDCA8' if i%3 else 'FFF4D8',(.25+.55*tw)*al)
    return o
def poly_(o,p,c,a=1):
    import fxs;return fxs.poly(o,p,c,a)
def rings(o,v,x,z,t,W,H,s=.1,n=3,c='FFE6C4',p=1):
    for i in range(n):
        u=(t*.35+i/n)%1;X,Y,k=v(x,z,p);r=s*k*(.7+1.3*u);cv2.ellipse(o,(int(X),int(Y)),(int(r),int(r*.16)),0,0,360,tuple(float(a) for a in rgb(c)),max(1,int((1-u)*4*W/1920)),cv2.LINE_AA)
    return o
def clouds(o,v,L,t,W,H,pal='warm'):   # (seed, x, z, size, nearness, alpha)
    for sd,x,z,s,p,a in L:
        X,Y,k=v(x+t*.012*(1 if sd%2 else -1),z,p);im=cl(sd,pal);o=paste(o,im,X,Y,s*k/im.shape[1],0,a)
    return o
def heli(o,x,y,s,t,W,fl=1,c='2E2A4E',c2='F2C14E'):   # small, readable
    import fxs;u=s*W/1920;k=fl;L=lambda a:[(x+p*k*u,y+q*u) for p,q in a];o=fxs.ipoly(o,L([(-10,-4),(-70,-12),(-72,-24),(-60,-22),(-8,-14)]),c2,'1B1530',3*u);cv2.ellipse(o,(int(x+8*k*u),int(y)),(int(30*u),int(20*u)),0,0,360,tuple(float(a) for a in rgb('1B1530')),-1,cv2.LINE_AA);cv2.ellipse(o,(int(x+8*k*u),int(y)),(int(26*u),int(16*u)),0,0,360,tuple(float(a) for a in rgb(c2)),-1,cv2.LINE_AA);cv2.ellipse(o,(int(x+20*k*u),int(y-3*u)),(int(13*u),int(10*u)),0,0,360,tuple(float(a) for a in rgb('BFEFFF')),-1,cv2.LINE_AA)
    r=62*u*(.35+.65*abs(math.sin(t*37)));o=fxs.line(o,(x-r,y-24*u),(x+r,y-24*u),'1B1530',5*u);o=fxs.line(o,(x,y-24*u),(x,y-16*u),'1B1530',4*u);o=fxs.line(o,(x-20*u,y+24*u),(x+30*u,y+24*u),'1B1530',4*u);return fxs.line(o,(x-5*u,y+15*u),(x-5*u,y+24*u),'1B1530',3*u)
def haze(o,v,z0,z1,c,a,W,H):   # air between us and his legs
    _,y0,_=v(0,z0);_,y1,_=v(0,z1);y=np.arange(H,dtype=np.float32);g=np.clip((y-y1)/(y0-y1+1e-6),0,1)[:,None,None]*a;return o*(1-g)+rgb(c)*g
# ----------------------------------------------- chalk board
def board(W,H):
    def mk():
        r=np.random.default_rng(5);n=blur(cv2.resize(r.random((40,70)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),20)*.10;sm=np.zeros((H,W),np.float32)
        for i in range(26):x,y=r.uniform(0,W),r.uniform(0,H);cv2.line(sm,(int(x),int(y)),(int(x+r.uniform(-.25,.25)*W),int(y+r.uniform(-.12,.12)*H)),1,int(r.uniform(20,80)*W/1920))
        o=np.zeros((H,W,3),np.float32)+rgb('23305A');o=o*(1+n[...,None])+blur(sm,18*W/1920)[...,None]*.045*rgb('C8D4FF');yy,xx=np.mgrid[0:H,0:W].astype(np.float32);v=((xx/W-.5)**2+(yy/H-.5)**2);return o*(1.08-.75*v)[...,None]
    return cached(('bd',W),mk).copy()
_ch=None
def chalk(o,m,c='F6F2E6'):   # mask 0..1 drawn as chalk
    global _ch
    H,W=m.shape
    if _ch is None or _ch.shape!=(H,W):_ch=np.random.default_rng(2).random((H,W)).astype(np.float32);_ch=ss(blur(_ch,.7*W/1920)*1.0,.36,.50)*.45+.55
    a=(m*_ch)[...,None];return o+(rgb(c)-o)*a
class Ch:   # draws lines bit by bit
    def __init__(s,W,H):s.W,s.H=W,H;s.m={}
    def M(s,c):
        if c not in s.m:s.m[c]=np.zeros((s.H,s.W),np.uint8)
        return s.m[c]
    def path(s,P,k=1,w=7,c='F6F2E6'):
        P=np.float32([(x*s.W,y*s.H) for x,y in P])
        if k<=0:return
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=d[-1]*min(1,k);n=np.searchsorted(d,L);Q=list(P[:n])
        if n<len(P):e=(L-d[n-1])/max(1e-6,d[n]-d[n-1]);Q.append(P[n-1]+(P[n]-P[n-1])*e)
        cv2.polylines(s.M(c),[(np.float32(Q)*16).astype(np.int32)],False,255,max(1,int(w*s.W/1920)),cv2.LINE_AA,4)
    def fill(s,P,c,a=.35):cv2.fillPoly(s.M(c),[np.int32([(x*s.W,y*s.H) for x,y in P])],int(255*a),cv2.LINE_AA)
    def words(s,t,x,y,px,c='F6F2E6',k=1):
        if k<=0:return
        f=ImageFont.truetype(M.FONT,int(px*s.W/1920));n=max(1,int(len(t)*min(1,k)+.001));b=f.getbbox(t);im=Image.new('L',(s.W,s.H),0);ImageDraw.Draw(im).text((x*s.W-(b[0]+b[2])/2,y*s.H-(b[1]+b[3])/2),t[:n],font=f,fill=255);s.m[c]=np.maximum(s.M(c),np.asarray(im))
    def out(s,o):
        for c,m in s.m.items():o=chalk(o,m.astype(np.float32)/255,c)
        return o
def circ(x,y,r,a0=-90,a1=270,n=60,asp=16/9):return [(x+r*math.cos(math.radians(a0+(a1-a0)*i/n)),y+r*asp*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def rect(x0,y0,x1,y1):return [(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
def inkhead(c,x,y,r,k=1,w=7,col='F6F2E6',mouth='flat'):   # chalk drawing of him
    c.path(circ(x,y,r),k,w,col)
    if k>.5:
        for s_ in(-1,1):c.path(circ(x+s_*r*.36,y+r*.10,r*.09,n=14),1,w,col)
        c.path([(x,y-r*1.78),(x+.02*r,y-r*2.4),(x-.35*r,y-r*2.9),(x-.8*r,y-r*2.8),(x-.95*r,y-r*2.35)],1,w,col);c.path(circ(x-.95*r,y-r*2.1,r*.11,n=14),1,w*1.4,col)
        c.path([(x-.18*r,y+r*.8),(x+.18*r,y+r*.8)] if mouth=='flat' else [(x-.25*r,y+r*.70),(x,y+r*.92),(x+.25*r,y+r*.70)],1,w,col)
def kk(t,a,d=.5):return ease((t-a)/d)
def chalkshot(f):   # makes a whole shot from a drawing function
    def g(n,q,W,H,fr,N):
        for i in fr:
            t=i/30;c=Ch(W,H);f(c,t,n);o=c.out(board(W,H));z=1.01+.035*t/max(1,q['dur']);o=warp(o,zm(z,.5,.5,W,H),W,H);yield i,motes(o,t,W,H,.35)
    M.GS[f.__name__]=g;return f
YL='FFD75E';RD='FF7A6A';BL='8AD8F0'
@chalkshot
def c01(c,t,n):
    a=TL.at;c.path(rect(.06,.10,.94,.90),1,4,'5A6A9A');k=kk(t,2.2);c.words('1 LIE',.27,.40,150,YL,k);c.words('=',.47,.40,150,'F6F2E6',kk(t,2.9,.1));c.words('1 INCH',.70,.40,150,YL,kk(t,3.1))
    c.path([(.17,.50),(.37,.505)],kk(t,2.7,.3),8,RD);c.path([(.57,.50),(.84,.505)],kk(t,3.6,.3),8,RD)
    if t<2.2:
        for i,d in enumerate(('MON','TUE','WED')):
            x=.27+.23*i;c.path(rect(x-.09,.30,x+.09,.66),kk(t,.1+.25*i,.3),6);c.words(d,x,.37,54,BL,kk(t,.2+.25*i,.2))
            for j in range((1,2,5)[i]):c.path([(x-.05+.022*j,.46),(x-.05+.022*j,.58)] if j<4 else [(x-.06,.56),(x+.03,.48)],kk(t,.45+.25*i+.06*j,.1),9,YL)
    for i in range(4):
        x=.35+.10*i;b=5.0+.12*i;c.path(circ(x,.68,.016),kk(t,b,.2),6,YL if i==3 and t>7 else 'F6F2E6');c.path([(x-.028,.83),(x-.028,.76),(x,.73),(x+.028,.76),(x+.028,.83)],kk(t,b+.1,.2),6,YL if i==3 and t>7 else 'F6F2E6')
    if t>7:
        x,y,r=.70,.60,.018+.004*math.sin(t*6);h=[(x+r*16*math.sin(s)**3/16,y-r*1.78*(13*math.cos(s)-5*math.cos(2*s)-2*math.cos(3*s)-math.cos(4*s))/16) for s in np.linspace(0,6.283,40)];c.path(h,kk(t,7,.3),7,RD);c.fill(h,RD,.55);c.words('to be kind',.80,.74,52,RD,kk(t,7.3,.4))
@chalkshot
def c02(c,t,n):
    c.words('FRIDAY',.5,.16,70,BL,1);m=min(51,int(51*ease(t/1.9)+.001))
    for i in range(m):
        g,j=divmod(i,5);x=.14+.135*(g%6)+(.018*j);y=.36+.24*(g//6);c.path([(x,y-.07),(x+.002,y+.07)] if j<4 else [(x-.085,y+.05),(x+.004,y-.05)],1,10,YL)
    if t>1.6:c.words('51',.80,.80,190,RD,kk(t,1.65,.1))
    else:c.words(str(m),.80,.80,150)
@chalkshot
def d08(c,t,n):
    p=min(1,t/.35);c.words('+'+str(int(900*ease(p))),.5,.44,330+40*math.exp(-max(0,t-.35)*9),YL,1);c.words('INCHES',.5,.72,110,'F6F2E6',kk(t,.45,.3))
@chalkshot
def d09(c,t,n):
    if t<2.55:
        c.words('1 LIE = 1 INCH',.5,.42,150,YL,1);c.path([(.14,.56),(.5,.40),(.86,.30)],kk(t,1.4,.3),16,RD);c.path([(.14,.30),(.5,.43),(.86,.56)],kk(t,1.75,.3),16,RD)
    else:
        u=t-2.55;c.path(circ(.18,.42,.045),kk(u,0,.25),7);c.path(circ(.166,.40,.005,n=12),kk(u,.2,.1),7);c.path(circ(.194,.40,.005,n=12),kk(u,.2,.1),7);c.path([(.10,.72),(.10,.60),(.18,.52),(.26,.60),(.26,.72)],kk(u,.15,.25),7);c.words('believes it',.18,.80,50,BL,kk(u,1.7,.4));c.path([(.156,.46),(.18,.485),(.204,.46)],kk(u,1.6,.15),7,YL)
        c.words('=',.34,.50,130,'F6F2E6',kk(u,.5,.1));c.words('+1 INCH',.60,.36,150,YL,kk(u,.7,.35))
        m=int(60*ease((u-2.0)/1.1))
        for i in range(m):x=.44+.024*(i%20);y=.60+.10*(i//20);c.path(circ(x,y,.006,n=10),1,5);c.path([(x-.008,y+.045),(x,y+.018),(x+.008,y+.045)],1,5)
@chalkshot
def d11(c,t,n):
    def fig(x,y,s,k,col='F6F2E6'):inkhead(c,x,y-s*.62,s*.11,k,6,col);c.path([(x,y-s*.42),(x,y-s*.20),(x-.05*s,y),],kk(k,.3,.5),6,col);c.path([(x,y-s*.20),(x+.05*s,y)],kk(k,.3,.5),6,col);c.path([(x-.09*s,y-s*.20),(x,y-s*.36),(x+.09*s,y-s*.20)],kk(k,.3,.5),6,col)
    fig(.13,.80,.40,kk(t,.05,.4));fig(.33,.80,.80,kk(t,.55,.5));c.path([(.05,.80),(.44,.80)],1,5,'8A9AC8');c.words('x2',.13,.22,90,BL,kk(t,1.0,.2))
    def cube(x,y,s,k,col):h=s*16/9;d=s*.35;c.path([(x,y),(x+s,y),(x+s,y+h),(x,y+h),(x,y)],k,5,col);c.path([(x,y),(x+d,y-d*1.2),(x+s+d,y-d*1.2),(x+s,y)],k,5,col);c.path([(x+s+d,y-d*1.2),(x+s+d,y+h-d*1.2),(x+s,y+h)],k,5,col)
    c.words('bones',.56,.20,64,'F6F2E6',kk(t,2.1,.3));c.words('x4',.83,.26,150,YL,kk(t,3.0,.15))
    for i in range(4):
        x,y=.63+.055*(i%2),.17+.09*(i//2);c.path(circ(x+.02,y,.022),kk(t,2.3+.12*i,.25),6,YL);
    c.path([(.50,.45),(.95,.45)],kk(t,4.2,.3),4,'8A9AC8');c.words('weight',.56,.62,64,'F6F2E6',kk(t,4.5,.3));c.words('x8',.83,.70,190 if t>5.4 else 150,RD,kk(t,5.3,.15))
    for i in range(8):x,y=.625+.052*(i%2)+.018*(i//4),.56+.095*((i//2)%2)+.0-(i//4)*.034;cube(x,y,.045,kk(t,4.7+.07*i,.2),RD)
def pulse(c,t,beats,y=.62,col=RD):   # heart line that is drawn as it goes
    P=[]
    for i in range(400):
        x=i/399;s=t-(1-x)*2.6;v=0
        for b in beats:
            d=s-b
            if -.12<d<.34:v+=.05*math.exp(-((d+.05)/.03)**2)-.30*math.exp(-(d/.022)**2)+.12*math.exp(-((d-.05)/.022)**2)-.05*math.exp(-((d-.20)/.045)**2)
        P.append((x,y+v))
    c.path(P,1,9,col)
def heartp(x,y,r):return [(x+r*16*math.sin(s)**3/16,y-r*1.78*(13*math.cos(s)-5*math.cos(2*s)-2*math.cos(3*s)-math.cos(4*s))/16) for s in np.linspace(0,6.283,60)]
def hbeat(c,t,beats,a,b,tb,x=.5):
    q=max([0]+[math.exp(-(t-s)*6) for s in beats if t>=s]);h=heartp(.30,.36,.085*(1+.16*q));c.path(h,1,9,RD);c.fill(h,RD,.45+.3*q);n=a if t<tb else b;c.words(str(n),.56,.34,230+(60*math.exp(-(t-tb)*8) if t>tb else 0),YL if t>tb else 'F6F2E6');c.words('beats a minute',.79,.40,52,'F6F2E6');pulse(c,t,beats,.76)
@chalkshot
def a07(c,t,n):hbeat(c,t,(.25,1.75,3.55),10,9,3.55)
@chalkshot
def f02(c,t,n):hbeat(c,t,(.15,2.15),9,8,2.15)
@chalkshot
def f01(c,t,n):
    if t<4.75:
        G=[(.10,.88),(.115,.62),(.12,.56),(.20,.50),(.235,.36),(.265,.20),(.28,.14),(.33,.17),(.335,.20),(.295,.225),(.275,.36),(.275,.52),(.285,.62),(.29,.88),(.265,.88),(.255,.66),(.15,.66),(.135,.88),(.10,.88)];c.path(G,kk(t,.05,1.0),8,YL);c.path([(.28,.14),(.278,.10)],kk(t,.9,.1),8,YL)
        for x,y in((.16,.58),(.20,.56),(.24,.44),(.255,.32),(.23,.60)):c.path(circ(x,y,.010,n=12),kk(t,1.0,.2),6,YL)
        q=max(0,math.sin(t*7));h=heartp(.225,.57,.020*(1+.2*q));kk(t,1.1)>0 and (c.path(h,1,6,RD),c.fill(h,RD,.6));c.path([(.235,.52),(.262,.34),(.29,.20)],kk(t,2.2,.6),6,RD)
        inkhead(c,.62,.52,.030,kk(t,1.4,.3),6);c.path([(.62,.575),(.62,.74),(.60,.88)],kk(t,1.6,.2),6);c.path([(.62,.74),(.64,.88)],kk(t,1.6,.2),6);c.path([(.59,.72),(.62,.62),(.65,.72)],kk(t,1.6,.2),6);kk(t,1.8)>0 and c.fill(heartp(.63,.66,.010*(1+.2*q)),RD,.7)
        c.words('x2',.42,.42,190,RD,kk(t,1.9,.15));c.path([(.05,.88),(.95,.88)],1,5,'8A9AC8')
    else:
        u=t-4.75;c.path([(.05,.94),(.95,.94)],1,5,'8A9AC8');inkhead(c,.28,.27,.052,kk(u,0,.5),8);c.path([(.28,.37),(.28,.66),(.24,.94)],kk(u,.4,.4),8);c.path([(.28,.66),(.32,.94)],kk(u,.4,.4),8);c.path([(.20,.62),(.28,.44),(.36,.62)],kk(u,.4,.4),8)
        q=max(0,math.sin(t*7));g=.020+.035*ease((u-2.0)/1.4);h=heartp(.285,.52,g*(1+.12*q));kk(u,.8)>0 and (c.path(h,1,7,RD),c.fill(h,RD,.6))
        c.words('x200',.68,.42,300+50*math.exp(-max(0,u-3.0)*7),RD,kk(u,3.0,.12));c.words('to reach this head',.68,.70,56,'F6F2E6',kk(u,.9,.6));None
@chalkshot
def f04(c,t,n):
    c.words('1,000,000,000',.5,.16,110,YL,kk(t,.1,.7));c.words('people believe you',.5,.27,46,'F6F2E6',kk(t,1.0,.5))
    u=t-2.4;x,y,r=.70,.72,.085;c.path(circ(x,y,r),kk(u,0,.5),8,BL)
    for P in([(-.6,-.5),(-.2,-.7),(.1,-.4),(-.1,0),(-.4,.1),(-.7,-.1),(-.6,-.5)],[(.2,.1),(.6,0),(.7,.4),(.4,.8),(.2,.5),(.2,.1)]):c.path([(x+a*r*.9,y+b*r*1.6) for a,b in P],kk(u,.4,.4),6,'8AE0A0')
    c.words('Earth',x+.14,.86,48,BL,kk(u,.6,.3));k=kk(u,1.6,.9);H_=.60;yb=.94;s=k
    if k>0:
        X=.36;inkhead(c,X,yb-H_*s+.12*s,.042*s+.001,1,7,YL,'flat');c.path([(X,yb-H_*s+.20*s),(X,yb-.24*s),(X-.035*s,yb)],1,7,YL);c.path([(X,yb-.24*s),(X+.035*s,yb)],1,7,YL);c.path([(X-.07*s,yb-.24*s),(X,yb-.36*s),(X+.07*s,yb-.24*s)],1,7,YL)
    c.path([(.24,yb),(.24,yb-.62)],kk(u,2.6,.4),5);c.words('x2',.17,.62,120,RD,kk(u,3.0,.15))

# ----------------------------------------------- the giant's world: q['lay']
@fx
def gl(o,t,n,q,W,H,MM):   # in front of him
    L=q['lay'];v=GV(q,t,W,H);pal=L.get('pal','warm')
    if 'haze' in L:o=haze(o,v,*L['haze'],W,H)
    if 'sea' in L:o=sea(o,v,L['sea'],t,W,H,L.get('sc',('E88A7A','A85A94','5A3A86')),1,L.get('sa',.94));o=[o:=rings(o,v,x,L['sea']-.012,t,W,H,.13) for x in L.get('legs',())][-1] if L.get('legs') else o
    for c_ in L.get('cityf',()):o=city(o,v,*c_)
    o=clouds(o,v,L.get('front',()),t,W,H,pal)
    for i,(x,z,s,a,sp) in enumerate(L.get('heli',())):
        X,Y,k=v(x+a*math.sin(t*sp+i*2),z+.03*math.sin(t*1.3+i),1.);o=heli(o,X,Y,s,t+i,W,1 if math.cos(t*sp+i*2)*a*sp>0 else -1)
    if 'crowd' in L:
        _,_,_w=gc(q,0);x,z,w=gc(q,t);dy=(z-gc(q,0)[1])*L.get('cp',2.2)/w*W/H;o=crowd(o,t,L['crowd'],W,H,L.get('seed',1),0,dy,_w/w)
    return o
def gl_back(o,t,n,q,W,H,MM):
    L=q['lay'];v=GV(q,t,W,H)
    if q['set']=='skysun':o[:]=dusk(v,W,H,L.get('sun',(-.95,.42)),t)
    if 'land' in L:
        _,y,_=v(0,L['land'],1.);y=max(0,int(y));k=np.linspace(0,1,max(1,H-y),dtype=np.float32)[:,None,None];o[y:]=(rgb('D8A8A8')*(1-k)+rgb('8A6A9C')*k)[:H-y]
    o=clouds(o,v,L.get('back',()),t,W,H,L.get('pal','warm'))
    for c_ in L.get('city',()):o=city(o,v,*c_)
    if 'seab' in L:o=sea(o,v,L['seab'],t,W,H,L.get('sc',('E88A7A','A85A94','5A3A86')),0,1,.8)
    return o
gl.back=gl_back
@fx
def crowdf(o,t,n,q,W,H,MM):   # a crowd in front of an ordinary set
    z=MM[0,0];return crowd(o,t,q['cr'],W,H,q.get('seed',1),(MM[0,2]-(q.get('c',(.5,.5))[0]*W*(1-z)))/W,0,z)
@fx
def crowdb(o,t,n,q,W,H,MM):return o
def crowdb_back(o,t,n,q,W,H,MM):return crowd(o,t,q['crb'],W,H,q.get('seedb',3),0,0,MM[0,0])
crowdb.back=crowdb_back

def dusk(v,W,H,sun,t):   # evening sky by height, with a big low sun
    h,w=H//4,W//4;k=v.W/v.w;y=(np.arange(h)*4+2.);z=(v.H/2+v.dy-y)/k+v.z*.75;S=[(.05,'FFE2A0'),(.35,'FFC684'),(.75,'FB967A'),(1.15,'E0668A'),(1.6,'A24C9A'),(2.1,'62409A'),(2.8,'34308A')];c=np.stack([np.interp(z,[a for a,_ in S],[rgb(b)[i] for _,b in S]) for i in range(3)],1).astype(np.float32);o=np.repeat(c[:,None],w,1)
    X,Y,_=v(sun[0],sun[1],.55);X=X/4;Y=Y/4;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=np.hypot(xx-X,yy-Y)/w;o=o+(rgb('FFE9B0')-o)*np.exp(-(d/.20)**1.2)[...,None]*.75;a=np.arctan2(yy-Y,xx-X);ry=(.5+.5*np.sin(a*11+t*.05))*(.5+.5*np.sin(a*7+1.7-t*.03));o=o+(rgb('FFE0A8')-o)*(ss(ry,.42,.55)*np.exp(-d/.55)*.20)[...,None];o=cv2.resize(o,(W,H),interpolation=cv2.INTER_LINEAR)
    cv2.circle(o,(int(X*4*8),int(Y*4*8)),int(.055*W*8),tuple(float(a) for a in rgb('FFFBE4')),-1,cv2.LINE_AA,3);return o

def tab(W,H,c1='C88A5E',c2='A86A4E'):
    o=np.zeros((H,W,3),np.float32)+rgb(c1);r=np.random.default_rng(3)
    for i in range(7):y=int(i*H/6.3);cv2.line(o,(0,y),(W,y),tuple(float(a) for a in rgb('7A4638')),max(1,int(5*W/1920)));[cv2.line(o,(int(r.uniform(-.1,.9)*W),int(y+r.uniform(.1,.9)*H/6.3)),(int(r.uniform(.2,1.1)*W),int(y+r.uniform(.1,.9)*H/6.3)),tuple(float(a) for a in rgb(c2)),max(1,int(2*W/1920)),cv2.LINE_AA) for _ in range(0)]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);return o*(1.10-.55*np.hypot(xx/W-.42,yy/H-.42))[...,None]
def pil(f,w,h):im=Image.new('RGBA',(w,h),(0,0,0,0));f(ImageDraw.Draw(im),w,h);return np.asarray(im).astype(np.float32)/255
def full(f):M.GS[f.__name__]=f;return f
def shadowed(o,im,x,y,s,rot,W):   # paper with a hard shadow
    sh=np.dstack([np.zeros(im.shape[:2]+(3,),np.float32)+rgb('4A2438'),im[...,3]*.45]);o=paste(o,sh,x+16*W/1920,y+20*W/1920,s,rot);return paste(o,im,x,y,s,rot)
def _gran():
    src=open(os.path.join(M.D0,'sets.py')).read();i=src.index('def granpic');j=src.index('\ndef ',i+5);ns_={'random':__import__('random'),'math':math};exec(src[i:j],ns_);return ns_['granpic']
@full
def b11(n,q,W,H,fr,N):
    u=W/1920;g=_gran();pic=cached('gp',lambda:pil(lambda d,w,h:(g(d,w,h),d.rectangle([0,0,w-1,h-1],outline='#3A2438',width=5)),700,840))
    def env(d,w,h):d.rectangle([0,0,w-1,h-1],fill='#F4E6C8',outline='#3A2438',width=6)
    def flap(d,w,h):d.polygon([(0,0),(w,0),(w/2,h)],fill='#E4CFA6',outline='#3A2438',width=6)
    def flapup(d,w,h):d.polygon([(0,h),(w,h),(w/2,0)],fill='#D8C096',outline='#3A2438',width=6)
    e=cached('env',lambda:pil(env,980,680));fu=cached('fu',lambda:pil(flapup,980,330));fd=cached('fd',lambda:pil(flap,980,390))
    def stamp(d,w,h):d.rectangle([0,0,w-1,h-1],fill='#FFFFFF',outline='#3A2438',width=4);d.rectangle([12,12,w-13,h-13],fill='#4AB6C8');d.ellipse([w*.28,h*.25,w*.72,h*.62],fill='#F2C14E')
    st=cached('st',lambda:pil(stamp,150,180))
    for i in fr:
        t=i/30;o=tab(W,H);cx,cy=.52*W,.56*H;rot=-.05;k=ease((t-1.35)/.45);sl=ease((t-1.0)/.4)
        if t<1.95:
            o=paste(o,fu,cx-0*u,cy-(330+150)*u*sl*1. if 0 else cy-480*u+(1-sl)*900*u,u*sl if 0 else u,0) if sl>0 else o
            if sl>0:o=shadowed(o,np.dstack([e[...,:3]*.90,e[...,3]]),cx,cy+(1-sl)*900*u,u,0,W)
            py=(.50*H if t<1.35 else .50*H-(.28*H)*math.sin(k*math.pi)+(.10*H)*k);o=shadowed(o,pic,cx,py,u*(.92-.10*k),rot*(1-k),W)
            if sl>0 and k>.5:
                c=paste(o.copy(),e,cx,cy+(1-sl)*900*u,u,0);m=int(cy-(-.02)*H);o[m:]=c[m:]
        else:
            z=1+.05*math.exp(-(t-1.95)*9);o=shadowed(o,e,cx,cy,u*z,0,W);f=ease((t-1.95)/.12)
            if t<2.45:o=paste(o,fd,cx,cy-145*u,u*z,0,f)
            else:
                d=t-2.45;o=put(o,text('GRANDAD',90*u,'3A2438','3A2438',0),cx-60*u,cy+30*u,1,-.02,min(1,d/.1));o=put(o,text('Ward 6, City Hospital',46*u,'6A5470','6A5470',0),cx-60*u,cy+120*u,1,-.02,min(1,d/.2));s=1+1.4*math.exp(-d*22);o=paste(o,st,cx+370*u,cy-220*u,u*s,.05,min(1,d/.05))
        z=1.02+.03*t/3.3;yield i,motes(warp(o,zm(z,.5,.5,W,H),W,H),t,W,H,.4,'FFF0C8')
@full
def c05(n,q,W,H,fr,N):
    u=W/1920
    def page(d,w,h):
        r=np.random.default_rng(4);d.rectangle([0,0,w,h],fill='#FFFFFF');y=20;k=0
        while y<h-60:
            if k%9==0:d.rectangle([40,y,40+r.integers(180,380),y+22],fill='#4A4268');y+=44
            else:d.rectangle([40,y,40+int((w-80)*r.uniform(.72,1)),y+11],fill='#A8A2C4');y+=26
            k+=1
    pg=cached('pg',lambda:pil(page,620,5200))
    for i in fr:
        t=i/30;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);o=np.zeros((H,W,3),np.float32)+rgb('5A4AA8');o=np.where(((xx+yy*.6+t*60*u)%(150*u)<75*u)[...,None],rgb('6454B4'),o);x0,y0,w,h=int(.5*W-340*u),int(-20*u),int(680*u),int(1130*u);cv2.rectangle(o,(x0-26*0,0),(x0+w,H),tuple(float(a) for a in rgb('17142A')),-1)
        sc=ease(min(1,t/1.05))**1.2*4300;s0=int(sc);v=pg[s0:s0+900];ph=int(930*u);sr=cv2.resize(v,(w-int(56*u),ph),interpolation=cv2.INTER_AREA)
        sp=max(0,1-abs(t-.55)/.5)
        if sp>.1:sr=cv2.blur(sr,(1,max(1,int(70*sp*u))))
        a,b=x0+int(28*u),int(90*u);bh=min(H-b,sr.shape[0]);o[b:b+bh,a:a+sr.shape[1]]=sr[:bh,:,:3];cv2.rectangle(o,(a,0),(a+sr.shape[1],b),tuple(float(q) for q in rgb('E8503E')),-1);o=put(o,text('Terms and Conditions',40*u,'FFFFFF','FFFFFF',0),.5*W,48*u)
        press=t>1.30;p=.94 if 1.28<t<1.38 else 1;cv2.rectangle(o,(a,int(H-190*u)),(a+sr.shape[1],H),tuple(float(q) for q in rgb('F0ECF8')),-1);bw,bb=int(480*u*p),int(110*u*p);cx,cy=int(.5*W),int(H-95*u);cv2.rectangle(o,(cx-bw//2,cy-bb//2),(cx+bw//2,cy+bb//2),tuple(float(q) for q in rgb('3EB878' if press else '4A7AE0')),-1,cv2.LINE_AA);o=put(o,text('I have read this',46*u,'FFFFFF','FFFFFF',0),cx,cy)
        import fxs;tx=.5*W+(150*u if t<1.1 else 60*u);ty=(H*(.80-.42*((t*2.6)%1)) if t<1.05 else cy+60*u+(24*u if not press else 0));L=lambda P:[(tx+x*u,ty+y*u) for x,y in P];o=fxs.ipoly(o,L([(-46,0),(-40,-34),(-12,-52),(20,-50),(44,-30),(52,6),(70,120),(150,330),(210,760),(-10,760),(-30,330),(-44,120)]),'F6F3FB','17142A',9*u);o=fxs.poly(o,L([(52,6),(70,120),(150,330),(210,760),(120,760),(70,330),(30,110)]),'B6AED2',.9)
        yield i,warp(o,zm(1.0+.03*t,.5,.5,W,H),W,H)
@full
def a09(n,q,W,H,fr,N):
    u=W/1920;Q=M.SH['a03'];src={}
    for i in fr:
        t=i/30;j=min(int(t*30),int(Q['dur']*30)-1);f=None
        for _,f in M.render('a03',W//3,H//3,[j]):pass
        o=np.zeros((H,W,3),np.float32)+rgb('1A1638');z=1.55-.55*ease(t/1.7);cols=7;cw=.235*z;ch=.235*z
        for a in range(-3,4):
            for b in range(-2,3):
                cx=(.5+a*cw*1.05)*W;cy=(.5+b*ch*1.10)*H;w,h=int(cw*W*.94),int(ch*H*.90);x0,y0=int(cx-w/2),int(cy-h/2)
                if x0>W or y0>H or x0+w<0 or y0+h<0:continue
                tint=np.ones(3,np.float32)*(1.0 if (a*3+b*5)%4 else .86);im=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA)*tint;im[::max(2,int(4*u))]*=.93;X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h);k=int(14*u*z);cv2.rectangle(o,(x0-k,y0-k),(x0+w+k,y0+h+k),tuple(float(v) for v in rgb('3A3460')),-1);cv2.rectangle(o,(x0-k,y0-k),(x0+w+k,y0+h+k),tuple(float(v) for v in rgb('0E0B20')),max(1,int(4*u)));o[Y0:Y1,X0:X1]=im[Y0-y0:Y1-y0,X0-x0:X1-x0]
                cv2.rectangle(o,(x0+int(12*u*z),y0+int(12*u*z)),(x0+int(78*u*z),y0+int(40*u*z)),tuple(float(v) for v in rgb('E02A3A')),-1);o=put(o,text('LIVE',int(20*u*1.5),'FFFFFF','FFFFFF',0),x0+45*u*z,y0+26*u*z,z/1.5)
        d=t-.12
        if d>0:o=put(o,text(f'{int(1e9*ease(min(1,d/1.1))):,}',150*u,'FFD75E'),.5*W,.80*H,min(1,.4+d/.1))
        yield i,o
