"""Sound for part five: the crossing and the sun.  Writes part5.wav"""
import re,ast
cs=open('chasesound.py').read();f2=open('part5.py').read()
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

IN_=[[57,58,64,69],[53,57,58,65],[50,57,58,62],[52,56,59,64]];FL=[[57,60,64,69],[53,57,60,65],[60,64,67,72],[55,59,62,67]]
def rail(a,b,g,p=.62):
    bed(a,b,45,260,g,.25,2.2,.10);x=a+.1
    while x<b-.1:
        for o in(0,.11):boom(x+o,g*1.1,92,16);tick(x+o,g*.5)
        x+=p
def drive(a,b,CH,bpm,g):
    song(a,b,CH,bpm,(0,2,3,2,1,2,3,(1,3)),g,koto,.24,.22);e=30/bpm;x=a;i=0
    while x<b-.05:
        if i%8 in(0,3,6):taiko(x,.30,58)
        x+=e;i+=1
def rotor(a,b,g):
    x=a
    while x<b:boom(x,g*min(1,(x-a)*3+.2,(b-x)*3+.1),74,30);x+=.085
def wind_(a,b,g):bed(a,b,240,1500,g,.35,1.3,.25);bed(a,b,1800,6000,g*.35,.4,2.1,.25)
def tink(t,g):bell(t,2640,g,7);bell(t,3985,g*.6,9);bell(t,5230,g*.3,12);tick(t,g*2)
def tear(t,g,d=.55):b=B(d);add(nm(flt(nz(d)[:len(b)],150,3800)*(.4+.6*(np.sin(2*np.pi*31*b)>0)))*np.exp(-b*3.2)*np.minimum(1,b*200),t,g);boom(t,g,52,4)

def scr(t,g):screech(t,.5,g);stretch(t,g*.7,.5,700,300)
def flute(t,m,d,g):b=B(d);f=n(m)*(1+.006*np.sin(b*33)*np.minimum(1,b*2)-.05*np.exp(-b*18));p=2*np.pi*np.cumsum(f)/sr;add((np.sin(p)+.22*np.sin(2*p)+.05*np.sin(3*p))*np.minimum(1,b*14)*np.minimum(1,(d-b)*6)+.10*nm(flt(nz(d)[:len(b)],1200,5200))*np.minimum(1,b*14)*np.minimum(1,(d-b)*6),t,g)
def quake(t,d,g):b=B(d);add(nm(flt(nz(d)[:len(b)],28,170))*np.minimum(1,b*3)*np.minimum(1,(d-b)*3),t,g)
WH=lambda t,d,g:whoosh(t,d,g,300,4200)
PS=lambda t,g=.12:(whoosh(t,.22,g,900,7000),tick(t,g*.6))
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
_C={}
def snug(t,f_,a,b):   # widen each cut until it really starts and ends in silence
    if f_ not in _C:_C[f_]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo9/{f_}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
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
    if f_ not in W:W[f_]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo9/{f_}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    a=W[f_][int(s_*sr):int(e_*sr)].astype(float).copy();k=int(.012*sr);a[:k]*=np.linspace(0,1,k);a[-k*3:]*=np.linspace(1,0,k*3);a=level(a);a*=.135/np.sqrt((a[np.abs(a)>.02]**2).mean());p=int(t*sr);a=a[:N-p];vo[p:p+len(a)]+=a
    q=len(a)//4;LV.append((f_,round(s_,1),round(20*np.log10(np.sqrt((a[:q]**2).mean())/np.sqrt((a[-q:]**2).mean()+1e-9)),1)))
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');duck=np.convolve(np.pad(1/(1+e*13),(2205,2205),'edge'),np.ones(4410)/4410,'same')[2205:-2205][:N]
m=vo*1.8+fx[:N]*.46*(.50+.50*duck)+mu[:N]*.95*(.55+.45*duck);m=np.tanh(m*1.15)/1.05;k=int(.35*sr);m[-k:]*=np.linspace(1,0,k)
import wave;w=wave.open('part5.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(m,-1,1)*32000).astype('<i2').tobytes());w.close()
q=int(.25*sr);L=[20*np.log10(np.sqrt((m[z:z+q]**2).mean())+1e-6) for z in range(0,len(m)-q,q)];print('sound',round(c,2),'frames',round(c*30),'peak',round(float(np.abs(m).max()),2),'quietest',round(min(L[:-2]),1),'at',round(int(np.argmin(L[:-2]))*.25,2));print('start-end level',[z for z in LV if abs(z[2])>6])
R_=(vo**2);print('voice over the rest',[(f_,round(s_,1),round(10*np.log10((R_[int(t*sr):int((t+e_-s_)*sr)]*3.24).mean()/(((fx[int(t*sr):int((t+e_-s_)*sr)]*.46*(.5+.5*duck[int(t*sr):int((t+e_-s_)*sr)])+mu[int(t*sr):int((t+e_-s_)*sr)]*.95*(.55+.45*duck[int(t*sr):int((t+e_-s_)*sr)]))**2).mean()+1e-9)),1)) for t,f_,s_,e_ in VO])
