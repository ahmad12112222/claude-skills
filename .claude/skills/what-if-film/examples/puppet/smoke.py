import sys;sys.argv=['x','x'];exec(open('second.py').read().split("if __name__=='__main__'")[0])
from multiprocessing import Pool
def go(a):
    n,i=a;S=skia.Surface(1920,1080)
    try:SH[n][0](S.getCanvas(),i/FPS)
    except Exception as e:return SH[n][0].__name__,i,repr(e)[:140]
with Pool(3) as p:R=[r for r in p.imap_unordered(go,[(n,i) for n in range(len(SH)) for i in range(0,round(SH[n][1]*FPS),2)],chunksize=6) if r]
print(len(R),'bad',sorted(R)[:12])
