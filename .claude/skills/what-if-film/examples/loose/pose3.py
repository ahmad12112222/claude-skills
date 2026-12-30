"""Puts a sculpted body into a pose.  Targets for hands and feet are given in the body's own frame: x to the viewer's right, y away, z up."""
import numpy as np,math
from sculpt import *
P3=dict(x=0.,y=0.,z=0.,turn=0.,hx=0.,hy=0.,hz=0.,hturn=0.,lean=0.,bend=0.,tw=0.,hr=0.,hp=0.,ht=0.,sq=1.,lx=-.34,ly=-.06,lz=.0,rx=.34,ry=-.06,rz=.0,lt=0.,lf=0.,rt=0.,rf=0.,le=0.,re=0.,lax=-.115,lay=0.,laz=0.,lap=0.,law=-14.,rax=.115,ray=0.,raz=0.,rap=0.,raw=14.,shr=0.)
def ik3(S,T,a,b,pole):
    d=T-S;L=np.linalg.norm(d)+1e-9;k=max(1.,L/((a+b)*.997));a,b=a*k,b*k;L=min(L,(a+b)*.9999);u=d/np.linalg.norm(d);x=(a*a-b*b+L*L)/(2*L);h=math.sqrt(max(0,a*a-x*x));p=pole-u*(pole@u);p/=np.linalg.norm(p)+1e-9;return S+u*x+p*h,p,k
def frame(d,p):d=d/(np.linalg.norm(d)+1e-9);p=p-d*(p@d);p/=np.linalg.norm(p)+1e-9;return np.stack([d,p,np.cross(d,p)],1)   # columns: along, bend side (+y), rest
def grip_(R0,F2,u):   # hand whose knuckle line lies along the world direction u
    z=np.asarray(R0).T@np.asarray(u,float);z=z/np.linalg.norm(z);x=F2[:,0]-z*(F2[:,0]@z);x/=np.linalg.norm(x);return np.stack([x,np.cross(z,x),z],1).astype(np.float32)
class Body:
    def __init__(s,b):
        s.b=b;s.mir={}
        from sculpt import handpart
    def hand(s,kind):return handpart(kind,s.b['hk'],s.b['hs'],s.b['line'])
    def pose(s,p,g=('relax','relax'),face=None,scale=1.,extra=None,sway=(0.,0.)):
        b=s.b;q=dict(P3);q.update(p);leg=b['Lt']+b['Ls'];hipz=leg+.090*b['fk'];R0=rz(q['turn']);root=A(q['x'],q['y'],q['z']);T={};hips=A(q['hx'],q['hy'],hipz-.012+q['hz']);Rh=rz(q['hturn'])@ry(q['lean']*.35)@rx(q['bend']*.30);Rc=rz(q['hturn']*.2+q['tw'])@ry(q['lean'])@rx(q['bend']);H=b['H']*q['sq'];w=1/math.sqrt(q['sq'])
        Sc=np.diag([w,w,q['sq']]).astype(np.float32);mid=hips+Rh@A(0,0,H*.38);T['hips']=(Rh@Sc,hips);nk=mid+Rc@A(0,0,H*.62);T['chest']=(Rc@Sc,mid-Rc@A(0,0,H*.38));Rd=rz(q['tw']*.4+q['ht'])@ry(q['lean']*.35+q['hr'])@rx(q['bend']*.35+q['hp']);hd=nk+Rc@A(0,0,b['neck']);hs=1+(q['sq']-1)*.5;hk_=b.get('hdk',1.)
        T['head']=(Rd@np.diag([hk_/math.sqrt(hs),hk_/math.sqrt(hs),hs*hk_]).astype(np.float32),hd);T['headn']=(Rd,hd-Rd@A(0,0,b['H']+b['neck']));T['skirt']=(rz(q['hturn'])@ry(sway[0])@rx(sway[1]),hips);out=[]
        def add(part,M,mir=False,**k):
            v=0;n=0;L=[];X=[]
            for i,bn in enumerate(part.bones):
                R,t=M[bn];pv=part.v*(A(1,1,-1) if mir else 1);pn=part.n*(A(1,1,-1) if mir else 1);v=v+part.w[:,i:i+1]*(pv@R.T+t);n=n+part.w[:,i:i+1]*(pn@R.T)
            for l,lw,wd in part.L:
                a=0
                for i,bn in enumerate(part.bones):R,t=M[bn];a=a+lw[:,i:i+1]*((l*(A(1,1,-1) if mir else 1))@R.T+t)
                j=np.argmin(((part.v[None,::3]-l[:,None])**2).sum(-1),1)*3 if not hasattr(part,'_j') or id(l) not in part._j else part._j[id(l)]
                part.__dict__.setdefault('_j',{})[id(l)]=j;X.append((a,n[j],wd))
            W=lambda z:(z@R0.T)*scale+root;out.append(dict(v=W(v).astype(np.float32),n=(n@R0.T).astype(np.float32),part=part,lines=[(W(a),m@R0.T,wd) for a,m,wd in X],k=scale,**k))
        for part in b['body']:add(part,dict(T,head=T['headn']),face=(face or {}).get(part.face))
        for part in b['head']:add(part,T,face=(face or {}).get(part.face))
        S={}
        for i,(n,sx) in enumerate((('l',-1),('r',1))):
            sh=mid+Rc@A(sx*b['sw']*.93*w,.004,H*.875-H*.38+q['shr']);h=A(q[n+'x'],q[n+'y'],q[n+'z']+hipz)+A(q['hx'],q['hy'],0);pol=Rc@A(sx*(.55+q[n+'e']),.75,-.55);E,pp,k=ik3(sh,h,b['Lu'],b['Ll'],pol);d1,d2=E-sh,h-E;s.__dict__.setdefault('arms',{})[n]=[(R0@z)*scale+root for z in(sh,E,h)];F1=frame(d1,pp);F2=frame(d2,pp);St=np.diag([k,1/math.sqrt(k),1/math.sqrt(k)]).astype(np.float32);M=dict(T,ua=(F1@St,sh),fa=(F2@St,E-F2@St@A(b['Lu'],0,0)));mir=np.linalg.det(F1)*sx<0;mir=(sx<0)
            for part in b['arm'][i]:add(part,M,mir=False)
            Hf=F2@rx(sx*(72+q[n+'t']))@rz(-q[n+'f']);Hf=grip_(R0,F2,q[n+'G']) if q.get(n+'G') is not None else Hf;HM=Hf@np.diag([1,1,1. if sx>0 else -1]).astype(np.float32);add(s.hand(g[i]),dict(hand=(HM,h)));S[n]=(h,Hf);out[-1]['mir']=sx<0
            hj=hips+Rh@A(sx*b['hw']*.54*w,0,.012);fo=A(q[n+'ax'],q[n+'ay'],q[n+'az']);Rf=rz(q[n+'aw'])@rx(-q[n+'ap']);an=fo+A(0,0,.0)+Rf@A(0,0,.085*b['fk']);kn,pp,k=ik3(hj,an,b['Lt'],b['Ls'],Rf@A(sx*.10,-1,.0));F1=frame(kn-hj,-pp);F2=frame(an-kn,-pp);St=np.diag([k,1,1]).astype(np.float32);M=dict(T,th=(F1@St,hj),sh=(F2@St,kn-F2@St@A(b['Lt'],0,0)),foot=(Rf,an))
            for part in b['leg'][i]:add(part,M)
            for part in(b['footl'] if i==0 and 'footl' in b else b['foot']):add(part,M)
        s.at=dict(head=(R0@Rd,(R0@hd)*scale+root),neck=(R0@nk)*scale+root,hands={n:((R0@h)*scale+root,R0@F) for n,(h,F) in S.items()},W=lambda z:(R0@z)*scale+root)
        if extra:out+=extra(s)
        return out
