"""Order, camera moves and small drawn effects.  cut.py CC OUT.mp4   |   cut.py CC DIR "frames" for stills"""
import sys,os,cv2,math,random,subprocess,numpy as np
ORDER=[('scarf_',90),('jumps',104),('situps',104),('pushups',98),('hold',98),('multi',112),('onehand',128),('shades',108)]
START={};_n=0
for k,q in ORDER:START[k]=_n;_n+=q
TOTAL=_n;ez=lambda x:(lambda u:u*u*(3-2*u))(max(0,min(1,x)))
CAM={'scarf_':((1.0,1.05),(.5,.35)),'jumps':((1.0,1.03),(.5,.55)),'situps':((1.0,1.07),(.5,.45)),'pushups':((1.07,1.0),(.5,.5)),'hold':((1.0,1.05),(.5,.12)),'multi':((1.0,1.05),(.5,.2)),'onehand':((1.0,1.09),(.56,.42)),'shades':((1.0,1.035),(.5,.10))}
LAND=((.48,.5),(.98,1),(1.32,.5),(1.82,1),(2.26,.7),(3.02,1.5));G=(965,1004)
def rep(T,a0,n):return [a0+T*(k+.75) for k in range(n)]
EFF={'situps':[.25+1.05*(k+.50) for k in range(3)],'pushups':rep(1.0,.22,3),'onehand':rep(1.32,.30,3)}
HEAD={'situps':(1010,300),'pushups':(1130,420),'onehand':(1250,330)}
def disc(im,x,y,r,c,o=(30,18,40),w=4):
    s=8;p=(int(x*s),int(y*s));cv2.circle(im,p,int((r+w)*s),o,-1,cv2.LINE_AA,3);cv2.circle(im,p,int(r*s),c,-1,cv2.LINE_AA,3)
def dust(im,t):
    for k,(a,m) in enumerate(LAND):
        d=t-a
        if not 0<=d<.26:continue
        R=random.Random(k);u=d/.30;P=[]
        for i in range(int(8+6*m)):
            s=1 if i%2 else -1;v=(40+(i//2)*(26+8*m));x=G[0]+s*(70+v*(1-(1-u)**3));y=G[1]-R.uniform(0,30)*m*(1-(1-u)**2);r=(40-(i//2)*4.2+R.uniform(-3,3))*(.55+.45*m)*(1-u**1.6)*min(1,.4+u*8);r=max(r,0);P.append((x,y,r))
        P=[p for p in P if p[2]>7]
        for x,y,r in P:cv2.circle(im,(int(x*8),int(y*8)),int((r+4)*8),(62,40,60),-1,cv2.LINE_AA,3)
        for x,y,r in P:cv2.circle(im,(int(x*8),int(y*8)),int(r*8),(176,206,238),-1,cv2.LINE_AA,3)
        for x,y,r in P:cv2.circle(im,(int((x-r*.18)*8),int((y-r*.2)*8)),int(r*.72*8),(214,236,252),-1,cv2.LINE_AA,3)
def sweat(im,k,t):
    hx,hy=HEAD[k]
    for j,a in enumerate(EFF[k]):
        d=t-a
        L_=.30 if k=='situps' else .5
        if not 0<=d<L_:continue
        R=random.Random(j*7+len(k))
        for i in range(2+j*2):
            an=math.radians(R.uniform(-160,-20));v=R.uniform(330,560);c,s=math.cos(an),math.sin(an);x=hx+165*c+v*c*d;y=hy+165*s+v*s*d+900*d*d;r=R.uniform(7,12)*(1-d/L_)**.5;vx,vy=v*c,v*s+1800*d;q=math.hypot(vx,vy);dx,dy=-vx/q,-vy/q
            for w,col in((3.5,(60,36,30)),(0,(255,226,176))):
                rr=r+w;T=np.array([(x+dy*rr*.95,y-dx*rr*.95),(x-dy*rr*.95,y+dx*rr*.95),(x+dx*(r*2.7+w*1.6),y+dy*(r*2.7+w*1.6))]);cv2.fillConvexPoly(im,(T*8).astype(np.int32),col,cv2.LINE_AA,3);cv2.circle(im,(int(x*8),int(y*8)),int(rr*8),col,-1,cv2.LINE_AA,3)
def frame(CC,n):
    for k,q in ORDER:
        if n<START[k]+q:break
    i=n-START[k];t=i/30;im=cv2.imread(f'{CC}/{k}_{i:03d}.png')
    if im is None:return None
    if k=='jumps':dust(im,t)
    if k in EFF:sweat(im,k,t)
    (a,b),(fx,fy)=CAM[k];z=a+(b-a)*ez(i/(q-1));dy=0
    if k=='jumps':
        for l,m in LAND:
            if m>=1 and t>=l:dy+=8*m*math.exp(-(t-l)*11)*math.sin((t-l)*24+.35)
        z*=1.012
    H,W=im.shape[:2];M=np.float32([[z,0,fx*W*(1-z)],[0,z,fy*H*(1-z)+dy]]);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
if __name__=='__main__':
    CC,O=sys.argv[1:3]
    if len(sys.argv)>3:
        os.makedirs(O,exist_ok=True)
        for n in eval(sys.argv[3]):
            f=frame(CC,n)
            if f is not None:cv2.imwrite(f'{O}/{n:04d}.png',f)
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-i','snd.wav','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
    for n in range(TOTAL):
        f=frame(CC,n);assert f is not None,n;p.stdin.write(f.tobytes())
    p.stdin.close();print('encoded',TOTAL,p.wait())
