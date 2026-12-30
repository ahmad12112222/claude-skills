"""Builds the night block and saves its plain geometry for the live renderer.  citygeo.py -> pl/city0.npz pl/city1.npz"""
import sys,pickle
for wreck in(0,1):
    sys.argv=['setb.py','n_wfwd' if wreck else 'n_cfwd','64','1','1'];src=open('setb.py').read();i=src.index("for key,g in G.items():\n    m=mat(key)");ns={'__name__':'x','__file__':'/tmp/claude-0/s/438989015424/scratchpad/loose/setb.py'};exec(compile(src[:i],'setb','exec'),ns)
    import numpy as np;o={}
    for key,g in ns['G'].items():
        V=np.concatenate(g['V']);F=np.concatenate(g['F']);U=np.concatenate(g['U']).reshape(-1,4,2);I=np.concatenate(g['I']);P=V[F]
        n=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1]);b=np.linalg.norm(n,axis=1)<1e-9;n[b]=np.cross(P[b,1]-P[b,0],P[b,2]-P[b,0]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-12
        t=[0,1,2,0,2,3];o[key]=np.concatenate([P[:,t].reshape(-1,3),np.repeat(n,6,0),U[:,t].reshape(-1,2),np.repeat(I,6)[:,None]],1).astype('f4')
    pickle.dump(o,open(f'pl/city{wreck}.pkl','wb'));print('city',wreck,len(o),sum(len(v) for v in o.values())//3,flush=True)
