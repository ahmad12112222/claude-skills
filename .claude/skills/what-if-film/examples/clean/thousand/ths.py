import json,ast,re
g=lambda f,n:ast.literal_eval(re.search(rf'^{n}=(\[.*\])$',open(f).read(),re.M)[1])
L=g('thA.py','ORDER')+g('thB.py','ORDER');VO=g('thA.py','VO')+g('thB.py','VO');D=json.load(open('../nv/th.json'))
json.dump(dict(L=L,VO=VO,CUE={k:(f'th_{k}',0,v) for k,v in D.items()}),open('tl_th.json','w'))
NAME='th'
exec(open('sndkit.py').read())
m=open('mumtests.py').read();exec(m[m.index('def creak('):m.index('room(0,c,.012)')]);m=open('m1snd.py').read();exec(m[m.index('def crowd('):m.index('def squelch(')]);m=open('sfx9.py').read();exec('\n'.join(b for b in re.split(r'\n(?=\S)',m) if re.match(r'def (rumble|boom|snap|hat|still|hum|chord|horn)\(',b)))
say_all([(a,b,c_,1.05 if a[0] in 'np' else 1.0) for a,b,c_ in VO]);G=.42
def gasp_(t,g=.05):breath(t,.30,g,1);breath(t+.03,.26,g*.7,1)
def step2(n,t0,d,dt,g=.05):[(thud(At(n,t0+q),g,150),tick(At(n,t0+q),g*.5,900)) for q in np.arange(0,d,dt)]
# the gallery: a big quiet room, a tiptoe tune a long way down
room(0,At('B1'),.006);tipm=(76,None,79,None,76,None,72,None,74,None,77,None,74,None,71,None);CHm=((48,60,64,67),(48,60,64,67),(50,57,62,65),(43,59,62,67))
seq(0,At('A2',.38),CHm,tipm,.26,.13*G,.030*G,.040*G,.4);step2('A1',.05,1.4,.27,.045);crowd(0,2.2,.010)
wh(At('A2',.28),.07,.16);thud(At('A2',.40),.30,92);tick(At('A2',.41),.08,1100);gasp_(At('A2',.50));
for q in(0,.19,.36,.55,.70):thud(At('A3',q),.10,210);tone(At('A3',q),820,760,.10,.020)
creak(At('A3',.55),.45,.018,240);wh(At('A3',.78),.06,.30)
pop(At('A4',.02),.05,520);tone(At('A5',0),1180,1400,.10,.014);[pluck(q,At('A5',.02)+.09*i,.030,.7) for i,q in enumerate((67,71,74,79))];hum(At('A5',0),1.0,.010)
wh(At('A6',0),.07,.40,400,3000);tone(At('A6',0),900,260,.42,.026);snap(At('A6',.44),.16);thud(At('A6',.44),.14,160);still(At('A6',.58),.030)
thud(At('A7',.34),.13,190);tone(At('A7',.35),880,860,.5,.016);tick(At('A7',.36),.05,1900)
seq(At('A9',0),At('A10',0),CHm,tipm,.24,.13*G,.030*G,.042*G,.4);step2('A9',.1,1.3,.30,.04)
hum(At('A10',0),1.5,.014);gasp_(At('A10',.05),.04);tone(At('A10',0),98,92,1.5,.05);wh(At('A11',0),.04,.2);tone(At('A11',.95),300,420,.35,.018)
chord(At('A12',0),(48,55,60,64,67),.030,2.6);wh(At('A12',.1),.025,1.4,300,1800)
for k,q in enumerate((76,79,84)):snap(At('A13',.83*k),.07);pluck(q,At('A13',.83*k),.040,1.);pluck(q-12,At('A13',.83*k),.030,1.)
hum(At('A14',0),1.28,.012);wh(At('A14',1.20),.09,.18);thud(At('A14',1.30),.20,70);[tick(At('A15',q),.04,2200) for q in(0,.26,.52)];tone(At('A15',.76),240,520,.22,.030);pop(At('A15',.78),.05,300)
heart(At('A16',.05),.12)
snap(At('A17',.30),.20);z_=[add(nz(.05,1500,7000)*np.exp(-np.arange(int(.05*sr))/sr*60),At('A17',.30+q),.09) for q in(0,.03,.07)];[add(nz(.06,300,1800)*np.exp(-np.arange(int(.06*sr))/sr*40),At('A17',.62+.33*j),.035) for j in range(5)];[tick(At('A17',1.25+.5*j),.028,1500) for j in range(3)]
pluck(72,At('A18',1.02),.05,.5);pluck(65,At('A18',1.16),.05,.9)
crowd(At('A19'),1.5,.030);step2('A19',.1,1.4,.28,.05);seq(At('A19'),At('A20',0),CHm,tipm,.24,.13*G,.030*G,.042*G,.4)
tone(At('A20',.28),420,520,.16,.016);tone(At('A20',.66),520,390,.16,.016);bell(At('A20',.80),96,.026);[add(nz(.07,2500,8000)*np.sin(np.linspace(0,np.pi,int(.07*sr))),At('A20',1.26+.10*j),.022) for j in range(6)]
hum(At('A21',0),2.7,.014);chord(At('A21',1.25),(45,52,57,60,64),.034,2.2);thud(At('A21',1.25),.16,58)
# home: a clock, a warm room, a slower tune
room(At('B1'),c,.005);wh(At('B1',-.06),.06,.26);[tick(At('B1')+q,.016,1700 if int(q/.5)%2 else 1400) for q in np.arange(0,At('B8')-At('B1'),.5)];[tick(At('B16')+q,.016,1700 if int(q/.5)%2 else 1400) for q in np.arange(0,At('B19')-At('B16'),.5)]
W1=((45,57,60,64),(41,57,60,65),(48,60,64,67),(43,59,62,67));m1=(69,None,72,None,76,None,74,None,72,None,69,None,67,None,None,None);seq(At('B1'),At('B8'),W1,m1,.27,.11*G,.030*G,.040*G,.7)
[thud(At('B1',.30+1.208*j),.08,200) for j in(0,1)];wh(At('B2',.16),.06,.2);creak(At('B2',.28),.40,.022,190);boing(At('B2',.74),.10,200,.5);tone(At('B2',.74),700,1500,.25,.022)
[add(nz(.10,1500,8000)*np.sin(np.linspace(0,np.pi,int(.10*sr))),q,.05) for q in(At('B3',.12),At('B4',.86))];thud(At('B3',.26),.06,230)
wh(At('B5',.55),.05,.18);pop(At('B5',.72),.07,560);jing(At('B5',.74),.014,4);[thud(At('B5',q),.05,260) for q in(1.05,1.33,1.62)]
seq(At('B8'),At('B8',1.28),((48,60,64,67),),(72,76,79,76,84,79,76,79),.16,.11*G,.03*G,.045*G,.3);[chirp(At('B8',q),.010) for q in(.2,.8)];thud(At('B8',1.28),.34,62);boom(At('B8',1.28),.16);horn(At('B8',1.34),.8,.040);tick(At('B8',1.3),.08,900)
bell(At('B9',.05),48,.06);bell(At('B9',.85),48,.05);hum(At('B9'),1.6,.016);creak(At('B9',.34),.35,.014,420);tone(At('B9',.7),130,122,.7,.04)
seq(At('B10'),At('B10',1.60),((48,60,64,67),(53,60,65,69)),(79,None,81,79,77,76,77,None),.17,.11*G,.03*G,.045*G,.4);pop(At('B10',.52),.06,620);bell(At('B10',.56),91,.022);boom(At('B10',1.62),.20);snap(At('B10',1.62),.12);crowd(At('B10',1.62),1.66,.075)
for j,(q,d_) in enumerate(((62,.14),(62,.10),(67,.22),(67,.22),(69,.22),(69,.22),(74,.40))):t=At('B10',1.66)+sum(x for _,x in ((62,.14),(62,.10),(67,.22),(67,.22),(69,.22),(69,.22),(74,.40))[:j]);f=440*2**((q-69)/12);x=B_(d_*.95);add(np.tanh(1.4*sum(np.sin(2*np.pi*f*k*x)/k for k in(1,2,3,4,5)))*np.minimum(1,x*70)*np.minimum(1,(d_*.95-x)*40).clip(0),t,.030,mu);hat(t,.02)
pop(At('B10',2.36),.08,420)
soft=(72,None,None,76,None,None,79,None,None,77,None,None,74,None,None,None);seq(At('B11'),At('B14'),((48,60,64,67),(41,57,60,65),(45,57,60,64),(43,59,62,67)),soft,.24,.09*G,.022*G,.050*G,1.3);add(nz(.12,1200,6000)*np.sin(np.linspace(0,np.pi,int(.12*sr))),At('B11',.02),.05)
add(nz(.7,1800,6500)*(.6+.4*np.sin(np.arange(int(.7*sr))/sr*190)),At('B14',.25),.030)
for k in range(4):snap(At('B15',.5*k),.05);pluck((72,71,69,64)[k],At('B15',.5*k),.045,.8);pluck((60,59,57,52)[k],At('B15',.5*k),.035,.8)
tone(At('B15',1.97),340,620,.18,.022);tone(At('B15',2.32),500,380,.2,.018)
tone(At('B16'),110,106,2.5,.030);hum(At('B16'),4.5,.010)
[tick(At('B19')+q,.045,1700 if int(q/.5)%2 else 1400) for q in np.arange(0,2.5,.5)];creak(At('B19',.1),2.3,.007,160);breath(At('B19',1.35),.55,.030,1);snap(At('B19',2.52),.07);thud(At('B19',2.52),.12,180);[pluck(q,At('B19',2.54)+.07*i,.045,1.2) for i,q in enumerate((60,64,67,72))]
seq(At('B20'),c,CHm,tipm,.20,.13*G,.030*G,.045*G,.4);step2('B20',.05,1.2,.28,.05);wh(At('B20',.30),.05,.5,300,2500)
finish(sys.argv[1])
