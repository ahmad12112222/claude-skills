"""Voice comparison: each person says their lines with a label."""
import sys;sys.argv=['x']
src=open('first.py').read().split("\nR25=lambda x")[0];exec(src)
LD=("Click.","Since breakfast.","Being a lamp.","Bubble wrap.","Socks.","One angry dog.","No cartoon.");LM=("Martin.","How long have you been there?","Doing what?","Be good!")
A_=dict(dadA=[(.15,.87),(2.28,3.48),(4.63,5.43),(6.57,7.39),(8.32,9.03),(10.01,11.58),(12.5,13.68)],dadB=[(.1,.8),(2.47,3.55),(4.96,5.79),(7.05,7.81),(8.98,9.73),(10.81,12.56),(13.69,14.96)],mumA=[(.14,.74),(2.55,3.80),(4.71,5.78),(7.86,8.62)],mumB=[(.19,.96),(2.26,3.57),(4.41,5.37),(6.24,6.92)])
P_=[('mumA',"MUM 1","Lena","in the clip now",mum,LM,'W',(2.5,700,470)),('mumB',"MUM 2","Dot","option 2",mum,LM,'W',(2.5,700,470)),('dadA',"DAD 1","Miller","in the clip now",dad,LD,'T',(1.5,1020,470)),('dadB',"DAD 2","Eugene","option 2",dad,LD,'T',(1.5,1020,470))]
exec("B={}"+open('lamp.py').read().split("\nB={}")[1].split("def plate(n,bk):")[0]);F_=lambda s:skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),s)
TL=[];t=0.
for q in P_:
    s0=t;c=1.0;cu=[]
    for (a,b),w in zip(A_[q[0]],q[5]):cu.append((c,a,b,w));c+=b-a+.42
    c+=.25;TL.append((s0,c,cu,q));t+=c
def txt(c,s,x,y,f,col,al=0,ow=10):x-=f.measureText(s)*al;c.drawString(s,x,y,f,Pt(LN,1,ow));c.drawString(s,x,y,f,Pt(col))
def fr(i):
    T=i/FPS;s0,D,cu,q=[z for z in TL if z[0]<=T+1e-6][-1];u=T-s0;f,lab,nm,wh,pp,_,pl,(z,cx,cy)=q;M=np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]);bg=cv2.warpAffine(plate(pl,9/z),M,(W,H),borderMode=cv2.BORDER_REFLECT)
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);on=[k for k in cu if k[0]<=u<k[0]+k[2]-k[1]];m='smile' if u<.9 else 'flat';w=''
    if on:k=on[0];m=say(f,k[1],k[2],k[0],u,.1,'flat')
    for k in cu:
        if k[0]-.05<=u<k[0]+k[2]-k[1]+.30:w=k[3]
    j=sum(k[0]<=u for k in cu);pp.draw(c,1240,1980 if pp is mum else 2050,1720,turn=(-.12,.12,-.05,.10)[j%4],lid=bl(u,[k[0]-.15 for k in cu[1::2]],(1.,.6,.8,.5)[j%4] if w!='No cartoon.' else .02),brow=(.3,-.2,.7,.1)[j%4],mouth=m,tilt=K([(0,0)]+[(k[0],(-5,4,-3,5)[n%4]) for n,k in enumerate(cu)],u),shadow=0)
    e=back(u/.3) if u<.3 else 1;c.save();c.translate(-520*(1-e),0);rr(c,70,120,690,330,40,'F6C445' if 'A' in f else '35C0D8',10);txt(c,lab,115,265,F_(132),'FFFFFF',0,22);txt(c,nm,120,352,F_(70),'FFFFFF',0,14);c.drawString(wh,122,412,F_(42),Pt(LN));c.restore()
    if w:txt(c,'"'+w+'"',960,985,F_(84),'FFFFFF',.5,20)
    m_=S.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);a=m_[...,3:]/255;return ((m_[...,:3]*a+bg*(1-a))*VG).clip(0,255).astype(np.uint8)
def _f(i):return fr(i)
if __name__=='__main__':
    from multiprocessing import Pool
    N=int(t*FPS);sr=44100;au=np.zeros(int(t*sr)+sr);Y={}
    for s0,D,cu,q in TL:
        y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../bld/vo/{q[0]}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
        for c0,a,b,w in cu:
            x=y[int((a-.03)*sr):int((b+.10)*sr)].copy();k=int(.015*sr);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);x*=.16/np.sqrt((x[np.abs(x)>.02]**2).mean());i=int((s0+c0-.03)*sr);au[i:i+len(x)]+=x
    w=wave.open('vc.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(au[:int(t*sr)]*1.3)*31000).astype('<i2').tobytes());w.close()
    O='/home/user/videos/voices_compared.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-i','vc.wav','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE);cv2.setNumThreads(1)
    with Pool(4) as q:
        for m in q.imap(_f,range(N),chunksize=8):p.stdin.write(m.tobytes())
    p.stdin.close();p.wait();print(N,'frames',round(t,1),'s',[round(z[0],1) for z in TL])
