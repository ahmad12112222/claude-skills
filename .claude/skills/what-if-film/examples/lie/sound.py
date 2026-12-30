"""Voice, sound effects and music for the whole film."""
import os,sys,math,wave,numpy as np
D0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D0)
import timeline as TL,shotinfo as SI,phr
src=open(D0+'/../jump/sound.py').read();sr=44100;END=TL.TOTAL;N=int(sr*END);r=np.random.default_rng(3);fx=np.zeros(N);mu=np.zeros(N)
exec(src[src.index('def flt'):src.index('# A up through')])
A=lambda k,d=0.:TL.START[k]+d;Z=lambda k:TL.START[k]+TL.DUR[k]
def clap(at,g):b=B(.05);add(flt(nz(.05),900,5000)*np.exp(-b*70),at,g*.25)
def applause(a,b,g):
    for i in range(int((b-a)*110)):x=r.uniform(a,b);e=min(1,(x-a)/.4,(b-x)/.6);clap(x,g*max(0,e)*r.uniform(.3,1))
    crowd(a,b,g*.5)
def crowd(a,b,g,hi=0):   # far voices: many wandering vowels
    s=b-a;q=B(s);o=np.zeros(len(q))
    for i in range(26):
        f0=r.uniform(120,300)*(1.5 if hi else 1);f=f0*(1+.05*np.sin(2*np.pi*r.uniform(.3,1.3)*q+i)+(.25*np.sin(np.pi*q/s) if hi else 0));p=2*np.pi*np.cumsum(f)/sr;v=sum(np.sin(p*k)*w for k,w in((1,.5),(2,.8),(3,.7),(4,.5),(5,.25)));o+=v*(.5+.5*np.sin(2*np.pi*r.uniform(.4,2.2)*q+r.uniform(0,6)))**2
    o=flt(o+nz(s)[:len(o)]*2.,300,2600);add(nm(o)*np.minimum(1,np.minimum(q/.3,(s-q)/.4)).clip(0),a,g)
def pop(at,g=.16):b=B(.16);add(np.sin(2*np.pi*np.cumsum(520+1500*b*6)/sr)*np.exp(-b*26)*np.minimum(1,b*900),at,g);key(at+.01,1318,g*.22,9)
def stretch(at,g,s=.45,f0=140,f1=520):b=B(s);f=f0*(f1/f0)**((b/s)**.7);add((np.sin(2*np.pi*np.cumsum(f)/sr)+.35*np.sin(4*np.pi*np.cumsum(f)/sr))*np.sin(np.pi*np.minimum(1,b/s))**.6*(.8+.2*np.sin(2*np.pi*31*b)),at,g)
def scribble(a,b,g=.05):   # chalk or pencil
    x=a
    while x<b:l=r.uniform(.06,.16);q=B(l);add(flt(nz(l),1800,7000)*np.sin(np.pi*q/l)*.25,x,g*r.uniform(.6,1.2));x+=l+r.uniform(.0,.06)
def glass(at,g):
    crack(at,g*.4,20,.05,(2500,7000))
    for i in range(26):f=r.uniform(1800,6500);b=B(.35);add(np.sin(2*np.pi*f*b)*np.exp(-b*r.uniform(12,30)),at+abs(r.normal(0,.28)),g*.13*r.uniform(.3,1))
def tick(at,g=.1):b=B(.03);add(np.sin(2*np.pi*2100*b)*np.exp(-b*160),at,g)
def heli_(a,b,g):s=b-a;q=B(s);add(nm(flt(nz(s),60,900)*(.5+.5*np.sign(np.sin(2*np.pi*13*q)))**1)*np.minimum(1,np.minimum(q/.3,(s-q)/.2)).clip(0),a,g)
def giantstep(at,g):boom(at,g,32,3);crack(at,g*.10,26,.2,(300,2400));add(nm(flt(nz(1.2),40,500)*np.exp(-B(1.2)*3)),at,g*.4)
def drip(at,g=.06):b=B(.10);add(np.sin(2*np.pi*np.cumsum(900+2600*b*4)/sr)*np.exp(-b*32),at,g)
def groan(at,g,s=.9):b=B(s);f=64+18*np.sin(b*9)+22*b/s;add((np.sin(2*np.pi*np.cumsum(f)/sr)+.6*np.sin(2*np.pi*np.cumsum(f*1.5)/sr)+.3*r.normal(size=len(b))*.3)*np.sin(np.pi*b/s),at,g)
# ------------------------------------------------ what happens in every shot
for sn in TL.DUR:   # the general rules
    q=SI.SHOTS[sn];s0=A(sn)
    for t0,g in q.get('shake',()):
        if g>=18:boom(s0+t0,.62,38,3);crack(s0+t0,.09,22,.1,(300,2600))
        else:boom(s0+t0,.26,52,6)
    for p in list(q.get('plus',()))+list(q.get('plusq',())):pop(s0+p[0],.15);stretch(s0+p[0]-.05,.05,.22,300,700)
    zs=q.get('zoom',[])
    for (a,x),(b,y) in zip(zs,zs[1:]):
        if b-a<.2 and y/x>1.04:whoosh(s0+a-.03,.26,.10,400,4200)
bed(A('a01'),Z('a04'),60,500,.07);crowd(A('a01'),Z('a02'),.10);whoosh(A('a01',.5),2.4,.22,100,900);air(A('a03'),Z('a03'),.10);heli_(A('a04'),Z('a05'),.05);heli_(A('a06'),A('a06',1.9),.06);heli_(A('a06',1.9),Z('a06'),.17);whoosh(A('a05',.05),.7,.2,80,700);boom(A('a05',.75),.35,50,5);scribble(A('a05',1.25),A('a05',1.6))
[beat(A('a07',x),.55) for x in(.25,1.75,3.55)];bell(A('a07',3.55),330,.08,3);crowd(A('a08'),Z('a08'),.12);bed(A('a09'),Z('a09'),200,3000,.03);[tick(A('a09',.1+i*.07),.05) for i in range(18)];bed(A('a10'),Z('a10'),120,900,.03);air(A('a11'),Z('a11'),.10);whoosh(A('a11',.45),.8,.16,120,900)
def school(a,b,g=.05):crowd(a,b,g,1)
def bellring(at,g=.05,s=.8):[bell(at+i*.055,1480,g,16) for i in range(int(s/.055))]
bellring(A('b01'),.035,.8);school(A('b01'),Z('b01'),.045);bed(A('b02'),Z('b03'),150,900,.012);scribble(A('b02',.6),A('b02',1.2),.06);whoosh(A('b04',1.05),.35,.3,300,3000);glass(A('b04',1.38),.55);boom(A('b04',1.38),.3,80,8);[clap(A('b04',2.0+i*.21),.10*.8**i) for i in range(4)]
step(A('b05',.1),.22);step(A('b05',.5),.2);bed(A('b05'),Z('b07'),150,900,.015);[tick(A('b06',.2+i*.6),.03) for i in range(4)];stretch(A('b07',3.0),.12);bed(A('b08'),Z('b10'),150,900,.012);stretch(A('b09',2.72),.10);whoosh(A('b10',.3),.25,.07,600,3000)
bed(A('b11'),Z('b11'),300,2500,.01);whoosh(A('b11',1.0),.4,.12,500,4000);scribble(A('b11',1.35),A('b11',1.8),.03);clap(A('b11',1.98),.3);bounce(A('b11',2.45),.22);bed(A('b12'),Z('b12'),90,400,.03);[bell(A('b12',x),988,.018,14) for x in(.6,2.2)];bed(A('b13'),Z('b15'),150,900,.012)
scribble(A('c01',.1),A('c01',1.6));scribble(A('c01',2.2),A('c01',3.9));scribble(A('c01',5.0),A('c01',5.8));scribble(A('c01',7.0),A('c01',7.5));scribble(A('c02',.0),A('c02',1.8),.06);[tick(A('c02',.03+i*.036),.05) for i in range(50)];bounce(A('c02',1.66),.3);school(A('c03'),Z('c03'),.05)
bed(A('c05'),Z('c05'),900,5000,.012);[tick(A('c05',.05+i*.03),.06) for i in range(34)];key(A('c05',1.30),880,.07,8);key(A('c05',1.38),1318,.07,8);crowd(A('c07',.1),A('c07',.2),.0);tick(A('c07',2.55),.2);key(A('c07',2.56),990,.05,8)
for x,k in((.12,1),(1.42,1.25),(2.75,1.5)):stretch(A('c08',x),.17,.40,150*k,480*k);bounce(A('c08',x+.28),.22)
stretch(A('c09',3.75),.15,.35,240,700);school(A('c10'),Z('c12'),.07);bed(A('c11'),Z('c11'),150,700,.02);whoosh(A('c11',2.62),.3,.2,600,4000);whoosh(A('c11',2.80),.25,.16,1500,6000);bounce(A('c11',3.75),.45);bounce(A('c11',4.2),.28);applause(A('c12'),Z('c12'),.12);bed(A('c13'),Z('c14'),300,2600,.012)
[step(A('c14',x),.2) for x in(1.7,2.1)];engine(A('c15'),A('c15',1.4),.18,58);whoosh(A('c15'),1.3,.2,120,1400);add(np.sin(2*np.pi*np.cumsum(1500-500*B(.4))/sr)*np.exp(-B(.4)*7)*.5,A('c15',.95),.05);key(A('c16',.62),2093,.05,5);[drip(A('c17',.1+i*.21+r.uniform(-.03,.03)),.07) for i in range(13)];bounce(A('c17',1.32),.25);clap(A('c18',.36),.5);[bounce(A('c18',x),.12) for x in(.75,1.05)]
applause(A('d01',.2),Z('d01'),.24);bed(A('d02'),Z('d05'),100,500,.02);tick(A('d02',1.35),.2);b_=B(.5);add(flt(nz(.5),3000,9000)*np.exp(-b_*5)*.3,A('d02',1.8),.12);[add(np.sin(2*np.pi*70*B(.07))*np.exp(-B(.07)*40),A('d05',.7+i*.055),.10*(i/34)) for i in range(35)];[tick(A('d05',.2+i*.5),.05) for i in range(5)]
stretch(A('d06',.24),.25,.42,60,260);boom(A('d06',.62),1.0,30,2);crack(A('d06',.62),.2,70,.4,(300,2600));rise(A('d05',1.6),A('d06',.62),.14);add(nm(flt(nz(2.5),50,1400)*np.exp(-B(2.5)*1.6)),A('d06',.62),.5);crowd(A('d06',.7),Z('d07'),.14,1);crack(A('d07'),.12,70,.7,(300,2200));whoosh(A('d07'),1.1,.5,60,800);giantstep(A('d07',1.05),.7);bounce(A('d08',.35),.6);bell(A('d08',.35),196,.12,2)
scribble(A('d09',.1),A('d09',1.0));whoosh(A('d09',1.4),.3,.12,900,5000);whoosh(A('d09',1.75),.3,.12,900,5000);scribble(A('d09',2.6),A('d09',3.8));[tick(A('d09',4.55+i*.018),.04) for i in range(60)];bed(A('d10'),Z('d10'),100,1200,.05);bell(A('d10',.15),165,.08,2);scribble(A('d11',.1),A('d11',1.4));scribble(A('d11',2.1),A('d11',3.3));bounce(A('d11',3.05),.3);scribble(A('d11',4.5),A('d11',5.4));boom(A('d11',5.4),.45,45,4)
groan(A('d12',2.3),.16);groan(A('d12',3.4),.22,1.4);bed(A('d12'),Z('d12'),80,900,.05);giantstep(A('d13',.72),.95);crack(A('d13',.75),.14,60,.4,(300,2400));whoosh(A('d14'),1.1,.12,1500,6000);glass(A('d14',1.1),.7);glass(A('d14',1.35),.5);bed(A('d15'),Z('d15'),90,420,.05);[whoosh(A('d15',x),1.2,.10,90,420) for x in(.2,1.8)]
[giantstep(A('d16',i*.62+.12),.55) for i in range(7)];[crack(A('d16',i*.62+.2),.03,8,.1,(900,3000)) for i in range(7)];bed(A('d17'),Z('d17'),100,900,.04);groan(A('d17',.1),.08);crack(A('d17',1.8),.05,12,.2,(500,1800));whoosh(A('d18',1.05),.4,.2,800,5000);boom(A('d18',1.12),.3,46,3);bed(A('d18'),Z('d19'),90,600,.02)
whoosh(A('e01',.75),1.4,.2,100,900);bed(A('e01'),Z('e03'),100,900,.04);[tick(A('e03',.3+i*.5),.06) for i in range(5)];bed(A('e04'),Z('e04'),150,900,.01);tick(A('e05',2.0),.2);bounce(A('e05',2.0),.18);crowd(A('e06'),Z('e06'),.16);bed(A('e07'),Z('e12'),80,700,.04);[(crack(A('e07',x),.22,14,.04,(500,2600)),groan(A('e07',x),.16,.7)) for x in(.55,1.3)];crowd(A('e08'),Z('e08'),.04);crowd(A('e09'),Z('e09'),.07);crowd(A('e10'),A('e10',1.3),.05);bed(A('e11',1.2),Z('e11'),120,500,.10);bubbles(A('e11',1.3),Z('e11'),18,.05)
applause(A('e13'),Z('e13'),.40);crowd(A('e13'),Z('e13'),.30,1);[drip(A('e14',x),.05) for x in(.9,1.5)];rise(A('e14',.2),A('e15',.9),.16,40,160)
boom(A('e15',.9),.8,34,3);splash(A('e15',.9),.4);boom(A('e15',1.6),1.0,28,2);splash(A('e15',1.6),.7);stretch(A('e15',1.45),.2,.6,50,300);rise(A('e15',1.6),A('e18',.40),.30,45,640);air(A('e16'),Z('e17'),.50,160,2600);splash(A('e16',.1),.5);splash(A('e16',.6),.5);crowd(A('e17'),Z('e17'),.26,1);crack(A('e17'),.06,40,1.,(400,2000));boom(A('e18',.42),1.0,30,2);whoosh(A('e18',.1),1.2,.7,150,3000);air(A('e18',.6),Z('e19'),.10,120,800);bell(A('e19',.55),110,.22,1.2);boom(A('e19',.55),.7,34,2);heli_(A('e19'),Z('e19'),.04)
scribble(A('f01',.05),A('f01',1.9));bounce(A('f01',1.95),.3);scribble(A('f01',4.75),A('f01',5.8));scribble(A('f01',6.0),A('f01',6.6));boom(A('f01',7.75),.6,40,3);[beat(A('f02',x),.75) for x in(.15,2.15)];bell(A('f02',2.15),247,.10,2);crowd(A('f03'),Z('f03'),.04);scribble(A('f04',.1),A('f04',1.3));scribble(A('f04',2.4),A('f04',3.2));scribble(A('f04',4.0),A('f04',5.6));boom(A('f04',5.4),.4,45,4)
air(A('f05'),Z('f06'),.08,120,700);beat(A('f05',2.6),.4);tick(A('f07',1.9),.35);add(np.sin(2*np.pi*3800*B(.5))*np.exp(-B(.5)*6),A('f07',1.92),.03);crowd(A('f07'),Z('f08'),.05);beat(A('f09',.15),.8);groan(A('f09',.9),.3,.8);boom(A('f09',1.62),.8,32,2.4);splash(A('f09',1.9),.8);crack(A('f09',1.62),.15,30,.2,(300,1800))
air(A('f10'),Z('f11'),.35);rise(A('f10'),Z('f11'),.18,50,330);groan(A('f10'),.3,1.8);crowd(A('f12'),Z('f13'),.30,1);bed(A('f12'),Z('f15'),50,300,.12);[step(A('f12',i*.13+.02),.12) for i in range(30)];crowd(A('f15'),Z('f15'),.14,1);bed(A('f14'),Z('f14'),100,600,.10);beat(A('f14',.4),.5)
crowd(A('g01'),Z('g02'),.09);bounce(A('g01',2.1),.35);key(A('g01',2.1),660,.10,3);bounce(A('g02',1.3),.35);key(A('g02',1.3),784,.10,3);bed(A('g03'),Z('g03'),1500,8000,.14);rise(A('g03'),A('g04',1.88),.22,80,700);[whoosh(A('g03',i*.32),.4,.12,900,5000) for i in range(10)]
for i,(x,f) in enumerate(((.05,880),(.70,988),(1.88,1175))):bounce(A('g04',x),.4+.15*i);key(A('g04',x),f,.10,3);boom(A('g04',x),.2+.25*i,50,4)
air(A('g05'),Z('g10'),.40,180,2600);[whoosh(A('g05',i*.45),.6,.30,200,2600) for i in range(30) if A('g05',i*.45)<Z('g10')];[stretch(A('g05',x),.14,.4,600,180) for x in(.1,1.5,2.6)];rise(A('g06'),A('g07',.02),.30,60,760);boom(A('g07',.05),.6,40,3);stretch(A('g07',.0),.15,.3,500,180);crowd(A('g08'),Z('g08'),.07);[tick(A('g08',.9+.3*i),.12) for i in range(3)];stretch(A('g10',.2),.26,.8,900,120)
splash(A('g11',.25),1.1);boom(A('g11',.25),.6,46,3);splash(A('g11',.75),.35);bed(A('h01'),Z('h01'),120,900,.05,.5,.4);bubbles(A('h01'),A('h01',2.5),14,.05);bed(A('h02'),Z('h07'),120,700,.02);whoosh(A('h02',1.6),2.0,.4,60,700);b_=B(2.2);add(np.sin(2*np.pi*np.cumsum(900-300*b_)/sr)*np.minimum(1,b_*2),A('h02',1.3),.05);boom(A('h03',.42),.6,50,4);splash(A('h03',.42),.7);[drip(A('h03',1.0+i*.22),.08) for i in range(6)];[drip(A('h04',.3+i*.5),.04) for i in range(7)];scribble(A('h05',.1),A('h05',1.5),.02)
stretch(A('h06',3.3),.12);stretch(A('h07',.9),.12,.4,120,240);stretch(A('h07',1.45),.30,.42,80,520);boom(A('h07',1.75),1.0,30,2);crack(A('h07',1.75),.2,60,.3,(300,2600));crowd(A('h07',1.9),Z('h07'),.25,1)
[step(A('i01',i*.44+.1),.18) for i in range(6)];bed(A('i01'),Z('i01'),300,2600,.012)
for n_,x in(('i01',2.4),('i01',3.5),('i02',1.95),('i03',1.0),('i04',3.5)):stretch(A(n_,x),.07,.25,520,240);key(A(n_,x),587,.05,5)
school(A('i03'),Z('i03'),.04);scribble(A('i04',.2),A('i04',3.0),.015);bed(A('i05'),Z('i14'),150,900,.010);scribble(A('i05',2.5),A('i05',3.4),.06);pop(A('i06',.25),.10);[tick(A('i07',.1+i*.5),.05) for i in range(4)];[step(A('i08',x),.10) for x in(.1,.5,.9)];scribble(A('i13',1.4),A('i13',2.3),.07);pop(A('i13',2.45),.12);bounce(A('i15',.65),.2);bounce(A('i15',1.05),.3)
# ------------------------------------------------ music
M_=lambda s:[n(x) for x in s]
def mar(at,f,g):b=B(.5);add((np.sin(2*np.pi*f*b)+.25*np.sin(2*np.pi*3.93*f*b)*np.exp(-b*30))*np.exp(-b*9)*np.minimum(1,b*500),at,g,mu)
def bas(at,f,g,d=5):b=B(.7);add((np.sin(2*np.pi*f*b)+.3*np.sin(4*np.pi*f*b))*np.exp(-b*d)*np.minimum(1,b*200),at,g,mu)
def kick(at,g):b=B(.3);add(np.sin(2*np.pi*(48*b+80*(1-np.exp(-b*38))/38))*np.exp(-b*13),at,g,mu)
def hat(at,g):b=B(.05);add(flt(nz(.05),6000)*np.exp(-b*80)*.3,at,g,mu)
def snr(at,g):b=B(.16);add((flt(nz(.16),1200,7000)*.35+.4*np.sin(2*np.pi*190*b))*np.exp(-b*22),at,g,mu)
def song(a,b,CH,bpm,pat,g,voice=mar,drums=0,bass=0,bars=1):   # CH: chords as midi lists; pat: which notes on each eighth
    e=30/bpm;i=0;x=a
    while x<b-.05:
        c=CH[(i//(len(pat)*bars))%len(CH)];p=pat[i%len(pat)];f=min(1,(b-x)/1.0)
        for k in(p if isinstance(p,tuple) else (p,)):
            if k is not None:voice(x,n(c[k%len(c)]+12*(k//len(c))),g*f)
        if bass and i%4==0:bas(x,n(c[0]-24 if c[0]>50 else c[0]-12),bass*f)
        if bass and i%8==6:bas(x,n(c[0]-24 if c[0]>50 else c[0]-12),bass*.7*f)
        if drums:
            if i%4==0:kick(x,drums*f)
            if i%4==2:snr(x,drums*.55*f)
            hat(x,drums*.5*f)
        x+=e;i+=1
_=None;PN=lambda at,f,g:key(at,f,g,2.2,.30)
MN=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]];MJ=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]];SAD=[[57,60,64],[52,55,59],[53,57,60],[52,56,59]]
pad(A('a01'),Z('a11'),M_((33,45,52,57)),.075);song(A('a04'),Z('a09'),MN,112,(0,_,2,0,_,1,2,_),.030,mar,.06,.07);pad(A('a08'),Z('a11'),M_((41,48,53)),.05)
song(A('b01'),Z('b03'),MJ,104,(0,_,2,1,_,3,2,_),.050,mar,0,.06);song(A('b04'),A('b04',1.36),MJ,104,(0,1,2,3),.045,mar,0,.05);pad(A('b05'),Z('b07'),M_((45,52,57,60)),.05);song(A('b06'),A('b07',3.0),[[57,60,64]],80,(0,_,_,_,1,_,_,_),.045,PN);song(A('b08'),Z('b10'),MJ,104,(0,_,2,1,_,3,2,_),.045,mar,0,.05)
pad(A('b11'),Z('b15'),M_((48,55,60,64)),.045,1.);song(A('b11'),Z('b15'),[[60,64,67],[57,60,64],[53,57,60],[53,56,60]],72,(0,_,1,_,2,_,1,_),.055,PN)
song(A('c01'),Z('c12'),MJ,118,(0,2,_,1,3,_,2,4),.042,mar,.12,.09);song(A('c08'),Z('c12'),[[72,76,79],[69,72,76],[65,69,72],[67,71,74]],118,(_,_,2,_,_,1,_,0),.022,PN);song(A('c13'),Z('c14'),MJ,96,(0,_,2,_,1,_,3,_),.045,mar);song(A('c15'),Z('c18'),MN,100,(0,_,(1,2),_,0,_,(1,2),_),.045,mar,.05,.10)
song(A('d01'),Z('d02'),[[60,64,67],[62,65,69],[64,67,71],[65,69,72]],126,((0,2),_,1,(0,2),_,1,(0,2),_),.036,mar,.12,.09);pad(A('d03'),A('d06',.6),M_((45,51,57)),.06);pad(A('d06',.62),Z('d08'),M_((33,45,52,60)),.13,.1);song(A('d09'),Z('d11'),MN,96,(0,_,2,_,1,_,2,_),.040,mar,.05,.08);pad(A('d12'),Z('d14'),M_((33,40,45,48)),.09);song(A('d12'),Z('d14'),SAD,76,(0,_,_,1,_,_,2,_),.045,PN,0,.08)
pad(A('d15'),Z('d19'),M_((45,52,57,60)),.05,1.);song(A('d15'),Z('d19'),SAD,68,(0,_,1,_,2,_,1,_),.055,PN);pad(A('e01'),Z('e04'),M_((41,48,53,57)),.05,1.);song(A('e01'),Z('e04'),SAD,66,(0,_,_,1,_,_,2,_),.050,PN)
song(A('e05'),Z('e08'),MN,104,(0,_,(1,2),_,0,_,(1,2),0),.040,mar,.08,.10);pad(A('e09'),Z('e13'),M_((33,45,52)),.075);[bas(A('e10',i*.9),n(33),.12,3) for i in range(9)];pad(A('e15'),A('e19',.5),M_((33,40,46,52)),.12,.4);[kick(A('e15',i*.24),.10+.012*i) for i in range(40) if A('e15',i*.24)<A('e18',.42)];pad(A('e19',.55),Z('e19'),M_((33,45,52,57,60)),.16,.12)
pad(A('f01'),Z('f04'),M_((33,45,48,52)),.06,1.);song(A('f01'),Z('f04'),SAD,72,(0,_,_,_,1,_,_,_),.035,PN);pad(A('f05'),Z('f06'),M_((53,57,60,64)),.055,.8);song(A('f05'),Z('f06'),[[65,69,72],[64,67,72]],66,(0,_,1,_,2,_,1,_),.045,PN);pad(A('f07'),A('f09',1.6),M_((33,39,45)),.08)
DR=[[45,52,57],[41,48,53],[43,50,55],[40,47,52]];song(A('f10'),Z('f13'),DR,140,(0,0,1,0,2,0,1,0),.060,bas,.16,.10);pad(A('f10'),Z('f13'),M_((45,52,57,60)),.07);pad(A('f14'),A('f15'),M_((45,51)),.07,.3);song(A('f15'),Z('g02'),DR,132,(0,_,0,1,_,0,2,_),.055,bas,.10,.08)
song(A('g03'),Z('g04'),[[57,60,64],[60,64,67],[62,65,69],[64,68,71]],150,(0,1,2,3,2,1,2,3),.045,mar,.18,.12);song(A('g05'),A('g07'),DR,150,(0,0,1,0,2,1,0,1),.065,bas,.20,.12);song(A('g05'),A('g07'),[[69,72,76],[65,69,72],[67,71,74],[64,68,71]],150,(0,2,1,2,0,2,1,2),.030,mar);pad(A('g05'),Z('g06'),M_((45,52,57,60)),.08);pad(A('g07',.1),Z('g08'),M_((45,51,57)),.08,.2);[beat(A('g08',i*.8),.4) for i in range(8)];song(A('g09'),A('g11',.2),[[60,64,67],[65,69,72]],150,(0,1,2,3,4,3,2,1),.05,mar,.16,.12)
pad(A('h01'),Z('h01'),M_((48,55,60,64,67)),.08,1.);song(A('h01'),Z('h01'),MJ,72,(0,_,1,_,2,_,3,_),.055,PN);song(A('h03',.9),A('h07',1.0),[[57,60,64],[56,59,62]],104,(0,_,(1,2),_,0,_,(1,2),_),.040,mar,0,.10);song(A('h07',1.76),Z('h07'),MJ,140,(0,1,2,3,4,3,2,1),.055,mar,.16,.10)
song(A('i01'),Z('i04'),MJ,96,(0,_,2,1,_,3,2,_),.048,mar,.04,.07);song(A('i05'),Z('i07'),MJ,88,(0,_,1,_,2,_,1,_),.050,PN,0,.04);pad(A('i08'),Z('i12'),M_((53,57,60)),.035,1.2);[key(A('i08',x),n(m),.05,1.4) for x,m in((1.4,69),(2.6,67))];[key(A('i10',x),n(m),.05,1.4) for x,m in((.3,65),(1.5,64),(2.6,60))];[key(A('i12',x),n(m),.05,1.4) for x,m in((.2,57),(1.4,60))]
pad(A('i13',2.4),Z('i15'),M_((48,55,60,64,67)),.085,.9);song(A('i13',2.45),A('i15',2.6),MJ,84,(0,1,2,3,4,3,2,1),.055,PN,0,.06);[key(A('i15',3.0+.05*i),n(m),.05,1.) for i,m in enumerate((48,55,60,64,67,72))]
# ------------------------------------------------ voice
vo=np.zeros(N);cl_={}
P=phr.P if hasattr(phr,'P') else __import__('json').load(open(D0+'/phr.json'));VG={};prev=0
for t0,f,i,s0,e0 in TL.LINES:
    if f not in cl_:cl_[f]=np.asarray(phr.wav(f),float)
    w=cl_[f];s=w[int(max(0,s0)*sr):int(e0*sr)].copy();k=int(.012*sr);s[:k]*=np.linspace(0,1,k);k=int(.05*sr);s[-k:]*=np.linspace(1,0,k)
    l=np.sqrt(np.convolve(s*s,np.ones(8820)/8820,'same')).max()+1e-6;s*=min(4,(.13/l)**.85);add(s,t0,1,vo)
    if t0<prev-.04:print('OVERLAP',f,i,round(t0,2),round(prev,2))
    prev=t0+len(s)/sr
vo=np.tanh(vo*2.2);vo*=.82/np.abs(vo).max()
if __name__=='__main__':
    sm=lambda x,k:np.convolve(np.pad(x,k//2,'edge'),np.ones(k)/k,'valid')[:N]
    def fsm(x,k):c=np.cumsum(np.r_[0,x]);i=np.arange(N);return(c[np.minimum(N,i+k//2)]-c[np.maximum(0,i-k//2)])/k
    e=fsm(np.abs(vo),6000);dk=1-.62*np.clip(e/.045,0,1);dk=fsm(dk,7000);FX=flt(fx,30);d=int(.10*sr);echo=np.zeros(N);echo[d:]+=FX[:-d]*.12;echo[2*d:]+=FX[:-2*d]*.05
    m=vo+(FX+echo)*.60*dk+mu*(.95*(.45+.55*dk));L=m.copy();m=np.tanh(m*1.08)*.94;m[-int(.6*sr):]*=np.linspace(1,0,int(.6*sr))
    st=np.stack([m,m],1);dm=int(.011*sr);side=(mu*.95*(.45+.55*dk)+FX*.3*dk)*.35;st[dm:,0]+=side[:-dm];st[dm:,1]-=side[:-dm];st=np.clip(st,-.985,.985)
    w=wave.open(D0+'/mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32000).astype('<i2').tobytes());w.close();print('sound',END,'peak',np.abs(st).max(),'voice rms',np.sqrt((vo**2).mean()),'rest rms',np.sqrt(((m-vo)**2).mean()))
