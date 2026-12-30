from fight import *
import legends2;from legsheet import LP,GR
def L(n,x,y,z=0.,k=1.,t=.5,gr=None,f=((0,'calm'),),**o):
    p={k_:np.array(v_,float) if isinstance(v_,tuple) else v_ for k_,v_ in dict(LP[n],**o).items()};p['z']=p.get('z',0)+z;zz=p['z'];return Actor(n,[(0,p)],f,((0,*(gr or GR.get(n,('relax','relax')))),),lively=.3,seed=3,k=k,air=lambda q,t:dict(q,x=x,y=y,z=zz*k))
def ink_(x,y,f='calm',turn=0,z=0.,g=('open','open'),k=1.05,**o):
    p=dict(turn=turn,lx=-.22,rx=.22,ly=-.24,ry=-.24,lz=.34,rz=.34,shr=.03) if f in('shock','worry') else dict(turn=turn,lx=-.32,rx=.32,law=-12,raw=12)
    if f not in('shock','worry'):g=('relax','relax')
    p.update(o);return inky([(0,p)],[(0,f)],((0,*g),),stage=1,seed=2,k=k,air=lambda q,t:dict(q,x=x,y=y,z=z))
