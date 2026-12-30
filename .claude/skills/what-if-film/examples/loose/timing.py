import json,sys,numpy as np,os
L_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lie')
CUTS=[('a1',0),('a2',1.15),('a3',2.05),('a4',3.0),('a5',4.75),('a6',5.6),('a7',6.25),('a8',7.2),('a9',7.9),('b1',9.35),('b2',10.65),('b3',11.45),('b4',13.1),('b5',14.3),('b6',15.45),('b7',17.2),('b8',18.15),('c1',19.0),('c2',20.95),('c3',22.8),('c4',24.15),('c5',25.4),('c6',26.45),('c7',27.7),('c8',28.95),('end',30.4)]
FPSr=lambda t:round(t*30)/30
START={n:FPSr(t) for n,t in CUTS};DUR={a[0]:FPSr(b[1])-FPSr(a[1]) for a,b in zip(CUTS[:-1],CUTS[1:])}
PH=json.load(open(L_+'/phr.json'))
VO=[(.25,'g1',18),(1.72,'g1',19),(2.85,'g1',20),(5.0,'g1',21),(6.35,'g1',22),(8.35,'g1',25),(9.55,'g2',25),(11.75,'g2',26),(15.6,'crane',3),(19.15,'g3',13),(20.95,'g3',14),(22.85,'g3',20),(25.35,'g3',21)]
L={f'{f}{i}':tuple(PH[f][i][1:3]) for _,f,i in VO};AT={f'{f}{i}':t for t,f,i in VO}
off=lambda shot,line:AT[line]-START[shot]
p=os.path.dirname(os.path.abspath(__file__))+'/env.json'
if not os.path.exists(p):
    import subprocess;E={}
    for k in('crane',):
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{L_}/vo/{k}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(a)//160;r=np.sqrt((a[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(3)/3,'same');E[k]=(r/np.percentile(r,96)).round(3).tolist()
    json.dump(E,open(p,'w'))
ENV=json.load(open(p))
WINS=[(390,220,1.),(680,700,1.05),(1076,150,1.25),(380,716,1.05),(686,200,1.05),(1540,150,1.6),(1080,680,1.3),(1550,720,1.7)]
if __name__=='__main__':
    for t,f,i in VO:print(t,PH[f][i])
