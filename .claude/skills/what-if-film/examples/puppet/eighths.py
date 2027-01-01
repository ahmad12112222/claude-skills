"""Sound for clip eight.  Mostly the lack of it."""
import sys;NAME='c8';exec(open('sndkit.py').read())
def crun(t,g=.05):z=nz(.20,700,5200);add(z*np.exp(-np.arange(len(z))/sr*13)*(.6+.4*np.sin(np.arange(len(z))/sr*520)),t,g)
def pad(a,d,ms,g=.018):
    x=B_(d);e_=np.minimum(1,x/1.2)*np.minimum(1,(d-x)/.9).clip(0)
    for m in ms:f=440*2**((m-69)/12);add((np.sin(2*np.pi*f*x+.8*np.sin(2*np.pi*.23*x))+.4*np.sin(4.01*np.pi*f*x))*e_,a,g,mu)
def heart(t,g=.14):thud(t,g,58);thud(t+.19,g*.7,52)
T_=c;z=nz(T_,160,700);add(z*(.55+.45*np.sin(np.arange(len(z))/sr*.9)),0,.016);[pad(3.9*i,4.8,ms,.016) for i,ms in enumerate([(45,52,57,64),(41,53,57,60),(40,52,56,59),(45,52,57,60)]*3+[(40,52,56,62)]) if 3.9*i<T_-1]
[pluck(m,t_,.030,1.6) for t_,m in zip(np.arange(.4,At('q4'),1.3),(76,72,71,69,76,72))];tone(At('q2',.1),62,60,2.0,.07);tone(At('q3',.1),58,52,2.5,.09);z=nz(2.4,40,160);add(z*np.linspace(.3,1,len(z)),At('q3'),.05);[tick(At('q3',.3+.27*j),.02,3400) for j in range(8)]
for j in range(3):x=B_(.34);f=300+70*j;add((np.sin(2*np.pi*np.cumsum(f*(1+.5*x/.34))/sr)+.3*nz(.34,600,3000)[:len(x)])*np.sin(np.pi*x/.34)**.8,At('q4',.35+.55*j),.035+.012*j)
wh(At('q4',1.93),.08,.12);pop(At('q4',2.02),.09,300);bell(At('q5',L_['q5']-1.0),84,.03);bell(At('q5',L_['q5']-.85),88,.025);[tick(At('q6',d),.04,1800) for d in(.02,.40)];[crun(At('q6',.86+.07*j),.02) for j in range(2)]
crun(At('q7',.95),.30);thud(At('q7',.95),.14,110);z=nz(1.7,30,130);add(z*np.exp(-np.arange(len(z))/sr*1.1),At('q7',1.0),.30);tone(At('q7',1.0),48,42,1.5,.14);[tick(At('q8b',d),.03,1700) for d in(.05,.38,.72)]
[heart(q,.10+.05*i/12) for i,q in enumerate(np.arange(At('q9',.1),At('q11'),.86))];[tick(At('q9',.36+.04*j),.02,2000+90*j) for j in range(15)];wh(At('q10',.1),.02,1.6,200,900);z=nz(.5,300,1500);add(z*np.sin(np.pi*np.linspace(0,1,len(z)))**2,At('q10',1.5),.018)
[add(nz(.22,300,1300)*np.sin(np.pi*np.linspace(0,1,int(.22*sr)))**2,At('q12',.12+.5*j),.016) for j in range(4)];[pluck(m,At('q12',.1+.5*j),.030,.5) for j,m in enumerate((69,71,72,74))]
def brth(t,d,g=.06,up=1):z=nz(d,150,1100);n=np.linspace(0,1,len(z));add(z*np.sin(np.pi*n)**1.3*(.5+.5*(n if up else 1-n)),t,g)
brth(At('q13',.05),.85,.08,1);brth(At('q13',.9),.6,.08,0);[(brth(At('q14',1.96*j),.95,.09,1),brth(At('q14',.98+1.96*j),.95,.09,0)) for j in range(2)];[pluck(m,At('q14',1.1+.25*j),.03,.5) for j,m in enumerate((72,74,76))];[pluck(m,At('q15',.1+.15*j),.03,.8) for j,m in enumerate((72,76,79,84))]
snr_=lambda t,g:snr(t,g);snr(At('q16',.05),.05);tick(At('q17',.30),.03,700);z=nz(.35,500,2200);add(z*np.sin(np.pi*np.linspace(0,1,len(z))),At('q17',.55),.03);tone(At('q18',.45),300,290,1.2,.03)
t=At('q19');tk=0
while t<c-.05:tick(t,.07+.0035*tk,1700 if tk%2 else 1250);thud(t,.03+.002*tk,140);t+=.5;tk+=1
x=B_(1.6);[add((np.sin(2*np.pi*f*x))*np.exp(-x*2.2)*np.minimum(1,x*8),At('q20',.9),g) for f,g in((330,.030),(498,.014))];tone(At('q21',.05),54,70,2.9,.10);x=B_(c-At('q22'));add(np.sin(2*np.pi*np.cumsum(110+260*(x/x[-1])**2)/sr)*(x/x[-1])**1.5,At('q22'),.06);thud(At('q22',.55),.20,90);tick(At('q22',.55),.16,1100);heart(At('q23',.1),.2);heart(At('q24',.05),.24)
say_all([('square','q1',.08),('mtn','q2',.06),('snow','q3',.06),('noise','q4',.06),('down','q4',1.28),('sledge','q5',.06),('pip','q5',.06+3.2+.28),('some','q6',.06),('crunch','q7',.06),('friend','q8',.08,1.1),('thirty','q9',.06),('foot','q10',.10),('slowly','q10',1.55),('wrap','q11',.10,1.1),('duke','q13',.06),('breathe','q14',.30),('getto','q15',.06),('snore','q16',.10),('rope','q17',.06),('look','q18',.06),('clock','q19',.10),('bell','q20',.05),('six','q21',.05),('one','q22',.06),('what','q23',.08,1.1),('ohno','q24',.16,1.15)])
finish(sys.argv[1])
