"""Draw every few frames of every shot without the rooms, and list what breaks.   crash.py film.py"""
import os,sys,traceback;from multiprocessing import Pool
f=sys.argv[1];sys.argv=['x','x'];exec(open(f).read().split("\nif __name__=='__main__'")[0]);T=start(VO,'tmp')
def go(n):
    nm,d,P,cf,dr,o=SH[n]
    for i in range(0,round(d*30),4):
        try:S=skia.Surface(W,H);c=S.getCanvas();dr(c,i/30,X_(c,cf(i/30),i/30,None))
        except Exception:return nm,i,traceback.format_exc().strip().split('\n')[-3:]
if __name__=='__main__':
    with Pool(3) as p:R=[r for r in p.map(go,range(len(SH)),1) if r]
    print(len(SH),'shots',round(T,2),'secs, bad:',len(R));[print(r) for r in R[:6]]
