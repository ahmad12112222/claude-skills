import sys;from hitsheet import *
from PIL import Image,ImageDraw,ImageFont
B_='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';V_='/home/user/videos/'
def lineup(L,W,H,lens,zc,NM,sky=('5A4E9A','E88A6A'),fl_='3A2E5E',fs=36,lz=-.13):
    q,g=full(L,W,H,9,lens,zc);yy=np.mgrid[:H,:W][0]/H;c=h(sky[0])*(1-yy[...,None])+h(sky[1])*yy[...,None];M=persp(lens,W/H)@look((0,-9,1.15),(0,0,zc));P=lambda x,z:(lambda v:((v[0]/v[3]+1)*W/2,(1-v[1]/v[3])*H/2))(M@np.array([x,0,z,1]));fl=np.mgrid[:H,:W][0]>P(0,.10)[1];c[fl]=h(fl_)
    if g.sha is not None:c=c*(1-(g.sha.astype(np.float32)/255)[...,None]*.45*fl[...,None])
    I=Image.fromarray(comp(q,c));d=ImageDraw.Draw(I)
    for l,n in zip(L,NM):x,y=P(l[1],lz);d.multiline_text((x,y+6),n,font=ImageFont.truetype(B_,fs),fill='#FFE08A',stroke_width=6,stroke_fill='#1A1430',anchor='ma',align='center')
    return I
R=('relax','relax');IN=dict(sh=('2C2842','120E20'),tr=('4A4E66','282A44'))
if sys.argv[1]=='c':
    L=[('nico',-3.05,'laugh',D(rx=.27,ry=-.14,rz=.50),('relax','fist'),{}),('inky',-2.05,'calm',{},R,dict(stage=1,dk=1.,**IN)),('wren',-1.1,'calm',D(lx=-.07,ly=-.23,lz=.17,rx=.08,ry=-.25,rz=.19),R,{}),('gia',-.1,'sus',D(rx=.29,ry=-.03,rz=.10),R,{}),('dex',.9,'laugh',D(rx=.13,ry=-.30,rz=.42),('relax','point'),{}),('brock',2.0,'smirk',D(lx=-.42,rx=.42),('fist','fist'),{}),('brock10',3.25,'stern',D(lx=-.46,rx=.46),('fist','fist'),{})]
    top=lineup(L,2700,1080,38,1.02,('Nico\nyour cousin','Inky\nthe new kid','Wren\nthe quiet one','Gia','Dex','Brock\nthe bully','Brock\n10 years later'),fs=34)
    g=GL(450,450,2.);O=Image.new('RGB',(2700,1530));O.paste(top,(0,0))
    for i,(n,e,c) in enumerate((('nico','shock','8AD8B0'),('wren','think','F2D48A'),('gia','sus','F0A0C8'),('dex','laugh','A8C89A'),('brock','smirk','E88A8A'),('brock10','angry','A890E0'))):O.paste(Image.fromarray(comp(face(n,e,450,13*(-1)**i,g),h(c))),(i*450,1080))
    O.save(V_+'school_characters_new.png')
if sys.argv[1]=='s':
    L=[('inky',-1.95+1.3*i,m,D(lx=-.23-.035*i,rx=.23+.035*i),R if i<2 else ('fist','fist'),dict(stage=i+1,dk=1.,k=[.92,.99,1.10,1.24][i],**IN)) for i,m in enumerate(('worry','calm','sus','grit'))]
    lineup(L,2000,1125,58,.97,('Before','Year 1','Year 5','Year 10'),('8FA0D8','E8D8F0'),'6A6EA8',44).save(V_+'inky_hits_stored.png')
if sys.argv[1]=='g':
    L=[('goliath',.55,'calm',D(bend=16,lx=-.86,ly=-.42,lz=.12,rx=.86,ry=-.46,rz=.24,lax=-.30,rax=.30),('fist','fist'),dict(k=1.74)),('inky',-1.75,'worry',{},R,dict(stage=1,dk=1.,**IN)),('brock10',2.75,'smirk',{},R,{})]
    lineup(L,2000,1250,37,1.52,('Goliath','Inky','Brock'),('2A1C4A','C8503A'),'1E1430',44).save(V_+'goliath_new.png')

if sys.argv[1]=='h':
    p=D(rx=.10,ry=-.25,rz=.40)
    L=[('lulu',-3.15,'smile',D(rx=.27,ry=-.12,rz=.48),('relax','open'),{}),('amal',-2.1,'laugh',D(lx=-.07,ly=-.23,lz=.17,rx=.08,ry=-.25,rz=.19),R,{}),('priya',-1.05,'smirk',D(rx=.28,ry=-.03,rz=.10),R,{}),('omari',.05,'smile',{},R,{}),('kit',1.1,'sus',{},R,{}),('jay',2.1,'laugh',p,('relax','fist'),{}),('sven',3.15,'worry',{},R,{})]
    lineup(L,2500,1060,38,1.08,('Lulu','Amal','Priya','Omari','Kit','Jay','Sven'),('3E8FA6','F6E2B8'),'2E4A7A',38).save(V_+'hallway_students.png')
