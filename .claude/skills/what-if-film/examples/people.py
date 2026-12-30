"""Semi-realistic side characters: sculpted egg-shaped heads with a real jaw, clean flat skin, crisp ink features and hair built from thick locks."""
import cast as _c,human as _h,facepaint as _f,hashlib
_plain=lambda m,*a,**k:m
_c.texture=_plain;_h.texture=_plain
from cast_two import *
import hero
import cast_two as _c2
_c2.texture=_plain
from facepaint import Paint,P,cr,rgb,TW,THH,SS
from human import skinmat
sn,cs,tau=math.sin,math.cos,math.tau
KEY=[(-.016,.008,.070,-.045,.055),(-.012,.026,.087,-.020,.045),(-.002,.043,.096,.012,.034),(.015,.0585,.0965,.036,.020),(.040,.0705,.0935,.056,.008),(.070,.0765,.0925,.074,.0),(.105,.0850,.0925,.090,.0),(.135,.0880,.0920,.101,.0),(.165,.0920,.0955,.108,.0),(.195,.0905,.0935,.108,.0),(.225,.0800,.0820,.098,.0),(.250,.0590,.0590,.074,.0),(.264,.0330,.0320,.042,.0),(.270,.0040,.0040,.006,.0)]
ROW=_h.smooth(KEY,8) if False else [tuple(q) for q in cr(KEY,8)]
g_=lambda d,s:math.exp(-(d/s)**2)
class Skull:
    def __init__(s,**k):s.o=dict(dict(jaw=1,chin=1,cheek=1,brow=1,nose=1,nw=1,wide=1,lips=1,sock=1,hook=0),**k)
    def at(s,y,a,off=0,bump=True):
        o=s.o;y=max(-.016,min(.270,y))
        for p,q in zip(ROW,ROW[1:]):
            if y<=q[0]:break
        k=max(0,min(1,(y-p[0])/((q[0]-p[0]) or 1)));w,zf,zb,cz=[p[i]+(q[i]-p[i])*k for i in(1,2,3,4)]
        j=g_(y-.040,.034);c_=g_(y+.008,.020);w*=(1+(o['jaw']-1)*j)*(1+(o['chin']-1)*c_)*o['wide']*(1+(o['cheek']-1)*g_(y-.105,.030))
        c,t=cs(a),sn(a);x=(w+off)*c;z=cz+((zf-cz)+off if t>0 else cz+zb+off)*t
        if bump and t>0:
            ax=abs(x);n=0
            if .070<y<.150:
                u=(.150-y)/.062;h=.0265*o['nose']*(min(1,u)**1.25 if y>.088 else max(0,(y-.070)/.018)**.7)
                h+=o['hook']*.004*g_(y-.120,.012);n=h*g_(x,(.0072+.0052*min(1,max(0,u))**2)*o['nw'])+.0085*g_(ax-.0125*o['nw'],.0062)*g_(y-.0865,.0085)
            n+=-.0085*o['sock']*g_(ax-.034,.017)*g_(y-.128,.0125)+.0050*o['brow']*g_(y-.1505,.0085)*g_(ax-.026,.024)+.0055*(o['cheek']*2-1)*g_(ax-.056,.018)*g_(y-.103,.014)
            n+=-.0045*g_(ax-.050,.016)*g_(y-.062,.018)+.0050*o['lips']*g_(y-.054,.0085)*g_(x,.018)-.0035*g_(y-.036,.006)*g_(x,.018)+.0062*g_(y-.006,.014)*g_(x,.017)
            z+=n*(1 if off==0 else .75)
        if y<.06:   # the jaw line climbs from the chin to the ear
            k=(1-max(0,min(1,(y+.016)/.076)))*max(0,min(1,(.085-z)/.12));y+=.046*k**1.15
        if y<.075:y=.075-(.075-y)*o.get('len',1)
        return V((x,y,z))
class Face(Paint):
    """Flat skin, hard-edged shadow shapes and tapered ink, the way a cel is painted."""
    def _base(s):
        c=s.c;im=Image_.new('RGBA',(TW*SS,THH*SS),rgb(c['skin']));l,d=s.layer();r=s.r;D=c['dark'];nw=c.get('nw',1);age=c.get('age',0)
        def soft(col,al,shapes,b):
            q=Image_.new('RGBA',im.size,rgb(col,0));e=Draw_.Draw(q);[e.ellipse([*P(x-a,y+h),*P(x+a,y-h)],fill=rgb(col,al)) for x,y,a,h in shapes];return Image_.alpha_composite(im,q.filter(Filter_.GaussianBlur(b)))
        im=soft(c['blush'],c.get('blusha',46),[(-.053,.090,.017,.010),(.053,.090,.017,.010),(0,.090,.010,.006)],14)
        S=lambda pts,al=255,col=D:s.poly(d,cr(pts,9,True),rgb(col,al))
        if 'stub' in c:S([(-.1,.112),(-.074,.098),(-.052,.064),(-.030,.0735),(0,.0745),(.030,.0735),(.052,.064),(.074,.098),(.1,.112),(.1,-.02),(-.1,-.02)],150,c['stub'])
        # planes: socket, side of the nose, under the nose, hollow of the cheek, under the lip
        for x in(-1,1):S([(x*.0125,.133),(x*.017,.1445),(x*.034,.1475),(x*.052,.142),(x*.056,.131),(x*.040,.1375),(x*.022,.134)],c.get('sock',165))
        S([(.0035,.150),(.0065,.128),(.0072*nw,.108),(.0165*nw,.0930),(.0180*nw,.0850),(.0110*nw,.0820),(.0050,.0835),(.0062,.0940),(.0030,.1120),(.0012,.135)],235)
        S([(-.0125*nw,.0835),(-.004,.0850),(.004,.0850),(.0130*nw,.0835),(.0080,.0755),(.0,.0735),(-.0060,.0765)],235)
        if c.get('hollow',1):S([(.080,.098),(.062,.088),(.046,.070),(.0415,.052),(.050,.050),(.066,.066),(.086,.080)],c.get('hollowa',120))
        S([(-.0125,.0400),(0,.0418),(.0135,.0400),(.0090,.0345),(0,.0325),(-.0080,.0350)],200)
        L=c['line'];ln=lambda pts,a,b,col=L:s.line(d,cr(pts,9),a,b,col)
        # nose: one confident line down the shaded side, nostril wings
        ln([(.0072*nw,.1130),(.0092*nw,.1010),(.0168*nw,.0925),(.0186*nw,.0858),(.0135*nw,.0815)],.0002,.0019);ln([(-.0150*nw,.0915),(-.0172*nw,.0862),(-.0130*nw,.0820)],.0003,.0017)
        for x in(-1,1):s.poly(d,cr([(x*.0108*nw,.0822),(x*.0072*nw,.0846),(x*.0036,.0826),(x*.0066*nw,.0812)],8,True),rgb(L))
        ln([(-.0038,.0812),(0,.0796),(.0038,.0812)],.0002,.0011)
        if age>0:
            for x in(-1,1):ln([(x*.0195,.0880),(x*.0290,.0760),(x*.0315,.0610)],.0002,.0009+.0009*age);ln([(x*.0180,.1155),(x*.0300,.1085),(x*.0450,.1120)],.0002,.0007+.0006*age)
        if age>=1:
            for y,w in((.186,.036),(.198,.042)):ln([(-w,y-.002),(-w*.4,y+.0014),(0,y-.0008),(w*.5,y+.0014),(w,y-.002)],.0002,.0014)
            for x in(-1,1):
                ln([(x*.0062,.163),(x*.0078,.155),(x*.0050,.148)],.0002,.0016)
                for k in range(2):ln([(x*.057,.129-.004*k),(x*.063,.130-.007*k),(x*.069,.1325-.011*k)],.0002,.0012)
        if 'freckles' in c:
            for _ in range(30):
                x=r.gauss(0,.030);y=.0945+r.gauss(0,.0060)-abs(x)*.04;q=r.uniform(.0007,.0014);d.ellipse([*P(x-q,y+q*.9),*P(x+q,y-q*.9)],fill=rgb(c['freckles']))
        if 'plaster' in c:
            S([(-.066,.100),(-.044,.110),(-.041,.101),(-.063,.091)],255,'F8E6C6');S([(-.0575,.1005),(-.0490,.1045),(-.0475,.1000),(-.0560,.0960)],255,'E2B98E');[ln(q,.0008,.0008) for q in([(-.066,.100),(-.044,.110)],[(-.063,.091),(-.041,.101)])]
        if 'burn' in c:   # healed burn: a pale ragged patch with cracks
            pts=[(.030,.108),(.044,.118),(.060,.116),(.078,.128),(.092,.112),(.088,.090),(.072,.078),(.066,.060),(.052,.068),(.044,.086)];S(pts,255,c['burn'][0])
            for q in([(.040,.104),(.054,.100),(.066,.106),(.082,.100)],[(.052,.112),(.056,.092),(.062,.074)],[(.066,.106),(.074,.092)]):ln(q,.0004,.0016,c['burn'][1])
        if 'bolt' in c:   # the branching mark a lightning strike leaves
            for w,col in((3.1,c['bolt'][1]),(1,c['bolt'][0])):
                for q,k in(([(-.070,.168),(-.062,.150),(-.068,.136),(-.059,.116),(-.064,.100),(-.054,.082),(-.057,.066),(-.047,.050),(-.049,.034)],.0026),([(-.059,.116),(-.050,.108),(-.046,.099)],.0018),([(-.054,.082),(-.044,.077),(-.040,.068)],.0017),([(-.064,.100),(-.074,.092),(-.075,.080)],.0018),([(-.057,.066),(-.067,.058),(-.066,.046)],.0016),([(-.062,.150),(-.052,.156),(-.050,.166)],.0016)):s.line(d,q,k*w*.55,k*w*.75,rgb(col,255 if w==1 else 150))
        if 'scar' in c:ln(c['scar'],.0006,.0034,c['scarc'])
        if 'mole' in c:x,y=c['mole'];d.ellipse([*P(x-.0015,y+.0015),*P(x+.0015,y-.0015)],fill=rgb(L))
        if 'cap' in c:   # shaved scalp drawn as a clean hairline
            S([(-.1,.128),(-.079,.150),(-.074,.186),(-.056,.200),(-.040,.217),(0,.211),(.040,.217),(.056,.200),(.074,.186),(.079,.150),(.1,.128),(.1,.28),(-.1,.28)],255,c['cap'])
        if 'visor' in c:s.poly(d,cr([(-.1,.158),(-.05,.166),(0,.158),(.05,.150),(.1,.140)],9)+[(.1,.28),(-.1,.28)],rgb(D,235))   # shadow the hood throws on the brow
        return Image_.alpha_composite(im,l.filter(Filter_.GaussianBlur(.6)))
    def draw(s,lid=1,gx=0,gy=0,brow=0,by=0,vis='rest',mood=0):
        c=s.c;im=s.base.copy();w,h=c.get('eye',(.0185,.0092));ey=.1275;INK='17101C'
        for x in(-1,1):
            cx=x*c.get('es',.0350);ti=c.get('tilt',.08);o=max(0,min(1.35,lid));T=lambda u,v:(cx+x*u,ey+v+ti*u)
            top=cr([T(-w,-.0030),T(-w*.62,h*.50*o),T(-w*.05,h*.98*o),T(w*.55,h*.80*o),T(w,.0012)],10) if o>=.2 else cr([T(-w,-.0030),T(-w*.5,-h*.50),T(0,-h*.66),T(w*.6,-h*.46),T(w,.0006)],10)
            bot=cr([T(w,.0012),T(w*.55,-h*.52),T(0,-h*.68),T(-w*.62,-h*.52),T(-w,-.0030)],10)
            m=Image_.new('L',im.size,0);Draw_.Draw(m).polygon([P(*p) for p in top+bot],fill=255)
            e,d=s.layer();d.rectangle([0,0,*im.size],fill=rgb(c.get('white','F4EEEA')));ix,iy=cx+gx*.0062,ey+.0012+gy*.004;I=c.get('ir',.0088)
            el=lambda q,col,ox=0,oy=0,k=1.08:d.ellipse([*P(ix+ox-q,iy+oy+q*k),*P(ix+ox+q,iy+oy-q*k)],fill=rgb(col))
            el(I,c['iris'][0]);el(I*.80,c['iris'][1]);d.chord([*P(ix-I*.72,iy+I*.60),*P(ix+I*.72,iy-I*.80)],15,165,fill=rgb(c['iris'][2]));el(I*.44,'120C16')
            sh,sd=s.layer();s.poly(sd,[(a,b+.004) for a,b in top]+[(a,b-.0034) for a,b in reversed(top)],(58,38,80,150));e=Image_.alpha_composite(e,sh);d=Draw_.Draw(e);el(I*.27,'FFFFFF',-I*.34,I*.40);im.paste(e,(0,0),m)
            l,d=s.layer();lash=c.get('lash',.0036)
            s.line(d,bot[4:-3],.0003,.0012,c['line']);n=len(top);up=[];dn=[]   # upper lid: thin at the nose, heavy at the outer corner
            for i,(a,b) in enumerate(top):k=(i/(n-1));t=lash*(.28+.72*math.sin(math.pi*min(1,k*.86+.02))**.8);up.append((a,b+t*.75));dn.append((a,b-t*.25))
            ex=T(w*1.24,.0062 if 'girl' in c else .0004);s.poly(d,up+[ex]+dn[::-1],INK)
            if 'girl' in c:
                for u,v in((.52,.86),(.80,.55)):s.line(d,cr([T(w*u,h*v*o),T(w*(u+.14),h*v*o+.0030),T(w*(u+.34),h*v*o+.0052)],5),.0004,.0020,INK)
            if 'shadow' in c and o>.2:s.poly(d,[(a,b+lash*.7) for a,b in top[2:]]+[(a+x*.001,b+lash*.7+.0062*math.sin(math.pi*i/(n-3))**.7) for i,(a,b) in reversed(list(enumerate(top[2:])))],rgb(c['shadow'],215))
            if not c.get('mono'):s.line(d,cr([T(-w*.70,h*.62*min(1,o)+.0036),T(0,h*1.05*min(1.1,o)+.0052),T(w*.98,h*.45*min(1,o)+.0052)],9),.0002,.0014,c['line'])
            bw=c.get('browk',.0060);yy=.0235+by*.006;q=brow*.0045+c.get('frown',0)*.0045;A=c.get('arch',1);bl=c.get('browl',1)
            t=cr([T(-.0190,yy-.0040-q*1.7),T(-.0070,yy+.0002-q*.6),T(.0085,yy+.0034*A),T(.0235*bl,yy-.0026*A+q*.3)],10);n=len(t)
            wd=lambda i:bw*(.86 if i<n*.45 else .86*(1-((i/(n-1)-.45)/.55)**1.5));s.poly(d,[(t[0][0]-x*.0005,t[0][1]+bw*.10)]+[(a,b+wd(i)*.55) for i,(a,b) in enumerate(t)][1:]+[(a,b-wd(i)*.45) for i,(a,b) in enumerate(t)][::-1],c['brow'][0])
            for k in(.16,.32,.50):i=int(k*n);a,b=t[i];s.line(d,[(a-x*.001,b-bw*.25),(a+x*.002,b+bw*.1),(a+x*.0056,b+bw*.40)],.0002,.0010,c['brow'][1])
            im=Image_.alpha_composite(im,l)
        s.mouth(im,vis,mood);return Image_.alpha_composite(im,s._m).resize((TW,THH),Image_.LANCZOS).convert('RGB')
from PIL import Image as Image_,ImageDraw as Draw_,ImageFilter as Filter_
def ff(**k):return dict(dict(blush='D0604E',blusha=46,iris=('2A1A16','6A4028','A8703C'),lips=('A8584E','7C3638','C87C6C'),brow=('1E1418','44323A')),**k)
CAST.update(
 KILN=dict(k=1.46,g=1.30,hs=1.10,nl=.050,belly=.06,jaw=.0,hair='none',hc=('2B2027','15101A'),out='dungarees',neck='crew',coat=('A8402E','561C36'),trim=('3C3540','1E1828'),pant=('38313C','1C1727'),shoe=('241E28','131019'),hi='6C6074',skull=dict(jaw=1.17,chin=1.34,brow=1.9,nose=1.06,nw=1.32,sock=1.25,hook=1,cheek=1.05),tint='77588C',
  face=ff(skin='8A553C',dark='5C3237',light='A86E4E',line='22101A',cap='6A3F34',nw=1.34,age=1,browk=.0098,arch=.05,frown=1.1,es=.0355,eye=(.0168,.0070),lash=.0040,tilt=.03,ir=.0078,white='EBDDCB',iris=('6A1E0C','E0661E','FFC04A'),lips=('8A4A48','572A33','A9655C'),lip=.0046,mw=1.10,burn=('C08468','6E3A38'),blusha=0,sock=235)),
 HALE=dict(k=1.32,g=.76,hs=1.03,nl=.080,hair='none',hc=('E6E3F0','8E86B4'),out='coat',neck='roll',nc=('1E1B2B','0F0D18'),coat=('F6F3F8','A79FC4'),trim=('F6F3F8','A79FC4'),pant=('26222F','17141F'),shoe=('8E1F34','4C1030'),neck_w=.74,skull=dict(jaw=.93,chin=.90,cheek=1.05,brow=.4,nose=.86,nw=.84,lips=1.25,sock=.9,len=.93),tint='A07CB0',
  face=ff(girl=1,sideburn=0,skin='F0C8B0',dark='C08C90',light='FBE0D0',line='46202E',nw=.84,age=0,tilt=.17,es=.0350,eye=(.0192,.0086),lash=.0044,browk=.0050,arch=1.25,frown=.05,brow=('8F86A6','C2BAD4'),shadow='A66C86',iris=('29425E','5C9CBE','BFE6EE'),lips=('B4243A','7A1430','DE5C66'),lip=.0050,mw=.92,mole=(.026,.041),blusha=26,sock=90,hollow=0)),
 SAMI=dict(k=.90,g=.84,hs=1.08,nl=.040,hair='none',hc=('4C2E26','24151E'),out='hoodie',neck='hood',nc=('F28C3A','A4463E'),coat=('F28C3A','A4463E'),trim=('F7EFE0','B4AABE'),pant=('3E5A8A','263A66'),shoe=('F4F0E8','ACA4C0'),neck_w=.80,hi='9A5E44',skull=dict(jaw=1.04,chin=.98,cheek=1.10,wide=1.05,brow=.2,nose=.60,nw=.92,sock=.6,len=.79),tint='A67C9C',
  face=ff(skin='DDA67C',dark='AE7060',light='F2C69C',line='4A2226',nw=.88,hollow=0,es=.0365,eye=(.0212,.0146),ir=.0126,lash=.0040,tilt=.05,browk=.0062,arch=1.1,frown=-.45,plaster=1,brow=('2C1B1C','553632'),iris=('2C1812','74452A','C28A4A'),lips=('C4705E','94483F','DC968A'),lip=.0030,mw=.98,freckles='B9775A',blush='EE7E68',blusha=80,sock=70)),
 HUSH=dict(k=1.25,g=.78,hs=1.05,nl=.070,hair='none',hc=('27463C','122329'),out='coat',neck='scarf',nc=('223A35','111E24'),coat=('2A3A38','131C26'),trim=('9AD64A','4A7E46'),pant=('1E2628','10151C'),shoe=('151A1E','0C0F14'),neck_w=.8,hi='5E5670',skull=dict(jaw=.96,chin=.95,cheek=1.05,brow=1.1,nose=.95),tint='6F7F96',
  face=ff(skin='D3D2BE',dark='8D9096',light='E8EAD6',line='1E2628',tilt=.20,es=.0352,eye=(.0190,.0074),lash=.0044,browk=.0058,arch=.3,frown=1.0,brow=('17191F','333A40'),white='EEF6D0',iris=('1C4A1C','62B62C','D6FA86'),lips=('6A7468','4A544E','8A9488'),visor=1,blusha=0,scar=[(-.050,.152),(-.046,.136),(-.049,.112),(-.044,.098)],scarc='F2EBD8',sock=190)))
CAST['ZEPH']=dict(k=1.30,g=.80,hs=1.05,nl=.072,neck_w=.82,hair='none',hc=('2C2E48','15162A'),hi='7C86C8',out='coat',neck='roll',nc=('26406A','152244'),coat=('F6C22E','B0703A'),trim=('F6C22E','B0703A'),pant=('3A4468','20264A'),shoe=('8A4A2E','4A2634'),sole=('EADFC8','A897A6'),skull=dict(jaw=1.0,chin=1.04,cheek=1.05,brow=.8,nose=1.10,nw=.98,sock=.9,hook=1),tint='8C78A8',
  face=ff(skin='C98A5E',dark='935648',light='E4AC7E',line='34181F',es=.0355,eye=(.0194,.0104),ir=.0096,lash=.0038,tilt=.06,browk=.0084,arch=1.0,frown=-.25,brow=('1E1E30','3E4264'),iris=('16465A','2FA6B8','B8F6F0'),lips=('AE6250','7A3A38','CC8468'),mw=1.12,stub='A87258',sock=120,hollowa=90,bolt=('E6FBFF','5CC8E8')))
_c2.PZ.update(ZEPH='hip',SAMI='calm',HALE='hip',KILN='heavy',HUSH='claw')
class Person(Side2):
    def __init__(s,name,who):
        super().__init__(name,who);C_=s.C;FC=C_['face'];M=s.M;L=LN*.62;hk=C_['hs']/s.k;r=random.Random(5)
        for p in [p for p in s.parts if p[1]=='head']:
            bpy.data.objects.remove(p[0]);p[3] and bpy.data.objects.remove(p[3]);s.parts.remove(p)
        s.sk=K=Skull(**C_['skull']);SM,s.tex=skinmat(name+'f2',C_['tint']);s.paint=Face(FC,seed=3);s.cache={};A=K.at
        add=s.hd=lambda geo,m,line=L,sh=True:s.add('head',([tuple(c*hk for c in p) for p in geo[0]],geo[1]),m,line=line,sh=sh)
        U=200;R=92;an=[math.pi/2+t-.62*sn(t) for t in[-math.pi+tau*(j+.5)/U for j in range(U)]];v=[];uv=[]
        for i in range(R):
            y=-.016+.286*i/(R-1)
            for a in an:p=A(y,a);v.append(tuple(p));uv.append(((p.x/K.o['wide']+.1)/.2,(y+.02)/.30) if sn(a)>.02 else ((.004 if cs(a)<0 else .996),(max(y,.155 if y>.125 else y)+.02)/.30))
        nw_=C_.get('neck_w',1)
        f=[(i*U+j,(i+1)*U+j,(i+1)*U+(j+1)%U,i*U+(j+1)%U) for i in range(R-1) for j in range(U)]+[tuple(range(U)),tuple((R-1)*U+j for j in reversed(range(U)))]
        f=[tuple(reversed(q)) for q in f];o=add((v,f),SM,L*1.35)
        import bmesh;b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free()
        l=o.data.uv_layers.new(name='UV');[setattr(l.data[i],'uv',uv[lp.vertex_index]) for i,lp in enumerate(o.data.loops)]
        nm=mat(name+'nk2',FC['dark'],FC['dark'],None);skn=mat(name+'er',FC['skin'],_c.darker(FC['skin'],C_['tint']),None);ink=flat(name+'ink',FC['line']);GO=flat(name+'go2','F2C14E')
        for p in s.parts:
            if p[1]=='neck' and p[0].data.materials[0].name.startswith(name+'nk'):
                p[0].data.materials[0]=skn
                for q in p[0].data.vertices:q.co.x*=C_.get('neck_w',1);q.co.z*=C_.get('neck_w',1)
        if who!='HUSH' and not C_.get('noear'):
            for x in(1,-1):
                X=A(.118,0 if x>0 else math.pi).x-x*.001;v,f=sph(1,24,16);v=[(X+x*(p[0]*x*.0085+.0045+.010*max(0,-p[2])),.118+p[1]*.0315*(1.0 if p[1]>0 else .92)+.004*-p[2],-.016+p[2]*(.0195 if p[1]>-.2 else .0195+.012*(p[1]+.2))-.006*p[1]) for p in v];add((v,f),skn,L*1.1)
                for pts,w in(([(.137,.000),(.146,-.012),(.143,-.027),(.126,-.032),(.108,-.022)],.0011),([(.130,-.006),(.136,-.017),(.124,-.022),(.112,-.013)],.0014)):
                    c=[V((X+x*(.0150+.010*max(0,(-q[1]-.016)/.0195)),q[0],q[1])) for q in cr(pts,6)];add(([tuple(p+V((0,w*e,w*e*.6))) for p in c for e in(1,-1)],[(2*i,2*i+1,2*i+3,2*i+2) if x<0 else (2*i+2,2*i+3,2*i+1,2*i) for i in range(len(c)-1)]),ink,0,False)
        H=M['hair'];hi=flat(name+'hi',C_.get('hi','FFFFFF'));s.ncl=0
        def clump(path,w,th=.42,m=None,shine=None,line=L,prof=None,sh=False,up=None):   # one thick lock: lens section with a ridge, full in the middle, sharp at the tip
            pts=[V(p) for p in cr([tuple(p) for p in path],7)];n=len(pts);v=[];pr=prof or (lambda t:(.55+.45*min(1,t/.25))*(1-max(0,(t-.45)/.55)**1.7));cn=V((0,.15,-.012));rid=[]
            for i,p in enumerate(pts):
                T=(pts[min(n-1,i+1)]-pts[max(0,i-1)]).normalized();N=V(up) if up else p-cn;N=(N-T*N.dot(T)).normalized();B=T.cross(N);q=max(.0006,w*pr(i/(n-1)))
                for u,h in((-1,0),(-.55,.62),(0,1),(.55,.62),(1,0),(.5,-.5),(-.5,-.5)):v.append(tuple(p+B*u*q+N*h*q*th*1.15))
                rid.append((p+B*q*.20+N*q*th*1.13,p+B*q*.42+N*q*th*.95,T))
            f=[(i*7+j,i*7+(j+1)%7,(i+1)*7+(j+1)%7,(i+1)*7+j) for i in range(n-1) for j in range(7)]+[tuple(range(6,-1,-1)),tuple((n-1)*7+j for j in range(7))]
            o=add((v,f),m or H,line,sh);b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free()
            if shine:
                i0,i1=int(shine[0]*n),int(shine[1]*n);rr=rid[i0:i1+1];k=len(rr)
                if k>2:
                    v=[];[v.extend((tuple(a+(b_-a)*.5-(b_-a)*.5*sn(math.pi*i/(k-1))+(a-V((0,.15,0))).normalized()*.0012),tuple(a+(b_-a)*.5+(b_-a)*.5*sn(math.pi*i/(k-1))+(a-V((0,.15,0))).normalized()*.0012))) for i,(a,b_,_) in enumerate(rr)];o=add((v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(k-1)]),C_.get('_hi') or hi,0,False)
            return o
        s.clump=clump
        def shell(top,bot,a0,a1,off,m,nu=60,nv=16,line=L,closed=False,fn=None,sh=True):   # a sheet that hugs the skull between two edges
            v=[];f=[]
            for i in range(nv+1):
                for j in range(nu+(0 if closed else 1)):
                    a=a0+(a1-a0)*j/nu;t,b_=top(a),bot(a);y=t+(b_-t)*i/nv;p=A(y,a,off(i/nv,a) if callable(off) else off);v.append(tuple(fn(p,i/nv,a) if fn else p))
            w=nu if closed else nu+1;f=[(i*w+j,i*w+(j+1)%w,(i+1)*w+(j+1)%w,(i+1)*w+j) for i in range(nv) for j in range(nu)];o=add((v,f),m,line,sh);b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);
            q=max(b.faces,key=lambda e:e.calc_area());cc=q.calc_center_median()
            if q.normal.dot(cc-V((0,.13*hk,0)))<0:bmesh.ops.reverse_faces(b,faces=b.faces)
            b.to_mesh(o.data);b.free();return o
        s.wear(who,name,L,GO,ink)
        getattr(s,'do_'+who)(add,A,clump,shell,L,H,hi,GO,ink,r,nm,skn)
        for p in s.parts:   # round off the folded cloth: no straight facets on the outline
            if p[0].name in s.soft:
                q=p[0].modifiers.new('sub','SUBSURF');q.levels=q.render_levels=1;p[0].modifiers.move(len(p[0].modifiers)-1,0)
        s.face_({})
    def face_(s,a):
        if not isinstance(s.paint,Face):return
        k='_'.join(f'{q}{a[q]}' for q in sorted(a)) or 'base'
        if k not in s.cache:
            h_=hashlib.md5((s.kind+k+open(__file__).read()).encode()).hexdigest()[:12];os.makedirs('tex',exist_ok=True);p=f'tex/{h_}.png'
            if not os.path.exists(p):t=f'tex/{h_}.{os.getpid()}.png';s.paint.draw(**a).save(t);os.replace(t,p)
            s.cache[k]=bpy.data.images.load(os.path.abspath(p))
        s.tex.image=s.cache[k]
    def wear(s,who,name,L,GO,ink):   # clothes with cut, seams and things on them
        C_=s.C;M=s.M;gg=s.G;s.soft=set();FR=hero.front;ad=lambda geo,m,ln=L,sh=False:s.add('chest',geo,m,line=ln,sh=sh)
        for p in s.parts:
            if p[1]=='neck' and len(p[0].data.vertices)==480:s.soft.add(p[0].name)
        from mathutils.bvhtree import BVHTree
        TR=[]
        for p in s.parts:
            if p[1]=='chest' and len(p[0].data.vertices)>200:
                me=p[0].data;mx=p[2] if isinstance(p[2],Matrix) else Matrix();TR.append(BVHTree.FromPolygons([mx@q.co for q in me.vertices],[tuple(f.vertices) for f in me.polygons]))
        def on(x,y,d=.014):   # drop a point onto the real chest surface
            z=[h[0].z for h in(b.ray_cast(V((x*gg,y,1)),V((0,0,-1))) for b in TR) if h[0]];return (x*gg,y,(max(z) if z else .050)+d)
        def sheet(fx,y0,y1,d,m,ln=L,nu=6,nv=14):   # patch lying on the chest between two edges
            v=[on(a+(b-a)*j/nu,y0+(y1-y0)*i/nv,d) for i in range(nv+1) for a,b in[fx(i/nv)] for j in range(nu+1)];w=nu+1;return ad((v,[(i*w+j,i*w+j+1,(i+1)*w+j+1,(i+1)*w+j) for i in range(nv) for j in range(nu)]),m,ln)
        def strip(pts,w,d,m,ln=0):v=[];[v.extend((on(x-w*nx,y-w*ny,d),on(x+w*nx,y+w*ny,d))) for x,y,nx,ny in pts];q=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pts)-1)];return ad((v,q+[tuple(reversed(e)) for e in q] if not ln else q),m,ln)
        if who=='SAMI':
            for p in s.parts:
                if p[1]=='chest' and len(p[0].data.vertices)==6:p[0].data.materials[0]=M['coat']
        x_=getattr(s,'ex_'+who,None);x_ and x_(ad,on,sheet,strip,L,name)
        if C_['out']!='coat':return
        for p in s.parts:   # flare the skirt of the coat so the legs stay inside it
            if p[1]=='hips' and len(p[0].data.vertices)==195:
                for q in p[0].data.vertices:k=max(0,min(1,(.09-q.co.y)/.30));q.co.x*=1+.20*k;q.co.z*=1+.34*k
        for p in [p for p in s.parts if p[1]=='chest' and (len(p[0].data.vertices)==8 or p[0].data.materials[0]==M['trim'])]:
            bpy.data.objects.remove(p[0]);p[3] and bpy.data.objects.remove(p[3]);s.parts.remove(p)
        hale=who=='HALE';zeph=who=='ZEPH';crane=who=='CRANE';shirt=mat(name+'sh',*(('F7F4FC','B4ABD0') if crane else ('1E1B2B','0F0D18') if hale else ('26406A','152244') if zeph else ('2B3138','12161E')),None);lap=mat(name+'lp',*(('F6C443','A8652E') if crane else ('FFFFFF','B4ABD0') if hale else ('FFD75A','BE8040') if zeph else ('345048','18262E')),None)
        xi=lambda t:.005+.052*t**1.15;y0=.010;y1=.325
        sheet(lambda t:(-xi(t)-.004,xi(t)+.004),y0-.002,y1,.0060,shirt,0)
        wd=lambda t:.058*min(1,t/.62)**.9 if t<.64 else .030+.012*(t-.64)
        for x in(1,-1):
            for a,b in((0,.60),(.625,.90)):sheet((lambda t,a=a,b=b,x=x:(lambda u:tuple(sorted((x*xi(u),x*(xi(u)+(wd(u) if u<.61 else .050-.030*(u-.62)/.38))))))(a+(b-a)*t)),y0+(y1-y0)*a,y0+(y1-y0)*b,.0110+(.002 if a else 0),lap,L)
        seam=flat(name+'seam',C_['coat'][1]);ed=flat(name+'edge','5A2A20' if crane else '2A2140' if hale else '4A2434' if zeph else '0B1218')
        for x in(1,-1):   # ink the lapel edge and its notch
            U_=lambda u:x*(xi(u)+(wd(u) if u<.61 else .050-.030*(u-.62)/.38));Y=lambda u:y0+(y1-y0)*u
            strip([(U_(.02+.58*i/16),Y(.02+.58*i/16),1,0) for i in range(17)],.0012,.0150,ed);strip([(U_(.625+.27*i/8),Y(.625+.27*i/8),1,0) for i in range(9)],.0012,.0165,ed)
            strip([(x*(xi(.61)+.056*i/6),Y(.612),0,1) for i in range(1,7)],.0012,.0165,ed);strip([(x*xi(.9*i/16),Y(.9*i/16),1,0) for i in range(17)],.0012,.0165,ed)
        strip([(.004,y0-.20*i/6,1,0) for i in range(7)],.0011,.0135,seam)
        if hale:
            for y in(-.010,-.060):ad(sph(.0085,16,10,on(.018,y,.0135),(1,1,.45)),mat(name+'bt','D8D2E6','8E86B0',None),L*.6)
            strip([(x_,.108,0,1) for x_ in(.082,.094,.106,.118,.128)],.0013,.0150,seam);strip([(x_,.056,0,1) for x_ in(.084,.094,.106,.116,.124)],.0011,.0145,seam);strip([(.082,.056+.052*i/3,1,0) for i in range(4)],.0011,.0148,seam)
            rd=flat(name+'pen','C22C3E');strip([(.097,.100+.012*i,1,0) for i in range(4)],.0035,.0165,rd,L*.5);strip([(.110,.100+.009*i,1,0) for i in range(4)],.0030,.0165,flat(name+'pn2','2F6E8E'),L*.5)
            sheet(lambda t:(-.128,-.080),.045,.115,.0130,mat(name+'cd','F4F6FA','B4B8D4',None),L*.8);sheet(lambda t:(-.128,-.080),.103,.115,.0178,rd,0);sheet(lambda t:(-.122,-.106),.068,.097,.0180,flat(name+'ph','8FA6C0'),0,3,4)
            for y in(.092,.080,.068):strip([(-.100+.004*i,y,0,1) for i in range(5)],.0014,.0182,flat(name+'tx%d'%(y*1e3),'6A6488'))
        elif crane:   # gold tie, buttons, a red square in the pocket
            tie=mat(name+'ti','E23B4E','7E1A3E',None);sheet(lambda t:(-.030+.012*t,.030-.012*t),.060,.292,.0125,tie,L*.8,4,16);sheet(lambda t:(-.024,.024),.286,.318,.0165,tie,L*.8,3,4)
            for y in(-.012,-.066):ad(sph(.0095,16,10,on(.018,y,.0140),(1,1,.45)),GO,L*.6)
            for a,b in((.070,.0),(.086,.006),(.100,.0)):ad(([on(a,.112,.0190),on(a+.016,.112,.0190),on(a+.010,.138+b,.0200)],[(0,1,2)]),tie,L*.6)
            strip([(x_,.110,0,1) for x_ in(.066,.080,.094,.108,.120)],.0014,.0170,seam)
        elif zeph:   # metal clasps, chest pocket with a barometer, satchel strap
            me=mat(name+'cl','C9CEDC','5E6488',None)
            for y in(-.015,-.075):sheet(lambda t:(-.034,.034),y-.0075,y+.0075,.0150,me,L*.8);sheet(lambda t:(-.007,.007),y-.011,y+.011,.0180,mat(name+'c2%d'%(y*1e3),'8A4A2E','4A2634',None),L*.6)
            n=18;strip([(.140-.266*i/n,.282-.310*i/n,-.76,.65) for i in range(n+1)],.0125,.0230,mat(name+'st','8A4A2E','4A2634',None),L)
            c=V(on(.062,.190,.030));gp=lambda r_,z,m,ln=0:ad(([tuple(c+V((r_*cs(k*tau/32),r_*sn(k*tau/32),z))) for k in range(32)],[tuple(range(32))]),m,ln)
            v=[tuple(c+V((r_*cs(k*tau/32),r_*sn(k*tau/32),z))) for r_,z in((.030,-.012),(.030,.0),(.025,.004)) for k in range(32)];ad((v,[(i*32+k,i*32+(k+1)%32,(i+1)*32+(k+1)%32,(i+1)*32+k) for i in range(2) for k in range(32)]),mat(name+'br','E8B04A','8E5440',None),L);gp(.0252,.0042,flat(name+'fc','F4EEDC'));
            for k in range(8):a=k*tau/8;ad(([tuple(c+V((cs(a)*q-sn(a)*w,sn(a)*q+cs(a)*w,.0052))) for q,w in((.018,-.0010),(.022,-.0010),(.022,.0010),(.018,.0010))],[(0,1,2,3)]),ink,0)
            ad(([tuple(c+V(q)) for q in((-.002,-.004,.006),(.002,-.004,.006),(.013,.014,.006))],[(0,1,2)]),flat(name+'nd','D8303E'),0)
        else:
            bl=mat(name+'bl','5A4636','2C2028',None);n=16;pts=[(-.125+.240*i/n,.265-.260*i/n,.72,.69) for i in range(n+1)];strip(pts,.0155,.0225,bl,L);gl=flat(name+'vg','B6F25A',strength=1.1);cp=mat(name+'vc','8E9AA0','4A5468',None)
            for i in(2,5,8,11,14):   # poison vials along the strap
                x,y,_,_=pts[i];c=V(on(x,y,.036));d=V((.72,.69,0)).normalized();u=V((.69,-.72,0)).normalized();z=V((0,0,1))
                for a,b,r_,m in((-.030,.018,.0088,gl),(.018,.030,.0098,cp)):
                    v=[tuple(c+d*q+(u*cs(k*tau/16)+z*sn(k*tau/16))*r_) for q in(a,b) for k in range(16)];ad((v,[(k,(k+1)%16,16+(k+1)%16,16+k)[::-1] for k in range(16)]+[tuple(range(16)),tuple(range(31,15,-1))]),m,L*.8)
    def do_KILN(s,add,A,clump,shell,L,H,hi,GO,ink,r,nm,skn):
        ash=mat(s.name+'ash','8C8490','4C4660',None)
        def top(a):x=abs(math.degrees(a)-90);return .034 if x<20 else .034+(x-20)/16*.036 if x<36 else .070+(x-36)/48*.055 if x<84 else .125
        shell(top,lambda a:-.016,rad(-14),rad(194),lambda t,a:.003+.016*min(1,t*3)*(1-.35*abs(cs(a))),H,72,14,L*1.2,fn=lambda p,t,a:p+V((0,-.012*t*max(0,sn(a)),0)))
        for row,(y,n,ln) in enumerate(((.052,9,.050),(.022,11,.052),(-.004,11,.056))):
            for i in range(n):
                a=rad(8+164*(i+.5*(row%2))/(n-1+.5*(row%2)));x=abs(math.degrees(a)-90)
                if row==0 and x<34:continue
                p=A(y+.012*x/80,a,.012);d=V((cs(a)*.16,-1,.10*sn(a)));q=p+d*ln*.5+V((cs(a)*.004,0,sn(a)*.008));e=p+d*ln+V((-cs(a)*.012,-.002,-.004));clump((p+V((0,.012,-.004)),p+V((0,-.002,.003)),q,e),.0165,.55,ash if x<8 and row else None,(.18,.55) if i%3==0 else None,L)
        for x in(1,-1):   # moustache, two locks a side
            clump((V((x*.002,.0725,.1015)),V((x*.015,.0705,.1010)),V((x*.029,.060,.0945)),V((x*.036,.036,.0920))),.0088,.55,None,(.2,.6) if x<0 else None,L);clump((V((x*.003,.0690,.1000)),V((x*.015,.0660,.0995)),V((x*.027,.052,.0940))),.0060,.5,None,None,L*.8)
        t=[(.0935+.0022*cs(b),.080+(.012+.0022*sn(b))*cs(a),-.018+(.012+.0022*sn(b))*sn(a)) for a in[i/24*tau for i in range(24)] for b in[j/6*tau for j in range(6)]];add((t,[(i*6+j,((i+1)%24)*6+j,((i+1)%24)*6+(j+1)%6,i*6+(j+1)%6) for i in range(24) for j in range(6)]),GO,L*.5)
    def do_HALE(s,add,A,clump,shell,L,H,hi,GO,ink,r,nm,skn):
        def hl(a):t=sn(a);return .214+.010*cs(2*(a-1.2)) if t>.45 else (.214-(.45-t)*.16 if t>.12 else .160-(.12-t)*.45 if t>-.12 else .052)
        shell(lambda a:.270,hl,0,tau,lambda t,a:.010*min(1,(1-t)*7+.25),H,96,18,L*1.1,True)
        part=V((-.026,.262,.050))
        for i in range(13):   # brushed back from the forehead over the crown and down the back
            a=rad(28+124*i/12);p=A(hl(a)+.026,a,-.004);x=p.x;q=A(.246,a,.016)+V((0,.004,0));t=V((x*.92,.262-.9*x*x/.1,-.030));b=V((x*1.12,.180,-.115+abs(x)*.35));e=V((x*1.35+.006*sn(i*2.3),-.02,-.120+abs(x)*.40));z=V((x*1.25+.014*sn(i*1.7),-.185-.03*r.random(),-.125+abs(x)*.30));clump((p,q,t,b,e,z),.0160,.42,None,(.10,.26) if i%2==0 else None,L*.9,prof=lambda t:(.12+.88*min(1,t/.16)**.8)*(1-max(0,(t-.70)/.30)**2.0),sh=i%3==0)
        for x in(1,-1):   # over the ears and behind the shoulders
            for j,(a,y) in enumerate(((16,.182),(4,.160))):
                a_=rad(a if x>0 else 180-a);p=A(y,a_,.004);clump((p+V((-x*.004,.010,.010)),p+V((x*.010,.0,-.018)),V((x*.105,.110-.01*j,-.052)),V((x*.100,.020,-.070)),V((x*.088,-.090,-.075)),V((x*.092,-.200+.03*j,-.060))),.0190,.45,None,(.12,.34) if x<0 else None,L*.9)
        clump((part,V((.026,.268,.078)),V((.074,.222,.078)),V((.094,.150,.052)),V((.089,.070,.052)),V((.082,-.010,.058)),V((.094,-.080,.050))),.0150,.45,None,(.14,.40),L,sh=True)   # loose lock framing the face
        clump((part+V((.010,.002,.004)),V((.022,.258,.092)),V((.062,.212,.090)),V((.086,.160,.062))),.0130,.45,None,None,L*.9);clump((part,V((-.058,.246,.070)),V((-.085,.200,.052)),V((-.0935,.150,.026)),V((-.094,.090,.008))),.0145,.45,None,(.15,.5),L*.9,sh=True)
        rd=flat(s.name+'rd','C22C3E')   # thin red glasses
        for x in(1,-1):
            c=V((x*.0355,.1255,.1075));n=44;add(([(c.x+(w_:=.0245+.0011*cs(b))*math.copysign(abs(cs(a))**.8,cs(a)),c.y+(.0185+.0011*cs(b))*math.copysign(abs(sn(a))**.8,sn(a)),c.z-.012*max(0,cs(a)*x)**2+.0011*sn(b)) for a in[i/n*tau for i in range(n)] for b in[j/6*tau for j in range(6)]],[(i*6+j,((i+1)%n)*6+j,((i+1)%n)*6+(j+1)%6,i*6+(j+1)%6) for i in range(n) for j in range(6)]),rd,L*.35,False)
            add(([(x*.0600,.1310,.0955),(x*.0600,.1285,.0955),(x*.0930,.1270,-.006),(x*.0930,.1295,-.006)],[(0,1,2,3)]),rd,L*.3,False);add(sph(.0042,12,8,(x*.0965,.082,-.010),(1,1.5,1)),rd,L*.4,False)
        add(([(-.0110,.1300,.1100),(0,.1325,.1130),(.0110,.1300,.1100),(.0110,.1278,.1100),(0,.1303,.1130),(-.0110,.1278,.1100)],[(0,1,4,5),(1,2,3,4)]),rd,L*.3,False)
    def do_SAMI(s,add,A,clump,shell,L,H,hi,GO,ink,r,nm,skn):
        def hl(a):t=sn(a);return .212 if t>.30 else (.212-(.30-t)*.30 if t>-.02 else .050)
        shell(lambda a:.270,hl,0,tau,lambda t,a:.016*min(1,(1-t)*6+.3),H,90,16,L*1.1,True);S=C_=None
        for i in range(100):   # loose curls: each lock lifts off the head, rolls over and hooks back
            y=1-1.35*(i+.5)/100;a=i*2.39996;q=math.sqrt(max(0,1-y*y));n=V((q*cs(a),y,q*sn(a)));p=V((0,.160,-.008))+V((n.x*.094,n.y*.108,n.z*.102))
            if p.z>.020 and p.y<.206:continue
            t=V((n.z,0,-n.x));t=t.normalized() if t.length>.05 else V((1,0,0));t=t*(1 if (i%2) else -1);dn=V((n.x*.35,-1,n.z*.35)).normalized();u=r.uniform(.85,1.15);clump((p,p+n*.026*u+t*.008,p+n*.040*u+t*.028*u+dn*.010,p+n*.030*u+t*.036*u+dn*.034*u,p+n*.014+t*.018+dn*.044*u,p+n*.022+t*.006+dn*.036*u),.0140*u,.62,None,(.18,.46) if i%4==0 else None,L*.85,prof=lambda t:(.7+.3*min(1,t/.2))*(1-max(0,(t-.6)/.4)**1.8),sh=i%4==0)
        for i in range(8):   # fringe tumbling over the forehead
            x=-.066+.132*i/7;k=1 if i%2 else -1;p=V((x*.85,.236-abs(x)*.10,.070-abs(x)*.25));e=.040+.010*r.random();clump((p,p+V((x*.12,.016,.026)),p+V((x*.25+k*.010,-.006,.040)),p+V((x*.30+k*.018,-e*.75,.030)),p+V((x*.25+k*.004,-e-.012,.024)),p+V((x*.2-k*.008,-e+.002,.030))),.0165,.55,None,(.2,.48) if i%2==0 else None,L*.9,prof=lambda t:(.7+.3*min(1,t/.2))*(1-max(0,(t-.6)/.4)**1.8),sh=True)
    def do_ZEPH(s,add,A,clump,shell,L,H,hi,GO,ink,r,nm,skn):
        def hl(a):t=sn(a);return .216+.006*cs(3*a) if t>.42 else (.216-(.42-t)*.20 if t>.06 else .144 if t>-.10 else .060)
        shell(lambda a:.270,hl,0,tau,lambda t,a:.009*min(1,(1-t)*7+.25),H,90,16,L*1.1,True);wh=mat(s.name+'wh','EAF6FF','8E9CD0',None);pf=lambda t:(.55+.45*min(1,t/.22))*(1-max(0,(t-.35)/.65)**1.35)
        for row,(y,k,l,n0) in enumerate(((.222,9,.088,18),(.244,9,.104,14),(.258,8,.104,10))):   # blown up and back, as if the wind never stops
            for i in range(k):
                a=rad(n0+(180-2*n0)*(i+.5*(row%2)*.6)/(k-.6));p=A(y,a,.004) if row<2 else V((-.050+.100*i/(k-1),.262,.018));u=r.uniform(.86,1.16);w=V((.34,.0,-.28));d=V((cs(a)*.42,1.0-.10*row,.34-.40*row)).normalized();q=p+d*l*.42*u;e=p+d*l*.78*u+w*l*.45;z=p+d*l*.92*u+w*l*1.05
                m=wh if (row==0 and i==6) or (row==1 and i==6) else None;clump((p-d*.012,q,e,z),.0215*(1-.06*row),.55,m,(.18,.5) if i%2==0 and not m else None,L*.95,prof=pf,sh=i%3==0)
        for row,(y,k) in enumerate(((.205,8),(.165,8),(.120,7),(.085,6))):   # sides and back
            for i in range(k):
                a=rad(196+148*i/(k-1));p=A(y,a,.004);n=V((cs(a),0,sn(a)));l=.074-.008*row;clump((p,p+n*.020+V((.006,.010-.012*row,0)),p+n*.036+V((.016,.006-.022*row-.010,0)),p+n*.044+V((.028,-l*.55,0))),.0200,.5,None,(.2,.5) if i%3==0 else None,L*.9,prof=pf)
        for x in(1,-1):clump((A(.176,rad(90-x*82),.004),A(.150,rad(90-x*84),.007),A(.116,rad(90-x*82),.006),A(.090,rad(90-x*79),.003)),.0100,.4,None,None,L*.8)
        # goggles pushed up on the forehead
        br=mat(s.name+'gb','D89A3E','7E4838',None);dk=mat(s.name+'gd','5A3428','2C1A28',None);gl=flat(s.name+'gg','3FB6D0');g2=flat(s.name+'g2','BFF4FF')
        shell(lambda a:.212,lambda a:.194,0,tau,.0125,dk,90,3,L*.9,True)
        for x in(1,-1):
            c=A(.203,rad(90-x*25),.004);d=(V((x*.30,.26,1))).normalized();X=V((0,1,0)).cross(d).normalized();Y=d.cross(X);k=36
            v=[tuple(c+d*h+(X*cs(tau*j/k)+Y*sn(tau*j/k))*q) for h,q in((0,.031),(.014,.033),(.021,.033),(.021,.026),(.016,.025)) for j in range(k)];add((v,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(4) for j in range(k)]),br,L*1.1)
            add(([tuple(c+d*.0165+(X*cs(tau*j/k)+Y*sn(tau*j/k))*.0255) for j in range(k)],[tuple(range(k))]),gl,0,False)
            for o_,w in((-.006,.0050),(.0055,.0022)):add(([tuple(c+d*.0172+X*(o_+a_*w+b_*.45)+Y*b_) for a_,b_ in((-1,-.018),(1,-.018),(1,.018),(-1,.018))],[(0,1,2,3)]),g2,0,False)
        add(sph(1,16,10,tuple(A(.203,rad(90),.013)),(.010,.006,.006)),br,L*.8)
    def do_HUSH(s,add,A,clump,shell,L,H,hi,GO,ink,r,nm,skn):
        import bmesh;dk=flat(s.name+'dk','0B1218');rub=mat(s.name+'rub','2B3138','12161E',None);met=mat(s.name+'met','8E9AA0','4A5468','FFFFFF');gl=flat(s.name+'gl','B6F25A',strength=1.15);gd=flat(s.name+'gd','5E9A3A')
        for x,y,l in((-.040,.232,.090),(-.020,.240,.082),(.030,.238,.070)):clump((V((x*.6,y+.010,.050)),V((x,y-.006,.092)),V((x*1.35,y-l*.6,.104)),V((x*1.5+.010,y-l,.098))),.0100,.45,mat(s.name+'hr%d'%(x*1e3),'2A2430','14101C',None),(.25,.55) if x==-.040 else None,L*.8)
        n=72;rows=((.0,.112),(.05,.120),(.16,.060),(.34,.0),(.54,-.070),(.74,-.130),(.90,-.158),(1,-.170));V_=[];I_=[]   # hood: peaked opening, deep folds, dropping onto the shoulders
        for q,(t,z) in enumerate(rows):
            for j in range(n):
                b=tau*j/n;sb,cb=sn(b),cs(b);up=max(0,sb);gx=(.082+.036*sn(math.pi*min(1,t*1.5+.08))**.8)*(1-max(0,(t-.56)/.44)**2.4*.96);gy=(.128+.026*sn(math.pi*min(1,t*1.4+.10)))*(1-max(0,(t-.56)/.44)**2.4*.96)
                pk=up**6*(.016*(1-t));x=gx*cb*(1-.12*up**3);y=.112+gy*(1.10 if sb>0 else 1)*sb+pk+.008*up-(.030*max(0,-sb))*(1-t)+.020*t*up;zz=z+(.022*up**2-.030*max(0,-sb)-.012*abs(cb)**4)*(1-t)**2+.005*sn(b*7+t*5)*t*(1-t)*4;V_.append((x,y,zz));I_.append((x*.95,.112+(y-.112)*.955,zz-.004))
        f=[(q*n+j,q*n+(j+1)%n,(q+1)*n+(j+1)%n,(q+1)*n+j) for q in range(len(rows)-1) for j in range(n)]
        def cc(a,b):return a
        o=add((V_,f),H,L*1.4);s.soft.add(o.name);b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);fc=max(b.faces,key=lambda e:e.calc_center_median().y)
        if fc.normal.y<0:bmesh.ops.reverse_faces(b,faces=b.faces)
        out_=True;b.to_mesh(o.data);b.free();o2=add((I_,[tuple(reversed(q)) for q in f[:n*4]]),dk,0,False)
        v=[];m=n   # stitched rim round the opening
        for j in range(m):
            p=V(V_[j]);d=V((p.x,p.y-.112,0)).normalized()
            for k in range(8):c=tau*k/8;v.append(tuple(p+d*.0075*cs(c)+V((0,0,.0075*sn(c)))))
        add((v,[(j*8+k,j*8+(k+1)%8,((j+1)%m)*8+(k+1)%8,((j+1)%m)*8+k) for j in range(m) for k in range(8)]),H,L)
        for q,(b0,b1,t0,t1) in enumerate(((60,80,.05,.7),(118,98,.05,.62),(20,38,.10,.72),(158,146,.08,.7))):   # crease lines
            pts=[]
            for i in range(9):
                t=t0+(t1-t0)*i/8;b=rad(b0+(b1-b0)*i/8);k=max(0,min(len(rows)-2,sum(t>=a for a,_ in rows)-1));u=(t-rows[k][0])/(rows[k+1][0]-rows[k][0]);j=int(b/tau*n)%n;pts.append(V(V_[k*n+j]).lerp(V(V_[(k+1)*n+j]),u))
            v=[];[v.extend((tuple(p+(p-V((0,.11,p.z))).normalized()*.0015+V((.0016*sn(math.pi*i/8),0,0))),tuple(p+(p-V((0,.11,p.z))).normalized()*.0015-V((.0016*sn(math.pi*i/8),0,0))))) for i,p in enumerate(pts)];add((v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)]),dk,0,False)
        # respirator
        top=lambda a:.084+.022*g_(math.degrees(a)-90,17)-.010*abs(math.degrees(a)-90)/70;bt=lambda a:-.012+.040*(abs(math.degrees(a)-90)/72)**2
        shell(top,bt,rad(14),rad(166),lambda t,a:.0045+.012*sn(math.pi*max(.03,min(.97,t)))*g_(math.degrees(a)-90,46),rub,60,18,L*1.3)
        def can(c,d,rad_,l,m,cap_,ln=L):   # cylinder along d
            d=V(d).normalized();x=d.orthogonal().normalized();y=d.cross(x);c=V(c);v=[];k=28;R_=[(0,.92),(.0,1),(l*.70,1),(l*.70,.90),(l*.80,.90),(l*.80,1.04),(l,1.04)];[v.append(tuple(c+d*h+(x*cs(tau*j/k)+y*sn(tau*j/k))*rad_*q)) for h,q in R_ for j in range(k)]
            add((v,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(R_)-1) for j in range(k)]+[tuple((len(R_)-1)*k+j for j in range(k))]),m,ln)
            for q,(rr,mm) in enumerate(((.80,cap_),(.52,rub),(.34,cap_))):add(([tuple(c+d*(l+.0008*(q+1))+(x*cs(tau*j/k)+y*sn(tau*j/k))*rad_*rr) for j in range(k)],[tuple(range(k))]),mm,0,False)
        for x in(1,-1):can(A(.030,rad(90-x*38),.006),(x*.80,-.30,.72),.0225,.036,met,gl)
        can(V((0,.030,.112)),(0,-.10,1),.0150,.014,met,gd)
        for x in(1,-1):
            for y0,y1 in((.078,.098),(.030,.066)):
                pts=[A(y0+(y1-y0)*i/6,rad(90-x*(56+30*i/6)),.0065) for i in range(7)];v=[];[v.extend((tuple(p+V((0,.0045,0))),tuple(p-V((0,.0045,0))))) for p in pts];add((v,[(2*i,2*i+1,2*i+3,2*i+2) if x<0 else (2*i+2,2*i+3,2*i+1,2*i) for i in range(6)]),dk,L*.4,False)
import bmesh
if __name__=='__main__':
    S.render.film_transparent=False;w=sys.argv[7];h=Person('P',w);S.render.image_settings.color_mode='RGB'
    try:S.world.color=(.2,.18,.4)
    except Exception:pass
    ns=[]
    for yaw in(22,-30,80):
        P_=stance(h,w,yaw);P_['headR']=(yaw,0,0);h.solve(P_);[setattr(p[3],'hide_render',True) for p in h.parts if p[3]];c=h.W@(h.B['head'].translation)+V((0,0,.120*h.hs));h.lines(.55);look(c+V((0,-3,.05)),c+V((0,0,-.02)),36*3/(.50*h.hs));S.render.resolution_x=S.render.resolution_y=H;S.render.filepath=f'{out}/{w}_{yaw}.png';bpy.ops.render.render(write_still=True)
