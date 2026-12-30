"""Inky: build(p,f,g) puts him in a Pen."""
from rig import *
from anim import *
HAIR=[(0,0),(-.02,-.20),(-.10,-.38),(-.27,-.49),(-.47,-.47),(-.60,-.32),(-.63,-.16)]
class Inky:
    def __init__(s,**b):s.B=dict(INKY,**b);s.ch=Chain(np.array(HAIR)*s.B['R']/.60,2.4,(80,30),.93);s.t=None
    def __call__(s,pen,p,f,g,dt=1/30,wind=(0,0),front='both',held=None,W=(0,0),k=1.):
        R=s.B['R']
        def head(c):
            r=p['lean']*.35+p['nr'];up=rot(r)@V(0,-1);hair=s.ch.step(c+up*R*.96+np.asarray(W)/k,rot(r),dt,wind)-np.asarray(W)/k;inkyhead(pen,c,R,r,p['fy']*.62,p['fp'],f,hair,1+(p['sq']-1)*.6)
        return body(pen,p,s.B,'jacket',*g,head,front,held)
