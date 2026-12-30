import sys;from gl3 import *;from actor import *
import cv2
h=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],np.float32)
def comp(q,c):al=q[...,3:]/255.;return (q[...,:3]+(1-al)*c).clip(0,255).astype(np.uint8)
def face(n,e,w=600,tu=-14,g=None,lens=112):
    a=Actor(n,[(0,D(turn=tu))],[(0,e)],lively=0,seed=3);z=a.at(0.);p=a.B.at['head'][1];return (g or GL(w,w,2.)).draw([z],(p[0],p[1]-1.75,p[2]+.12),(p[0],p[1],p[2]+.105),lens,L=(-.62,-.70,.55),rim=.12)
def full(L,W,H,dist,lens,zc,g=None):
    F=[]
    for n,x,e,p,gr,k in L:
        a=Actor(n,[(0,D(turn=-x*7,**p))],[(0,e)] if n!='goliath' else (),((0,*gr),),lively=0,seed=3,k=k.pop('k',1.),air=lambda p,t,x=x:dict(p,x=x),**{q:v for q,v in k.items() if q!='dk'});a.dk=k.get('dk',1.);F.append(a.at(0.))
    g=g or GL(W,H,1.6);return g.draw(F,(0,-dist,1.15),(0,0,zc),lens,L=(-.6,-.7,.6),rim=.12),g

if __name__=='__main__':
    from PIL import Image,ImageDraw,ImageFont
    B_='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';W,H=2600,1060;hip=lambda s:{f'{s}x':(-.30 if s=='l' else .30)}
    up=D(lx=-.17,ly=-.30,lz=.36,rx=.17,ry=-.34,rz=.40)
    L=[('remi',-3.42,'laugh',D(rx=.30,ry=-.14,rz=.56),('relax','fist'),{}),('inky',-2.32,'calm',{},('relax','relax'),dict(sh=('2E2A44','161228'),tr=('E2702E','8E3A2E'),bare=1,dk=2.2)),('sable',-1.30,'sus',D(lx=-.07,ly=-.24,lz=.17,rx=.09,ry=-.26,rz=.20),('relax','relax'),{}),('zip',-.35,'proud',D(rx=.34,ry=-.12,rz=.52),('relax','open'),{}),('bruna',.60,'angry',up,('fist','fist'),{}),('magnus',1.68,'smirk',D(lx=-.34,rx=.40,ry=-.22,rz=.34),('relax','open'),{}),('goliath',3.22,'calm',D(lx=-.52,ly=-.40,lz=.30,rx=.52,ry=-.42,rz=.36,lax=-.24,rax=.24),('fist','fist'),{})]
    q,g=full(L,W,H,9,39,1.02);yy=np.mgrid[:H,:W][0]/H;c=h('5A4E9A')*(1-yy[...,None])+h('E88A6A')*yy[...,None];M=persp(39,W/H)@look((0,-9,1.15),(0,0,1.02));P=lambda x,z:(lambda v:((v[0]/v[3]+1)*W/2,(1-v[1]/v[3])*H/2))(M@np.array([x,0,z,1]));fl=np.mgrid[:H,:W][0]>P(0,.10)[1];c[fl]=h('3A2E5E')
    if g.sha is not None:c=c*(1-(g.sha.astype(np.float32)/255)[...,None]*.45*fl[...,None])
    top=Image.fromarray(comp(q,c));d=ImageDraw.Draw(top);NM=dict(remi='Remi, your cousin',inky='Inky',sable='Sable',zip='Zip',bruna='Bruna',magnus='Magnus Holt',goliath='Goliath')
    for l in L:x,y=P(l[1],-.13);d.text((x,y+8),NM[l[0]],font=ImageFont.truetype(B_,36),fill='#FFE08A',stroke_width=6,stroke_fill='#1A1430',anchor='ma')
    g=GL(520,520,2.);O=Image.new('RGB',(W,H+520));O.paste(top,(0,0));cl=['F2A66A','A48AE0','B8E070','7AA0E8','E87A7A']
    for i,(n,e) in enumerate((('remi','shock'),('sable','stern'),('zip','laugh'),('bruna','cry'),('magnus','angry'))):O.paste(Image.fromarray(comp(face(n,e,520,14*(-1)**i,g),h(cl[i]))),(i*520,H))
    O.save('/home/user/videos/hits_characters.png');O.resize((1950,1185)).save('z.png')
