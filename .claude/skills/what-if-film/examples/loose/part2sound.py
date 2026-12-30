"""Sound for part two: Lantern Lane, the toilet, the corridor and the zoo.  Writes part2.wav"""
import re,ast
cs=open('chasesound.py').read();f2=open('part2.py').read()
DU_=eval('dict('+re.search(r'DU\.update\((.*?)\)\nSETS',f2,re.S).group(1).replace('\n','')+')');O_=re.search(r"^ORDER='(.*?)'",f2,re.M).group(1).split()
i=cs.index("DU=eval(");j=cs.index("\nh=h.replace");k=cs.index("# --- nobody")
exec(compile(cs[:i]+"DU=DU_;O=O_;T0={};c=0\nfor k in O:T0[k]=c;c+=round(DU[k]*30)/30"+cs[j:k],'head','exec'))
def siren(a,b,g):s_=b-a;u=B(s_);add(np.sin(2*np.pi*np.cumsum(620+190*np.sin(2*np.pi*.42*u))/sr)*np.minimum(1,np.minimum(u*2,(s_-u)*2)),a,g)
def snip(t,g):[(bell(t+d,q,g*.5,16),tick(t+d,g*1.6)) for d,q in((0,3100),(.012,4300))];b=B(.16);add(nm(flt(nz(.16)[:len(b)],2600,9000))*np.exp(-((b-.06)/.03)**2),t-.06,g*1.5)
def zipr(t,d,g,up=1):
    b=B(d);f=(300+900*b/d) if up else (1200-900*b/d);add(nm(flt(nz(d)[:len(b)],1800,8500)*(.35+.65*(np.sin(2*np.pi*np.cumsum(f*.12)/sr)>0)))*np.minimum(1,b*60)*np.minimum(1,(d-b)*60),t,g)
def quack(t,g,f0=520,d=.16):b=B(d);p=2*np.pi*np.cumsum(f0*(1.15-.35*b/d))/sr;add(sum(np.sin(p*q)*(1.2 if q in(3,4,5) else .5)/q**.5 for q in range(1,9))*np.sin(np.pi*b/d)**.6,t,g*.16)
def honk(t,g,f0=330):quack(t,g,f0,.22);quack(t+.26,g*.7,f0*.92,.16)
def knock(t,g):boom(t,g,170,28);tick(t,g*.7)
def water(a,b,g):bed(a,b,300,3000,g,.3,.7,.4);bed(a,b,90,300,g*.6,.3,.3,.4)
def mbox(at,m,g):b=B(1.3);add(sum(np.sin(2*np.pi*n(m)*q*b)*np.exp(-b*(3.2+q*2))*w for q,w in((1,1),(3.01,.35),(5.4,.15))),at,g,mu)
# ================= Lantern Lane
fallw(0,A('a1',.54),.07);whoosh(0,.55,.45,300,5000);hit(A('a1',.55),1.1,44);splash(A('a1',.56),.5);boing(A('a1',.93),.12,170);boing(A('a1',1.27),.08,210);[tick(A('a1',.6+.07*q),.08) for q in range(5)]
bed(A('a1',.4),E_('ag'),180,900,.013,.4,.3);[bell(A('a1',1.15+.83*q+R.uniform(-.1,.1)),R.choice([1244,1480,1661,1865]),.012,2.6) for q in range(int((A('ah')-A('a1',1.15))/.83))]
[stretch(A('a2',x),.05,.55,130+20*q,80) for q,x in enumerate((.35,1.75,2.7))]   # the houses lean in
LN=(69,72,76,74,72,69,67,64,65,69,72,76,77,76,72,69)
[mbox(A('a1',1.2+.33*q),LN[q%16]+12*0,.045) for q in range(int((A('a3')-A('a1',1.2))/.33))];pad(A('a1',.6),A('a3',.1),[n(x) for x in(45,52,57,60)],.055,.4)
mob(A('a3'),E_('a4')-.2,.085);run_(A('a3'),A('a4',.3),.085,.15);hit(A('a3'),.55,50);[taiko(A('a3',.36*q),.42,56) for q in range(6)];pad(A('a3'),A('a4',.8),[n(x) for x in(33,39,40)],.09,.2)
whoosh(A('a4',.24),.28,.5,200,4200);hit(A('a4',.50),.7,60);whoosh(A('a4',.62),.35,.6,3000,160);boom(A('a4',.95),.45,38,4)
[step(A('a5',x),.16) for x in(.35,.72,1.08,1.42)];snip(A('a5',1.60),.14);snip(A('a5',1.98),.20);pad(A('a5'),E_('a6'),[n(x) for x in(28,35,40,41)],.085,.4);[bell(A('a5',x),q,.028,2.2) for x,q in((.1,311),(1.6,466),(2.4,440))]
beat(A('a6',.1),.35);beat(A('a6',1.1),.35);zipr(A('a6',1.95),.50,.13);[bell(A('a6',2.36+.045*q),2400+330*q,.022,13) for q in range(9)];stretch(A('a6',2.0),.05,.6,240,420);rise(A('a6',2.6),E_('a6'),.05,80,240)
[mbox(A('a5',.2+.44*q),m,.035) for q,m in enumerate((69,68,69,64,63,64,57,56,57,64,63,60,59,57,56))]
bed(A('a7'),A('a9',.4),60,420,.075);bed(A('a7'),A('a9',.4),500,2400,.022,.4,.3);pad(A('a7'),A('a9',.4),[n(x) for x in(33,40,41)],.06,.5);beat(A('a7',1.75),.4);beat(A('a8',.35),.45);beat(A('a8',1.0),.5);drip(A('a8',.62),.12);[tick(A('a8',.9+.05*q),.03) for q in range(4)]
snip(A('a9',.05),.12);zipr(A('a9',.42),.34,.42);hit(A('a9',.46),1.05,40);[bell(A('a9',.46),q,.11,2.4) for q in(233,247,330,349)];snip(A('a9',1.0),.34);rise(A('a9',.7),E_('a9'),.10,200,900)
hit(A('aa',.02),.8,62);[yell(A('aa',R.uniform(0,.12)),.30*R.uniform(.5,1),R.uniform(180,820),R.uniform(.5,1.),.35) for _ in range(20)];mob(A('aa',.35),A('aa',2.3),.055,.12,200,700);run_(A('aa',.25),A('aa',2.2),.075,.15);whoosh(A('aa',.12),.7,.4,300,3600)
snip(A('ab',.86),.14);beat(A('ab',.1),.2);boing(A('ab',.9),.03,260)
[mbox(A('ac',.1+.36*q),m,.045) for q,m in enumerate((64,69,72,71,_,67,64) ) if m]
[tick(A('ap',.02+.028*q),.13) for q in range(36)];[whoosh(A('ap',.05+.17*q),.16,.16,700,6500) for q in range(6)];[snip(A('ap',x),.09) for x in(.28,.66,.94)];[bell(A('ap',1.05+.06*q),n(m),.07,4) for q,m in enumerate((81,85,88,93))];boom(A('ap',1.05),.3,90,10);[boing(A('ap',1.32+.24*q),.045,300+30*q) for q in range(4)]
pad(A('ac'),E_('ae'),[n(x) for x in(45,52,57,61)],.045,.5);[mbox(A('ad',.1+.52*q),m,.05) for q,m in enumerate((76,73,69,71,73,76,81,78,76,73,71,69))];stretch(A('ad',.25),.05,.22,400,620);tick(A('ad',.5),.10)
# torches
hit(A('af',.02),.6,52);crowd(A('af'),A('ag',1.4),.05);[step(A('af',.09*q),.16) for q in range(30)];[taiko(A('af',.44*q),.40,54) for q in range(9)];snip(A('af',.95),.18);pad(A('af'),A('ah'),[n(x) for x in(33,40,41)],.075,.3);siren(A('af'),E_('af'),.010)
[(stretch(A('ag',x),.11,.7,70,125),boom(A('ag',x+.1),.32,40,4)) for x in(.05,.80,1.55)];[tick(A('ag',.2+.21*q),.10) for q in range(11)];bell(A('ag',2.2),117,.12,1.4);[bell(A('ag',x),1900,.015,4) for x in(.5,1.3,2.4)]
u=B(1.5);add(nm(flt(nz(1.5)[:len(u)],160,2600))*(u/1.5)**1.6*np.minimum(1,(1.5-u)*24),A('ah',1.28),.62);rise(A('ah',1.4),A('ah',2.78),.14,60,520);[whoosh(A('ah',1.45+.14*q),.3,.16+.02*q,600,5200) for q in range(9)];[tick(A('ah',1.6+.045*q),.10) for q in range(26)];boom(A('ah',2.80),.9,34,2.6)
# ================= dark
bed(A('ah',2.9),E_('al'),50,170,.035);[beat(A('ai',.1+.62*q),.34) for q in range(5)];[drip(A('ai',x),.07) for x in(.7,2.0)];[tick(A('ai',.3+.031*q+.6*(q//12)),.035) for q in range(60)];[tick(A('ai',x),.22) for x in(1.35,1.45,1.55,2.2)];yell(A('ai',3.05),.05,300,.3)
[tick(A('aj',x),.24) for x in(.22,.34)];u=B(.5);add(nm(flt(nz(.5)[:len(u)],120,1800))*np.exp(-u*6)*np.minimum(1,u*50),A('aj',.52),.5);hit(A('aj',.54),1.0,40);[bell(A('aj',.54),q,.10,1.8) for q in(147,208,311)];bed(A('aj',.55),E_('am'),200,1200,.015,.3)
[yell(A('ak',R.uniform(-.02,.10)),.30*R.uniform(.5,1),R.uniform(180,860),R.uniform(.3,.55),.3) for _ in range(20)];mob(A('ak',.1),A('ak',.45),.06,.10,200,760);mob(A('ak',.45),A('ak',2.6),.020,.16,200,760);run_(A('ak'),A('ak',2.6),.12,.05);[taiko(A('ak',.27*q),.24,58) for q in range(10)];[boom(A('ak',.4+.8*q),.22,42,5) for q in range(3)];crack(A('ak',1.0),.10,20,.3)
siren(A('al'),E_('al'),.010);[stretch(A('al',2.05),.09,.6,60,110)];boom(A('al',2.40),.75,36,3);[tick(A('al',2.42+.06*q),.10) for q in range(6)];SAD=((69,.1),(72,.6),(76,1.1),(74,1.9),(72,2.4),(67,2.9),(69,3.6))
[mbox(A('al',t),m,.06) for m,t in SAD];pad(A('al'),A('am',.2),[n(x) for x in(41,48,53,57)],.075,.6);[mbox(A('am',.1+.42*q),m,.06) for q,m in enumerate((64,69,71,72,76,_,72)) if m];pad(A('am'),A('b1',.1),[n(x) for x in(45,52,57,60)],.07,.5);tick(A('am',1.02),.16);bell(A('am',1.02),1568,.04,4);bed(A('am'),E_('am'),1200,4200,.010,.05)
# ================= a public toilet
u=B(4.9);add(np.sin(2*np.pi*100*u)*.5+np.sin(2*np.pi*200*u)*.3+np.sign(np.sin(2*np.pi*100*u))*.08,A('b1'),.020);[drip(A('b1',.25+.71*q),.12) for q in range(7)]
hit(A('b1',.62),1.15,58);crack(A('b1',.63),.30,18,.2);boom(A('b1',.86),.35,110,12);[step(A('b1',.8+.16*q),.20) for q in range(9)];crowd(A('b1',.7),E_('b1'),.02);siren(A('b1'),E_('b2'),.008);pad(A('b1',.6),E_('b2'),[n(x) for x in(33,36,42)],.07,.3)
[knock(A('b2',x),.40) for x in(.35,.55,.75,1.30,1.45,1.60)];beat(A('b2',1.0),.4)
[bell(A('b3',.0),q,.02,3) for q in(523,554)];[slosh(A('b3',.05+.05*q),.10) for q in range(4)];splash(A('b3',.22),.65);boom(A('b3',.22),.4,80,8);bell(A('b3',.3),392,.07,2.4);bell(A('b3',.3),415,.05,2.4);[drip(A('b3',.7+.19*q),.08) for q in range(6)]
u=B(1.5);sw=np.sin(2*np.pi*np.cumsum(5+9*u)/sr);add(nm(flt(nz(1.5)[:len(u)],140,2400))*(.55+.45*sw)*np.minimum(1,u*14)*np.minimum(1,(1.5-u)*7),A('b4',-.05),.62);yell(A('b4',.05),.26,430,1.1,-.35);[boom(A('b4',.75+.13*q),.3,140-14*q,18) for q in range(4)];fallw(A('b4',.4),A('b5',.93),.05)
# ================= between doors
water(A('b5'),E_('bc'),.030);[drip(A('b5',.3+.53*q+R.uniform(-.1,.1)),R.uniform(.04,.09)) for q in range(int((E_('bc')-A('b5'))/.53))];splash(A('b5',.95),.75);boom(A('b5',.95),.4,70,7);DR=(81,_,76,_,79,_,74,_,77,_,72,_,76,_,_,_)
[mbox(A('b5',1.1+.31*q),DR[q%16]-(12 if q%32>15 else 0),.032) for q in range(int((A('bb')-A('b5',1.1))/.31)) if DR[q%16]];[pad(A('b5',1.0+3.1*q),min(A('bb',.1),A('b5',1.0+3.1*q+3.3)),[n(x) for x in ch],.050,.5) for q,ch in enumerate(((45,52,57,64),(41,48,57,60),(38,50,57,65),(40,47,56,62),(45,52,57,64),(41,48,57,60)))]
[slosh(A('b6',.1+.36*q),.08) for q in range(8)];quack(A('b5',2.0),.35,560);quack(A('b6',1.5),.30,610);quack(A('b7',.36),.8,540);quack(A('b7',2.0),.35,600);[whoosh(A('b8',.95+.045*q),.12,.06,900,5000) for q in range(13)];[quack(A('b8',2.10+R.uniform(-.02,.02)),.35,R.uniform(480,640),.2) for _ in range(5)]
stretch(A('b9',.4),.04,.5,300,520);bell(A('b9',1.02),466,.12,3);bell(A('b9',1.02),494,.10,3);boom(A('b9',1.02),.4,60,7);slosh(A('b9',1.12),.35)
rise(A('ba',1.5),A('ba',2.5),.05,120,300);bell(A('ba',2.1),208,.09,1.6);bell(A('ba',2.1),220,.07,1.6);beat(A('ba',2.6),.4)
fallw(A('bb',.12),A('bb',.62),.09);[yell(A('bb',.16+.14*q),.22,260+70*q,.5,-.3) for q in(0,1)];[(splash(A('bb',x),.7),boom(A('bb',x),.45,64,7)) for x in(.62,.80)];[taiko(A('bb',x),.5,54) for x in(.62,.80,1.3,1.6)];crowd(A('bb',1.),E_('bb'),.02)
boom(A('bc',.62),.6,90,9);whoosh(A('bc',.60),.3,.45,300,4000);stretch(A('bc',.55),.10,.25,160,320);[yell(A('bc',.80+.06*q),.28,340+90*q,.9,-.5) for q in(0,1)];fallw(A('bc',.80),A('bd',.15),.07);quack(A('bc',1.5),.3)
# ================= the zoo
bed(A('bd'),END,2400,5200,.012,.2,.3);boom(A('bd',.30),.55,95,10);[step(A('bd',.36+.09*q),.18) for q in range(7)];[whoosh(A('bd',.86+.18*q),.35,.35,1200,6500) for q in(0,1)];[boing(A('bd',.92+.18*q),.13,190+40*q) for q in(0,1)];[(boom(A('bd',1.28+.18*q),.55,70,8),step(A('bd',1.28+.18*q),.5)) for q in(0,1)]
[honk(A('bd',1.62+.055*q),R.uniform(.12,.35),R.uniform(280,430)) for q in range(9)];honk(A('bd',3.35),.8,300);[step(A('bd',2.6+.13*q),.05) for q in range(10)];[mbox(A('bd',1.7+.30*q),m,.055) for q,m in enumerate((72,76,79,_,77,74,71,_,72)) if m];taiko(A('bd',3.35),.4,50);pad(A('bd',.2),END,[n(x) for x in(45,52,57,60)],.045,.4)
# never a hole: one low bed runs from the first frame to the last
bed(0,END,70,320,.030,.3,.4);pad(A('aa'),A('ad'),[n(x) for x in(40,45,52)],.05,.5);pad(A('ah'),A('al',.2),[n(x) for x in(28,35,40)],.07,.3)
VO=[(A('a2',.20),'nar4',0,1.73),(A('a2',1.95),'nar4',2.88,4.29),(A('a5',.75),'nar4',5.84,7.76),(A('a6',.15),'nar4',8.53,10.36),(A('a6',2.20),'nar4',10.72,11.95),(A('a7',.16),'slit2',.24,1.68),(A('aa',.75),'nar4',13.12,14.59),(A('ab',.38),'slit2',3.28,3.86),(A('ac',.30),'nar4',15.68,16.67),(A('ap',.35),'nar4',17.44,19.52),(A('ad',.58),'inky3',.32,1.76),(A('ae',.28),'slit2',5.76,7.60),(A('ag',1.70),'nar4',20.76,22.10),(A('ah',.15),'nar4',22.80,24.03),(A('ai',.45),'nar4',25.20,27.87),(A('ak',.40),'nar4',28.96,31.10),(A('al',.30),'nar4',32.0,33.63),(A('al',2.35),'nar4',34.72,36.72),(A('am',.35),'nar4',37.84,40.30),
(A('b1',.95),'nar5',0,2.72),(A('b3',.68),'three',.16,1.44),(A('b5',1.25),'nar5',4.72,6.99),(A('b6',.40),'nar5',8.32,10.35),(A('b7',.24),'inky3',3.44,5.20),(A('b8',.40),'three',2.78,4.60),(A('b9',1.56),'three',5.92,7.0),(A('ba',.40),'three',8.08,10.16),(A('bd',.45),'nar5',11.84,13.44)]
_C={}
def snug(t,f_,a,b):   # widen each cut until it really starts and ends in silence
    if f_ not in _C:_C[f_]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo6/{f_}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    x=_C[f_];q=lambda s:float(np.sqrt((x[max(0,int(s*16000)):int(s*16000)+240]**2).mean()+1e-12));a0,b0=a,b
    while a>.01 and a0-a<.34 and (q(a)>.004 or q(a-.03)>.004):a-=.01
    while b-b0<.34 and b<len(x)/16000-.02 and (q(b)>.006 or q(b+.03)>.006):b+=.01
    a=max(0,a-.015);return (max(0.,t-(a0-a)),f_,a,b+.01)
VO=[snug(*q) for q in VO];_e=-9
for t,f_,a_,b_ in sorted(VO):
    if t<_e-.02:print('OVERLAP',f_,a_,round(_e-t,2))
    _e=t+b_-a_
def level(a):   # ride the fader: the end of the line is as loud as the start
    w=int(.11*sr);e=np.sqrt(np.convolve(a*a,np.ones(w)/w,'same'))+1e-6;pk=np.percentile(e,92);g=np.clip(pk/e,1,7.5)**.88;g=np.where(e<pk*.035,np.minimum(g,1.5),g);k=int(.05*sr);g=np.convolve(g,np.ones(k)/k,'same');return a*g
vo=np.zeros(N);W={};LV=[]
for t,f_,s_,e_ in VO:
    if f_ not in W:W[f_]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo6/{f_}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    a=W[f_][int(s_*sr):int(e_*sr)].astype(float).copy();k=int(.012*sr);a[:k]*=np.linspace(0,1,k);a[-k*3:]*=np.linspace(1,0,k*3);a=level(a);a*=.135/np.sqrt((a[np.abs(a)>.02]**2).mean());p=int(t*sr);a=a[:N-p];vo[p:p+len(a)]+=a
    q=len(a)//4;LV.append((f_,round(s_,1),round(20*np.log10(np.sqrt((a[:q]**2).mean())/np.sqrt((a[-q:]**2).mean()+1e-9)),1)))
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');duck=np.convolve(np.pad(1/(1+e*7),(2205,2205),'edge'),np.ones(4410)/4410,'same')[2205:-2205][:N]
m=vo*1.8+fx[:N]*.46*(.50+.50*duck)+mu[:N]*.95*(.55+.45*duck);m=np.tanh(m*1.15)/1.05;k=int(.35*sr);m[-k:]*=np.linspace(1,0,k)
import wave;w=wave.open('part2.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(m,-1,1)*32000).astype('<i2').tobytes());w.close()
q=int(.25*sr);L=[20*np.log10(np.sqrt((m[z:z+q]**2).mean())+1e-6) for z in range(0,len(m)-q,q)];print('sound',round(c,2),'frames',round(c*30),'peak',round(float(np.abs(m).max()),2),'quietest',round(min(L[:-2]),1),'at',round(int(np.argmin(L[:-2]))*.25,2));print('start-end level',[z for z in LV if abs(z[2])>6])
R_=(vo**2);print('voice over the rest',[(f_,round(s_,1),round(10*np.log10((R_[int(t*sr):int((t+e_-s_)*sr)]*3.24).mean()/(((fx[int(t*sr):int((t+e_-s_)*sr)]*.46*(.5+.5*duck[int(t*sr):int((t+e_-s_)*sr)])+mu[int(t*sr):int((t+e_-s_)*sr)]*.95*(.55+.45*duck[int(t*sr):int((t+e_-s_)*sr)]))**2).mean()+1e-9)),1)) for t,f_,s_,e_ in VO])
