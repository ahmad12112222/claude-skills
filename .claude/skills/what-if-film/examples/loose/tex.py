"""Surfaces: a colour picture and a matching height map for each, painted in a few flat tones."""
import numpy as np,cv2,skia
from rig import col,fillp,strk,spline
R=np.random.default_rng(5);N=1024
def nz(n,s,seed=0,o=4):   # seamless soft noise, 0..1
    r=np.random.default_rng(seed);a=np.zeros((n,n),np.float32)
    for k in range(o):
        m=max(2,int(s*2**k));g=r.random((m,m)).astype(np.float32);g=np.pad(g,4,mode='wrap');f=n/m;b=cv2.resize(g,(int((m+8)*f),)*2,interpolation=cv2.INTER_CUBIC);p=int(4*f);a+=b[p:p+n,p:p+n]*.5**k
    return (a-a.min())/(np.ptp(a)+1e-6)
def hx(h):return np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)
def save(n,c,h):cv2.imwrite(f'tex/{n}.png',np.clip(c,0,255).astype(np.uint8)[...,::-1]);h=(h-h.min())/(np.ptp(h)+1e-6);cv2.imwrite(f'tex/{n}_h.png',(h*65535).astype(np.uint16))
def blocks(rows,cols,gap,rnd,jit,off=.5,seed=1):   # rounded stones: distance to the edge and a number for each stone
    r=np.random.default_rng(seed);d=np.zeros((N,N),np.float32);i=np.zeros((N,N),np.int32);y,x=np.mgrid[:N,:N].astype(np.float32);wx=(nz(N,14,seed)-.5)*jit*2;wy=(nz(N,14,seed+9)-.5)*jit*2;y=(y+wy)%N;x=(x+wx)%N;h=N/rows;w=N/cols;ry=np.floor(y/h).astype(int)%rows;sh=(np.arange(rows)%2)*off*w+r.uniform(-.1,.1,rows)*w*(off!=0);X=(x+sh[ry])%N;cx=np.floor(X/w).astype(int)%cols;fy=(y%h)-h/2;fx=(X%w)-w/2
    qx=np.abs(fx)-(w/2-gap-rnd);qy=np.abs(fy)-(h/2-gap-rnd);sd=rnd-np.hypot(np.maximum(qx,0),np.maximum(qy,0))-np.minimum(np.maximum(qx,qy),0);return sd,ry*cols+cx
def tone(id_,n,base,var,seed=2):r=np.random.default_rng(seed);k=r.integers(0,len(var),n);return np.stack([hx(q) for q in var])[k][id_]
def cracks(c,h,n,seed,colr='2A2036',dep=.25):
    S=skia.Surface(N,N);cv=S.getCanvas();r=np.random.default_rng(seed)
    for _ in range(n):
        p=r.uniform(0,N,2);a=r.uniform(0,6.28);P=[p.copy()]
        for _ in range(r.integers(5,14)):a+=r.normal(0,.7);p=p+np.array([np.cos(a),np.sin(a)])*r.uniform(14,40);P.append(p.copy())
        cv.drawPath(spline(P,False,.3),strk('FFFFFF',r.uniform(2,3.6)))
    m=S.toarray()[...,3:].astype(np.float32)/255;c[:]=c*(1-m*.7)+hx(colr)*m*.7;h-=m[...,0]*dep
def cobble():
    d,i=blocks(12,9,5,20,16,.5,3);on=np.clip(d/3,0,1);c=tone(i,108,None,['8E8794','9A93A0','827C8E','A39A9E','8A8698','958A8E','78738A']);t=nz(N,9,4);c=c*(1+.10*(t>.62)-.10*(t<.38))[...,None];hl=(np.clip(d/16,0,1)**.5);c=c*(.80+.20*(hl>.7))[...,None];c=c*on[...,None]+hx('403A52')*(1-on[...,None]);save('cobble',c,hl*on+.12*nz(N,24,6))
def brick():
    d,i=blocks(16,6,4.5,5,5,.5,7);on=np.clip(d/2,0,1);c=tone(i,96,None,['B4614E','BE6C54','A65648','C2745C','9C4F48','B4614E','B4614E']);t=nz(N,6,8);c=c*(1+.07*(t>.6)-.10*(t<.33))[...,None];s=nz(N,40,10);c=np.where((s>.80)[...,None],c*.86,c);c=c*on[...,None]+hx('8D7C7E')*(1-on[...,None]);h=np.clip(d/6,0,1)*.9+.25*(np.random.default_rng(1).random(96)[i])*on+.12*nz(N,30,9);cracks(c,h,5,3);save('brick',c,h)
def plaster():
    t=nz(N,4,20,5);b=nz(N,7,21,3);c=np.ones((N,N,3),np.float32)*hx('E8E2DC');c=c*(1-.05*(t>.55)-.06*(t>.70)+.03*(t<.32))[...,None];h=.3*t+.10*nz(N,60,5);p=(b>.80)+0.;p=cv2.GaussianBlur(p.astype(np.float32),(0,0),1.6);d,i=blocks(16,6,4,4,4,.5,17);br=tone(i,96,None,['B98A76','C09480','AE8070'])*np.clip(d/2,0,1)[...,None]+hx('8D7C7E')*(1-np.clip(d/2,0,1)[...,None]);c=c*(1-p[...,None])+br*p[...,None];e=np.abs(cv2.Laplacian(cv2.GaussianBlur(p,(0,0),2),cv2.CV_32F));e=np.clip(e*14,0,1);c=c*(1-.55*e[...,None])+hx('4A3A4A')*.55*e[...,None];h=h-p*.5+p*.2*np.clip(d/5,0,1);cracks(c,h,9,11,dep=.18);save('plaster',c,h)
def slab():
    d,i=blocks(3,3,4,6,3,.5,30);on=np.clip(d/2,0,1);c=tone(i,9,None,['B7AFB4','C2BABC','ABA3AE','BDB2B2']);t=nz(N,7,31);c=c*(1+.05*(t>.62)-.07*(t<.36))[...,None]*on[...,None]+hx('544C62')*(1-on[...,None]);h=np.clip(d/7,0,1)+.15*t+.3*np.random.default_rng(3).random(9)[i]*on;cracks(c,h,6,33);save('slab',c,h)
def tiles():
    d,i=blocks(10,9,2,16,3,.5,41);y=(np.mgrid[:N,:N][0]%(N/10))/(N/10);on=np.clip(d/2,0,1);c=tone(i,90,None,['B8553F','C4634A','A84B3C','CB6E50']);c=c*(.82+.18*(y>.25))[...,None]*on[...,None]+hx('5A2A34')*(1-on[...,None]);save('tiles',c,on*(.3+y))
def wood():
    y,x=np.mgrid[:N,:N].astype(np.float32);k=np.floor(x/(N/8)).astype(int)%8;f=(x%(N/8));e=np.minimum(f,N/8-f);on=np.clip(e/4,0,1);g=np.sin((x+40*nz(N,3,50)*3)*.22+k*9)+.4*np.sin(x*.7+30*nz(N,2,51));c=tone(k,8,None,['A8794E','B28356','9C6E48','AC7C54'])*(1-.10*(g>.75))[...,None]*on[...,None]+hx('3E2A34')*(1-on[...,None]);save('wood',c,on+.10*g)
def ground():
    t=nz(N,6,60,5);c=np.ones((N,N,3),np.float32)*hx('6E6A80');c=c*(1-.08*(t>.6)+.06*(t<.35))[...,None];s=nz(N,150,61,2);c=np.where((s>.84)[...,None],c*1.14,c);h=.4*t+.35*s;cracks(c,h,8,62,dep=.6);save('asphalt',c,h)
def pic(n,w,h,f):S=skia.Surface(w,h);f(S.getCanvas(),w,h);cv2.imwrite(f'tex/{n}.png',S.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
def R4(x,y,a,b):return skia.Rect.MakeLTRB(x,y,a,b)
def glare(c,w,h,a=.30):
    for x,q in((.08,.16),(.30,.05),(.72,.10)):
        p=skia.Path();p.moveTo(w*x+h*.35,0);p.lineTo(w*(x+q)+h*.35,0);p.lineTo(w*(x+q)-h*.35,h);p.lineTo(w*x-h*.35,h);p.close();c.drawPath(p,fillp('FFFFFF',a))
def window(k):
    r=np.random.default_rng(70+k)
    def f(c,w,h):
        lit=k<4;c.clear(col(['FFD27A','FFBE6A','FFE09A','F6C8E0'][k] if lit else ['5B7FA8','4A6C98','7FA6C4','3E5A86'][k-4]))
        if lit:
            c.drawRect(R4(0,h*.62,w,h),fillp('E88F4E',.55));c.drawRect(R4(w*.55,h*.40,w*.86,h*.66),fillp('A8553E',.8));c.drawPath(spline([(w*.24,h*.50),(w*.34,h*.42),(w*.40,h*.50),(w*.37,h),(w*.22,h)]),fillp('5A2E46',.85)) if k%2 else c.drawCircle(w*.3,h*.3,w*.10,fillp('FFF8DC'))
            cu=['D8604E','4E8A9A','E8E0D0','8A5AB0'][k]
            for a,b in((0,.24),(.78,1)):c.drawPath(spline([(w*a,0),(w*b,0),(w*(b*.8+a*.2),h*.5),(w*b,h),(w*a,h)],True,.4),fillp(cu));[c.drawLine(w*(a+(b-a)*q),0,w*(a+(b-a)*q),h,strk('2A1A34',3,.4)) for q in(.35,.7)]
        else:
            c.drawPath(spline([(0,h*.55),(w*.3,h*.42),(w*.6,h*.55),(w,h*.38),(w,0),(0,0)],True,.6),fillp('A9D0E8',.55));glare(c,w,h,.35)
        for x in(.5,):c.drawLine(w*x,0,w*x,h,strk('F2ECE4' if k%3 else '3A3048',w*.055))
        c.drawLine(0,h*.36,w,h*.36,strk('F2ECE4' if k%3 else '3A3048',w*.05))
    pic(f'win{k}',256,400,f)
def shop(k):
    r=np.random.default_rng(90+k);P=['E8604E','4E9AA8','F2B84A','7FB85A','E8E0D0','6A5AB0','F08A4A','3E6AA8','F6D8A0','D8587E']
    def f(c,w,h):
        c.clear(col(['FFE6A8','FFF0C8','FFD890'][k%3]))
        for j in range(5):
            y=h*(.06+j*.185);x=6.
            while x<w-8:
                a=r.uniform(24,58);b=h*.145*r.uniform(.62,1.);q=P[r.integers(len(P))]
                if r.random()<.86:
                    c.drawRoundRect(R4(x,y+h*.145-b,min(w-6,x+a),y+h*.145),5,5,fillp(q));c.drawRect(R4(x+a*.2,y+h*.145-b*.6,min(w-6,x+a*.8),y+h*.145-b*.35),fillp('FFFFFF',.55))
                x+=a+5
            c.drawRect(R4(0,y+h*.147,w,y+h*.170),fillp('8A4E3A'))
        glare(c,w,h,.22)
    pic(f'shop{k}',900,420,f)
SG=[('LAUNDRY','5CF2C8','17333A'),('NOODLES','FF6FA8','3A1838'),('BOOKS','FFD24A','3A2418'),('PIE SHOP','FF8A4A','381A22'),('RECORDS','7AC8FF','182848'),('OPEN LATE','B98AFF','26184A'),('FISH & CO','6FE0FF','14304A'),('HATS','FFE27A','402038')]
def sign(k):
    n,a,b=SG[k]
    def f(c,w,h):
        c.clear(col(b));F=skia.Font(skia.Typeface('Liberation Sans',skia.FontStyle.Bold()),h*.56);t=F.measureText(n);s=min(1,w*.80/t);c.save();c.translate(w/2-t*s/2,h*.70);c.scale(s,1);p=fillp(a,.45);p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14));c.drawString(n,0,0,F,p);c.drawString(n,0,0,F,fillp(a));c.drawString(n,0,-2,F,fillp('FFFFFF',.55));c.restore();c.drawRoundRect(R4(12,12,w-12,h-12),16,16,strk(a,7))
    pic(f'sign{k}',700,190,f)
def door(k):
    def f(c,w,h):
        b=['3E7A6E','8A3E4A','3E4E8A','B8763A'][k];c.clear(col(b))
        for x in(.10,.55):
            for y,g in((.06,.30),(.42,.24),(.72,.22)):c.drawRect(R4(w*x,h*y,w*(x+.35),h*(y+g)),fillp('FFE0A0' if y<.1 else '000000',1 if y<.1 else .18));c.drawRect(R4(w*x,h*y,w*(x+.35),h*(y+g)),strk('1A1228',5))
        c.drawLine(w*.5,0,w*.5,h,strk('1A1228',5));c.drawCircle(w*.45,h*.56,9,fillp('FFD75E'))
    pic(f'door{k}',240,480,f)
def tower(k):
    r=np.random.default_rng(120+k);B=[('1E2A5E','2A3A78','FFD27A'),('8A4AA8','A862C0','FFC27A'),('1E8A94','2CA6AA','FFE09A'),('B8C0E8','D4DAF6','FFB86A'),('3A3470','4A448A','FFD98A'),('D87A5A','E8946E','FFF0C0')][k]
    def f(c,w,h):
        c.clear(col(B[0]));n,m=10,26
        for j in range(m):
            run=0
            for i in range(n):
                if run<=0:on=r.random()<.22;run=r.integers(1,5)
                run-=1;c.drawRect(R4(w*(i+.10)/n,h*(j+.16)/m,w*(i+.90)/n,h*(j+.80)/m),fillp(B[2] if on else B[1]));0 if on else c.drawRect(R4(w*(i+.10)/n,h*(j+.16)/m,w*(i+.90)/n,h*(j+.36)/m),fillp('FFFFFF',.16))
            c.drawRect(R4(0,h*(j+.90)/m,w,h*(j+1)/m),fillp('000000',.16))
    pic(f'tower{k}',500,1040,f)
if __name__=='__main__':
    for f in(cobble,brick,plaster,slab,tiles,wood,ground):f()
    [window(k) for k in range(8)];[shop(k) for k in range(4)];[sign(k) for k in range(8)];[door(k) for k in range(4)];[tower(k) for k in range(6)]
    L=['cobble','brick','plaster','slab','tiles','wood','asphalt','win0','win1','win5','shop0','sign1','door0','tower1','tower0'];cv2.imwrite('z.png',np.vstack([np.hstack([cv2.resize(cv2.imread(f'tex/{q}.png'),(380,380)) for q in L[i:i+5]]) for i in(0,5,10)]))
