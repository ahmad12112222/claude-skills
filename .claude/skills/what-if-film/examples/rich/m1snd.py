NAME='m1'
exec(open('sndkit.py').read());VO=[tuple(q) for q in TL['VO']];say_all([(a,b,c_,1.05) for a,b,c_ in VO])
ms=open('mumtests.py').read();exec(ms[ms.index("def creak("):ms.index("room(0,c,.012)")])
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
# a sunny day
room(0,T_('A6')+1.2,.010);crowd(0,T_('A6')+.8,.016);[chirp(q,.012) for q in(.4,1.7,3.6,5.2,7.1)];seq(0,T_('A3')+.5,((48,60,64,67),(43,59,62,67)),(76,None,79,None,77,None,74,None,72,None,76,None,74,None,71,None),.18,.10,.022,.034,.3)
[tick(At('A1',q),.020,3100) for q in(.3,.8,1.25,1.8,2.2)];[thud(At('A2',q),.16,110) for q in(.22,.58,1.0)];tick(At('A2',1.0),.08,900);[bell(At('A2',.98+.05*i),m,.022) for i,m in enumerate((88,95,100))]
wh(At('A3',.36),.10,.18);thud(At('A3',.52),.42,88);tick(At('A3',.53),.12,1200);boing(At('A3',.60),.07,210,.4);tone(At('A3',.58),420,1250,.42,.030);tone(At('A3',1.0),1250,500,.34,.024);tick(At('A3',1.38),.10,2400)
wh(At('A4',.04),.05,.2);pop(At('A4',.1),.03,700);tone(At('A5',.14),300,290,.9,.018)
# it begins
choir(At('A6',.55),T_('A17')-At('A6',.55)+.02,(50,57,62,65),.030,2.4,.05);choir(At('A10',0),T_('A17')-T_('A10')+.02,(62,69,74,77),.032,2.2,.05);choir(At('A12',.30),T_('A17')-At('A12',.3)+.02,(50,57,65,69,81),.050,1.0,.05);organ(At('A12',.3),T_('A17')-At('A12',.3)+.02,(38,50,57,62),.026)
rumble_=lambda t,d,g:add(nz(d,24,120)*np.minimum(1,np.arange(int(d*sr))/sr*1.2)*1.0,t,g);rumble_(At('A6',.4),T_('A17')-At('A6',.4),.10)
[heart(At(n,q),.13) for n,q in(('A6',.9),('A6',1.8),('A7',.3),('A7',1.0),('A8',.1),('A8',.9))];tone(At('A7',.45),900,1400,.18,.02)
[tone(At('A9',0),1300,500,.58,.045),squelch(At('A9',.60),.34),tick(At('A9',.66),.12,2600),tick(At('A9',.86),.06,2900),wh(At('A9',.95),.14,.45)]
def ride_(t0,t1,N_,b=.155,g=1.):
    i=0
    while t0+i*b<t1:t=t0+i*b;bass(N_[i%len(N_)],t,.16*g);(drum(t,.20*g) if i%2==0 else tick(t,.05*g,5200));(pluck(N_[i%len(N_)]+24,t,.030*g,.2) if i%2 else 0);i+=1
ride_(At('A9',.95),At('A12',.35),(38,38,41,38,43,41,38,36))
[(thud(At('A10',q),.13,130),tick(At('A10',q),.04,800)) for q in np.arange(.02,1.7,.167)];wh(At('A10',0),.09,1.5,300,3000);[(thud(At('A11',q),.11,130)) for q in np.arange(.0,1.95,.167)];wh(At('A11',.58),.13,.2);thud(At('A11',.72),.20,170);tick(At('A11',.73),.12,1500);polka(At('A11',.80),T_('A12'),.55)
thud(At('A12',.34),.44,46);wh(At('A12',.34),.20,1.8,120,2600);x=B_(2.2);add(np.sin(2*np.pi*np.cumsum(70+260*(x/2.2)**2)/sr)*np.sin(np.pi*x/2.2)**.6,At('A12',.45),.09);[bell(At('A12',.36+.07*i),m,.03) for i,m in enumerate((74,77,81,86))]
wh(At('A13',0),.16,1.3,200,3600);wh(At('A14',0),.08,1.0,200,2600);[tone(At('A14',.10+.13*j),420,330,.10,.05) for j in range(3)];[wh(At('A14',.72+.07*j),.10,.07,300,2400) for j in range(6)];tone(At('A15',.25),700,240,.5,.035);heart(At('A15',.6),.14)
[(thud(At('A16',q),.13,130)) for q in np.arange(.0,1.9,.150)];polka(At('A16',0),T_('A17'),.9)
# nothing.  then a great deal of relief
tick(At('A17',.0),.05,500);tone(At('A17',.1),58,55,1.5,.05);tick(At('A17',.92),.06,700);tick(At('A17',1.02),.05,600)
x=B_(.9);add(nz(.9,300,3000)[:len(x)]*np.linspace(0,1,len(x))**2,At('A18',-.10),.06);[pluck(m,At('A18',.45),.045,1.6) for m in(60,64,67,72)];[chirp(At('A18',q),.012) for q in(.9,1.6)];room(T_('A18'),T_('A22'),.010)
tone(At('A19',0),900,160,.5,.05);pop(At('A19',.52),.12,300);[bell(At('A19',.55+.05*i),m,.03) for i,m in enumerate((84,88,91,96))];[wh(At('A19',.9+.09*j),.05,.07,300,2400) for j in range(9)];crowd(At('A19',.8),T_('A22')-At('A19',.8),.016);chirp(At('A19',1.9),.012)
tone(At('A19',1.42),1100,500,.28,.022);squelch(At('A19',1.72),.16);thud(At('A20',1.55),.16,120);thud(At('A20',.05),.30,76);wh(At('A20',0),.07,.15);polka(At('A20',.2),T_('A21'),.8)
seq(T_('A21'),At('A21',1.25),((48,60,64,67),(43,59,62,67)),(72,None,None,None,74,None,None,None),.18,.09,.020,.030,.3);[tick(At('A21',q),.05,900) for q in(.2,.5,.8)];whistle(At('A21',1.05),.045);x=B_(.8);thud(At('A21',1.36),.55,44);add(nz(.8,80,5000)[:len(x)]*np.exp(-x*6),At('A21',1.35),.30);wh(At('A21',1.33),.30,.5,200,7000);tone(At('A21',1.34),300,1900,.16,.05);[tick(At('A21',q),.03,500) for q in(2.2,2.5,2.9)];bell(At('A21',2.05),88,.05);bell(At('A21',2.15),93,.05)
# and back
x=B_(1.62);q=np.cumsum(900+700*np.sin(2*np.pi*9*x)+900*x)/sr;add((np.sin(2*np.pi*q)*.5+nz(1.62,1200,6000)[:len(x)]*.5)*np.minimum(1,x*20)*np.minimum(1,(1.62-x)*14).clip(0),T_('A22'),.075);[tick(At('A22',k),.07,1400+200*(j%3)) for j,k in enumerate(np.arange(0,1.5,.12))];thud(At('A22',1.56),.24,90)
_c=c;c0=T_('s1')
body=ms[ms.index("# the bag\n"):ms.index("finish(")];room(c0,_c,.012);[chirp(c0+q) for q in(.5,2.9,5.2,9.6,13.4,18.5)];[tick(c0+q,.012,2100) for q in np.arange(.1,16.0,.5)];[bubble(c0+q,.012,420) for q in np.arange(2.5,4.5,.17)];exec(body)
# rule two
tick(At('B1',.10),.05,1200);[tick(At('B1',q),.07,1700) for q in(.14,.27,.38,.47,.55)];heart(At('B1',.95),.14);heart(At('B1',1.55),.16);choir(At('B1',.85),1.19,(50,57,62,65),.040,.9,.03)
x=B_(1.3);thud(At('B1',2.0),.60,42);add(nz(1.3,60,3800)[:len(x)]*np.exp(-x*3.4),At('B1',2.0),.36);[tick(At('B1',2.2+.11*j),.06,700+230*(j%4)) for j in range(13)];tone(At('B1',2.3),1500,500,.74,.025);pop(At('B1',3.06),.10,420);tick(At('B1',3.36),.05,500);tone(At('B1',3.7),520,500,.3,.02);[pluck(m,At('B1',3.5),.035,.5) for m in(60,64)];pluck(55,At('B1',3.8),.05,.6)
# rule three
[(pop(At('B2',.2+.085*j),.05,420+45*j)) for j in range(14)];[tick(At('B2',q),.05,2200) for q in(1.72,1.80,1.88)];polka(At('B2',1.9),T_('B3'),.75)
tick(At('B3',.02),.10,900);heart(At('B3',.5),.16);heart(At('B3',1.3),.20);choir(At('B3',.55),1.95,(50,57,62,65,74),.060,1.2,.02);organ(At('B3',1.2),1.30,(38,50,57),.035);thud(At('B3',1.2),.44,46);thud(At('B3',2.50),.60,40)
finish('/home/user/videos/mum_film/mum_film_minute_1.mp4')
