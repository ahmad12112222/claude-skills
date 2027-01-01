"""Sound for clip ten: crickets, tea, and bubble wrap that does not pop."""
import sys;NAME='c10';exec(open('sndkit.py').read())
warm=((48,55,60,64),(45,52,60,64),(41,48,57,60),(43,50,59,62));sad=((45,52,57,60),(41,48,57,60));party=((48,60,64,67),(41,57,60,65));pz=((45,57,60,64),(41,57,60,65));spy=((45,57,60,64),(45,57,60,63),(41,57,60,65),(40,56,59,64));jl=((48,60,64,67),(43,59,62,67),(45,60,64,69),(41,57,60,65))
C=lambda k:CUE[k][2]-CUE[k][1]
e=At('v1')
for q in np.arange(.3,e,.9):[tone(q+.07*j,4300,4300,.05,.006) for j in range(3)] if not(At('s5_')<q<At('s6_') or At('s9_')<q<At('s11_') or At('s12_')<q<At('s14_')) else 0
seq(0,At('s5_'),warm,(76,None,None,79,None,None,84,None,83,None,79,None,None,None,None,None),.36,.05,.020,.028,1.5)
breath(At('s2_',.40),.5,.05,1);[tick(At('s2_',C('tea')+.34+.2+.28*j),.09,1900) for j in range(6)]
seq(At('s5_'),At('s6_'),party,(84,None,88,None,86,None,84,None),.20,.05,.014,.014,.3);z=nz(L_['s5_'],300,1500);add(z*(.5+.5*np.abs(np.sin(np.arange(len(z))/sr*9))),At('s5_'),.028)
seq(At('s6_'),At('s8_'),sad,(69,None,None,None,68,None,None,None),.42,.04,.018,.026,1.8)
seq(At('s8_'),At('s15_'),((48,55,60,64),(53,57,60,65),(45,52,60,64),(43,50,59,62)),(76,None,79,None,84,None,None,83,81,None,79,None,76,None,None,None),.30,.06,.024,.038,1.5);laugh(At('s9_',.9),.03);bell(At('s13_',.1),84,.02);bell(At('s13_',.30),88,.018)
pop(At('s15_',.35),.07,520);seq(At('s16_'),At('s17_'),spy,(69,None,72,76,None,75,None,72),.19,.11,.026,.032,.28);wh(At('s16_',1.13),.07,.25);tick(At('s16_',1.16),.08,900);seq(At('s17_'),e,party,(72,None,None,76,None,None,71,None),.28,.08,.022,.028,.4);[tone(At('s18_',.1+.45*j),900+60*(j%2),1200,.16,.012) for j in range(int(L_['s18_']/.45))]
# Saturday
[snr(q,.045) for q in np.arange(At('v1',.1),At('v1')+L_['v1']-.9,1.5)];seq(At('v1'),At('v7'),spy,(69,None,72,76,None,75,None,72,69,None,71,72,None,76,None,None),.18,.13,.028,.036,.26);[drum(q,.12) for q in np.arange(At('v1'),At('v7'),.72)]
rr_=np.random.default_rng(3);[tick(At('v3',.15+rr_.random()*.5),.05,1500+rr_.random()*1800) for _ in range(46)];[breath(At('v5',.10+.41*j),.2,.016,1) for j in range(3)];snr(At('v6',.1),.045);pop(At('v6',.62),.05,600)
wh(At('v7',.55),.05,.14);thud(At('v7',.70),.06,150);[tick(At('v7',C('press')+.5+.1),.0,900)]
bell(At('v8',.02),96,.03);tone(At('v8',.0),2000,9000,.10,.02);seq(At('v8',.08),At('v10',L_['v10']-.05),jl,(84,88,91,None,89,88,None,84,86,89,93,None,91,88,86,None),.14,.10,.030,.046,.22);[boing(At('v8',.22+.45*j),.03,320,.2) for j in range(3)]
wh(At('v11',.0),.12,.12,800,6000);pluck(56,At('v11',.10),.06,1.6);tone(At('v11',.4),70,66,L_['v11']+L_['v12']-.4,.07)
pz_=((45,52,57,60),(44,52,56,59));bass(33,At('v13',.02),.24);seq(At('v13'),At('v17'),pz_,(None,None,76,None,None,75,None,None),.26,.14,.024,.030,.5);[thud(At('v14',.06+.0*j),.16,110) for j in range(1)];bubble(At('v14',.30),.0);[tick(At('v15',.12+.43*j),.04,500) for j in range(2)];bell(At('v16',C('pop')+.16),91,.03)
rk=At('v17');seq(rk,At('v18'),((45,57,60,64),(43,55,59,62)),(69,72,74,75,76,None,79,76),.17,.20,.032,.044,.24);[drum(q,.24) for q in np.arange(rk,At('v18')-.1,.34)];pop(At('v17',.12+C('nice')+.16),.06,520);boing(At('v18',.03),.08,200,.36);thud(At('v18',.05),.14,90)
tone(At('v18',.3),64,60,L_['v18']+L_['v19']-.3,.06);[tick(At('v19',d),.03,1600) for d in(.02,.45,.90)];pluck(57,At('v20',.05),.04,1.2);pluck(56,At('v20',.75),.04,1.4)
T=C('hide')+.45;wh(At('v20',T-.05),.12,.2,300,2600);thud(At('v20',T+.16),.18,140);bell(At('v20',T+.17),72,.03);[bass(m,At('v21',.02+.18*j),.20) for j,m in enumerate((36,43,36))];[pluck(m,At('v21',.02+.18*j),.05,.5) for j,m in enumerate((72,79,84))];tick(At('v21',.95),.26,1500);tick(At('v21',.97),.16,2400);[pluck(m,At('v21',1.25),.030,1.) for m in(48,60,64,67)]
say_all([('night','s1',.10),('tea','s2_',.06),('remote','s2_',.06+C('tea')+.30),('work','s2_',.06+C('tea')+.30+C('remote')+.28),('pick','s3_',.14,1.1),('room','s4_',.10,1.1),('asks','s5_',C('room')-1.0+.34,1.1),('years','s6_',.06,1.1),('there','s6_',.06+C('years')+.28,1.1),('home','s8_',.08,1.1),('oneday','s9_',.08,1.1),('whole','s10_',.06,1.1),('lamp','s11_',.16,1.1),('lenhi','s15_',.05,.75),('chim','s16_',.05),('even','s17_',.10,1.1),('wave','s17_',.10+C('even')+.34),('good','s18_',.10),('sat','v1',.05),('sofa','v1',.05+C('sat')+.20),('rem','v2',.06),('four','v3',.06),('wrap','v4',.06),('cross','v5',.15),('take','v6',.06),('press','v7',.06),('sock','v7',.06+C('press')+.50),('six','v8',.10),('waited','v9',.08),('cheer','v10',.05),('empty','v11',.14),('mum','v12',.12,1.2),('she','v13',.06),('shoes','v14',.05),('shop','v15',.06),('pop','v16',.10),('nice','v17',.12,1.1),('turn','v17',.12+C('nice')+.30,1.1),('hear','v18',.42,1.1),('hide','v20',.12,1.15)])
finish(sys.argv[1])
