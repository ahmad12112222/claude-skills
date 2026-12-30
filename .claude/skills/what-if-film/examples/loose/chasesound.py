import re
s=open('sound3.py').read();h=s[:s.index('# school')];f=open('chase.py').read()
DU=eval(re.search(r'DU=(dict\(.*?\))',f).group(1));O=re.search(r"^ORDER='(.*?)'",f,re.M).group(1).split();T0={};c=0
for k in O:T0[k]=c;c+=round(DU[k]*30)/30
h=h.replace("import timing as TL","");exec(h.split('\nA=lambda')[0].replace('END=30.4',f'END={c+.05}'))
A=lambda k,d=0.:T0[k]+d;_=None;R=np.random.default_rng(8);E_=lambda k:T0[k]+DU[k]
def hit(t,g,fq=46):boom(t,g,fq,4);boom(t,g*.6,fq*2.2,9);crack(t,g*.35,26,.35,(500,5200))
def yell(t,g,f0,d=.8,up=0):
    m=int(d*sr);u=np.arange(m)/sr;p=np.cumsum(f0*(1+.22*np.exp(-u*3)-.18*u/d+up*u/d+.02*np.sin(u*38)))/sr*2*np.pi;w=sum(np.sin(p*q)/q**.9*(1. if q in(2,3,4) else .5) for q in range(1,8))*np.minimum(1,u*18)*np.exp(-np.maximum(0,u-d*.6)*9);add(w,t,g*.22)
def mob(a,b,g,ev=.11,lo=130,hi=420):   # many people shouting at once
    crowd(a,b,g*1.1,1)
    for t in np.arange(a,b-.2,ev):yell(t+R.uniform(0,.08),g*R.uniform(.3,.9),R.uniform(lo,hi),R.uniform(.25,.6),R.uniform(-.1,.3))
def buzz(t,g,n_=2):
    for i in range(n_):b=B(.20);add((np.sign(np.sin(2*np.pi*168*b))*.5+np.sin(2*np.pi*84*b))*np.sin(np.pi*b/.2)**.4,t+i*.27,g*.5)
def boing(t,g,f0=170):b=B(.42);add(np.sin(2*np.pi*np.cumsum(f0*(1+1.3*b/.42)*(1+.16*np.sin(2*np.pi*22*b)*np.exp(-b*5)))/sr)*np.exp(-b*7)*np.minimum(1,b*300),t,g)
def slosh(t,g):b=B(.26);add(nm(flt(nz(.26),700,6500)*np.exp(-b*17)*np.minimum(1,b*300)),t,g*.5);step(t,g*.8)
def run_(a,b,rate,g):
    t=a
    while t<b:slosh(t,g*R.uniform(.7,1.1));t+=rate*R.uniform(.92,1.08)
def horn(t,d,g):b=B(d);add((np.sign(np.sin(2*np.pi*415*b))+np.sign(np.sin(2*np.pi*523*b)))*np.minimum(1,np.minimum(b/.01,(d-b)/.03)).clip(0)*.4,t,g)
def screech(t,d,g):b=B(d);f_=1500+300*np.sin(b*30)-500*b/d;add((np.sin(2*np.pi*np.cumsum(f_)/sr)+.5*np.sin(2*np.pi*np.cumsum(f_*1.51)/sr)+nm(flt(nz(d)[:len(b)],1200,5000))*.8)*np.sin(np.pi*np.minimum(1,b/d))**.5,t,g)
def fallw(a,b,g):s_=b-a;b_=B(s_);add(np.sin(2*np.pi*np.cumsum(2100*(320/2100)**(b_/s_)*(1+.012*np.sin(b_*50)))/sr)*np.minimum(1,b_*12)*(.35+.65*b_/s_),a,g)
def koto(at,f,g):b=B(1.1);add(sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*b)*np.exp(-b*(4+k*2.4))/k for k in range(1,7))*np.minimum(1,b*900),at,g,mu)
def taiko(at,g,f_=62):b=B(.7);add(np.sin(2*np.pi*(f_*b+40*(1-np.exp(-b*22))/22))*np.exp(-b*6.5)+nm(flt(nz(.7),200,1400))*np.exp(-b*45)*.35,at,g,mu)
# --- nobody
def wet(a,b,g):bed(a,b,900,7000,g,.12,.6,.12);bed(a,b,120,600,g*.45,.2,.3,.12)
def rail(a,b,g):   # train wheels
    bed(a,b,45,260,g,.25,2.2,.10);x=a+.1
    while x<b-.1:
        for o in(0,.11):boom(x+o,g*1.1,92,16);tick(x+o,g*.5)
        x+=.62
wet(0,E_('m1'),.055);rail(A('m2'),E_('m3'),.09);wet(A('m7'),E_('mi'),.028);wet(A('mm'),END,.045);bed(A('m4'),E_('m4'),300,2400,.03);bed(A('m5'),E_('m5'),50,220,.10);bed(A('m6'),E_('m6'),120,900,.03)
[whoosh(T0[k]-.13,.28,.38,300,4200) for k in('m4','m5','m6','m7','m8')];crowd(0,A('m2',.2),.02);run_(.1,A('m2'),.44,.13);[step(A('m1',.2+.61*i),.07) for i in range(6)]
[koto(A('m1',.05+t),n(m),.075) for t,m in((0,69),(.62,72),(1.24,76),(1.86,77),(2.48,76),(3.1,72))];pad(0,A('m2',.1),[n(x) for x in(45,52,57)],.045)
# --- every phone
[buzz(A('m2',.03+.055*i),.13*(1-.05*i),2) for i in range(8)];[bell(A('m2',.08+.09*i),1760*(1.12**(i%3)),.05,14) for i in range(5)];pad(A('m2',.3),E_('m2'),[n(x) for x in(33,40,41)],.075,.3);[taiko(A('m2',x),.30,54) for x in(1.62,1.97,2.32,2.67,2.88)]
rise(A('m2',1.6),E_('m2'),.10,70,300);[tick(A('m3',.55+.2*i),.05) for i in range(3)];drip(A('m3',.30),.10);drip(A('m3',1.2),.08);bed(A('m3'),E_('m3'),200,900,.012)
# --- the whole street
mob(A('m4'),A('m7'),.10);mob(A('m7'),A('m8'),.075);mob(A('m8'),E_('m8'),.035);run_(A('m4'),A('m7'),.085,.17);run_(A('m7'),A('m8'),.09,.10);run_(A('m8'),A('m8',.68),.16,.30)
hit(A('m4',.0),.7,50);whoosh(A('m4',0),.5,.5,150,3000)
screech(A('m5',.12),.55,.16);horn(A('m5',.05),.34,.13);horn(A('m5',.80),.5,.11);whoosh(A('m5',.35),.4,.5,120,1800);boom(A('m5',.64),.5,70,7);whoosh(A('m5',.62),.5,.5,300,4000);step(A('m5',1.14),.5);boom(A('m5',.98),.25,90,9)
[tick(A('m6',.04+.045*i),.10) for i in range(34)];whoosh(A('m6',.25),.6,.45,200,3600);boing(A('m6',.60),.16,150);boom(A('m6',.60),.35,85,8)
whoosh(A('m7',.0),1.0,.35,90,1200);whoosh(A('m7',1.9),1.1,.35,120,2000)
# --- dead end
screech(A('m8',.66),.34,.12);splash(A('m8',.70),.22);boom(A('m8',.78),.3,70,6);[slosh(A('m9',.12+.21*i),.16) for i in range(9)];crowd(A('m9'),E_('ma'),.045);pad(A('m9'),A('mb',.6),[n(x) for x in(29,36,37)],.11,.3);[taiko(A('m9',.1+.62*i),.34,46) for i in range(5)];[tick(A('m9',.30+.13*i),.12) for i in range(5)]
whoosh(A('ma',.02),.3,.4,300,3000);[tick(A('ma',.02+.04*i),.10) for i in range(8)];boom(A('ma',.33),.45,80,8);bell(A('ma',1.12),620,.10,6)
beat(A('mb',.05),.5);beat(A('mb',.62),.5);fallw(A('mb',.40),A('mc',.11),.10);whoosh(A('mb',1.0),.75,.4,200,5000)
hit(A('mc',.12),1.35,36);splash(A('mc',.13),.8);boing(A('mc',.22),.22,120);boom(A('mc',.18),.6,28,2.2);crack(A('mc',.2),.10,16,.3)
# --- the umbrella
[boing(A('md',x),.12,q) for x,q in((.42,190),(1.05,210),(1.42,240),(2.72,200),(3.3,230))];drip(A('md',.14),.12);whoosh(A('me',.0),.3,.35,300,2600);boing(A('me',.04),.13,180);[drip(A('me',1.15+.5*i),.07) for i in range(3)]
[koto(A('md',.1+.30*i),n(m),.05) for i,m in enumerate((52,_,53,_,57,53,52,_,59,57,53,52)) if m];pad(A('md'),E_('me'),[n(x) for x in(33,40,45)],.045);[koto(A('me',.3+.42*i),n(m),.05) for i,m in enumerate((64,65,69,65,64,60,59))]
stretch(A('mf',.05),.13,.25,300,700);stretch(A('mg',.0),.14,.16,120,60);whoosh(A('mg',.12),.4,.6,150,3000);hit(A('mg',.30),.7,60);b_=B(1.15);add(nm(flt(nz(1.15),90,1900)[:len(b_)]*(.6+.4*np.sin(2*np.pi*27*b_)))*np.minimum(1,b_*18)*np.minimum(1,(1.15-b_)*8),A('mg',.18),.42)
hit(A('mh',.02),.6,70);[yell(A('mh',R.uniform(0,.12)),.30*R.uniform(.5,1),R.uniform(180,760),R.uniform(.5,.85),.3) for _ in range(18)];crack(A('mh',.3),.18,14,.12)
stretch(A('mi',.30),.18,.32,90,240);hit(A('mi',.62),1.1,44);splash(A('mi',.63),.5);whoosh(A('mi',.60),.72,.9,200,6500);rise(A('mi',.62),E_('mi'),.10,200,1400)
# --- flight
air(A('mj'),E_('ml'),.10,200,2200);whoosh(A('mj',.0),.9,.7,200,5000);[whoosh(A('mj',.9+.45*i),.4,.3,300,2600) for i in range(3)]
whoosh(A('mk',.2),.45,.7,200,5000);hit(A('mk',.62),1.0,58);add(nm(flt(nz(.6),900,7000)*np.exp(-B(.6)*6)),A('mk',.62),.55);crack(A('mk',.64),.45,40,.12,(700,4500));[whoosh(A('ml',.1+.33*i),.33,.32,300+90*(i%3),2400) for i in range(7)]
[boing(A('ml',.4+.66*i),.06,260+40*i) for i in range(3)]
bed(A('mm'),END,90,1100,.02);crowd(A('mm'),A('mm',1.6),.03);bell(A('mm',1.95),1560,.10,5);drip(A('mm',1.0),.05)
# --- music
IN_=[[57,58,64,69],[53,57,58,65],[50,57,58,62],[52,56,59,64]];FL=[[57,60,64,69],[53,57,60,65],[60,64,67,72],[55,59,62,67]]
def drive(a,b,CH,bpm,g):
    song(a,b,CH,bpm,(0,2,3,2,1,2,3,(1,3)),g,koto,.24,.22);e=30/bpm;x=a;i=0
    while x<b-.05:
        if i%8 in(0,3,6):taiko(x,.30,58)
        x+=e;i+=1
drive(A('m4'),A('m8',.70),IN_,176,.075);drive(A('mi',.62),A('mm',.0),FL,176,.085);pad(A('mj'),E_('ml'),[n(x) for x in(45,52,57,60)],.05)
[koto(A('mm',.05+t),n(m),.07) for t,m in((0,69),(.30,72),(.60,76))];taiko(A('mm',1.95),.5,50);pad(A('mm'),END,[n(x) for x in(45,52,57)],.04)
VO=[(A('m1',.10),'nar',0,3.70),(A('m2',.15),'mayor',.30,1.90),(A('m2',1.75),'mayor',2.86,4.12),(A('m3',.10),'inky',.16,1.80),(A('m4',.08),'nar',5.42,7.78),(A('m6',.42),'gran',2.54,3.65),(A('m7',.25),'nar',9.34,10.05),(A('m7',1.15),'nar',11.18,11.81),(A('m7',2.10),'nar',12.94,13.72),(A('ma',.18),'gran',.14,1.14),(A('md',.30),'kasa',.14,2.14),(A('md',2.28),'kasa',2.70,4.38),(A('me',.25),'kasa',4.86,5.94),(A('me',1.35),'kasa',6.30,8.26),(A('mf',.08),'inky',3.18,4.38),(A('mg',.06),'kasa',9.80,11.22),(A('mi',-.12),'kasa',12.10,12.80),(A('mj',.10),'nar',15.10,16.05),(A('mj',1.0),'inky',5.60,6.72),(A('mk',.0),'inky',6.15,7.52),(A('ml',.70),'nar',17.34,18.72),(A('mm',.62),'gran',4.73,6.29)]
vo=np.zeros(N);W={}
for t,f_,s_,e_ in VO:
    if f_ not in W:W[f_]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo4/{f_}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    a=W[f_][int(s_*sr):int(e_*sr)].astype(float).copy();k=int(.012*sr);a[:k]*=np.linspace(0,1,k);a[-k*3:]*=np.linspace(1,0,k*3);a*=.135/np.sqrt((a[np.abs(a)>.02]**2).mean());p=int(t*sr);a=a[:N-p];vo[p:p+len(a)]+=a
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');duck=1/(1+e*24)
m=vo*1.8+fx[:N]*.46*(.28+.72*duck)+mu[:N]*.60*duck;m=np.tanh(m*1.15)/1.05;k=int(.35*sr);m[-k:]*=np.linspace(1,0,k);w=wave.open('chase.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(m,-1,1)*32000).astype('<i2').tobytes());w.close();print('sound',round(c,2),'frames',round(c*30),'peak',np.abs(m).max())
q=lambda x,a,b:float(np.sqrt((x[int(a*sr):int(b*sr)]**2).mean()));print(' '.join(f"{k}:{q(vo*1.8,T0[k],E_(k)):.2f}/{q(fx*.46,T0[k],E_(k)):.2f}/{q(mu*.6,T0[k],E_(k)):.2f}" for k in O))
