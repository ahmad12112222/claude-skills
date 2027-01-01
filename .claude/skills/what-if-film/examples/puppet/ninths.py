"""Sound for clip nine: nothing, nothing, nothing, DONG."""
import sys;NAME='c9';exec(open('sndkit.py').read())
T_=c;warm=((48,55,60,64),(45,52,60,64),(41,48,57,60),(43,50,59,62));act=((45,57,60,64),(41,57,60,65),(43,59,62,67),(40,56,59,64));pz=((45,57,60,64),(41,57,60,65))
def pad(a,d,ms,g=.018,at_=1.2):
    x=B_(d);e_=np.minimum(1,x/at_)*np.minimum(1,(d-x)/.9).clip(0)
    for m in ms:f=440*2**((m-69)/12);add((np.sin(2*np.pi*f*x+.8*np.sin(2*np.pi*.23*x))+.4*np.sin(4.01*np.pi*f*x))*e_,a,g,mu)
def heart(t,g=.14):thud(t,g,58);thud(t+.19,g*.7,52)
def rumble(a,d,g0,g1,lo=35,hi=260):z=nz(d,lo,hi);add(z*np.linspace(g0,g1,len(z)),a,1.)
def crun(t,g=.05):z=nz(.16,900,5200);add(z*np.exp(-np.arange(len(z))/sr*16)*(.6+.4*np.sin(np.arange(len(z))/sr*520)),t,g)
def dong(t,g=.34,d=3.4):
    x=B_(d)
    for k,a,q in((1,.9,.9),(2,.8,1.2),(2.42,.6,1.5),(3.01,.45,2.),(4.1,.35,2.8),(5.4,.22,4.)):add(np.sin(2*np.pi*110*k*x)*np.exp(-x*q)*np.minimum(1,x*900),t,g*a*.5)
    thud(t,.34,60);tick(t,.22,1500)
def clapn(t,g=.05):z=nz(.05,700,4200);add(z*np.exp(-np.arange(len(z))/sr*80),t,g)
z=nz(At('r21'),160,700);add(z*(.55+.45*np.sin(np.arange(len(z))/sr*.9)),0,.014)
t=0.
while t<At('r6',.55):tick(t,.06,1700);t+=.5
[heart(q,.13) for q in np.arange(.2,At('r6'),.72)];pad(0,At('r6')+.4,(45,52,56,64),.016)
[pop(At('r3',d),.07,420+80*j) for j,d in enumerate((.30,.58,.86))];[wh(At('r5',d),.08,.36,400,3600) for d in(.12,.32,.52)];[(pop(At('r5',d+.42),.07,300+60*j),bell(At('r5',d+.43),81+2*j,.018)) for j,d in enumerate((.12,.32,.52))]
tone(At('r6',.05),190,260,.45,.03);wh(At('r6',.54),.08,.12);thud(At('r6',.62),.20,120);z=nz(.14,120,700);add(z*np.exp(-np.arange(len(z))/sr*26),At('r6',.62),.10);[(thud(At('r7',q),.09,120)) for q in(.30,1.05)]
breath(At('r7',.95),.5,.06,0)
seq(At('r8'),At('r9',.5),((48,60,64,67),(43,59,62,67)),(76,79,84,None,83,79,None,76),.20,.10,.026,.034,.28);[crun(At('r8',.05+.27*j),.03) for j in range(8)];[tick(At('r8',.2+.22*j),.012,900) for j in range(8)]
pluck(57,At('r9',.55),.05,1.);pluck(56,At('r9',.85),.05,1.2);[(breath(At('r10',.72*2*j),.7,.07,1),breath(At('r10',.72*(2*j+1)),.6,.06,0)) for j in range(2)];[pluck(m,At('r10',.1+.36*j),.032,.6) for j,m in enumerate((57,60,63,62,60))]
F=q_=None
pop(At('r11',1.14),.09,520);bell(At('r11',1.14),88,.02);seq(At('r11',1.3),At('r14'),pz,(69,None,72,None,71,None,68,None),.26,.08,.022,.028,.4)
K_=CUE['knee'][2]-CUE['knee'][1]-.34;[tick(At('r14',K_),.26,1500),tick(At('r14',K_+.02),.16,2400)];[tick(At('r15',d),.20,1400+160*j) for j,d in enumerate((.10,.44,.78,1.12))]
seq(At('r16'),At('r20'),warm,(76,None,79,None,84,None,83,79,77,None,76,None,74,None,None,None),.30,.08,.024,.034,1.1);z=nz(L_['r17']+L_['r18'],300,1400);n=np.linspace(0,1,len(z));add(z*(.6+.4*np.sin(n*26))*np.minimum(1,(1-n)*3),At('r17'),.06);snr(At('r18',.3),.03)
tone(At('r20',.45),900,300,1.3,.045);wh(At('r20',1.25),.05,.6,200,1400);tick(At('r20',.30),.03,900)
dong(At('r21',.10));dong(At('r21',.10)+.02,.16);rumble(At('r21',.5),L_['r21']-.5+L_['r22'],.02,.10)
d=At('r26')-At('r23');rumble(At('r23'),d,.14,.24);z=nz(.5,60,900);add(z*np.exp(-np.arange(len(z))/sr*6),At('r23',.20),.22);seq(At('r23'),At('r26'),act[:1],(57,None,57,60,None,57,None,56),.15,.16,.030,.030,.3)
[drum(q,.24) for q in np.arange(At('r23'),At('r25'),.30)];[voice_ for voice_ in()]
rumble(At('r26'),At('r32')-At('r26'),.16,.26);wh(At('r26',.62),.16,.3,300,3000);thud(At('r26',.62),.30,80);z=nz(.35,300,4000);add(z*np.exp(-np.arange(len(z))/sr*12),At('r26',.62),.20)
seq(At('r26',.62),At('r32'),act,(69,72,76,None,81,None,79,76,77,76,72,None,76,None,74,None),.15,.20,.040,.050,.30);[drum(q,.34) for q in np.arange(At('r26',.62),At('r32'),.30)]
[crun(At('r27',.05+.11*j),.07) for j in range(8)];wh(At('r27',.95),.12,.4,300,3600);thud(At('r27',1.38),.34,70);tone(At('r27',1.38),420,300,.25,.06);[crun(At('r31',.04+.06*j),.05) for j in range(int(L_['r31']/.06))];bark(At('r31',.5),.14);bark(At('r31',1.1),.14)
[crun(At('r31b',.03+.06*j),.06) for j in range(9)];[thud(At('r31b',.60+.05*j),.08,110) for j in range(4)];rumble(At('r31b',.70),L_['r31b']-.70,.30,.60);wh(At('r31b',.70),.22,.55,300,4200);rumble(At('r32'),L_['r32'],.30,.62);rumble(At('r32'),L_['r32'],.02,.20,200,2600);z=nz(1.6,30,400);add(z*np.exp(-np.arange(len(z))/sr*2.6),At('r33'),.50);z=nz(1.8,800,5000);add(z*np.exp(-np.arange(len(z))/sr*2.),At('r33'),.05)
for d in(.62,.98):[tone(At('r33',d),f,f,.24,.05) for f in(440,554)]
[(pop(At('r34',d+.02),.09,380+50*j),crun(At('r34',d),.07)) for j,d in enumerate((.06,.20,.30,.42,.50,.58,.66,.72,.84))];snr(At('r34',1.05),.045)
rr_=np.random.default_rng(5);a=At('r35');e=At('r36')+L_['r36'];clapn(a+.02,.14);clapn(a+.26,.14);clapn(a+.50,.14)
for i in range(620):
    t=a+.35+rr_.random()*(e-a-.35);u=min(1,(t-a-.35)/1.1)*(1 if t<At('r36') else .45);clapn(t,.050*u) if rr_.random()<u else 0
z=nz(e-a-.6,500,1800);n=np.linspace(0,1,len(z));add(z*np.minimum(1,n*3)*np.minimum(1,(1-n)*5)*(.6+.4*np.sin(n*50)),a+.6,.020)
seq(a+.3,e,((48,55,60,64),(53,57,60,65),(45,52,60,64),(43,50,59,62)),(76,None,79,None,84,None,88,None,86,84,83,None,84,None,None,None),.26,.14,.030,.046,.9)
say_all([('ladder','r1',.06),('notime','r2',.05),('pairs','r3',.06),('drawer','r4',.06),('higher','r5',.10),('hammer','r6',.06),('breathes','r7',.06),('pull','r8',.05),('tie','r9',.06),('breathing','r10',.12),('found','r11',.08,1.2),('six','r11',.90+.34,1.15),('why','r12',.06,1.15),('down','r13',.06),('knee','r14',.05),('eleven','r15',.08),('instead','r16',.06),('allaft','r17',.06),('wind','r18',.06),('sock','r20',.06),('moves','r23',.10),('outrun','r24',.06),('half','r25',.06),('soyour','r26',.10),('stands','r27b',.05),('oi','r28',.06,1.5),('run','r29',.06,1.5),('looksup','r30',.05),('right','r31',.06),('carpark','r33',.30),('clap','r35',.20),('behind','r36',.10),('who','r36',.10+1.07+.22)])
finish(sys.argv[1])
