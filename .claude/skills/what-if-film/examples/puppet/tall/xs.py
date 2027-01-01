"""Where the characters are in every shot, so a tall window can follow them."""
import sys,json,re,os
M=sys.argv[1];sys.argv=['x','x'];os.chdir('../pup');sys.path.insert(0,'.');s=open(M+'.py').read().split("\nif __name__=='__main__':")[0]
if M=='first':s=re.sub(r"(m=S\.toarray\([^\n]*?\.astype\(np\.float32\);)",r"\1globals()['AL']=m[...,3];",s)
elif M=='second':s=s.replace("A=m[...,3:]/255;","A=m[...,3:]/255;globals()['AL']=m[...,3];")
else:
    Q="exec(open('stage.py').read())"
    s=s.replace("exec(open('snowkit.py').read())","exec(SNK)") if 'snowkit.py' in s else s.replace(Q,"exec(STG)")
    SNK=open('snowkit.py').read().replace(Q,"exec(STG)")
STG=open('stage.py').read().replace("A=m[...,3:]/255;","A=m[...,3:]/255;globals()['AL']=m[...,3];")
exec(s);R={}
for n,q in enumerate(SH):
    N=round(q[1]*25);o=[]
    for u in(.10,.5,.90):
        frame(min(N-1,int(N*u)),n);a=(AL[60:900]>120).astype(np.float32);d=a.mean(0);w=864;cs=np.concatenate([[0],np.cumsum(d)]);best=None
        for x in range(0,1920-w+1,12):v=cs[x+w]-cs[x]-26*(d[max(0,x-6):x+18].mean()*(x>0)+d[x+w-18:min(1920,x+w+6)].mean()*(x<1920-w))-.012*abs(x+w/2-960);best=(v,x) if best is None or v>best[0] else best
        o.append(round((best[1]+w/2)/19.2,1))
    R[q[0].__name__]=o
json.dump(R,open(f'../tk/x_{M}.json','w'));print(M,len(R))
