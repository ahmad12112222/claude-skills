"""Puts every shot together at 30 pictures a second: set, shadows, lit people, camera, effects, height counter.   comp.py SHOT OUT [W] ["frames"]   (no frames = writes OUT/SHOT.mp4)"""
import sys,os,json,math,glob,subprocess,cv2,numpy as np
cv2.setNumThreads(1);D0=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D0,os.path.join(D0,'..','jump')]
from sky import rgb,ss,blur,paste,bloom
import light,shotinfo,timeline as TL
from PIL import Image,ImageDraw,ImageFont
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
for f_ in subprocess.run("fc-list | grep -i 'Inter' | grep -i 'black' | grep -vi italic | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.split('\n'):
    if f_ and os.path.exists(f_) and f_.lower().endswith(('ttf','otf')):FONT=f_;break
SH=shotinfo.SHOTS;FG=os.environ.get('FIG','fig');PL=os.environ.get('PLT','pl');CM='cam'
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
def kf(K,t,e=ease):
    if t<=K[0][0]:return K[0][1]
    for (a,b),(c,d) in zip(K,K[1:]):
        if t<c:return b+(d-b)*e((t-a)/(c-a))
    return K[-1][1]
_T={}
def text(s,px,col='FFFFFF',ink='1B1530',w=.14,font=None):   # words with a thick ink line, premultiplied
    k=(s,px,col,ink,w)
    if k in _T:return _T[k]
    f=ImageFont.truetype(font or FONT,int(px*2));q=int(px*2*w);b=f.getbbox(s,stroke_width=q);im=Image.new('RGBA',(b[2]-b[0]+8,b[3]-b[1]+8),(0,0,0,0));ImageDraw.Draw(im).text((4-b[0],4-b[1]),s,font=f,fill='#'+col,stroke_width=q,stroke_fill='#'+ink);im=im.resize((im.width//2,im.height//2),Image.LANCZOS);a=np.asarray(im).astype(np.float32)/255;_T[k]=a.copy();return _T[k]
def put(o,im,x,y,s=1,rot=0,al=1):return paste(o,im,x,y,s,rot,al)
def feet(n):n=int(round(n));return f'{n//12} ft {n%12} in' if n<1200 else f'{n//12:,} ft'
class Fig:   # drawings of one shot, lit once each
    def __init__(s,n,W,H,fd=None,L=(-.55,.75),kw={}):s.n=n;s.W,s.H=W,H;s.fd=fd or FG;s.c={};s.L=L;s.kw=kw;s.ix=np.array(sorted(int(f[-10:-6]) for f in glob.glob(f'{s.fd}/{n}_????_c.png')));s.N=len(s.ix)
    def __call__(s,i):
        i=int(s.ix[np.abs(s.ix-i).argmin()])
        if i not in s.c:
            if len(s.c)>2:s.c.pop(next(iter(s.c)))
            p=f'{s.fd}/{s.n}_{i:04d}';rd=lambda q:cv2.imread(p+q,-1)
            c=rd('_c.png')[...,[2,1,0,3]].astype(np.float32)/255;n=rd('_n.png');sh=rd('_s.png');sh=sh.astype(np.float32)/255 if sh is not None else np.zeros((s.H,s.W),np.float32)
            if c.shape[1]!=s.W:c=cv2.resize(c,(s.W,s.H),interpolation=cv2.INTER_AREA)
            if n is not None:
                n=n[...,[2,1,0,3]].astype(np.float32)/255
                if n.shape[1]!=s.W:n=cv2.resize(n,(s.W,s.H),interpolation=cv2.INTER_NEAREST)
                bb=cv2.boundingRect((n[...,3]>.02).astype(np.uint8));x,y,w,h=bb;q=24;sl=(slice(max(0,y-q),y+h+q),slice(max(0,x-q),x+w+q));c=c.copy()
                if w>3:
                    # the light works in full-frame units, so tell it the true width
                    c[sl]=lit_(c[sl],n[sl],s.W,s.L,**s.kw)
            sh=blur(cv2.resize(sh,(s.W,s.H)),1.6*s.W/1920);s.c[i]=(np.dstack([c[...,:3]*c[...,3:],c[...,3]]),sh)
        return s.c[i]
def lit_(c,n,W,L,**k):
    H0,W0=c.shape[:2];pad=max(0,W-W0);c2=cv2.copyMakeBorder(c,0,0,0,pad,cv2.BORDER_CONSTANT,value=(0,0,0,0));n2=cv2.copyMakeBorder(n,0,0,0,pad,cv2.BORDER_CONSTANT,value=(0,0,0,0));a=dict(l=L,dark=1.,rim=.75,tint='FFFFFF',shine=1.);a.update(k);r=light.lit(c2,n2,**a)[:,:W0];hd=ss(n[...,2],.5,.6)[...,None]*(n[...,3:]>.5);b=k.get('body',.35) if 0 else .35;r[...,:3]=r[...,:3]*(hd+(1-hd)*b)+c[...,:3]/np.maximum(c[...,3:],.02)*(1-hd)*(1-b);return r
def warp(im,M,W,H,bm=cv2.BORDER_REPLICATE):return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=bm)
def zm(z,cx,cy,W,H,dx=0,dy=0,rot=0):
    a=math.radians(rot);c,s=z*math.cos(a),z*math.sin(a);x,y=cx*W,cy*H;return np.float32([[c,-s,x-c*x+s*y+dx],[s,c,y-s*x-c*y+dy]])
def shk(q,t,W):
    dx=dy=r=0
    for (t0,a) in q.get('shake',()):
        u=t-t0
        if 0<=u<.9:k=a*math.exp(-u*5)*W/1920;dx+=k*math.sin(u*61);dy+=k*math.cos(u*47);r+=k*.02*math.sin(u*39)
    return dx,dy,r
RNG=np.random.default_rng(3);MO=RNG.random((60,5))
def motes(o,t,W,H,k=1,c='FFF6DC'):
    u=W/1920
    for a,b,d,e,f in MO[:int(50*k)]:
        x=(a+.012*t*(d-.5)+.01*math.sin(t*.8+e*9))%1*W;y=(b-.012*t*(.4+d))%1*H;r=(1.2+2.6*f)*u;al=.16+.34*(.5+.5*math.sin(t*1.3+e*20));x0,y0=int(x),int(y);q=int(r*3)+1;ys,xs=slice(max(0,y0-q),y0+q+1),slice(max(0,x0-q),x0+q+1);p=o[ys,xs]
        if p.size:Y,X=np.mgrid[ys.start:ys.start+p.shape[0],xs.start:xs.start+p.shape[1]];g=(np.clip(1-np.hypot(X-x,Y-y)/(r*2.4),0,1)*al)[...,None];p+=(rgb(c)-p)*g
    return o
def puff(o,x,y,r,a,W,seed=0,c=('F4E6DA','C9AFC0','8E769C')):   # one drawn dust cloud: lumpy, two shades, ink edge
    if a<=0 or r<2:return o
    k=('pf',seed%5,c)
    if k not in _T:
        S=360;im=np.zeros((S,S,4),np.float32);rr=np.random.default_rng(seed%5+3);B=[(180,190,92)]+[(180+74*math.cos(t)*rr.uniform(.8,1.1),190+54*math.sin(t)*rr.uniform(.8,1.15),rr.uniform(38,62)) for t in np.linspace(0,6.28,11)[:-1]];m=np.zeros((S*2,S*2),np.uint8);[cv2.circle(m,(int(p*2),int(q*2)),int(z*2),255,-1,cv2.LINE_AA) for p,q,z in B];m=cv2.resize(m,(S,S),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        li=np.zeros((S*2,S*2),np.uint8);[cv2.circle(li,(int((p-9)*2),int((q-13)*2)),int(z*.86*2),255,-1,cv2.LINE_AA) for p,q,z in B];li=cv2.resize(li,(S,S),interpolation=cv2.INTER_AREA).astype(np.float32)/255;dk=cv2.warpAffine(m,np.float32([[1,0,-16],[0,1,-24]]),(S,S));col=rgb(c[2])*(1-dk[...,None])+rgb(c[1])*dk[...,None];col=col*(1-li[...,None])+rgb(c[0])*li[...,None];ed=np.clip(m-cv2.erode(m,np.ones((7,7))),0,1)[...,None];col=col*(1-ed*.8)+rgb('2A1C3C')*ed*.8;_T[k]=np.dstack([col*1,m])
    return paste(o,_T[k],x,y,r/130,(seed*1.7)%6.28,a)
def dust(o,t,t0,x,y,s,W,n=9,spread=1.,up=.5,dur=1.1,seed=0,c=('F4E6DA','C9AFC0','8E769C')):   # bursts fast, then nearly stands still and thins out
    u=(t-t0)/dur
    if not 0<=u<1:return o
    r=np.random.default_rng(seed);e=1-(1-u)**4;k=s*W/1920*1.45;al=1-ease((u-.42)/.58);b0=o.copy() if al<1 else None
    for i in range(n):
        a=(i/(n-1)-.5)*2;d=r.uniform(.7,1.1);px=x+a*spread*200*k*e*d;py=y-up*90*k*e*r.uniform(.2,1)*(1.2-abs(a));q=(40+46*r.random())*k*(.35+.65*e)*(1+.25*u);o=puff(o,px,py-40*k*u*u,q,1,W,i+seed,c)
    return o if b0 is None else b0*(1-al)+o*al
def speed(o,t,W,H,cx=.5,cy=.5,k=1,c='FFFFFF',seed=0,ink=0):   # drawn speed lines from the edges
    r=np.random.default_rng(int(t*15)+seed);m=np.zeros((H//2,W//2),np.uint8)
    for i in range(46):
        a=r.uniform(0,6.283);R0=r.uniform(.50,.72)*W/2;R1=W*.75;w=r.uniform(.004,.013);p=lambda R,b:(int(cx*W/2+R*math.cos(b)),int(cy*H/2+R*math.sin(b)*.8));cv2.fillConvexPoly(m,np.int32([p(R0,a),p(R1,a-w),p(R1,a+w)]),255,cv2.LINE_AA)
    m=cv2.resize(m,(W,H)).astype(np.float32)[...,None]/255*k;return o+(rgb(c)-o)*m
def impact(o,t,t0,W,H,cx=.5,cy=.5):   # one drawn hit, two pictures long
    i=int((t-t0)*30+.001)
    if not 0<=i<2 or t<t0:return o
    g=o@np.array([.3,.59,.11],np.float32);g=(g>.42).astype(np.float32);g=1-g if i else g;o=np.repeat(g[...,None],3,2);Y,X=np.mgrid[0:H,0:W].astype(np.float32);a=np.arctan2(Y-cy*H,X-cx*W);d=np.hypot(X-cx*W,Y-cy*H)/W;r=np.random.default_rng(4).random(90);q=r[((a+3.1416)/6.2832*89.9).astype(int)];ln=(d>.10+.30*q)&(q>.45);o[ln]=1-i;return o
_drop=None
def dropicon():
    global _drop
    if _drop is None:
        m=np.zeros((400,400),np.uint8);cv2.circle(m,(200,250),104,255,-1,cv2.LINE_AA);cv2.fillPoly(m,[np.int32([(200,40)]+[(200+104*math.cos(a),250+104*math.sin(a)) for a in np.linspace(-.5,math.pi+.5,30)])],255,cv2.LINE_AA);m=cv2.resize(m,(200,200),interpolation=cv2.INTER_AREA).astype(np.float32)/255;big=cv2.dilate(m,np.ones((13,13)));c=np.zeros((200,200,3),np.float32)+rgb('FFFFFF');c=c*(1-m[...,None])+rgb('171226')*m[...,None];h=np.zeros((200,200),np.float32);cv2.ellipse(h,(80,132),(12,26),20,0,360,1,-1,cv2.LINE_AA);c=c+(rgb('FFFFFF')-c)*(h*.9)[...,None];_drop=np.dstack([c,big])
    return _drop
def hud(o,n,t,W,H,al=1):   # how tall he is now
    q=SH[n].get('hud')
    if not q:return o
    u=W/1920;i=max([j for j,(a,b) in enumerate(q) if a<=t] or [0]);t0,v=q[i];d=t-t0
    if i and d<.5 and abs(v-q[i-1][1])>1.5:v=q[i-1][1]+(v-q[i-1][1])*ease(d/.5)
    if q[i][1]!=q[max(0,i-1)][1] and i:p=1+.35*math.exp(-d*9)*math.cos(d*16)
    else:p=1
    s=text(feet(v),46*u,'FFFFFF' if p<1.05 else 'FFD75E');pan=np.zeros((int(84*u),int(130*u)+s.shape[1],4),np.float32);h,w=pan.shape[:2];m=np.zeros((h*2,w*2),np.uint8);r=h;cv2.rectangle(m,(r,0),(w*2-r,h*2),255,-1);cv2.circle(m,(r,r),r-1,255,-1,cv2.LINE_AA);cv2.circle(m,(w*2-r-1,r),r-1,255,-1,cv2.LINE_AA);m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255;pan[...,:3]=rgb('241B40');pan[...,3]=m*.72
    o=put(o,pan,64*u+w/2,76*u,1,0,al);o=put(o,dropicon(),64*u+48*u,74*u,.36*u*p,0,al);return put(o,s,64*u+88*u+s.shape[1]/2,77*u,p,0,al)
def plus(o,t,t0,x,y,W,H,s='+1 inch',k=1,c='FFD75E'):
    d=t-t0
    if not 0<=d<1.25:return o
    u=W/1920;p=(.4+.6*min(1,d/.08))*(1+.30*math.exp(-d*11)*math.cos(d*20));a=1-ease((d-.9)/.35);return put(o,text(s,86*u*k,c),x*W,(y-.05*(1-math.exp(-d*3)))*H,p,-.05,a)
FX={}
def fx(f):FX[f.__name__]=f;return f
GS={}
def full(f):GS[f.__name__]=f;return f   # shots that are drawn entirely here
def rd4(f):
    a=cv2.imread(f,-1)[...,[2,1,0,3]].astype(np.float32);return a/(65535 if a.max()>256 else 255)
PW_={}
def plate(n,W,H,dof=0,big=0):
    p=cv2.imread(f'{PL}/{n}.png')[...,::-1].astype(np.float32)/255;PW_[n]=p.shape[1];p=cv2.resize(p,(W,H),interpolation=cv2.INTER_AREA) if p.shape[1]!=W and not big else p;H0,W0=H,W;H,W=p.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);g=np.exp(-(((xx/W-.5)/.46)**2+((yy/H-.52)/.60)**2));p=p*(.80+.24*g)[...,None];H,W=H0,W0
    if dof:p=blur(p,dof*W/1920)
    f=f'{PL}/{n}_fg.png';fgp=None
    if os.path.exists(f):fgp=rd4(f);fgp=cv2.resize(fgp,(W,H),interpolation=cv2.INTER_AREA);fgp[...,:3]*=fgp[...,3:]*.97
    return p.astype(np.float32),fgp
def render(n,W,H,frames=None):
    q=SH[n];N=round(q['dur']*30);fr=range(N) if frames is None else [min(N-1,max(0,i)) for i in frames]
    if n in GS:
        for i,o in GS[n](n,q,W,H,fr,N):yield i,o
        return
    P,F=plate(q.get('pl',n),W,H,q.get('dof',0),q.get('big',0));A=Fig(n,W,H,L=q.get('L',(-.55,.75)),kw=q.get('lit',{}));cx,cy=q.get('c',(.5,.5));tint=rgb(q.get('shc','8A5E7E'))*.92;grade=q.get('grade')
    for i in fr:
        t=i/30;dx,dy,r=shk(q,t,W);z=kf(q.get('zoom',[(0,1.),(q['dur'],1.04)]),t,(lambda x:x) if len(q.get('zoom',[0,0]))==2 else ease)+.004;px=kf(q['pan'],t)*W if 'pan' in q else 0;py=kf(q['tilt'],t)*H if 'tilt' in q else 0;zp=1+(z-1)*.72;Mp=zm(zp if not q.get('big') else z,cx,cy,W,H,dx*.9+px*.72,dy*.9+py*.72,r);Mf=zm(z,cx,cy,W,H,dx+px,dy+py,r)
        if 'froll' in q:pv=q['piv'];R3=lambda m:np.vstack([m,[0,0,1]]);Mf=(R3(Mf)@R3(zm(kf(q.get('fz',[(0,1)]),t),*pv,W,H,kf(q.get('fx_',[(0,0)]),t)*W,kf(q.get('fy_',[(0,0)]),t)*H,kf(q['froll'],t,lambda x:x*x))))[:2].astype(np.float32)
        o=warp(P,Mp,W,H) if not q.get('big') else cv2.warpAffine(P,Mp@np.diag([W/P.shape[1],H/P.shape[0],1]).astype(np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        for f in q.get('fx',()):
            if hasattr(FX.get(f),'back'):o=FX[f].back(o,t,n,q,W,H,Mp)
        if A.N:
            a,s=A(int(t*q['fps']+.001));s=warp(s,Mf,W,H,cv2.BORDER_CONSTANT);o=o*(1-s[...,None]*q.get('shk_',0. if q['set'] in('skysun','skyday') else .8)*(1-tint));a=warp(a,Mf,W,H,cv2.BORDER_CONSTANT);al=a[...,3:]
            if q.get('sil'):o=o*(1-al*.80*(1-rgb('3A2A6A')));al=al*0;a=a*0
            g=blur(cv2.resize(a[...,3],None,fx=.25,fy=.25),4.5*W/1920)*.26;g=cv2.resize(g,(W,H))[...,None]*(1-al);o=o+(1-o)*g*rgb(q.get('glow','FFF6E4'));o=o*(1-al)+a[...,:3]
        if F is not None:f_=warp(F,zm(1+(z-1)*1.1,cx,cy,W,H,dx,dy,r),W,H,cv2.BORDER_CONSTANT);o=o*(1-f_[...,3:])+f_[...,:3]
        for f in q.get('fx',()):o=FX[f](o,t,n,q,W,H,Mf)
        for t0,am in q.get('shake',()):
            if am>=20:o=impact(o,t,t0,W,H,cx,cy)
        if grade:o=np.clip(o*rgb(grade)*1.08,0,1)
        o=motes(o,t,W,H,q.get('motes',.35))
        yield i,o
def last(o,n,t,W,H):   # words on top
    q=SH[n];o=hud(o,n,t,W,H)
    for a in q.get('plus',()):o=plus(o,t,*a[:3],W,H,*a[3:])
    for a in q.get('plusq',()):o=plus(o,t,*a[:3],W,H,'+1 inch',.55,'FFFFFF')
    for a in q.get('txt',()):   # (time, end, words, x, y, size, colour)
        d=t-a[0]
        if d>=0 and t<a[1]:o=put(o,text(a[2],a[5]*W/1920,a[6] if len(a)>6 else 'FFFFFF'),a[3]*W,a[4]*H,(.5+.5*min(1,d/.07))*(1+.22*math.exp(-d*11)*math.cos(d*20)),0,1-ease((t-a[1]+.15)/.15))
    return o
import fxs,giants
if __name__=='__main__':
    import comp as _c;SH_=0;_c.PW_=PW_;_c.SH=SH;GS.update(_c.GS);FX.update(_c.FX)
    n,OD=sys.argv[1:3];W=int(sys.argv[3]) if len(sys.argv)>3 else 1920;H=W*9//16;os.makedirs(OD,exist_ok=True);N=round(SH[n]['dur']*30);sel=eval(sys.argv[4].replace('N_',str(N))) if len(sys.argv)>4 else None
    if sel is None:
        tmp=f'{OD}/{n}.part.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-threads','2',tmp],stdin=subprocess.PIPE);k=0
        for i,o in render(n,W,H):o=last(o,n,i/30,W,H);p.stdin.write((np.clip(o,0,1)*255+.5).astype('u1').tobytes());k+=1
        p.stdin.close();assert p.wait()==0 and k==N,(k,N);os.replace(tmp,f'{OD}/{n}.mp4');print('COMP',n,N)
    else:
        for i,o in render(n,W,H,sel):cv2.imwrite(f'{OD}/{n}_{i:04d}.png',(np.clip(last(o,n,i/30,W,H),0,1)[...,::-1]*255+.5).astype('u1'))
