"""Part four: the desert of lost things once its colour has been walked out of it, the old city in ink, and the hill where you can see how far you've run."""
from worlds_part3 import *
import worlds_legend as WLG
def hfl(x,y):   # height of the dunes of lost things
    q=max(0.,abs(x-1.2*math.sin(y*.13))-2.6);return (3.6+.035*max(0,y))*(1-math.exp(-q/5.5))*(1+.16*math.sin(y*.31+x*.2))+(max(0,y-26)*.30 if y>26 else 0)
def hfv(x,y):return .05*(abs(x)>1.6)*max(0,abs(x)-1.6)**1.45*(1+.10*math.sin(y*.10+x*.12))+.12*math.sin(y*.35)*(abs(x)>1.6)
@world
def yoru(w):   # the desert of lost things with the sun put out, so that eyes show
    WLG.lost(w);w.sky=('5A2A8A','2A1658','0E0828');w.cloud=('4A2478',.9);w.stars=.0;w.moon=None;w.shade,w.light=(.52,.44,.86),(.92,.84,1.12);w.fog=(20,110,.80,'3E2070');w.fig=((.86,.82,1.06),(.48,.42,.82));f=w.pal
    w.pal=lambda c:np.clip(np.asarray(c,float)*np.array([.66,.62,.88]),0,1)
@world
def shinda(w):   # THE SAME, four minutes later
    WLG.lost(w);w.sky=('B4B2C2','7C7A92','3E3C56');w.cloud=('C8C6D4',.8);w.stars=0;w.moon=((-.32,1,.30),.10,'E4E2EE');w.shade,w.light=(.56,.56,.70),(.98,.97,1.02);w.fog=(22,130,.85,'A09EB4');w.fig=((.98,.97,1.0),(.60,.60,.76));w.pal=drained(.07,(.96,.96,1.06),.92)
def _mus(n):   # house fronts of the old city, in lattice and plaster
    g=RG(60+n)
    def f(k):
        k.drawRect(skia.Rect.MakeWH(400,480),fillp(['D8D0C0','A89A88','E8E0D0','8A7E70'][n%4]));K='2A221E'
        k.drawRect(skia.Rect.MakeLTRB(0,225,400,262),fillp('5A4E44'));[k.drawLine(i*22,232,i*22-6,262,strk(K,4)) for i in range(20)]
        for (a,b,c,d) in((28,40,186,190),(214,40,372,190)) if n%2 else((60,60,340,180),):
            k.drawRect(skia.Rect.MakeLTRB(a,b,c,d),fillp('FFF8E4'));[k.drawLine(x,b,x,d,strk(K,5 if n%3 else 8)) for x in np.arange(a,c+1,[13,19,26][n%3])];[k.drawLine(a,y,c,y,strk(K,4)) for y in((b+d)/2,)];k.drawRect(skia.Rect.MakeLTRB(a,b,c,d),strk(K,9))
        if n%3==0:   # sliding doors
            [(k.drawRect(skia.Rect.MakeLTRB(a,284,a+84,470),fillp('FFF8E4')),k.drawRect(skia.Rect.MakeLTRB(a,284,a+84,470),strk(K,8)),[k.drawLine(a,y,a+84,y,strk(K,3)) for y in(325,366,407,448)],k.drawLine(a+42,284,a+42,470,strk(K,3))) for a in(26,112,204,290)]
        elif n%3==1:   # a shop with cloth over the door
            k.drawRect(skia.Rect.MakeLTRB(30,284,370,470),fillp('3A302A'));[k.drawRect(skia.Rect.MakeLTRB(36+i*66,284,96+i*66,372),fillp('6A5E54' if i%2 else '4A3E36')) for i in range(5)];words(k,'茶' if n<3 else '酒',200,334,60,'FFF8E4',JP)
        else:
            k.drawRect(skia.Rect.MakeLTRB(24,284,376,470),fillp('6A5C50'));[k.drawLine(x,284,x,470,strk(K,6)) for x in np.arange(24,377,20)];k.drawRect(skia.Rect.MakeLTRB(150,284,250,470),fillp('2A221E'))
    return tex('mus%d'%n,400,480,f)
@world
def mukashi(w):   # A LONG TIME AGO.  One street, all of it brushed in ink.  Only the sun was given a colour
    g=RG(77);w.sky=('F6EAD0','F0E2C4','E4D2AE');w.stars=0;w.cloud=('D8C6A2',.55);w.moon=None;w.shade,w.light=(.62,.60,.58),(1.04,1.02,.98);w.sun=(-.55,.15,.55);w.fog=(26,150,.72,'F0E2C4');w.fig=((1.,.98,.96),(.60,.57,.57))
    quad(C_('E8DAB8'),[(-60,-14,-.02),(60,-14,-.02),(60,240,-.02),(-60,240,-.02)]);quad(C_('F6EAD0'),[(-2.7,-14,0),(2.7,-14,0),(2.2,90,0),(-2.2,90,0)]);[quad(C_('A89878'),[(s*2.7-.06,-14,.01),(s*2.7+.06,-14,.01),(s*2.2+.06,90,.01),(s*2.2-.06,90,.01)]) for s in(-1,1)]
    ball(C_('E01E2C',4.),(3.,200,30),30,(1,.02,1),30)
    y0={-1:-9.,1:-6.}
    for s in(-1,1):
        y=y0[s];i=0
        while y<72:
            d=g.uniform(4.6,6.4);h=g.uniform(4.3,5.6);n=int(g.integers(6));x=s*(2.95+g.uniform(0,.35));a,b=(x,x+s*5.5) if s>0 else(x+s*5.5,x);t=T_(_mus(n));e=x-s*.0
            box(C_('B8AC98'),(min(a,b)+.02,y,0),(max(a,b)-.02,y+d-.35,h));u=e-s*.03;A_,B_=((u,y,0),(u,y+d-.35,0));V=[A_,B_,(u,B_[1],h),(u,A_[1],h)];V=V if s<0 else [B_,A_,(u,A_[1],h),(u,B_[1],h)];add(t,V,[[0,1,2,3]],np.array([(0,0),(1,0),(1,1),(0,1)],float))
            kroof(C_('4A4038'),min(a,b),max(a,b),y,y+d-.35,h,2.3,.75,.42,None,'2A221E');xx=(e-s*1.05,e) if s>0 else(e,e-s*1.05);zz=h*.47;quad(C_('5A4E44'),[(e,y-.1,zz+.55),(e,y+d-.25,zz+.55),(e-s*1.0,y+d-.25,zz+.05),(e-s*1.0,y-.1,zz+.05)]);quad(C_('3A302A'),[(e-s*1.0,y-.1,zz+.05),(e-s*1.0,y+d-.25,zz+.05),(e-s*1.0,y+d-.25,zz-.08),(e-s*1.0,y-.1,zz-.08)])
            if i%2==0:cyl(C_('F6EAD0'),(e-s*.75,y+.5,zz-1.0),.20,.55,n=10);cyl(C_('3A302A'),(e-s*.75,y+.5,zz-.46),.13,.06,n=10);cyl(C_('3A302A'),(e-s*.75,y+.5,zz-1.05),.13,.06,n=10)
            if i%3==1:cyl(C_('8A7A66'),(e-s*.55,y+2.2,0),.42,.85,.46,12);[cyl(C_('3A302A'),(e-s*.55,y+2.2,q),.47,.06,n=12) for q in(.2,.62)]
            y+=d;i+=1
    for x,y,k in((-3.6,-11,1.),(4.,74,1.6)):   # willows
        pipe(C_('3A302A'),[(x,y,0),(x+.3,y,2.2*k),(x-.2,y,4.6*k)],[.30*k,.2*k,.08*k],8);[pipe(C_('4A4038'),[(x-.2,y,4.4*k),(x+math.cos(a)*1.4*k,y+math.sin(a)*1.2*k,5.0*k),(x+math.cos(a)*2.1*k,y+math.sin(a)*1.7*k,3.0*k),(x+math.cos(a)*2.2*k,y+math.sin(a)*1.8*k,1.4*k+.3*math.sin(a*5))],[.03,.05,.05,.01],5,4) for a in np.linspace(0,6.1,22)]
    for x,y,s_ in((-30,120,20),(34,130,24),(-70,150,34),(76,150,30)):cyl(C_('B8AA8C'),(x,y,-2),s_,s_*.8,.5,18,0)
def pole_(x,y,z,h,tl=0.,k=1.):
    t_=(x+tl*h,y,z+h);pipe(C_('7A4A3A'),[(x,y,z-1),t_],[.24*k,.15*k],8,2);A=[]
    for q,zz in((1.35*k,z+h-.5*k),(1.1*k,z+h-1.5*k)):
        box(C_('5A3440'),(t_[0]-q,y-.09*k,zz-.09*k),(t_[0]+q,y+.09*k,zz+.09*k))
        for u in(-1,-.5,.5,1):cyl(C_('5AC8FF'),(t_[0]+u*q*.92,y,zz+.09*k),.075*k,.2*k,.05*k,8);A.append((t_[0]+u*q*.92,y,zz+.28*k))
    return A
def jz_():
    cyl(C_('B8B4C8'),(0,0,0),.24,.10,.24,14);cyl(C_('B8B4C8'),(0,0,.1),.20,.45,.17,14);ball(C_('B8B4C8'),(0,0,.70),.17,n=10);cyl(C_('E8304A'),(0,0,.40),.22,.16,.17,14)
@world
def shizuka(w):   # the valley with nobody in it.  Rain, and every window dark
    WLG.valley(w)
    for k in list(G3):   # put the lights out
        if len(k)>2 and isinstance(k[2],(int,float)) and k[2]>.5:n=(k[0],'59607C',0.,*k[3:]);v=G3.pop(k);m=SMO.pop(k,{});G3[n]=v if n not in G3 else v;SMO[n]=m
    w.L=[];w.sky=('A4AEBC','6E7A92','343C58');w.cloud=('B6BECC',.9);w.stars=0;w.moon=None;w.shade,w.light=(.56,.60,.80),(.90,.93,1.0);w.fog=(12,70,.88,'98A4B6');w.mist=(-1.,4.5,2.2,.8,'AEB8C8');w.fig=((.92,.95,1.0),(.56,.60,.80));f_=drained(.13,(.94,.98,1.08),.80);w.pal=lambda c:np.asarray(c,float)*.92 if np.ndim(c)==1 and np.abs(np.asarray(c)-np.array([232,48,74])/255).max()<.01 else f_(c)
@world
def oka(w):   # THE TOP OF THE HILL.  Everything he ran from, all at once
    g=RG(91);w.sky=('C86A8A','4A3A8A','141040');w.cloud=('7A4A92',.75);w.stars=.8;w.moon=((-.34,1,.42),.13,'FFF6E0');w.shade,w.light=(.54,.52,.92),(.98,.94,1.12);w.sun=(-.40,-.45,.72);w.fog=(70,520,.70,'8A4A8A');w.fig=((.97,.95,1.06),(.58,.56,.94))
    hz=lambda x,y:(-.07*(abs(x)<2.4) if y<5 else -((y-5)*.62) if y<60 else -34.1)+.016*max(0,abs(x)-3)**1.5*(y<5)+.10*math.sin(y*.5+x*.7)*(abs(x)>1.9)
    X=np.linspace(-70,70,71);Y=np.r_[np.linspace(-70,4,38),np.linspace(5,62,20)];V=[(x,y,hz(x,y)-.03) for y in Y for x in X];i=np.arange(len(V)).reshape(len(Y),len(X));N=np.array([(hz(x-.3,y)-hz(x+.3,y),hz(x,y-.3)-hz(x,y+.3),.6) for y in Y for x in X]);N/=np.linalg.norm(N,axis=1)[:,None];mesh_(C_('3A7A6E'),V,np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),N)
    quad(C_('D8B88A'),[(-1.5,-60,0),(1.5,-60,.02),(1.5,4.9,.02),(-1.5,4.9,.02)]);[box(C_('B8A8B8'),(-1.5,5+i*.62,-.36*i-.5),(1.5,5+i*.62+.64,-.38*i-.02)) for i in range(30)]
    [turned(lambda:pipe(C_('E8483A'),[(0,0,0),(0,0,4.2)],[.20,.17],12,1),np.eye(3),(s*1.95,4.4,0)) for s in(-1,1)];box(C_('E8483A'),(-2.5,4.25,3.2),(2.5,4.55,3.5));mesh_(C_('2A2040'),[(x,y,z+.10*abs(x)**1.3*.35) for x in np.linspace(-3,3,9) for y,z in((4.05,4.2),(4.75,4.2),(4.65,4.55),(4.15,4.55))],[[4*q+a,4*q+4+a,4*q+4+(a+1)%4,4*q+(a+1)%4] for q in range(8) for a in range(4)]);pipe(C_('F2E8D0'),[(-1.9,4.38,3.05),(-.7,4.34,2.80),(.7,4.34,2.80),(1.9,4.38,3.05)],.09,8);[quad(C_('FFFFFF'),[(x,4.30,2.85),(x+.16,4.30,2.85),(x+.24,4.30,2.45),(x+.06,4.30,2.45)]) for x in(-1.2,-.4,.4,1.1)]
    P=[pole_(s*(4.6+.2*r),-26+r*9,hz(s*(4.6+.2*r),-26+r*9),11,g.uniform(-.05,.05)) for r in range(4) for s in(-1,1)]+[pole_(s*7,14+r*15,hz(7,14+r*15),12,g.uniform(-.06,.06)) for r in range(3) for s in(-1,1)]
    for s in(0,1):
        L=P[s::2]
        for a,b in zip(L[:-1],L[1:]):[wire(C_('14143A'),p,q,1.1,.02,12) for p,q in zip(a,b)]
    for i in range(460):
        s=1 if i%2 else -1;y=g.uniform(-14,6);x=s*(1.6+4.5*g.random()**1.5);h=g.uniform(.3,.9);z=hz(x,y);b_=g.uniform(-.3,.3);pipe(C_(['3AA88A','2A8A7A','6AC89A'][i%3]),[(x,y,z-.05),(x+b_*.3,y,z+h*.6),(x+b_,y,z+h)],[.035,.028,.003],4,2)
    [turned(jz_,np.eye(3),(s*2.1,y,0),1.) for s,y in((-1,-2.4),(-1,-.9),(1,-1.7),(1,-3.2),(-1,-3.9))]
    # the city
    z0=-48.;quad(C_('2A2458'),[(-520,58,z0),(520,58,z0),(520,620,z0),(-520,620,z0)]);LT=['FFD27A','FF9A5A','FFE8B0','8AD8FF','FF6A8A']
    for gy in range(20):
        for gx in range(-21,22):
            y=120+gy*22+g.uniform(-3,3);x=gx*20+g.uniform(-4,4);a,b=g.uniform(5.5,8),g.uniform(5.5,8);c=1-min(1,abs(x)/230);h=g.uniform(5,14)+(g.uniform(8,40)*c**2*min(1,gy/5) if g.random()<.45 else 0);col=['3A3478','4A3A82','2E3A7E','5A3A7A','34487E'][int(g.integers(5))];box(C_(col),(x-a,y-b,z0),(x+a,y+b,z0+h))
            if g.random()<.4 and h>20:box(C_(col),(x-a*.55,y-b*.55,z0+h),(x+a*.55,y+b*.55,z0+h*1.18))
            if g.random()<.16:ball(C_('FF3A4A',4.),(x,y,z0+h*1.2+1),.9,n=6)
            for q in range(int(h/3.6)):
                for r in range(3):
                    if g.random()<.42:u=x-a*.75+r*a*.55;zz=z0+2+q*3.4;quad(C_(LT[int(g.choice(5,p=[.42,.2,.22,.1,.06]))],2.6),[(u,y-b-.05,zz),(u+a*.36,y-b-.05,zz),(u+a*.36,y-b-.05,zz+1.5),(u,y-b-.05,zz+1.5)])
    for k in range(10):x=-190+k*42;quad(C_('FFB45A',2.6),[(x-1.1,110,z0+.1),(x+1.1,110,z0+.1),(x+1.1,560,z0+.1),(x-1.1,560,z0+.1)])
    pipe(C_('FF5A4A',1.6),[(34,260,z0),(36,260,z0+56),(36,260,z0+98)],[8,3,.4],4,3);ball(C_('FFF0C0',4.),(36,260,z0+98),2.,n=8)
    skyline(640,-560,560,33,['3A2E7A','443488','2E2A6E'],'FFE6B0',(20,70),.10)
    for r_,y,h in((60,-90,26),(44,-70,16),(70,-110,30)):cyl(C_('2A5A6A'),((-50,40,8)[(60,44,70).index(r_)],y,-3),r_,h,.5,14,0)
MC={}
MC.update(shizuka=((0,-4,1.3),(0,20,4),20,0),yoru=((0,-4,1.6),(0,12,2.6),22,0),shinda=((0,-4,1.6),(0,12,2.6),22,0),lost=((0,-4,1.6),(0,12,2.6),22,0),mukashi=((0,-8,1.5),(.3,20,3.6),21,0),mukashi2=((1.6,-3,1.2),(-3,8,3.2),18,-6),oka=((0,-4.5,1.7),(0,20,-1.),24,0),oka2=((0,5.4,1.2),(0,-8,2.2),22,0),valley=((0,-4,1.3),(0,20,6),18,0))
if __name__=='__main__':
    for n in sys.argv[4:]:
        t0=time.time();e,g_,l,r=MC[n];c=LCam('W_'+n.rstrip('23'),[],lambda t:(np.array(e,float),np.array(g_,float),l,r));im=c.frame(.5)[...,:3];cv2.imwrite(f'pv4/{n}.jpg',(np.clip(im,0,1)**.86*255)[...,::-1].astype(np.uint8));print(n,cam3.set3('W_'+n.rstrip('23')).n,round(time.time()-t0,1),flush=True)
