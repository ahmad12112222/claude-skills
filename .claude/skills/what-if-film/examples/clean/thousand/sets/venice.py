"""Venice, twice.   venice.py DIR W H SPP cams.."""
from skul import *
S=start();r=np.random.default_rng(3)
box((0,8,-.4),(3.2,22,.02),mat('3E9AA0',.06,.05,.25,3,coat=1.),0)
for q in(-1,1):
    for i in range(7):
        y=-3+4.0*i;h=(6.2,7.4,5.6,8.,6.6,7.2,6.)[(i+(q>0)*3)%7];c=('E8A070','F2CFA0','D8785A','F0DCB4','E8B48A','C86A5A','F4D8A8')[(i*2+(q>0))%7];x=q*(3.9+.0);box((x+q*1.2,y,h/2-.2),(1.9,1.97,h/2),mat(c,.9,.16,.3,8),0);f=x-q*.72
        for z in(1.9,3.7,5.3):
            if z<h-.8:
                for a in(-1.05,0,1.05):v=[(f-q*.02,y+a-.26,z-.45),(f-q*.02,y+a+.26,z-.45)]+[(f-q*.02,y+a+.26*math.cos(t),z+.32+.34*math.sin(t)) for t in np.linspace(0,math.pi,12)];obj(v,[tuple(range(14))[::(1 if q>0 else -1)]],mat('4A5A7A',.25,coat=.6));box((f-q*.06,y+a,z-.52),(.10,.34,.05),CR,.01);[box((f-q*.05,y+a+b*.36,z-.05),(.03,.09,.42),mat(('3E8A7A','C8503E','4A6AA8')[(i+int(z))%3],.8),0) for b in(-1,1)]
        box((f-q*.05,y,h-.25),(.14,1.97,.10),CR,.02);box((f-q*.10,y,-.05),(.16,1.97,.42),mat('B8AE98',.95,.2,.5,8),.02);[lathe((f-q*.42,y+a,-.6),[(.05,0),(.05,2.3),(.08,2.35),(0,2.45)],mat(('D8443A','F4F0E8')[i%2],.6),12) for a in(-1.2,1.2)]
# a little bridge
v=[];n=20
for s_ in(-.7,.7):
    for k in range(n+1):t=math.pi*k/n;v+=[(3.2*math.cos(t),9+s_,.35+1.35*math.sin(t)),(3.2*math.cos(t),9+s_,.95+1.55*math.sin(t))]
m=2*(n+1);obj(v,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(n)]+[(m+2*k,m+2*k+2,m+2*k+3,m+2*k+1) for k in range(n)]+[(2*k+1,m+2*k+1,m+2*k+3,2*k+3) for k in range(n)],mat('E4D6BC',.9,.15,.4,8))
def gondola(x,y,ro):
    M=Rz(ro);P=lambda *q:A(x,y,-.38)+M@A(*q);U=[(-2.,.55,.0),(-1.5,.25,.22),(-.6,.12,.34),(.4,.12,.34),(1.4,.25,.22),(2.,.75,.0)];v=[]
    for a,z,w in U:v+=[P(a,-w,z+.18),P(a,0,z-.12 if abs(a)<1.9 else z),P(a,w,z+.18)]
    obj(v,[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(5) for j in range(2)],mat('2A2434',.25,coat=.8));tube([P(2.,0,.85),P(2.06,0,1.25)],.05,GOLD,sp=0)
gondola(-1.2,3.2,80);gondola(1.5,13,100);light((52,0,40),5.5,('7AC0EC','FFE8C8'),1.1,1.0,'FFDEA8')
box((-2.2,-3.2,-.05),(1.05,2.2,.32),mat('D8CBB0',.9,.15,.5,7),.02)
go(dict(W=((-.9,-5.6,1.75),(.35,8,2.0),25,None,8)))
