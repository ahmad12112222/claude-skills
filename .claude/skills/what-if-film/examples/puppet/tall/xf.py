import sys,json,os
os.chdir('../pup');sys.path.insert(0,'.');sys.argv=['x','x'];exec(open('first.py').read().split("\nif __name__=='__main__':")[0]);R={}
for n,(f,d,P,a,b,bk,_) in enumerate(SH):
    N=round(d*25);o=[]
    for u in(.10,.5,.90):
        t=min(N-1,int(N*u))/25;z,cx,cy=[p+(q-p)*u for p,q in zip(a,b)];S_=skia.Surface(1920,1080);c=S_.getCanvas();c.clear(0);c.save()
        if bk>=5:q=z/a[0];c.translate(960,540);c.scale(q,q);c.translate(-960,-540)
        else:c.concat(skia.Matrix.MakeAll(z,0,960-cx*z,0,z,540-cy*z,0,0,1))
        f(c,t);c.restore();AL=S_.toarray()[...,3];dd=(AL[60:900]>120).astype(np.float32).mean(0);w=864;cs=np.concatenate([[0],np.cumsum(dd)]);best=None
        for x in range(0,1920-w+1,12):v=cs[x+w]-cs[x]-26*(dd[max(0,x-6):x+18].mean()*(x>0)+dd[x+w-18:min(1920,x+w+6)].mean()*(x<1920-w))-.012*abs(x+w/2-960);best=(v,x) if best is None or v>best[0] else best
        o.append(round((best[1]+w/2)/19.2,1))
    R[f.__name__]=o
json.dump(R,open('../tk/x_first.json','w'));print(len(R))
