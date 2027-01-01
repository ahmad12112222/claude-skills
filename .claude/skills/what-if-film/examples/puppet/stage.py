"""Everything a clip needs apart from its own shots.   exec(open('stage.py').read()) after setting PLT, CAMS_, CUE_T and ALT"""
import sys,os
_AV=sys.argv[:];sys.argv=['x','x'];_s2=open('second.py').read();exec(open('first.py').read().split("\nR25=lambda x")[0]);from dog import duke
exec(_s2[_s2.index("CAM.update(K="):_s2.index("at1=at\n")]);exec(_s2[_s2.index("def gk(d"):_s2.index("def santa(c,p)")]);exec(_s2[_s2.index("def rem(c"):_s2.index("def p3(c,t)")]);exec(_s2[_s2.index("def tick_(c"):_s2.index("def w13(c,t)")])
sys.argv=_AV;import json
CAM.update(CAMS_);CUE=CUE_T;CL_={k:v[2]-v[1] for k,v in CUE.items()}
def cue(k,a_,t,*a):f,x,y=CUE[k];return say(f,x,y,a_,t,*a)
def fly(p,q,u,h):return p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u-4*h*u*(1-u)
def dim(c,m):c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m)))
def rain(c,t,n=70,al=.55):
    r=np.random.default_rng(2)
    for i in range(n):x,y,v=r.uniform(-200,2100),r.random(),r.uniform(1.5,2.3);Y=((y+t*v)%1.15)*1240-100;c.drawLine(x-Y*.14,Y,x-Y*.14-9,Y+62,Pt('D8ECFA',al,5))
B={}
def plate(n,bk):
    if (n,bk) not in B:
        b=n.split('_')[0];m=cv2.imread('../bld/'+PLT[b]+'.png');m=cv2.imread('../bld/'+ALT.get(b,PLT[b])+'.png') if m is None else m;m=cv2.resize(m.astype(np.float32)/255,(W,H),interpolation=cv2.INTER_AREA if m.shape[0]>H else cv2.INTER_CUBIC);m=np.clip((m-.5)*1.07+.495,0,1)**GAM.get(b,1.06);g=m.mean(2,keepdims=True);m=np.clip(g+(m-g)*1.14,0,1)
        if n.endswith('_N'):g=m.mean(2,keepdims=True);m=np.clip((g*.50+m*.50)*np.float32([.74,.40,.32]),0,1)
        if n.endswith('_R'):g=m.mean(2,keepdims=True);m=np.clip((g*.42+m*.58)*np.float32([.90,.80,.74]),0,1)
        if n.endswith('_W'):g=m.mean(2,keepdims=True);gr=np.clip((m[...,1:2]-np.maximum(m[...,0:1],m[...,2:3]))*5,0,1);m=np.clip(m*(1-gr)+(.80+.22*g)*np.float32([1.,.97,.94])*gr,0,1)
        if n.endswith('_E'):yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None];m=np.clip(m*np.float32([1.0,.79,.87])*(1-yy*.06)+np.float32([.05,.03,.12])*(1-yy)*m,0,1)
        m=cv2.GaussianBlur(m,(0,0),bk) if bk else m;B[n,bk]=(m*255).astype(np.uint8)
    return B[n,bk]
SHAKE={}   # shot name -> function of time giving (dx,dy)
def frame(i,n):
    f,d,P,a,b,bk,_=SH[n];N=round(d*FPS);u=i/max(1,N-1);t=i/FPS;z,cx,cy=[p+(q-p)*u for p,q in zip(a,b)]
    if f.__name__ in SHAKE:dx,dy=SHAKE[f.__name__](t);cx+=dx;cy+=dy
    cx+=3*math.sin(t*2.1+n)/z;cy+=2.2*math.sin(t*2.9+n*2)/z;big=bk>=5;im=plate(P,bk/z if big else bk);M=np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]);bg=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.save()
    if big:q=z/a[0];c.translate(960+2.6*math.sin(t*2.1+n),540+2*math.sin(t*2.9+n));c.scale(q,q);c.translate(-960,-540)
    else:c.concat(skia.Matrix.MakeAll(z,0,960-cx*z,0,z,540-cy*z,0,0,1))
    f(c,t);c.restore();m=S.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);A=m[...,3:]/255;tint=np.float32([.90,.66,.58]) if P.endswith('_N') and f.__name__ not in FLAT else np.float32([.97,.90,.94]) if P.endswith('_E') and f.__name__ not in FLAT else np.float32([.96,.985,1.0]);o=m[...,:3]*tint*A+bg*(1-A);o=o*VG+GR[(i+n)%6][...,None];return o.clip(0,255).astype(np.uint8)
FLAT=set()
Z=lambda P,z0,z1,x,y,b:(P,(z0,x,y),(z1,x,y),b,0);R25=lambda x:round(x*25)/25;q_=CL_
def _f(a):return frame(*a)
def _go(a):
    n,i=a;S=skia.Surface(W,H)
    try:SH[n][0](S.getCanvas(),i/FPS)
    except Exception as e:import traceback;return SH[n][0].__name__,i,repr(e)[:120],traceback.format_exc().strip().split('\n')[-2].strip()[:120] if 0 else ''
def stage_main(name):
    from multiprocessing import Pool
    json.dump(dict(L=[(q[0].__name__,round(q[1]*FPS)/FPS) for q in SH],CUE=CUE),open(f'tl_{name}.json','w'))
    if sys.argv[1]=='smoke':
        with Pool(3) as p:R=[r for r in p.imap_unordered(_go,[(n,i) for n in range(len(SH)) for i in range(0,round(SH[n][1]*FPS),3)],chunksize=6) if r]
        print(len(R),'bad',sorted(R)[:10]);return
    if sys.argv[1]=='-':
        nm=[q[0].__name__ for q in SH];J=[(nm.index(q.split('.')[0]) if q.split('.')[0] in nm else int(q.split('.')[0]),int(q.split('.')[1])) for q in sys.argv[2].split(',')] if len(sys.argv)>2 else [(n,int(SH[n][1]*FPS*.62)) for n in range(len(SH))];I=[]
        for n,i in J:
            try:m=cv2.resize(frame(i,n),(480,270),interpolation=cv2.INTER_AREA)
            except Exception as e:import traceback;print(n,nm[n],traceback.format_exc()[-420:]);m=np.zeros((270,480,3),np.uint8)
            cv2.putText(m,f'{nm[n]}.{i}',(6,20),0,.55,(0,0,0),4);cv2.putText(m,f'{nm[n]}.{i}',(6,20),0,.55,(255,255,255),1);I.append(m)
        while len(I)%5:I.append(I[0]*0)
        cv2.imwrite('z.jpg',np.vstack([np.hstack(I[i:i+5]) for i in range(0,len(I),5)]),[1,91]);print('total',round(sum(q[1] for q in SH),2),len(SH));return
    J=[(i,n) for n in range(len(SH)) for i in range(round(SH[n][1]*FPS))];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p',f'v_{name}.mp4'],stdin=subprocess.PIPE);cv2.setNumThreads(1);import time;t0=time.time()
    with Pool(max(1,min(16,os.cpu_count() or 1))) as q:
        for k,m in enumerate(q.imap(_f,J,chunksize=8)):
            p.stdin.write(m.tobytes())
            if k%100==99:print(f'{k+1} of {len(J)} pictures, about {(time.time()-t0)/(k+1)*(len(J)-k-1)/60:.0f} minutes left',flush=True)
    p.stdin.close();p.wait();print(len(J),'frames',len(SH),'shots',round(len(J)/25,2),'secs',flush=True)
