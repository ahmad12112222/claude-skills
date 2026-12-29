"""Paints a face map (skin, eyes, brows, nose, mouth, marks) for the human side characters. Face plane: x -.1...1, y -.02..28 metres."""
import math,random
from PIL import Image,ImageDraw,ImageFilter,ImageChops
TW,THH=800,1200;SS=2;PX=TW*SS/.2
def rgb(h,a=255):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(a,)
def P(x,y):return ((x+.1)*PX,(.28-y)*PX)
def cr(pts,n=10,closed=False):   # smooth curve through points
    o=[];N=len(pts);rng=range(N if closed else N-1)
    for i in rng:
        p=[pts[(i+d)%N] if closed else pts[max(0,min(N-1,i+d))] for d in(-1,0,1,2)]
        for k in range(n):x=k/n;o.append(tuple(.5*(2*b+(c-a)*x+(2*a-5*b+4*c-d)*x*x+(3*b-a-3*c+d)*x**3) for a,b,c,d in zip(*p)))
    return o if closed else o+[pts[-1]]
class Paint:
    def __init__(s,c,seed=1):s.c=c;s.r=random.Random(seed);s.base=s._base()
    def layer(s):l=Image.new('RGBA',(TW*SS,THH*SS),(0,0,0,0));return l,ImageDraw.Draw(l)
    def poly(s,d,pts,col):d.polygon([P(*p) for p in pts],fill=rgb(col) if isinstance(col,str) else col)
    def line(s,d,pts,w0,w1,col):   # brush stroke whose width swells in the middle
        n=len(pts);L=[];R_=[]
        for i,(x,y) in enumerate(pts):
            a=pts[max(0,i-1)];b=pts[min(n-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];q=math.hypot(dx,dy) or 1;w=(w0+(w1-w0)*math.sin(math.pi*i/(n-1)))/2;L.append((x-dy/q*w,y+dx/q*w));R_.append((x+dy/q*w,y-dx/q*w))
        s.poly(d,L+R_[::-1],col)
    def _base(s):
        c=s.c;im=Image.new('RGBA',(TW*SS,THH*SS),rgb(c['skin']));r=s.r
        def soft(col,al,shapes,b):
            nonlocal im
            l=Image.new('RGBA',(TW*SS,THH*SS),rgb(col,0));d=ImageDraw.Draw(l);[d.ellipse([*P(x-a,y+e),*P(x+a,y-e)],fill=rgb(col,al)) for x,y,a,e in shapes];im=Image.alpha_composite(im,l.filter(ImageFilter.GaussianBlur(b)))
        # brush patches: large, faint, uneven, so the skin never looks like plastic
        for _ in range(46):soft(c['dark'] if r.random()<.55 else c['light'],r.randint(12,30),[(r.uniform(-.1,.1),r.uniform(-.02,.27),r.uniform(.008,.028),r.uniform(.004,.013))],r.choice((3,6,10)))
        soft(c['blush'],c.get('blusha',70),[(-.052,.083,.020,.011),(.052,.083,.020,.011)],16);soft(c['blush'],c.get('blusha',70)//2,[(0,.092,.013,.010)],10)
        soft(c['dark'],80,[(-.034,.139,.021,.010),(.034,.139,.021,.010)],9)                     # eye sockets
        soft(c['dark'],70,[(0,.036,.018,.004)],7)                                                 # under the lip
        l,d=s.layer()
        if 'hairsh' in c:   # shadow the fringe drops on the forehead
            y0=c['hairsh'];e=[(-.1+.2*i/16,y0+.010*(abs(i-8)/8)**2*-1+(.007 if i%2 else -.004)) for i in range(17)];s.poly(d,cr(e,6)+[(.1,.28),(-.1,.28)],rgb(c['dark'],150))
        s.poly(d,cr([(.004,.136),(.0105,.110),(.0165,.090),(.0125,.0835),(.005,.0850),(.006,.105)],8,True),rgb(c['dark'],150))   # shaded side of the nose
        s.poly(d,cr([(-.012,.0835),(0,.0785),(.0135,.0835),(.006,.0775),(-.005,.0775)],8,True),rgb(c['dark'],190))
        s.line(d,cr([(.0135,.092),(.0165,.087),(.0125,.082)]),.0004,.0016,c['line']);s.line(d,cr([(-.0135,.0905),(-.0155,.0865),(-.0120,.0825)]),.0003,.0012,c['line'])
        for x in(-1,1):s.line(d,cr([(x*.0085,.0825),(x*.0058,.0838),(x*.0030,.0820)]),.0006,.0026,c['line'])
        s.line(d,cr([(-.0015,.083),(.0015,.0815),(.003,.083)]),.0003,.0010,c['line'])
        nw=c.get('nw',1)
        if nw!=1:l=l.transform(l.size,Image.AFFINE,(1/nw,0,l.width/2*(1-1/nw),0,1,0),Image.BICUBIC);d=ImageDraw.Draw(l)
        if 'vit' in c:
            for x,y,q in c['vit']:s.poly(d,cr([(x+q*(1+.35*r.uniform(-1,1))*math.cos(a/9*math.tau),y+q*.8*(1+.35*r.uniform(-1,1))*math.sin(a/9*math.tau)) for a in range(9)],6,True),rgb(c['vitc'],235))
        if 'shadow' in c:
            for x in(-1,1):s.poly(d,cr([(x*.018,.132),(x*.026,.1425),(x*.040,.1445),(x*.056,.137),(x*.050,.128),(x*.034,.126)],6,True),rgb(c['shadow'],150))
        if 'stub' in c:
            q=Image.new('RGBA',l.size,rgb(c['stub'],0));e=ImageDraw.Draw(q);e.polygon([P(*p) for p in cr([(-.095,.115),(-.066,.075),(-.040,.058),(-.030,.074),(0,.0745),(.030,.074),(.040,.058),(.066,.075),(.095,.115)],7)+[(.1,-.02),(-.1,-.02)]],fill=rgb(c['stub'],105));l=Image.alpha_composite(q.filter(ImageFilter.GaussianBlur(9)),l);d=ImageDraw.Draw(l)
            for _ in range(500):
                x=r.uniform(-.08,.08);y=r.uniform(.0,.072);
                if abs(x)<.045 or y<.09:s.line(d,[(x,y),(x,y-.0008),(x,y-.0016)],.0004,.0007,rgb(c['stub'],210))
        if 'goat' in c:
            s.poly(d,cr([(-.020,.026),(-.012,.034),(0,.031),(.012,.034),(.020,.026),(.017,.004),(0,-.006),(-.017,.004)],7,True),c['goat'][0]);s.poly(d,cr([(-.026,.056),(-.021,.071),(-.006,.0745),(0,.0715),(.006,.0745),(.021,.071),(.026,.056),(.020,.0635),(0,.0655),(-.020,.0635)],7,True),c['goat'][0])
            for _ in range(130):x=r.uniform(-.015,.015);y=r.uniform(.0,.030);s.line(d,[(x,y),(x,y-.004),(x*1.05,y-.008)],.0002,.0009,c['goat'][1])
        if 'plaster' in c:
            s.poly(d,cr([(.030,.099),(.056,.108),(.060,.099),(.034,.089)],6,True),'FFF1D8');s.poly(d,[(.040,.1015),(.049,.1045),(.0515,.0975),(.0425,.0940)],'E0B48C')
        if 'lines' in c:
            for x in(-1,1):
                s.line(d,cr([(x*.019,.090),(x*.030,.076),(x*.0325,.058)]),.0003,.0020,c['line']);s.line(d,cr([(x*.019,.1165),(x*.031,.1095),(x*.045,.1125)]),.0003,.0014,c['line']);s.line(d,cr([(x*.022,.112),(x*.032,.105),(x*.043,.106)]),.0002,.0010,rgb(c['dark']))
                for k in range(3):s.line(d,cr([(x*.054,.128-.004*k),(x*.060,.129-.006*k),(x*.066,.131-.0085*k)]),.0002,.0011,c['line'])
                s.line(d,cr([(x*.050,.076),(x*.056,.060),(x*.053,.046)]),.0002,.0012,rgb(c['dark']))
            for y,w in((.182,.040),(.192,.046),(.202,.036))[:c['lines']*3]:s.line(d,cr([(-w,y-.002),(-w*.4,y+.0015),(0,y-.0008),(w*.5,y+.0015),(w,y-.002)]),.0002,.0013,c['line'])
            for x in(-1,1):s.line(d,cr([(x*.006,.160),(x*.0075,.153),(x*.005,.146)]),.0002,.0014,c['line'])
        if 'freckles' in c:
            for _ in range(44):
                x=r.gauss(0,.034);y=.092+r.gauss(0,.0075)-abs(x)*.05;q=r.uniform(.0006,.0013);d.ellipse([*P(x-q,y+q),*P(x+q,y-q)],fill=rgb(c['freckles'],r.randint(110,200)))
        if 'mole' in c:x,y=c['mole'];d.ellipse([*P(x-.0015,y+.0015),*P(x+.0015,y-.0015)],fill=rgb(c['line']))
        if 'scar' in c:s.line(d,cr(c['scar']),.0004,.0028,c['scarc']);
        im=Image.alpha_composite(im,l.filter(ImageFilter.GaussianBlur(.8)))
        if 'beard' in c:   # painted beard: a solid mass, ragged edge, then single hairs
            l,d=s.layer();e=[(-.090,.115),(-.070,.092),(-.052,.066),(-.034,.072),(-.018,.0735),(0,.070),(.018,.0735),(.034,.072),(.052,.066),(.070,.092),(.090,.115),(.1,-.02),(-.1,-.02)];pts=cr(e[:11],7)
            s.poly(d,[(x,y+r.uniform(-.0022,.0022)) for x,y in pts]+e[11:],c['beard'][0])
            for _ in range(560):
                x=r.uniform(-.09,.09);y=r.uniform(.0,.098);top=min(pts,key=lambda p:abs(p[0]-x))[1]
                if y>top+.002:continue
                L=r.uniform(.006,.014);s.line(d,[(x,y),(x*1.02+r.uniform(-.001,.001),y-L*.5),(x*1.05,y-L)],.0002,.0011,c['beard'][r.choice((1,1,2))])
            im=Image.alpha_composite(im,l)
        return im
    def draw(s,lid=1,gx=0,gy=0,brow=0,by=0,vis='rest',mood=0):
        c=s.c;im=s.base.copy();w,h=c.get('eye',(.0165,.0088));ey=.128
        for x in(-1,1):
            cx=x*c.get('es',.034);ti=c.get('tilt',0);o=max(0,min(1.35,lid));T=lambda u,v:(cx+x*u,ey+v+ti*u)
            top=cr([T(-w,-.0022),T(-w*.55,h*.62*o-.001*(1-o)),T(.0005,h*.98*o-.0026*(1-o)),T(w*.6,h*.80*o-.002*(1-o)),T(w*1.02,.0016)],8)
            if o<.22:top=cr([T(-w,-.0022),T(-w*.5,-h*.50),T(0,-h*.66),T(w*.6,-h*.46),T(w*1.02,.0010)],8)
            bot=cr([T(w*1.02,.0016),T(w*.55,-h*.52),T(0,-h*.72),T(-w*.6,-h*.55),T(-w,-.0022)],8)
            m=Image.new('L',(TW*SS,THH*SS),0);ImageDraw.Draw(m).polygon([P(*p) for p in top+bot],fill=255)
            e,d=s.layer();d.rectangle([0,0,TW*SS,THH*SS],fill=rgb(c.get('white','EFE7E2')))
            ix,iy=cx+gx*.0062,ey+.0006+gy*.004;I=c.get('ir',.0079)
            def circ(q,col,ox=0,oy=0,k=1):d.ellipse([*P(ix+ox-q,iy+oy+q*k),*P(ix+ox+q,iy+oy-q*k)],fill=rgb(col))
            circ(I,c['iris'][0]);circ(I*.84,c['iris'][1])
            for k in range(22):a=k/22*math.tau;s.line(d,[(ix+I*.42*math.cos(a),iy+I*.42*math.sin(a)),(ix+I*.6*math.cos(a),iy+I*.6*math.sin(a)),(ix+I*.80*math.cos(a),iy+I*.80*math.sin(a))],.0002,.0008,c['iris'][2 if k%2 else 0])
            d.chord([*P(ix-I*.84,iy+I*.84),*P(ix+I*.84,iy-I*.84)],185,355,fill=rgb(c['iris'][0]));circ(I*.42,'150F18')
            sh,sd=s.layer();s.poly(sd,[(a,b+.004) for a,b in top]+[(a,b-.0032) for a,b in reversed(top)],(60,38,70,120));e=Image.alpha_composite(e,sh);d=ImageDraw.Draw(e)
            circ(.0022,'FFFFFF',-.0026,.0032);circ(.0010,'FFFFFF',.0028,-.0026)
            im.paste(e,(0,0),m);l,d=s.layer()
            s.line(d,bot,.0004,.0010,c['line']);lash=c.get('lash',.0034);s.line(d,top,.0012,lash,'1B121E')
            s.line(d,cr([T(w*.55,h*.80*o-.0015*(1-o)),T(w*.98,.0028),T(w*1.22,.0052 if 'girl' in c else .0008)],6),.0004,lash*.9,'1B121E')
            if 'girl' in c:
                for u,v in((.35,.97),(.62,.80),(.86,.42)):s.line(d,cr([T(w*u,h*v*o),T(w*(u+.10),h*v*o+.0026),T(w*(u+.24),h*v*o+.0042)],5),.0003,.0013,'1B121E')
            if not c.get('mono'):s.line(d,cr([T(-w*.8,h*.75*min(1,o)+.0018),T(0,h*1.05*min(1.1,o)+.0036),T(w*.95,h*.55*min(1,o)+.0032)],8),.0003,.0013,c['line'])
            # eyebrow: one tapered shape with hairs along the edge
            bw=c.get('browk',.0056);yy=.0245+by*.006;q=brow*.0045
            t=cr([T(-.0165,yy-.0035-q*1.6),T(-.006,yy+.0008-q*.6),T(.008,yy+.0036*c.get('arch',1)),T(.0215*c.get('browl',1),yy-.0018*c.get('arch',1)+q*.2)],7);n=len(t)
            up=[(a,b+bw*.5*(1-(i/(n-1))**2.2)) for i,(a,b) in enumerate(t)];dn=[(a,b-bw*.5*(1-(i/(n-1))**2.2)) for i,(a,b) in enumerate(t)];s.poly(d,up+dn[::-1],c['brow'][0])
            rr=random.Random(4)
            for i in range(1,n-2,1):a,b=t[i];s.line(d,[(a,b-bw*.35),(a+x*.0018,b+bw*.1),(a+x*.0042,b+bw*.55)],.0002,.0009,c['brow'][1 if rr.random()<.6 else 0])
            im=Image.alpha_composite(im,l)
        s.mouth(im,vis,mood);l=s._m;im=Image.alpha_composite(im,l)
        return im.resize((TW,THH),Image.LANCZOS).convert('RGB')
    def mouth(s,im,vis,mood):
        # width, opening above, opening below, teeth, tongue
        W_,up,dn,te,to={'rest':(.0205,0,0,0,0),'M':(.0190,0,0,0,0),'E':(.0215,.0020,.0050,1,0),'A':(.0195,.0030,.0125,1,1),'e':(.0185,.0018,.0068,1,1),'O':(.0118,.0040,.0088,0,0),'U':(.0085,.0026,.0050,0,0),'F':(.0175,.0006,.0030,2,0),'L':(.0170,.0022,.0074,1,2),'S':(.0185,.0014,.0032,1,0)}[vis];W_*=s.c.get('mw',1)
        c=s.c;y=.0530;k=mood*.0040;l,d=s.layer();s._m=l;tk=c.get('lip',.0042)
        A=(-W_,y+k);B=(W_,y+k);dip=.0011
        top=cr([A,(-W_*.5,y+up*.85+k*.25),(-W_*.13,y+up+.0008),(0,y+up-dip*.4),(W_*.13,y+up+.0008),(W_*.5,y+up*.85+k*.25),B],7);bot=cr([B,(W_*.55,y-dn*.82+k*.2),(0,y-dn),(-W_*.55,y-dn*.82+k*.2),A],8)
        ul=cr([A,(-W_*.5,y+up+tk*.52),(-W_*.18,y+up+tk*.92),(0,y+up+tk*.66),(W_*.18,y+up+tk*.92),(W_*.5,y+up+tk*.52),B],7);ll=cr([B,(W_*.55,y-dn-tk*.85),(0,y-dn-tk*1.35),(-W_*.55,y-dn-tk*.85),A],8)
        s.poly(d,ul+top[::-1],c['lips'][1]);s.poly(d,ll+bot[::-1],c['lips'][0])
        s.poly(d,cr([(-W_*.42,y-dn-tk*.55),(0,y-dn-tk*.42),(W_*.30,y-dn-tk*.55),(0,y-dn-tk*.80)],7,True),c['lips'][2])
        if dn:
            m=Image.new('L',l.size,0);ImageDraw.Draw(m).polygon([P(*p) for p in top+bot],fill=255);q,e=s.layer();e.rectangle([0,0,*l.size],fill=rgb('4A1626'))
            if to:e.ellipse([*P(-W_*.62,y-dn*(.45 if to==1 else .05)),*P(W_*.62,y-dn*1.7)],fill=rgb('B8505A'))
            if te:e.rounded_rectangle([*P(-W_*.80,y+up+.004),*P(W_*.80,y+up-.0040)],12,fill=rgb('F3ECE4'))
            l.paste(q,(0,0),m)
        s.line(d,top,.0004,.0019,c['line'])
        if dn:s.line(d,bot,.0003,.0012,c['line'])
        for x in(-1,1):s.line(d,cr([(x*W_*.96,y+k),(x*(W_+.0018),y+k*1.1-.0004),(x*(W_+.0030),y+k*1.3+.0008*(1 if k>=0 else -1))],5),.0003,.0014,c['line'])
GIRL=dict(girl=1,skin='E9B894',dark='B9786A',light='F7D2B0',line='5E2F38',blush='E2705F',blusha=48,iris=('3E5A3A','7FA05A','C3CF7A'),brow=('5A2C22','7E4028'),browk=.0046,lips=('C9665E','A34A4C','E89A8A'),lash=.0030,eye=(.0172,.0102),freckles='B4694A',mole=(.041,.066),hairsh=.190)
MAN=dict(skin='A9714F',dark='74453F',light='C48C62',line='3A1D25',blush='B4513F',blusha=34,iris=('3C2A22','7C5230','B98A4E'),brow=('8C8790','C9C6CC'),browk=.0084,lips=('8E5148','6E3A3A','AE7060'),lash=.0026,eye=(.0152,.0074),white='E4D8CC',lines=1,beard=('8E8A94','C4C1C8','6A6674'),scar=[(-.050,.166),(-.046,.150),(-.047,.136),(-.043,.118)],scarc='D9A088',hairsh=.232)
if __name__=='__main__':
    ims=[]
    for c in(GIRL,MAN):
        p=Paint(c)
        for a in(dict(),dict(vis='A',lid=1.1,gx=.6),dict(vis='O',brow=1,lid=.8),dict(vis='E',lid=.0),dict(vis='S',mood=1,gx=-.8)):ims.append(p.draw(**a).crop((40,300,760,1120)))
    s=Image.new('RGB',(720*5,820*2));[s.paste(i,(k%5*720,k//5*820)) for k,i in enumerate(ims)];s.resize((1800,820)).save('faces.png')
