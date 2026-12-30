"""Who broke the window?  Eleven quick shots of the cast reacting.  folkfilm.py OUT SCALE STEP shots"""
from film3 import *
DU=dict(f1=2.6,f2=1.2,f3=1.3,f4=1.2,f5=1.4,f6=1.2,f7=1.2,f8=1.3,f9=1.3,g1=2.2,g2=1.8);SH.clear()
P=lambda x,y:(lambda p,t:dict(p,x=x,y=y))
ARMS=D(lx=-.13,ly=-.25,lz=.30,rx=.13,ry=-.27,rz=.27)
HIPS=D(lx=-.23,ly=-.02,lz=.12,rx=.23,ry=-.02,rz=.12,le=-.3,re=-.3)
def clo(who,K,F,G=((0,'relax','relax'),),z=(3.9,4.5),st='y_back',seed=1,roll=0,cy=(585,575),x=0,y=0,**k):
    a=Actor(who,K,F,G,seed=seed,air=(lambda p,t:dict(p,x=x,y=y,turn=p['turn']-(30 if st=='y_mid' else 0))),**k);return Shot(st,[a],lambda t:(*pn(t,(z[0],960,cy[0]-12),(z[1],960,cy[1]-14),2.2),roll*(1-t*.8)),blur=8,seed=seed,par=.5,hk=1.25,trk=0)
@shot
def f1(T):   # everybody at once: chatting, crash, eight different faces
    k=.95;W=[('tobi',-1.95,1.0,-24,'laugh','shock',ARMS,D(lx=-.42,rx=.42,lz=.44,rz=.44,ly=-.2,ry=-.2,hp=-6)),('bex',-1.22,.25,-14,'sus','think',HIPS,D(ht=26,hp=4)),('lena',-.66,1.15,-8,'smile','scared',D(rx=.16,rz=.40,ry=-.3),D(lx=-.05,ly=-.21,lz=.50,rx=.06,ry=-.21,rz=.49,shr=.03)),('rocco',.78,1.25,10,'proud','angry',HIPS,D(lx=-.36,ly=-.32,lz=.30,rx=.38,ry=-.30,rz=.28,bend=10)),('crane',1.42,.55,18,'greedy','smirk',D(rx=.20,ry=-.30,rz=.38),D(rx=.10,ry=-.24,rz=.44,ht=-20)),('quill',2.10,1.1,26,'tired','shout',D(),D(rx=.30,ry=-.36,rz=.56,rf=-30,bend=10)),('nan',-1.62,-.55,-22,'smile','disgust',ARMS,D(lx=-.24,rx=.24,ly=-.02,ry=-.02,lz=.12,rz=.12,lean=-7)),('pip',1.52,-.75,20,'laugh','scared',D(lx=-.3,rx=.3,lz=.42,rz=.42,ly=-.12,ry=-.12),D(lx=-.09,ly=-.19,lz=.30,rx=.09,ry=-.19,rz=.30,shr=.03,bend=8))]
    A_=[]
    for i,(n,x,y,tu,e0,e1,p0,p1) in enumerate(W):
        d=k+.045*((i*3)%8);A_.append(Actor(n,[(0,D(turn=tu,**p0)),(.35+.07*i,D(ht=14*(-1)**i,hr=5*(-1)**i)),(d,D(sq=1.05,hp=-8,ht=0,hr=0,turn=tu*1.0),2.),(d+.16,D(sq=1.,**{'turn':tu*1.25,**p1}),1.5),(d+.75,D(ht=(-1)**i*24),1.4),(d+1.15,D(ht=-(-1)**i*10),1.4)],[(0,e0),(d,'shock'),(d+.42,e1),(d+.80,D(n=e1,ex=(-1)**i*.9))],((0,'relax','relax'),(d,'open','open'),(d+.3,*(('fist','fist') if n in('rocco',) else ('relax','point') if n=='quill' else ('relax','relax')))),seed=30+i,air=P(x,y)))
    I=Actor('inky',[(0,D(turn=0,rx=.2,ry=-.2,rz=.4)),(k,D(sq=1.08,shr=.04,lx=-.4,rx=.4,lz=.2,rz=.2),2.),(k+.4,D(sq=.97,ht=26,lx=-.3,rx=.3,lz=0,rz=0)),(k+.95,D(ht=-26))],[(0,'smile'),(k,'shock'),(k+.4,'sus'),(k+.95,'guilty')],seed=44,air=P(.05,-.15))
    def cam(t):q=max(0,t-k);j=18*math.exp(-q*9)*math.sin(q*60) if t>k else 0;return lerp([(0,1.55,960,690,-1.2),(k,1.62,960,690,0),(k+.12,1.46,960,675,1.),(T,1.60,960,690,.2)])(t)[:2]+(690+j,lerp([(0,-1.2),(k,0),(k+.12,1.),(T,.2)])(t)[0])
    return Shot('y_wide',A_+[I],cam,seed=40,hk=1.1)
@shot
def f2(T):return clo('pip',[(0,D(turn=18,hp=-8)),(.10,D(turn=-8,ht=-20,shr=.03),1.6),(.50,D(ht=22,bend=4),1.6),(.85,D(ht=0,lx=-.075,ly=-.17,lz=.335,rx=.075,ry=-.17,rz=.335),1.4)],[(0,'shock'),(.42,'scared'),(.62,D(n='scared',ex=1.)),(.90,D(n='worry',ex=-1.))],seed=51,roll=2)
@shot
def f3(T):return clo('rocco',[(0,D(turn=-26,hp=6)),(.12,D(turn=4,bend=12,hp=-8,rx=.30,ry=-.46,rz=.50,rf=-10),1.8),(.52,D(hr=7,ht=-10),1.6),(.82,D(hr=-6,ht=10,bend=16),1.6)],[(0,'stern'),(.12,'shout'),(.55,'angry'),(.78,'shout'),(1.08,'angry')],((0,'fist','fist'),(.08,'fist','point')),z=(3.2,3.7),seed=52,roll=-3)
@shot
def f4(T):return clo('nan',[(0,D(turn=10)),(.10,D(ht=-16,hr=-6,lean=-3),1.3),(.55,D(ht=14,hr=7,bend=8),1.4),(.9,D(ht=8,hp=-6))],[(0,'calm'),(.14,'sus'),(.56,'disgust'),(.95,D(n='disgust',lid=.7))],seed=53,st='y_mid',x=-1.75,y=.5,roll=1.6)
@shot
def f5(T):return clo('tobi',[(0,D(turn=-14,hp=-14,bend=-6)),(.12,D(hp=6,bend=6,shr=.03),2.),(.26,D(hp=-10,bend=-4),2.),(.40,D(hp=4,bend=4),2.),(.66,D(hp=0,bend=0,shr=0,ht=20),2.2),(1.0,D(ht=-16,hr=4),1.5)],[(0,'laugh'),(.62,D(n='laugh',shut=0,mo=.3)),(.76,'shock'),(1.02,'worry')],seed=54,roll=-1.5,z=(3.6,4.0),cy=(552,545))
@shot
def f6(T):return clo('bex',[(0,D(turn=24,hp=4)),(.10,D(ht=-8,hr=5)),(.55,D(ht=-22,hr=-5,lean=3),1.3),(.95,D(hp=8))],[(0,D(n='tired')),(.16,D(n='sus',ex=-1.)),(.56,D(n='smirk',ex=-.6)),(.92,D(n='smirk',ex=.7,lid=.55))],seed=55,st='y_mid',x=-1.75,y=.5,roll=1.5)
@shot
def f7(T):return clo('lena',[(0,D(turn=-18)),(.08,D(hp=-10,ht=8,shr=.03,sq=1.03),2.),(.44,D(ht=-14,rx=.02,ry=-.22,rz=.455,sq=1.),1.5),(.84,D(ht=12,hr=-6),1.3)],[(0,'smile'),(.08,'shock'),(.48,'worry'),(.86,'sad')],((0,'relax','relax'),(.4,'relax','open')),seed=56,roll=-1.8)
@shot
def f8(T):return clo('crane',[(0,D(turn=20,hp=8)),(.12,D(hp=-6,ht=-8,hr=5),1.3),(.52,D(ht=12,hr=-7,bend=8,rx=.12,ry=-.40,rz=.36),1.4),(.92,D(hp=-10,bend=0),1.6)],[(0,D(n='calm',lid=.7)),(.14,'smirk'),(.54,'greedy'),(.92,'laugh')],((0,'relax','fist'),),seed=57,st='y_mid',x=-1.75,y=.5,roll=1.8,z=(3.4,3.9),cy=(570,565))
@shot
def f9(T):return clo('quill',[(0,D(turn=-10,hp=10)),(.42,D(hp=-2,ht=8),1.),(.62,D(hp=-8,bend=12,shr=.03,rx=.34,ry=-.40,rz=.60,rf=-25),2.),(.92,D(hr=7,ht=-8),1.6),(1.12,D(hr=-6),1.6)],[(0,'tired'),(.40,D(n='tired',lid=.35,bya=.9)),(.60,'shout'),(.94,'angry')],((0,'relax','relax'),(.58,'fist','point')),seed=58,roll=-1.4,z=(3.3,3.8),cy=(570,565))
@shot
def g1(T):   # everyone leans in on Inky
    W=[('tobi',-1.25,1.75,'think'),('nan',-.95,.95,'disgust'),('bex',-.52,1.45,'sus'),('rocco',.78,1.55,'angry'),('lena',-.42,2.4,'worry'),('crane',1.42,1.8,'greedy')];A_=[]
    for i,(n,x,y,e) in enumerate(W):A_.append(Actor(n,[(0,D(turn=x*16,**(ARMS if i%3==0 else HIPS if i%3==1 else {}))),(.30+.05*i,D(bend=17+3*(i%2),hp=-6,turn=-x*20,ht=-x*8),1.5),(1.05+.06*i,D(hr=6*(-1)**i),1.3)],[(0,'calm'),(.28+.05*i,e),(1.0+.09*i,D(n=e,bya=1.,lid=.45) if e!='angry' else 'shout')],seed=60+i,air=P(x,y)))
    I=Actor('inky',[(0,D(turn=0)),(.55,D(ht=-34,sq=.98),1.4),(.95,D(ht=32),1.6),(1.35,D(ht=0,shr=.05,sq=.92,hp=6,lx=-.16,ly=-.16,lz=.1,rx=.16,ry=-.16,rz=.1),1.6)],[(0,'calm'),(.55,'sus'),(1.35,'guilty'),(1.62,'lie')],seed=70,air=P(.12,.15))
    return Shot('y_wide',A_+[I],lambda t:lerp([(0,2.0,960,660,1.5),(.5,2.35,960,655,0),(T,2.7,960,650,-1.2)])(t),seed=61,hk=1.2)
@shot
def g2(T):   # it was Pip
    a=Actor('pip',[(0,D(turn=0,hp=16,lx=-.05,ly=.13,lz=.06,rx=.05,ry=.13,rz=.06)),(.40,D(hp=-6),1.),(.62,D(rx=.26,ry=-.05,rz=.76,sq=1.06,hp=-8,rf=0),2.),(.80,D(sq=1.),1.5),(1.15,D(ht=16,hr=9,lean=4),1.3)],[(0,D(n='sad',ey=.9)),(.38,D(n='worry',ey=-.7)),(.64,D(n='smile',teeth=1,mo=.45)),(1.12,'laugh')],((0,'relax','relax'),(.55,'relax','open')),seed=59,air=P(0,0))
    return Shot('y_back',[a],lambda t:(*pn(t,(3.4,960,570),(2.15,960,500),2),1.5-t),blur=8,seed=62,par=.5,hk=1.2,trk=0)
if __name__=='__main__':
    for n in sys.argv[4:]:
        t0=time.time();T=DU[n];f=SH[n](T);N=round(T*FPS);m=0
        for i in range(N) if STEP==1 else sorted({0,N//5,2*N//5,3*N//5,4*N//5,N-1}):
            im=f.frame(i/FPS);cv2.imwrite(f'{OUT}/{n}_{i:03d}.jpg',(im[...,::-1]*255).astype(np.uint8),[1,97]);m+=1
        print(n,m,round((time.time()-t0)/max(1,m),2),flush=True)
