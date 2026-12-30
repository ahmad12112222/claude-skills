import re
s=open('sound3.py').read();h=s[:s.index('# school')]
h=h.replace("import timing as TL","");exec(h.split('\nA=lambda')[0].replace('END=30.4','END=16.7').replace('exec(\'','exec(\''));n_=0
DU=eval(re.search(r'DU=(dict\(.*?\))',open('folkfilm.py').read()).group(1));O='f1 f2 f3 f4 f5 f6 f7 f8 f9 g1 g2'.split();T0={};c=0
for k in O:T0[k]=c;c+=DU[k]
A=lambda k,d=0.:T0[k]+d;_=None
school(0,.95,.10);bed(0,END,200,2600,.010);boom(A('f1',.90),.45,80,8);glass(A('f1',.95),.9);[tick(A('f1',1.2+.07*i),.06) for i in range(6)];whoosh(A('f1',1.1),.3,.22,400,3500)
[whoosh(A(k)-.06,.18,.22,500,4200) for k in O[1:]]
for k,L_ in dict(f2=(.1,.5,.85),f3=(.12,.52,.82),f4=(.1,.55),f5=(.12,.26,.4,.66),f6=(.1,.55),f7=(.08,.44),f8=(.12,.52),f9=(.42,.62),g1=(.3,.55,.95,1.35),g2=(.4,.62)).items():[whoosh(A(k,x),.14,.10,500,3000) for x in L_]
pop(A('f2',.02),.2);boom(A('f3',.14),.28,70,9);boom(A('f9',.62),.26,75,9);pop(A('f7',.08),.16);drip(A('g1',1.4),.10);pop(A('g2',.64),.26)
MJ_=[[60,64,67],[57,60,64]];MI=[[57,60,64],[56,59,64]]
song(0,.92,MJ_,132,(0,1,2,3),.045,mar,.07,.08);song(A('f2'),A('g1'),MI,132,(0,_,2,_,1,_,2,_),.05,mar,.08,.09);song(A('g1'),A('g1',1.3),MI,132,(0,2,1,2,0,2,1,3),.04,mar,.10,.10);song(A('g2',.62),END,MJ_,132,(0,2,4,3),.05,mar,.07,.08)
m=np.tanh((fx[:N]*.62+mu[:N]*.8)*1.15);m[-int(.3*sr):]*=np.linspace(1,0,int(.3*sr));w=wave.open('folk.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(m,-1,1)*32000).astype('<i2').tobytes());w.close();print('sound',c,round(float(np.abs(m).max()),2),[round(float(np.sqrt((m[int(i*sr):int((i+2)*sr)]**2).mean())),3) for i in range(0,16,2)])
