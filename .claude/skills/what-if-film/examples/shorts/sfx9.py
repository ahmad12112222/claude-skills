"""Big noises for the Shorts.   exec after sndkit.py"""
VO=TL["VO"]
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

def ice_(t,g=.05):   # time seizing up
    for i in range(9):x=B_(.5);f=2400*1.19**(i%6)+r.uniform(-60,60);add(np.sin(2*np.pi*f*x)*np.exp(-x*9),t+.03*i,g*.5)
    tone(t,1800,90,.9,g*1.4);z=nz(.9,3000,12000);add(z*np.exp(-np.arange(len(z))/sr*5),t,g*.5)
def hum(t,d,g=.02):x=B_(d);e=np.minimum(1,x*3)*np.minimum(1,(d-x)*3).clip(0);add(sum(np.sin(2*np.pi*f*x+k)*(.6+.4*np.sin(2*np.pi*.37*(k+1)*x)) for k,f in enumerate((220,329.6,440.7,660.2)))*e,t,g)
def quack(t,g=.06,f=620):x=B_(.15);q=2*np.pi*np.cumsum(f*(1+.25*np.sin(np.pi*x/.15)))/sr;add(np.tanh(2*sum(np.sin(q*k)/k for k in(1,2,3,4,5)))*np.sin(np.pi*x/.15)**.6,t,g)
def chord(t,N_,g=.06,d=1.6):
    for m in N_:pluck(m,t+r.uniform(0,.012),g,d)
def choo(t,g=.35):z=nz(.35,900,9000);add(z*np.exp(-np.arange(len(z))/sr*9),t,g*.6);boom(t,g)
def door(t,g=.16):thud(t,g,120);tick(t+.01,g*.6,420);z=nz(.12,300,2500);add(z*np.exp(-np.arange(len(z))/sr*40),t,g*.8)
def creak(t,d=.35,g=.03):x=B_(d);f=np.cumsum(300+160*x/d+40*np.sin(2*np.pi*17*x))/sr;add(np.tanh(3*np.sin(2*np.pi*f))*np.sin(np.pi*x/d),t,g)
def horn(t,d=.5,g=.07):x=B_(d);add(np.tanh(1.5*sum(np.sin(2*np.pi*f*k*x)/k for f in(349,440) for k in(1,2,3)))*np.minimum(1,x*60)*np.minimum(1,(d-x)*30).clip(0),t,g)
def buzz(t,d,g=.05,f0=190,wob=18,am=5.):x=B_(d);f=np.cumsum(f0+wob*np.sin(2*np.pi*3.1*x)+wob*.7*np.sin(2*np.pi*7.3*x+1))/sr;add(np.tanh(1.6*sum(np.sin(2*np.pi*f*k)/k**.8 for k in range(1,8)))*(.7+.3*np.sin(2*np.pi*am*x))*np.minimum(1,x*40)*np.minimum(1,(d-x)*40).clip(0),t,g)
def bounce_(t0,t1,g=1.,key=0,b=.1667,mel=(76,79,76,72,74,77,74,71),rt=(48,48,53,43)):   # a cheeky tune, 180 a minute
    i=0
    while t0+i*b<t1-.04:
        t=t0+i*b;m=rt[(i//8)%len(rt)]+key
        if i%4==0:bass(m,t,.15*g);drum(t,.18*g)
        if i%4==2:snap(t,.08*g);[pluck(m+q,t,.030*g,.2) for q in(12,16,19)]
        if i%8 in(0,1,3,4,6):pluck(mel[(i//2)%len(mel)]+key,t,.034*g,.3)
        hat(t,.018*g);i+=1
