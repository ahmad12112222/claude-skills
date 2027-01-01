NAME='mumtest'
exec(open('sndkit.py').read());VO=[tuple(q) for q in TL['VO']]
say_all([(a,b,c_,1.05) for a,b,c_ in VO])
def creak(t,d,g=.05,f=300):x=B_(d);q=np.cumsum(f*(1+.35*np.sin(2*np.pi*2.2*x)+.15*np.sin(2*np.pi*17*x)))/sr;add(np.sign(np.sin(2*np.pi*q))*np.abs(np.sin(2*np.pi*q*.5))**9*np.sin(np.pi*x/d)**.6,t,g)
def jing(t,g=.02,n=4):[bell(t+.035*i,m,g*(1-.15*i)) for i,m in enumerate((98,103,100,105,101)[:n])]
def chirp(t,g=.010):[tone(t+.11*i,3200+300*(i%2),4300,.07,g) for i in range(3)]
def room(t0,t1,g=.010):add(nz(t1-t0,200,1500)*.8,t0,g)
def heart(t,g=.16):thud(t,g,52);thud(t+.16,g*.7,46)
def burp(t,g=.22):x=B_(.62);f=92+26*np.sin(np.pi*x/.62)-20*x;q=np.cumsum(f*(1+.10*np.sin(2*np.pi*23*x)))/sr;y=sum(np.sin(2*np.pi*q*k)*np.exp(-((f*k-520)/360)**2)+.4*np.sin(2*np.pi*q*k)/k for k in range(1,14));add(np.tanh(y)*np.minimum(1,x*40)*np.clip((.62-x)*9,0,1),t,g)
room(0,c,.012);[chirp(q) for q in(.5,2.9,5.2,9.6,13.4,18.5)];[tick(q,.012,2100) for q in np.arange(.1,16.0,.5)];[bubble(q,.012,420) for q in np.arange(2.5,4.5,.17)]
# the bag
pluck(64,At('s1',.1),.05,1.6);pluck(71,At('s1',.1),.03,1.6);jing(At('s1',1.25),.035,5);wh(At('s1',2.38),.05,.3)
# sneaking about: plucked strings on tiptoe
seq(At('s2',0),At('s5',.28),((45,57,60,64),(45,57,60,64),(41,57,60,65),(40,56,59,64)),(69,None,72,None,71,None,68,None,69,None,64,None,68,None,None,None),.19,.10,.026,.040,.32)
[tick(At('s2',.15+.307*i),.030,1500) for i in range(6)];thud(At('s2',.10),.16,170);thud(At('s2',.21),.16,190);wh(At('s2',.24),.07,.24);tone(At('s2',.26),260,620,.22,.03);tick(At('s2',.74),.03,800);tick(At('s2',1.16),.03,700)
[(tick(At('s3',q),.045,900+80*(i%3)),thud(At('s3',q),.02,190)) for i,q in enumerate(np.arange(.15,2.1,.115))];tone(At('s3',1.5),500,900,.6,.018)
wh(At('s4',.24),.07,.22);wh(At('s4',.68),.07,.20);tick(At('s4',.62),.03,800);tick(At('s4',.78),.03,800)
# caught
wh(At('s5',.12),.20,.26,300,5200);thud(At('s5',.34),.50,82);z=nz(.09,700,6500);add(z*np.exp(-np.arange(len(z))/sr*55),At('s5',.34),.34);thud(At('s5',.34),.30,48);jing(At('s5',.38),.03,3);snr(At('s5',.40),0) if 0 else None
wh(At('s6',0),.12,.34);boing(At('s6',.28),.06,170,.35);bass(33,At('s6',.02),.20)
[heart(At('s7',q),.10) for q in(.0,.55,1.1,1.6)];wh(At('s7',.12),.06,.25);wh(At('s7',.72),.04,.2);wh(At('s7',1.12),.04,.2);pop(At('s7',.5),.03,900)
pluck(45,At('s8',.0),.10,2.);pluck(52,At('s8',.0),.06,2.);pluck(57,At('s8',1.38),.05,1.2);tone(At('s8',1.38),980,985,.5,.014)
wh(At('s9',0),.06,.3);heart(At('s9',.05),.12);heart(At('s9',.95),.12);tick(At('s9',.86),.03,800)
# it
[thud(At('s10',q),.14,120) for q in(.20,.27,.34,.41)];[jing(At('s10',q),.016,2) for q in(.2,.33)];tick(At('s10',.62),.14,1700);creak(At('s10',.60),.55,.09,230);creak(At('s10',.95),.5,.06,150);growl(At('s10',1.0),1.05,.15);boom_=thud(At('s10',.98),.30,50);tone(At('s10',1.12),220,660,.25,.04);[tick(At('s10',q),.05,700) for q in(1.64,1.74)]
seq(At('s11',0),At('s12',.5),((48,60,64,67),(43,59,62,67)),(76,None,79,None,76,None,74,None),.18,.11,.024,.034,.35);[thud(At('s11',.3+q*.37),.07,210) for q in range(3)]
# the toast
wh(At('s12',.50),.26,.22,300,6000);thud(At('s12',.62),.34,90);tick(At('s12',.63),.14,1900);jing(At('s12',.66),.03,4);[tick(At('s12',q),.06,500) for q in(.84,1.0,1.16)];tone(At('s12',1.34),260,120,.16,.10)
burp(At('s12',1.62));pluck(60,At('s12',2.16),.05,.3);pluck(72,At('s12',2.16),.04,.3)
finish('/home/user/videos/new_look_test.mp4')
