"""Sound for clip five."""
import sys;NAME='c5';exec(open('sndkit.py').read())
CHS=((48,60,64,67),(43,59,62,67),(45,60,64,69),(41,57,60,65));lo=((45,57,60,64),(41,57,60,65));spy=((45,57,60,64),(45,57,60,63),(41,57,60,65),(40,56,59,64))
def slam(t,g=.20):thud(t,g,95);tick(t,g*.5,800);wh(t-.10,.05,.14,400,4000)
def ping(t,g=.05):bell(t,93,g);tick(t,g,3000)
seq(0,At('c2'),jol,(72,None,76,None,79,None,76,None,81,None,79,None,76,None,74,None),.24,.10,.028,.038,.35);steps('c1',.1,1.9,.24,.05);[thud(At('c1',2.15+.13*j),.12,260) for j in range(3)]
seq(At('c2'),At('c3'),lo,(76,None,72,None,75,None,71,None),.24,.08,.022,.030,.4);[bubble(At('c2',.12+.40*j+d),g,700+90*(j%3)) for j in range(5) for d,g in((0,.13),(.05,.06))];[bubble(At('c3',.14+d),g,f) for d,g,f in((0,.24,620),(.08,.16,880),(.18,.14,1050),(.26,.10,760),(.34,.07,1200))];thud(At('c3',.14),.14,120);pop(At('c5',.45),.05,420)
seq(At('c6'),At('c10'),spy,(69,72,76,None,81,None,76,72,68,72,75,None,80,None,75,None),.165,.13,.032,.040,.22);[drum(q,.14) for q in np.arange(At('c6'),At('c10')-.1,.66)]
for n,d in(('c6',1.28),('c7',.76),('c8',.70)):slam(At(n,.03));slam(At(n,d));pop(At(n,d-.08),.05,500)
z=nz(.8,2500,8000);add(z*np.linspace(1,.2,len(z))*(.5+.5*np.sin(np.arange(len(z))/sr*2*np.pi*18)),At('c6',1.35),.03);growl(At('c7',.1),.5,.03);squeak=lambda t,g=.04:tone(t,600,900,.14,g);squeak(At('c8',.15));tick(At('c8',.80),.12,700);thud(At('c8',.80),.14,70);slam(At('c9',.31));[bell(At('c9',1.75),m,.03) for m in(76,80,83)]
bass(45,At('c10',.02),.12);[drum(At('c11',.05+.55*j),.13) for j in range(4)];tone(At('c11',1.05),180,150,1.2,.04)
seq(At('c12'),At('c14'),jol,(76,79,84,None,83,79,None,76,77,81,84,None,83,None,79,None),.20,.12,.030,.042,.3)
for j in range(11):x=B_(.11);f=420+50*(j%3);q=2*np.pi*np.cumsum(f*(1+.25*np.sin(np.pi*x/.11)))/sr;add((np.sin(q)+.5*np.sin(2*q)+.3*np.sin(3*q))*np.sin(np.pi*x/.11)**1.3,At('c12',.08+.21*j),.040)
[boing(At('c13',.15+.62*j),.09,170+40*j,.55) for j in range(4)];[thud(At('c13',.3+.5*j),.10,130) for j in range(4)];[tick(At('c13',.1+.17*j),.05,1200+200*(j%3)) for j in range(13)]
[drum(At('c14',.55),.2)];tone(At('c14',.55),220,214,1.3,.04);seq(At('c14',.55),At('c18'),lo,(69,None,None,None,68,None,None,None),.28,.09,.022,.030,.8);bass(33,At('c17',.95),.16)
[tick(At('c18',.10+.52*j),.055,1500-400*(j%2)) for j in range(6)];tone(At('c18',1.0),1600,500,.55,.02);[tick(At('c18',1.7+.03*j),.02,2600) for j in range(9)];tone(At('c18',.05),88,90,2.6,.05)
wh(At('c19',.45),.05,.7,200,1800);tone(At('c19',.50),200,420,.9,.03);[drum(At('c19',.1+.3*j),.10+.02*j) for j in range(6)];bell(At('c19',1.55),81,.05);bell(At('c19',1.57),84,.04)
bass(45,At('c21',.42),.18);[pluck(m,At('c21',1.12+.10*j),.05,.6) for j,m in enumerate((69,72,76))];wh(At('c22',.05),.07,.34,200,1600);thud(At('c22',.43),.34,62);[tick(At('c22',.46+.05*j),.06*math.exp(-j*.4),900+150*j) for j in range(6)]
say_all([('sat','c1',.05),('pop','c2',.05),('foro','c3',.14),('why','c4',.06,1.1),('socks','c6',.05,1.1),('dog','c7',.05,1.1),('gap','c8',.05,1.1),('hat','c9',.05,1.1),('justs','c10',.06,1.15),('ninja','c11',.05,1.1),('laugh','c12',.05),('deckc','c13',.05),('corner','c14',.05),('lamp','c15',.05,1.1),('always','c16',.10,1.2),('plug','c17',.06,1.15),('silent','c18',.08),('shade','c19',.05),('dadq','c20',.12,1.2),('areyou','c20',.95,1.15),('part','c21',.42,1.05)])
finish(sys.argv[1])
