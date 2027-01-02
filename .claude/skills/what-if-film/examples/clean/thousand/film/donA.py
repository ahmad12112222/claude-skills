"""The opening, re-timed to the real narrator.   donA.py seg A1,B2,..    A shot that must be longer plays its own action a little slower, never the voice faster."""
import sys,json
from thou import *
import thA,thB
OLD=dict(thA.ORDER+thB.ORDER)
NEW=dict(OLD,A1=1.96,A2=1.08,A3=1.32,A6=1.40,A7=1.08,A9=1.74,A10=1.80,A11=2.40,A12=3.20,A13=3.06,A14=2.48,A17=3.00,A19=1.80,A20=2.40,A21=3.42,B1=1.92,B2=1.66,B4=1.88,B5=2.02,B8=3.30,B9=2.10,B10=3.94,B14=1.92,B15=3.40,B19=3.62)
ORDER=[(n,round(round(NEW[n]*25)/25,2)) for n in OLD]
FULL=('A12','A13','A14','B8','B9','B10','B15','B19')   # cut to the words, so they follow him all the way
K={n:(d/OLD[n] if n in FULL else min(d/OLD[n],1.10)) for n,d in ORDER}
VO=[(k,n,o*(1 if k[0] in 'gi' else 1)) for k,n,o in thA.VO+thB.VO];VO=[('p4','B8',1.31) if k=='p4' else (k,n,o) for k,n,o in VO]
def wrap(n):
    f=getattr(thA if n[0]=='A' else thB,n);k=K[n];return lambda t,i,d:f(t/k,i,d/k)
G={n:wrap(n) for n in OLD}
def push(f):   # a slow drift in, so a long think never looks like a stopped film
    return lambda t,i,d:cam(np.ascontiguousarray(f(t,i,d)).astype(np.float32),1+.07*t/d,960,500)[0]
G['A17']=push(G['A17'])
if __name__=='__main__':render_main(G,ORDER,'sg5')
