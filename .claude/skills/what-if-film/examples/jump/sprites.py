"""Makes and keeps every cloud picture once."""
from sky import *;import os,sys
D='spr/';L=dict(r=(.8,-.5,.35),l=(-.8,-.5,.35),u=(.1,-.85,.5),d=(.05,.75,.45),b=(.0,-.55,-.05))
def mk(n,f):
    p=D+n+'.npy'
    if not os.path.exists(p):np.save(p,pm(f()))
def job(k):
    if k==0:[mk(f'pileL{i}',lambda i=i:heap(10+i,1500,1150,26,'pile',L['r'],deep=.45)) for i in range(3)]
    if k==1:[mk(f'pileR{i}',lambda i=i:heap(20+i,1500,1150,26,'pile',L['l'],deep=.45)) for i in range(3)]
    if k==2:[mk(f'ball{i}',lambda i=i:heap(30+i,1100,900,15,'ball',L['d'],deep=0,haze=.05)) for i in range(5)]
    if k==3:   # seen from far above: two banks with a dark gap, lit from the left
        for i,(a,b) in enumerate(((0,1),(2,3))):
            def f(i=i):
                r=np.random.default_rng(50+i);W,H=3000,2200;s=[]
                for _ in range(1500 if i==0 else 700):
                    v=r.uniform(-.1,1.1);c=.60-.24*v+.03*math.sin(v*9);g=(.135 if i==0 else .25)+.03*math.sin(v*14+1);u=r.uniform(-.05,1.05)
                    if abs(u-c)<g:continue
                    e=abs(u-c)-g;q=r.uniform(50,125)*(.55+min(1,e*5)*.6);s.append((u*W,v*H,min(1,e*4)*260+r.uniform(-30,30),q))
                return cloud(W,H,balls(r,s,(26,10)),(-.62,-.45,.62),tone=.06 if i==0 else .13,pal=dict(PAL,dark='0C164A',a='162C7C',b='2550B4',c='3A72D8',d='74A8F0'))
            mk(f'top{i}',f)
    if k==4:   # rows of cloud sea, seen from the side, lit from behind
        for i in range(5):
            def f(i=i):
                r=np.random.default_rng(70+i);W,H=2700,520;s=[]
                for j in range(40):x=r.uniform(.0,1)*W;q=r.uniform(60,150);s.append((x,H*.62+abs(r.normal())*60-70*math.sin(x/W*9+i*2)*(i%2),r.uniform(-60,60),q))
                return cloud(W,H,balls(r,[(min(max(x,q*1.4),W-q*1.4),max(y,q*1.55),z,q) for x,y,z,q in s],(26,9)),(.0,-.80,.10),tone=-.18,deep=.75,rimk=1.25)
            mk(f'sea{i}',f)
    if k==5:[mk(f'dust{i}',lambda i=i:heap(90+i,900,800,12,'ball',(.1,-.8,.5),pal=dict(dark='2A3468',a='3A4886',b='5668A8',c='7A8ECA',d='A9BAE8',rim='E4EEFF',ink='141A40'))) for i in range(4)]
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as p:p.map(job,range(6),chunksize=1)
