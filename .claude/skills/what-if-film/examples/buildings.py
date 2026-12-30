"""City kit: nine kinds of building with their own walls, windows, crowns and rooftop clutter. TIME = night | sunset | day."""
import os,math,random,bpy
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from mathutils import Vector as V
tau=math.tau;CW,CH,NC,NR=64,80,12,12
rgb=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
def mixc(a,b,t):return tuple(int(x+(y-x)*t) for x,y in zip(a,b))
def lin(h):return [((c/255)/12.92 if c/255<=.04045 else ((c/255+.055)/1.055)**2.4) for c in rgb(h)]+[1]
# wall light, wall dark, trim, glass, accent, cell width m, floor height m
KINDS=dict(
 brick=[('A8503C','7C3438','E0C4A0','2C3A56','4E8A72'),('8C5A4A','643C40','D8C8B4','2A3450','C89A4A'),('C07A4E','8E5042','F0DCB8','30405C','3E6A8A')],
 glass=[('3E8C9C','245C74','B8E4E6','58B4BE','F2C45C'),('4A6CB0','2C4480','C4D4F6','7A9CDC','E8F0FF'),('6A5AA4','42387A','D8C8F4','9A88D0','FF9A8A')],
 deco=[('D8C09A','A4866E','F4E2BC','34405E','E8B04A'),('B8A8A0','85767E','E6DCD2','303A58','D89A4A'),('C49A8A','906A6C','F0D2C0','3A3E5C','F0C060')],
 concrete=[('8E8C9C','65637A','B4B2C2','28304A','E07A4A'),('A09488','746A6C','C8BCAE','2C344C','5AA0A8')],
 resi=[('D89A58','A46A4A','F4E0BC','3A4664','3E7A6A'),('C8707A','924A5E','F6D8C8','3A4060','2E5A7A'),('7AA08A','52766E','E4ECD4','34445C','D8784A'),('E4D2A8','AE9880','FFF4DC','3C4660','B0524A')],
 slab=[('343C5C','242A46','5C6690','4A5C86','42D8CF'),('4A3A54','32283E','7A6488','5E5480','FF7A5C')],
 ring=[('E0DCEC','A8A2C4','FFFFFF','3A5478','F2C45C'),('9CC0C8','6C90A2','E4F6F6','2E4C68','FF8A6A')],
 mansard=[('C8B8A8','94868A','EFE4D4','343C58','4E9A86'),('B49890','806C74','E8D6CA','343A56','5A5E86')],
 wedge=[('5A4E8C','3A3266','B0A0E8','8A7CCC','5FF0D0'),('2E6A74','1E4654','8ED8D8','4AA0A8','FFB45C')])
SIZE=dict(brick=(2.7,3.5),glass=(2.4,3.4),deco=(2.6,3.6),concrete=(3.2,3.5),resi=(3.2,3.4),slab=(2.6,3.3),ring=(2.4,3.4),mansard=(2.8,3.7),wedge=(2.4,3.4))
LITP=dict(night=.40,sunset=.20,day=.03)
def facade(kind,p,time,seed):
    """picture of the wall; alpha marks what glows"""
    r=random.Random(seed);W,H=CW*NC,CH*NR;wall,dark,trim,gls,acc=[rgb(c) for c in p];im=Image.new('RGB',(W,H),wall);gl=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);g=ImageDraw.Draw(gl);sky=dict(night=rgb('6E9CC0'),sunset=rgb('FFB884'),day=rgb('D8F0FF'))[time]
    warm=[rgb(c) for c in('FFD488','FFC26A','FFE4AE','FFB25A','F6E8C8','BFE8E6')]
    for _ in range(26):   # weathering: big soft patches, never dots
        x,y=r.randrange(W),r.randrange(H);a,b=r.randrange(60,200),r.randrange(30,110);l=Image.new('L',(W,H),0);ImageDraw.Draw(l).ellipse([x-a,y-b,x+a,y+b],fill=r.randrange(14,40));im.paste(Image.new('RGB',(W,H),dark if r.random()<.6 else trim),(0,0),l.resize((W//8,H//8)).filter(ImageFilter.GaussianBlur(5)).resize((W,H)))
    d=ImageDraw.Draw(im)
    def pane(x0,y0,x1,y1,on,style=0):   # a room behind glass
        w,h=x1-x0,y1-y0
        if on:
            c=r.choice(warm);d.rectangle([x0,y0,x1,y1],fill=c);q=r.random();dk=mixc(c,rgb('A05A3C'),.55)
            if q<.26:d.polygon([(x0,y0),(x0+w*.32,y0),(x0+w*.18,y1),(x0,y1)],fill=dk);d.polygon([(x1,y0),(x1-w*.32,y0),(x1-w*.18,y1),(x1,y1)],fill=dk)
            elif q<.42:d.rectangle([x0,y0,x1,y0+h*r.uniform(.25,.6)],fill=dk)
            elif q<.54:[d.line([(x0,y),(x1,y)],fill=dk,width=1) for y in range(int(y0),int(y0+h*.7),5)]
            elif q<.66:   # someone home
                cx=x0+w*r.uniform(.3,.7);k=min(w,h)*.15;f=rgb('4A2E48');d.ellipse([cx-k,y1-h*.62,cx+k,y1-h*.62+2*k],fill=f);d.polygon([(cx-k*1.9,y1),(cx-k*1.3,y1-h*.62+2.2*k),(cx+k*1.3,y1-h*.62+2.2*k),(cx+k*1.9,y1)],fill=f)
            elif q<.76:cx=x0+w*.5;d.line([(cx,y0),(cx,y0+h*.25)],fill=dk,width=2);d.polygon([(cx-w*.2,y0+h*.38),(cx-w*.08,y0+h*.25),(cx+w*.08,y0+h*.25),(cx+w*.2,y0+h*.38)],fill=rgb('FFFBE8'))
            else:d.rectangle([x0,y1-h*.22,x1,y1],fill=mixc(c,rgb('B8683C'),.35))
            g.rectangle([x0,y0,x1,y1],fill=255)
        else:
            d.rectangle([x0,y0,x1,y1],fill=gls);d.rectangle([x0,y0,x1,y0+h*.18],fill=mixc(gls,rgb('0C1024'),.45))
            if r.random()<.55:a=w*r.uniform(.1,.5);d.polygon([(x0+a,y1),(x0+a+w*.28,y1),(min(x1,x0+a+w*.62),y0+h*.2),(min(x1,x0+a+w*.34),y0+h*.2)],fill=mixc(gls,sky,.38))
    for j in range(NR):
        rowlit=r.random()
        for i in range(NC):
            x,y=i*CW,j*CH;P=LITP[time]*(1.0 if kind not in('slab','concrete') else (2.1 if rowlit<.40 else .25));on=r.random()<P;ink=mixc(dark,(20,16,40),.55)
            if kind=='brick':
                for q in range(0,CH,10):
                    d.line([(x,y+q),(x+CW,y+q)],fill=mixc(wall,dark,.55),width=1)
                    for k in range(3):
                        if r.random()<.14:bx=x+k*22+(q//10%2)*10;d.rectangle([bx,y+q+1,bx+18,y+q+9],fill=mixc(wall,r.choice((trim,dark,dark)),.30))
                d.rectangle([x+14,y+12,x+50,y+66],fill=ink);d.rectangle([x+11,y+6,x+53,y+14],fill=trim);d.rectangle([x+9,y+64,x+55,y+70],fill=trim);d.line([(x+9,y+71),(x+55,y+71)],fill=ink,width=2);pane(x+17,y+16,x+47,y+62,on);d.line([(x+17,y+38),(x+47,y+38)],fill=trim,width=3);d.line([(x+32,y+16),(x+32,y+62)],fill=trim,width=2)
                if r.random()<.10:d.rectangle([x+22,y+50,x+42,y+64],fill=rgb('B8B4C4'));[d.line([(x+24,y+q),(x+40,y+q)],fill=rgb('6A6884')) for q in(54,58,61)]
            elif kind in('glass','wedge'):
                t=(j+.5)/NR;d.rectangle([x,y,x+CW,y+CH],fill=mixc(gls,wall,.25+.6*t))
                if on:pane(x+3,y+4,x+CW-3,y+CH-16,True)
                elif r.random()<.22:d.rectangle([x+3,y+4,x+CW-3,y+CH-16],fill=mixc(gls,sky,.30))
                d.rectangle([x,y+CH-14,x+CW,y+CH],fill=mixc(dark,wall,.3));d.line([(x,y+CH-14),(x+CW,y+CH-14)],fill=trim,width=2);d.line([(x,y),(x,y+CH)],fill=trim if i%4==0 else mixc(trim,wall,.5),width=4 if i%4==0 else 2)
            elif kind=='deco':
                d.rectangle([x+16,y,x+48,y+CH],fill=dark);d.line([(x+15,y),(x+15,y+CH)],fill=ink,width=2);d.line([(x+6,y),(x+6,y+CH)],fill=mixc(wall,dark,.5),width=2);d.line([(x+49,y),(x+49,y+CH)],fill=trim,width=3);pane(x+19,y+8,x+45,y+54,on);d.line([(x+32,y+8),(x+32,y+54)],fill=ink,width=2);d.polygon([(x+18,y+76),(x+32,y+60),(x+46,y+76)],fill=acc);d.polygon([(x+24,y+76),(x+32,y+67),(x+40,y+76)],fill=dark)
            elif kind=='concrete':
                d.rectangle([x,y+14,x+CW,y+52],fill=ink);pane(x+2,y+20,x+CW-2,y+50,on);d.line([(x+CW//2,y+20),(x+CW//2,y+50)],fill=ink,width=2);d.line([(x,y+53),(x+CW,y+53)],fill=trim,width=3);d.line([(x,y+CH-1),(x+CW,y+CH-1)],fill=mixc(wall,dark,.6),width=1)
                if i%3==0:d.line([(x,y),(x,y+14)],fill=dark,width=2);d.line([(x,y+54),(x,y+CH)],fill=dark,width=2)
                if r.random()<.28:sx=x+r.randrange(8,50);d.polygon([(sx,y+55),(sx+7,y+55),(sx+5,y+CH-2),(sx+2,y+CH-2)],fill=mixc(wall,dark,.45))
            elif kind=='resi':
                d.rectangle([x+20,y+12,x+44,y+58],fill=trim);pane(x+23,y+15,x+41,y+55,on);d.line([(x+32,y+15),(x+32,y+55)],fill=trim,width=2)
                for sx in(x+8,x+45):d.rectangle([sx,y+12,sx+11,y+58],fill=acc);[d.line([(sx+1,y+q),(sx+10,y+q)],fill=mixc(acc,(20,20,50),.35)) for q in range(16,57,5)]
                d.rectangle([x+16,y+58,x+48,y+62],fill=trim);d.line([(x+16,y+63),(x+48,y+63)],fill=dark,width=2)
                if r.random()<.25:[d.ellipse([x+18+q*6,y+50,x+27+q*6,y+59],fill=r.choice((rgb('5E9A5A'),rgb('E8607A'),rgb('F2C45C')))) for q in range(4)]
                d.line([(x,y+CH-2),(x+CW,y+CH-2)],fill=mixc(wall,trim,.5),width=2)
            elif kind=='slab':
                pane(x+4,y+8,x+CW-4,y+58,on);d.rectangle([x,y+58,x+CW,y+CH],fill=wall);d.line([(x,y+60),(x+CW,y+60)],fill=trim,width=2);d.rectangle([x-3,y,x+3,y+CH],fill=trim if i%3==0 else dark)
            elif kind=='ring':
                d.rectangle([x,y+22,x+CW,y+60],fill=ink);pane(x+1,y+25,x+CW-1,y+58,on);d.line([(x,y+62),(x+CW,y+62)],fill=dark,width=4);d.line([(x,y+20),(x+CW,y+20)],fill=trim,width=3);d.line([(x,y+22),(x,y+60)],fill=trim,width=2)
            elif kind=='mansard':
                d.line([(x,y+2),(x+CW,y+2)],fill=mixc(wall,dark,.4),width=2);d.rectangle([x+18,y+16,x+46,y+66],fill=trim);pane(x+21,y+20,x+43,y+63,on);d.line([(x+32,y+20),(x+32,y+63)],fill=trim,width=2);d.line([(x+21,y+36),(x+43,y+36)],fill=trim,width=2);d.polygon([(x+13,y+15),(x+32,y+4),(x+51,y+15)],fill=trim) if j%2 else d.rectangle([x+14,y+9,x+50,y+15],fill=trim);d.line([(x+13,y+16),(x+51,y+16)],fill=dark,width=2);d.rectangle([x+15,y+66,x+49,y+70],fill=trim)
                if j%4==3:d.rectangle([x,y+CH-8,x+CW,y+CH],fill=trim);d.line([(x,y+CH-1),(x+CW,y+CH-1)],fill=dark,width=2)
    if kind in('glass','wedge'):   # sky sliding across the panes
        for q in range(3):x0=r.randrange(W);w=r.randrange(60,170);l=Image.new('L',(W,H),0);e=ImageDraw.Draw(l);[e.polygon([(x0+s,H),(x0+w+s,H),(x0+w+H*.55+s,0),(x0+H*.55+s,0)],fill=62) for s in(0,-W)];im.paste(Image.new('RGB',(W,H),sky),(0,0),l)
    im.putalpha(gl);return im
SUNV=(-.62,-.58,.53)
SHADE=dict(night=('C2B4D6','6A5C96'),sunset=('FFD8B4','8A5C8E'),day=('FFFFFF','8E94CC'))   # lit side, dark side
class City:
    def __init__(s,out,time='night',seed=4,line=.22):
        s.t=time;s.out=out;s.r=random.Random(seed);s.v=[];s.f=[];s.uv=[];s.mi=[];s.m=[];s.ix={};s.line=line;os.makedirs(out+'/fac',exist_ok=True)
    def mat(s,key,make):
        if key not in s.ix:s.ix[key]=len(s.m);s.m.append(make())
        return s.ix[key]
    def _shade(s,t,col,glow=None):   # flat light side and dark side; windows keep their own light
        n=t.nodes;L=t.links.new;g=n.new('ShaderNodeNewGeometry');d=n.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';d.inputs[1].default_value=SUNV;L(g.outputs['Normal'],d.inputs[0]);gt=n.new('ShaderNodeMath');gt.operation='GREATER_THAN';gt.inputs[1].default_value=.30;L(d.outputs['Value'],gt.inputs[0])
        a,b=SHADE[s.t];m=n.new('ShaderNodeMix');m.data_type='RGBA';L(gt.outputs[0],m.inputs[0]);m.inputs[6].default_value=lin(b);m.inputs[7].default_value=lin(a);x=n.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L(m.outputs[2],x.inputs[7])
        if isinstance(col,str):x.inputs[6].default_value=lin(col)
        else:L(col,x.inputs[6])
        r_=x.outputs[2]
        if glow is not None:y=n.new('ShaderNodeMix');y.data_type='RGBA';L(glow,y.inputs[0]);L(r_,y.inputs[6]);L(col,y.inputs[7]);r_=y.outputs[2]
        e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial');L(r_,e.inputs[0]);L(e.outputs[0],o.inputs[0])
    def wallm(s,kind,k):
        def mk():
            p=f'{s.out}/fac/{kind}{k}_{s.t}.png'
            if not os.path.exists(p):q=f'{p}.{os.getpid()}.png';facade(kind,KINDS[kind][k],s.t,hash((len(kind),k))%999).save(q);os.replace(q,p)
            m=bpy.data.materials.new(f'bw_{kind}{k}');m.use_nodes=True;t=m.node_tree;t.nodes.clear();im=t.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(p);im.image.alpha_mode='CHANNEL_PACKED';s._shade(t,im.outputs[0],im.outputs[1]);return m
        return s.mat((kind,k),mk)
    def flatm(s,h):
        def mk():m=bpy.data.materials.new('bf_'+h);m.use_nodes=True;t=m.node_tree;t.nodes.clear();s._shade(t,h);return m
        return s.mat('f'+h,mk)
    def glowm(s,h,k=1.0):
        def mk():m=bpy.data.materials.new('bg_'+h);m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=lin(h);e.inputs[1].default_value=k;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);return m
        return s.mat('g'+h,mk)
    def signm(s,txt,bg,fg):
        def mk():
            p=f'{s.out}/fac/sg_{"".join(c for c in txt if c.isalnum()) or "drop"}{bg}.png';vert=len(txt)>1 and not txt.startswith('_');n=max(1,len(txt)) if vert else 1;im=Image.new('RGB',(128,110*n+20) if vert else (256,256),rgb(bg));d=ImageDraw.Draw(im);W,H=im.size;d.rectangle([5,5,W-6,H-6],outline=rgb(fg),width=5)
            if vert:
                f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',92);[d.text((64,65+110*i),c,font=f,fill=rgb(fg),anchor='mm') for i,c in enumerate(txt)]
            else:d.ellipse([78,110,178,210],fill=rgb(fg));d.polygon([(83,140),(128,34),(173,140)],fill=rgb(fg));d.ellipse([100,150,118,176],fill=(255,255,255))
            q=f'{p}.{os.getpid()}.png';im.save(q);os.replace(q,p);m=bpy.data.materials.new('sg_'+txt);m.use_nodes=True;t=m.node_tree;t.nodes.clear();i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p);e=t.nodes.new('ShaderNodeEmission');t.links.new(i.outputs[0],e.inputs[0]);o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);return m
        return s.mat('s'+txt+bg,mk)
    def face(s,pts,m,uv=None):
        b=len(s.v);s.v+=[tuple(p) for p in pts];s.f.append(tuple(range(b,b+len(pts))));s.uv+=uv or [(0,0)]*len(pts);s.mi.append(m)
    def prism(s,base,z0,z1,m,top,cell=None,tz=None,k=1):   # walls round an anticlockwise outline; cell puts whole windows on each wall
        n=len(base);tz=tz or [z1]*n;tp=[((x-sum(p[0] for p in base)/n)*k+sum(p[0] for p in base)/n,(y-sum(p[1] for p in base)/n)*k+sum(p[1] for p in base)/n) for x,y in base]
        for i in range(n):
            (x0,y0),(x1,y1)=base[i],base[(i+1)%n];(a0,b0),(a1,b1)=tp[i],tp[(i+1)%n];uv=None
            if cell:
                c=max(1,round(math.hypot(x1-x0,y1-y0)/cell[0]));u=s.r.randrange(NC);vv=lambda z:(z-z1)/(cell[1]*NR);uv=[(u/NC,vv(z0)),((u+c)/NC,vv(z0)),((u+c)/NC,vv(tz[(i+1)%n])),(u/NC,vv(tz[i]))]
            s.face([(x0,y0,z0),(x1,y1,z0),(a1,b1,tz[(i+1)%n]),(a0,b0,tz[i])],m,uv)
        s.face([(x,y,z) for (x,y),z in zip(tp,tz)],top)
    def box(s,x0,y0,z0,x1,y1,z1,m,top=None,cell=None,tz=None,k=1):s.prism([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],z0,z1,m,m if top is None else top,cell,tz,k)
    def cyl(s,x,y,r_,z0,z1,m,n=16,k=1,top=None,cell=None):s.prism([(x+r_*math.cos(tau*i/n),y+r_*math.sin(tau*i/n)) for i in range(n)],z0,z1,m,m if top is None else top,cell,None,k)
    def clutter(s,x,y,w,q,z,kind):   # what people leave on roofs
        r=s.r;F=s.flatm;gy,dk,wd=F('8A8CA4'),F('4A4C68'),F('8A5A40')
        opts=['tank','ac','hut','mast','garden','bill'];pick=r.sample(opts,3 if min(w,q)>7 else 2)
        spots=[(-.45,.35),(.42,.30),(.35,-.40),(-.40,-.38)];r.shuffle(spots)
        for o,(a,b) in zip(pick,spots):
            cx,cy=x+a*w,y+b*q
            if o=='tank' and kind in('brick','deco','mansard','resi'):
                for i in(-1,1):
                    for j in(-1,1):s.box(cx+i*1.2-.12,cy+j*1.2-.12,z,cx+i*1.2+.12,cy+j*1.2+.12,z+2.6,dk)
                s.cyl(cx,cy,2.0,z+2.5,z+6.0,wd);s.cyl(cx,cy,2.3,z+6.0,z+7.6,F('5E3A38'),16,.04);s.cyl(cx,cy,2.06,z+3.4,z+3.6,dk);s.cyl(cx,cy,2.06,z+4.9,z+5.1,dk)
            elif o=='hut':s.box(cx-2,cy-1.8,z,cx+2,cy+1.8,z+3.2,F('A89A9C'),dk);s.box(cx-.6,cy-1.86,z,cx+.6,cy-1.8,z+2.2,s.glowm('FFC87A'));s.box(cx-2.3,cy-2.1,z+3.2,cx+2.3,cy+2.1,z+3.5,dk)
            elif o=='mast':
                s.box(cx-.14,cy-.14,z,cx+.14,cy+.14,z+9,gy);[s.box(cx-1.2+.3*i,cy-.08,z+4+1.6*i,cx+1.2-.3*i,cy+.08,z+4.2+1.6*i,gy) for i in range(3)];s.cyl(cx,cy,.36,z+9,z+9.7,s.glowm('FF4A4A',1.3),8)
            elif o=='garden':
                s.box(cx-2.4,cy-1.4,z,cx+2.4,cy+1.4,z+.7,wd)
                for i in range(5):t=r.uniform(1.0,1.7);s.cyl(cx-2+i,cy+r.uniform(-.5,.5),t*.7,z+.7,z+.7+t,F(r.choice(('4E8A5E','6AA05A','3E7058'))),8,.45)
            elif o=='bill' and w>7:
                bg,fg=r.choice((('E84A5A','FFF4E0'),('2A2F6A','6FF0E0'),('F2B83A','3A2038')));m=s.signm('_',bg,fg);[s.box(cx+i*2-.12,cy-.12,z,cx+i*2+.12,cy+.12,z+2.2,dk) for i in(-1,1)];s.box(cx-3,cy-.2,z+2.0,cx+3,cy+.2,z+6.4,dk);s.face([(cx-2.8,cy-.24,z+2.2),(cx+2.8,cy-.24,z+2.2),(cx+2.8,cy-.24,z+6.2),(cx-2.8,cy-.24,z+6.2)],m,[(0,0),(1,0),(1,1),(0,1)])
            else:
                for i in range(r.choice((2,3))):s.box(cx-2+i*1.9,cy-1,z,cx-.6+i*1.9,cy+.8,z+1.3,gy,F('B4B6C8'));s.box(cx-1.8+i*1.9,cy-1.04,z+.25,cx-.8+i*1.9,cy-1,z+1.05,dk)
    def tower(s,x,y,w,q,z0,h,kind=None,k=None):
        r=s.r;big=h-z0>75;kind=kind or r.choices(('brick','glass','deco','concrete','resi','slab','ring','mansard','wedge'),(1.0,3,3,1,.6,2,1.3,.3,2) if big else (3.2,1.2,1.4,1.5,3,1.2,.7,2.2,.7))[0];k=r.randrange(len(KINDS[kind])) if k is None else k;P=KINDS[kind][k];cell=SIZE[kind];W=s.wallm(kind,k);F=s.flatm;tr,dk=F(P[2]),F(P[1]);rf=F(dict(brick='6A5A68',resi='9A6A5E').get(kind,'5A5E7E'))
        cw,fh=cell;w=max(2,round(2*w/cw))*cw/2;q=max(2,round(2*q/cw))*cw/2;h=z0+round((h-z0)/fh)*fh
        B=lambda a,b,c0,c1,**e:s.box(x-a,y-b,c0,x+a,y+b,c1,W,rf,cell,**e);R=lambda a,b,c,t,m,e=.45:s.box(x-a-e,y-b-e,c,x+a+e,y+b+e,c+t,m)
        def parapet(a,b,z,m,t=.9,e=.35):
            R(a,b,z,.35,m,e)
            for (x0,y0,x1,y1) in((-a-e,-b-e,a+e,-b-e+.5),(-a-e,b+e-.5,a+e,b+e),(-a-e,-b-e,-a-e+.5,b+e),(a+e-.5,-b-e,a+e,b+e)):s.box(x+x0,y+y0,z+.3,x+x1,y+y1,z+t,m)
        if kind=='brick':
            B(w,q,z0,h);R(w,q,h-.5,.5,tr,.25);R(w,q,h,.8,tr,.75);[s.box(x-w+.5+i*1.35,y-q-.55,h-1.3,x-w+.95+i*1.35,y-q,h-.45,tr) for i in range(int(2*w/1.35))];parapet(w,q,h+.8,dk,.8,.2);s.clutter(x,y,w,q,h+1.0,kind)
            ir=F('2A2C44');fx=x-cw*(1 if round(2*w/cw)%2==0 else .5)   # fire escape zigzag
            for i in range(1,min(9,int((h-z0)/fh))):
                z=h-i*fh-.4;s.box(fx-1.9,y-q-1.3,z,fx+1.9,y-q,z+.12,ir);s.box(fx-1.9,y-q-1.3,z+.95,fx+1.9,y-q-1.22,z+1.05,ir);[s.box(fx-1.9+j*.94,y-q-1.3,z,fx-1.82+j*.94,y-q-1.22,z+1.0,ir) for j in range(5)];a,b=(fx-1.5,fx+1.3) if i%2 else (fx+1.3,fx-1.5);s.face([(a,y-q-.9,z),(a+.35,y-q-.9,z),(b+.35,y-q-.9,z+fh),(b,y-q-.9,z+fh)],ir)
        elif kind=='glass':
            B(w,q,z0,h);[s.box(x+i*w-.35,y+j*q-.35,z0,x+i*w+.35,y+j*q+.35,h+2.4,tr) for i in(-1,1) for j in(-1,1)];t=h-fh*max(2,round((h-z0)/fh*.32));R(w,q,t,.8,tr,.3);R(w,q,h,.6,dk,.2);s.box(x-w,y-q,h+1.9,x+w,y-q+.3,h+2.4,s.glowm(P[4]) if s.t!='day' else tr);s.box(x-w,y-q,h+1.9,x-w+.3,y+q,h+2.4,s.glowm(P[4]) if s.t!='day' else tr);s.box(x-w*.45,y-q*.45,h+.6,x+w*.45,y+q*.45,h+3.6,dk,rf);s.clutter(x,y,w*.8,q*.8,h+.6,'glass')
        elif kind=='deco':
            H=h-z0;t1=z0+round(H*.62/fh)*fh;t2=z0+round(H*.84/fh)*fh;f1=lambda a,c:max(cw,round(2*a*c/cw)*cw/2);a2,b2,a3,b3=f1(w,.74),f1(q,.74),f1(w,.46),f1(q,.46);B(w,q,z0,t1);parapet(w,q,t1,tr,1.1);B(a2,b2,t1,t2);parapet(a2,b2,t2,tr,1.0);B(a3,b3,t2,h);R(a3,b3,h,.8,F(P[4]),.4)
            for a,b,t in((w,q,t1),(a2,b2,t2)):[s.box(x+i*a-.5,y+j*b-.5,t,x+i*a+.5,y+j*b+.5,t+2.8,tr,k=.4) for i in(-1,1) for j in(-1,1)]
            s.box(x-a3*.8,y-b3*.8,h+.8,x+a3*.8,y+b3*.8,h+3.2,W,tr,cell);s.box(x-a3*.7,y-b3*.7,h+3.2,x+a3*.7,y+b3*.7,h+9,F(P[4]),k=.10);s.box(x-.15,y-.15,h+8,x+.15,y+.15,h+15,tr);s.cyl(x,y,.35,h+15,h+15.7,s.glowm('FF4A4A',1.3),8)
        elif kind=='concrete':
            B(w,q,z0,h);parapet(w,q,h,tr,1.3,.5);s.box(x+w*.35,y-q-1.6,z0,x+w*.75,y-q,h+4,F(P[0]),dk);s.box(x+w*.50,y-q-1.66,z0,x+w*.60,y-q-1.6,h+2,s.glowm('FFC27A') if s.t!='day' else dk);s.clutter(x-w*.2,y,w*.75,q,h+.35,kind)
        elif kind=='resi':
            B(w,q,z0,h);R(w,q,h,.45,tr,.6);n=round(2*w/cw)
            for i in range(1,min(12,int((h-z0)/fh))):
                for c in range(n):
                    if (c*7+i*3+int(x))%5<2:continue
                    if c%2==int(x/17)%2:
                        cx=x-w+(c+.5)*cw;z=h-i*fh+.25;s.box(cx-1.3,y-q-1.25,z,cx+1.3,y-q,z+.22,tr);s.box(cx-1.3,y-q-1.25,z+.22,cx+1.3,y-q-1.12,z+1.1,F(P[4]))
            if r.random()<.5:s.box(x-w-.6,y-q-.6,h+.45,x+w+.6,y+q+.6,h+5,F('A8503E' if k!=2 else '4E5A7A'),k=.30);s.box(x+w*.3,y,h+1,x+w*.3+1.2,y+1.2,h+5.4,F('8A4A40'))
            else:parapet(w,q,h+.45,tr,.9,.3);s.clutter(x,y,w,q,h+.8,kind)
        elif kind=='slab':
            B(w,q,z0,h);R(w,q,h,.8,tr,.2);g_=s.glowm(P[4]) if s.t!='day' else tr;s.box(x-w-.25,y-q-.25,z0,x-w+.15,y-q+.15,h+3,g_);s.box(x-w-.2,y-q-.2,h+.8,x+w+.2,y-q+.1,h+1.3,g_);s.box(x-w*.6,y-q*.6,h+.8,x+w*.5,y+q*.5,h+5,dk,rf);[s.box(x-w*.55+i*1.1,y-q*.6-.06,h+1.4,x-w*.55+i*1.1+.6,y-q*.6,h+4.4,F('5A5E7E')) for i in range(int(w*1.0))];s.clutter(x,y,w*.9,q*.9,h+.8,kind)
        elif kind=='ring':
            a=min(w,q);s.cyl(x,y,a,z0,h,W,28,1,rf,(cw,fh));[s.cyl(x,y,a+.5,z0+(h-z0)*t,z0+(h-z0)*t+.7,tr,28) for t in(.35,.7)];s.cyl(x,y,a+.6,h,h+1.0,tr,28);s.cyl(x,y,a*.72,h+1,h+1+fh,W,28,1,rf,(cw,fh));s.cyl(x,y,a*.8,h+1+fh,h+1.6+fh,s.glowm(P[4]) if s.t!='day' else tr,28,1,rf);s.cyl(x,y,a*.5,h+1.6+fh,h+4+fh,tr,20,.8,dk);s.box(x-.15,y-.15,h+fh,x+.15,y+.15,h+16,tr);s.cyl(x,y,.35,h+16,h+16.7,s.glowm('FF4A4A',1.3),8)
        elif kind=='mansard':
            B(w,q,z0,h);R(w,q,h,.7,tr,.7);c=F(P[4]);s.box(x-w-.1,y-q-.1,h+.7,x+w+.1,y+q+.1,h+6,c,F('46607A'),k=.74);n=round(2*w/cw)
            for i in range(n):
                if i%2 and n>3:continue
                cx=x-w+(i+.5)*cw;s.box(cx-.95,y-q+.1,h+1.0,cx+.95,y-q+2.4,h+3.6,tr);s.box(cx-.6,y-q+.04,h+1.4,cx+.6,y-q+.1,h+3.2,s.glowm('FFD488') if s.r.random()<LITP[s.t]*1.3 else F(P[3]));s.box(cx-1.15,y-q-.1,h+3.6,cx+1.15,y-q+2.6,h+4.4,c,k=.4)
            [s.box(x+i*w*.5-.7,y+.2,h+4,x+i*w*.5+.7,y+1.4,h+8.2,F('8A5048')) for i in(-1,1)]
        else:
            t=h+min(16,(h-z0)*.22);s.box(x-w,y-q,z0,x+w,y+q,h,W,F(P[2]),cell,[h,t,t,h]);g_=s.glowm(P[4]) if s.t!='day' else tr;e=.22;s.face([(x-w,y-q-e,h),(x+w,y-q-e,t),(x+w,y-q-e,t+.7),(x-w,y-q-e,h+.7)],g_);s.box(x-w-e,y-q-e,z0,x-w+.1,y-q+.1,h+.7,g_)
        if r.random()<.16 and kind not in('ring','deco','wedge') and s.t!='day':   # a tall lit sign on the front corner
            tx,bg,fg=r.choice((('HOTEL','5A1E3A','FF8FA0'),('NOODLES','1E3A4A','7FF0E0'),('24H','3A2A1E','FFC95C'),('GLOW','2A2050','C8B4FF'),('CINEMA','4A1E22','FFD27A')));H=1.9*len(tx)*.9;sx=x+w-1.0;a,b=h-3-H,h-3;s.box(sx-.2,y-q-2.6,a,sx+.2,y-q,b,F('2A2C44'))
            for o,sg in((-.24,1),(.24,-1)):s.face([(sx+o,y-q-(.1 if sg>0 else 2.5),a),(sx+o,y-q-(2.5 if sg>0 else .1),a),(sx+o,y-q-(2.5 if sg>0 else .1),b),(sx+o,y-q-(.1 if sg>0 else 2.5),b)],s.signm(tx,bg,fg),[(0,0),(1,0),(1,1),(0,1)])
        return kind
    def done(s,name='CITYB',ink=None):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f);[me.materials.append(m) for m in s.m];me.polygons.foreach_set('material_index',s.mi);l=me.uv_layers.new(name='UV');l.data.foreach_set('uv',[c for u in s.uv for c in u]);o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o)
        if s.line and ink:
            import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-4);b.to_mesh(me);b.free();k=len(me.materials);me.materials.append(ink);m=o.modifiers.new('line','SOLIDIFY');m.thickness=s.line;m.offset=1;m.use_flip_normals=True;m.material_offset=k;m.use_rim=False
        return o
