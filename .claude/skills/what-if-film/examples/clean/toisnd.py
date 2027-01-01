NAME='toi'
exec(open('sndkit.py').read());VO=[tuple(q) for q in TL['VO']];say_all([(a,b,c_,1.05) for a,b,c_ in VO])
ms=open('mumtests.py').read();exec(ms[ms.index('def creak('):ms.index('room(0,c,.012)')])
def choir(t,d,ch,g=.05,att=.8,rel=.5):   # a lot of people saying aah
    x=B_(d);n=len(x);env=np.minimum(1,x/att)*np.minimum(1,(d-x)/rel).clip(0);o=np.zeros(n);R=np.random.default_rng(7)
    for m in ch:
        f=440*2**((m-69)/12)
        for v in range(5):
            vb=1+.0045*np.sin(2*np.pi*(4.6+.35*v)*x+R.uniform(0,6))+R.normal()*.0028;q=np.cumsum(f*vb)/sr
            for k in range(1,15):
                fk=f*k;A=np.exp(-((fk-780)/170)**2)+.62*np.exp(-((fk-1180)/190)**2)+.22*np.exp(-((fk-2750)/420)**2)+.10/k
                if A>.012:o+=A*np.sin(2*np.pi*(q*k+R.random()))
    o+=nz(d,900,5200)[:n]*.5*np.abs(o).mean();o/=np.abs(o).max();k=int(.11*sr);w=np.zeros(n);[w.__setitem__(slice(j*k,None),w[j*k:]+o[:n-j*k]*(.42**j)) for j in range(5)];w/=np.abs(w).max();add(w*env,t,g*2.2,fx)
def organ(t,d,ch,g=.03):x=B_(d);add(sum(np.sin(2*np.pi*440*2**((m-69)/12)*h*x)/h**.9 for m in ch for h in(1,2,3,4,6))*np.minimum(1,x*9)*np.minimum(1,(d-x)*5).clip(0),t,g*.5)
def polka(t0,t1,g=1.,rad_=1):   # out of a very small speaker
    i=0;ME=(72,76,79,76,77,74,71,74,72,76,79,84,83,79,76,72)
    while t0+i*.16<t1-.04:
        t=t0+i*.16;tone(t,440*2**((ME[i%16]-69)/12),440*2**((ME[i%16]-69)/12),.14,.045*g,1.);tone(t,880*2**((ME[i%16]-69)/12),880*2**((ME[i%16]-69)/12),.12,.018*g,1.)
        if i%2==0:tone(t,220*2**(((48,55)[i//2%2]+12-69)/12)*2,220*2**(((48,55)[i//2%2]+12-69)/12)*2,.12,.035*g)
        else:tick(t,.02*g,1800)
        i+=1
def crowd(t,d,g=.02):z=nz(d,250,1400);x=np.arange(len(z))/sr;add(z*(.7+.3*np.sin(2*np.pi*1.3*x))*np.minimum(1,x*6)*np.minimum(1,(d-x)*6).clip(0),t,g)
def squelch(t,g=.25):x=B_(.20);add(nz(.20,200,2400)[:len(x)]*np.exp(-x*20)*(1+.8*np.sin(2*np.pi*46*x)),t,g);thud(t,g*.5,140)
def whistle(t,g=.05):x=B_(.45);add(np.sin(2*np.pi*(2350*x+16*np.sin(2*np.pi*34*x)/34*3))*np.minimum(1,x*60)*np.minimum(1,(.45-x)*30).clip(0),t,g)
def cue_(t,f0,f1,d,g):tone(t,f0,f1,d,g)
T_=lambda n:T0[n]

room(0,c,.010);crowd(0,T_('S3'),.020);[chirp(q,.012) for q in(.3,2.3,3.4)];seq(0,At('S1',.48),((48,60,64,67),(43,59,62,67)),(76,None,79,None),.18,.10,.022,.034,.3)
wh(At('S1',.34),.10,.18);thud(At('S1',.50),.42,88);tick(At('S1',.51),.12,1200);boing(At('S1',.58),.07,210,.4);tone(At('S1',.56),420,1250,.42,.030);tone(At('S1',.98),1250,500,.34,.024);tick(At('S1',1.37),.10,2400);wh(At('S2',.04),.05,.2);tone(At('S3',.14),300,290,.9,.018)
choir(At('S3',.25),c-At('S3',.25)+.1,(50,57,62,65),.045,1.6,.2)
finish('/home/user/videos/mum_film/new_look_moving.mp4')
