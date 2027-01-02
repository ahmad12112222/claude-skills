"""The playground: a bench, a tree, chalk on the ground, the school behind.   play.py DIR W H SPP cams.."""
exec(open('front.py').read().split("# the wall, the gate")[0].replace("box((0,12,-.06),(30,26,.05),gr,0)","box((0,12,-.10),(30,26,.05),gr,0)"))
box((0,6.2,-.02),(13,7.8,.035),mat('B8B4BE',.9,.10,.25,14),0);wh=mat('F8F4EA',.9);r=np.random.default_rng(6)
for i in range(6):[box((3.4+.52*q+(.26 if i%2 else .0),5.0+.52*i,.02),(.24,.24,.002),mat(('F6D46A','F7A8B4','A8D8F0')[i%3],.95),0) for q in((0,1) if i%2==0 else (0,))]
def bench(x,y,ro=0):
    M=Rz(ro);P=lambda *q:A(x,y,0)+M@A(*q);[box(P(0,-.14+.14*i,.45),(.95,.055,.022),OAK,.01,M) for i in range(3)];[box(P(0,.22,.66+.14*i),(.95,.02,.055),OAK,.01,M) for i in range(2)];[(box(P(q,0,.22),(.03,.20,.22),DK,.006,M),box(P(q,.21,.60),(.03,.03,.22),DK,.006,M)) for q in(-.78,.78)]
bench(-2.5,8.2);tree(-4.6,9.2,0,4.2,1.6,3,('6CBB4E','8ACC52','58A844'));tree(6.6,10.2,0,3.8,1.4,6,('E8A83A','F0BC4A','DE9430'));tree(-9.6,8.,0,3.8,1.4,8);box((-4.6,9.2,.10),(.75,.75,.10),mat('B8AE98',.95),.03)
lathe((1.6,6.1,.16),[(.16*math.cos(t),.16*math.sin(t)) for t in np.linspace(-1.55,1.55,14)],mat('E2463E',.4,coat=.6),24);[box((7.6+.0*i,7.2+1.1*i,.9),(.05,.05,.9),mat('3E7AC0',.5),.01) for i in range(3)];[tube([(7.6,7.2,.5+.4*i),(7.6,9.4,.5+.4*i)],.03,mat('E8B03A',.5),sp=0) for i in range(4)]
for q in(-1,1):
    for i in range(5):x,y=q*(4.0+1.7*i),13.9;blob((x,y,.22),.42,('58A844','6CBB4E')[i%2],sd=i);[lathe((x+r.uniform(-.35,.35),y-.25+r.uniform(-.1,.1),.48+r.uniform(0,.1)),[(0,-.02),(.05,0),(0,.04)],mat(('F0587A','F6D04A','FFFFFF','E8783A')[k%4],.8),8) for k in range(8)]
sunroom((50,0,40),5.6,1.05)
go(dict(W=((.6,-1.2,1.65),(-.2,12.5,2.15),27,None,8),B=((-1.9,4.9,1.15),(-2.7,9.0,.98),36,None,8),K=((-4.9,11.3,1.5),(1.2,4.2,1.1),26,None,8)))
