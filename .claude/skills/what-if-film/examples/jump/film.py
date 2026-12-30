"""The jump, shot by shot, 30 pictures a second.  film.py OUT part parts [names]  (writes only pictures that are missing)"""
import sys,os,math,random,time;from sky import *;from light import lit,load;import city as CT;from PIL import Image,ImageDraw
W,H=1920,1080;FPS=30;SK=Sky(W,H);ez=lambda x:(lambda u:u*u*(3-2*u))(max(0,min(1,x)));out=lambda x,p=3:1-(1-max(0,min(1,x)))**p;lp=lambda a,b,u:a+(b-a)*u
_C={}
def spr(n):
    if n not in _C:
        if n in('ptop','prear','punder'):a=cv2.imread(f'spr/{n}.png',-1).astype(np.float32)/255;_C[n]=a[...,[2,1,0,3]]
        else:_C[n]=np.load(f'spr/{n}.npy')
    return _C[n]
def edge(a,l,p):h,w=a.shape;return np.clip(a-cv2.warpAffine(a,np.float32([[1,0,-l[0]*p],[0,1,l[1]*p]]),(w,h),borderMode=cv2.BORDER_REPLICATE),0,1)
def flatlit(im,mul,l=(.6,.8),rim='CFE3FF',px=7,k=.9,line=4):   # quick light for the plane: colour, bright edge, ink line. straight alpha in, multiplied out
    a=im[...,3];c=im[...,:3]*np.array(mul,np.float32);e=blur(edge(a,np.array(l)/np.hypot(*l),px),.8)*k;c=c+(rgb(rim)-c)*e[...,None]
    A=cv2.dilate(a,np.ones((line*2+1,)*2)) if line else a;A=np.maximum(a,blur(A,.8));c=c*a[...,None]+rgb('060A20')*(A-a)[...,None];return np.dstack([c,A]).astype(np.float32)
_L={}
def near(s,i):
    if not os.environ.get('PV'):return i
    import glob;q=[int(f[-9:-6]) for f in glob.glob(f"{'R2' if s=='fist' else FD}/{s}_*_c.png") if s in('walk','hold','launch','ramp') or os.path.exists(f[:-5]+'n.png')];return min(q,key=lambda k:abs(k-i)) if q else i
def fig(s,i,**k):
    n={'calm':60,'tiny':30,'back':45,'wide':30,'fist':56,'land':122}[s];i=int(i)%n if s in('calm','tiny','back','wide') else min(int(i),n-1);i=near(s,i);c,nn=load('R2' if s=='fist' else FD,s,i);return pm(lit(c,nn,**k))
FD=os.environ.get('FD','R')
def lines(o,L,col='DCEBFF',ss_=2):   # L: (x0,y0,x1,y1,width,alpha) tapered light streaks
    m=np.zeros((H*1,W*1),np.uint8);A=np.zeros((H,W),np.float32)
    for a in sorted(set(round(q[5]*4)/4 for q in L)):
        if a<=0:continue
        m[:]=0
        for x0,y0,x1,y1,w,al in L:
            if round(al*4)/4==a:
                dx,dy=x1-x0,y1-y0;q=math.hypot(dx,dy)+1e-6;nx,ny=-dy/q*w/2,dx/q*w/2;cv2.fillPoly(m,[np.int32(np.array([(x0,y0),(x0+dx*.7+nx,y0+dy*.7+ny),(x1,y1),(x0+dx*.7-nx,y0+dy*.7-ny)])*16)],255,cv2.LINE_AA,4)
        A=np.maximum(A,m.astype(np.float32)/255*a)
    return 1-(1-o)*(1-rgb(col)*A[...,None])
def rays_(o,cx,cy,t,n=90,r0=.12,r1=1.1,sp=1.6,w=5,al=.8,seed=1,ln=.35):   # lines rushing outwards
    r=np.random.default_rng(seed);L=[]
    for i in range(n):
        a=r.uniform(0,6.283);p=(t*sp*r.uniform(.7,1.4)+r.random())%1;q=r0+(r1-r0)*p**2.1;l=ln*q*r.uniform(.4,1.1);c,s=math.cos(a),math.sin(a);L.append((cx+c*q*W*.62,cy+s*q*W*.62,cx+c*(q+l)*W*.62,cy+s*(q+l)*W*.62,w*r.uniform(.3,1.2)*(.3+q),al*r.uniform(.3,1)*min(1,p*5)))
    return lines(o,L)
def slant(o,t,n=36,dx=-.28,sp=2.2,w=4,al=.7,seed=3,ln=(.12,.45),up=1):   # air rushing past while he falls
    r=np.random.default_rng(seed);L=[]
    for i in range(n):p=(t*sp*r.uniform(.7,1.3)+r.random())%1.0;y=(1.35-1.8*p)*H if up else(-.4+1.8*p)*H;x=r.uniform(-.2,1.2)*W+dx*(y-H/2);l=r.uniform(*ln)*H;L.append((x,y+l,x-dx*l*-1*-1,y,w*r.uniform(.4,1.3),al*r.uniform(.3,1)))
    return lines(o,L)
def polar(t,cx,cy,seed=2,k=70):   # streaky mist around a point
    if ('po',seed) not in _C:r=np.random.default_rng(seed);a=r.random((10,k*2)).astype(np.float32);a[:,-1]=a[:,0];a[-1]=a[0];_C['po',seed]=cv2.resize(np.tile(a,(1,1)),(1440,1024),interpolation=cv2.INTER_CUBIC)
    g=_C['po',seed];d=np.hypot(SK.X-cx,SK.Y-cy)+8;an=(np.arctan2(SK.Y-cy,SK.X-cx)/6.2832+.5)*1439;v=(np.log(d/60)*120-t*620)%1023;return cv2.remap(g,an.astype(np.float32),v.astype(np.float32),cv2.INTER_LINEAR)
def rocks():
    if 'rk' in _C:return _C['rk']
    r=random.Random(8);o=[]
    for i in range(10):
        n=r.randint(5,7);P=[(128+r.uniform(70,104)*math.cos(math.tau*j/n+r.uniform(-.25,.25)),128+r.uniform(58,100)*math.sin(math.tau*j/n+r.uniform(-.25,.25))) for j in range(n)];c=(128+r.uniform(-22,22),128+r.uniform(-22,22));im=Image.new('RGBA',(512,512));d=ImageDraw.Draw(im)
        for j in range(n):
            a,b=P[j],P[(j+1)%n];m=math.atan2((a[1]+b[1])/2-c[1],(a[0]+b[0])/2-c[0]);l=math.cos(m+2.3);f=('8FA4E2','5A6AAE','37427E','242B5C')[0 if l>.55 else 1 if l>0 else 2 if l>-.6 else 3];d.polygon([(2*x,2*y) for x,y in(a,b,c)],fill=tuple(int(f[k:k+2],16) for k in(0,2,4))+(255,))
        d.line([(2*x,2*y) for x,y in P+P[:2]],fill=(9,11,32,255),width=16,joint='curve');[d.line([(2*c[0],2*c[1]),(2*p[0],2*p[1])],fill=(9,11,32,255),width=5) for p in P];o.append(pm(np.asarray(im.resize((256,256),Image.LANCZOS)).astype(np.float32)/255))
    _C['rk']=o;return o
def chips(o,L,tint=None,ta=0):   # (x,y,size,rot,kind)
    for x,y,s,a,k in L:o=paste(o,rocks()[k%10],x,y,s/200,a,1,tint,ta,mul=True)
    return o
def shake(o,a,i,seed=0):
    if a<.4:return o
    r=random.Random(i*13+seed);z=1+2.6*a/H;return cv2.warpAffine(o,np.float32([[z,0,W/2*(1-z)+r.uniform(-a,a)],[0,z,H/2*(1-z)+r.uniform(-a,a)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def add(o,c,m):return 1-(1-np.clip(o,0,1))*(1-rgb(c)*np.clip(m,0,1)[...,None])
def figglow(o,s,x,y,sc,rot,px=22,k=.5,c='9CC4FF'):
    a=np.zeros_like(o);g=np.dstack([np.zeros(s.shape[:2]+(3,),np.float32)+1,s[...,3:]]);g[...,:3]*=s[...,3:];m=paste(a,g.astype(np.float32),x,y,sc,rot,mul=True)[...,0];return add(o,c,blur(m,px)*k+blur(m,px*.22)*k*.7)
# ------------------------------------------------------------------ shots
def A(i,n):   # straight up out of the street, through the clouds
    t=i/FPS;D=n/FPS
    if 'cA' not in _C:
        _C['cA']=CT.City(2,gap=10,hs=(36,95),ys=(-60,110));r=random.Random(5);_C['clA']=[]
        for j in range(150):h=260*math.exp(r.uniform(0,2.75));a=r.uniform(0,6.28);d=h*r.uniform(.10,.62)+60;_C['clA'].append((d*math.cos(a),d*math.sin(a)*1.0+h*.12,h,h*r.uniform(.24,.42)+40,r.choice(['ball0','ball1','ball2','ball3','ball4','ball1','pileL0','pileR1']),r.uniform(-.6,.6)))
        _C['clA'].sort(key=lambda q:-q[2])
    z=2+10*(math.exp(1.24*t)-1);pt=lp(80,57.5,ez((t-1.2)/(D-1.5)));cam=CT.Cam((0,0,z),0,pt,7*(1-ez(t/3)),lp(86,78,ez(t/D)));el=math.radians(57.5);md=np.array([0,math.cos(el),math.sin(el)]);mx,my,mz=cam.pr(md,True);R=cam.f*lp(.095,.140,ez((t-1.8)/2.4))
    u=ez((t-1)/2.6);o=SK.grad('081038','122664',('2B52AA','3F6CC8')[t>9],.5);o=SK.stars(o,0,t*60,t,1)
    o=SK.moonlight(o,mx,my,R,glow=.9,ringa=.5)
    for x,y,h,s,k,a in _C['clA']:
        dz=h-z
        if dz<s*.10:continue
        X,Y,q=cam.pr((x,y,h))
        if q<s*.12:continue
        sc=s*cam.f/q/1000;fd=ez((q-s*.12)/(s*.5))*ez((z-20)/60+.35);hz=np.clip(q/3200,0,.75);o=paste(o,spr(k),X,Y,sc,a,fd,'2A56B4',float(hz),mul=True)
    if z<210:o=_C['cA'].draw(cam,o,sun=(0,.75,.3),fog='1E3A86',ground=False,fd=240,amb=.70)
    vx,vy,_=cam.pr((0,0,1),True);sp=ez((t-.7)/1.0);o=rays_(o,vx,vy,t,70,.10,1.15,1.5,5,.75*sp)
    r=np.random.default_rng(7);B=[]
    for j in range(46):   # loose paper and glass in the street
        x,y,h=r.uniform(-9,9),r.uniform(-8,16),r.uniform(3,70);h2=h+t*3
        if h2<z+1:continue
        X,Y,q=cam.pr((x+math.sin(t*2+j),y,h2));s=cam.f*.30/q
        if 2<s<90 and 0<X<W and 0<Y<H:a=t*4+j;P=np.array([(-1,-.6),(1,-.7),(.9,.6),(-1,.7)])*s*[abs(math.cos(a*1.3))*.8+.2,1];c,n_=math.cos(a),math.sin(a);B.append((np.int32((P@np.array([[c,n_],[-n_,c]])+[X,Y])*16),('CFE0FF','8FA6E0','EDF3FF')[j%3]))
    for P,c in B:cv2.fillPoly(o,[P],tuple(float(q) for q in rgb(c)),cv2.LINE_8,4)
    k=ez((t-1.0)/1.2)*.10+.10*ez((t-3.2)/.8);o=radial(o,vx,lp(vy,my,ez((t-3)/1)),k,11)
    m=ez((t-3.55)/.75);p=polar(t,mx,my);o=o*(1-m*.92)+(rgb('4C86EC')+(rgb('BFD9FF')-rgb('4C86EC'))*(np.clip((p-.35)*1.5,0,1)*m)[...,None])*m*.92;o=add(o,'8FBEFF',np.exp(-np.hypot(SK.X-mx,SK.Y-my)/(300))*m*.7);return o
def P(i,n):   # the plane crosses the moon
    t=i/FPS;D=n/FPS;q=out(t/D,2.2);cx,cy=960,lp(520,505,q);R=lp(158,250,q);o=SK.stars(SK.grad('0A1650','18348A','3566C6',.6),-t*14,0,t);o=SK.moonlight(o,cx,cy,R)
    r=np.random.default_rng(3);m=np.zeros((H,W),np.float32)
    for j in range(9):x=(r.uniform(-.1,1.1)*W-t*46*(1+j%3));y=r.uniform(.10,.78)*H;l=r.uniform(120,330);cv2.ellipse(m,(int(x),int(y)),(int(l),int(r.uniform(5,12))),r.uniform(-4,4),0,360,1,-1);cv2.ellipse(m,(int(x+l*.4),int(y-8)),(int(l*.5),int(r.uniform(4,10))),0,0,360,.8,-1)
    m*=1-ss(np.hypot(SK.X-cx,SK.Y-cy),R*1.1,R*.95) if 0 else 1;m=blur(cv2.GaussianBlur(m,(0,0),7,sigmaY=2.2),1);o=add(o,'8FB6F2',m*.34)
    for k,x,y,s,g in(('pileR2',60,850,.62,.35),('pileL1',1840,830,.66,.35),('pileL0',190,1060,.86,.6),('pileR0',1720,1070,.90,.6),('pileL2',640,1240,.6,.8),('pileR1',1290,1250,.62,.8)):z=1+.30*q*g;o=paste(o,spr(k),960+(x-960)*z-t*10*g,540+(y-540)*z,s*z,0,1,'2E5ABA',.22 if g<.5 else 0,mul=True)
    x=cx+R*lp(.62,-.22,t/D)+30;y=cy+math.sin(t*2)*3;w=R*1.5;L=[(x+w*.42+r.uniform(0,40),y+dy*w,x+w*r.uniform(1.3,3.6),y+dy*w,r.uniform(2,5),r.uniform(.25,.7)) for dy in(-.36,-.23,-.08,-.03,.04,.10,.24,.37)];o=lines(o,L,'BBD6FF')
    if 'pt' not in _C:im=spr('ptop').copy();im[...,:3]=im[...,:3]*.10+rgb('060A22')*.9;_C['pt']=flatlit(im,(1,1,1),(-.2,1),'5E86D8',5,.55,2)
    o=paste(o,_C['pt'],x,y,w/900,.012*math.sin(t*1.7),mul=True)
    m=1-ez(t/.55);p=polar(t+4.5,cx,cy);o=o*(1-m)+(rgb('5C8CE0')+(rgb('CFE3FF')-rgb('5C8CE0'))*np.clip((p-.3)*1.5,0,1)[...,None])*m;return radial(o,cx,cy,.12*(1-ez(t/.6)),11)
def cloudhorizon(o,y,t=0,k=1.):   # a strip of far clouds below a door or ledge
    for j,(s,dy,tn) in enumerate(((.26,0,.45),(.36,60,.28),(.55,150,.1))):
        for q in range(9):n=('pileL0','pileR1','pileL2','pileR0','pileL1')[(q+j)%5];o=paste(o,spr(n),(q*W*.16+j*90-t*(8+10*j))%(W*1.3)-W*.15,y+dy+150*s,s*k,0,1,'3A6CC8',tn,mul=True)
    return o
def rd(n,i):i=near(n,i);a=cv2.imread(f'{FD}/{n}_{i:03d}_c.png',-1).astype(np.float32)/255;a=a[...,[2,1,0,3]];h,w=a.shape[:2];return cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR) if w!=W else a
def B(i,n):   # boots, orange lamp, then moonlight
    t=i/FPS;i=min(i,119);h,l=rd('hold',i),rd('walk',i);X0,SP=-3.52,.92;c=min(X0+SP*t+.5,-.42);sx=lambda x:W/2+(x-c)/1.72*W;door=sx(0)
    o=SK.stars(SK.grad('0A1650','1A3A92','4474D0',.62),t=t);o=add(o,'A9CCFF',np.exp(-((np.hypot(SK.X-door-900,SK.Y+150)-900)/9)**2)*.3);o=cloudhorizon(o,650,t)
    on=(1-ez((t-.55)/.10))+ez((t-.95)/.08)*(1-ez((t-1.55)/.10))+.0;on*=.9+.1*math.sin(t*50);lx=sx(X0+1.0+.7*t*0);pool=np.exp(-((SK.X-lx)/900)**2-((SK.Y-760)/520)**2);nr=np.clip(1-(door-SK.X)/1500,0,1)*(SK.X<door+200)
    A_=h[...,3:];q=h[...,:3]/np.maximum(A_,.02);q=q*(rgb('7484D0')*(.34+.62*nr[...,None]**1.5)+rgb('FF9A48')*(1.15*on*pool)[...,None]);fl=ss(SK.Y,690,730);q=q+rgb('9CC0FF')*((q.mean(-1)>.12)*fl*nr**3*.16)[...,None];o=o*(1-A_)+q*A_
    cam=CT.Cam((0,-4.6,.66),0,-3.55,0,2*math.degrees(math.atan(.5*1.72/4.61)));sh=np.zeros((H,W),np.float32)
    for y0,ph in((-.10,0.),(.10,.5)):
        u=t/1.12+ph;m=math.floor(u);v=u-m;st=1.0304;x=m*st+X0+(0 if v<.6 else .05+(st-.05)*ez((v-.6)/.4));up=0 if v<.6 else math.sin(math.pi*(v-.6)/.4);px,py,_=cam.pr((x+.06-c,y0,0));cv2.ellipse(sh,(int(px),int(py)),(int(215*(1-.25*up)),int(30*(1-.3*up))),0,0,360,.75*(1-.65*up),-1)
    o=o*(1-(blur(sh,9)*(A_[...,0]))[...,None]*.85)
    a=l[...,3];q=l[...,:3]/np.maximum(l[...,3:],.02);q=q*(rgb('8C9CE8')*(.62+.35*ez((t-1.2)/1.5))+rgb('FF9A48')*.42*on);e=blur(edge(a,(.92,.39),8),.8);q=q+(rgb('DCEAFF')-q)*(e*ez((t-1.1)/1.0))[...,None];e=blur(edge(a,(-.85,.5),7),.8);q=q+(rgb('FFA04E')-q)*(e*.95*on)[...,None]
    o=o*(1-l[...,3:])+q*l[...,3:]
    r=np.random.default_rng(5)
    for j in range(16):   # scraps sucked out of the door
        p=((t*r.uniform(.7,1.3)+r.random())%1);x=lp(-.1,1.2,p)*W;y=r.uniform(.15,.85)*H+40*math.sin(p*9+j);s=r.uniform(6,17);a_=p*14+j;P_=np.array([(-1,-.6),(1,-.5),(.8,.6),(-1,.5)])*s;c_,n_=math.cos(a_),math.sin(a_)
        if t>1.3:cv2.fillPoly(o,[np.int32((P_@np.array([[c_,n_],[-n_,c_]])+[x,y])*16)],tuple(float(z) for z in rgb(('C8D8FF','7F93D2','F2C02E')[j%3])),cv2.LINE_8,4)
    return add(o,'7FAEFF',np.exp(-np.abs(door-SK.X)/420)*.20*ez((t-1)/1.2))
def C(i,n):   # he goes
    t=i/FPS;up=max(0,t-.34);o=SK.stars(SK.grad('091348','17338C','3E6EC8',.75),0,-900*up*up,t);o=add(o,'A9CCFF',np.exp(-((np.hypot(SK.X-1750,SK.Y+260+500*up)-700)/8)**2)*.4+np.exp(-np.hypot(SK.X-1750,SK.Y+260)/700)*.45)
    h=rd('ramp',0);q=h[...,:3]/np.maximum(h[...,3:],.02)*rgb('8494E0')*1.0;o=o*(1-h[...,3:])+q*h[...,3:];l=rd('launch',min(i,25));a=l[...,3]
    s=blur(cv2.warpAffine(a,np.float32([[1.1,0,-90],[0,.22,H*.70]]),(W,H)),10)*(SK.Y>880)*max(0,1-up*5);o=o*(1-s[...,None]*.6)
    r=np.random.default_rng(2);CH=[]
    if up>0:
        for j in range(44):
            sd=-1 if j%2 else 1;x=960+sd*570*.75*1.0+r.normal()*60;vx,vy=r.normal()*620,-r.uniform(200,1250);x+=vx*up;y=930+vy*up+900*up*up;s_=r.uniform(8,34);a_=j+up*r.uniform(-20,20)
            if j%3==0:P_=np.array([(-1,-.45),(1,-.45),(1,.45),(-1,.45)])*s_;c_,n_=math.cos(a_),math.sin(a_);p=np.int32((P_@np.array([[c_,n_],[-n_,c_]])+[x,y])*16);cv2.fillPoly(o,[p],tuple(float(z) for z in rgb('F2C02E')),cv2.LINE_8,4);cv2.polylines(o,[p],True,(.05,.06,.14),3,cv2.LINE_8,4)
            else:CH.append((x,y,s_*1.6,a_,j))
    q=l[...,:3]/np.maximum(l[...,3:],.02)*rgb('98A6EE');e=blur(edge(a,(.8,.6),8),.8);q=q+(rgb('DCEAFF')-q)*e[...,None];o=o*(1-l[...,3:])+q*l[...,3:];o=chips(o,CH)
    if up>0:
        L=[]
        for sd in(-1,1):
            for j in range(26):an=-math.pi*r.random();q=out(up/.35);r0=40+520*q*r.uniform(.4,1);l_=(60+260*r.random())*(1-q)+4;x,y=960+sd*430,955;L.append((x+math.cos(an)*r0*1.5,y+math.sin(an)*r0*.7,x+math.cos(an)*(r0+l_)*1.5,y+math.sin(an)*(r0+l_)*.7,14*(1-q)+1,1))
        o=lines(o,L,'F2F7FF')
    return shake(dirblur(o,0,min(70,up*260)) if up>.12 else o,14*math.exp(-up*9)*(up>0),i)
def Dd(i,n):   # under the plane, then one small person in front of the moon
    t=i/FPS;D=n/FPS;q=ez(t/1.7);w=ez((t-(D-1.05))/1.05);mx=lp(lp(1880,1000,q),400,w)-20*t;my=lp(lp(40,330,q),60,w)-6*t;R=lp(300,372,ez(t/4))
    o=SK.stars(SK.grad('0A1650','17358F','2F5EBE',.7),(mx-960)*.4,(my-300)*.4,t);o=SK.moonlight(o,mx,my,R,ring=2.3)
    u=(t-.9)/(D-.9-.75)
    if t>.75:
        ph=t*FPS*1.0;x=mx+R*lp(-.35,.42,u);y=my+R*lp(-.55,.02,u);sc=lp(.055,.075,max(0,u))
        z=max(0,(t-(D-.80))/.80)
        if z>0:sc*=math.exp(z*3.9);x=lp(x,1330,ez(z*1.1));y=lp(y,760,z**2.2)
        s=fig('tiny',ph,l=(mx-x,y-my) if z<.05 else (-.8,.6),sil=.85*(1-ez(z*2)),rim=1,edgew=1+3*(1-ez(z*2)));rot=lp(.5,-.35,max(0,min(1,u)))+.25*math.sin(t*2)
        if z>.25:o=figglow(o,s,x,y,sc,rot,16,.35)
        f=o.copy();f=paste(f,s,x,y,sc,rot,mul=True)
        if z>.5:f=dirblur(f,60*(z-.5),110*(z-.5))
        o=f
    if t<1.45:
        if 'pu' not in _C:_C['pu']=flatlit(cv2.resize(spr('punder'),(2080,1920),interpolation=cv2.INTER_AREA),(.50,.58,.92),(.95,.3),'E2EDFF',13,.95,5)
        p=t/1.45;x=lp(1000,-150,p**1.15);y=lp(2050,-1500,p**1.05);o2=paste(o,_C['pu'],x,y,1.38,-.10-.10*p,mul=True);o=dirblur(o2,-9,-34) if p>.05 else o2
        b=((t*3)%1)<.25;o=add(o,'FF5040',np.exp(-np.hypot(SK.X-x-850,SK.Y-y+120)/16)*b)
    return shake(o,7*math.exp(-((t-.75)/.4)**2),i)
def floorcam(cam,h,scale,o,fog='2F5CB8',fd=2100,off=(0,0)):   # endless cloud floor below the camera
    if 'fl' not in _C:
        a=cv2.resize(spr('top1'),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA);b=cv2.resize(spr('top0'),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA);h_,w_=a.shape[:2];b=np.roll(b,w_//2,1);c=a[...,:3]+(1-a[...,3:])*(b[...,:3]*.75+(1-b[...,3:]*1)*rgb('101C58'));c=np.concatenate([c,c[:,::-1]],1);c=np.concatenate([c,c[::-1]],0);M=[c]
        for _ in range(4):M.append(cv2.resize(M[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        _C['fl']=M
    D=cam.rays();up=D[2]/np.sqrt(D[0]**2+D[1]**2+D[2]**2);z=np.where(up>-.03,np.exp(-np.clip(up,0,None)/.10),0)[...,None];o=o*(1-z)+rgb(fog)*z
    t=np.where(D[2]<-1e-3,-h/np.minimum(D[2],-1e-3),1e9);m=t<40000;M=_C['fl'];hh,ww=M[0].shape[:2];x=(t[m]*D[0][m]+off[0])/scale;y=(t[m]*D[1][m]+off[1])/scale;px=t[m]/cam.f/np.maximum(.12,-D[2][m])**.5/scale*ww
    c=CT.samp(M,x,y*ww/hh,px);f=1-np.exp(-t[m]/fd);o[m]=c*(1-f[:,None])+rgb(fog)*f[:,None];return o
def E(i,n):   # over his shoulder
    t=i/FPS;D=n/FPS;cam=CT.Cam((0,0,0),t*3,-21-3*t,-17+4*t,66);o=SK.stars(SK.grad('0A1650','122A78','1D3F98',.5),t=t);o=floorcam(cam,900-330*t,2600,o,off=(0,500*t));_,hy,_=cam.pr((0,1,0),True)
    o=slant(o,t,30,-.25,2.6,7,.75,ln=(.25,.8));s=fig('back',i,l=(-.5,.9),dark=.62);x,y=lp(1020,930,t/D)+6*math.sin(t*23),lp(700,640,out(t/D))+7*math.sin(t*19);sc=lp(1.12,1.02,t/D);o=figglow(o,s,x,y,sc,.03*math.sin(t*5),20,.35);o=paste(o,s,x,y,sc,.03*math.sin(t*5),mul=True);return slant(o,t+.4,7,-.25,3.2,13,.5,seed=9,ln=(.5,1.1))
def F(i,n):   # from far above: a dot between two walls of cloud
    t=i/FPS;D=n/FPS;q=out(t/D,2.4);o=np.zeros((H,W,3),np.float32)+rgb('0A1344');g=np.exp(-((SK.X*.5+SK.Y-1150)/560)**2);o=o*(1-.0*g[...,None])
    a=.06*t;zf=lp(1.35,.86,q);o=paste(o,spr('top0'),960-30*t,560+46*t,.98*zf,-.10+a*.3,1,'12226A',.42,mul=True)
    m=np.zeros((H,W),np.float32);r=np.random.default_rng(4)
    o=paste(o,spr('top1'),960+20*t,540+120*t,1.02*lp(1.75,1.0,q),-.02+a*.5,mul=True)
    x,y=lp(720,960,q),lp(820,520,q);sc=lp(.17,.105,q);s=fig('tiny',i*1.3,l=(-.6,.7),dark=.95);o=add(o,'8FBCFF',np.exp(-(np.hypot(SK.X-x,SK.Y-y)/95)**2)*.42);o=figglow(o,s,x,y,sc,.6+t*.9,7,1.,'E6F1FF');o=paste(o,s,x,y,sc,.6+t*.9,mul=True)
    for j in range(7):
        x,y=r.uniform(.1,.9)*W+60*t,((r.random()+t*.55*r.uniform(.8,1.3))%1.5-.25)*H;l=r.uniform(160,420);cv2.line(m,(int(x),int(y)),(int(x+l*.42),int(y-l)),float(r.uniform(.2,.5)),int(r.integers(14,40)),cv2.LINE_8)
    o=add(o,'9CC0F6',blur(cv2.GaussianBlur(m,(0,0),10),5)*.55);k=1-ez(t/.40);return dirblur(o,80*k,-150*k) if k>.03 else o
def G(i,n):   # the plane leaves
    t=i/FPS;D=n/FPS;q=out(t/D,1.7);cx,cy,R=985,330,142;o=SK.stars(SK.grad('18327E','3058AE','6C98DC',.62),t=t);o=SK.moonlight(o,cx,cy,R,ring=2.2,glow=1.05,ringa=.75)
    for j,(k,y,s,sp,tn) in enumerate((('sea1',640,.62,5,.42),('sea3',690,.78,9,.30),('sea0',765,.95,15,.18),('sea2',860,1.2,24,.08),('sea4',985,1.5,40,0))):
        for m in(-1,0,1):o=paste(o,spr(k),960+m*2650*s*.93+(j%2)*500*s-t*sp*3*(1 if j%2 else -1)*.4,y+t*sp*.5+70*s,s,0,1,'5C88D2',tn,mul=True)
        if j==2:
            z=lp(.86,.36,q);x,y=lp(1010,990,q),lp(585,560,q);M=np.zeros((H,W),np.float32)
            for sd in(-1,1):P_=np.array([(x+sd*150*z,y+8*z),(x+sd*330*z+sd*60,H+40),(x+sd*330*z+sd*230,H+40),(x+sd*172*z,y+8*z)]);cv2.fillPoly(M,[np.int32(P_)],1.)
            MT=blur(M,16)*np.clip((SK.Y-y)/260,0,1)*(1-ss(SK.Y,830,1080))*.42
            if 'pr' not in _C:im=spr('prear');w=ss(im[...,0]-im[...,2],.10,.25);b=im.copy();b[...,:3]=im[...,:3]*np.array([.36,.42,.70],np.float32)*(1-w[...,None])+im[...,:3]*w[...,None];_C['pr']=flatlit(b,(1,1,1),(0,1),'DCEAFF',6,.8,3)
            o=add(o,'B9D4FF',MT);o=paste(o,_C['pr'],x,y,z,.01*math.sin(t*2),mul=True);o=add(o,'FF9A50',np.exp(-np.hypot(SK.X-x,(SK.Y-y-60*z))/(58*z+6))*.55)
            for sd,c in((-1,'FF5A48'),(1,'6CF0D0')):o=add(o,c,np.exp(-np.hypot(SK.X-x-sd*835*z,SK.Y-y+18*z)/7)*(((t*1.6+sd*.2)%1)<.5)*1.)
    return o
def bgcity():
    if 'bg' not in _C:
        c=CT.City(9,gap=13,hs=(18,60),ys=(-160,240));r=random.Random(2)
        for j in range(60):x,y=r.uniform(-190,190),r.uniform(-120,230);abs(x)>42 and c.add(x,x+r.uniform(14,26),y,y+r.uniform(14,26),r.uniform(12,60),r.randint(0,4),r.uniform(0,9))
        cam=CT.Cam((0,-40,300),12,-66,18,64,2400,1500);g=np.zeros((1500,2400,3),np.float32)+rgb('142A74');g=c.draw(cam,g,sun=(.4,.2,.8),fog='3A6CCC',fd=420,amb=.75);_C['bg']=np.dstack([blur(g,7),np.ones((1500,2400),np.float32)]).astype(np.float32)
    return _C['bg']
def Hh(i,n):   # eyes shut
    t=i/FPS;D=n/FPS;e=ez((t-(D-.75))/.75);o=np.zeros((H,W,3),np.float32);o=paste(o,bgcity(),960-30*t,540+18*t,lp(1.0,1.30,t/D)+.5*e*e,.05*t+.25*e,mul=True)
    o=add(o,'5E96F4',np.exp(-np.hypot((SK.X-1500)/760,(SK.Y-240)/520)**2)*.75);r=np.random.default_rng(6)
    for j in range(8):
        p=((t*.36*r.uniform(.8,1.3)+r.random())%1);x=(.02 if j%2 else .98)*W+r.normal()*220;y=lp(1.5,-.6,p)*H;im=spr(('pileL0','pileR1','ball2')[j%3])
        if ('sb',j%3) not in _C:_C['sb',j%3]=blur(cv2.resize(im,None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA),5)
        o=paste(o,_C['sb',j%3],x,y,r.uniform(1.3,2.4),r.uniform(-.4,.4),.55,'6E9CEA',.45,mul=True)
    CH=[]
    for j in range(9):p=((t*r.uniform(.35,.6)+r.random())%1);CH.append((r.uniform(.02,.98)*W,lp(1.2,-.25,p)*H,r.uniform(50,150),t*r.uniform(-3,3)+j,j))
    k=np.zeros((H,W,3),np.float32);kk=chips(np.zeros((H,W,3),np.float32),CH);al=(kk.sum(-1)>0).astype(np.float32);kk=blur(kk*.35,9);al=blur(al,9)[...,None];o=o*(1-al)+kk
    o=slant(o,t,26,-.10,1.5,4,.5,ln=(.08,.30));s=fig('calm',i,l=(.75,.65),dark=.80,shine=1.);sc=lp(.76,.92,ez(t/D))*(1-.45*e);x=lp(930,980,ez(t/D))+14*math.sin(t*1.3);y=lp(560,590,ez(t/D))+12*math.sin(t*1.9);rt=.03*math.sin(t*1.1)+2.6*e*e
    o=radial(o,x,y,.16*e,11);o=figglow(o,s,x,y,sc,rt,26,.42);o=paste(o,s,x,y,sc,rt,mul=True);o=slant(o,t+.3,9,-.10,2.0,8,.45,seed=12,ln=(.3,.7));return radial(o,x,y,.05*e,9)
def J(i,n):   # between the dead towers
    t=i/FPS;D=n/FPS
    if 'cJ' not in _C:_C['cJ']=CT.City(14,gap=15,hs=(46,96),ys=(-25,190))
    z=58*math.exp(-t*.95)+4;cam=CT.Cam((lp(-3,2,t/D),-24,z),4,lp(24,31,t/D),-9+5*t,72);o=SK.stars(SK.grad('0A1238','1A2F74','35589E',.7),t=t);o=add(o,'8FB6F8',np.exp(-np.hypot((SK.X-960)/800,(SK.Y-250)/520)**2)*.35);o=_C['cJ'].draw(cam,o,sun=(0,.9,.5),fog='2C4C98',fd=150,ground=True,amb=.62,dark=.9)
    r=np.random.default_rng(3);CH=[];C2=[]
    for j in range(46):p=(r.random()+t*.42*r.uniform(.6,1.4))%1.2-.1;s=r.uniform(14,60)*(2.4 if j%11==0 else 1);(C2 if j%11==0 else CH).append((r.uniform(0,1)*W+50*math.sin(j+t),lp(1.1,-.1,p)*H,s,t*r.uniform(-4,4)+j,j))
    o=chips(o,CH,'142048',.45);x,y=lp(880,960,ez(t/D))+10*math.sin(t*15),lp(330,520,ez(t/D))+8*math.sin(t*12);sc=lp(.34,.86,(t/D)**1.8);s=fig('wide',i,l=(.2,1),dark=.62,rim=1);o=radial(o,x,y,.05+.05*t/D,9);o=figglow(o,s,x,y,sc,.06*math.sin(t*3),34,.75,'CFE4FF');o=paste(o,s,x,y,sc,.06*math.sin(t*3),mul=True)
    o=rays_(o,x,y,t,46,.22,1.1,1.5,5,.6,4);return shake(chips(o,C2,'0A1030',.6),3.5,i)
def Kk(i,n):   # eyes open
    t=i/FPS;D=n/FPS;o=SK.grad('0E1C56','1C3C92','3A6AC4',.6);p=polar(t*.8,960,420,5);o=o*(1-.55*ss(p,.45,.9)[...,None])+rgb('0A1240')*.55*ss(p,.45,.9)[...,None];o=rays_(o,960,430,t,60,.30,1.1,1.8,8,.7,2)
    s=fig('fist',i,l=(.7,.75),dark=.88);k=out(t/.16);sc=lp(.72,1.06,k)+.03*t;x,y=960,lp(600,556,k);o=figglow(o,s,x,y,sc,0,24,.4);f=paste(o.copy(),s,x,y,sc,0,mul=True);o=radial(f,960,430,.32*(1-k),13) if k<.98 else f;return shake(slant(o,t,8,-.12,2.6,9,.45,seed=2,ln=(.4,.9)),2.2+9*(1-k),i)
def scene(o,cam,t,moonat,R,dark=1.):
    if 'cL' not in _C:_C['cL']=CT.City(21,gap=17,hs=(22,58),ys=(-20,150),opening=(152,999))
    o=SK.stars(SK.grad('0A1448','1C3E9C','5284DA',.58),t=t);o=SK.moonlight(o,*moonat,R,ring=1.9,ringa=.6);return _C['cL'].draw(cam,o,sun=(0,.55,.6),fog='4676CC',fd=190,amb=.52,dark=dark)
def dustat(o,L):   # (x,y,scale,rot,alpha,kind)
    for x,y,s,a,al,k in L:o=paste(o,spr(f'dust{k%4}'),x,y,s,a,al,'5C80C8',.30,mul=True)
    return o
GY=880
def rub(o,seed,n,y0,y1,s0,s1,gap=0,tint=.0,rise=1):
    r=np.random.default_rng(seed);L=[]
    for j in range(n):
        x=r.uniform(-.05,1.05)*W;v=r.random();d=abs(x-960)/960
        if d<gap*(1-.4*v):continue
        L.append((x,lp(y0,y1,v)-90*d*d*rise+lp(260,0,rise),lp(s0,s1,v)*r.uniform(.6,1.4),r.uniform(0,6),j))
    return chips(o,sorted(L,key=lambda q:q[1]),'141C4A',tint)
def ground(o,k,cx=960,cy=GY):   # broken ring of road: uneven slabs, lit top face, dark side, bright edge
    r=np.random.default_rng(12);S_=[]
    for q in(3,2,1):
        m=(0,13,17,19)[q]
        for j in range(m):
            if q>1 and r.random()<.14:continue
            a=math.tau*(j+r.uniform(-.38,.38))/m;d=(170+q*175)*k*r.uniform(.86,1.16);S_.append((cx+d*math.cos(a)*1.3,cy+d*math.sin(a)*.27,(105+66*q)*k*r.uniform(.55,1.35),r.uniform(.24,.62),a,int(r.integers(0,99))))
    for x,y,w,hh,a,sd in sorted(S_,key=lambda z:z[1]):
        e=np.random.default_rng(sd*7+3);n=int(e.integers(4,7));an=np.sort(np.linspace(0,math.tau,n,endpoint=False)+e.uniform(-.32,.32,n));lean=math.cos(a)*.35+e.uniform(-.15,.15);P_=np.array([(x+math.cos(b)*w*.5*e.uniform(.75,1.1),y+math.sin(b)*w*hh*.42*e.uniform(.75,1.1)-math.cos(b)*w*.5*lean) for b in an]);T=(16+w*.13)*e.uniform(.7,1.4);f=e.uniform(.72,1.12)
        lo=P_+[0,T];hull=cv2.convexHull(np.int32(np.concatenate([P_,lo])*16));cv2.fillPoly(o,[hull],tuple(float(z) for z in rgb('1A2150')),cv2.LINE_8,4);cv2.polylines(o,[hull],True,(.035,.045,.13),7,cv2.LINE_8,4);p=np.int32(P_*16);cv2.fillPoly(o,[p],tuple(float(z*f) for z in rgb('4C5BA4')),cv2.LINE_8,4);cv2.polylines(o,[p],True,(.035,.045,.13),3,cv2.LINE_8,4)
        k_=int(np.argmin(P_[:,1]));u=np.int32(np.array([P_[k_-1],P_[k_],P_[(k_+1)%n]])*16);cv2.polylines(o,[u],False,tuple(float(z) for z in rgb('B4CCFF')),4,cv2.LINE_8,4)
        if sd%3==0:c=P_.mean(0);q_=np.int32(np.array([P_[0],c+e.uniform(-8,8,2),P_[n//2]])*16);cv2.polylines(o,[q_],False,(.06,.08,.2),3,cv2.LINE_8,4)
    return o
def impact(o,x,y,inv=0):
    g=blur((o@np.array([.3,.59,.11],np.float32)),1.4);m=ss(g,.33,.36);r=np.random.default_rng(3);R_=np.zeros((H,W),np.uint8)
    for j in range(110):a=r.uniform(0,6.28);r0=r.uniform(90,260);l=r.uniform(200,1300);w=r.uniform(3,26);c,s=math.cos(a),math.sin(a)*.72;cv2.fillPoly(R_,[np.int32([(x+c*r0,y+s*r0),(x+c*(r0+l)-s*w,y+s*(r0+l)+c*w),(x+c*(r0+l)+s*w,y+s*(r0+l)-c*w)])],255)
    m=np.abs(m-(R_>0)*(np.hypot(SK.X-x,SK.Y-y)>120));m=1-m if inv else m;return rgb('0A0C1E')+(rgb('F2F6FF')-rgb('0A0C1E'))*m[...,None]
def Ll(i,n):   # the landing
    t=i/FPS;ti=.16;d=t-ti;hit=d>=0;z=1.15;cam=CT.Cam((0,-8,z),0,4.5,0,62);mo=(1010,250);o=scene(np.zeros((H,W,3),np.float32),cam,t,mo,205,.95);x,y=960,0;f=min(i,4) if not hit else i;s=fig('land',f,l=(.12,1),dark=.70,face=.86);sc=1.30;y=GY-360*sc*.0-  sc*H*(1.02/ (4.3*9/16))*.5*2*.5+ 0
    fy=GY-(1.02/(4.3/W))*sc   # picture centre so that his feet stand at GY
    r=np.random.default_rng(6)
    if hit:
        k=out(d/.35);o=add(o,'BFD8FF',np.exp(-np.hypot((SK.X-960)/(420+500*k),(SK.Y-GY)/(150+160*k))**2)*.55*math.exp(-d*1.6));Q=[]
        for j in range(26):a=math.pi*(1+r.random());q=out(d/.9,4);v=r.uniform(.5,1.3);Q.append((960+math.cos(a)*lp(60,900,q)*v,GY-30+math.sin(a)*lp(20,300,q)*v,(.20+.62*q)*r.uniform(.6,1.2),r.uniform(0,6)+d*.4,(1-ez((d-.7)/.9))*.95,j))
        o=dustat(o,Q);o=ground(o,lp(.35,1.25,k))
        CH=[]
        for j in range(74):vx,vy=r.normal()*900,-r.uniform(300,1900);s_=r.uniform(16,78);CH.append((960+vx*.12+vx*d,GY-20+vy*d*.9+1500*d*d*.9,s_,j+d*r.uniform(-9,9),j))
        o=chips(o,CH[:46],'16204E',.15)
    else:
        L=[(960+r.normal()*70,-40,960+r.normal()*40,fy-60+r.uniform(-60,60),r.uniform(8,30),r.uniform(.5,1)) for _ in range(20)];o=lines(o,L,'E6F0FF')
    o=figglow(o,s,960,fy,sc,0,24,.5);o=paste(o,s,960,fy,sc,0,mul=True)
    if hit:
        o=chips(o,CH[46:],'0C1338',.25)
        L=[]
        for j in range(40):a=math.pi*(1+r.random());q=out(d/.30);r0=80+820*q*r.uniform(.5,1);l_=(100+420*r.random())*(1-q);L.append((960+math.cos(a)*r0*1.2,GY+math.sin(a)*r0*.6,960+math.cos(a)*(r0+l_)*1.2,GY+math.sin(a)*(r0+l_)*.6,12*(1-q)+1,.9*(1-q)))
        o=lines(o,L,'F2F7FF')
    j=round(d*FPS)
    if j in(0,1):o=impact(o,960,GY-40,j)
    return shake(o,46*math.exp(-d*5) if hit and j>1 else 0,i)
def Mm(i,n):   # straight down on it
    t=i/FPS;q=out(t/.9,3.4)
    if 'st' not in _C:
        cam=CT.Cam((0,40,46),0,-90,0,70,2300,1300);c=CT.City(31,gap=15,hs=(10,26),ys=(0,84));g=c.draw(cam,np.zeros((1300,2300,3),np.float32),sun=(.4,.2,.75),fog='24408C',fd=600,amb=.7);_C['st']=np.dstack([g,np.ones(g.shape[:2],np.float32)]).astype(np.float32)
    o=paste(np.zeros((H,W,3),np.float32),_C['st'],960,540,lp(1.28,1.12,out(t/1.2,2)),.06+.03*t,mul=True);R0=lp(120,640,q);d=np.hypot(SK.X-960,SK.Y-540);o=o*(1-(.55*(1-ss(d,R0*.7,R0)))[...,None]);r=np.random.default_rng(9);L=[]
    for j in range(24):a=math.tau*j/24+r.uniform(-.1,.1);p=(960,540);P_=[p];
    for j in range(20):
        a=math.tau*j/20+r.uniform(-.1,.1);x,y=960,540;P_=[(x,y)]
        for k in range(7):a+=r.uniform(-.35,.35);x+=math.cos(a)*R0*.24;y+=math.sin(a)*R0*.24;P_.append((x,y))
        cv2.polylines(o,[np.int32(np.array(P_)*16)],False,(.03,.04,.12),int(12*(1-j%3*.25)),cv2.LINE_8,4)
    CH=[]
    for j in range(230):a=r.uniform(0,6.28);v=r.random()**.6;CH.append((960+math.cos(a)*R0*v*1.05,540+math.sin(a)*R0*v*1.05,(26+70*v)*r.uniform(.6,1.4)*lp(.7,1.15,q),j+t*r.uniform(-1,1)*3*(1-q),j,v))
    CH.sort(key=lambda c:c[5]);o=chips(o,[c[:5] for c in CH],'1A2458',.12);Q=[]
    for j in range(52):a=math.tau*j/52+r.uniform(-.08,.08);v=r.uniform(.85,1.25);Q.append((960+math.cos(a)*R0*v,540+math.sin(a)*R0*v,(.24+.26*q)*r.uniform(.7,1.3),a+t*.3,1,j))
    o=dustat(o,Q);s=fig('tiny',12,l=(0,1),dark=.9);o=add(o,'CFE2FF',np.exp(-(d/150)**2)*.5);o=paste(o,s,960,540,.10,2.4,mul=True)
    F_=[(960+math.cos(a)*(R0*1.2+v*900*t),540+math.sin(a)*(R0*1.2+v*700*t),110+210*t*v,a+t*3*v,int(a*9)) for a,v in((r.uniform(0,6.28),r.uniform(.6,1.4)) for _ in range(8))];o=chips(o,F_,'080C26',.55);return shake(radial(o,960,540,.10*(1-q),9),26*math.exp(-t*4.5),i)
def Nn(i,n):   # dust falls, he stands up
    t=i/FPS;D=n/FPS;w=ez((t-.25)/1.25);z=lp(1.0,.73,w)*(1+.05*ez((t-1.6)/2.4));cam=CT.Cam((0,-8-3.2*w,1.15),0,lp(4.5,6.5,w),0,62);mo=(975,lp(330,345,t/D));o=scene(np.zeros((H,W,3),np.float32),cam,t,mo,lp(300,268,w)+14*ez((t-1.6)/2.4),.80);r=np.random.default_rng(8);Q=[]
    gy=GY+20;o=add(o,'8FB4F0',np.exp(-((SK.Y-gy+70)/150)**2)*.34)
    for j in range(18):sd=-1 if j%2 else 1;v=r.random();Q.append((960+sd*lp(330,1150,v)+sd*t*r.uniform(8,34),gy-lp(40,210,r.random()*(.4+v)),r.uniform(.42,.95)*(.7+.5*v)*(1+.05*t),r.uniform(0,6)+t*.05*sd,(.92-.10*t),j))
    o=dustat(o,Q);o=rub(o,4,60,gy-60,gy-10,34*z,80*z,.16,.18);o=ground(o,1.30*lp(1,z,.6),960,gy);s=fig('land',34+i,l=(.05,1),dark=.62,face=.84);sc=1.30*z;fy=gy+6-(1.02/(4.3/W))*sc;o=figglow(o,s,960,fy,sc,0,30,.6);o=paste(o,s,960,fy,sc,0,mul=True);o=rub(o,7,46,gy+110,H+40,70,170,.0,.42);o=dustat(o,[(lp(-100,2020,j/6)+t*20*(1 if j%2 else -1),H+130,1.1,j,.55,j) for j in range(7)])
    CH=[];
    for j in range(16):p=(t*.10*r.uniform(.5,1.5)+r.random())%1;CH.append((r.random()*W,lp(-.05,1.0,p)*H,r.uniform(7,24),t*r.uniform(-1,1)+j,j))
    return chips(o,CH,'0E1640',.3)
SH=[('A',A,4.5),('P',P,2.5),('B',B,3.55),('C',C,.85),('D',Dd,4.75),('E',E,1.35),('F',F,3.6),('G',G,2.2),('H',Hh,5.0),('J',J,2.4),('K',Kk,1.85),('L',Ll,1.25),('M',Mm,1.25),('N',Nn,4.0)]
START={};_t=0
for k,f,d in SH:START[k]=_t;_t+=round(d*FPS)
TOTAL=_t
def frame(k,i):
    f,d=[(f,d) for n,f,d in SH if n==k][0];o=f(i,round(d*FPS));raw=k=='L' and 0<=round((i/FPS-.16)*FPS)<2;o=o if raw else finish(bloom(o,.42),START[k]+i,.26);g=START[k]+i;o=o*min(1,(g+1)/10)*min(1,(TOTAL-g)/14);return np.clip(o,0,1)
if __name__=='__main__':
    O,p,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);only=sys.argv[4].split() if len(sys.argv)>4 else [k for k,_,_ in SH];os.makedirs(O,exist_ok=True);cv2.setNumThreads(1)
    J_=[(k,i) for k,f,d in SH if k in only for i in range(round(d*FPS))][p::m] if len(sys.argv)<6 else [(k,int(float(q)*(round(d*FPS)-1))) for k,f,d in SH if k in only for q in sys.argv[5].split()][p::m]
    for k,i in J_:
        fn=f'{O}/{START[k]+i:05d}.png' if len(sys.argv)<6 else f'{O}/{k}_{i:03d}.png'
        if not os.path.exists(fn):t0=time.time();save(frame(k,i),fn+f'.t{p}.png');os.replace(fn+f'.t{p}.png',fn);print(k,i,round(time.time()-t0,1),flush=True)
