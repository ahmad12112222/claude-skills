"""Puts Inky in the gym: plate + floor shadow + glossy light + small effects.  comp.py FIGDIR OUTDIR SHOT [W H] ["frames"]"""
import sys,os,glob,cv2,numpy as np
D0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D0,'..','jump'))
from sky import rgb,ss,blur
import light
FD,OD,SN=sys.argv[1:4];W,H=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (1920,1080);os.makedirs(OD,exist_ok=True)
P=cv2.imread(glob.glob(f'{D0}/pl/{SN}/pl_000.png')[0])[...,::-1].astype(np.float32)/255;PH,PW=P.shape[:2];P=cv2.resize(P,(W,H),interpolation=cv2.INTER_AREA)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=W/1920
P=P*(.80+.0*yy)[...,None];g=np.exp(-(((xx/W-.5)/.42)**2+((yy/H-.52)/.55)**2));P=P*(.86+.30*g)[...,None];sh_tint=rgb('8A5E7E')
F=sorted(glob.glob(f'{FD}/{SN}_*_s.png'))
if len(sys.argv)>6:F=[f for f in F if int(f.split('_')[-2]) in eval(sys.argv[6])]
for f in F:
    i=int(f.split('_')[-2]);o=f'{OD}/{SN}_{i:03d}.png'
    if os.path.exists(o):continue
    c,n=light.load(FD,SN,i);s=cv2.imread(f,-1)[...,3].astype(np.float32)/255
    if c.shape[1]!=W:c,n,s=[cv2.resize(q,(W,H),interpolation=cv2.INTER_AREA) for q in(c,n,s)]
    s=blur(s,1.6*u);q=P*(1-s[...,None]*(1-sh_tint*.92))
    L=light.lit(c,n,l=(-.55,.75),dark=1.,rim=.75,tint='FFFFFF',shine=1.)
    a=L[...,3:];gl=light.glow(L,18*u,.30)[...,None]*(1-a);q=q+(1-q)*gl*rgb('FFF6E4');q=q*(1-a)+L[...,:3]*a
    cv2.imwrite(o,(np.clip(q,0,1)[...,::-1]*255+.5).astype('u1'))
