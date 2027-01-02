import json,ast,re,sys
g=lambda f,n:ast.literal_eval(re.search(rf'^{n}=(\[.*\])$',open(f).read(),re.M)[1])
L=g('thC.py','ORDER');VO=g('thC.py','VO');D=json.load(open('../nv/th.json'));json.dump(dict(L=L,VO=VO,CUE={k:(f'th_{k}',0,v) for k,v in D.items()}),open('tl_c3.json','w'))
NAME='c3'
SRC=open('ths.py').read();exec(SRC[SRC.index("exec(open('sndkit.py')"):SRC.index("say_all(")]);NAR=set('q1 q2 q3 q4 q7 q8 q9 q10 q12 q14 q15 q22 q23 q26 q27 q28 q30 q32 q34 q35 q36 q37 q38 q39'.split())
say_all([(a,x,y,1.05 if a in NAR else 1.0) for a,x,y in VO]);G=.42
exec(SRC[SRC.index("def gasp_("):SRC.index("# the gallery")]);A0=lambda n,q=0:At(n,q)
def riff(a,z,ch,m,st,g=1.,br=.045):seq(a,z,ch,m,st,.13*G*g,.030*G*g,br*G*g,.4)
CH1=((48,60,64,67),(45,57,60,64),(41,57,60,65),(43,59,62,67));M1=(76,None,79,81,None,79,None,76,77,None,74,None,71,None,74,None);M2=(72,None,76,None,79,None,76,None,77,76,74,None,71,None,72,None)
CHm=((48,60,64,67),(48,60,64,67),(50,57,62,65),(43,59,62,67));tipm=(76,None,79,None,76,None,72,None,74,None,77,None,74,None,71,None)
# the front of the school: a bell, birds, feet
riff(0,At('C4'),CH1,M1,.22,1.05);[bell(.02+.42*j,84,.030) for j in range(3)];[chirp(q,.010) for q in(.3,.9,1.8,2.3)];step2('C1',.05,1.4,.24,.040);crowd(0,1.5,.022);wh(At('C2',-.05),.05,.18);tone(At('C2',.72),420,520,.14,.016)
crowd(At('C3'),2.4,.034);step2('C3',.05,2.4,.25,.040);wh(At('C3',-.04),.06,.2)
chord(At('C4'),(45,52,57,60,64),.030,1.5);thud(At('C4',.02),.16,62);hum(At('C4'),1.4,.012)
riff(At('C5'),At('C7',.35),CHm,tipm,.24,.9);crowd(At('C5'),3.9,.016);pop(At('C5',1.38),.05,520);tick(At('C7',.42),.05,900);tone(At('C7',.45),300,240,.5,.020);heart(At('C7',.62),.10)
# the queue
riff(At('C8'),At('C12',-.1),CH1,M2,.155,1.05)
for j in range(4):thud(At('C8',.20+.46*j),.14,190);wh(At('C8',.46*j),.045,.13);tone(At('C8',.24+.46*j),(620,420,700,380)[j],(480,300,540,260)[j],.10,.014)
for n,f in(('C9',95),('C10',330),('C11',190)):wh(At(n,-.02),.06,.12);thud(At(n,.14),.26,f)
tone(At('C10',.16),900,1300,.14,.020);[add(nz(.10,300,2200)*np.exp(-np.arange(int(.10*sr))/sr*22)*(1+np.sin(np.arange(int(.10*sr))/sr*260)),At('C11',.26+.07*j),.060) for j in range(8)];tone(At('C11',.30),180,520,.50,.030)
wh(At('C12',.16),.05,.24);thud(At('C12',.45),.10,260);hum(At('C12'),2.,.012);chord(At('C12',.5),(50,57,62,65),.020,1.5)
tone(At('C13',.30),880,1180,.18,.018);tone(At('C13',.5),1180,880,.18,.016);wh(At('C13',.84),.10,.16,500,4200);thud(At('C13',1.0),.16,150);snap(At('C13',1.0),.06)
riff(At('C14'),At('C15'),CHm,tipm,.24,.9);crowd(At('C14'),1.9,.018);tone(At('C14',1.62),360,300,.2,.014)
# the office: a clock, a typewriter tune
[tick(At('C15')+q,.018,1700 if int(q/.5)%2 else 1400) for q in np.arange(0,At('C22')-At('C15'),.5)];riff(At('C15',.05),At('C21',-.02),((45,57,60,64),(43,59,62,67),(41,57,60,65),(40,56,59,64)),(69,None,72,None,76,None,72,None,71,None,67,None,69,None,None,None),.21,.9);jing(At('C15',.02),.020,3);tone(At('C15',.1),1400,1400,.3,.012)
[wh(At('C16',.73*j-.03),.05,.12) for j in(0,1,2)];pop(At('C16',1.48),.05,600)
pop(At('C18',.10),.05,480);tone(At('C19',.28),520,420,.14,.016);[add(nz(.05,1800,6500),At('C20',q),.030) for q in np.arange(.02,.5,.085)]
wh(At('C22',0),.16,.20,900,7000);thud(At('C22',.20),.42,160);snap(At('C22',.20),.22);z_=np.arange(int(.38*sr))/sr;add(np.sin(2*np.pi*(150+60*np.sin(z_*190))*z_)*np.exp(-z_*9),At('C22',.20),.12)
tick(At('C23',.20),.05,1200);tick(At('C23',.27),.05,1000);[add(nz(.05,1800,6500),At('C23',q),.032) for q in np.arange(1.08,1.75,.085)]
riff(At('C24'),At('C27',.2),((45,57,60,64),(43,59,62,67),(41,57,60,65),(40,56,59,64)),(69,None,72,None,76,None,72,None,71,None,67,None,69,None,None,None),.21,.9);add(nz(.12,1200,6000)*np.sin(np.linspace(0,np.pi,int(.12*sr))),At('C24',.0),.05)
[add(nz(.06,1600,6000),At('C25',q),.040) for q in np.arange(.08,1.06,.075)];gasp_(At('C26',.02),.05);tone(At('C26',.1),420,620,.3,.016);pluck(64,At('C27',.95),.05,.6);pluck(57,At('C27',1.08),.05,.9)
# lunch
riff(At('C28'),At('C36'),CH1,M1,.19,1.0);crowd(At('C28'),At('C36')-At('C28'),.040);[tone(At('C28',q),f,f*.98,.16,.010) for q,f in((.2,2100),(.55,2600),(.9,1900))];wh(At('C28',-.04),.07,.2);step2('C28',.05,1.1,.24,.035)
jing(At('C29',.15),.030,7);pop(At('C29',.88),.05,520);[(tone(At('C30',.05*j+.02),f,f*.995,.35,.016),tick(At('C30',.05*j+.02),.05,2600)) for j,f in enumerate((2300,2750,2050,3100,2480))];tone(At('C31',.28),500,640,.22,.014)
wh(At('C32',0),.12,.16,500,4500);thud(At('C32',.20),.16,210);pop(At('C32',.22),.07,420);[pluck(q,At('C32',1.34)+.06*j,.045,.8) for j,q in enumerate((72,76,79,84))]
[tone(At('C33',.42+.07*j),f,f*.99,.25,.020) for j,f in enumerate((1800,2400))];bell(At('C33',.55),96,.030);pop(At('C33',1.05),.05,520);step2('C34',.05,1.5,.26,.045);tick(At('C35',.0),.05,900);thud(At('C35',.02),.10,180)
wh(At('C36',-.05),.06,.3,300,2500);chord(At('C36'),(48,55,60,64,67),.045,2.3);chord(At('C36',1.15),(53,60,65,69,72),.045,1.2);[pluck(q,At('C36',.1)+.16*j,.040,1.4) for j,q in enumerate((72,76,79,84,88,91))]
thud(At('C37',0),.10,150);[add(nz(.06,300,1800)*np.exp(-np.arange(int(.06*sr))/sr*40),At('C37',.02+.2*j),.03) for j in range(2)]
riff(At('C38'),At('C40',.05),CH1,M2,.20,1.1);crowd(At('C37'),At('C40')-At('C37')+.5,.034);[breath(At('C38',.95+.16*j),.10,.030,1) for j in range(5)];[chirp(At('C39',q),.006) for q in(.3,1.)]
# and then the room stops
add(nz(.5,300,5000)[::-1]*np.linspace(0,1,int(.5*sr))**2,At('C40',.12),.05);tone(At('C40',.60),98,90,1.6,.05);hum(At('C40',.6),5.4,.016)
still(At('C41'),.030);[thud(At('C41',.25+.52*j),.045,320) for j in range(4)];tone(At('C41'),1480,1470,2.1,.006);heart(At('C41',.9),.12);heart(At('C42',.1),.16);heart(At('C42',.95),.20);tone(At('C42'),70,140,1.75,.050);wh(At('C42',.9),.06,.8,200,1800)
boom(At('C43',0),.26);thud(At('C43',0),.30,70);chord(At('C43',0),(40,47,52,55),.040,1.3)
tone(At('C44',0),300,80,1.4,.050);heart(At('C44',.15),.20);heart(At('C44',.85),.18);wh(At('C44',1.30),.10,.25,400,5000)
still(At('C45',0),.05);x=B_(2.6);add(nz(2.6,800,6000)*(.5+.5*np.sin(x*23)),At('C45',0),.008)
for j,(q,d_) in enumerate(((67,.30),(72,.30),(76,.30),(79,.60),(76,.30),(77,.70))):t=At('C45',.10)+.31*j+(.3 if j>3 else 0);pluck(q,t,.050,1.3);pluck(q-12,t,.025,1.3)
finish(sys.argv[1])
