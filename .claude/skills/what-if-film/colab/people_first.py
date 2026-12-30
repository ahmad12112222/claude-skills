"""Sculpt everybody once, before the drawing starts."""
import sys,json,time
from concurrent.futures import ProcessPoolExecutor as X
def one(n):
    a=sys.argv;sys.argv=['chase.py','ch','.1','1'];import chase;t=time.time()
    if n=='inky':chase.actor.build('inky',stage=1,**chase.OUTFIT)
    else:chase.actor.build(n)
    return n,round(time.time()-t,1)
if __name__=='__main__':
    N=json.load(open('film.json'))['people'];t=time.time()
    with X(int(sys.argv[1])) as p:
        for i,(n,s) in enumerate(p.map(one,N)):print(f'  {i+1}/{len(N)} {n} {s}s',flush=True)
    print('characters ready in',round(time.time()-t),'s')
