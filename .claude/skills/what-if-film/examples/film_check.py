import numpy as np,filmshots as F,sys
from PIL import Image
from multiprocessing import Pool
N=2494
def g(k):
    a=np.asarray(Image.open(f'fo/{k:05d}.jpg').convert('L').resize((160,90),Image.BOX)).astype(float);b=np.asarray(Image.open(f'fo/{k:05d}.jpg').convert('L'));e=[b[:3].mean(),b[-3:].mean(),b[:,:3].mean(),b[:,-3:].mean()];return a,min(e)
if __name__=='__main__':
    with Pool(4) as p:R=p.map(g,range(N),32)
    cut={v['f0']*2 for v in F.SHOTS.values()};d=[np.abs(R[k][0]-R[k-1][0]).mean() for k in range(1,N)]
    nm=lambda k:[n for n,v in F.SHOTS.items() if v['f0']*2<=k][-1]
    print('big jumps not at cuts',[(k,nm(k),round(d[k-1],1)) for k in range(1,N) if d[k-1]>14 and k not in cut])
    print('dark edges',[(k,nm(k)) for k in range(8,N-30) if R[k][1]<6][:20])
    # same picture shown again in another place
    S=np.array([r[0][::3,::3].ravel() for r in R[::6]]);D=((S[:,None]-S[None])**2).mean(2)**.5
    print('replays',[(i*6,j*6,nm(i*6),nm(j*6)) for i in range(len(S)) for j in range(i+1,len(S)) if D[i,j]<2.5 and nm(i*6)!=nm(j*6) and i*6>12 and j*6<N-40][:10])
    print('means min/max',min(r[0].mean() for r in R[8:-30]),max(r[0].mean() for r in R))
