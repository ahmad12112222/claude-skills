t=open('part3sound.py').read()
i=t.index("# ================= the flats");j=t.index("_C={}\ndef snug")
head=t[:i].replace('part three: the flats, under the road, the building site and the last train','part four: the desert of lost things, the giant and the old story').replace('part3.wav','part4.wav').replace("open('part3.py')","open('part4.py')")
tail=t[j:].replace('vo7/','vo8/').replace('part3.wav','part4.wav')
body=r'''
def scr(t,g):screech(t,.5,g);stretch(t,g*.7,.5,700,300)
def flute(t,m,d,g):b=B(d);f=n(m)*(1+.006*np.sin(b*33)*np.minimum(1,b*2)-.05*np.exp(-b*18));p=2*np.pi*np.cumsum(f)/sr;add((np.sin(p)+.22*np.sin(2*p)+.05*np.sin(3*p))*np.minimum(1,b*14)*np.minimum(1,(d-b)*6)+.10*nm(flt(nz(d)[:len(b)],1200,5200))*np.minimum(1,b*14)*np.minimum(1,(d-b)*6),t,g)
def quake(t,d,g):b=B(d);add(nm(flt(nz(d)[:len(b)],28,170))*np.minimum(1,b*3)*np.minimum(1,(d-b)*3),t,g)
WH=lambda t,d,g:whoosh(t,d,g,300,4200)
wind_(A('e1'),A('ei',.4),.035);[bell(A('e1',.3+.31*q),n(m),.045,2.2) for q,m in enumerate((81,84,88,_,86,84,81,_,79,84,88,91,93)) if m];pad(A('e1'),A('e5'),[n(x) for x in(45,52,57,64)],.07,.5)
knock(A('e1',.25),.35);tick(A('e1',.9),.25);[step(A('e2',.2+.42*q),.10) for q in range(5)];[mbox(A('e2',.4+.42*q),m,.05) for q,m in enumerate((76,79,81,_,84,81,79,_)) if m];[mbox(A('e3',.2+.5*q),m,.06) for q,m in enumerate((72,71,67,64))];stretch(A('e3',.6),.04,.4,180,130)
fallw(A('e4'),A('e4',.36),.06);hit(A('e4',.36),.8,60);boing(A('e4',.62),.16,190);boing(A('e4',1.1),.10,260);beat(A('e4',1.5),.4)
taiko(A('e5',.05),.7,48);drive(A('e5',.1),A('e7',.1),IN_,178,.055);mob(A('e5'),E_('e5'),.030,.12);crowd(A('e5'),E_('e6'),.035);siren(A('e5'),E_('e6'),.010);run_(A('e5'),E_('e5'),.05,.12)
[(WH(A('e6',x),.25,.35),hit(A('e6',x+.2),.7,54+5*q),koto(A('e6',x+.2),n(57+q*4),.16)) for q,x in enumerate((.12,.52,.92,1.32))];snip(A('e6',1.15),.35)
pad(A('e7'),E_('ea'),[n(x) for x in(33,40,41,47)],.085,.4);[beat(A('e7',.5+.85*q),.30) for q in range(4)];stretch(A('e7',.2),.05,.6,80,140);[mbox(A('e8',.1+.36*q),m,.045) for q,m in enumerate((69,_,68,69,_,65)) if m];tick(A('e8',2.1),.3)
hit(A('e9',.05),.9,46);tear(A('e9',.1),.4,.6);[bell(A('e9',.3+.2*q),500-40*q,.04,6) for q in range(4)];hit(A('eb',.10),1.1,40);tear(A('eb',.15),.5,.8);splash(A('eb',.5),.5);[step(A('eb',.9+.2*q),.2) for q in range(4)];boing(A('eb',1.6),.08,120)
[mbox(A('ec',.1+.33*q),m,.065) for q,m in enumerate((81,84,83,80,76,_,81,_,80)) if m];pad(A('ec'),A('ed'),[n(x) for x in(33,40,45,48)],.07,.3);[stretch(A('ec',1.5+.22*q),.05,.4,60+10*q,120) for q in range(5)]
drive(A('ed'),A('ef'),IN_,196,.070);rise(A('ed'),A('ed',1.3),.10,60,260);[whoosh(A('ed',.2+.3*q),.9,.40,120,1500) for q in range(10)];water(A('ed',.6),E_('ee'),.075);mob(A('ed'),E_('ee'),.034,.10);[yell(A('ee',.1+R.uniform(0,1.5)),.14,R.uniform(240,640),.5,.2) for _ in range(9)];[knock(A('ee',.15+.30*q),.30) for q in range(6)]
bed(A('ef'),A('ef',1.7),60,240,.06);[tick(A('ef',.2+.33*q),.14) for q in range(5)];hit(A('ef',1.72),1.2,44);[tick(A('ef',1.74+.03*q),.22) for q in range(26)];pad(A('ef',1.72),E_('eg'),[n(x) for x in(33,45,52,54)],.10,.1);[bell(A('ef',1.74+.05*q),900+90*q,.045,4) for q in range(12)];[beat(A('eg',.2+.55*q),.36) for q in range(3)];tick(A('eg',.92),.5)
drive(A('eh'),A('ei',.3),FL,190,.085);run_(A('eh'),E_('eh'),.05,.20);mob(A('eh'),E_('eh'),.030,.12);[boing(A('eh',.18+.44*q),.07,220+20*q) for q in range(5)]
hit(A('ei',.45),.7,42);pad(A('ei',.3),E_('ek'),[n(x) for x in(28,33,39,40)],.110,.5);[step(A('ei',.1+.29*q),.12+.03*q) for q in range(9)];rise(A('ei',.2),E_('ei'),.05,300,70);[step(A('ej',.12+.48*q),.40) for q in range(3)];[stretch(A('ej',.2+.35*q),.05,.4,140,60) for q in range(4)];bed(A('ei'),E_('eq'),60,420,.045,.3,.4)
DN=lambda t,m:(bell(t,n(m),.13,1.5),bell(t,n(m-12),.09,1.),boom(t,.5,48,4))
stretch(A('ek',.1),.05,.5,220,90);DN(A('ek',.74),69);[tick(A('ek',.78+.04*q),.10*(1-q/22)) for q in range(20)];DN(A('el',.42),68);tick(A('el',.36),.4);knock(A('el',1.2),.3);DN(A('em',1.5),64);[tick(A('em',.10+.082*q),.20) for q in range(17)];rise(A('em'),A('em',1.5),.05,400,60)
WH(A('en',.1),.5,.55);[whoosh(A('en',.1+.12*q),.2,.2,1200,7000) for q in range(3)];hit(A('en',.62),1.3,40);snip(A('en',.62),.6);bell(A('eo',.02),1900,.10,2.2);bell(A('eo',.02),2870,.05,3);DN(A('eo',.5),62);wind_(A('eo'),E_('eo'),.05)
pad(A('eo',.8),A('ep',1.6),[n(x) for x in(33,40,46)],.09,.3);[beat(A('ep',.1+.42*q),.34) for q in range(4)];step(A('ep',.4),.3);hit(A('ep',1.62),1.2,42);whoosh(A('ep',1.60),.9,.8,160,3800);wind_(A('ep',1.6),E_('eq'),.13);fallw(A('eq',.4),E_('eq'),.05);rise(A('eq'),A('eq',.8),.06,200,700)
# ---- the same picture as this morning
RN=lambda a,b,g:(bed(a,b,900,7000,g,.12,.6,.12),bed(a,b,120,600,g*.45,.2,.3,.12))
RN(A('er'),A('f1',1.2),.048);[drip(A('er',.3+.41*q),.06) for q in range(26)];pad(A('er'),A('f1',1.0),[n(x) for x in(41,48,53,57)],.075,.8);SAD=((72,.2),(71,1.),(69,1.8),(64,2.7),(65,3.7),(64,4.6),(60,5.6),(64,7.1),(62,7.9),(60,8.7),(57,9.6));[mbox(A('er')+x,m,.075) for m,x in SAD];tick(A('er',2.9),.12);stretch(A('er',2.7),.04,.4,160,90)
# ================= the giant
[step(A('f1',.15+.45*q),.12) for q in range(6)];[(tick(A('f1',1.45+.10*q),.25),bell(A('f1',1.45+.10*q),n(m),.05,2.4)) for q,m in enumerate((69,72,76,81,84,88,91,93))];pad(A('f1',1.4),A('f5'),[n(x) for x in(45,52,57,61)],.08,.6)
quake(A('f2',.2),2.6,.5);[boom(A('f2',.25+.30*q),.55,38+q,5) for q in range(8)];horn_=lambda t,m,d,g:(add(sum(np.sin(2*np.pi*n(m)*k*B(d))/k**1.3 for k in range(1,8))*np.minimum(1,B(d)*3)*np.minimum(1,(d-B(d))*2),t,g,mu));horn_(A('f2',.9),33,2.6,.10);horn_(A('f2',1.4),40,2.2,.08);horn_(A('f2',1.9),45,2.4,.07);[crack(A('f2',.4+.27*q),.14,14,.2) for q in range(8)]
whoosh(A('f3',.4),.8,.45,70,700);boom(A('f3',.95),.8,40,4);stretch(A('f3',.5),.09,.7,70,45);[flute(A('f3',.3)+x,m,d,.055) for x,m,d in((0,69,.8),(.8,72,.5),(1.3,71,1.2),(2.6,64,1.0),(3.6,69,.5),(4.1,76,.9),(5.0,74,1.2))]
stretch(A('f5',.4),.08,.5,45,70);boom(A('f5',1.0),.5,44,4);tick(A('f5',.5),.2);whoosh(A('f6',.05),.5,.6,60,900);hit(A('f6',.46),1.25,36);quake(A('f6',.4),.9,.35);step(A('f6',1.2),.25);knock(A('f6',1.45),.25);whoosh(A('f6',1.8),.9,.35,90,600);pad(A('f5'),A('f7',2.6),[n(x) for x in(41,48,53,57)],.075,.6);[bell(A('f6',1.5+.18*q),n(m),.045,2) for q,m in enumerate((77,81,84,89,93,96))]
whoosh(A('f7',2.3),1.1,.45,60,700);water(A('f7',2.3),A('g1',.3),.05);wind_(A('f5'),A('g1'),.030)
# ================= the old story: a flute, a drum and paper
PS=lambda t,g=.12:(whoosh(t,.22,g,900,7000),tick(t,g*.6))
[PS(A(k),.16) for k in 'g1 g2 g3 g4 g5 g6 g7 g8 g9'.split()];bed(A('g1'),E_('g9'),90,500,.05,.3,.4);bed(A('g1'),E_('g9'),2500,7000,.006,.3,.4);[taiko(A('g1',.1+.7*q),.5,46) for q in range(3)];[flute(A('g1')+x,m,d,.075) for x,m,d in((.9,69,.7),(1.6,70,.35),(1.95,69,1.0),(3.3,64,.9),(4.4,65,.4),(4.8,64,1.3))]
pad(A('g1',.4),A('g5'),[n(x) for x in(33,34,40)],.09,.6);stretch(A('g2',.3),.08,1.1,60,95);whoosh(A('g2',1.45),.55,.5,80,900);hit(A('g2',2.02),.6,40);WH(A('g2',2.0),.3,.4);tick(A('g2',2.55),.35);[(taiko(A('g3',x),.36,50-3*q),whoosh(A('g3',x-.05),.25,.4,400,5000),tick(A('g3',x+.55),.22)) for q,x in enumerate((.30,.70,1.05,1.36))]
[taiko(A('g4',.35+.1*q),.18+.04*q,54) for q in range(4)];snip(A('g4',.56),.35);quack(A('g4',.62),.10,420,.3);stretch(A('g4',1.15),.09,.4,60,110);bell(A('g4',1.8),n(46),.12,1.3);bell(A('g4',1.8),n(47),.10,1.3);[tick(A('g4',1.8+.04*q),.10) for q in range(9)]
[taiko(A('g5',x),.24,60) for x in np.arange(0,2.1,.17)];[koto(A('g5',.085+.17*q),n(m),.07) for q,m in enumerate((69,70,64,69,76,74,70,69,64,65,69,70))];mob(A('g5'),E_('g5'),.026,.09);[yell(A('g5',.1+.25*q),.16,R.uniform(300,700),.4,.3) for q in range(7)];snip(A('g5',.7),.4);snip(A('g5',1.5),.45);run_(A('g5'),E_('g5'),.05,.16)
step(A('g6',.12),.2);step(A('g6',.3),.25);u=B(.16);add(nm(flt(nz(.16)[:len(u)],300,3200)),A('g6',.48),.5);knock(A('g6',.63),1.0);boom(A('g6',.63),.8,90,8);knock(A('g7',.34),1.1);boom(A('g7',.34),.9,75,8);bell(A('g7',.34),360,.05,8);[tick(A('g7',.42+.07*q),.15) for q in range(3)]
[mbox(A('g8',.05+.27*q),m,.08) for q,m in enumerate((69,72,76,74,72,69))];pad(A('g8'),E_('g8'),[n(x) for x in(45,52,57,60)],.07,.3);pad(A('g9'),E_('g9'),[n(x) for x in(28,34,40)],.11,.2);stretch(A('g9',.1),.08,.9,50,70);hit(A('g9',1.12),1.25,40);bell(A('g9',1.12),n(58),.12,1.);[flute(A('g9',1.2),69,.8,.06)]
# ================= the curfew
wind_(A('h1'),A('h8'),.030);pad(A('h1'),A('h3',.2),[n(x) for x in(41,48,53,57,60)],.085,.8);[flute(A('h1',.1)+x,m,d,.06) for x,m,d in((0,69,.6),(.6,72,.6),(1.2,76,1.3),(2.5,77,.6),(3.1,76,.6),(3.7,72,1.0))];[(bell(A('h2',.10+.10*q),n(m),.06,1.6),whoosh(A('h2',.10+.10*q),.35,.10,2500,8000)) for q,m in enumerate((81,84,88,91,93,96))]
pad(A('h3'),A('h8',.2),[n(x) for x in(45,52,57,64)],.075,.8);whoosh(A('h4',.1),.6,.4,60,600);boom(A('h4',.68),.8,40,4);step(A('h4',1.1),.12);step(A('h4',1.4),.12);[(bell(A('h5',.67+.21*q),R.uniform(2300,3300),.045,8),tick(A('h5',.67+.21*q),.12)) for q in range(10)]
YES=((72,0),(76,.5),(77,1.),(81,1.6),(79,2.4),(76,3.1),(72,3.9));[(mbox(A('h6',.3)+x,m,.085),koto(A('h6',.3)+x,n(m),.05)) for m,x in YES];tick(A('h6',.2),.10);beat(A('h7',.7),.35);stretch(A('h7',1.2),.05,.3,200,260)
wind_(A('h8'),END,.055);siren(A('h8'),END,.018);siren(A('h8',.7),END,.010);crowd(A('h8'),END,.018);pad(A('h8'),END,[n(x) for x in(41,48,53,56)],.09,.6);[beat(A('h8',.3+.9*q),.34) for q in range(3)]
[taiko(A('h9',.35*q),.20+.03*q,48) for q in range(6)];step(A('h9',.45),.25);step(A('h9',.62),.25);quake(A('ha',.4),2.2,.45);[boom(A('ha',.5+.3*q),.7,40,5) for q in range(5)];horn_(A('ha',.6),33,2.0,.11);horn_(A('ha',.6),40,2.0,.09);horn_(A('ha',1.1),45,1.5,.09);[taiko(A('ha',.175*q),.45+.03*q,52) for q in range(13)];hit(A('ha',2.35),1.2,38)
bed(0,END,70,320,.045,.3,.4)
N9=lambda s,o,a,b:(A(s,o),'nar9',a,b);N0=lambda s,o,a,b:(A(s,o),'nar10',a,b);GI=lambda s,o,a,b:(A(s,o),'giant',a,b)
VO=[N9('e2',.12,0,3.68),N9('e3',.18,5.84,7.89),(A('e7',.40),'redblue',.24,3.36),(A('e8',.10),'hunt1',.16,2.12),(A('e9',.10),'hunt1',3.2,4.24),(A('ea',.02),'hunt2',.40,1.60),(A('eb',.20),'hunt2',2.5,4.45),(A('ec',.15),'doll',.16,1.84),(A('ec',2.0),'doll',2.0,2.72),(A('ef',.10),'eyes',.32,3.12),N9('eh',.25,9.44,11.55),N9('ei',.55,12.88,14.27),(A('ep',1.0),'inky5',4.45,5.0),(A('er',.55),'kasa2',.24,2.0),(A('es',.20),'inky5',5.76,7.68),N9('et',.40,15.76,17.28),N9('et',2.60,18.85,20.32),
N0('f2',1.05,0,1.76),N0('f3',.20,3.52,6.19),N0('f4',.40,7.6,8.51),GI('f7',.55,.46,4.0),GI('g2',.12,4.56,5.72),GI('g2',1.50,6.08,7.36),GI('g3',.22,8.16,9.48),GI('g4',.20,10.56,11.8),GI('g4',1.62,12.08,13.36),GI('g5',.12,13.76,15.72),GI('g6',.0,16.35,17.4),GI('g7',.13,17.6,18.44),GI('g8',.18,18.64,20.0),GI('g9',.22,20.56,22.28),
N0('h1',.30,12.92,14.75),N0('h2',.65,16.16,17.3),(A('h3',.35),'inky5',.24,1.08),(A('h3',1.6),'inky5',2.0,2.92),GI('h5',.12,22.56,24.0),GI('h5',1.72,24.24,25.16),GI('h6',.40,25.76,26.96),N0('h8',.45,18.6,20.27),N0('h9',.35,21.4,22.56)]
'''
open('part4sound.py','w').write(head+body+tail)
