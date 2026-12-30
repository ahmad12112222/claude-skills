import re
s=open('sound3.py').read();h=s[:s.index('# school')];f=open('fight.py').read()
DU=eval(re.search(r'DU=(dict\(.*?\))',f).group(1));O=re.search(r"^ORDER='(.*?)'",f,re.M).group(1).split();T0={};c=0
for k in O:T0[k]=c;c+=round(DU[k]*30)/30
h=h.replace("import timing as TL","");exec(h.split('\nA=lambda')[0].replace('END=30.4',f'END={c+.05}'))
A=lambda k,d=0.:T0[k]+d;_=None
def hit(t,g,fq=46):boom(t,g,fq,4);boom(t,g*.6,fq*2.2,9);crack(t,g*.35,26,.35,(500,5200))
def scream(t,g,f0,d=.8):   # far-off voices in a panic
    m=int(d*sr);u=np.arange(m)/sr;p=np.cumsum(f0*(1+.22*np.exp(-u*3)-.18*u/d+.02*np.sin(u*38)))/sr*2*np.pi;w=sum(np.sin(p*q)/q**.9*(1. if q in(2,3,4) else .5) for q in range(1,8))*np.minimum(1,u*18)*np.exp(-np.maximum(0,u-d*.6)*9);i=int(t*sr);w=w[:max(0,N-i)];fx[i:i+len(w)]+=w*g*.22
R=np.random.default_rng(8)
# panic
for a,b,g in((A('c1'),A('c8'),.11),(A('c8'),A('c9'),.05)):
    for t in np.arange(a,b,.16):scream(t+R.uniform(0,.1),g*R.uniform(.4,1),R.uniform(330,760),R.uniform(.4,1.))
bed(0,END,80,900,.012);[step(t,.10) for t in np.arange(0,A('c2'),.11)];[step(t,.07) for t in np.arange(A('c7'),A('c8'),.12)]
[boom(A('c1',x),.55,40,5) for x in(.47,1.08,1.69)];groan(A('c1',1.2),.18,.9);hit(A('c2',.40),1.);glass(A('c2',.40),.6);whoosh(A('c2',.2),.22,.4,120,900)
whoosh(A('c3',.32),.22,.5,150,1600);hit(A('c3',.52),.95,50);glass(A('c3',.55),.8);boom(A('c3',.97),.4,60,5);whoosh(A('c4',.0),.9,.55,150,2600);hit(A('c4',.93),.9,60);glass(A('c4',.95),.7)
[step(A('c7',.1+.37*i),.3) for i in range(4)];[step(A('c8',.1+.37*i),.22) for i in range(3)];[tick(A('c8',x),.16) for x in(.62,.66,.86,.90)]
whoosh(A('c9',.05),.7,.8,90,2200);hit(A('ca',.10),1.3,36);glass(A('ca',.12),1.);glass(A('ca',.22),.7);boom(A('ca',.18),.6,28,2.2);[tick(A('ca',.5+.06*i),.08) for i in range(12)]
stretch(A('cb',.05),.7,.10,90,150);stretch(A('cc',.02),.36,.2,120,320);hit(A('cc',.42),1.,52);whoosh(A('cc',.44),.4,.5,200,2400);groan(A('cc',.5),.2,.4)
[step(A('cd',.02+.15*i),.42) for i in range(5)];boom(A('cd',.72),.6,64,6);whoosh(A('cd',.74),.6,.5,300,4200)
for x in(.27,.57,.86,1.16):whoosh(A('ce',x)-.14,.2,.7,160,2600);boom(A('ce',x),.6,58,6)
whoosh(A('ce',1.45),.3,.4,400,4000);hit(A('cf',.22),1.25,44);clap(A('cf',.22),1.);[tick(A('cf',.35+.05*i),.14) for i in range(9)];whoosh(A('cf',.3),.6,.4,200,2600)
hit(A('cg',.24),1.2,38);boom(A('cg',.54),.6,46,3);glass(A('cg',.3),.5);[boom(A('cg',.4+.13*i),.28,70,8) for i in range(5)]
def cheer(a,b,g):
    bed(a,b,500,3800,g*.55)
    for t in np.arange(a,b-.3,.07):scream(t,g*R.uniform(.2,.7),R.uniform(240,560),R.uniform(.3,.7))
cheer(A('ch',.25),A('ci',.15),.09);groan(A('ci',.0),.3,.6);groan(A('ci',.50),.6,.7);boom(A('ci',.55),.8,34,2.4);whoosh(A('ci',.45),.7,.5,80,900)
stretch(A('cj',.2),4.1,.12,60,240);stretch(A('cj',2.),2.35,.14,120,900);[tick(A('cj',1.3+.17*i),.07) for i in range(18)];boom(A('cj',1.5),.3,40,3);boom(A('cj',2.6),.35,40,3);boom(A('cj',3.5),.42,38,3);hit(A('cj',4.42),1.1,40);whoosh(A('cj',4.42),.8,.6,200,5200)
whoosh(A('ck',.0),.4,.5,150,3000);hit(A('ck',.40),1.2,42);whoosh(A('ck',.42),.75,.8,300,6000);whoosh(A('cl',.0),.34,.9,400,6500);hit(A('cl',.34),1.5,30);boom(A('cl',.36),1.1,24,1.3);boom(A('cm',.1),1.2,26,1.1);whoosh(A('cm',.1),1.3,.6,70,1400);glass(A('cm',.5),.5)
[boom(A('cn',.2+.21*i),.16*(.9**i),90,10) for i in range(8)];[tick(A('cn',.1+.13*i),.08) for i in range(12)];bed(A('cn'),A('co'),200,1600,.02);cheer(A('co',.2),END,.13)
# music: driving, drops out for the calm, everything back for the last punch
MI=[[33,45,48,52],[29,41,45,48],[36,43,48,52],[31,43,47,50]];song(0,A('c8'),MI,152,(0,2,1,2,3,2,1,2),.06,mar,.18,.16);pad(0,A('c8'),[n(x) for x in(33,45,52)],.05);pad(A('c8'),A('cc'),[n(x) for x in(33,40,45)],.05)
song(A('cc',.42),A('ch'),[[x+3 for x in q] for q in MI],160,(0,2,1,2,3,2,1,3),.07,mar,.22,.20);pad(A('cj'),A('cj',4.4),[n(x) for x in(33,45,48,52)],.08);song(A('cj',4.42),A('cl',.34),MI,168,(0,2,1,2,3,2,1,3),.07,mar,.22,.20)
pad(A('cm',.4),A('co'),[n(x) for x in(41,48,53,57)],.07);song(A('co',.1),END,[[41,53,57,60],[43,55,59,62]],152,(0,2,1,2,3,2,1,3),.07,mar,.20,.18);pad(A('co'),END,[n(x) for x in(41,48,53,57,60)],.07)
VO=[(A('c1',.12),'nar',.16,2.24),(A('c3',-.25),'nar',3.50,5.52),(A('c7',.25),'nar',6.78,7.82),(A('c8',.55),'nar',8.78,9.50),(A('cb',.12),'inky',.06,.90),(A('cb',1.20),'inky',2.46,3.20),(A('cj',.10),'nar',10.84,12.60),(A('cj',1.72),'nar',12.94,14.78),(A('cj',3.42),'nar',15.31,16.0),(A('cj',4.22),'nar',17.02,18.16)]
vo=np.zeros(N);W={}
for t,f,s,e in VO:
    if f not in W:W[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo3/{f}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    a=W[f][int(s*sr):int(e*sr)].astype(float).copy();k=int(.012*sr);a[:k]*=np.linspace(0,1,k);a[-k*3:]*=np.linspace(1,0,k*3);a*=.135/np.sqrt((a[np.abs(a)>.02]**2).mean());p=int(t*sr);a=a[:N-p];vo[p:p+len(a)]+=a
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');duck=1/(1+e*22);q=np.ones(N);i,j=int(A('cl',.02)*sr),int(A('cl',.33)*sr);q[i:j]=.25
m=vo*1.75+(fx[:N]*.50*(.30+.70*duck)+mu[:N]*.62*duck)*q;m=np.tanh(m*1.15)/1.05;k=int(.3*sr);m[-k:]*=np.linspace(1,0,k);w=wave.open('fight.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(m,-1,1)*32000).astype('<i2').tobytes());w.close();print('sound',round(c,2),{k:round(v,2) for k,v in T0.items()})
