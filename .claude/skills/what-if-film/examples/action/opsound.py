"""Sound for the opening.  Every blow lands on its own drawing."""
import re
t_=open('opening.py').read();SHT=[(n,round(float(d)*30)/30) for n,d in re.findall(r"@shot\('(s\d+)',([\d.]+)\)",t_)]
cs=open('chasesound.py').read();i=cs.index("DU=eval(");j=cs.index("\nh=h.replace");k=cs.index("# --- nobody")
exec(compile(cs[:i]+"DU=dict(SHT);O=[a for a,_ in SHT];T0={};c=0\nfor k in O:T0[k]=c;c+=DU[k]"+cs[j:k],'head','exec'))
from scipy.signal import fftconvolve
def sub(t,g,f0=70,f1=28,d=1.1):b=B(d);add(np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-b*9))/sr)*np.exp(-b*3.4)*np.minimum(1,b*400),t,g)
def blast(t,g,d=1.4,lo=60,hi=5200):b=B(d);add(nm(flt(nz(d)[:len(b)],lo,hi))*np.exp(-b*4.2)*np.minimum(1,b*900),t,g)
def HITB(t,g=1.):   # stone on stone the size of a street
    sub(t,1.5*g);blast(t,.75*g);blast(t,.55*g,2.2,30,420);crack(t,.45*g,40,.3,(700,5200));crack(t+.04,.30*g,60,.7,(300,3000));b=B(.05);add(np.sign(np.sin(2*np.pi*95*b))*np.exp(-b*60),t,.8*g)
def swish(t,d,g,lo=180,hi=5200):whoosh(t,d,g,lo,hi)
def rubble(t,d,g,n_=60):[crack(t+R.uniform(0,d)**1.0,g*R.uniform(.15,.7),int(R.integers(12,46)),.12,(300,3800)) for _ in range(n_//6)];blast(t,g*.4,d,80,1800);[tick(t+R.uniform(.05,d),g*R.uniform(.1,.45)) for _ in range(n_)]
def groan(t,d,g,f=52):b=B(d);add(nm(np.tanh(3*sum(np.sin(2*np.pi*np.cumsum(f*k*(1+.05*np.sin(b*5+k)+.12*b/d))/sr+k)/k for k in(1,2,3,5))))*np.minimum(1,np.minimum(b*4,(d-b)*4)).clip(0)*(.6+.4*np.sin(2*np.pi*13*b)),t,g)
def steps(a,b,rate,g):
    x=a
    while x<b:tick(x,g*1.2);boom(x,g*.8,150,30);crack(x,g*.25,20,.05,(1200,6000));x+=rate
# ---- 1 the sword
wind=lambda a,b,g:(bed(a,b,240,1500,g,.35,1.3,.25),bed(a,b,1800,6000,g*.4,.4,2.1,.25))
wind(0,A('s1',.3),.05);swish(A('s1',.0),.34,1.5,60,4200);HITB(A('s1',.30),1.5);[splash(A('s1',.33+.05*q),.7) for q in range(6)];rubble(A('s1',.35),1.0,.5,50);swish(A('s1',.93),.4,.8);boom(A('s1',.93),.5,90,9);tick(A('s1',1.2),.4)
# ---- 2-6 up the blade
steps(A('s2'),A('s7'),.102,.42);wind(A('s2'),A('s7'),.16);[swish(A('s2',.05+.2*q),.26,.40,300,5000) for q in range(4)];[swish(A('s3',.02+.22*q),.3,.42,200,4200) for q in range(4)]
groan(A('s3',.1),.9,.16,48);b=B(.55);add(np.sin(2*np.pi*np.cumsum(300+1500*(b/.55)**2)/sr)*np.minimum(1,b*6)*np.exp(-np.maximum(0,b-.45)*30),A('s3',.38),.10)
swish(A('s4',.0),.22,.8,90,2600);[bell(A('s4',.13),q,.16,3) for q in(880,1318,1760)];sub(A('s4',.13),.9,90,34,.6);blast(A('s4',.13),.25,.5,2000,9000)
swish(A('s5',.0),.75,1.3,50,1900);groan(A('s5',0),1.1,.20,40);HITB(A('s5',.31),.85);rubble(A('s5',.32),.7,.5,40);HITB(A('s5',.55),1.25);rubble(A('s5',.56),.8,.8,70);swish(A('s6',0),.4,.6,400,6000)
# ---- 7-10
boom(A('s7',.0),.6,95,9);swish(A('s7',.0),.5,.9,250,5200);swish(A('s7',.28),.6,1.4,45,1500);[swish(A('s7',.15+.2*q),.2,.45,500,5200) for q in range(4)];rubble(A('s7',.1),.9,.3,30)
for q,(s,ac) in enumerate((('s8',.228),('s9',.2),('s10',.2))):boom(A(s,.0),.7,120,12);tick(A(s,0),.6);HITB(A(s,ac),.62+.1*q);swish(A(s,ac),.34,1.,300+90*q,6500);rubble(A(s,ac),.4,.35,24)
# ---- 11-13 the clap, and nothing
wind(A('s11'),A('s11',.55),.08);swish(A('s11',.02),.56,1.7,45,2600);b=B(.5667);add(np.sin(2*np.pi*np.cumsum(60+380*(b/.5667)**3)/sr)*(b/.5667)**2,A('s11'),.30);HITB(A('s11',.5667),2.1);sub(A('s11',.5667),1.6,46,22,2.2)
b=B(1.9);add(np.sin(2*np.pi*3150*b)*np.exp(-b*1.9)*np.minimum(1,b*20),A('s11',.62),.045);blast(A("s12",.10),.12,.9,40,300);rubble(A("s12",.28),.6,.05,20)
[crack(A('s13',x),g,30,.10,(1200,6500)) for x,g in((.20,.35),(.30,.4),(.37,.45),(.44,.5),(.50,.6),(.55,.6),(.60,.7),(.65,.8),(.70,.8),(.74,.9))];rise(A('s13',.1),A('s14'),.30,60,900);groan(A('s13',.2),.6,.2,44)
# ---- 14-17
HITB(A('s14',0),2.0);rubble(A('s14',.03),1.0,.9,90);swish(A('s14',.0),.7,1.2,150,6500);steps(A('s15'),A('s15',.8),.096,.42);wind(A('s15'),A('s17'),.18);[swish(A('s15',.05+.2*q),.25,.45,300,5000) for q in range(4)];rubble(A('s15'),.9,.30,40);swish(A('s16',0),.57,1.4,120,7000);b=B(.60);add(np.sin(2*np.pi*np.cumsum(180+1300*(b/.6)**2.4)/sr)*(b/.6)**1.5,A('s16'),.16)
HITB(A('s17',.0667),2.4);sub(A('s17',.0667),1.8,62,24,2.0);blast(A('s18',.0),.9,1.6,40,2600);[swish(A('s18',.03+.07*q),.5,.8-.1*q,90+60*q,3800) for q in range(5)];rubble(A('s18',.05),1.3,.6,70)
# ---- 19 it goes over
groan(A('s18',.75),1.0,.22,38);groan(A('s19',.0),.85,.36,34);[crack(A('s19',.1+.12*q),.4+.05*q,26,.2,(200,2600)) for q in range(6)];HITB(A('s19',.53),.9);HITB(A('s19',.61),.9);rubble(A('s19',.53),.6,.7,50);HITB(A('s19',.83),2.0);sub(A('s19',.83),1.6,50,20,1.8);[splash(A('s19',.85+.05*q),.9) for q in range(8)];rubble(A('s19',.87),1.0,.6,50)
# ---- 20 quiet
swish(A('s20',.0),.24,1.,300,6000);HITB(A('s20',.23),.55);[splash(A('s20',.24+.04*q),.55) for q in range(4)];[splash(A('s20',x),g) for x,g in((.45,.25),(.58,.22),(.78,.2),(.92,.16),(1.08,.2),(1.24,.14))]
bed(A('s20',.4),END,200,1800,.022,.6,.35);bed(A('s20',.4),END,60,220,.03,.6,.2);[slosh(A('s21',x),.16) for x in(.12,.37,.62,.87)];[drip(A('s21',x),.07) for x in(.3,.8)];[drip(A('s22',x),.10) for x in(.18,.72,1.3)];[drip(A('s23',x),.06) for x in(.15,1.5)]
cl=B(.5);add(nm(flt(nz(.5)[:len(cl)],500,2600))*np.sin(np.pi*cl/.5),A('s22',.80),.030);[beat(A('s23',x),.55) for x in(.50,1.05,1.62)]
# ---- music: strings chugging in D minor, drums, brass; it stops dead twice
mt=np.zeros(N+sr*4)
def madd(x,t,g):p=int(t*sr);mt[p:p+len(x)]+=x*g
saw=lambda f,b:sum(np.sin(2*np.pi*f*k*b+k*.3)/k for k in range(1,14) if f*k<9000)
def strg(t,m,d,g):b=np.arange(int((d+.08)*sr))/sr;x=sum(saw(n(m)*q,b) for q in(.996,1.0,1.005));madd(x*np.minimum(1,b*90)*np.exp(-np.maximum(0,b-d*.55)*22),t,g)
def brass(t,L,d,g):
    b=np.arange(int(d*sr))/sr
    for m in L:x=saw(n(m),b)+saw(n(m)*1.007,b);x=x*(1-np.exp(-b*16));madd(np.tanh(x*.9)*np.minimum(1,b*40)*np.exp(-np.maximum(0,b-d*.4)*4.5)*np.minimum(1,(d-b)*10),t,g)
def kick(t,g):b=np.arange(int(.5*sr))/sr;madd(np.sin(2*np.pi*(44*b+75*(1-np.exp(-b*30))/30))*np.exp(-b*8),t,g)
def tk(t,g,f=78):b=np.arange(int(.7*sr))/sr;madd((np.sin(2*np.pi*(f*b+50*(1-np.exp(-b*24))/24))*np.exp(-b*7)+nm(flt(nz(.7)[:len(b)],180,2400))*np.exp(-b*38)*.5),t,g)
def snr(t,g):b=np.arange(int(.35*sr))/sr;madd(nm(flt(nz(.35)[:len(b)],500,8000))*np.exp(-b*15)+np.sin(2*np.pi*190*b)*np.exp(-b*24)*.7,t,g)
def hat(t,g):b=np.arange(int(.07*sr))/sr;madd(nm(flt(nz(.07)[:len(b)],6000,15000))*np.exp(-b*70),t,g)
E8=.1667   # an eighth at 180
def run(a,b,PR,g,dr=1.):
    x=a;q=0
    while x<b-.03:
        r0=PR[int((x-a)//1.3333)%len(PR)];strg(x,r0+(0,0,12,0,7,0,12,3)[q%8],E8*.8,g*(1.25 if q%4==0 else .9));strg(x+E8/2,r0+12,E8*.35,g*.55)
        if q%8 in(0,3,6):kick(x,.55*dr)
        if q%8 in(4,):snr(x,.30*dr)
        if q%2==0:tk(x,.24*dr,72+8*(q%4))
        hat(x,.05*dr);hat(x+E8/2,.03*dr)
        if q%8==7:tk(x+E8/2,.2*dr,110)
        x+=E8;q+=1
brass(A('s1',.30),(26,38,45,50),1.5,.085);run(A('s2'),A('s11',.33),(38,38,34,36),.030);brass(A('s2'),(50,57,62),.7,.035);brass(A('s4',.13),(26,38,44,50),.9,.08);brass(A('s5',.55),(34,46,53,58),1.0,.06);brass(A('s7',0),(36,48,55,64),1.,.05)
[brass(A(s,o),(38,50,57,62+z),.5,.06) for s,o,z in(('s8',.228,0),('s9',.2,3),('s10',.2,7))];[tk(A('s11',.06*q),.18+.05*q,70+6*q) for q in range(8)]
run(A('s14'),A('s16',.44),(38,41),.036,1.15);brass(A('s14'),(26,38,50,57,62,65),1.5,.085);brass(A('s15',.1),(33,45,52,61),.9,.06);brass(A('s16'),(34,46,53,62),.6,.06);[snr(A('s16',.0+.0833*q),.12+.05*q) for q in range(6)];brass(A('s17',.0667),(26,38,50,57,62,69),2.4,.10)
def pno(t,m,g):b=np.arange(int(2.6*sr))/sr;madd(sum(np.sin(2*np.pi*n(m)*k*(1+.0003*k*k)*b)*np.exp(-b*(1.3+.9*k))/k**1.2 for k in range(1,8))*np.minimum(1,b*400),t,g)
[pno(A('s21',.1)+x,m,g) for x,m,g in((0,62,.05),(.55,65,.05),(1.10,69,.055),(1.95,74,.06),(2.55,73,.055))];[pno(A('s23',.48),m,.075) for m in(38,50,57,64)];pno(A('s23',1.1),77,.05)
b=np.arange(int(3.6*sr))/sr;[madd(sum(np.sin(2*np.pi*n(m)*q*b) for q in(1,1.004))*np.sin(np.pi*np.minimum(1,b/3.6))**.7,A('s22',.1),.016) for m in(50,57,62,65)]
# ---- voice
V_=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo12/nar.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float);vo=np.zeros(N);LN=((A('s2',.22),.04,3.52),(A('s20',.52),4.80,6.46),(A('s21',.78),7.66,8.56),(A('s22',.92),9.78,11.74))
for t,a,b_ in LN:
    x=V_[int(a*sr):int(b_*sr)].copy();q=int(.015*sr);x[:q]*=np.linspace(0,1,q);x[-q:]*=np.linspace(1,0,q);w_=int(.11*sr);e=np.sqrt(np.convolve(x*x,np.ones(w_)/w_,'same'))+1e-6;pk=np.percentile(e,92);g=np.where(e<pk*.04,1.,np.clip(pk/e,1,5)**.75);g=np.convolve(g,np.ones(2205)/2205,'same');x*=g;x*=.150/np.sqrt((x[np.abs(x)>.02]**2).mean());p=int(t*sr);vo[p:p+len(x)]+=x[:N-p]
e=np.convolve(np.abs(vo),np.ones(5200)/5200,'same');duck=1/(1+e*17);duck=np.convolve(np.pad(duck,(3000,3000),'edge'),np.ones(6000)/6000,'same')[3000:-3000][:N]
mt=mt[:N]+mu[:N]*.5;rr=np.random.default_rng(5);tt=np.arange(int(1.7*sr))/sr;out=[]
dry=.36*(fx[:N]*.40*(.38+.62*duck)+mt*1.55*(.34+.66*duck));wetin=.36*(fx[:N]*.40*.22+mt*.30)
_t=np.arange(N)/sr;hush=np.interp(_t,[0,A('s11',.80),A('s11',1.05),A('s13',.15),A('s13',.60),A('s14')-.02,A('s14'),A('s20',.9),A('s21',.2),END],[1,1,.16,.16,.8,1,1,1,.62,.62])
for ch in(0,1):ir=rr.normal(size=len(tt))*np.exp(-tt*3.4);ir=flt(ir,120,6500);ir/=np.sqrt((ir**2).sum());z=(dry+fftconvolve(wetin,ir)[:N]*(.35+.65*duck))*hush+vo*1.02;out.append(z)
z=np.stack(out,1);pk=np.abs(z).max(1);w_=int(.004*sr);en=np.maximum.reduceat(pk,np.arange(0,len(pk),w_));en=np.repeat(en,w_)[:len(pk)];g=np.minimum(1,.95/np.maximum(en,1e-6));g=np.minimum(g,np.convolve(np.pad(g,(3000,3000),'edge'),np.ones(6001)/6001,'valid'));z=np.tanh(z*g[:,None]*1.05)/np.tanh(1.05)*.93;k=int(.30*sr);z[-k:]*=np.linspace(1,0,k)[:,None]
import wave;w=wave.open('opening.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(z,-1,1)*32000).astype('<i2').tobytes());w.close()
db=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-6)),1);print('len',N/sr,'peak',round(float(np.abs(z).max()),2));print(' '.join(f'{s}:{db(z[int(T0[s]*sr):int(E_(s)*sr)])}' for s in O));print('voice over rest',[round(db(vo[int(t*sr):int((t+b_-a)*sr)]*1.02)-db((out[0]-vo*1.02)[int(t*sr):int((t+b_-a)*sr)]),1) for t,a,b_ in LN])
