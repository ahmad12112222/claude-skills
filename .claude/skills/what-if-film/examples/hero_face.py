"""Draws the hero's face as ink on a see-through picture. Units are degrees on the head ball: x right, y up."""
import math
from PIL import Image,ImageDraw
SP=62.;PX=1536;SS=2
def P(x,y):return((x+SP)/(2*SP)*PX*SS,(SP-y)/(2*SP)*PX*SS)
def curve(p,n=16):
    o=[]
    for i in range(len(p)-1):
        q=[p[max(0,min(len(p)-1,i+d))] for d in(-1,0,1,2)]
        for k in range(n):t=k/n;o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a,b,c,d in zip(*q)))
    return o+[p[-1]]
INK=(20,16,30,255);GREY=(92,90,120,255);SOFT=(150,146,184,255);WHITE=(250,249,253,255)
class D:
    def __init__(s):s.im=Image.new('RGBA',(PX*SS,PX*SS),(20,16,30,0));s.d=ImageDraw.Draw(s.im)
    def poly(s,p,c):s.d.polygon([P(*q) for q in p],fill=c)
    def stroke(s,p,w,c=INK,ends=.25,pk=.5):   # brush line: thin ends, fat middle
        p=curve(p);n=len(p);L=[];R=[]
        for i,(x,y) in enumerate(p):
            a=p[max(0,i-1)];b=p[min(n-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;t=i/(n-1);u=t/pk*.5 if t<pk else .5+(t-pk)/(1-pk)*.5;k=w/2*(ends+(1-ends)*math.sin(math.pi*u)**.7);L.append((x-dy/l*k,y+dx/l*k));R.append((x+dy/l*k,y-dx/l*k))
        s.poly(L+R[::-1],c)
        for q in(0,-1):x,y=p[q];k=w/2*ends;s.poly([(x+k*math.cos(a/9),y+k*math.sin(a/9)) for a in range(57)],c)
def ell(cx,cy,rx,ry,n=72):return[(cx+rx*math.cos(i/n*math.tau),cy+ry*math.sin(i/n*math.tau)) for i in range(n)]
# lid: how far the eye is open from above (1 = fully), low: lower lid push, slant >0 = angry, <0 = sad
E0=dict(lid=.80,low=0,slant=0,gx=0,gy=0,iris=1,size=1,closed=0,by=18.5,ba=0,bc=1.,bw=3.6,mouth='flat',bags=1,tears=0,extra='',one=None)
EX=dict(
 calm=dict(lid=.70,mouth='flat'),
 smile=dict(lid=1.1,iris=0,mouth='smile',bags=0,by=20,bc=1.5,extra='blush'),
 laugh=dict(closed=1,mouth='laugh',bags=0,by=21,bc=1.9,extra='blush'),
 smirk=dict(lid=.62,low=.10,mouth='smirk',by=18,one=(4.0,-5)),
 sad=dict(lid=.70,slant=-7,mouth='frown',by=18.5,ba=-15,gy=-1.2),
 crying=dict(lid=.68,low=.18,slant=-9,mouth='wobble',by=18,ba=-20,tears=1,gy=1),
 shocked=dict(lid=1.3,size=1.18,iris=.55,mouth='o',by=25,bc=1.7,ba=-5,bags=0),
 scared=dict(lid=1.25,size=1.08,iris=.42,mouth='grit',by=22,ba=-17,bags=1,extra='sweat'),
 focused=dict(lid=.52,slant=8,mouth='flat',by=14.5,ba=15,bw=4.0),
 angry=dict(lid=.60,low=.18,slant=13,mouth='teeth',by=13.5,ba=22,bw=4.6,extra='furrow'),
 shout=dict(lid=.80,low=.12,slant=12,mouth='shout',by=15.5,ba=23,bw=4.6,extra='furrow'),
 tired=dict(lid=.36,slant=-4,mouth='flat2',by=16.5,ba=-6,bags=2,gy=-2),
 hurt=dict(closed=2,mouth='gritside',by=14.5,ba=14,bags=1,extra='hurt'),
 deadpan=dict(lid=.50,mouth='flat',by=17,bc=.25,ba=2,bw=3.2),
 worried=dict(lid=.95,mouth='o2',by=22,ba=-17,bc=1.1),
 determined=dict(lid=.58,slant=6,mouth='flat',by=15.5,ba=10,bc=.3,bw=4.4,one=(-1.5,9),extra='scratch'),
 scream=dict(closed=2,mouth='scream',by=15,ba=20,bw=4.6,bags=1,extra='furrow sweat'),
 exhausted=dict(lid=.34,slant=-6,mouth='o2',by=16.5,ba=-13,bags=2,gy=-2,extra='dirt sweat'),
 beaten=dict(lid=.40,slant=-3,mouth='gritside',by=15.5,ba=-7,bags=2,gy=-2,extra='dirt scratch',one=(0,12)),
 happytears=dict(closed=1,mouth='laugh',bags=0,by=20,ba=-9,bc=1.6,tears=1,extra='blush'),
 suspicious=dict(lid=.42,low=.16,gx=1.6,mouth='smirk0',by=14.5,ba=4,bc=.4,one=(5,-7)),
 awe=dict(lid=1.3,size=1.16,iris=0,mouth='o2',by=25,bc=1.5,bags=0,extra='stars'),
 power=dict(lid=.62,slant=9,mouth='flat',by=14.5,ba=14,bw=4.4,extra='glow'),
 wink=dict(lid=1.0,iris=0,mouth='smirk',bags=0,by=19,bc=1.3,extra='wink'),
 peace=dict(closed=3,mouth='tiny',by=17.5,bc=1.2,bags=1))
def face(name,path=None,**kw):
    c={**E0,**EX.get(name,{}),**kw};d=D()
    for x in(-1,1):
        cx=x*20.5;cy=-.5;rx,ry=6.4*c['size'],9.4*c['size'];ba,by=c['ba'],c['by']
        if c['one'] and x>0:by+=c['one'][0];ba+=c['one'][1]
        if c['closed'] or ('wink' in c['extra'] and x>0):
            k=c['closed'] or 1;w=9.5
            if k==1:d.stroke([(cx-w,cy-3.5),(cx-w*.5,cy+2.6),(cx,cy+4.6),(cx+w*.5,cy+2.6),(cx+w,cy-3.5)],3.2)
            if k==2:d.stroke([(cx-x*7,cy),(cx+x*8,cy+6)],3.0,pk=.4);d.stroke([(cx-x*7,cy),(cx+x*8,cy-5.5)],3.0,pk=.4)
            if k==3:
                d.stroke([(cx-w,cy+.6),(cx-w*.5,cy-2.4),(cx,cy-3.4),(cx+w*.5,cy-2.4),(cx+w,cy+.6)],2.9)
        else:
            sl=lambda u:cy+ry*(2*c['lid']-1)+x*(u-cx)*math.tan(math.radians(c['slant']))*1.0-.045*(u-cx)**2*min(1,c['lid'])
            lo=lambda u:cy-ry+2*ry*c['low']+.05*(u-cx)**2*(1 if c['low'] else 0)
            clip=lambda pts:[(a,max(min(b,sl(a)),lo(a))) for a,b in pts]
            d.poly(clip(ell(cx,cy,rx,ry)),INK)
            gx,gy=c['gx']*2.0,c['gy']
            if c['iris']==1:   # soft grey iris low in the eye, dark pupil
                d.poly(clip(ell(cx+gx,cy-2.2+gy,rx*.76,ry*.66)),GREY);d.poly(clip(ell(cx+gx,cy-1.0+gy,rx*.46,ry*.46)),INK)
            elif 0<c['iris']<1:   # wide-open eye: white with a small pupil
                d.poly(clip(ell(cx,cy,rx-1.5,ry-1.5)),WHITE);q=c['iris'];d.poly(clip(ell(cx+gx,cy+gy,rx*q,ry*q)),INK);d.poly(ell(cx+gx-rx*q*.3,cy+gy+ry*q*.35,rx*q*.24,ry*q*.24),WHITE)
            if c['iris'] in(0,1):
                t=min(cy+ry*.40,sl(cx)-ry*.30);d.poly(clip(ell(cx-1.7+gx,t+gy*.4,2.0,2.5)),WHITE);c['iris']==1 and d.poly(clip(ell(cx+2.2+gx,cy-ry*.50,.95,1.15)),SOFT)
            if c['lid']<1.05:   # heavy lid line, thicker towards the outside
                a,b=cx-x*(rx+.6),cx+x*(rx+2.6);d.stroke([(a,sl(a)-.4),(cx,sl(cx)+.5),(b,sl(b)-.2)],3.0,ends=.30,pk=.66)
                if c['lid']<.75:d.stroke([(cx-x*4.2,sl(cx-x*4.2)+3.1),(cx+x*1.5,sl(cx)+3.7),(cx+x*6.6,sl(cx+x*6.6)+3.0)],.9,GREY)
            if c['low']:d.stroke([(cx-rx,lo(cx-rx)),(cx,lo(cx)-.1),(cx+rx,lo(cx+rx))],1.5)
        if 'glow' in c['extra']:
            d.poly(clip(ell(cx,cy,rx-1.3,ry-1.3)),(255,196,64,255));d.poly(clip(ell(cx,cy-.6,rx*.52,ry*.60)),(255,246,206,255))
        if 'stars' in c['extra']:
            for sx,sy,z in((-1.5,2.4,4.6),(2.2,-4.6,2.5)):d.poly([(cx+sx+z*(1 if i%2==0 else .34)*math.cos(i*math.pi/4+math.pi/2),cy+sy+z*(1 if i%2==0 else .34)*math.sin(i*math.pi/4+math.pi/2)) for i in range(8)],WHITE)
        for i in range(c['bags']):d.stroke([(cx-x*4.5,cy-12.4-2.7*i),(cx+x*1,cy-13.9-2.7*i),(cx+x*6.8,cy-11.8-2.5*i)],1.05,SOFT if not i else GREY)
        # brow: a bold tapered bar with a nick on his right side, our own mark
        a=math.radians(ba);w=9.4;q=lambda u,v:(cx+x*(u*math.cos(a)-v*math.sin(a)),by+u*math.sin(a)+v*math.cos(a))
        if x>0:d.stroke([q(-w,-.5*c['bc']),q(-w*.2,1.5*c['bc']),q(w*.95,-.8*c['bc'])],c['bw'],ends=.42,pk=.34)
        else:d.stroke([q(-w,-.5*c['bc']),q(-w*.35,1.2*c['bc']),q(w*.30,1.1*c['bc'])],c['bw'],ends=.62,pk=.40);d.stroke([q(w*.58,.5*c['bc']),q(w*.80,-.1*c['bc']),q(w*1.02,-1.0*c['bc'])],c['bw']*.72,ends=.55,pk=.3)
        if c['tears']:
            for t in([(cx+x*3.6,cy-7.5),(cx+x*4.6,-16),(cx+x*2.6,-25),(cx+x*3.4,-34)],):
                d.stroke(t,3.7,(108,120,176,255),ends=.6,pk=.7);d.stroke(t,2.2,(222,234,255,255),ends=.6,pk=.7)
                ex,ey=t[-1];d.poly(ell(ex,ey-1.0,3.0,3.6),(108,120,176,255));d.poly(ell(ex,ey-1.0,2.1,2.7),(222,234,255,255));d.poly(ell(ex-.6,ey-.1,.7,1.0),WHITE)
            d.stroke([(cx-5.6,cy-7.0),(cx,cy-9.6),(cx+5.6,cy-7.0)],2.0,(222,234,255,255))
        if 'blush' in c['extra']:d.poly(ell(x*31,-15.5,5.6,3.1),(196,192,220,170))
        if 'hurt' in c['extra']:d.stroke([(x*34,8),(x*37,3)],1.0,GREY)
    if 'furrow' in c['extra']:
        for x in(-1,1):d.stroke([(x*3.0,13.5),(x*2.0,10.8),(x*3.2,8.4)],1.3)
    if 'sweat' in c['extra']:
        for a,b,z in((36,17,1.0),(-37,10,.8)):d.poly([(a,b+5.2*z)]+[(a+2.5*z*math.sin(t/12*math.pi+.35),b-2.4*z*math.cos(t/12*math.pi+.35)*1) for t in range(-14,15)],(108,120,176,255));d.poly(ell(a,b-.2,1.4*z,1.7*z),(222,234,255,255))
    m=c['mouth'];mx,my=1.5,-27.5
    S=lambda p,w=2.7,**k:d.stroke([(mx+a,my+b) for a,b in p],w,**k)
    def open_(p,teeth=None,tongue=None):
        q=curve([(mx+a,my+b) for a,b in p]+[(mx+p[0][0],my+p[0][1])],12);d.poly(q,INK)
        if tongue:
            t=Image.new('L',d.im.size,0);ImageDraw.Draw(t).polygon([P(*k) for k in q],fill=255);l=D();l.poly(ell(mx+tongue[0],my+tongue[1],*tongue[2:]),(126,120,156,255));d.im.paste(l.im,(0,0),Image.composite(l.im.getchannel('A'),Image.new('L',t.size,0),t));d.d=ImageDraw.Draw(d.im)
        if teeth:d.poly([(mx+a,my+b) for a,b in teeth],WHITE)
    if m=='flat':S([(-4.4,-.3),(0,.6),(4.6,0)],2.7,ends=.45)
    if m=='flat2':S([(-4.6,-.8),(0,.5),(4.4,-.9)],2.5,ends=.45)
    if m=='tiny':S([(-3.4,.5),(0,-.6),(3.4,.6)],2.5,ends=.45)
    if m=='smile':S([(-8.4,2.8),(-4.6,-1.5),(0,-2.7),(4.8,-1.4),(8.6,3.0)],2.7,ends=.45);S([(7.4,4.0),(8.9,3.3),(9.9,2.0)],1.6)
    if m=='smirk':S([(-6.2,-1.0),(-1,-1.6),(4.2,-.4),(9.0,4.0)],2.8,ends=.40);S([(8.0,5.4),(9.8,4.1),(10.4,2.4)],1.5)
    if m=='frown':S([(-5.4,-1.9),(0,1.7),(5.4,-1.8)],2.7,ends=.45)
    if m=='wobble':S([(-7,-1.4),(-4,1.6),(-1,.0),(2,1.7),(5,-.2),(7.6,-2.0)],2.6,ends=.45);S([(-2.6,-5.4),(.4,-4.7),(3,-5.4)],1.0,c=GREY)
    if m=='laugh':open_([(-11,4.6),(-4,3.2),(4,3.2),(11,4.6),(8.8,-4.5),(0,-10.0),(-8.8,-4.5)],teeth=[(-9.0,3.0),(-4,2.0),(4,2.0),(9.0,3.0),(8.6,.2),(0,-1.1),(-8.6,.2)],tongue=(0,-9.5,6,4.4))
    if m=='o':open_([(-3.9,2.8),(0,5.0),(3.9,2.8),(4.2,-4.0),(0,-7.4),(-4.2,-4.0)],tongue=(0,-7.2,2.8,2.4))
    if m in('grit','teeth','gritside'):
        o=dict(grit=[(-9,-1.6),(-5,2.4),(0,3.0),(5,2.4),(9,-1.8),(5.4,-3.6),(0,-2.6),(-5.4,-3.6)],teeth=[(-9.6,-3.4),(-7,2.4),(0,3.8),(7,2.4),(9.6,-3.4),(5,-3.4),(0,-2.7),(-5,-3.4)],gritside=[(-9.4,1.8),(-3,2.6),(4,3.4),(9.2,4.6),(9.6,.0),(4,-2.8),(-4,-3.2),(-9,-2.4)])[m]
        q=curve([(mx+a,my+b) for a,b in o]+[(mx+o[0][0],my+o[0][1])],12);d.poly(q,INK);gx,gy=sum(a for a,_ in q)/len(q),sum(b for _,b in q)/len(q);r=[(gx+(a-gx)*.84,gy+(b-gy)*.62) for a,b in q];d.poly(r,WHITE)
        d.stroke([(r[0][0]+.3,(r[0][1]+gy)/2),(gx,gy),(gx*2-r[0][0]-.3,(r[0][1]+gy)/2 if m!='gritside' else gy+1.4)],.8,ends=.8)
        for u in(-5,-2.5,0,2.5,5):d.stroke([(gx+u,gy+1.9+(.1*u if m=='gritside' else 0)),(gx+u,gy-1.9+(.1*u if m=='gritside' else 0))],.7,ends=.8)
    if m=='shout':open_([(-8.6,4.4),(0,6.6),(8.6,4.4),(9.6,-4.8),(5,-11.4),(-5,-11.4),(-9.6,-4.8)],teeth=[(-7.2,3.3),(0,5.0),(7.2,3.3),(7.6,.8),(0,2.0),(-7.6,.8)],tongue=(0,-10.8,6.0,4.8))
    if m=='o2':open_([(-2.7,1.7),(0,3.0),(2.7,1.7),(2.9,-2.2),(0,-4.4),(-2.9,-2.2)])
    if m=='smirk0':S([(-5.4,.6),(0,-.2),(5.6,1.6)],2.6,ends=.45)
    if m=='scream':open_([(-11.5,5.6),(0,8.6),(11.5,5.6),(12.6,-5.2),(6.4,-13.2),(-6.4,-13.2),(-12.6,-5.2)],teeth=[(-9.8,4.4),(0,6.8),(9.8,4.4),(10.2,1.6),(0,3.2),(-10.2,1.6)],tongue=(0,-12.4,7.6,6.0))
    if 'dirt' in c['extra']:
        import random as _r;q=_r.Random(4);LD=(150,142,166,255)
        for ax,ay,n in((-33,-13,6),(27,-24,5),(33,20,5),(-12,31,5)):
            for i in range(n):d.stroke([(ax+i*1.9-1.6,ay-2.6+q.uniform(-1,1)),(ax+i*1.9+1.6,ay+2.6+q.uniform(-1,1))],.75,LD)
        for _ in range(16):a_,b_=q.uniform(-38,38),q.uniform(-34,34);d.poly(ell(a_,b_,.55,.55,16),LD)
    if 'scratch' in c['extra']:
        for p_ in([(-37,-6),(-30,-9.5)],[(-36,-9.5),(-31,-12)],[(11,28),(17,25)]):d.stroke(p_,1.25,(142,84,112,255),ends=.15)
    if c.get('crack',0)>.03:   # a split in the porcelain; 1 = fresh, 0 = healed
        k_=c['crack'];pts=[(-16,46),(-9,38),(-13,31),(-5,25),(-8,18),(0,10),(-3,3),(4,-4)];n=1+int(round(k_*(len(pts)-1)));pp=pts[:n]
        for a_,b_ in zip(pp,pp[1:]):d.stroke([a_,b_],1.2+2.6*k_,ends=.55)
        for i_,q in((1,(-22,33)),(3,(5,29)),(5,(9,13)),(6,(-13,-1))):
            if i_<n-1:d.stroke([pts[i_],((pts[i_][0]+q[0])/2+1.5,(pts[i_][1]+q[1])/2-1),q],.8+1.5*k_,ends=.1)
    # small ink scar on the cheek: his mark since the first design
    d.stroke([(29.5,-11.5),(35.5,-17.5)],1.5,ends=.2);d.stroke([(31.0,-16.4),(34.2,-12.6)],1.2,ends=.2)
    im=d.im.resize((PX,PX),Image.LANCZOS)
    if path:im.save(path)
    return im
if __name__=='__main__':
    s=Image.new('RGB',(9*300,3*300),(226,224,234))
    for i,k in enumerate(EX):m=face(k).resize((300,300));s.paste(m,(i%9*300,i//9*300),m)
    s.save('faces.png')
