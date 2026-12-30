"""Sound for part one: the opening (o n y r) in front of the first rescue (chasesound)."""
import re
p=open('part1.py').read();cs=open('chasesound.py').read()
DU2=eval('dict('+re.search(r'DU\.update\((.*?)\);?\n',p).group(1)+')');O2=re.search(r"^ORDER='(.*?)'",p,re.M).group(1).split()
i=cs.index("DU=eval(");j=cs.index("\nh=h.replace")
head=cs[:i]+'''DU=dict(eval(re.search(r'DU=(dict\\(.*?\\))',f).group(1)),**DU2);O=O2+re.search(r"^ORDER='(.*?)'",f,re.M).group(1).split();T0={};c=0
for k in O:T0[k]=c;c+=round(DU[k]*30)/30'''
cs=head+cs[j:]
for a,b in (("wet(0,E_('m1')","wet(A('m1'),E_('m1')"),("crowd(0,A('m2',.2),.02);run_(.1,","crowd(A('m1'),A('m2',.2),.02);run_(A('m1',.1),"),("pad(0,A('m2',.1)","pad(A('m1'),A('m2',.1)"),("(A('m1',.10),'nar',0,3.70)","(A('m1',.05),'nar3',29.50,31.22),(A('m1',1.95),'nar3',31.62,33.42)"),("'chase.wav'","'part1.wav'")):
    assert cs.count(a)==1,a;cs=cs.replace(a,b)
NEW=r'''
# ================= the opening
def siren(a,b,g):s_=b-a;u=B(s_);add(np.sin(2*np.pi*np.cumsum(620+190*np.sin(2*np.pi*.42*u))/sr)*np.minimum(1,np.minimum(u*2,(s_-u)*2)),a,g)
def heli(a,b,g):
    for t in np.arange(a,b,.082):boom(t,g,64,30)
def march_(a,b,rate,g):
    for t in np.arange(a,b,rate):[step(t+R.uniform(0,.05),g*R.uniform(.5,1)) for _ in range(3)]
siren(A('o1',.2),A('o2',1.0),.018);siren(A('o1',1.5),A('o3',.2),.013);heli(A('o1'),A('o2',.4),.07);air(A('o1'),E_('o1'),.05,120,1400);bed(A('o1'),E_('o1'),80,500,.05);pad(A('o1'),A('o3'),[n(x) for x in(33,40,45,48)],.09,.4);[taiko(A('o1',x),.42,48) for x in(.05,1.55,2.65)]
whoosh(A('o1',2.8),.35,.4,200,3000);march_(A('o2'),A('o3',.1),.30,.17);crowd(A('o2'),E_('o2'),.05);[taiko(A('o2',.30*i),.30,56) for i in range(11)];[yell(A('o2',.5+.55*i),.05,R.uniform(150,300),.4) for i in range(5)]
wet(A('o3'),E_('o8'),.012);bed(A('o3'),E_('o8'),50,160,.045);[drip(A('o3',.7+1.37*i),.09) for i in range(16)];bed(A('o3'),E_('o4'),900,3600,.007)
[step(A('o3',x),.20) for x in(.12,.38,.62)];whoosh(A('o3',.62),.35,.12,300,1800);[step(A('o3',1.85+.16*i),.13) for i in range(14)];beat(A('o3',.95),.42);beat(A('o3',1.65),.42)
[(tick(A('o4',.10+.085*i),.09),bell(A('o4',.10+.17*i),1900-90*(i%2),.022,20)) for i in range(12)];[step(A('o4',.12+.22*i),.12) for i in range(5)];whoosh(A('o4',1.02),.2,.14,400,2400);[tick(A('o4',1.98+.07*i),.08) for i in range(5)]
[whoosh(A('o5',x),.14,.13,500,3600) for x in(.42,1.84)];boing(A('o5',.52),.05,260);boing(A('o5',1.95),.05,235);boing(A('o5',3.0),.07,300);boing(A('o5',3.35),.05,330)
[step(A('o6',x),.52) for x in(.10,.42,.74)];step(A('o6',.98),.70);boom(A('o6',.98),.3,60,7);pad(A('o6',.9),A('o7',2.0),[n(x) for x in(28,29,35)],.10,.5)
stretch(A('o7',.55),.10,.10,220,420);[beat(A('o7',.75+.52*i),.45+.12*i) for i in range(3)];rise(A('o7',.6),A('o7',1.9),.08,60,240);boom(A('o7',1.96),.8,38,4);bell(A('o7',1.97),311,.10,3.);bell(A('o7',1.97),330,.08,3.);pad(A('o7',1.95),A('o8',1.2),[n(x) for x in(29,35,41,42)],.12,.05)
[tick(A('o8',1.05+.05*i),.05) for i in range(6)];bell(A('o8',.9),988,.03,5);pad(A('o8',1.0),A('tt'),[n(x) for x in(33,40,41,47)],.10,.5);rise(A('o8',2.4),A('tt',.1),.10,90,420)
for i in range(46):tick(A('tt',.10+.62*(i/46)**1.0),.11+.002*i)
whoosh(A('tt',.08),.68,.55,300,5200);hit(A('tt',.70),1.0,42);[taiko(A('tt',x),.65,50) for x in(.70,1.05,1.22,1.40)];[koto(A('tt',.72+.05*i),n(m),.10) for i,m in enumerate((57,62,64,69,76))]
# --- that morning
bed(A('n1'),E_('n4'),500,3200,.012,.2,.3);bed(A('n1'),E_('n4'),90,300,.02)
for i in range(13):
    t=A('n1',.2+R.uniform(0,10.2));f0=R.uniform(2600,4200)
    for q in range(int(R.integers(2,5))):u=B(.07);add(np.sin(2*np.pi*np.cumsum(f0*(1+.18*np.sin(np.pi*u/.07)))/sr)*np.sin(np.pi*u/.07),t+q*.1,.016)
MO=(64,69,71,72,76,72,71,69,67,72,74,76,79,76,74,72);[koto(A('n1',.15+.36*i),n(MO[i%16]),.07) for i in range(int((T0['n4']-T0['n1'])/.36))];[pad(A('n1',2.88*i),A('n1',2.88*i+3.),[n(x) for x in q],.055,.4) for i,q in enumerate(((45,52,57,60),(41,48,53,57),(48,55,60,64),(43,50,55,59)))]
boing(A('n1',1.2),.05,200);stretch(A('n1',1.55),.06,.5,160,260);whoosh(A('n2',.50),.22,.5,300,5200);boom(A('n2',.62),.4,95,10);boing(A('n2',.66),.10,300);[tick(A('n2',.70+.05*i),.05) for i in range(6)]
[tick(A('n3',.2+.22*i),.025) for i in range(7)];boing(A('n3',1.95),.16,240);whoosh(A('n3',1.95),.3,.2,300,1800);tick(A('n3',3.42),.32);boing(A('n3',3.44),.12,330);[bell(A('n3',3.62+.07*i),n(84+q),.03,9) for i,q in enumerate((0,4,7))]
for i in range(44):step(A('n4',.7+.115*i+R.uniform(0,.05)),.05+.10*min(1,i/16))
crowd(A('n4',.4),E_('n4'),.05);[koto(A('n4',.2+.62*i),n(m),.06) for i,m in enumerate((69,72,71,67,65,64,62,60,57))];pad(A('n4'),A('n5',.1),[n(x) for x in(41,48,53,57)],.05,.4)
wet(A('n5'),E_('n7'),.055);[drip(A('n5',.3+.59*i),.07) for i in range(12)];[koto(A('n5',.1+.62*i),n(m),.075) for i,m in enumerate((57,64,65,64,60,62,57,55,52))];pad(A('n5'),A('n7',.6),[n(x) for x in(45,52,57,60)],.06,.4)
whoosh(A('n6',.25),.6,.12,300,1800);tick(A('n6',.96),.20);[slosh(A('n6',1.85+.40*i),.12) for i in range(5)];[slosh(A('n7',.05+.42*i),.06) for i in range(4)]
u=B(.62);add(nm(flt(nz(.62),120,1500)[:len(u)]*(.5+.5*np.sign(np.sin(2*np.pi*(38+14*u)*u))))*np.sin(np.pi*u/.62)**.5,A('n7',.75),.34);boom(A('n7',1.33),.45,62,8);bell(A('n7',1.36),523,.06,3.4);pad(A('n7',.7),A('y1'),[n(x) for x in(29,36,41)],.10,.3)
# --- the parade
CHE=lambda a,b,g:(crowd(a,b,g*1.5,1),[yell(R.uniform(a,max(a+.1,b-.5)),g*R.uniform(.35,.9),R.uniform(280,620),R.uniform(.3,.7),R.uniform(.0,.4)) for _ in range(int((b-a)*9))])
CHE(A('y1'),A('y3',.62),.075);CHE(A('y3',.62),A('y3',1.2),.02);hit(A('y1'),.35,70);whoosh(A('y1',-.1),.3,.3,300,4200)
def oom(a,b,g,bpm=126):   # a town band, slightly too cheerful
    e=60/bpm/2;x=a;i=0;ML=(72,_,76,79,_,76,72,_,74,_,77,81,_,77,74,_)
    while x<b-.02:
        br=lambda f,d,q:add(sum(np.sin(2*np.pi*f*k*B(d))/k**.8 for k in range(1,7))*np.minimum(1,B(d)*60)*np.minimum(1,(d-B(d))*20),x,q,mu)
        if i%2==0:br(n((36,43)[(i//2)%2]+(5 if (i//8)%2 else 0)),e*.8,g*.8);boom(x,g*1.4,58,14)
        else:[br(n(q+(5 if (i//8)%2 else 0)),e*.45,g*.22) for q in(60,64,67)];tick(x,g*.8)
        if ML[i%16]:br(n(ML[i%16]),e*.9,g*.42)
        x+=e;i+=1
oom(A('y1'),A('y3',.62),.085);[step(A('y1',.1+.45*i),.09) for i in range(8)];[tick(A('y2',.2+.36*i),.10) for i in range(6)]
step(A('y3',.62),.28);add(-nm(flt(nz(.25),300,2000))*np.exp(-B(.25)*12),A('y3',.62),.10);bed(A('y3',.7),E_('y6'),200,900,.012);beat(A('y3',1.1),.35);pad(A('y3',.8),E_('y5'),[n(x) for x in(45,52,56)],.05,.5);beat(A('y4',.2),.30);beat(A('y4',1.0),.30);[koto(A('y4',.2+.5*i),n(m),.05) for i,m in enumerate((57,56,57,53,52,51))]
rise(A('y6',.7),E_('y6'),.10,50,170);pad(A('y6',.5),A('r0',.4),[n(x) for x in(28,34,40,41)],.12,.4);bell(A('y6',1.5),233,.06,2.4)
# --- the house
air(A('r0'),E_('r0'),.05,150,900);[step(A('r0',.1+.45*i),.16) for i in range(9)];[step(A('r0',.3+.37*i),.09) for i in range(10)];pad(A('r0'),E_('r0'),[n(x) for x in(33,40,44)],.09,.4);[bell(A('r0',x),196,.055,1.6) for x in(.2,2.1)];[koto(A('r0',.5+.55*i),n(m),.05) for i,m in enumerate((69,68,64,63,64,57))]
bed(A('r1'),A('r5',.2),45,150,.05);[tick(A('r1',.5*i),.05) for i in range(int((T0['r5']-T0['r1'])/.5))];[step(A('r1',.2+.55*i),.12) for i in range(6)];pad(A('r1'),E_('r2'),[n(x) for x in(29,36,41,44)],.08,.5);[bell(A('r1',.3+.8*i),n(m),.025,2.6) for i,m in enumerate((80,79,75,74,68))]
[beat(A('r2',1.05+.875*i),.35+.1*i) for i in range(3)];step(A('r2',.72),.07);whoosh(A('r2',2.95),.2,.25,400,3000);boom(A('r2',2.95),.35,70,7)
stretch(A('r3',.55),.22,1.25,140,75);u=B(1.25);add(nm(flt(nz(1.25),1500,6500)[:len(u)]*(.4+.6*np.abs(np.sin(2*np.pi*9*u))))*np.sin(np.pi*u/1.25),A('r3',.55),.20);tick(A('r3',1.82),.3);boom(A('r3',1.95),.7,34,2.6);pad(A('r3',1.7),A('r4'),[n(x) for x in(27,28,34,39)],.14,.2);[step(A('r3',2.1+.5*i),.10) for i in range(3)]
hit(A('r4',.40),.8,40);bell(A('r4',.42),277,.10,2.5);bell(A('r4',.42),294,.09,2.5);beat(A('r4',.8),.5);beat(A('r4',1.15),.55);rise(A('r4',.6),A('r5',.22),.12,120,900)
hit(A('r5',.22),1.1,56);[bell(A('r5',.22+R.uniform(0,.5)),R.uniform(2200,6400),.05,R.uniform(9,20)) for _ in range(34)];add(nm(flt(nz(.8),2500,9000)*np.exp(-B(.8)*6)),A('r5',.22),.6);fallw(A('r5',.35),A('r5',1.55),.06);slosh(A('r5',1.62),.5);[slosh(A('r5',1.72+.13*i),.2) for i in range(3)]
tick(A('r6',.02),.25);[tick(A('r6',.12+.19*i),.10*(.7**i)) for i in range(5)];[step(A('r6',x),.35) for x in(.50,.85,1.18)];pad(A('r6'),A('m1',.2),[n(x) for x in(28,35,40)],.10,.1);[bell(A('r6',1.25+.0*i),q,.09,2.2) for i,q in enumerate((311,247))]
[bell(A('m1',.02+1.15*i),196,.05,1.5) for i in range(2)]
VO1=[(A('o1',.35),'nar1',.40,2.72),(A('o2',.12),'nar1',3.62,6.52),(A('o3',.35),'nar1',7.98,9.56),(A('o3',2.05),'nar1',10.26,12.20),(A('o4',.95),'nar1',13.68,14.68),(A('o5',.08),'nar1',15.58,16.88),(A('o5',1.45),'nar1',17.18,18.12),(A('o5',2.90),'nar1',18.56,19.24),(A('o6',.62),'nar1',20.18,21.56),(A('o7',.40),'nar1',22.46,23.50),(A('o7',2.35),'nar1',24.51,26.05),(A('o8',.18),'slit',.30,3.16),
(A('n1',.15),'nar2',.14,2.68),(A('n1',3.0),'nar2',3.50,4.80),(A('n2',.12),'nar2',8.62,10.05),(A('n3',.08),'nar2',11.02,12.68),(A('n3',1.95),'nar2',13.10,14.63),(A('n3',3.56),'nar2',15.38,16.40),(A('n4',.18),'nar2',17.58,19.67),(A('n4',2.42),'nar2',20.50,22.71),(A('n4',4.88),'nar2',23.66,24.80),(A('n5',.85),'nar2',26.19,27.42),(A('n6',1.72),'nar2',28.54,30.44),
(A('y1',.35),'nar3',0,1.08),(A('y1',1.75),'nar3',1.98,3.80),(A('y2',.25),'nar3',4.92,6.48),(A('y3',.32),'nar3',9.18,10.62),(A('y4',.15),'mayor2',.16,1.85),(A('y5',.12),'inky2',.40,1.12),(A('y6',.12),'mayor2',3.36,4.86),(A('r0',.25),'nar3',11.56,15.0),(A('r1',.2),'nar3',15.96,18.24),(A('r1',2.6),'nar3',18.62,20.12),(A('r2',.10),'nar3',20.62,21.96),(A('r2',1.75),'nar3',22.54,24.0),(A('r3',.85),'mayor2',6.06,8.36),(A('r3',3.25),'mayor2',8.81,10.44),(A('r4',.10),'inky2',2.10,3.44),(A('r5',.25),'nar3',25.10,26.92),(A('r6',.25),'nar3',27.42,28.88)]
'''
i=cs.index("VO=[");cs=cs[:i]+NEW+cs[i:].replace("\nvo=np.zeros(N)","\nVO=VO1+VO\n_C={}\ndef snug(t,f_,a,b):   # widen each cut until it really starts and ends in silence\n    if f_ not in _C:_C[f_]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo4/{f_}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)\n    x=_C[f_];q=lambda s:float(np.sqrt((x[max(0,int(s*16000)):int(s*16000)+240]**2).mean()+1e-12));a0,b0=a,b\n    while a>.01 and a0-a<.34 and (q(a)>.004 or q(a-.03)>.004):a-=.01\n    while b-b0<.34 and b<len(x)/16000-.02 and (q(b)>.006 or q(b+.03)>.006):b+=.01\n    a=max(0,a-.015);print(f_,round(a0,2),'->',round(a,2),'|',round(b0,2),'->',round(b+.01,2));return (max(0.,t-(a0-a)),f_,a,b+.01)\nVO=[snug(*q) if q[1] in('nar1','nar2','nar3','mayor2','inky2','slit','nar','gran') else q for q in VO]\n_e=-9\nfor t,f_,a_,b_ in sorted(VO):\n    if t<_e-.02:print('OVERLAP',f_,a_,round(_e-t,2))\n    _e=t+b_-a_\nvo=np.zeros(N)",1)
a="a*=.135/np.sqrt((a[np.abs(a)>.02]**2).mean());p=int(t*sr)";assert cs.count(a)==1
cs=cs.replace(a,"a=level(a) if f_=='nar1' and 13.3<s_<13.8 else a;a*=.135/np.sqrt((a[np.abs(a)>.02]**2).mean());p=int(t*sr)")
a="vo=np.zeros(N);W={}";assert cs.count(a)==1
cs=cs.replace(a,"""def level(a):   # ride the fader: the end of the line is as loud as the start
    w=int(.11*sr);e=np.sqrt(np.convolve(a*a,np.ones(w)/w,'same'))+1e-6;pk=np.percentile(e,92);g=np.clip(pk/e,1,7.5)**.86;g=np.where(e<pk*.035,np.minimum(g,2.),g);k=int(.05*sr);g=np.convolve(g,np.ones(k)/k,'same');return a*g
vo=np.zeros(N);W={}""")
a="duck=1/(1+e*24)";assert cs.count(a)==1
cs=cs.replace(a,"""duck=1/(1+e*24)
if 1:   # from the take-off to the billboard the music holds steady under the voices
    ta,tb=A('mi',.62),E_('mm');u=np.arange(N)/sr;m_=np.clip((u-ta)/.25,0,1)*np.clip((tb+.4-u)/.4,0,1);soft=np.convolve(np.pad(1/(1+e*3.2),(6615,6615),'edge'),np.ones(13230)/13230,'same')[6615:-6615][:N];duck=duck*(1-m_)+soft*m_
    for i,(x,q) in enumerate(zip(np.arange(A('mj'),E_('mm')-.2,1.36),([45,52,57,64],[41,48,57,60],[48,55,60,64],[43,50,59,62])*3)):[add((np.sin(2*np.pi*n(f)*B(1.7)+.6*np.sin(2*np.pi*n(f)*B(1.7)))+.4*np.sin(2*np.pi*n(f)*1.004*2*B(1.7)))*np.minimum(1,B(1.7)*5)*np.minimum(1,(1.7-B(1.7))*3),x,.030 if x<A('mm')-.1 else .020,mu) for f in q]
    air(A('mj'),E_('mm'),.05,150,1500)
    wv=mu[int(ta*sr):int(tb*sr)];w_=int(.45*sr);en=np.sqrt(np.convolve(wv*wv,np.ones(w_)/w_,'same'))+1e-6;tg=np.percentile(en,70);mu[int(ta*sr):int(tb*sr)]=wv*np.clip(tg/en,.7,2.6)**.8*(1+.95*np.clip((np.arange(len(wv))/sr)/.4,0,1)*np.clip((len(wv)/sr-np.arange(len(wv))/sr-2.2)/.8,.25,1))""")
exec(compile(cs,'partsound','exec'))
