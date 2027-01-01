NAME='doors2';exec(open('sndkit.py').read());exec(open('sfx9.py').read())
say_all([(k,a,d,1.12) for k,a,d in VO]);S=At
def jig(n,d,g=.05,f=170):[tick(S(n,q),g,f*6) for q in np.arange(0,d,.24)]
bounce_(0,S('b1',0),.8,0);jig('a1',1.7);jig('a2',1.7);wh(S('a1',.2),.07,1.1,150,1500);wh(S('a3',0),.13,2.3,150,2600)
def open_(n,d=.08,g=.1):creak(S(n,0),.16,.03);wh(S(n,d),g,.35,300,4000)
open_('b1');z=nz(2.9,60,700);add(z*.6,S('b1',.05),.10);[bubble(S('b1',q),.05,500+300*r.random()) for q in np.arange(.1,2.8,.17)];[bass(28+(i%2),S('b1',.5+.24*i),.14) for i in range(6)];pop(S('b2',.08),.03);door(S('b2',.52),.34)
open_('b3');[pluck(m,S('b3',.15+.2*i),.05,1.6) for i,m in enumerate((64,71,76,83,88,95))];hum(S('b3',.1),3.1,.03);tone(S('b3',.55),300,900,1.2,.03);[tone(S('b3',q),1300,1300,.08,.02) for q in(1.3,1.5)];wh(S('b4',.55),.16,.4);door(S('b4',.92),.34)
open_('b5');[pluck(m,S('b5',.1+.25*i),.05,.9) for i,m in enumerate((60,60,60,60,64,67,67,67))];[bell(S('b5',.1+.5*i),m,.03) for i,m in enumerate((84,81,77,84))];boom(S('b6',.02),.18);[tick(S('b6',q),.05,500) for q in(.1,.24,.38)];wh(S('b6',.5),.1,.2);still(S('b7',0),.03);jig('b7',1.4,.03);door(S('b7',1.55),.07)
open_('b8');[tone(S('b8',q),1500,2300,.14,.02) for q in(.2,.35,1.3,2.2)];[(boom(S('b8',q),.16+.08*i),thud(S('b8',q),.16,50)) for i,q in enumerate((1.25,1.82,2.38,2.95))];rumble(S('b8',1.1),3.4,.10,26,90);roar(S('b9',1.0),.55,.24);door(S('b9',1.52),.42);boom(S('b9',1.52),.24)
[tone(S('b10',.25*i),220*1.12**i,233*1.12**i,.5,.035) for i in range(12)];hum(S('b10',0),3.1,.03);[pop(S('b10',1.55+.16*i),.06*.75**i,420) for i in range(5)]
still(S('c1',.0),.03);[bass(33+(i%2),S('c1',.3+.3*i),.14) for i in range(4)];[(door(S('c2',.25+.42*i),.18),wh(S('c2',.25+.42*i),.10,.3)) for i in range(4)];roar(S('c2',1.7),.8,.18);glop(S('c2',.3),.12,120);boom(S('c2',1.55),.24)
# the chase
ride(S('d1',0),S('e1',0),(40,43,45,47,40,43,45,38),.1600,1.05);steps('d1',.02,1.35,.092,.10,170);roar(S('d1',.1),1.,.12);rumble(S('d1',0),1.4,.18,30,140)
for t in(.0,.34,.24,.66,.62,.98,.84,1.24,1.14,1.56,1.24,1.66,1.56,2.04,1.8,2.1,2.0,2.45,2.5,2.9,2.62,3.0,2.86,3.3,2.9,3.44):door(S('d2',t+.06),.11)
[wh(S('d2',t),.07,.3) for t in(.08,.72,1.24,1.9,2.72)];steps('d2',.05,3.6,.095,.06,170);steps('d3',.02,1.2,.092,.10,170);roar(S('d3',.3),.8,.12)
wh(S('e1',0),.14,.2);boom(S('e1',.04),.28);[thud(S('e1',q),.05,90) for q in(.1,.14,.2)];still(S('e1',2.0),.025);tone(S('e2',.35),500,900,.16,.05);creak(S('e2',.3),.25,.02);still(S('e2',.0),.02)
[(chord(S('e3',.9+.0*i),(60,67,72,76,79,84),.05,3.5)) for i in range(1)];[bell(S('e3',.9+.16*i),m,.035) for i,m in enumerate((72,76,79,84,88,91,96,91,88,91,96,100))]
for m in(60,64,67,72,76):x=B_(4.4);add(sum(np.sin(2*np.pi*440*2**((m-69)/12)*k*x+.6*np.sin(2*np.pi*5*x))/k**1.6 for k in(1,2,3))*np.minimum(1,x*.9)*np.minimum(1,(4.4-x)*2).clip(0),S('e3',.5),.020)
bounce_(S('e4',0),S('e4',2.6),.9,5);[boing(S('e4',q),.05,200,.3) for q in(.0,.87,1.74)];jig('e5',1.,.03)
creak(S('f1',0),.4,.05);wh(S('f1',.34),.06,.3);still(S('f1',.6),.035);tick(S('f1',1.15),.04,2400)
wh(S('g1',.05),.09,.8,150,1700);still(S('g1',.0),.02);jig('g1',1.7,.05);[pluck(m,S('g1',.95+.16*i),.06,.5) for i,m in enumerate((67,64,60,55))];bass(36,S('g1',1.55),.16)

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
wh(At("z1",0),.10,1.0,250,3500);tone(At("z1",0),200,1400,1.1,.035);ride(At("z1",.0),At("z2",0),(40,40,43,45),.1600,1.1);still(At("z2",0),.03);[thud(At("z2",q),.30,110) for q in(.10,.18,.26)];boom(At("z2",.35),.40);roar(At("z2",.36),.85,.20);crash_(At("z2",.36),.14);wh(At("z2",.4),.16,.7,90,2500);thud(At("z2",1.13),.40,60);tick(At("z2",1.13),.12,500)
finish('/home/user/videos/shorts/v2/FINAL2_short_3_every_door_is_a_different_world.mp4')
