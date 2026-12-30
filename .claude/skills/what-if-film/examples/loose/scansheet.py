import cv2,numpy as np,sys,os,json,glob
F={s['name']:s for s in json.load(open('../colab/film/loose/film.json'))['shots']}
o=sys.argv[1];C=int(sys.argv[2]);W_=int(sys.argv[3]);st=int(sys.argv[4]);T0={};c=0
for n,s in F.items():T0[n]=c;c+=s['frames']
I=[]
for n in sys.argv[5:]:
    for i in range(0,F[n]['frames'],st):
        p=next((q for q in(f'ch/{n}_{i:03d}.jpg',f'scan/{n}_{i:03d}.jpg') if os.path.exists(q)),None)
        if not p:continue
        im=cv2.resize(cv2.imread(p),(W_,W_*9//16),interpolation=cv2.INTER_AREA);t=(T0[n]+i)/30;s=f'{n} {int(t//60)}:{t%60:04.1f}'
        cv2.putText(im,s,(6,20),0,.55,(0,0,0),4);cv2.putText(im,s,(6,20),0,.55,(0,255,255),1);I.append(im)
while len(I)%C:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+C]) for i in range(0,len(I),C)]));print(o,len(I))
