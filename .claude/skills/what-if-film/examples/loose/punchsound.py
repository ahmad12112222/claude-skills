import re
s=open('sound3.py').read();h=s[:s.index('# school')]
DU=eval(re.search(r'DU=(dict\(.*?\))',open('punchfilm.py').read()).group(1));O='p1 p2 p3 p4 p5 p6 p7 p8 p9 pa'.split();T0={};c=0
for k in O:T0[k]=c;c+=round(DU[k]*30)/30
h=h.replace("import timing as TL","");exec(h.split('\nA=lambda')[0].replace('END=30.4',f'END={c+.05}'))
A=lambda k,d=0.:T0[k]+d;_=None;HT=.15
bed(0,A('p6'),200,2600,.010);school(0,A('p2'),.09);bed(A('p7',.3),END,200,2000,.008)
[step(.12+.31*i,.30) for i in range(8)];[step(.27+.31*i,.14) for i in range(7)];[whoosh(.1+.13*i,.16,.06,500,3200) for i in range(7)]
whoosh(A('p2',.18),.35,.22,120,900);boom(A('p2',.24),.20,55,6);whoosh(A('p2',.46),.16,.14,600,3200)
boom(A('p3',.10),.18,70,9);whoosh(A('p3',.5),.16,.14,400,2600);whoosh(A('p4',.44),.16,.16,600,3600);[tick(A('p4',1.42),.06)]
whoosh(A('p5')-.05,.18,.16,500,4200);pop(A('p5',.22),.5);tick(A('p5',.55),.05)
whoosh(A('p6',.30),.30,.26,150,1100);stretch(A('p6',.36),.30,.16,160,520)
whoosh(A('p7',.03),.14,.5,500,5200);clap(A('p7',HT),.9);boom(A('p7',HT),.85,58,5);whoosh(A('p7',HT+.03),.2,.25,300,2600)
boom(A('p7',HT+.23),.60,120,9);crack(A('p7',HT+.23),.22,26,.35,(500,5200));[tick(A('p7',HT+.30+.055*i),.09*(.8**i)) for i in range(9)];boom(A('p7',HT+.36),.16,190,16);boom(A('p7',HT+.47),.09,210,18)
[drip(A('p8',.2+.27*i),.07) for i in range(5)];stretch(A('p8',.2),1.6,.07,90,170);whoosh(A('p8',.6),.16,.08,600,3000)
stretch(A('p9',.06),.40,.20,120,620);pop(A('p9',.46),.34);boom(A('p9',.46),.32,62,7);stretch(A('p9',.48),.26,.14,420,260);tick(A('p9',.60),.10)
[whoosh(A('pa',x),.12,.16,700,3600) for x in(.18,.31,.44,.57,.70)];boom(A('pa',1.30),.12,70,8);stretch(A('pa',1.28),.25,.07,260,420);step(A('pa',1.92),.24);step(A('pa',2.10),.18);whoosh(A('pa',2.15),.18,.08,500,2600)
MI=[[45,48,52],[44,48,52]];song(0,A('p5',.20),MI,126,(0,_,_,1,0,_,2,_),.055,mar,.10,.12);pad(A('p2'),A('p5',.2),[n(x) for x in(33,40,45)],.05);pad(A('p8'),A('p9',.4),[n(x) for x in(38,45,53)],.07)
song(A('p9',.46),END,[[45,52,57],[41,48,57]],126,(0,2,1,2,0,2,1,3),.05,mar,.13,.12);pad(A('p9',.46),END,[n(x) for x in(33,45,52,57)],.06)
VO=[(.02,'nar',0,2.60),(A('p3'),'brock',0,1.75),(A('p4',.10),'inky',.12,1.80),(A('p8',.10),'nar',4.55,5.72),(A('p8',1.40),'nar',6.62,7.42),(A('pa',.62),'nar',8.48,9.96),(A('pa',2.42),'nar',10.78,11.72)]
vo=np.zeros(N);W={}
for t,f,s,e in VO:
    if f not in W:W[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/{f}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    a=W[f][int(s*sr):int(e*sr)].astype(float).copy();k=int(.012*sr);a[:k]*=np.linspace(0,1,k);a[-k*3:]*=np.linspace(1,0,k*3);a*=.125/np.sqrt((a[np.abs(a)>.02]**2).mean());p=int(t*sr);a=a[:N-p];vo[p:p+len(a)]+=a
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');duck=1/(1+e*13);m=vo*1.55+fx[:N]*.62*(.45+.55*duck)+mu[:N]*.75*duck;m=np.tanh(m*1.15)/1.05;m[-int(.25*sr):]*=np.linspace(1,0,int(.25*sr));w=wave.open('punch.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(m,-1,1)*32000).astype('<i2').tobytes());w.close();print('sound',round(c,2),{k:round(v,2) for k,v in T0.items()})
