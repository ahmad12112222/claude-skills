import os
Act=Prop=None
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shots.py')).read())
import timeline as _T
for _n,_d in _T.DUR.items():SHOTS.setdefault(_n,dict(set=None,fps=12,dur=_d,drawn=1))
SHOTS['b11']['hud']=[(0,60)];SHOTS['c05'].update(hud=[(0,64),(1.45,65)],plus=[(1.45,.80,.30)])
SETOF={k:v['set'] for k,v in SHOTS.items()}
