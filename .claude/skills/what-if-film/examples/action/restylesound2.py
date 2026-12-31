"""Sound for the opening.  Every blow lands on its own drawing."""
import re
SHT=[('r2',3.6)]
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

H_=1.0;T1=1.2;U_=2.60;L_=3.06
wind=lambda a,b,g:(bed(a,b,140,900,g,.3,1.1,.35),bed(a,b,1600,5000,g*.35,.35,1.9,.3))
wind(0,END,.045);groan(.02,.70,.26,31);[crack(x,g,22,.2,(120,1600)) for x,g in((.10,.25),(.34,.3),(.52,.35))];swish(.66,.36,2.0,40,2600);b=B(.36);add(np.sin(2*np.pi*np.cumsum(38+170*(b/.36)**3)/sr)*(b/.36)**2.2,.64,.42)
HITB(H_,2.4);sub(H_,2.0,60,21,2.2);blast(H_+.02,.8,1.8,40,900);b=B(1.3);add((np.sin(2*np.pi*412*b)+.6*np.sin(2*np.pi*667*b)+.4*np.sin(2*np.pi*1093*b))*np.exp(-b*3.2),H_,.16);rubble(H_+.05,1.0,.6,60);swish(H_+.08,.5,.6,300,3600)
groan(1.50,.50,.42,36);sub(1.60,.9,48,24,.7);rubble(1.60,.45,.45,26);crack(1.60,.6,30,.25,(150,2200))
[crack(T1+x,g,34,.35,(120,1900)) for x,g in((.0,.5),(.30,.35),(.75,.45),(1.05,.5),(1.35,.45),(1.65,.5))];groan(1.75,1.5,.30,27);rubble(2.1,1.1,.40,40)
step(2.36,.25);swish(U_-.04,.34,1.3,120,4200);HITB(U_,.55);groan(U_+.02,.42,.3,52);swish(U_+.20,.30,.6,500,5200)
HITB(L_,1.6);sub(L_,1.3,54,22,1.0);rubble(L_+.03,.5,.6,50);steps(L_+.16,3.58,.10,.40);HITB(3.42,.85);sub(3.42,1.2,42,19,.6);rubble(3.40,.4,.6,40)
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
brass(H_,(26,38,45,50),1.5,.105);brass(1.60,(24,36,43),1.0,.07);brass(L_,(29,41,48,53),.8,.08);kick(.10,.30);kick(.44,.42);kick(H_,.85);kick(U_,.5);kick(L_,.8);[tk(z,g,f) for z,g,f in((H_,.8,56),(1.60,.55,60),(2.10,.25,70),(2.27,.30,74),(2.43,.36,80),(U_,.6,64),(L_,.8,58),(3.22,.4,72),(3.31,.35,78),(3.42,.6,58))];run(U_,3.55,(38,41),.024,.8)
b=np.arange(int(3.6*sr))/sr;[madd(sum(np.sin(2*np.pi*n(m)*q*b) for q in(1,1.004,.5))*np.minimum(1,b*1.5),0,.020) for m in(26,38,45)]
vo=np.zeros(N);mt=mt[:N]+mu[:N]*.5;rr=np.random.default_rng(5);tt=np.arange(int(2.4*sr))/sr;out=[];dry=.34*(fx[:N]*.40+mt*1.25);wet_=.34*(fx[:N]*.40*.30+mt*.35)
for ch in(0,1):ir=rr.normal(size=len(tt))*np.exp(-tt*2.4);ir=flt(ir,80,4200);ir/=np.sqrt((ir**2).sum());out.append(dry+fftconvolve(wet_,ir)[:N])
z=np.stack(out,1);pk=np.abs(z).max(1);w_=int(.004*sr);en=np.maximum.reduceat(pk,np.arange(0,len(pk),w_));en=np.repeat(en,w_)[:len(pk)];g=np.minimum(1,.92/np.maximum(en,1e-6));g=np.minimum(g,np.convolve(np.pad(g,(3000,3000),'edge'),np.ones(6001)/6001,'valid'));z=np.tanh(z*g[:,None]*1.05)/np.tanh(1.05)*.88;k=int(.18*sr);z[-k:]*=np.linspace(1,0,k)[:,None]
import wave;w=wave.open('restyle2.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(z,-1,1)*32000).astype('<i2').tobytes());w.close();db=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-6)),1);print('len',N/sr,[db(z[int(a*sr):int((a+.3)*sr)]) for a in np.arange(0,3.4,.3)])
