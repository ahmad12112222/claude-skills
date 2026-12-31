import json,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
N=dict(a='Dad,Mum,Inku (baby),Inku (4),Inku (9),Pip,Nico,Gran,Uncle Len,Auntie Bee'.split(','),b='Grandad Stan,Omari,Wren,Tess,Aya,Finn,Jun,Rosa,Zed,Kit'.split(','),c='Mr Holt,Miss Fox,Chef Bruno,Postie Poppy,PC Ned,Builder Bob,Farmer Fern,Kai,Sal,Ivy,Noor,Lulu'.split(','))
T=dict(a='THE FAMILY',b='THE STREET & SCHOOL',c='THE TOWN');f=lambda s,w='Bold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s);O=[]
for r in 'abc':
    im=Image.open(f'cq_{r}.png').convert('RGB');J=json.load(open(f'cq_{r}.png.json'));sw=J[-1];R=sw/2+.12;w,h=im.size;c=Image.new('RGB',(w,h+44),'#1A1238');c.paste(im,(0,0));d=ImageDraw.Draw(c);d.text((18,12),T[r],font=f(26,'ExtraBold'),fill='white',stroke_width=3,stroke_fill='#1A1238')
    for (x,_),n in zip(J[:-1],N[r]):X=w/2+x/R*w/2;s=20 if len(n)<11 else 18;d.text((X,h+22),n,font=f(s),fill='white',anchor='mm')
    O.append(np.array(c))
z=np.vstack(O);Image.fromarray(z).save('/home/user/videos/new_style/cast_all_32.png');print(z.shape)
