"""Moonlight for the cut-outs: dark and blue on the shadow side, a hard bright edge on the moon side, soft glow."""
import cv2,numpy as np
from sky import rgb,ss,blur
def load(d,s,i):
    c=cv2.imread(f'{d}/{s}_{i:03d}_c.png',-1).astype(np.float32)/255;n=cv2.imread(f'{d}/{s}_{i:03d}_n.png',-1).astype(np.float32)/255;return c[...,[2,1,0,3]],n[...,[2,1,0,3]]
def lit(c,n,l=(.5,.8),dark=.55,rim=1.,tint='8FB0FF',w=.62,face=1.,shine=1.,sil=0,edgew=1.):   # l: where the moon is on screen (x right, y up)
    a=c[...,3];o=c[...,:3]/np.maximum(a[...,None],.02);o=np.clip(o,0,1);H,W=a.shape;u=W/1920;id_=np.where(n[...,3]>.5,n[...,2],0);nx,ny=(n[...,0]-.5)*2*(id_>.02),(n[...,1]-.5)*2*(id_>.02);L=np.array(l,np.float32);L/=np.linalg.norm(L)
    r=np.sqrt(np.clip(nx*nx+ny*ny,0,1));d=nx*L[0]+ny*L[1];lum=o@np.array([.3,.59,.11],np.float32);hd=ss(id_,.82,.95)
    sat=ss(o.max(-1)-o.min(-1),.42,.6);k=dark+(face-dark)*np.maximum(np.maximum(hd,.80*ss(lum,.5,.7)),.62*sat);t=rgb(tint)*(1-.35*hd[...,None])+.35*hd[...,None];q=o*(t*k[...,None]+(1-k[...,None])*0) if 0 else o*(1-(1-t)*(1-np.maximum(.55*hd,.75*sat)[...,None]))*k[...,None]
    q=q*(1-sil)+rgb('0A0F2C')*sil
    cl=(1-hd)*(id_>.05);sh=lambda p:cv2.warpAffine(a,np.float32([[1,0,-L[0]*p],[0,1,L[1]*p]]),(W,H));edge=np.clip(1-sh(17*u*edgew),0,1)*ss(a,.5,.9);fill=ss(d,w,w+.05)*cl;m=ss(d,.10,.2)*cl*edge;m=cv2.erode(m,np.ones((2,2)));m=blur(m,.7*max(.5,u*1.6));q=q+(rgb('CFE3FF')*np.clip(.85+lum*.4,0,1)[...,None]-q)*(m*rim*.92)[...,None]
    m2=ss(d,.22,.28)*cl*(1-m);q=q*(1+.40*m2[...,None])+rgb('5B86DA')*(fill*(1-m)*.34*(.35+lum))[...,None]
    sk=ss(lum,.30,.62);e=ss(np.hypot(nx+L[0]*.06,ny+L[1]*.06),.90,.915)*ss(d,.05,.2)*hd*sk;q=q+(rgb('FFFFFF')-q)*(blur(e,.6)*.95*shine)[...,None]
    an=np.arctan2(ny,nx);a0=np.arctan2(.8,.6*np.sign(L[0]) if abs(L[0])>.1 else -.6);da=np.angle(np.exp(1j*(an-a0)));tt=np.clip(1-(da/.42)**2,0,1);g=ss(.06*np.sqrt(tt)-np.abs(r-.74),0,.012)*(tt>0)*hd*sk*shine*(1-sil);q=q+(1-q)*(g*.97)[...,None]
    hr=ss(id_,.5,.6)*(1-ss(id_,.75,.85));g=ss(d,.62,.70)*hr;q=q+(rgb('E6EEFF')-q)*(blur(g,.6)*.9)[...,None]
    return np.dstack([np.clip(q,0,1),a]).astype(np.float32)
def glow(s,px=26,k=.55,c='9CC4FF'):   # a halo picture to screen under the figure
    return blur(s[...,3],px)*k
