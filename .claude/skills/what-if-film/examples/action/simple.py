"""ONE BODY, ONE FACE STYLE.  Import after nana/dad21: every person gets normal, matching proportions, a plain smooth head,
ink-dot eyes, one brow, one mouth, plain clothes with no crease scribble, and arms that hang where arms hang."""
import numpy as np,math,skia
import folk,cast3,sculpt,actor,pose3
from sculpt import U,elp,cone,smin,A
from rig import fillp,strk,spline,taper,resamp,ell,poly,INK
D=dict
# ------------------------------------------------------------------ bodies: five builds, nothing else
MAN =D(m=.92,H=.475,sw=.166,hw=.124,neck=.012,Lu=.262,Ll=.238,Lt=.400,Ls=.380,belly=.0,hk=1.02,fk=1.,hdk=1.38)
WOM =D(m=.80,H=.450,sw=.146,hw=.122,neck=.016,Lu=.248,Ll=.226,Lt=.390,Ls=.370,belly=.0,hk=.94,fk=.92,hdk=1.38)
BIG =D(MAN,m=1.0,sw=.180,hw=.142,belly=.045)
OLD =D(WOM,H=.415,Lt=.330,Ls=.315,Lu=.232,Ll=.212,belly=.018)
KID =D(m=.70,H=.345,sw=.122,hw=.104,neck=.008,Lu=.196,Ll=.178,Lt=.268,Ls=.254,belly=.0,hk=.86,fk=.84,hdk=1.36)
TEEN=D(m=.76,H=.395,sw=.138,hw=.112,neck=.012,Lu=.224,Ll=.204,Lt=.325,Ls=.310,belly=.0,hk=.92,fk=.92,hdk=1.36)
# who is what, and one plain outfit each: build, chest, top, trousers, shoes, extras
_=lambda a,b:(a,b)
C=dict(red=_('D8433F','8E2440'),blue=_('4A7FC4','2A4684'),teal=_('3E8F8A','205458'),yel=_('F0B840','B0762A'),pur=_('8A62B8','523A7E'),grn=_('5AA868','2E6A50'),org=_('EE8A44','A8502E'),pnk=_('E58AA6','A6507A'),wht=_('F6F1EA','B4A8C4'),nav=_('3E4676','1C1F42'),tan=_('A8875C','664A3C'),gry=_('6A667C','3A364E'),blk=_('342E46','181428'),brn=_('7A5238','462C28'))
W=dict(dad=(MAN,'blazer','tan','gry','brn'),mum=(WOM,'cardi','pnk','nav','brn'),nan=(OLD,'cardi','pur','gry','brn'),ume=(OLD,'apron','teal','gry','yel'),gran=(OLD,'apron','pur','gry','red'),omari=(TEEN,'tee','blue','brn','red'),wren=(TEEN,'cardi','yel','nav','brn'),pip=(KID,'dung','red','grn','yel'),nico=(KID,'hoodie','grn','org','red'),priya=(TEEN,'hoodie','org','nav','wht'),jay=(TEEN,'tee','teal','gry','wht'),lulu=(KID,'dung','wht','pur','yel'),kit=(MAN,'tee','blk','red','blk'),sven=(TEEN,'zip','wht','nav','red'),chef=(BIG,'apron','teal','nav','wht'),nurse=(WOM,'cardi','teal','wht','wht'),biglen=(BIG,'tee','red','blk','red'),suit=(MAN,'blazer','nav','nav','blk'),lena=(WOM,'blazer','yel','wht','red'),teach=(WOM,'cardi','red','gry','blk'),magnus=(BIG,'blazer','red','blk','brn'))
LT=dict(blazer=D(c3='F6F2FF',c4='2C3A5A'),cardi=D(c3='F6E9D2',c4='F0A63C'),apron=D(c3='FFF6E0',c4='E2364C'),tee=D(c3='F6F2FF'),zip=D(c3='D8433F',c4='F6F2FF'),hoodie=D(c3='F6F2FF',c4='F6F2FF'),dung=D(c3='FFF6E0',c4='5AA868'))
L_=lambda sk,hair,hr,eye,iris,bw=1.,jw=1.,jl=1.,nose='button',**k:dict(k,sk=sk,hair=hair,hr=hr,eye=eye,iris=iris,bw=bw,jw=jw,jl=jl,nose=nose)
LOOKS=dict(
 dad=L_('peach','curls',('5A3A2C','331E1C'),'oval','4E9A6A',1.25,1.00,1.04,'long',gl=1,tache=1),
 mum=L_('tan','pony',('C2502E','7A2A22'),'almond','D08A2A',.85,.92,1.00,'small',lash=1),
 nan=L_('brown','bun',('EDEAF4','A7A2BE'),'droop','6A8AB8',.9,1.08,.94,'round',old=1),
 omari=L_('deep','hightop',('2A2438','14101E'),'round','8A5228',1.2,.96,1.0,'round'),
 wren=L_('pale','bob',('33508E','1C2C58'),'almond','8A5AC0',.8,.90,.98,'small',gl=2),
 pip=L_('brown','puffs',('6E3E28','3E2018'),'big','C8862A',.8,1.04,.90,'button',tie=('F2C14E','B07A24'),rosy=.4),
 nico=L_('peach','messy',('EE7A2E','A84420'),'round','4AA84E',.9,1.02,.94,'button',freck=1),
 priya=L_('tan','braid',('6A2C5E','3A1638'),'almond','4A7A3A',1.1,.92,1.02,'long',lash=1),
 jay=L_('deep','locs',('E8B04A','A06A28'),'oval','3AA0A0',1.1,.98,1.04,'round'),
 lulu=L_('pale','puffs',('F48AB8','B84E88'),'big','4A9AE0',.7,1.06,.90,'small',tie=('5AC8D8','2A7A9A'),rosy=.4),
 kit=L_('peach','hawk',('54C85A','247A44'),'half','E8762A',1.1,.88,1.06,'long'),
 sven=L_('pale','slant',('F6D872','BE9438'),'half','78C0EC',.9,.94,1.04,'long'),
 chef=L_('tan','buzz',('3A2A2A','1E1418'),'dot','4A3020',1.5,1.12,1.0,'round',tache=1),
 nurse=L_('deep','bun',('9A3A5E','5A1C3A'),'big','3E9E7A',.8,.94,.98,'small',lash=1),
 biglen=L_('peach','buzz',('E4E0EC','A29CB8'),'dot','4A7AC0',1.5,1.14,1.06,'round',tache=1),
 suit=L_('brown','slick',('1E2A4A','10162C'),'oval','A8A4B8',1.1,.92,1.06,'long',gl=2),
 teach=L_('tan','bob',('1F5A52','0E302E'),'oval','B0622A',1.1,.96,1.02,'round',gl=1),
 lena=L_('pale','long',('D8342E','8A1A24'),'almond','2E9A5A',.9,.92,1.02,'small',lash=1),
 magnus=L_('deep','wave',('8E8AA2','55506C'),'droop','D0A030',1.4,1.08,1.04,'round'))
def people():
    for n,(b,ch,top,tr,sh) in W.items():
        if n not in folk.PEOPLE:continue
        o=dict(folk.PEOPLE[n]);lk=LOOKS.get(n) or dict(LOOKS['nan'],hair='bun');q=D(lk,long=1.,look=n,brow=lk['hr'][1] if n not in('nan','biglen','magnus') else lk['hr'][1],gl=None if not lk.get('gl') else ('2C2240','17112A') if lk['gl']==1 else ('D8433F','8E2440'))
        o.update(sk=lk['sk'],hr=lk['hr'],hair=lk['hair'])
        for k in('bare','short','wrap','belt','fur','long','slv','sm','tg','nr','hood'):o.pop(k,None)
        t=C[top];o.update(b=dict(b),q=q,chest=ch,top=t,tr=C[tr],shoe=[C[sh],C['wht'] if sh!='wht' else ('CFC8DE','8E86AC')],c=dict(LT[ch],c4=C[tr][0] if ch=='dung' else LT[ch].get('c4')),nr=.040 if b in(MAN,BIG) else .034 if b in(WOM,OLD) else .029,sm=1 if b in(KID,) else 0,short=1 if ch in('tee',) else 0)
        if ch=='hoodie':o['hood']=t
        folk.PEOPLE[n]=o
# ------------------------------------------------------------------ head: an egg, two ears, a button nose
def headf(q):
    def f(p):
        o=U(.050,elp(p,(0,.020,.158),(.0785,.095,.082)),elp(p,(0,-.006,.086),(.0700*q.get('jw',1.),.0790,.0830*q.get('jl',1.))));N=dict(button=(.0105,.0130,.0095,.080),small=(.0075,.0105,.0070,.079),round=(.0150,.0150,.0115,.078),long=(.0095,.0165,.0165,.084))[q.get('nose','button')];o=smin(o,elp(p,(0,-.0850,N[3]),N[:3]),.010)
        for s in(-1,1):o=smin(o,elp(p,(s*.0800,.022,.104),(.0120,.0165,.0230)),.006)
        return o
    return f
def _cv():S,c=folk.canvas(900,1170,-.10,-.02,.24);return S,c
def face(q,f):
    S,c=_cv();ln=INK;ez=-.1060;gap=.0325;rx,ry=.0092,.0142
    for s in(-1,1):
        x=s*gap;lid=min(1.,f['lid']+f.get('lida',0)*s-.13);lid=lid if lid>.05 else 0. if f['lid']>-.05 else f['lid'];wk=f['shut']>.5 or (f['wink']>.5 and s>0)
        if max(f['blush'],q.get('rosy',0))>.05:c.drawPath(ell(s*.046,-.0790,.0120,.0062),fillp('E2604A',.26))
        if wk:c.drawPath(taper(resamp([(x-.0145,ez+.0050),(x,ez-.0060),(x+.0145,ez+.0050)],16),[.0016,.0042,.0042,.0016]),fillp(ln))
        elif lid>.86:c.drawPath(taper(resamp([(x-.0140,ez+.0010),(x,ez+.0045),(x+.0140,ez+.0010)],16),[.0016,.0040,.0040,.0016]),fillp(ln))
        else:
            ew,eh,tl,cv=dict(oval=(.0122,.0158,0,0),round=(.0142,.0148,0,0),big=(.0160,.0178,0,0),almond=(.0162,.0122,-.0040,0),droop=(.0150,.0118,.0040,.14),half=(.0150,.0132,-.0010,.34),dot=(.0100,.0106,0,0))[q.get('eye','oval')];wide=f['lid']<-.05 or f['by']>1.1;ew*=1.14 if wide else 1.;eh*=1.24 if wide else 1.;lid=max(0,lid,0 if wide else cv)
            sh=spline([(x-ew*s,ez+tl*-.5),(x-ew*.55*s,ez-eh*.80),(x+ew*.25*s,ez-eh*.98+tl*.4),(x+ew*.86*s,ez-eh*.42+tl),(x+ew*s,ez+eh*.10+tl),(x+ew*.55*s,ez+eh*.82),(x-ew*.35*s,ez+eh*.92)],True,.95);c.drawPath(sh,fillp('FFFDF8'));c.save();c.clipPath(sh,skia.ClipOp.kIntersect,True);r=min(ew,eh)*(.62 if wide else .80);ix=x+.0050*f['ex']-s*.0010;iy=ez+.0038*f['ey']+eh*.05
            c.drawPath(ell(ix,iy,r,r*1.08),fillp(q.get('iris','5A3A22')));c.drawPath(ell(ix,iy,r*.52,r*.58),fillp(ln));c.drawPath(ell(ix-r*.34,iy-r*.42,r*.27,r*.27),fillp('FFFFFF'));tp=ez-eh+2*eh*lid*.92
            if lid>.02:c.drawRect(skia.Rect.MakeLTRB(x-.04,ez-.05,x+.04,tp),fillp(q['sk'][0]))
            c.restore();c.drawPath(sh,strk(ln,.0022)) if lid<=.02 else None
            if lid>.02:c.save();c.clipRect(skia.Rect.MakeLTRB(x-.05,tp,x+.05,ez+.05));c.drawPath(sh,strk(ln,.0022));c.restore();wl=ew*math.sqrt(max(.1,1-((tp-ez)/eh)**2));c.drawPath(taper([(x-wl*1.06,tp),(x,tp-.0004),(x+wl*1.06,tp)],[.0026,.0038,.0026]),fillp(ln))
            else:c.drawPath(taper(resamp([(x-ew*1.02*s,ez+tl*-.5),(x-ew*.55*s,ez-eh*.82),(x+ew*.25*s,ez-eh),(x+ew*.88*s,ez-eh*.42+tl),(x+ew*1.04*s,ez+tl)],16),[.0016,.0040,.0044,.0036,.0014]),fillp(ln))
            if q.get('lash'):[c.drawPath(taper([(x+s*ew*(.72+.2*k),ez-eh*(.62-.34*k)+tl),(x+s*ew*(1.08+.24*k),ez-eh*(.98-.36*k)+tl)],[.0030,.0008]),fillp(ln)) for k in(0,1)]
        y=ez-.0300-.0085*(f['by']+f.get('bya',0)*(s>0));a=math.tan(math.radians(f['ba']+f.get('baa',0)*(s>0)))*.0200;X=lambda v:s*(gap+v);c.drawPath(taper(resamp([(X(-.0155),y+a),(X(0),y-.0030),(X(.0165),y+.0012-a)],16),[.0036*q.get('bw',1.),.0056*q.get('bw',1.),.0050*q.get('bw',1.),.0020]),fillp(q.get('brow',ln)))
        if q.get('old'):c.drawPath(taper([(s*.0205,-.0690),(s*.0275,-.0600),(s*.0290,-.0480)],[.0008,.0018,.0008]),fillp(ln,.55))
        if q.get('freck'):[c.drawPath(ell(s*(.038+.0085*i),-.0800+.004*(i%2),.0016,.0016),fillp(q['sk'][1])) for i in range(3)]
        if f['tear']>.3:c.drawPath(spline([(x-.004,ez+ry),(x+.004,ez+ry),(x+.006,-.050),(x,-.040),(x-.006,-.050)],True,.8),fillp('A9DCFF',.95))
    mw,my,mo,mc,mx=.0225*min(1.35,f['mw']),-.0420,f['mo'],f['mc'],f['mx'];lc=lambda s:my-.0058*mc-.0040*mx*s;x0=.004*mx
    if mo<.12:c.drawPath(taper(resamp([(x0-mw,lc(-1)),(x0,my+.0036*mc),(x0+mw,lc(1))],18),[.0014,.0034,.0034,.0014]),fillp(ln))
    else:
        h=.0300*min(1.,mo);m=spline([(x0-mw,lc(-1)-.001),(x0,my-.0048+.0030*mc),(x0+mw,lc(1)-.001),(x0+mw*.72,my+h*.62),(x0,my+h),(x0-mw*.72,my+h*.62)],True,.9);c.drawPath(m,fillp('5A1830'));c.save();c.clipPath(m,skia.ClipOp.kIntersect,True);c.drawPath(ell(x0,my+h*1.05,mw*.62,h*.42),fillp('E8708A'))
        if f['teeth']>.4:c.drawRect(skia.Rect.MakeLTRB(x0-mw*1.2,my-.03,x0+mw*1.2,my+h*.20),fillp('FFFDF6'))
        c.restore();c.drawPath(m,strk(ln,.0028))
    if f['sweat']>.4:d=spline([(.060,-.152),(.0645,-.1405),(.060,-.1345),(.0555,-.1405)],True,.8);c.drawPath(d,fillp('BFE8FF'));c.drawPath(d,strk('3E7FB8',.0012))
    return folk.grab(S),(-.10,-.02,.24,.02)
def chest(kind,H,q):   # flat, few lines: a shirt front, a pocket, a button or two
    x0,z0,z1=-.30,-.14,H+.10;S,c=folk.canvas(1000,int(1000*(z1-z0)/.6),x0,z0,z1);n=-(H*.955);k=strk(INK,.0040);P=lambda L,col:(c.drawPath(poly(L),fillp(col)),c.drawPath(poly(L),k));ln=lambda x,a,b,y:c.drawLine(a,b,x,y,k)
    if kind=='blazer':
        P([(-.052,n-.08),(.052,n-.08),(0,-H*.40)],q['c3']);[P([(s*.050,n-.08),(s*.092,n+.035),(s*.066,n+.070),(0,-H*.40),(s*.004,-H*.44)],'000000') if 0 else c.drawPath(poly([(s*.052,n-.08),(s*.096,n+.050),(s*.070,n+.068),(0,-H*.40)]),k) for s in(-1,1)];c.drawLine(0,-H*.40,0,.12,k);c.drawPath(ell(.016,-H*.30,.0065,.0065),fillp(INK))
    if kind=='cardi':
        P([(-.046,n-.08),(.046,n-.08),(0,-H*.56)],q['c3']);c.drawLine(0,-H*.56,0,.12,k);[c.drawPath(ell(.015,-H*(.44-.17*i),.0062,.0062),fillp(q['c3'])) for i in range(3)]
    if kind=='apron':
        L=[(-.074,-H*.78),(.074,-H*.78),(.092,-H*.40),(.30,-H*.32),(.30,.16),(-.30,.16),(-.30,-H*.32),(-.092,-H*.40)];P(L,q['c3']);[c.drawLine(s*.070,-H*.78,s*.050,n-.05,strk(q['c3'],.0130)) for s in(-1,1)];c.drawPath(poly([(-.056,-H*.24),(.056,-H*.24),(.056,-H*.02),(-.056,-H*.02)]),k)
    if kind=='dung':
        L=[(-.30,.16),(-.30,-H*.34),(-.098,-H*.38),(-.076,-H*.72),(.076,-H*.72),(.098,-H*.38),(.30,-H*.34),(.30,.16)];P(L,q['c4']);[(c.drawLine(s*.064,-H*.70,s*.084,n-.05,strk(INK,.0290)),c.drawLine(s*.064,-H*.70,s*.084,n-.05,strk(q['c4'],.0215)),c.drawPath(ell(s*.063,-H*.67,.0085,.0085),fillp('F2C14E'))) for s in(-1,1)]
    if kind=='hoodie':[c.drawLine(s*.022,n+.010,s*.024,n+.085,strk('F6F2FF',.0060)) for s in(-1,1)];c.drawPath(poly([(-.070,-H*.28),(.070,-H*.28),(.094,-H*.05),(-.094,-H*.05)]),k)
    if kind=='zip':c.drawRect(skia.Rect.MakeLTRB(-.30,n-.1,.30,n+.095),fillp(q['c3']));c.drawLine(-.30,n+.095,.30,n+.095,k);c.drawLine(0,n-.05,0,.12,k)
    return folk.grab(S),(x0,z0,z1,.03)
# ------------------------------------------------------------------ cloth without scribbles
def _w(fn,fold=None):
    def g(*a,**k):
        a=list(a)
        if fold is not None and len(a)>fold:a[fold]=a[fold]*.35
        p=fn(*a,**k);p.L=[];return p
    return g
def hang(n):   # arms straight down, just clear of the hips
    b=folk.PEOPLE[n]['b'];r=b['sw']*.93+.040+b.get('belly',0)*.4;z=.875*b['H']-(b['Lu']+b['Ll'])*.972;return r,z
def poses(n,K):   # a pose written for the old bodies, made to fit this one: natural when idle, never across the face
    r,z=hang(n);b=folk.PEOPLE[n]['b'];k=b['H']/.50;o=D(lx=-r,rx=r,ly=-.05,ry=-.05,lz=z,rz=z);K=dict(K or {});dn=K.get('hz',0.)*.92 if K.get('hz',0.)<-.35 else 0.   # sat down: the hands come down too
    o['lz']+=dn;o['rz']+=dn
    for h,s in(('l',-1),('r',1)):
        if h+'x' not in K:continue
        x,y,v=K.pop(h+'x'),K.pop(h+'y',-.05),K.pop(h+'z',0.)
        if v<.06 and y>-.16:x,y,v=s*r,-.05,z
        else:
            x*=.55+.45*k;y*=.55+.45*k;v=v*k if v>0 else v
            if v>.26*k and abs(x)<b['sw']+.10:x=s*(b['sw']+.10);v=min(v,.50*k)   # out to the side, not over the mouth
        o.update({h+'x':x,h+'y':y,h+'z':v+dn})
    o.update(K);return o
def install():
    import hunters;hunters.BD='bodies_s';actor._C.clear()
    people();folk.headf=headf;h0=cast3.human
    def human(*a,**k):   # keep light on the chin, so a shadow never reads as a beard
        H=h0(*a,**k);n=H[0].n;v=H[0].v;w=np.clip((.075-v[:,2])/.03,0,1)*(v[:,1]<-.02);n[:,2]=n[:,2]*(1-w)+np.maximum(n[:,2],.10)*w;n/=np.linalg.norm(n,axis=1)[:,None]+1e-9;return H
    cast3.human=human
    actor.humantex=face;actor.chestpaint=chest
    for n,fd in(('trunk',5),('legpart',5),('sleeve',6),('armpart',None),('neckp',None),('pelvis',None)):setattr(cast3,n,_w(getattr(cast3,n),fd))
    cast3.MI,cast3.SWI,cast3.HWI=1.0,.176,.118   # an ordinary slim boy under the same head
    P=pose3.P3;P.update(le=-.30,re=-.30);actor.P3.update(le=-.30,re=-.30)
def sheet(OUT):   # the cast, front on, with faces
    pass
