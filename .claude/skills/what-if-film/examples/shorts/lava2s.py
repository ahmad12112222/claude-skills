NAME='lava2';exec(open('sndkit.py').read());exec(open('sfx9.py').read())
VO=TL['VO']
def sizz(t,d=.5,g=.07):x=B_(d);z=nz(d,2600,11000)[:len(x)];add(z*np.exp(-x*5/d)*np.minimum(1,x*60),t,g);z2=nz(d,500,2200)[:len(x)];add(z2*np.exp(-x*9/d),t,g*.5)
def rumble(t,d,g=.10,lo=28,hi=130):z=nz(d,lo,hi);n=np.linspace(0,1,len(z));add(z*np.sin(np.pi*n)**.35,t,g)
def glop(t,g=.07,f=None):f=f or r.uniform(90,210);x=B_(.16);add(np.sin(2*np.pi*np.cumsum(f*(1+1.6*(x/.16)**2))/sr)*np.exp(-x*9)*np.minimum(1,x*200),t,g)
def boom(t,g=.34):x=B_(.9);add(np.sin(2*np.pi*(38*x+70*(1-np.exp(-x*9))/9))*np.exp(-x*4.4),t,g);z=nz(.5,60,900);add(z*np.exp(-np.arange(len(z))/sr*9),t,g*.45)
def crash_(t,g=.2):
    z=nz(.7,700,9000);add(z*np.exp(-np.arange(len(z))/sr*7),t,g)
    for k in range(7):tick(t+.03+.05*k*r.uniform(.6,1.4),g*.4,r.uniform(700,1900))
def roar(t,d,g=.16):
    x=B_(d);f=np.cumsum(70+34*np.sin(np.pi*x/d)+9*np.sin(2*np.pi*23*x))/sr;y=np.tanh(2.2*sum(np.sin(2*np.pi*f*k+k)/k**.55 for k in range(1,11))*.5)*(.75+.25*np.sin(2*np.pi*31*x));z=nz(d,200,1600)[:len(x)];add((y*.7+z*.6*np.abs(y))*np.minimum(1,x*9)*np.minimum(1,(d-x)*5).clip(0),t,g)
def snap(t,g=.10):z=nz(.07,1200,7000);add(z*np.exp(-np.arange(len(z))/sr*60),t,g,mu)
def hat(t,g=.022):z=nz(.04,6000,14000);add(z*np.exp(-np.arange(len(z))/sr*130),t,g,mu)
def saw(m,t,d,g):x=B_(d);f=440*2**((m-69)/12);add(np.tanh(sum(np.sin(2*np.pi*f*k*x)/k for k in range(1,7))*.8)*np.minimum(1,x*300)*np.exp(-x*3.2/d)*np.minimum(1,(d-x)*60).clip(0),t,g,mu)
# the room is always cooking
rumble(0,N/sr,.040,30,110)
for t in np.arange(.1,N/sr,.23):glop(t+r.uniform(0,.2),r.uniform(.012,.032))
say_all([(k,a,d,1.12) for k,a,d in VO])
def ride(t0,t1,root=(40,40,43,38),b=.1875,g=1.,lead=1):   # 160 a minute
    i=0
    while t0+i*b<t1-.04:
        t=t0+i*b;m=root[(i//8)%len(root)];bass(m,t,.13*g) if i%2==0 else bass(m+12,t,.07*g)
        if i%4==0:drum(t,.24*g)
        if i%4==2:snap(t,.11*g)
        hat(t,.026*g)
        if lead:q=(24,27,31,27,24,27,34,31)[i%8];pluck(m+q,t,.034*g,.22)
        if i%8==0:saw(m+12,t,.5,.035*g);saw(m+19,t,.5,.025*g)
        i+=1
def still(t,g=.05):pluck(88,t,g,1.2);pluck(83,t+.02,g*.7,1.2)
# hook
wh(.0,.10,1.0,200,2600);rumble(0,1.4,.16,40,300);still(1.45,.04)
for d in(.25,.6,1.0):glop(d,.06)
# the slipper
ride(At('a2',0),At('a2',2.45),(40,40),.25,.45,1);tone(At('a2',2.72),1100,300,.36,.05);sizz(At('a2',3.06),.9,.20);glop(At('a2',3.07),.14,120)
boom(At('a3',.02),.26);wh(At('a3',0),.10,.2);tick(At('a4',.0),.03);still(At('a4',.02))
# run the hall
wh(At('b1',0),.10,2.1,150,1900);ride(At('b1',0),At('b1',2.2),(40,43),.1875,.55,0);[bell(At('b2',.06+.07*i),m,.035) for i,m in enumerate((72,76,79,84,88,91))]
# go
ride(At('c1',.10),At('c4',0),(40,43,45,38));wh(At('c1',.33),.14,.5,400,5200);thud(At('c2',.10),.16,110);glop(At('c2',.12),.14,100);sizz(At('c2',.13),.35,.07);boing(At('c2',.11),.05,150);wh(At('c2',.72),.13,.45,400,5200);wh(At('c3',0),.10,.5,300,4000);thud(At('c3',.62),.16,110);glop(At('c3',.64),.14,95);sizz(At('c3',.64),.35,.07)
[tick(At('c4',q),.030,900+300*(i%2)) for i,q in enumerate(np.arange(.05,2.5,.33))];tone(At('c4',2.28),300,500,.18,.05);tone(At('c5',0),700,120,.5,.06);glop(At('c5',.1),.12,80);glop(At('c5',.4),.12,110);still(At('c6',.0),.03)
# something swims
for i,q in enumerate((0,.42,.80,1.10,1.34,1.52,1.66,1.78)):bass(28 if i%2==0 else 29,At('c7',q),.26);bass(40 if i%2==0 else 41,At('c7',q),.12)
wh(At('c7',0),.04,1.8,150,700)
# Dad
[snr(At('d1',q),.06) for q in(.5,1.6)];bubble(At('d1',2.55),.06);wh(At('d2',0),.13,.45,400,5200);boing(At('d2',.46),.20,120,.6);thud(At('d2',.46),.18,90);tone(At('d2',.56),300,1400,.5,.06)
# the table
wh(At('e1',0),.08,.2);thud(At('e1',.20),.26,80);crash_(At('e1',.21),.05);[tick(At('e1',q),.06,500) for q in(.9,1.25,1.7,2.0,2.3,2.6)];sizz(At('e1',.5),2.3,.07);[bubble(At('e1',q),.05,500) for q in np.arange(1.2,2.9,.19)];tone(At('e1',1.25),880,880,.12,.06);tone(At('e1',2.0),880,880,.12,.06);tone(At('e1',2.75),1320,1320,.2,.06)
ride(At('e2',.25),At('e3',0),(45,45),.1875,.9);wh(At('e2',.25),.16,1.,200,3200);tone(At('e2',.35),500,1000,.7,.02)
boom(At('e3',0),.42);crash_(At('e3',.02),.34);rumble(At('e3',0),.7,.15)
[tone(At('f1',q),420,300,.16,.025) for q in(.1,.55,.95)];wh(At('f1',1.35),.10,.3);thud(At('f1',1.65),.24,75);glop(At('f1',1.66),.18,80);sizz(At('f1',1.67),.5,.09)
# surfing
ride(At('f1',1.68),At('f4',0),(40,43,45,47));wh(At('f2',0),.10,1.5,500,4200);wh(At('f3',.0),.14,.6,300,5200);wh(At('f3',.55),.12,.6,300,5200);[bell(At('f3',.3+.07*i),m,.025) for i,m in enumerate((76,79,83,88))]
tick(At('f4',.0),.05,700);pop(At('f4',.08),.10,300);still(At('f4',.1),.03)
# it stands up
rumble(At('g1',.1),2.4,.34,26,160);roar(At('g1',1.35),1.15,.20);[glop(At('g1',q),.16,70+30*i) for i,q in enumerate((.3,.55,.8,1.05))];[bass(28+i,At('g1',.3+.28*i),.20) for i in range(5)];boom(At('g1',.35),.24)
boom(At('g2',0),.24);roar(At('g2',.1),2.1,.06);still(At('g3',0),.04)
ride(At('g4',0),At('h3',0),(38,38,41,43,45,45),.1700,1.1);roar(At('g4',.0),1.3,.16);rumble(At('g4',0),1.3,.22);[bubble(At('g4',q),.06,300) for q in np.arange(.05,1.3,.13)]
wh(At('h1',.12),.26,.7,90,2400);roar(At('h1',.1),.6,.10);rumble(At('h1',.1),.8,.2);steps('h2',.05,1.3,.13,.12,150);wh(At('h2',0),.13,1.3,500,4200);[sizz(At('h2',q),.2,.05) for q in np.arange(.1,1.3,.13)]
# the jump: everything stops
boom(At('h3',0),.46);wh(At('h3',.08),.08,1.9,90,900);x=B_(1.8);add(np.sin(2*np.pi*55*x)*np.sin(np.pi*x/1.8)*.5,At('h3',.1),.12);roar(At('h3',.5),1.5,.07);[thud(At('h3',q),.16,60) for q in(.45,.60,1.15,1.30)]
thud(At('i1',.16),.32,80);boom(At('i1',.16),.20);[bell(At('i1',.78+.09*i),m,.05) for i,m in enumerate((72,76,79,84))];[pluck(m,At('i1',.80),.07,1.2) for m in(60,64,67,72)];[z for z in [add(nz(.5,2000,9000)*np.exp(-np.arange(int(.5*sr))/sr*6),At('i1',.75),.05)]]
still(At('i2',0),.035);tone(At('i2',2.3),200,120,.6,.06)
rumble(At('i3',.1),1.4,.26);sizz(At('i3',.25),.8,.09);tone(At('i3',.28),300,900,.5,.05);boom(At('i3',.82),.30);wh(At('i3',.82),.2,.5);ride(At('i3',.82),At('i3',1.6),(40,40),.1875,.8,0)

# ---------------- the second versions: every whip of the camera makes a noise
NM_=[a for a,_ in TL["L"]]
for i,ct in enumerate(TL["CT"]):
    if ct=="hard":continue
    t=T0[NM_[i+1]]
    if ct[:4]=="whip" or ct[:4]=="tilt":wh(t-.16,.075,.30,700,6500);wh(t-.05,.03,.16,2500,9000)
    if ct=="zoom":wh(t-.22,.07,.30,180,2200);tone(t-.20,160,620,.24,.03);thud(t+.02,.10,70)
    if ct[:4]=="spin":wh(t-.18,.07,.36,400,4200);tone(t-.16,900,260,.34,.022)
def rewind_(t,d):
    add(nz(d,900,7000)*np.minimum(1,B_(d)*30),t,.030)
    for k in range(int(d/.045)):tone(t+k*.045,2600-60*k if k%2 else 1500+50*k,1700 if k%2 else 2700,.04,.035)
    tone(t,300,2600,d,.03);tick(t,.10,1500);tick(t+d-.02,.12,900)
if "rw" in T0:rewind_(At("rw",0),dict(TL["L"])["rw"])
roar(At("z1",0),1.5,.16);rumble(At("z1",0),2.5,.24);boom(At("z1",.0),.34);ride(At("z1",0),At("rw",0),(38,38,41,43),.1600,1.25);[bubble(At("z1",q),.06,300) for q in np.arange(.05,1.4,.12)];wh(At("z2",0),.12,.6,200,3000);roar(At("z2",.15),1.0,.13);boom(At("z2",.02),.26);crash_(At("z2",1.02),.05)
finish('/home/user/videos/shorts/v2/FINAL2_short_1_the_floor_is_lava.mp4')
