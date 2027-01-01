NAME='home2';exec(open('sndkit.py').read());exec(open('sfx9.py').read())
say_all([(k,a,d,1.12) for k,a,d in VO]);S=At
def brr(t,g=.10):[tone(t+.16*i,150,150,.11,g,1.) for i in(0,1)];[tick(t+.016*i,g*.35,420) for i in range(16)];bell(t+.02,88,.04);bell(t+.10,93,.04)
def rattle(t,d,g=.05):[tick(t+q,g*r.uniform(.4,1),r.uniform(700,2600)) for q in np.arange(0,d,.045)];rumble(t,d,g*2.6,90,700)
brr(S('a1',.18));E0=S('h1',.30)
# the clock, quicker and quicker
t=S('a1',1.3);
while t<E0:
    u=t/E0;tick(t,.035+.03*u,1500 if int(t*4)%2 else 1100);t+=.5-.34*u
still(S('a2',0),.03);[tick(S('a2',q),.04,2400) for q in(.3,.7,1.1,1.4)];buzz(S('a2',0),1.7,.018,230);creak(S('a2',.6),.8,.03);tone(S('a3',0),500,200,.5,.05);bell(S('a3',1.16),91,.05);[bell(S('a3',1.2+.07*i),m,.03) for i,m in enumerate((84,88,91))]
ride(S('a4',.50),S('a6',0),(43,46,48,50),.1579,1.1);bounce_(S('a6',.1),S('a7',.4),.35);ride(S('a7',.5),S('f2',0),(43,46,48,50,43,46,41,45),.1579,1.1);wh(S('a4',.1),.14,.45,300,4500);crash_(S('a4',.52),.12)
for n,d in(('a4',.72),('a5',1.6),('d3',1.75),('b1',1.95),('b2',2.6),('c1',1.85),('c2',1.4),('d1',1.05),('d2',1.7),('e1',1.95),('e2',.34)):rattle(S(n,.52 if n=='a4' else 0),d)
wh(S('a5',.1),.14,1.2,200,4000);door(S('b1',0),.34);still(S('a6',.1),.02);[bubble(S('a6',q),.03,1400) for q in np.arange(.2,1.5,.5)];[tick(S('a6b',q),.05,700) for q in np.arange(.05,1.,.13)];bell(S('a7',.42),91,.07);wh(S('a7',.5),.16,.6,200,4000);horn(S('d3',.3),.3,.05);[pluck(60+q,S('d3',.12*i),.06,.5) for i,q in enumerate((0,4,7,12,16,12,7,4,0,4,7,12,16))];bark(S('e3',.5),.1,180);bark(S('e3',.7),.1,180);[bell(S('b1',.1+.3*i),m,.035) for i,m in enumerate((84,81,77,84,81,77))];boom(S('b2',.42),.30);glop(S('b2',.44),.24,120);wh(S('b2',.42),.16,.5);[wh(S('b2',.5+.3*i),.05,.25) for i in range(3)]
cheer=lambda t,d,g:(add(nz(d,500,3000)*np.sin(np.pi*np.linspace(0,1,int(d*sr)))**.6*(.8+.2*np.sin(2*np.pi*7*B_(d))),t,g),[tone(t+r.uniform(0,d*.6),r.uniform(700,1300),r.uniform(900,1900),r.uniform(.2,.5),.012) for _ in range(14)])
cheer(S('c1',0),1.9,.06);tone(S('c1',.1),2300,2300,.3,.03);thud(S('c2',.34),.34,160);bell(S('c2',.35),67,.07);wh(S('c2',.36),.14,.5);cheer(S('c2',.80),2.3,.20);[horn(S('c2',.9+.22*i),.18,.03) for i in range(3)]
for q in(.28,.62):wh(S('d1',q),.22,.3,200,3000)
wh(S('d2',0),.12,1.,300,4000);pop(S('d2',.55),.08,300)
[bark(S('e1',q),.24) for q in(.28,.52,1.15,1.4)];steps('e1',0,1.9,.085,.06,140);growl(S('e2',0),.35,.14);z=nz(.34,800,8000);add(z*np.sign(np.sin(2*np.pi*46*np.arange(len(z))/sr)).clip(0)*np.exp(-np.arange(len(z))/sr*5),S('e2',.34),.36);growl(S('e2',.5),1.,.07);steps('e2',.4,1.3,.10,.08,170)
steps('f1',.02,1.6,.095,.10,230);[tick(S('f1',q),.06,1300) for q in np.arange(.05,1.55,.09)];x=B_(1.5);add(np.sin(2*np.pi*50*x)*np.sin(np.pi*x/1.5)*.5,S('f2',0),.18);wh(S('f2',0),.14,1.4,80,1200);bark(S('f2',.75),.08,110)
ride(S('g1',0),S('h1',.36),(45,46,47,48),.1429,1.15,1);wh(S('g1',0),.16,.6,150,3800);crash_(S('g1',.62),.5);boom(S('g1',.62),.4);[bell(S('g1',.66+.04*i),r.uniform(88,104),.03) for i in range(12)]
for i in range(4):
    n=f'w{i+1}';wh(S(n,0),.10,.3);[glop(S(n,q),.05,r.uniform(200,500)) for q in np.arange(.05,.9,.10)];[bubble(S(n,q),.03,900) for q in np.arange(.1,.9,.17)];[bell(S(n,.05+.05*j),84+5*i+4*(j%3),.03) for j in range(4)]
wh(S('h1',0),.18,.34,200,5000);thud(S('h1',.34),.34,80);bell(S('h1',.40),84,.10);bell(S('h1',.40),88,.08);still(S('h2',.1),.03);still(S('j1',0),.02);z=nz(.3,1500,8000);add(z*np.exp(-np.arange(len(z))/sr*10),S('j1',.10),.05);still(S('j1',1.6),.02);[pluck(m,S('j2',.1+.2*i),.05,.6) for i,m in enumerate((72,71,67,64,60))];growl(S('j2',1.2),.5,.02)
brr(S('j3',.72),.14);tone(S('j3',1.05),420,900,.4,.06);[bass(28+i,S('j3',1.1+.25*i),.2) for i in range(4)];tick(S('j3',1.9),.06,1500)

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
ride(At("z1",0),At("z2",.18),(43,46,48,50),.1500,1.3);[bark(At("z1",q),.13,180) for q in(.15,.45,.75)];steps("z1",.02,1.0,.11,.10,200);[tick(At("z1",q),.10,1200) for q in np.arange(0,1.05,.25)];wh(At("z2",0),.10,.22,400,5000);boom(At("z2",.20),.34);crash_(At("z2",.20),.26)
finish('/home/user/videos/shorts/v2/FINAL2_short_5_60_seconds_to_get_home.mp4')
