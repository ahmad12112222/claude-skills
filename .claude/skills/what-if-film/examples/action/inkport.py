"""The rest of the fight in the inked look.  inkport.py OUT SCALE STEP shot:frames shot:frames ..."""
from inkworld import *
import opening as op,inspect
exec(inspect.getsource(fx.chips).replace(".uniform(.6,1.15,(8,3))",".uniform(.30,1.25,(8,3))"))
SHO,DUO=dict(op.SH),dict(op.DU)
op.chips=chips
def _cam(a,bl,c,bx=(0,40,170),**k):
    bx=(bx[0],bx[1],min(bx[2],95)) if isinstance(bx,tuple) else bx;k.pop('key',None);k['hk']=min(k.get('hk',.12),.15);p0=k.get('post');k['post']=(lambda im,t,s:p0(im,t,s)) if p0 else (lambda im,t,s:grade(im));return cam2(a,bl,c,bx,**k)
op.cam=_cam;op.look_=lambda im,k=1.:grade(im)
_z=fx.zoom;op.zoom=lambda im,s,t,q,k=1.,*a,**o:_z(im,s,t,q,k,*a,**o) if k>.55 else im
op.dash=lambda im,*a,**o:im
_P=fx.Plume
class PlumeD(_P):
    def __init__(s,*a,**k):k.setdefault('cols',(('F1E2C6',0.),('C9A57C',0.),('4A3A5C',0.)));super().__init__(*a,**k)
op.Plume=PlumeD;op.GATES=lambda:[]
if __name__=='__main__':
    import traceback
    for q in sys.argv[4:]:
        n,_,fr=q.partition(':')
        try:
            f=SHO[n](DUO[n]);N_=round(DUO[n]*30);L=set(int(z) for z in fr.split(',')) if fr else set(range(0,N_,int(sys.argv[3])))
            for i in range(N_):
                p=f'{OUT}/{n}_{i:03d}.jpg'
                if i in L and not os.path.exists(p):im=f.frame(i/30);cv2.imwrite(p,(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8),[1,95])
                else:[z.at(i/30) for z in f.acts]
        except Exception:print('ERR',n,traceback.format_exc()[-600:],flush=True)
