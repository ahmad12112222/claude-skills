"""Paints the raw passes: warm key, violet cast shadows, rim, haze, moving-background blur, focus, dust light, trails, rings, rain, impact frame. intro_mix.py outdir npz..."""
import sys,os,numpy as np,math
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as gf,zoom
rgb=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32);n_=lambda a:a[...,None]
def g(a,r):   # fast blur: big radii work on a small copy
    k=max(1,int(r/3));ax=(r/k,r/k)+((0,) if a.ndim==3 else ())
    if k==1:return gf(a,ax)
    H,W=a.shape[:2];ch=[a] if a.ndim==2 else [a[...,i] for i in range(a.shape[2])]
    o=[np.asarray(Image.fromarray(gf(np.asarray(Image.fromarray(c.astype(np.float32)).resize((max(2,W//k),max(2,H//k)),Image.BOX)),r/k)).resize((W,H),Image.BICUBIC)) for c in ch];return o[0] if a.ndim==2 else np.stack(o,-1)
def aff(b0,b1):   # still scenery moved from b0 to b1 on screen
    A=[];B=[]
    for p,q in zip(b0,b1):A+=[[p[0],p[1],1,0],[p[1],-p[0],0,1]];B+=[q[0],q[1]]
    return np.linalg.lstsq(np.array(A),np.array(B),rcond=None)[0]   # similarity: zoom, turn, slide
def mblur(im,b0,b1,amt,H,W,t0=0):
    a,b,c,d=aff(b0,b1);mv=max(math.hypot(a*x+b*y+c-x,a*y-b*x+d-y) for x in(0,W) for y in(0,H))*amt
    if mv<1.5:return im,mv
    n=int(min(36,max(7,min(mv,W*.075)/2.2)));k=min(1,(W*.050 if t0<46 else W*.075)/mv)*amt;pd=int(W*.12);P=Image.fromarray((np.clip(np.pad(im,((pd,pd),(pd,pd),(0,0)),'reflect'),0,1)*255+.5).astype('u1'));o=np.zeros_like(im)
    for i in range(n):
        q=(i/(n-1)-.5)*k;a_,b_,c_,d_=1+(a-1)*q,b*q,c*q,d*q;o+=np.asarray(P.transform((W,H),Image.AFFINE,(a_,b_,c_+pd,-b_,a_,d_+pd),Image.BILINEAR,fillcolor=None)).astype(np.float32)
    return o/(255*n),mv
def line(W,H,segs,blur=0,ss=2):
    im=Image.new('L',(W*ss,H*ss));d=ImageDraw.Draw(im)
    for pts,w,al in segs:
        pts=[(x*ss,y*ss) for x,y in pts];d.line(pts,fill=int(255*al),width=max(1,int(w*ss)),joint='curve')
    a=np.asarray(im.resize((W,H),Image.LANCZOS)).astype(np.float32)/255;return gf(a,blur) if blur else a
from intro_timing import *
S4_,S6_=S4,S6
scr=lambda o,c,a:1-(1-np.clip(o,0,1))*(1-c*n_(np.clip(a,0,1)))
CREAM,NAVY=rgb('F3E6C4'),rgb('191A2E')
def impact(m,D,H,W,u):   # one drawn frame: navy, cream spikes running along the floor, rays, chips
    k=m['impact'];r=np.random.default_rng(4);S=2;im=Image.new('RGB',(W*S,H*S),tuple(int(v*255) for v in NAVY));d=ImageDraw.Draw(im);hx,hy=m['hit'][0]*S,m['hit'][1]*S;gx,gy=m['g0'][0]*S,m['g0'][1]*S;U=W*S;c=tuple(int(v*255) for v in CREAM)
    for i in range(96):
        a=r.uniform(0,math.tau);L=U*(.10+.46*r.random()**1.6)*(1+.16*k);w=U*r.choice([.0016,.003,.006,.011],p=[.4,.3,.2,.1]);dx,dy=math.cos(a),math.sin(a)*.34;q=math.hypot(dx,dy);nx,ny=-dy/q,dx/q;s0=U*r.uniform(.01,.05);x0,y0=gx+dx*s0,gy+dy*s0;e=.62;d.polygon([(x0,y0),(x0+dx*L*e+nx*w,y0+dy*L*e+ny*w*.6),(x0+dx*L,y0+dy*L),(x0+dx*L*e-nx*w,y0+dy*L*e-ny*w*.6)],fill=c)
    for i in range(34):
        x=gx+r.normal()*U*.13;h_=U*r.uniform(.03,.20)*math.exp(-((x-gx)/(U*.16))**2);w=U*r.uniform(.0008,.0035);yb=gy+r.uniform(-.01,.012)*U;d.polygon([(x-w,yb),(x,yb-h_),(x+w,yb)],fill=c)
    for i in range(30):
        x=gx+r.normal()*U*.17;y=gy-abs(r.normal())*U*.11-U*.02;q=U*r.uniform(.002,.008);a=r.uniform(0,6);d.polygon([(x+q*math.cos(a+b+r.uniform(-.4,.4)),y+q*math.sin(a+b+r.uniform(-.4,.4))) for b in(0,1.5,3,4.6)],fill=c)
    o=np.asarray(im.resize((W,H),Image.LANCZOS)).astype(np.float32)/255;A=D[...,1];h=np.clip((A-.75)*4,0,1);e=np.clip(1-np.abs(A-.5)*4,0,1)*(g(np.clip((A-.75)*4,0,1),1)<.02);ed=np.clip(gf(e.astype(np.float32),1.6*u)*3+gf(h.astype(np.float32),2.2*u)*3,0,1)
    o=o*(1-n_(ed*(1-h)))+CREAM*n_(ed*(1-h));o=o*(1-n_(e))+rgb('0A0A14')*n_(e);lum=(m['flat']@np.array([.3,.59,.11],np.float32));o=o*(1-n_(h))+(CREAM*n_(lum>.30)+NAVY*n_(lum<=.30))*n_(h)
    S_=Image.new('L',(W*2,H*2));d=ImageDraw.Draw(S_)
    for i in range(18):a=math.tau*i/18+r.uniform(-.12,.12);L=W*2*r.uniform(.03,.11);w=W*2*.0035;x,y=hx,hy;d.polygon([(x+math.cos(a+1.57)*w,y+math.sin(a+1.57)*w),(x+math.cos(a)*L,y+math.sin(a)*L),(x-math.cos(a+1.57)*w,y-math.sin(a+1.57)*w)],fill=255)
    q=np.asarray(S_.resize((W,H),Image.LANCZOS)).astype(np.float32)/255;return o*(1-n_(q))+(NAVY*n_(h)+CREAM*n_(1-h))*n_(q)
def paint(f,dst):
    d=np.load(f,allow_pickle=True);m=d['meta'].item();t=m['t'];c=d['flat'].astype(np.float32)/255;D=d['d'].astype(np.float32);lm=d['l'].astype(np.float32);z=D[...,0]*100;H,W=z.shape;u=W/1920;rf=np.random.default_rng(t);r=np.random.default_rng(3);st=lambda a,lo,w:np.clip((a-lo)/w,0,1)
    if 'impact' in m:m['flat']=c;Image.fromarray((np.clip(impact(m,D,H,W,u),0,1)*255+.5).astype('u1')).save(dst);return
    A=st(D[...,1],.2,.25);z=np.where(z<.01,400,z);near=m['near'];Y,X=np.mgrid[0:H,0:W].astype(np.float32);lum=c@np.array([.3,.59,.11],np.float32);ink=1-st(lum,.10,.07)
    town=z>46;br=st(c.max(-1),.74,.12)*town*((c.max(-1)-c.min(-1))>.12);lit=st(lm[...,0],.05,.05);nl=st(lm[...,1],.05,.05);sg_=1.6*u+.5;cast=st(1-gf(lm[...,0],sg_)/np.maximum(gf(lm[...,1],sg_),.02),.46,.14)*st(lm[...,1],.16,.10)*(~town);cast=gf(cast,.45);rim=st(lm[...,2],.50,.05)*(~town)
    o=c*(1+(rgb('FFF0D8')-1)*n_(.45*lit))*(1+.09*n_(lit*(~town)));bot=st(D[...,1],.2,.2)*(1-st(D[...,1],.62,.2));o=o*(1+(np.array([.50,.47,.80],np.float32)*(1-n_(bot))+np.array([.66,.46,.56],np.float32)*n_(bot)-1)*n_(cast*.90))
    tx=lambda a,b:np.asarray(Image.fromarray((r.random((H//a+2,W//b+2))*255).astype('u1')).resize((W,H),Image.BICUBIC)).astype(np.float32)/255
    k=max(1,int(1/u*.0+1));o*=n_(1+((tx(int(60*u)+1,int(140*u)+1)-.5)*.13+(tx(int(10*u)+2,int(55*u)+2)-.5)*.07)*(1-A*.92)*(~town))
    o=o+rgb('FFB066')*n_(.62*rim*(1-ink)*np.where(A>.5,1,.35))*(1-o)*np.clip(n_(lum)*1.6+.2,0,1)
    fg=np.clip((z-40)/260,0,1);gy=n_(np.clip(Y/H,0,1));hz=rgb(m.get('hz',('3E6E88','6A5A84'))[0])*(1-gy)+rgb(m.get('hz',('3E6E88','6A5A84'))[1])*gy;w=n_(np.where(z<390,fg**.6*m.get('haze',.40)*(1-.65*br),0));o=o*(1-w)+hz*w
    L=o*n_(br);o=o+L*.25
    # background slides, characters stay sharp
    amt=.62;bg=o*(1-n_(A));wgt=1-A
    def fill(a):   # close the hole where the figure stands before blurring
        q=g(a*n_(wgt),26*u)/n_(np.maximum(g(wgt,26*u),.02));return a*n_(wgt)+q*n_(A)
    F=fill(o);B,mv=mblur(F,m['b0'],m['b1'],amt,H,W,t);fr=np.clip((z-near-1.2)/2.5,0,1);fr=np.where(A>.5,1,fr);fr=gf(fr.astype(np.float32),2*u)
    fc=np.clip((z-near-.8)/6,0,1)*m['foc'];fc=np.where(A>.5,m['foc'],fc).astype(np.float32);sharp=B if mv>6 else o*(1-n_(A))+B*n_(A)
    bl=g(B,7.5*u) if m['foc'] else B;q=n_(gf(fc,2*u));bk=sharp*(1-q)+bl*q
    foga=n_(np.clip((z-near)/40,0,1)*.10);bk=bk*(1-foga)+rgb(m.get('fog','6C86A8'))*foga
    b=g(np.maximum(bk-.62,0)*1.6,30*u)*.9+g(np.maximum(bk-.70,0)*1.6,9*u)*.5;bk=1-(1-np.clip(bk,0,1))*(1-np.clip(b,0,1)*.7)
    if m['dust']:bk=scr(bk,rgb('8C82B8'),m['dust']*.34*(tx(int(260*u),int(420*u))*.8+.2)*np.clip((Y/H)*1.3-.1,0,1))
    if 'trail' in m:   # hot streak behind the engines
        P=[(x,y) for x,y,zz in m['trail'] if zz>.05]
        if len(P)>3:
            ph=t*.9;sg=lambda k,al:[(P[i:i+2],max(1,k*u*(1-i/len(P))**.8*(1+.18*math.sin(i*1.7+ph))),al*(1-i/len(P))) for i in range(len(P)-1)]
            sc=.8 if t<S2 else .30;bk=scr(bk,rgb('FF7A3A'),line(W,H,sg(150*sc,.75),16*u*sc+1,1));bk=scr(bk,rgb('FFC46A'),line(W,H,sg(74*sc,.95),5*u*sc+.6,1));bk=scr(bk,rgb('FFF6DC'),line(W,H,sg(28*sc,1),1.5*u,1))
    a1=np.clip(gf(A,1.5*u)*2.4,0,1)*(1-A);a2=g(A,10*u)*(1-A);bk=scr(scr(bk,rgb('FFE6C0'),a1*.55),rgb('FFC890'),a2*.22);o=bk*(1-n_(A))+o*n_(A)
    for pts,al in m['ring']:
        P=[(x,y) for x,y,zz in pts if zz>0]
        if len(P)>10 and al>0:o=scr(o,rgb('F4F0FF'),line(W,H,[(P,9*u,al*.55)],4*u)+line(W,H,[(P,2.6*u,al)],.5))
    if m['flash']:x,y,_=m['hit'] if 'hit' in m else (W*.60,H*.5,0);
    if m['flash']>0 and m['ring']:
        cx=np.mean([p[0] for p in m['ring'][0][0]]);cy=np.mean([p[1] for p in m['ring'][0][0]]);o=scr(o,rgb('FFF4DC'),np.exp(-((X-cx)**2+(Y-cy)**2)/(W*(.05+.10*m['flash']))**2)*m['flash'])
    if S4+6>t>=S4:   # short ticks round the contact
        cx=np.mean([p[0] for p in m['ring'][0][0]]);cy=np.mean([p[1] for p in m['ring'][0][0]]);q=(t-S4+1)/6;sg=[]
        for i in range(16):a=i/16*math.tau+.3*math.sin(i*5);a0=W*(.045+.09*q);a1_=a0+W*(.05+.03*math.sin(i*7))*(1-q*.8);sg.append(([(cx+math.cos(a)*a0,cy+math.sin(a)*a0),(cx+math.cos(a)*a1_,cy+math.sin(a)*a1_)],6*u*(1-q)+1,1))
        T=line(W,H,sg);o=o*(1-n_(T))+rgb('FFF3D0')*n_(T)
    if 'spark' in m:
        (x,y,_),q=m['spark'];sg=[]
        if q<7:
            for i in range(22):a=i*2.39;a0=W*.012*(1+q*1.6);l_=W*(.03+.05*((i*37%11)/11))*math.exp(-q/3.);sg.append(([(x+math.cos(a)*a0,y+math.sin(a)*a0),(x+math.cos(a)*(a0+l_),y+math.sin(a)*(a0+l_))],3.5*u*(1-q/8)+.6,1))
            T=line(W,H,sg);o=scr(scr(o,rgb('FF9A4A'),gf(T,8*u)*2),rgb('FFF6DC'),T);o=scr(o,rgb('FFD08A'),np.exp(-((X-x)**2+(Y-y)**2)/(W*.06)**2)*max(0,1-q/5))
        elif int(q)%5 in(0,1):a=rf.uniform(0,6);T=line(W,H,[([(x+W*.006*i*math.cos(a+.8*math.sin(i*2)),y+W*.006*i*math.sin(a+.8*math.sin(i*2)))for i in range(6)],2.4*u,1)]);o=scr(scr(o,rgb('7FD8FF'),gf(T,6*u)*2),rgb('F0FCFF'),T)
    # rain, light shaft, specks
    ang=(-.32 if t<S6 else -.2);a,b_,cx_,dy_=aff(m['b0'],m['b1']);fast=t<HIT;n=m.get('rain',44);sg=[]
    for _ in range(n):x,y=rf.uniform(-.1,1.1)*W,rf.uniform(-.1,1.1)*H;l_=rf.uniform(.02,.07)*W*(1.6 if t<S2 else 1);th=1.57-ang if t>=S2 else math.atan2(dy_+(a-1)*y-b_*x,cx_+(a-1)*x+b_*y);sg.append(([(x,y),(x+math.cos(th)*l_,y+math.sin(th)*l_)],rf.uniform(.8,2.0)*u,rf.uniform(.12,.42)))
    o=scr(o,rgb('DCE6FF'),line(W,H,sg)*(1-.75*A))
    if t>=S6_ and m.get('shaft',1):s_=(X/W+Y/H*.62);p=sum(np.clip(1-np.abs(s_-c0)/w0,0,1)**.7 for c0,w0 in((.55,.05),(.72,.022),(1.12,.08)));o=scr(o,rgb(m.get('shaftc','FFDDB0')),gf(p.astype(np.float32),6*u)*.15*(1-Y/H*.6)*(1-A*.7))
    M=Image.new('L',(W,H));md=ImageDraw.Draw(M)
    if t>=S4_ and m.get('specks',1):
        for i in range(120):x0,y0,v=r.uniform(0,W),r.uniform(0,H),r.uniform(.3,1.2);x=(x0+(t-S4)*v*2.2*u*2)%W;y=(y0+math.sin(t*.05+i)*8*u-(t-S4)*v*.5*u)%H;q=r.choice([1.3,1.9,2.9,5.],p=[.42,.33,.2,.05])*u;md.ellipse([x-q,y-q,x+q,y+q],fill=int(r.uniform(50,200)))
        M=np.asarray(M).astype(np.float32)/255*(1-A*.8);o=scr(scr(o,rgb('FFE2BC'),M*.75),rgb('FFE2BC'),gf(M,4*u)*.7)
    cx,cy=(min(W,max(0,m['c'][0]))+W/2)/2,(min(H,max(0,m['c'][1]))+H/2)/2;v=((X-cx)/W/.74)**2+((Y-cy)/H/.74)**2;o=np.clip(o,0,1)*n_(1-.50*np.clip(v-.18,0,1))*np.array([1,.985,1.03]);o=np.clip(o,0,1);o=o+(o-.5)*.16*(1-np.abs(2*o-1));o=o*np.array([1.0,1,1.01])
    Image.fromarray((np.clip(o,0,1)*255+.5).astype('u1')).save(dst)
if __name__=='__main__':
    for f in sys.argv[2:]:paint(f,f'{sys.argv[1]}/{os.path.basename(f)[:-4]}.png')
