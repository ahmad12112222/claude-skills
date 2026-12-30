"""Voice, effects and music for the test scene."""
import os,sys,math,wave,re,subprocess,numpy as np
L='/tmp/claude-0/s/438989015424/scratchpad/lie';sys.path.insert(0,os.getcwd());import timing as TL
sr=44100;END=30.4;N=int(sr*END);r=np.random.default_rng(3);fx=np.zeros(N);mu=np.zeros(N);src=open(L+'/../jump/sound.py').read();exec(src[src.index('def flt'):src.index('# A up through')])
s2=open(L+'/sound.py').read();exec('\n'.join(re.findall(r'^(?:def .*(?:\n[ \t]+.*)*|_=None.*|MN=.*)',s2,re.M)))
A=lambda k,d=0.:TL.START[k]+d;Z=lambda k:TL.START[k]+TL.DUR[k]
M_=lambda k:[n(x) for x in k]
# school
bed(0,A('b1'),200,2600,.010);school(0,A('a4'),.03)
[step(.05+i*.2,.22) for i in range(3)];boom(.60,.34,90,14);clap(.61,.7);whoosh(.66,.5,.22,400,3800);whoosh(A('a2'),.22,.3,500,5000);glass(A('a2',.20),.75);boom(A('a2',.20),.42,70,7);[tick(A('a2',.5+.07*i),.05) for i in range(6)]
stretch(A('a3',.03),.12,.25,300,800);whoosh(A('a3',.42),.18,.14,600,3000);[step(A('a4',.05+.29*i),.24) for i in range(2)];whoosh(A('a4',.5),.2,.22,500,3500);whoosh(A('a4',1.08),.18,.2,500,3500);boom(A('a4',.62),.16,80,12)
whoosh(A('a5',.1),.35,.08,300,1500);drip(A('a5',.4),.07);[scribble(A('a6',x),A('a6',x+.1),.10) for x in(.08,.32,.5)];[whoosh(A('a7',x),.14,.12,700,3000) for x in(.06,.22,.38)];groan(A('a8',.1),.05,.5);stretch(A('a9',.32),.22,.35,180,760);pop(A('a9',.34),.26);boom(A('a9',.36),.2,70,9)
# night street
bed(A('b1'),A('c1'),900,7000,.030);[drip(r.uniform(A('b1'),A('c1')),.02) for _ in range(40)]
b=B(1.3);add(nm(flt(nz(1.3),60,700)*(.6+.4*np.sin(2*np.pi*(38+50*b)*b)))*np.minimum(1,b/.4)*np.exp(-np.maximum(0,b-.8)*6),A('b1'),.24)
sk=B(.62);f=1250-420*sk/.62+40*np.sin(sk*170);add(nm(np.sin(2*np.pi*np.cumsum(f)/sr)*.5+np.sin(2*np.pi*np.cumsum(f*1.51)/sr)*.3+flt(nz(.62),900,4000)*.8)*np.sin(np.pi*sk/.62)**.5,A('b1',.30),.13);whoosh(A('b1',.55),.6,.24,700,6000);sk=B(.32);add(nm(np.sin(2*np.pi*np.cumsum(1400-900*sk)/sr)+flt(nz(.32),900,4000))*np.sin(np.pi*sk/.32),A('b2',.02),.12);whoosh(A('b2',.05),.45,.22,700,6000);boom(A('b2',.34),.24,60,8)
boom(A('b3',.02),.2,110,16);clap(A('b3',.03),.5);[step(A('b3',.12+.25*i),.26) for i in range(3)];whoosh(A('b3',.45),.4,.12,300,1800);whoosh(A('b4'),.22,.12,500,2600);whoosh(A('b5',.1),.2,.10,500,2600);[whoosh(A('b6',x),.18,.12,500,3000) for x in(.2,.56,.93,1.38)];whoosh(A('b8',0),.25,.16,400,3000)
# giant
stretch(A('c1',.10),.3,.9,70,420);boom(A('c1',.16),.75,34,2.6);crack(A('c1',.16),.10,40,.5,(200,2400));air(A('c1',.1),Z('c1'),.12);crowd(A('c1',.5),Z('c1'),.10,1);bed(A('c2'),Z('c2'),200,1400,.04);whoosh(A('c2',.1),.7,.10,80,600);whoosh(A('c2',.7),.7,.10,80,600)
whoosh(A('c3',0),.3,.35,80,900);giantstep(A('c3',.24),.95);crack(A('c3',.26),.22,60,.6,(300,4200));[boom(A('c3',.5+.12*i),.12,90,14) for i in range(5)];crowd(A('c4'),Z('c4'),.16,1);[step(A('c4',.07*i),.13) for i in range(18)];boom(A('c4',.1),.2,40,3);bed(A('c5'),Z('c5'),80,500,.03)
[glass(A('c6',.06+.055*i),.42) for i in range(len(TL.WINS))];boom(A('c6',.05),.5,45,4);[tick(A('c6',.5+.05*i),.05) for i in range(14)];whoosh(A('c7',.03),.25,.2,200,1500);clap(A('c7',.40),.5);[drip(A('c7',.7+.2*i),.04) for i in range(3)];groan(A('c8',.2),.04,.7)
# music
song(0,1.33,MJ,132,(0,1,2,3),.045,mar,.07,.08);song(A('a3'),A('a5'),[[57,60,64],[56,59,64]],132,(0,_,2,_,1,_,2,_),.05,mar,.05,.07);pad(A('a5'),A('a9'),M_((45,52,57)),.05);song(A('a9',.36),Z('a9'),MJ,132,(0,2,4,3),.05,mar,.07,.08)
song(A('b1'),A('b4'),MN,120,(0,_,2,0,_,1,2,_),.036,mar,.10,.10);song(A('b4'),A('c1'),[[50,53,57],[49,53,56]],120,(0,_,_,1,_,_,2,_),.040,mar,.05,.10);pad(A('b3'),A('c1'),M_((38,45,53)),.06)
pad(A('c1'),END,M_((33,45,52,57)),.09);song(A('c1',.16),A('c5'),MN,140,(0,2,1,2,0,2,1,3),.036,mar,.13,.12);song(A('c6',.05),A('c8'),[[57,60,64],[53,57,60]],140,(0,2,1,2,0,2,1,3),.034,mar,.12,.12)
vo=np.zeros(N);W={}
for t,f,i in TL.VO:
    if f not in W:W[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{L}/vo/{f}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    s,e=TL.PH[f][i][1:3];s=max(0,s-.03);a=W[f][int(s*sr):int((e+.05)*sr)].astype(float).copy();k=int(.012*sr);a[:k]*=np.linspace(0,1,k);a[-k*3:]*=np.linspace(1,0,k*3);a*=.115/np.sqrt((a[np.abs(a)>.02]**2).mean());p=int(t*sr);a=a[:N-p];vo[p:p+len(a)]+=a
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');duck=1/(1+e*13);m=vo*1.55+fx[:N]*.62*(.45+.55*duck)+mu[:N]*.75*duck;m=np.tanh(m*1.15)/1.05;m[-int(.12*sr):]*=np.linspace(1,0,int(.12*sr));w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(m,-1,1)*32000).astype('<i2').tobytes());w.close();print('sound',round(np.abs(m).max(),2))
