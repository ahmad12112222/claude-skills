"""Sound for any scene the director made.   mixs.py s04 [out.wav]    voices + every named sound + music by mood"""
import sys,json,re,math,wave,subprocess,numpy as np
NAME=sys.argv[1];TLJ=json.load(open(f'../film/out/{NAME}/tl.json'));json.dump(dict(L=[(NAME,TLJ['len'])],VO=[],CUE={}),open(f'tl_{NAME}.json','w'))
exec(open('sndkit.py').read())
m_=open('mumtests.py').read();exec(m_[m_.index('def creak('):m_.index('room(0,c,.012)')]);m_=open('m1snd.py').read();exec(m_[m_.index('def crowd('):m_.index('def squelch(')]);m_=open('sfx9.py').read();exec('\n'.join(b for b in re.split(r'\n(?=\S)',m_) if re.match(r'def (rumble|boom|snap|hat|still|hum|chord|horn)\(',b)))
r=np.random.default_rng(int(NAME[1:]));LN=TLJ['len'];SH=TLJ['shots'];shot_=lambda t:next((d-(t-a) for a,d,_ in SH if a<=t+1e-6<a+d),1.)
def paper(t,g=.05,d=.12,lo=1500,hi=8000):z=nz(d,lo,hi);add(z*np.sin(np.linspace(0,np.pi,len(z))),t,g)
def scr(t,d,g=.03,rate=9):[paper(t+j/rate,g*(.7+.5*r.random()),.07,1800,6500) for j in range(int(d*rate))]
def crash(t,g=.14,n=7):[(add(nz(.25,1800,9000)*np.exp(-np.arange(int(.25*sr))/sr*(14+8*r.random())),t+.5*r.random()**2,g*.5),bell(t+.4*r.random()**2,84+r.integers(14),g*.12)) for _ in range(n)]
def water(t,d,g=.012):z=nz(d+.1,200,1400);x=np.arange(len(z))/sr;add(z*(.6+.4*np.sin(2*np.pi*.5*x))*np.minimum(1,x*3)*np.minimum(1,(d+.1-x)*3).clip(0),t,g);[bubble(t+d*r.random(),g*1.2,500+500*r.random()) for _ in range(int(d*2))]
def wind(t,d,g=.022):
    z=nz(d+.1,120,900);x=np.arange(len(z))/sr;add(z*(.5+.5*np.sin(2*np.pi*.33*x+1))*np.minimum(1,x*2)*np.minimum(1,(d+.1-x)*2).clip(0),t,g)
def walkf(t,d,dt=.34,g=.05,f=150):[(thud(t+q,g,f),tick(t+q,g*.4,1000)) for q in np.arange(.05,d-.05,dt)]
def gravel(t,d,dt=.36,g=.05):[(paper(t+q,g,.13,600,5000),thud(t+q,g*.6,110)) for q in np.arange(.05,d-.05,dt)]
def kidsv(t,d,g=.022):
    for _ in range(int(d*4)):
        a=t+r.random()*(d-.15);f=500+500*r.random();x=B_(.16);q=2*np.pi*np.cumsum(f*(1+.25*np.sin(np.pi*x/.16)))/sr;add((np.sin(q)+.4*np.sin(2*q))*np.sin(np.pi*x/.16)**1.5,a,g)
def claps(t,d,g=.03):
    n=int(d*70)
    for _ in range(n):a=t+r.random()*d;z=nz(.03,900,5200);add(z*np.exp(-np.arange(len(z))/sr*150),a,g*(.4+.6*r.random())*min(1,(a-t)*3+.3))
def trainS(t,d,g=.06):rumble(t,d,g) if 0 else None;z=nz(d+.1,50,500);x=np.arange(len(z))/sr;add(z*np.sin(np.pi*x/(d+.1))**.6,t,g);[(thud(t+q,g*1.3,120),thud(t+q+.11,g,110)) for q in np.arange(.05,d-.2,.42)];horn(t+.05,.5,.014)
def yelp(t,g=.06):tone(t,620,1250,.16,g);tone(t+.16,1250,500,.22,g*.8)
def moo(t,g=.10):x=B_(1.0);q=2*np.pi*np.cumsum(170-40*x+18*np.sin(np.pi*x))/sr;add(np.tanh(sum(np.sin(q*k)/k**1.2 for k in range(1,6)))*np.sin(np.pi*x/1.0)**.5,t,g)
def goat(t,g=.07):x=B_(.7);q=2*np.pi*np.cumsum(420*(1+.06*np.sign(np.sin(2*np.pi*11*x))))/sr;add(np.tanh(sum(np.sin(q*k)/k for k in range(1,6)))*np.sin(np.pi*x/.7)**.6*(.6+.4*np.sin(2*np.pi*11*x)),t,g)
def dong(t,g=.30):x=B_(3.2);add(sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*k) for f,a,k in((98,1,1.3),(196,.6,1.8),(247,.5,2.2),(392,.35,3),(588,.25,4),(830,.12,6)))*.5,t,g);crash(t+.10,.10,8);thud(t,.34,58)
def ring_(t,d,g=.05):[(x:=B_(.34),add((np.sin(2*np.pi*880*x)+np.sin(2*np.pi*1110*x))*.5*(.5+.5*np.sign(np.sin(2*np.pi*22*x)))*np.sin(np.pi*x/.34)**.3,t+q,g)) for q in np.arange(0,d-.2,.62)]
def achoo(t,g=.20):breath(t-.55,.5,.05,1);z=nz(.34,300,6000);add(z*np.exp(-np.arange(len(z))/sr*13),t,g);thud(t,.16,120);tone(t,520,180,.20,.05)
def violinS(t,d,g=.030):[(x:=B_(.36),add(np.tanh(1.3*sum(np.sin(2*np.pi*440*2**((n-69)/12)*(1+.006*np.sin(2*np.pi*6*x))*k*x)/k for k in range(1,7)))*np.sin(np.pi*x/.36)**.4,t+.34*j,g)) for j,n in enumerate((69,72,76,74,72,71,69,76)[:max(1,int(d/.34))])]
SFX=dict(chalk=lambda t,d:scr(t,min(d,1.2),.035,11),tap=lambda t,d:[tick(t+.16*j,.06,1900) for j in range(3)],splash=lambda t,d:(add(nz(.5,300,5000)*np.exp(-np.arange(int(.5*sr))/sr*7),t,.13),[bubble(t+.1+.07*j,.04,600+80*j) for j in range(5)]),cheer=lambda t,d:(crowd(t,min(d+.4,2.5),.07),kidsv(t,d,.02)),
 snap=lambda t,d:snap(t,.12),chord=lambda t,d:chord(t,(48,55,60,64,67),.030,2.2),chordb=lambda t,d:(chord(t,(41,53,57,60,65,72),.034,3.2),[pluck(q,t+.10*i,.034,1.6) for i,q in enumerate((72,77,81,84))]),boom=lambda t,d:(boom(t,.20),thud(t,.25,60)),ticks=lambda t,d:[tick(t+q,.035,1700 if int(q/.5)%2 else 1400) for q in np.arange(0,d,.5)],clock=lambda t,d:[tick(t+q,.028,1700 if int(q/.5)%2 else 1400) for q in np.arange(0,d,.5)],
 horn=lambda t,d:horn(t,.6,.045),growl=lambda t,d:growl(t,.8,.06),scratch=lambda t,d:scr(t,min(d,1.1),.030,9),creakl=lambda t,d:creak(t,min(.9,d),.028,190),heart=lambda t,d:heart(t,.10),kids=lambda t,d:kidsv(t,d),thudl=lambda t,d:thud(t,.16,120),page=lambda t,d:paper(t,.07,.22),pop=lambda t,d:pop(t,.06,520),pops=lambda t,d:[pop(t+.14*j,.05,420+90*j) for j in range(4)],tone=lambda t,d:tone(t,560,820,.20,.026),
 snaps=lambda t,d:[snap(t+.14*j*1.,.06) for j in range(4)],achoo=lambda t,d:achoo(t),soft=lambda t,d:[pluck(q,t+.10*i,.022,1.2) for i,q in enumerate((72,76,79))],sting=lambda t,d:(chord(t,(45,51,57,60,63),.034,1.6),thud(t,.14,70)),whoosh=lambda t,d:wh(t,.09,.34),swish=lambda t,d:wh(t,.06,.20,900,6000),thunk=lambda t,d:(thud(t,.22,140),tick(t,.06,900)),violin=violinS,plop=lambda t,d:(bubble(t,.06,420),thud(t,.07,180)),hush=lambda t,d:None,beat=lambda t,d:None,
 whip=lambda t,d:wh(t,.10,.14,900,8000),zip=lambda t,d:tone(t,500,1900,.16,.035),whump=lambda t,d:(thud(t,.26,75),paper(t,.06,.2,300,2000)),sword=lambda t,d:(bell(t,98,.03),paper(t,.06,.2,3000,9000)),clang=lambda t,d:(bell(t,74,.07),bell(t,81,.05),tick(t,.08,1500)),doorbell=lambda t,d:(bell(t,76,.05),bell(t+.42,72,.05)),ting=lambda t,d:bell(t,93,.030),deflate=lambda t,d:(tone(t,620,150,.9,.045),add(nz(.9,900,4000)*np.linspace(1,0,int(.9*sr)),t,.02)),
 chomp=lambda t,d:[add(nz(.06,1200,6000)*np.exp(-np.arange(int(.06*sr))/sr*55),t+.17*j,.09) for j in range(3)],crunch=lambda t,d:[add(nz(.06,1200,6500)*np.exp(-np.arange(int(.06*sr))/sr*50),t+q,.10) for q in(0,.03,.07,.40,.72)],yelp=lambda t,d:yelp(t),night=lambda t,d:crick(t,d),crickets=lambda t,d:crick(t,d),goat=lambda t,d:goat(t),feet=lambda t,d:walkf(t,d),steps=lambda t,d:walkf(t,d,.38,.045),gravel=gravel,boingl=lambda t,d:boing(t,.07,180,.45),laugh=lambda t,d:[tone(t+.17*j,330-14*j,300-14*j,.13,.045) for j in range(6)],laughf=lambda t,d:kidsv(t,d,.014),
 wind=wind,slide=lambda t,d:tone(t,900,260,.55,.035),chirps=lambda t,d:[chirp(t+.5*j,.014) for j in range(int(d/.5)+1)],birds=lambda t,d:[chirp(t+.62*j+.2*r.random(),.012) for j in range(int(d/.62)+1)],catch=lambda t,d:(snap(t,.14),thud(t,.12,160)),water=water,clink=lambda t,d:bell(t,90,.035),crash=lambda t,d:crash(t),roar=lambda t,d:(growl(t,.9,.14),add(nz(.9,80,900)*np.sin(np.linspace(0,np.pi,int(.9*sr))),t,.10)),moo=lambda t,d:moo(t),murmur=lambda t,d:crowd(t,d,.030),
 gulp=lambda t,d:(tone(t,260,150,.12,.06),bubble(t+.12,.05,300)),bonk=lambda t,d:(thud(t,.28,190),boing(t+.03,.05,240,.35)),trip=lambda t,d:(tone(t,420,900,.2,.04),wh(t,.06,.2)),grab=lambda t,d:snap(t,.12),rumble=lambda t,d:rumble(t,d,.12),switch=lambda t,d:(tick(t,.12,1100),thud(t,.10,210)),dash=lambda t,d:(wh(t,.10,.5),[thud(t+.05*j,.06,200) for j in range(9)]),dong=lambda t,d:dong(t),applause=lambda t,d:(claps(t,min(d+2.,4.5)),crowd(t,d,.035)),
 car=lambda t,d:add(nz(d+.1,60,380)*np.sin(np.linspace(0,np.pi,int((d+.1)*sr))),t,.07),car2=lambda t,d:(add(nz(d+.1,60,420)*np.minimum(1,np.linspace(4,0,int((d+.1)*sr))),t,.07),horn(t+.1,.3,.02)),stamp=lambda t,d:(thud(t,.28,100),snap(t,.10)),printer=lambda t,d:[tone(t+.16*j,300+60*(j%3),320+60*(j%3),.13,.030) for j in range(int(d/.16))],scuff=lambda t,d:paper(t,.06,.2,400,3000),snapb=lambda t,d:snap(t,.16),flash=lambda t,d:(snap(t,.08),tone(t,2400,5000,.22,.010)),train=trainS,count=lambda t,d:[pluck(72,t+.33*j,.04,.3) for j in range(int(d/.33))],call=lambda t,d:kidsv(t,d,.012),
 bangs=lambda t,d:[(thud(t+.31*j,.22,150+40*j),bell(t+.31*j,(70,63,79)[j%3],.06),crash(t+.31*j,.05,2)) for j in range(int(shot_(t)/.31*.8))],cloth=lambda t,d:paper(t,.05,.3,500,4000),clunk=lambda t,d:(thud(t,.34,85),thud(t+.14,.20,130),tick(t+.14,.08,800)),ring=lambda t,d:ring_(t,d),click=lambda t,d:tick(t,.10,1800),door=lambda t,d:(tick(t,.08,1200),creak(t+.05,.5,.03,170)),echo=lambda t,d:hum(t,d,.014),warm=lambda t,d:chord(t,(48,55,60,64,72),.026,2.6),rustle=lambda t,d:[paper(t+.06*j,.05,.10,2000,8000) for j in range(5)],tickb=lambda t,d:(tick(t,.20,1500),thud(t,.16,160),[bell(t+.02,q,.02) for q in(84,91)]),bell=lambda t,d:[bell(t+.14*j,84,.03) for j in range(int(min(d,1.6)/.14))],
 comic=None)
def crick(t,d,g=.010):
    for q in np.arange(0,d-.2,.55):[tone(t+q+.05*j,4300,4350,.035,g) for j in range(4)]
if 'heart' not in globals():
    def heart(t,g=.1):[thud(t+q,g*k,62) for q,k in((0,1.4),(.20,1.),(.92,1.4),(1.12,1.))]
miss=[]
for q in TLJ['sfx']:
    n,t=q[0],q[1];f=SFX.get(n)
    if f is None:miss.append(n);continue
    f(t,min(shot_(t),5.))
if miss:print('NO SOUND FOR',miss)
# ---------------------------------------------------------------- music.  one little tune of his, and it turns up everywhere
TH_=(76,None,79,None,84,None,83,79,81,None,77,None,74,None,None,None, 72,None,76,None,79,None,77,76,74,None,71,None,67,None,None,None)
Cm=dict(maj=((48,60,64,67),(45,57,60,64),(41,57,60,65),(43,59,62,67)),soft=((48,55,64,67),(43,55,59,67),(45,57,60,64),(41,57,60,65)),mn=((45,57,60,64),(41,57,60,65),(38,57,62,65),(40,56,59,64)),jig=((50,57,62,65),(48,55,64,67),(50,57,62,65),(45,57,61,64)),sus=((45,57,59,64),(45,57,60,64),(41,57,60,64),(40,56,59,64)))
def tune(kind,seed,bars=8,rest=.35,hi=0):   # eight bars that remember what they said two bars ago
    g=np.random.default_rng(seed);C_=Cm[kind];cell=[[None if g.random()<rest else int(g.integers(3)) for _ in range(8)] for _ in range(3)];out=[]
    for b in range(bars):
        k=C_[b%len(C_)][1:];ce=cell[(0,1,0,2,0,1,2,0)[b%8]]
        for j,v in enumerate(ce):out.append(None if v is None or (j%2 and g.random()<rest) else k[v]+12+hi+(12 if (b%4==2 and j==0) else 0))
    return out
def pad(ch,t,d,g=.010):x=B_(d+.5);e=np.minimum(1,x*2.2)*np.minimum(1,(d+.5-x)*2.2).clip(0);[add(sum(np.sin(2*np.pi*440*2**((q-69)/12)*(1+dt)*x) for dt in(-.0018,.0018))*e,t,g,mu) for q in ch[1:]]
def groove(t0,t1,kind,seed,b8,gb=.055,gc=.013,gm=.019,ln=.6,dr=0,pd=0,theme=0,six=0,rest=.35,hi=0):
    C_=Cm[kind];ML=list(TH_)*2 if theme else tune(kind,seed,8,rest,hi);ML=[(q+(hi if theme else 0)) if q else q for q in ML];i=0
    while t0+i*b8<t1-.05:
        t=t0+i*b8;n=6 if six else 8;bar,j=divmod(i,n);k=C_[bar%4];v=.9+.2*r.random()
        if j==0 and pd:pad(k,t,n*b8,pd)
        if gb and j in((0,3) if six else (0,4)):bass(k[0]+(7 if j and bar%2 else 0),t,gb*v)
        if gc and (j in(2,4,5) if six else j%4==2):[pluck(q,t+.012*a,gc*v,.35) for a,q in enumerate(k[1:])]
        if dr and not six:(drum(t,dr*.5) if j in(0,5) else 0,hat(t,dr*.045) if j%2==0 else 0)
        q=ML[i%len(ML)]
        if q:pluck(q,t+.008*r.random(),gm*v,ln)
        i+=1
def arp(t0,t1,kind,b8,g=.016,ln=1.6,pd=.006,mel=0,hi=0):
    C_=Cm[kind];i=0
    while t0+i*b8<t1-.05:
        t=t0+i*b8;bar,j=divmod(i,8);k=C_[bar%4]
        if j==0:pad(k,t,8*b8,pd);bass(k[0],t,.030)
        pluck((k[1],k[2],k[3],k[2]+12,k[3],k[2],k[1]+12,k[3])[j]+hi,t,g*(.8+.3*r.random()),ln)
        if mel:q=TH_[i%32];(pluck(q+hi,t,mel,2.2) if q else 0)
        i+=1
BED=dict(lesson=lambda a,b:groove(a,b,'maj',4,.20,dr=.05),warm=lambda a,b:groove(a,b,'maj',5,.24,gm=.020,ln=.9,pd=.004,theme=1),montage=lambda a,b:groove(a,b,'maj',6,.165,gb=.065,dr=.10,rest=.2),corridor=lambda a,b:groove(a,b,'mn',7,.23,gm=.018),home=lambda a,b:groove(a,b,'soft',8,.25,ln=1.,pd=.005),tender=lambda a,b:arp(a,b,'soft',.31,.014,mel=.018),sneak=lambda a,b:groove(a,b,'mn',9,.21,gb=.060,gm=.019,ln=.3,rest=.45),soft=lambda a,b:groove(a,b,'sus',10,.28,ln=1.1,pd=.005),
 play=lambda a,b:groove(a,b,'jig',11,.155,gb=.060,six=1,rest=.2,ln=.4),play2=lambda a,b:groove(a,b,'jig',12,.150,gb=.060,six=1,rest=.25,ln=.4,pd=.004),trouble=lambda a,b:groove(a,b,'mn',13,.21,gb=.070,dr=.05,pd=.004,rest=.5),dusk=lambda a,b:arp(a,b,'mn',.33,.013,pd=.006),sad=lambda a,b:arp(a,b,'mn',.36,.014,2.,.006),field=lambda a,b:(arp(a,b,'soft',.30,.013,1.8,.006,mel=.015)),tension=lambda a,b:([bass(q,t,.050) for t,q in((a+.5*i,(45,45,45,46)[i//8%4]) for i in range(int((b-a)/.5)))],[pad(Cm['sus'][i%4],a+4*i,4,.005) for i in range(int((b-a)/4)+1)]),
 reveal=lambda a,b:groove(a,b,'maj',15,.20,pd=.005,rest=.3),comic=lambda a,b:groove(a,b,'jig',16,.20,gb=.065,ln=.3,rest=.4),quiet=lambda a,b:arp(a,b,'soft',.34,.013,2.,.006,mel=.016),field2=lambda a,b:arp(a,b,'soft',.33,.012,2.2,.006,mel=.018),end=lambda a,b:groove(a,b,'maj',17,.20,pd=.005,dr=.05,theme=1),end2=lambda a,b:arp(a,b,'soft',.34,.014,2.4,.007,mel=.021))
def walk(a,b):   # one low note, and it grows
    d=b-a;x=B_(d);e=(x/d)**1.6*np.minimum(1,(d-x)*1.2).clip(0);add(sum(np.sin(2*np.pi*f*(1+q)*x)/k for k,f in enumerate((55,110,165,220),1) for q in(-.0012,.0012))*e,a,.055,mu);wind(a,d,.030);[pad((0,57,64,69),a+d*.55,d*.42,.005)]
BED['walk']=walk
B=TLJ['beds']
for (a,mood),nx in zip(B,B[1:]+[[LN,None]]):BED[mood](a,nx[0]) if mood in BED else print('NO MUSIC FOR',mood)
env=np.ones(len(mu));tt=np.arange(len(mu))/sr
for a,_ in B[1:]:env*=1-np.exp(-((tt-a)/.16)**2)
for q in TLJ['sfx']:   # the music stops for a joke
    if q[0] in('hush','beat','dong','tickb','achoo'):
        d=shot_(q[1]);d=min(d,2.6 if q[0]!='dong' else 1.8);env*=1-.92*np.clip(np.minimum((tt-q[1]+.10)/.10,(q[1]+d-tt)/.25),0,1)
mu*=env
# ---------------------------------------------------------------- voices
import os
for k,t in TLJ['vo'].items():
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../film/vo/{k}.wav','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).copy();y*=.13/np.sqrt((y[np.abs(y)>.02]**2).mean())
    if k in('s15_16',):Y=np.fft.rfft(y);f=np.fft.rfftfreq(len(y),1/sr);Y[(f<420)|(f>3000)]=0;y=np.tanh(np.fft.irfft(Y,len(y))*2.2)*.8
    q=int(.012*sr);y[:q]*=np.linspace(0,1,q);y[-q:]*=np.linspace(1,0,q);add(y,t,1.,vo);SP.append((k,t,t+len(y)/sr))
Q=sorted(SP,key=lambda q:q[1]);[print('OVERLAP',a,b) for a,b in zip(Q,Q[1:]) if b[1]<a[2]-.05]
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');dk=1/(1+e*13);n=int(round(LN*25))*sr//25;V,F,M=vo*1.75,fx*1.9*(.5+.5*dk),mu*2.2*(.34+.66*dk);m=(V+F+M)[:n]*.9
L=lambda x:round(float(20*np.log10(np.sqrt((x[:n]**2).mean())+1e-9)),1);print(NAME,round(LN,1),'s  voice',L(V),'sounds',L(F),'music',L(M),'peak',round(float(np.abs(m).max()),2))
OUT=sys.argv[2] if len(sys.argv)>2 else f'../film/out/{NAME}/mix.wav';m=np.tanh(m*.8)/.8 if 0 else m;w=wave.open(OUT,'wb');w.setnchannels(1);w.setsampwidth(4);w.setframerate(sr);w.writeframes(((m*.5).clip(-1,1)*2147480000).astype('<i4').tobytes());w.close()
