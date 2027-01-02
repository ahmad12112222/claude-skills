import sys,cv2,numpy as np,json,os   # sheet.py sNN out : two frames of every shot
n=sys.argv[1];D=f'../film/out/{n}';T=json.load(open(D+'/tl.json'));I=[]
for j in range(len(T['shots'])):
    c=cv2.VideoCapture(f'{D}/{j:02d}.mp4');N=int(c.get(7))
    for u in(.22,.85):
        c.set(1,int(N*u));ok,m=c.read();m=cv2.resize(m,(300,169),interpolation=cv2.INTER_AREA) if ok else np.zeros((169,300,3),np.uint8)
        cv2.putText(m,str(j),(4,18),0,.55,(0,0,0),4);cv2.putText(m,str(j),(4,18),0,.55,(255,255,255),1);I.append(m)
while len(I)%8:I.append(I[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+8]) for i in range(0,len(I),8)]),[1,90])
