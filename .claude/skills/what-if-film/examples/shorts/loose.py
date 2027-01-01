# ------------------------------------------------ loose: the camera never lands politely, and neither does anybody else
import zlib
CT={};HARD=set();PUNCH={}   # PUNCH: shot -> [(time, zoom, roll, dx, dy)]   a cut without a cut
def cuts9():   # how each shot hands over to the next
    R_9=np.random.default_rng(zlib.crc32(SH[0][0].encode())+len(SH));pool=['whipR','zoom','whipL','spin','hard','tiltU','whipR','zoom','whipL','tiltD','hard','spinL'];i=0
    for n in range(len(SH)-1):
        a,b=SH[n],SH[n+1];force=a[5].get('out')
        if force:CT[n]=force;continue
        if a[0] in HARD or b[5].get('real',b[5].get('post')) or a[5].get('src') or b[5].get('src') or a[1]<.7:CT[n]='hard';continue
        CT[n]=pool[i%len(pool)];i+=1
IN_,OUT_=.20,.13
def look_(cam,pan=0.,tilt=0.):   # turn the head without moving the feet
    a,b=math.radians(pan),math.radians(tilt);L=np.linalg.norm(cam.t-cam.e);f=cam.f*math.cos(a)+cam.r*math.sin(a);f=f*math.cos(b)+cam.u*math.sin(b);return Cam(cam.e,cam.e+f*L,cam.lens,cam.roll)
def wrap9(n):
    nm,d,P,base,drw,o=SH[n];ti=CT.get(n-1,'hard') if n else 'hard';to=CT.get(n,'hard');d=round(d*FPS)/FPS;amp=o.get('wa',30.)
    sg=dict(whipR=(1,0,0,0),whipL=(-1,0,0,0),tiltU=(0,1,0,0),tiltD=(0,-1,0,0),spin=(0,0,1,0),spinL=(0,0,-1,0),zoom=(0,0,0,1),hard=(0,0,0,0))
    a,b=sg[ti],sg[to];P9=PUNCH.get(nm,());orb=0.
    if P is not None and not o.get('src') and d>.8:   # a camera that was standing still now swings round them
        c1,c2=base(.12*d),base(.88*d);L_=np.linalg.norm(c1.t-c1.e);mv=np.linalg.norm(c2.e-c1.e)+.5*np.linalg.norm(c2.t-c1.t);orb=o.get('orbit',17.)*cl(1-mv/(.42*L_+.2))*min(1.,d/1.6)*(-1)**n
    def f(t):
        cam=base(min(t,d+.05));pan=til=rol=0.;z=1.
        u=cl(t/IN_);q=(1-u)**3
        if ti!='hard':
            s=max(0,t-IN_*.55);w=math.exp(-7.5*s)*math.sin(17*s)*(s>0)   # past it, and back
            pan+=a[0]*(-amp*q+3.2*w);til+=a[1]*(-amp*q+3.*w);rol+=a[2]*(-58*q+7*w)+a[0]*(-9*q+4*w);z*=(1-.40*q*a[3])*(1+.085*w*(a[3] or .5))
        elif n:w=math.exp(-9*t)*math.cos(19*t);z*=1+.055*w;rol+=2.2*w*(-1)**n
        if to!='hard':
            v=cl((t-(d-OUT_))/OUT_)**3;pan+=b[0]*amp*v;til+=b[1]*amp*v;rol+=b[2]*58*v+b[0]*9*v;z*=1+1.25*v*b[3]
        for p in P9:   # jump in on a word
            if t>=p[0]:
                e=back((t-p[0])/.16,2.2);rest=p[5] if len(p)>5 else 99;e*=1-ease((t-p[0]-rest)/.25);z*=1+(p[1]-1)*e;rol+=p[2]*e
                if len(p)>3:pan+=p[3]*e;til+=p[4]*e
        drift=o.get('drift',1.);rol+=drift*1.6*math.sin(t*2.1+n*1.7);pan+=drift*.9*math.sin(t*2.7+n);til+=drift*.7*math.sin(t*3.3+n*2.1)
        for k0 in BEAT.get(n,()):
            s=t-k0
            if 0<=s<.3:z*=1+.022*math.exp(-11*s)
        if orb:
            q=(ease(t/d)*2-1)*math.radians(orb);v=cam.e-cam.t;e=cam.t+np.array([v[0]*math.cos(q)-v[1]*math.sin(q),v[0]*math.sin(q)+v[1]*math.cos(q),v[2]+.16*np.linalg.norm(v)*math.sin(q)*2.])*(1.06-.14*ease(t/d));cam=Cam(e,cam.t,cam.lens,cam.roll+math.degrees(q)*.18)
        cam=look_(cam,pan,til) if pan or til else cam;return Cam(cam.e,cam.t,cam.lens*z,cam.roll+rol)
    return f
BEAT={}
def auto_(n):
    nm,d,P,base,drw,o=SH[n]
    if nm in PUNCH or d<2.05 or o.get('src') or o.get('nopunch'):return
    B=[b for b in BEAT.get(n,[]) if .45<b<d-.45] or [d*.45];a=next((b for b in B if b>d*.34),B[-1]);z=next((b for b in B if b>max(d*.66,a+.5)),None);cam=base(a);R=record(n,a,cam);L=sorted([v for v in R.values() if -100<v[0]<1180 and v[2]>250],key=lambda v:-v[2]);pan=til=0.
    if L:X,Y,k=L[0];r=math.radians(cam.roll);hx,hy=X+.72*k*math.sin(r),Y-.72*k*math.cos(r);pan=math.degrees(math.atan((hx-540)/cam.F))*.62;til=-math.degrees(math.atan((hy-860)/cam.F))*.62
    sg=(-1)**n;PUNCH[nm]=[(a,1.30,5*sg,pan,til)]+([(z,.80,-8*sg,-pan*.9,-til*.9)] if z else [])
def loosen():
    if getattr(loosen,'done',0):return
    loosen.done=1;cuts9();T0_=[ST0[n] for n in range(len(SH))]
    for n in range(len(SH)):BEAT[n]=[q[0]-T0_[n] for q in CARDS if T0_[n]<=q[0]<T0_[n]+SH[n][1]]
    for n in range(len(SH)):auto_(n)
    F_=[wrap9(n) for n in range(len(SH))]
    for n in range(len(SH)):q=list(SH[n]);q[3]=F_[n];SH[n]=tuple(q)
# ---- bodies.  where everybody was a moment ago decides how they bend now
REC=None;PREV={};CNT={};NOW=[0.,0.]
_draw0=Pup.draw
def _draw9(s,c,x,y,H_,**p):
    m=c.getTotalMatrix();q=m.mapXY(x,y);k=m.mapRadius(1.)*H_;i=CNT.get(id(s),0);CNT[id(s)]=i+1;key=(id(s),i)
    if REC is not None:REC[key]=(q.x(),q.y(),k);return _draw0(s,c,x,y,H_,**p)
    a=PREV.get(0,{}).get(key);b=PREV.get(1,{}).get(key);t,T=NOW;ph=(id(s)//64)%7
    if s.a['R']>.25:return _draw0(s,c,x,y,H_,**p)
    L=p.pop('loose',1.);sq=0.;lean=tl=sw=0.;hdx=hdy=0.
    if a:
        vx,vy=(q.x()-a[0])/k,(q.y()-a[1])/k
        vx=max(-.5,min(.5,vx));vy=max(-.5,min(.5,vy));sq-=min(.13,abs(vy)*.42);tl-=max(-9,min(9,vx*26));sw-=max(-.5,min(.5,vx*1.6));hdx-=max(-.022,min(.022,vx*.05));hdy+=max(-.02,min(.02,vy*.05))
        if b:
            wx,wy=(a[0]-b[0])/k,(a[1]-b[1])/k;ax,ay=vx-wx,vy-wy;sq+=max(0,min(.20,-ay*.9)) if wy>.02 else 0.;lean+=max(-9,min(9,ax*40))
    if t<.55:sq+=.055*math.exp(-8*t)*math.cos(21*t)   # arriving
    mo=p.get('mouth');o_=mo[0] if isinstance(mo,tuple) else 0.
    hdy+=.010*o_;sq-=.014*o_;tl+=1.5*math.sin(t*3.4+ph)+2.*o_*math.sin(t*15+ph);sq+=.012*math.sin(t*5.2+ph);sw+=.10*math.sin(t*4.1+ph)
    for c_,v in(('squash',sq*L),('tilt',tl*L),('sway',sw*L),('lean',lean*L)):p[c_]=p.get(c_,0.)+v
    h=p.get('hd',(0,0));p['hd']=(h[0]+hdx*L,h[1]+hdy*L);return _draw0(s,c,x,y,H_,**p)
Pup.draw=_draw9
_tiny=skia.Surface(4,4)
def record(n,t,cam):   # draw it somewhere nobody looks, only to see where they stand
    global REC
    REC={};CNT.clear();c=_tiny.getCanvas();c.save()
    try:SH[n][4](c,max(0.,t),X_(c,cam,max(0.,t),None))
    except Exception:pass
    r=REC;REC=None;c.restoreToCount(1);return r
_one0=one
def flow_(n,t,dt):   # which way the whole picture slides in dt
    c=SH[n][3];a,b=c(t),c(t+dt);p=a.e+a.f*3.5;x,y,_,_=a.pt(p);u,v,_,_=b.pt(p);return u-x,v-y
def smear(r,dx,dy):
    L=math.hypot(dx,dy)
    if L<7:return r
    L=min(L,70);n=int(L)|1;k=np.zeros((n,n),np.float32);h=n/2;ux,uy=dx/math.hypot(dx,dy)*h,dy/math.hypot(dx,dy)*h;cv2.line(k,(int(h-ux),int(h-uy)),(int(h+ux),int(h+uy)),1.,1);return cv2.filter2D(r,-1,k/k.sum(),borderType=cv2.BORDER_REPLICATE)
SUB=[1]
def one(n,t,hd=1):
    cam=SH[n][3](t);NOW[:]=[t,ST0[n]+t];PREV[0]=record(n,t-.05,cam) if t>.05 else {};PREV[1]=record(n,t-.10,cam) if t>.10 else {};CNT.clear();r=_one0(n,t,hd);return smear(r,*flow_(n,t,.55/FPS/SUB[0])) if SUB[0]>2 else r
def bspd(n,t):   # how far the fastest body jumps in one frame
    cam=SH[n][3](t);a,b=record(n,t,cam),record(n,t+1/FPS,cam);return max([math.hypot(b[k][0]-a[k][0],b[k][1]-a[k][1])*(a[k][2]>200) for k in a if k in b]+[0.])
_frame0=frame9
def frame9(n,i,cap=1):
    o=SH[n][5];t=i/FPS
    if o.get('src'):return tape(n,i,t)
    if o.get('mb') is None:
        v=max(fspd(n,t)/34,bspd(n,t)/30);v=min(6,int(v));o['mb']=v or 1;SUB[0]=v or 1
        try:return _frame0(n,i,cap)
        finally:o.pop('mb')
    return _frame0(n,i,cap)
def tape(n,i,t):   # the film running backwards
    nm={q[0]:k for k,q in enumerate(SH)};s,u=SH[n][5]['src'](t);r=_frame0(nm[s],int(u*FPS),0).astype(np.float32);g=np.random.default_rng(i);y0=int((i*263)%H)
    for a,h in((y0,90),((y0+800)%H,40),((y0+1400)%H,60)):r[a:a+h]=np.roll(r[a:a+h],int(g.integers(-160,160)),1)*.8+60
    r[...,2]=np.roll(r[...,2],14,1);r[...,0]=np.roll(r[...,0],-14,1);r[::4]*=.82;S=skia.Surface(W,H);c=S.getCanvas();c.clear(0)
    for q in(0,1):
        X=540-230*q+60*math.sin(t*30)+90;p=skia.Path();p.moveTo(X+110,760);p.lineTo(X-110,910);p.lineTo(X+110,1060);p.close();pt=Pt(LN,1,46);pt.setStrokeJoin(skia.Paint.kRound_Join);c.drawPath(p,pt);c.drawPath(p,Pt('FFFFFF'))
    caps(c,ST0[n]+t);m=S.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);A=m[...,3:]/255;return (m[...,:3]*A+r*(1-A)).clip(0,255).astype(np.uint8)
# ---- the word being said lights up
def cards(VO):
    for k,t in VO:
        f,a,b=CUE[k];w=[(q[0],q[1],q[2]) for q in _w[f] if a-.06<=q[1]<b+.02];g=[[]]
        for q in w:
            if g[-1] and (len(' '.join(z[0] for z in g[-1]+[q]))>15 or len(g[-1])>=3 or g[-1][-1][0][-1] in '.,?!'):g.append([])
            g[-1].append(q)
        if k in NOCAP or not g[0]:continue
        for j,q in enumerate(g):CARDS.append([t+q[0][1]-a,t+(g[j+1][0][1] if j+1<len(g) else min(b,q[-1][2])+.22)-a,' '.join(z[0] for z in q).upper(),COLS[f[2:5]],[(z[0].upper(),t+z[1]-a) for z in q]])
    CARDS.sort(key=lambda q:q[0])
    for a,b in zip(CARDS,CARDS[1:]):a[1]=min(a[1],b[0])
def caps(c,T):
    for a,b,s,col,ws in CARDS:
        if not a-.03<=T<b-.03:continue
        u=(T-a+.03)/.13;k=.70+.30*back(u,2.6);f=skia.Font(LIL,108);f.setSkewX(-.08);sp=f.measureText(' ')*1.35;L=[f.measureText(w) for w,_ in ws];tot=sum(L)+sp*(len(L)-1);q=min(1.,950/tot);hv=(zlib.crc32(s.encode())%5-2)*.9;on=max([i for i,(w,t0) in enumerate(ws) if T>=t0-.05]+[0])
        c.save();c.translate(540,CY);c.rotate(hv);c.scale(k*q,k*q);x=-tot/2;D=[]
        for i,(w,t0) in enumerate(ws):z=1+.11*math.exp(-max(0,T-t0)*9)*(i==on)*(T>=t0-.05);D.append((w,x,L[i],z,(('FFE14A' if col=='FFFFFF' else 'FFFFFF') if i==on and len(ws)>1 else col)));x+=L[i]+sp
        for ps in(0,1):
            for w,x0,l,z,cc in D:
                c.save();c.translate(x0+l/2,-8*(z-1)*6);c.scale(z,z)
                if not ps:p=Pt('140836',1,37);p.setStrokeJoin(skia.Paint.kRound_Join);c.drawString(w,-l/2,6,f,p);c.drawString(w,-l/2,0,f,p)
                else:c.drawString(w,-l/2,0,f,Pt(cc))
                c.restore()
        c.restore()
_start0=start
def start(VO_,NAME):
    T=_start0(VO_,NAME);loosen();d=json.load(open(f'tl_{NAME}.json'));d['CT']=[CT.get(n,'hard') for n in range(len(SH))];json.dump(d,open(f'tl_{NAME}.json','w'));return T
