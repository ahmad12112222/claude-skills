"""Raw set -> finished picture: flat colour x stepped light, clean ink lines, mirror picture, wet map."""
import numpy as np,cv2,sys
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
hexc=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32)
srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.clip(x,1e-6,None)**(1/2.4)-.055)
def sky(w,h,cam,mood,flip=False):
    y=np.linspace(0,1,h,dtype=np.float32)[:,None,None];a,b,c={'n':('1B1E5C','4A3A9A','D86AA0'),'d':('5AA8E8','A8D8F4','FFE8C0'),'y':('5AB0EC','A4DAF6','FFF0D0'),'h':('8ACCF4','C8E8FA','FFF4DC')}[mood];S=hexc(a)*(1-sm(0,.40,y))+hexc(b)*sm(0,.40,y);S=S*(1-sm(.30,.62,y)*.9)+hexc(c)*sm(.30,.62,y)*.9;S=np.broadcast_to(S,(h,w,3)).copy()
    r=np.random.default_rng(3);n=np.zeros((h,w),np.float32)
    for k in range(5):g=r.random((3*2**k+2,4*2**k+2)).astype(np.float32);n+=cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC)*.5**k
    n=(n-n.min())/np.ptp(n)-.10*np.abs(y[...,0]*2-.7);ed=1.6/ w*300
    for t,cc,a_ in((.50,{'n':'4A3A92','d':'F4F8FF','y':'F4F8FF','h':'FFFFFF'}[mood],.75),(.60,{'n':'8A58B4','d':'FFFFFF','y':'FFFFFF','h':'FFFFFF'}[mood],.9)):m=sm(t,t+.012,n)[...,None]*a_;S=S*(1-m)+hexc(cc)*m
    if mood=='n':
        for _ in range(170):x,q=r.integers(4,w-4),r.integers(4,int(h*.55));cv2.circle(S,(int(x),int(q)),int(r.choice([1,1,2])),(1,1,1),-1,cv2.LINE_AA)
    return S.astype(np.float32)
CITY=[0]
def light(l,mood):   # hard steps, colour of the light kept
    L=np.clip(l,0,None);v=L.max(-1,keepdims=True)+1e-5;hue=L/v
    if mood=='n':q=.30*sm(.03,.06,v)+.24*sm(.16,.21,v)+.30*sm(.42,.52,v)+.35*sm(1.0,1.25,v);return hexc('4A4890')*(1.62 if CITY[0] else 1.05)+hue*q*1.25
    a=sm(.70,.82,v) if mood=='h' else sm(.44,.52,v);b=sm(.24,.32,v) if mood=='h' else sm(.15,.21,v);return (hexc('7C70B4')*(1-b)+hexc('ACA0DA')*b)*(1-a)+hexc('FFF6E4')*1.10*a
def finish(name,out=None):
    CITY[0]=name[:3] in('n_c','n_w') and name!='n_wide';R=np.load(f'pl/{name}_raw.npz');mood=name[0];c,l=R['c'].astype(np.float32),R['l'].astype(np.float32);H,W=c.shape[:2];p,n,i=R['p'],R['n'].astype(np.float32),R['i'];cam=R['cam'];bg2=(np.abs(n).sum(-1)<.1);d=np.linalg.norm(p-cam[:3],axis=-1);d[bg2]=900
    def edges(d,n,i,bg):   # at twice the size
        ld=np.log(d);e=np.zeros_like(d)
        for ax in(0,1):
            f=np.roll(ld,-1,ax);b=np.roll(ld,1,ax);j=np.maximum(np.abs(f+b-2*ld)*(ld<=np.minimum(f,b)+.02)-.012,0)*50;e=np.maximum(e,np.clip(j,0,1))
            di=(i!=np.roll(i,-1,ax));e=np.maximum(e,di*.9*(d<60));nn=(n*np.roll(n,-1,ax)).sum(-1);e=np.maximum(e,((nn<.5)&~di&(d<34))*.6*(np.abs(n).sum(-1)>.1))
        return e
    rough=np.zeros_like(d);e=edges(d,n,i,bg2);same=(i==np.roll(i,-1,1))&(i==np.roll(i,-1,0));far=np.clip(1.15-d/(24 if mood=='h' else 75),.12 if mood=='h' else .25,1);e*=far
    k=max(1,round(W/960*1.0));e=cv2.dilate(e.astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,)*2));e=cv2.GaussianBlur(e,(0,0),.9*k);e=sm(.30,.75,e);e=cv2.resize(e,(W,H),interpolation=cv2.INTER_AREA)[...,None]
    D=cv2.resize(d.astype(np.float32),(W,H),interpolation=cv2.INTER_NEAREST);sk=cv2.resize(bg2.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)[...,None];SK=sky(W,H,cam,mood)
    glow=(l.max(-1,keepdims=True)>1.7)&(mood=='n')
    def paint(c,l,sk,SK,D):
        a=srgb(np.clip(c,0,1));emi=(np.abs(l-c*2.2).max(-1,keepdims=True)<.0) ;x=a*light(l,mood);g=sm(1.35,1.9,l.max(-1,keepdims=True)) if mood=='n' else 0;x=x*(1-g)+a*.96*g;fog=(sm(60,300,D) if name=='d_sky' else sm(24,170,D))[...,None]*(.50 if name=='d_sky' else .62);x=x*(1-fog)+hexc({'n':'7A5AD0' if CITY[0] else '5A4AA8','d':'C4DAF4','y':'CDE4F6','h':'FFEFD0'}[mood])*fog;return x*(1-sk)+SK*sk,g
    x,g=paint(c,l,sk,SK,D);x=x*(1-e*.92)+hexc('1A1330')*e*.92
    wet=np.zeros((H,W),np.float32);ref=x
    if mood=='n':
        P=cv2.resize(p,(W,H),interpolation=cv2.INTER_NEAREST);N=cv2.resize(n,(W,H),interpolation=cv2.INTER_NEAREST);gr=((P[...,2]<.24)&(P[...,2]>-.2)&(np.abs(P[...,0])<(0 if name=='n_wair' else 60 if name[:3] in('n_c','n_w') and name not in('n_wide',) else 0 if name[:4]=='n_br' else 6.99))&(D<150)&(sk[...,0]<.5)).astype(np.float32);gr=cv2.morphologyEx(gr,cv2.MORPH_OPEN,np.ones((3,3)))
        r=np.random.default_rng(12);q=np.zeros((512,512),np.float32)
        for j,f in enumerate((6,14,30)):q+=cv2.resize(np.pad(r.random((f,f)).astype(np.float32),2,mode='wrap'),(512,512),interpolation=cv2.INTER_CUBIC)*.55**j
        q=(q-q.min())/np.ptp(q);z=cv2.remap(q,((P[...,0]/14*.8)%1*511).astype(np.float32),((P[...,1]/14*.55)%1*511).astype(np.float32),cv2.INTER_LINEAR);pu=sm(.50,.515,z);fr=np.clip(.62+D/45,0,1);fr=np.clip(fr+.22*CITY[0],0,1);wet=gr*(pu*.92*fr+(1-pu)*(.62 if CITY[0] else .30)*fr);rim=gr*np.clip(1-np.abs(z-.507)/.006,0,1)*np.clip(1-D/26,0,1)
        rc,rl=R['rc'].astype(np.float32),R['rl'].astype(np.float32);h2,w2=rc.shape[:2];rs=(np.abs(rl).sum(-1,keepdims=True)<1e-3)|(rc.sum(-1,keepdims=True)<1e-5);SR=sky(w2,h2,cam,mood)[::-1];yh=1-np.linspace(0,1,h2)[:,None,None];ref=paint(rc,rl,rs.astype(np.float32),SR,np.full((h2,w2),30.))[0];ref=cv2.resize(cv2.bilateralFilter(ref.astype(np.float32),7,.12,3),(W,H))
        x=x*(1-gr[...,None]*pu[...,None]*.35);x=x+rim[...,None]*hexc('B8C8FF')*.30
    if mood=='h':
        P=cv2.resize(p,(W,H),interpolation=cv2.INTER_NEAREST);gr=((P[...,2]<.012)&(np.abs(P[...,0])<2.2)&(sk[...,0]<.5)).astype(np.float32);gr=cv2.morphologyEx(gr,cv2.MORPH_OPEN,np.ones((3,3)));wet=cv2.GaussianBlur(gr,(0,0),1.)*np.clip(.20+D/40,0,.46)
        rc,rl=R['rc'].astype(np.float32),R['rl'].astype(np.float32);h2,w2=rc.shape[:2];ref=paint(rc,rl,np.zeros((h2,w2,1),np.float32),sky(w2,h2,cam,mood)[::-1],np.full((h2,w2),14.))[0];ref=cv2.resize(cv2.bilateralFilter(ref.astype(np.float32),7,.12,3),(W,H))
    np.savez(f'pl/{name}.npz',x=(np.clip(x,0,1)*255).astype(np.uint8),r=(np.clip(ref,0,1)*255).astype(np.uint8),w=(np.clip(wet,0,1)*255).astype(np.uint8),d=np.minimum(D,900).astype(np.float16),g=(np.clip(np.broadcast_to(g,(H,W,1)),0,1)*255).astype(np.uint8) if mood=='n' else np.zeros((1,1,1),np.uint8),cam=cam)
    y=x*(1-wet[...,None])+ref*wet[...,None]*.92
    if mood=='n':b=cv2.GaussianBlur((y*g).astype(np.float32),(0,0),W/70);y=y+b*.25
    return np.clip(y,0,1)
if __name__=='__main__':
    for n in sys.argv[1:]:cv2.imwrite(f'pl/{n}.png',(finish(n)[...,::-1]*255).astype(np.uint8))
