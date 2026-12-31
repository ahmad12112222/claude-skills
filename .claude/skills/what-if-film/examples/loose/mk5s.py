t=open('part4sound.py').read()
i=t.index("def scr(t,g)");j=t.index("_C={}\ndef snug");k=t.index("DN=lambda t,m:");
head=t[:i].replace('part four: the desert of lost things, the giant and the old story','part five: the crossing and the sun').replace('part4.wav','part5.wav').replace("open('part4.py')","open('part5.py')")
tail=t[j:].replace('vo8/','vo9/').replace('part4.wav','part5.wav')
defs='\n'.join(l for l in t[i:j].split('\n') if l.startswith(('def scr(','def flute(','def quake(','WH=','PS=')))
body=defs+r'''
def horn_(t,m,d,g):add(sum(np.sin(2*np.pi*n(m)*k*B(d))/k**1.3 for k in range(1,8))*np.minimum(1,B(d)*3)*np.minimum(1,(d-B(d))*2),t,g,mu)
CH=lambda a,b,L,g,f=.6:pad(a,b,[n(x) for x in L],g,f)
bed(0,END,70,320,.045,.3,.4)
# ================= the crossing
crowd(A('i1'),A('i8'),.030);mob(A('i1'),A('i2'),.012,.05);siren(A('i1'),A('i4'),.010);CH(A('i1'),A('i4'),(33,40,45,48),.085,.8);[beat(A('i1',.5+.85*q),.38) for q in range(6)];[step(A('i1',.2+.47*q),.10) for q in range(6)]
[whoosh(A('i2',.12+.06*q),.18,.12,700,4000) for q in range(6)];hit(A('i2',.30),.6,48);[step(A('i3',.05+.42*q),.30) for q in range(5)];[step(A('i4',.1+.44*q),.22) for q in range(3)];beat(A('i4',1.2),.4)
drive(A('i4',1.2),A('i6'),IN_,150,.045);[boom(A('i5',.15+.36*q),.32,60,8) for q in range(6)];[(run_(A('i5',.2+.7*q),A('i5',.45+.7*q),.05,.10)) for q in range(3)];rise(A('i5'),A('i6'),.05,80,260)
CH(A('i6'),A('i8'),(33,40,41,47),.085,.4);[step(A('i6',.1+.37*q),.22) for q in range(6)];[mbox(A('i6',.2+.42*q),m,.045) for q,m in enumerate((76,79,81,84,_,81,79,76)) if m];stretch(A('i7',1.4),.06,.7,120,70);[knock(A('i7',x),.16) for x in(.50,.92,1.34)];[beat(A('i7',.4+.7*q),.34) for q in range(3)]
wind_(A('i8'),A('ic'),.05);bell(A('i8',.05),n(57),.07,1.2);[drip(A('i8',.4+.55*q),.07) for q in range(4)];[step(A('i9',.05+.52*q),.20) for q in range(4)];tear(A('i9',1.02),.10,.35);[tick(A('i9',1.02+.02*q),.20) for q in range(10)];snip(A('i9',2.15),.55);CH(A('i9'),A('ic'),(40,47,52),.06,.6)
fallw(A('ia'),A('ia',.34),.07);hit(A('ia',.34),.9,60);whoosh(A('ia',.46),.25,.7,200,4000);knock(A('ia',.52),.5);screech(A('ia',.58),.6,.20);boing(A('ia',1.02),.10,240)
rail(A('ib'),A('ic',.4),.09,.20) if 'rail' in globals() else 0;u=B(1.4);horn_(A('ib',.05),57,.5,.09);horn_(A('ib',.05),61,.5,.07);horn_(A('ib',.62),57,1.1,.10);horn_(A('ib',.62),61,1.1,.08);screech(A('ib',.35),.6,.16);hit(A('ib',.72),.9,50);[tick(A('ib',.1+.07*q),.25) for q in range(10)]
[(whoosh(A('ic',x),.25,.35),hit(A('ic',x+.2),.75,52+3*q),koto(A('ic',x+.2),n(57+[0,3,5,7,10,12][q]),.16),taiko(A('ic',x+.2),.5,50)) for q,x in enumerate((.10,.42,.74,1.10,1.38,1.72))];splash(A('ic',2.1),.5);boing(A('ic',2.4),.08,180);CH(A('ic'),A('ie'),(33,40,45,52,57),.10,.3)
quake(A('id',.2),2.2,.5);[boom(A('id',.4+.24*q),.6,38+q,5) for q in range(7)];horn_(A('id',.5),33,2.0,.10);horn_(A('id',.8),40,1.7,.08);horn_(A('id',1.1),45,1.4,.08);[taiko(A('id',.175*q),.25+.03*q,52) for q in range(14)]
drive(A('ie'),A('ig'),FL,190,.075);mob(A('ie'),A('ig'),.055,.20);run_(A('ie'),A('ig'),.05,.28);[yell(A('ie',.05+.13*q),.20,R.uniform(300,800),.5,.4) for q in range(12)]
hit(A('ig',.05),.8,44);wind_(A('ig'),A('ii'),.04);crowd(A('ig',.3),A('ii'),.012);whoosh(A('ig',1.72),.25,.55);hit(A('ig',1.95),.6,42);CH(A('ig',1.95),A('ih',.6),(33,45,52),.08,.1)
[mbox(A('ih',.05+.2*q),m,.075) for q,m in enumerate((69,72,76))];tick(A('ih',.55),.5);[(bell(A('ih',.62+.07*q),n(m),.05,2)) for q,m in enumerate((69,72,76,81,84,88,91,93,96))];rise(A('ih',.6),E_('ih'),.10,90,900);whoosh(A('ih',.7),1.6,.55,120,1800);[beat(A('ih',.9+.4*q),.4) for q in range(3)]
[(hit(A('ii',.12+.24*q),.75-.05*q,58-4*q),tick(A('ii',.12+.24*q),.5)) for q in range(7)];stretch(A('ii',.1),.08,1.6,300,35);CH(A('ii',1.4),A('ik'),(45,52,59),.06,.6)
drip(A('ij',.2),.12);splash(A('ij',.62),1.0);boom(A('ij',.62),1.0,38,3);[bell(A('ij',.62+.08*q),n(m),.05,1.6) for q,m in enumerate((69,76,81,88,93))];water(A('ij',.6),A('ik'),.07)
CH(A('ik'),A('im'),(33,40,46),.09,.5);whoosh(A('ik',.75),1.2,.45,90,1600);[flute(A('ik',.2)+x,m,d,.055) for x,m,d in((0,69,.7),(.7,70,.4),(1.15,64,1.4))];hit(A('ik',2.0),.9,40);stretch(A('ik',2.0),.05,.8,70,50)
[beat(A('il',.1+.42*q),.40) for q in range(5)];[yell(A('il',1.0+.08*q),.05,R.uniform(380,700),.3,.2) for q in range(5)]
wind_(A('im'),A('im',1.0),.03);stretch(A('im',.2),.04,.7,700,900);whoosh(A('im',.35),.3,.35,900,6000);snip(A('im',1.08),1.0);koto(A('im',1.12),n(81),.28);tear(A('im',1.16),.22,.4);hit(A('im',1.20),.9,38);screech(A('im',1.45),.7,.10)
splash(A('io',.36),.8);[bell(A('io',.36+.25*q),n(m),.07,1.2) for q,m in enumerate((69,76,72,64))];water(A('io',.3),A('ip'),.035);CH(A('io'),A('ir',.3),(33,40,45,47),.085,.4);wind_(A('ip'),A('it'),.05);crowd(A('ip',1.6),A('ir'),.016)
[whoosh(A('ip',x),.3,.25,300,2500) for x in(.55,1.05,1.55)];[beat(A('ip',.1+.45*q),.42) for q in range(5)];[tick(A('ip',.1+.09*q),.12) for q in range(20)]
[(hit(A('iq',x),1.35,40),taiko(A('iq',x),1.0,46),quake(A('iq',x),.4,.5),[step(A('iq',x+R.uniform(0,.05)),.3) for _ in range(5)]) for x in(.38,1.0)]
CH(A('ir'),A('it'),(28,35,40,43),.095,.4);stretch(A('ir',.4),.05,2.2,180,420);[beat(A('ir',.2+.42*q),.36) for q in range(6)];[mbox(A('ir',.1+.4*q),m,.05) for q,m in enumerate((81,79,76,72,71,69,64))]
bed(A('it'),A('it',.42),60,240,.06);hit(A('it',.42),1.2,42);[(knock(A('it',.44+.045*q),.35),tick(A('it',.45+.045*q),.3)) for q in range(24)];[whoosh(A('it',.5+.08*q),.3,.28,700,6500) for q in range(18)];CH(A('it',.42),A('iv'),(45,52,57,61,64),.115,.2)
[whoosh(A('iu',.05+.07*q),.28,.17,900,7500) for q in range(34)];[bell(A('iu',.1+.11*q),n(m),.055,2) for q,m in enumerate((69,73,76,81,85,88,93,88,85,88,93,97,100))];horn_(A('iu',.2),45,2.2,.07);horn_(A('iu',.2),52,2.2,.06);horn_(A('iu',.2),61,2.2,.05);crowd(A('iu'),A('iv'),.045);[tick(A('iu',1.15+.10*q),.25) for q in range(12)];taiko(A('iu',1.15),.7,50)
bed(A('iv'),A('iv',1.18),300,2400,.02,.05,.05);stretch(A('iv',.1),.05,1.0,900,300);u=B(.5);add(nm(flt(nz(.5)[:len(u)],1500,7000))*np.exp(-u*9),A('iv',1.18),.30);[drip(A('iv',1.5+.35*q),.07) for q in range(3)]
# ================= the sun
bed(A('j1'),A('jd'),900,5200,.018,.3,.4);wind_(A('j1'),A('jd'),.045);[[bell(A('j1',.4)+4.4*k+R.uniform(0,3.4),R.uniform(2600,4200),.022,18) for _ in range(5)] for k in range(8)]
CH(A('j1'),A('j5'),(45,52,57,61,64),.085,1.);BYE=((76,0),(73,.6),(69,1.2),(71,2.1),(73,2.7),(76,3.6),(81,4.4),(80,5.1),(76,5.8),(73,6.8),(71,7.5),(69,8.3));[mbox(A('j1',.2)+x,m,.075) for m,x in BYE]
[(whoosh(A('j1',x-.1),.6,.16,2200,8500),[bell(A('j1',x+.05*q),n(m),.035,2.4) for q,m in enumerate((81,85,88,93))]) for x in(1.35,1.5,1.65,1.8,1.95,2.45)];boing(A('j2',.05),.07,300);boing(A('j2',.40),.07,340);tick(A('j2',.56),.3);whoosh(A('j2',1.22),.6,.24,2200,8500);[bell(A('j2',1.32+.06*q),n(m),.05,2) for q,m in enumerate((81,85,88,93,97))]
tear(A('j4',3.05),.10,.35);whoosh(A('j4',3.5),.6,.26,2200,8500);[bell(A('j4',3.62+.06*q),n(m),.05,2) for q,m in enumerate((76,81,85,88,93))]
def squeak(t,g):bell(t,1850,g,16);bell(t+.07,2150,g*.8,18)
[squeak(A('j5',.35+.52*q),.07+.022*q) for q in range(5)];[squeak(A('j6',.05+.3*q),.16) for q in range(3)];knock(A('j6',.75),.4);PLK=lambda t,L,g=.10:[koto(t+x,n(m),g) for m,x in L]
PLK(A('j6',1.0),((45,0),(52,.3),(57,.6),(52,.9)));PLK(A('j7',.1),((45,0),(52,.4),(56,.8),(52,1.2),(45,1.6)));boing(A('j7',.86),.07,200);[mbox(A('j8',.1+.36*q),m,.075) for q,m in enumerate((69,73,76,_,81,80)) if m];CH(A('j8'),A('jc'),(45,52,57,61),.075,.8)
YES=((73,0),(76,.5),(81,1.),(80,1.6),(76,2.2),(78,2.9),(81,3.5));[(mbox(A('j9',.2)+x,m,.07),koto(A('j9',.2)+x,n(m),.04)) for m,x in YES];squeak(A('j9',3.4),.10);[squeak(A('ja',.2+.4*q),.10-.012*q) for q in range(6)];hit(A('ja',.36),.4,70);[(step(A('ja',1.25+.2*q),.28),splash(A('ja',1.28+.2*q),.16)) for q in range(8)]
[(bell(A('jb',.10+.13*q),n(m),.055,1.7)) for q,m in enumerate((69,73,76,81,85,88,93,97))];CH(A('jb'),A('jc',2.),(41,48,57,60,64),.09,.8);[flute(A('jb',.2)+x,m,d,.05) for x,m,d in((0,69,.8),(.8,73,.6),(1.4,76,1.6))]
[squeak(A('jc',.15+.32*q),.11) for q in range(6)];tear(A('jc',1.10),.12,.4);knock(A('jc',1.12),.45);bell(A('jc',2.0),n(57),.07,1.2)
wind_(A('jd'),END,.04);bed(A('jd'),END,60,240,.05,.2,.3);[tick(A('jd',.70+.028*q),.30) for q in range(20)];tear(A('jd',.70),.22,.55);snip(A('jd',2.95),1.0);bell(A('jd',2.96),n(46),.12,2.0)
N1=lambda s,o,a,b:(A(s,o),'nar11',a,b);N2=lambda s,o,a,b:(A(s,o),'nar12',a,b)
VO=[N1('i1',.30,0,2.62),N1('i3',.40,4.30,5.52),(A('i6',.35),'mayor5',.24,3.28),(A('i7',.22),'mayor5',4.52,5.82),(A('i9',1.15),'slit5',.22,.96),(A('ig',.18),'inky6',.14,1.12),(A('ig',1.80),'inky6',1.90,2.96),N1('ik',.30,6.70,8.62),N1('io',.45,10.05,11.96),N1('ip',.35,12.86,14.75),(A('ir',.20),'mayor5',7.38,8.18),(A('ir',1.40),'mayor5',8.42,9.90),
N2('j1',.30,0,1.84),N2('j1',2.20,2.54,3.40),(A('j3',.30),'inky6',4.60,5.50),(A('j4',.30),'slit5',2.38,5.44),(A('j6',.45),'gran5',.30,1.96),(A('j7',.18),'inky6',7.16,9.08),(A('j9',.50),'gran5',3.58,5.20),(A('j9',2.45),'gran5',6.06,7.12),(A('ja',.25),'gran5',8.36,9.22),N2('jb',.90,5.18,7.66),N2('jc',.70,9.10,10.60),(A('jd',1.45),'slit5',6.76,8.12)]
'''
open('part5sound.py','w').write(head+body+tail)
