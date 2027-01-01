"""Sound for clip seven."""
import sys;NAME='c7';exec(open('sndkit.py').read())
CHS=((48,60,64,67),(43,59,62,67),(45,60,64,69),(41,57,60,65));lo=((45,57,60,64),(41,57,60,65));spy=((45,57,60,64),(45,57,60,63),(41,57,60,65),(40,56,59,64));nar_=((45,57,60,64),(41,57,60,65),(43,59,62,65),(40,56,59,64))
def slam(t,g=.16):thud(t,g,95);tick(t,g*.5,800);wh(t-.08,.04,.14,400,4000)
def coo(t,g=.05):x=B_(.55);add(np.sin(2*np.pi*np.cumsum(420+60*np.sin(2*np.pi*3.4*x)+25*np.sin(2*np.pi*26*x))/sr)*np.sin(np.pi*x/.55)**.7,t,g)
def crun(t,g=.05):z=nz(.16,900,5200);add(z*np.exp(-np.arange(len(z))/sr*16)*(.6+.4*np.sin(np.arange(len(z))/sr*520)),t,g)
def wind(a,d,g=.02):z=nz(d,180,900);add(z*(.6+.4*np.sin(np.arange(len(z))/sr*1.7)),a,g)
wind(0,At('t14'),.014);seq(0,At('t3'),spy,(69,None,72,76,None,75,None,72,69,None,71,72,None,76,None,None),.20,.13,.030,.040,.28);[drum(q,.13) for q in np.arange(0,At('t3')-.1,.80)];[slam(At('t2',d)) for d in(.10,.85,1.60,2.35)]
seq(At('t3'),At('t9'),jol,(76,79,84,None,83,79,None,76,77,81,84,None,83,None,79,None),.19,.12,.030,.040,.28);[crun(At('t3',.05+.2*j)) for j in range(3)];jingle=lambda t:[bell(t+.03*j,100+2*(j%3),.02) for j in range(5)];jingle(At('t3',1.1));pop(At('t3b',.34),.10,300);thud(At('t3b',.72),.14,120);boing(At('t3b',.36),.05,240,.4)
[tick(At('t4',.1+.14*j),.02,3200+300*(j%2)) for j in range(8)];coo(At('t4b',.20),.06);tone(At('t4b',.02),150,148,.8,.03)
pop(At('t5',.33),.07,520);[tick(At('t5',.64+.05*j),.04,500+60*j) for j in range(6)];tone(At('t5',.62),180,330,.32,.05);x=B_(.5);add(np.sin(2*np.pi*np.cumsum(300+900*(x/.5)**1.5)/sr)*np.sin(np.pi*x/.5),At('t5',.90),.07);wh(At('t5',.92),.14,.36,300,4500);thud(At('t5',1.30),.32,68);crun(At('t5',1.31),.18);pop(At('t6',.06),.06,520);bass(36,At('t8',.02),.14)
noir=((45,55,60,64),(41,55,60,63));seq(At('t9'),At('t12a'),noir,(76,None,None,75,None,None,72,None,69,None,None,None,71,None,None,None),.24,.12,.026,.036,.7);tick(At('t9',.9),.10,1400);thud(At('t10',.05),.16,80);[tick(At('t11',.05+.22*j),.045,1500-400*(j%2)) for j in range(6)]
for n,m in(('t12a',84),('t12b',86),('t12c',88)):slam(At(n,.02),.10);bell(At(n,.04),m,.04)
seq(At('t12d'),At('t14'),lo,(72,None,71,None,69,None,68,None),.24,.09,.022,.030,.5);bell(At('t12d',.05),81,.03)
wind(At('t14'),L_['t14']+L_['t15']+L_['t16'],.030);seq(At('t14'),At('t15'),nar_,(76,None,None,None,72,None,None,None,71,None,None,None),.34,.08,.020,.030,1.4);tone(At('t15',.5),1800,1790,.9,.012);tone(At('t16',.05),110,107,1.6,.05);pop(At('t16',.13),.05,420);pop(At('t16',.35),.05,520);pluck(75,At('t16',.64),.05,1.4);[pluck(m,At('t16',.9+.0*j),.03,1.4) for j,m in enumerate((57,60,64))]
say_all([('sunday','t1',.06),('man','t2',.05),('arrest','t3',.05),('tickle','t4',.05),('len','t5',.05),('found','t6',.06,1.15),('wife','t7',.06,1.05),('sorry','t8',.16,1.15),('post','t9',.04),('who','t10',.08,1.1),('twenty','t11',.06),('tea','t12a',.06),('warm','t12d',.20),('toy','t13',.08,1.1),('half','t14',.06),('notice','t15',.06),('quiet','t16',.16)])
finish(sys.argv[1])
