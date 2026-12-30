"""Puts the short movement test together: 24 real drawings a second, blur when the camera whips, impact frame, shakes, sound.  args: OUT.mp4"""
import sys,os,glob,json,math,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
OUT=sys.argv[1];sys.argv=['x','mf','mo'];src=open('film_post.py').read();exec(src[:src.index('def frame(k):')]);import shutil;shutil.rmtree('mo',ignore_errors=True);os.makedirs('mo')
import cv2;ORD=['g1','g2','g3','g4','g5','s1','s2'];NF={n:round(S[n]['dur']*24) for n in ORD};ST={};a=0
for n in ORD:ST[n]=a;a+=NF[n]
HOLD=10;TOTF=a+HOLD
def one(k):
    n=[m for m in ORD if ST[m]<=k][-1];i=min(k-ST[n],NF[n]-1);t=(k-ST[n])/24;im=load(n,i)
    if 0<i:   # camera blur
        try:_,_,dx,dy=aff(grid(n,i-1),grid(n,i));c=np.array(grid(n,i-1),float)-np.array(grid(n,i),float);dx,dy=c.mean(0)[:2]
        except Exception:dx=dy=0
        L=int(min(70,math.hypot(dx,dy)*.55))
        if L>9:
            K=np.zeros((2*L+1,2*L+1),np.float32);u,v=dx/math.hypot(dx,dy),dy/math.hypot(dx,dy);cv2.line(K,(int(L-u*L/2),int(L-v*L/2)),(int(L+u*L/2),int(L+v*L/2)),1,1);im=Image.fromarray(cv2.filter2D(np.asarray(im),-1,K/K.sum(),borderType=cv2.BORDER_REPLICATE))
    dec=lambda t0,a,r=6:a*math.exp(-(t-t0)*r) if t>=t0 else 0
    if n=='g1':
        j=round((t-1.28)*24)
        if 0<=j<2:im=impact(im) if j==0 else mix(im,(255,250,236),.5)
        elif 2<=j<7:im=ticks(im,*HIT1,(j-2)/5,12,r0=.045,l=.05)
        im=shake(im,t,dec(1.28,20,7))
    if n=='g3':im=shake(im,t,dec(1.60,9,7))
    if n=='g4':
        j=round((t-.17)*24)
        if 0<=j<5:im=ticks(im,*HIT4,j/5,10,r0=.035,l=.04)
        im=shake(im,t,dec(.17,8)+dec(.68,5))
    if n=='s1':im=shake(im,t,dec(1.56,3,8))
    if k<4:im=mix(im,(0,0,0),1-(k+1)/5)
    if k>TOTF-8:im=mix(im,(0,0,0),1-(TOTF-k)/8)
    im.save(f'mo/{k:04d}.png',compress_level=1)
HIT1=(W*.69,H*.40);HIT4=(W*.68,H*.40)
if os.environ.get('HITS'):HIT1,HIT4=[tuple(p) for p in json.loads(os.environ['HITS'])]
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:p.map(one,range(TOTF),chunksize=8)
    # sound
    s_=open('film_sound.py').read();s_=s_[:s_.index('# ---- gym')];g={};exec(s_,g);N=g['N']=int(48000*TOTF/24);g['fx']=np.zeros(N);g['mu']=np.zeros(N)
    head=open('film_sound.py').read();i=head.index('def key(');j=head.index("groove(T(6.7)");exec(head[i:j],g);g.update(Z={n:ST[n]/24 for n in ORD},E=TOTF/24)
    exec("""
bed(0,Z['s1'],120,900,.030);h1=Z['g1']+1.28;whoosh(.62,.55,.40);whoosh(1.0,.30,.55,150,1800);boom(h1,.85,52,6);bounce(h1,.55);crack(h1+.02,.34,22,.05)
[add(nm(flt(nz(.10),400,3000))*np.exp(-B(.10)*30),h1+x,q) for x,q in((.24,.22),(.36,.14))]
g2=Z['g2'];th=(4.85-2.35)/1.06
for i in range(12):bell(g2+th-.05+i*.045,1400*2**(i/12),.030,9)
whoosh(g2+th+.40,.18,.18);whoosh(g2+th+.88,.18,.18)
g3=Z['g3'];whoosh(g3+.62,.25,.16);whoosh(g3+.98,.32,.30);whoosh(g3+1.48,.32,.62,120,1700);g4=Z['g4'];[bounce(g4+.17+x,q) for x,q in((0,.85),(.19,.5),(.45,.6),(.81,.55))];boom(g4+.17,.3,60,8)
crowd(g4+.6,g4+1.3,.10);whoosh(g4+1.1,.25,.2)
crowd(Z['g5'],Z['s1'],.09);[whoosh(Z['g5']+x,.16,.16) for x in(.06,.2,.34,.48,.95,1.12,1.40,1.55)]
s1=Z['s1'];bed(s1,E,120,700,.05);[add(nm(flt(nz(.08),300,2600))*np.exp(-B(.08)*45),s1+.02+i*.166,.10) for i in range(6)];add(nm(flt(nz(.4),500,5000))*np.exp(-B(.4)*8),s1+.88,.26);[bounce(s1+x,.20) for x in(1.56,1.94,2.36,2.70)]
[whoosh(Z['s2']+x,.16,.16) for x in(.03,.84,1.78,2.34)]
groove(0,h1,(60,57,65,67),.13);groove(Z['g3'],E-.2,(60,57,65,67),.13)
""",g)
    nm=g['nm'];flt=g['flt'];sr=48000;rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','atempo=1.06','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,np.float32);vo=np.zeros(N);A_=nm(rd('fm/vo.mp3')[:int(13.85/1.06*sr)]);B_=nm(rd('fm/tooeasy.mp3'))
    def put(x,a,b,at):
        y=x[int(a/1.06*sr):int(b/1.06*sr)].copy();q=720;y[:q]*=np.linspace(0,1,q);y[-q:]*=np.linspace(1,0,q);i=int(at*sr);m=min(len(y),N-i);vo[i:i+m]+=y[:m]
    put(A_,0,13.8,0);put(B_,0,3.1,ST['s1']/24+.0);put(B_,3.28,5.20,ST['s2']/24+.03);put(B_,5.60,6.95,ST['s2']/24+1.80)
    fx,mu=g['fx'],g['mu'];mu=mu+.28*np.concatenate([np.zeros(int(.21*sr)),mu])[:N];e=flt(np.abs(vo),None,5);d=1-.52*np.clip(e/.09,0,1);o=np.tanh((vo*.86+fx*(.5+.5*d)*.72+mu*(.35+.65*d)*.62)*1.08)*.9;q=int(.35*sr);o[-q:]*=np.linspace(1,0,q)
    f=g['wave'].open('fm/mdemo.wav','wb');f.setparams((1,2,sr,0,'NONE',''));f.writeframes((o*32000).astype('<i2').tobytes());f.close()
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i','mo/%04d.png','-i','fm/mdemo.wav','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT]);print(TOTF/24)
