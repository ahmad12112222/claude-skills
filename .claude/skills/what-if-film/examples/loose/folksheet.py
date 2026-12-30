import sys,math
from gl3 import *;from actor import *
import cv2
from PIL import Image,ImageDraw,ImageFont
B_='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';O='/home/user/videos/'
bgc=dict(pip='F2B66A',nan='9ACBB8',tobi='8FB4E8',bex='F0A0A8',rocco='F0D08A',lena='A8B8E8',crane='B8D8A0',quill='D8B0D8')
rgb=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)
if sys.argv[1]=='x':
    S,R=dict(a=440),None;w=440;rows=dict(pip='smile shock scared cry proud think',nan='smile laugh sus disgust angry sad',tobi='laugh smirk shock worry think shout',bex='sus smirk disgust angry smile tired',rocco='angry shout proud laugh worry scared',lena='smile shock sad cry angry smirk',crane='greedy smirk laugh stern shock sus',quill='tired stern shout worry disgust shock')
    N=dict(cry='crying',sus='suspicious',think='thinking',disgust='disgusted',shock='shocked');G=GL(w,w,2.);im=np.zeros((w*8,w*6,3),np.float32)
    for j,(n,e) in enumerate(rows.items()):
        for i,x in enumerate(e.split()):
            r=[(-16,0,0),(14,-4,5),(-10,5,-5),(8,8,3),(-20,-5,4),(12,2,-6)][i];a=Actor(n,[(0,D(turn=r[0],hp=r[1],hr=r[2]))],[(0,x)],lively=0,seed=3);f=a.at(0.);h=a.B.at['head'][1];q=G.draw([f],(h[0],h[1]-1.75,h[2]+.12),(h[0],h[1],h[2]+.092),118,L=(-.62,-.70,.55),rim=.12);al=q[...,3:]/255.;yy,xx=np.mgrid[:w,:w]/w-.5;c=rgb(bgc[n])*(.86+.20*np.exp(-(xx**2+yy**2)*5))[...,None];im[j*w:j*w+w,i*w:i*w+w]=q[...,:3]+(1-al)*c
    I=Image.fromarray(im.clip(0,255).astype(np.uint8));d=ImageDraw.Draw(I);f=ImageFont.truetype(B_,26);f2=ImageFont.truetype(B_,38)
    for j,(n,e) in enumerate(rows.items()):
        for i,x in enumerate(e.split()):d.text((i*w+w-14,j*w+14),N.get(x,x),font=f,fill='white',stroke_width=4,stroke_fill='#1A1430',anchor='ra')
        d.text((14,j*w+10),n.capitalize(),font=f2,fill='#FFE08A',stroke_width=5,stroke_fill='#1A1430')
    I.save(O+'side_characters_expressions.png')
else:
    W,H=2600,1200;G=GL(W,H,1.6);Q=[('pip','smile',D(lx=-.23,ly=-.02,lz=.11,rx=.23,ry=-.02,rz=.11)),('nan','smile',D(lx=-.10,ly=-.24,lz=.22,rx=.10,ry=-.25,rz=.20)),('bex','sus',D(lx=-.23,ly=-.02,lz=.12,ht=16)),('lena','smile',D(rx=.22,ry=-.02,rz=.12)),('rocco','stern',D(lx=-.38,rx=.38,lz=.02,rz=.02)),('tobi','laugh',D(rx=.34,ry=-.22,rz=.56)),('quill','tired',D(bend=5)),('crane','smirk',D(rx=.12,ry=-.26,rz=.40))]
    X=[-2.55,-1.86,-1.16,-.46,.36,1.16,1.86,2.58];F=[]
    for i,((n,e,p),x) in enumerate(zip(Q,X)):F.append(Actor(n,[(0,D(turn=-x*7,**p))],[(0,e)],((0,'relax','open' if n=='tobi' else 'fist' if n=='crane' else 'relax'),),lively=0,seed=3,air=lambda p,t,x=x:dict(p,x=x)).at(0.))
    q=G.draw(F,(0,-9,1.15),(0,0,.99),50,L=(-.6,-.7,.6),rim=.12);al=q[...,3:]/255.;yy=np.mgrid[:H,:W][0]/H;c=rgb('B9C6F0')*(1-yy[...,None]*.25)+0;fl=yy>.80;c[fl]=rgb('7E86BE');sh=G.sha.astype(np.float32)/255 if G.sha is not None else 0
    if G.sha is not None:c=c*(1-sh[...,None]*.40*fl[...,None])
    I=Image.fromarray((q[...,:3]+(1-al)*c).clip(0,255).astype(np.uint8));d=ImageDraw.Draw(I);f=ImageFont.truetype(B_,38)
    M=persp(50,W/H)@look((0,-9,1.15),(0,0,.99))
    for (n,_,_),x in zip(Q,X):v=M@np.array([x,0,-.10,1]);d.text(((v[0]/v[3]+1)*W/2,(1-v[1]/v[3])*H/2+20),dict(crane='Silas Crane',quill='Mr Quill').get(n,n.capitalize()),font=f,fill='#FFE08A',stroke_width=6,stroke_fill='#1A1430',anchor='ma')
    I.save(O+'side_characters_lineup.png')
