"""Inky's bright, polished look, added to a painted frame: bright rim inside the ink line, second shadow tone, reflected light, gloss on head, hair and cloth, glow line round the figure.
shine(img 0-1, x pass, A mask, level) ; level 1 clean glow, 2 glossy, 3 full power"""
import numpy as np,sys
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,maximum_filter,median_filter,grey_opening,label
rgb=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32);n_=lambda a:a[...,None]
ss=lambda a,lo,hi:(lambda q:q*q*(3-2*q))(np.clip((a-lo)/(hi-lo),0,1))
def shine(o,x,A,lv=2,rim='FFFFFF',glow='EAF2FF',dim=.0):
    H,W=A.shape;u=W/1920;o=o.astype(np.float32);x=np.clip(x,0,1);id_=x[...,2];on=np.clip(id_*4,0,1);cov=np.where(id_>.02,1,0).astype(np.float32)
    hd=gf(ss(id_,.82,.95),.5);hr=ss(id_,.5,.6)*(1-ss(id_,.75,.85));bd=ss(id_,.2,.3)*(1-ss(id_,.4,.5))
    bd=bd*(1-maximum_filter((hr>.5).astype(np.float32),7))   # soft hair edges must not count as cloth
    nx,ny=(x[...,0]-.5)*2*(id_>.02),(x[...,1]-.5)*2*(id_>.02);r2=np.clip(nx*nx+ny*ny,0,1);nz=np.sqrt(1-r2);r=np.sqrt(r2);lx,ly=-.62,.78
    d2=nx*lx+ny*ly;lit=(d2*.62+nz*.78)          # how much a surface turns to the light, high and left
    lum=o@np.array([.3,.59,.11],np.float32);sk=ss(lum,.30,.62)   # leaves the drawn eyes, brows and mouth alone
    # head: soft pearl body so that pure white can shine on it
    warm=ss(lum,.74,.86)*hd*sk;o=o*(1-n_(warm))+(o*np.array([.962,.955,.978],np.float32)+np.array([0,0,.008],np.float32))*n_(warm)
    sh=(1-ss(lum,.70,.80))*sk*hd                 # the shadow side
    o=o+(rgb('AFA2E2')-o)*n_(sh*.45)            # lighter, cleaner violet
    c=ss(np.hypot(nx-lx*.26,ny-ly*.26),.985,.997)*sh;o=o+(rgb('D6D0F8')-o)*n_(c*.80)      # reflected light: a second, brighter tone at the far edge
    low=ss(np.hypot(nx,ny-.17),1.0,1.012)*hd*sk*(1-sh);o=o+(rgb('CFC9F2')-o)*n_(low*.55)
    e=ss(np.hypot(nx-.05*-lx,ny+.05*ly),.925,.94)*ss(d2,-.05,.12)*hd*sk;o=o+(rgb(rim)-o)*n_(e*.98)  # bright rim on the lit side, just inside the ink
    e2=ss(r,.945,.965)*ss(-d2,.25,.6)*hd*sk;o=o+(rgb('F4F0FF')-o)*n_(e2*.75)
    if lv>=2:                                    # polished highlight: a curved streak and a dot
        a=np.arctan2(ny,nx);a0=np.arctan2(.80,-.60);da=np.angle(np.exp(1j*(a-a0)));t=np.clip(1-(da/.46)**2,0,1);w=.062*np.sqrt(t);s=ss(w-np.abs(r-.74),0,.012)*(t>0)
        o=o+(1-o)*n_(s*hd*sk*.97);g=ss(lit,.80,1.0)*hd*sk*.30;o=o+(1-o)*n_(g)
    far=float(ss(np.sqrt((hd>.5).sum()/np.pi)/H,.075,.15))   # a highlight thinner than a pixel only sparkles, so it fades out in wide shots
    # hair and drop: dark tube with a bright core, like wet ink
    k=ss(d2*.75+nz*.55,.74,.90)*hr;k=gf(k,.8)*far;o=1-(1-o)*(1-rgb('8E9AD8')*n_(k*.62));k=ss(d2*.75+nz*.55,.86,.925)*hr;k=gf(k,.8)*far;o=1-(1-o)*(1-rgb('F2F5FF')*n_(k*(.95 if lv>=2 else .55)))
    k=ss(r,.80,.9)*ss(-d2,.3,.7)*hr;k=gf(k,.8)*far;o=1-(1-o)*(1-rgb('7F86C8')*n_(k*.55))
    # cloth and hands: rim on the lit edge, richer colour
    l_=o@np.array([.3,.59,.11],np.float32);lb,k_=label((l_>.55)&(bd>.3)&(np.ptp(o,-1)<.14));ar=np.bincount(lb.ravel());ar[0]=0;sp=((ar>0)&(ar<260*u*u))[lb].astype(np.float32);sp=gf(maximum_filter(sp,5),.7);o=o*(1-n_(sp))+np.stack([median_filter(o[...,j],int(26*u)|1) for j in(0,1,2)],-1)*n_(sp) if sp.max()>0 else o
    m=o.mean(-1,keepdims=True);o=np.where(n_(bd)>.3,m+(o-m)*1.14,o);k=ss(r,.80,.86)*ss(d2,.25,.55)*bd*ss(lum,.10,.2);k=gf(grey_opening(k,5),.5);o=o+(np.minimum(1,o*1.35+.34)-o)*n_(k*.85)
    # figure with its outline, then glow
    f=np.clip(gf(maximum_filter(cov,int(15*u)|1),1.0),0,1)*np.clip(median_filter(A,5)*1.2,0,1);own=np.maximum(maximum_filter(cov,3),(lum<.17)*(maximum_filter(cov,int(12*u)|1)));f=f*own;f=ss(gf(f,2.2*u+.6),.36,.64);f=np.maximum(f,np.clip(gf(maximum_filter(cov,3),.6)*1.3-.15,0,1));out=1-f;oth=1-gf(np.clip(A,0,1)*(f<.5),1)*.8
    if dim:q=n_(gf(f,120*u));bg=n_(1-np.clip(np.maximum(f,A),0,1));lb_=n_(ss(o@np.array([.3,.59,.11],np.float32),.42,.80));o=o*(1-bg*dim*(.7+.3*(1-q))*(1-.9*lb_))
    ln=np.clip(gf(f,2.2*u)*2.6-.25,0,1)*out;g1=np.clip(gf(f,11*u)*1.5,0,1)*out;g2=gf(f,46*u)*out
    ed=np.clip(gf(f,1.2)*(1-gf(cov,1.0)),0,1);o=o+(rgb('120F1E')-o)*n_((1-gf(np.clip(A,0,1)*(1-maximum_filter(own,3)),1))*ss(ed,.35,.7)*(1-np.clip(gf(cov,.8)*1.5,0,1)))
    P={1:(.75,.28,.10),2:(.95,.45,.20),3:(1,.72,.42)}[lv];G=rgb(glow);o=1-(1-np.clip(o,0,1))*(1-G*n_(np.clip(ln*P[0]*oth,0,1)))*(1-G*n_(g1*P[1]*oth))*(1-G*n_(g2*P[2]*oth))
    if lv>=2:br=np.maximum(np.clip(o,0,1).min(-1)-.90,0)*10*np.maximum(hd,hr);o=1-(1-o)*(1-n_(gf(br,9*u)*.22*(1-hd)))
    return np.clip(o,0,1)
def load(b):
    d=np.load(b+'_raw.npz',allow_pickle=True);return np.asarray(Image.open(b+'.png').convert('RGB')).astype(np.float32)/255,d['x'].astype(np.float32),np.clip((d['d'][...,1].astype(np.float32)-.2)/.25,0,1)
