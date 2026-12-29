"""The supporting cast. Every person has their own height, build, head shape, skin, painted face, hair and clothes. Only the hero has a ball head."""
from human import *
import human
def F(skin,dark,light,line,**k):return dict(dict(skin=skin,dark=dark,light=light,line=line,blush='C8604F',blusha=36,iris=('2E1F1C','5E3B26','93683C'),brow=('2A1C22','43303A'),browk=.0056,lips=('B8615A','8F4146','D98C80'),lash=.0026,eye=(.0160,.0088)),**k)
B_IR=('26171A','4A2C20','7C5230')
CAST=dict(
 MAYA=dict(k=1.12,g=.80,hs=1.15,hair='pony',hc=('8A3F28','4C2032'),out='jacket',neck='scarf',nc=('D07A3E','7F3B4A'),coat=('4F7B5A','2C4A52'),trim=('EADFC8','A897A6'),pant=('5B4A5E','382F48'),shoe=('8A5340','4E3042'),
  face={**GIRL},tint='B08AA6',shade='A5707C'),
 BOSS=dict(k=1.36,g=1.26,hs=1.26,nl=.050,fw=1.10,fh=1.04,jaw=.16,belly=.14,hair='bald',hc=('2A1C22','15101A'),out='dungarees',neck='crew',coat=('D9793B','8E4350'),trim=('41567C','2A3558'),pant=('41567C','2A3558'),shoe=('6A4A38','3A2A34'),ear=1,
  face=F('5E3A2E','3C2229','7A4E3A','1E1016',nw=1.42,browk=.0090,brow=('1A1016','2C1C22'),arch=.35,eye=(.0150,.0072),lips=('8A4C48','5E2F34','AE6C62'),mw=1.18,lip=.0058,goat=('1E141A','3C2C34'),white='E8DCCB',iris=B_IR,hairsh=.30),tint='8C6E9C'),
 GRAN=dict(k=.95,g=.92,hs=1.16,nl=.070,fw=1.02,fh=.95,jaw=.05,belly=.10,hair='bun',hc=('EDE9EA','A9A0BA'),out='skirt',neck='shirt',nc=('F3EDE4','B4A8BC'),coat=('A98BC4','6A5490'),trim=('8A6BAA','55427C'),pant=('4B4668','312D4E'),shoe=('5B3A40','382432'),glasses='B8863A',stoop=9,
  face=F('F1CDBA','C78E88','FBE2D2','7A4650',lines=1,blush='E88078',blusha=75,brow=('BDB4BE','DAD4DA'),browk=.0040,iris=('3A5674','6C93B4','A9C8DC'),eye=(.0150,.0076),lips=('C9797A','A4565E','E2A29C'),nw=1.08,mw=.90,lip=.0030),tint='B99ABC'),
 AMIRA=dict(k=1.10,g=.84,hs=1.15,fw=.97,hair='hijab',hc=('2F8C8E','1C5268'),out='dress',neck='none',coat=('6B3550','412440'),trim=('D8A24A','8E5A4C'),pant=('6B3550','412440'),shoe=('2F2834','1E1826'),
  face=F('CF9870','9A5F55','E4B68E','4A2430',girl=1,shadow='8E5A6E',lash=.0034,browk=.0068,brow=('24161A','3A262A'),arch=1.4,eye=(.0178,.0100),iris=('4A2E18','8A5A2C','C8924A'),lips=('B24A54','8A3040','D67E80'),lip=.0050,nw=.95),tint='A887A8'),
 KENJI=dict(k=.80,g=.92,hs=1.16,nl=.062,fw=1.12,fh=.88,jaw=-.02,nose=.42,hair='bowl',hc=('2A2430','17131F'),out='shorts',neck='crew',coat=('F0EBDD','A9A2B8'),stripe='D0483E',trim=('D0483E','843047'),pant=('4C7A9E','2F4A72'),shoe=('E8B53C','A66A3C'),
  face=F('F2CDA4','C98F7C','FBE0BE','5E3436',mono=1,tilt=.10,es=.037,ir=.0100,eye=(.0190,.0128),browk=.0048,arch=.7,plaster=1,blush='EE7E68',blusha=80,lips=('D27E70','AE5A58','ECA898'),mw=.82,lip=.0030,nw=.92,hairsh=.176),tint='B793AE'),
 MEI=dict(k=1.26,g=.78,hs=1.14,nl=.088,fw=.93,fh=1.05,jaw=-.10,hair='long',hc=('241F33','120F1E'),out='coat',neck='shirt',nc=('F1EDEC','ACA5BE'),coat=('B23A44','6A2342'),trim=('8E2A3A','521C38'),pant=('26222F','17141F'),shoe=('201A26','120E18'),
  face=F('EBC2A0','BC8478','F8DCC0','4C2830',girl=1,mono=1,tilt=.24,eye=(.0178,.0080),lash=.0036,browk=.0040,arch=.8,brow=('241C26','3A2E38'),iris=('241A1E','4A342C','7A5A44'),lips=('B8303E','8C1F34','DC6A6A'),lip=.0044,nw=.88,mole=(-.026,.040),shadow='A65A68',blusha=20),tint='AE8CAE'),
 JONAH=dict(k=1.20,g=.98,hs=1.13,fw=1.02,jaw=.08,hair='dreads',hc=('3A261E','20141A'),out='hoodie',neck='hood',nc=('E58CA0','96507A'),coat=('E58CA0','96507A'),trim=('C86C86','7E4068'),pant=('6E7F5A','40504E'),shoe=('EDE7DE','A79FB6'),band='4FB0A8',
  face=F('8E5A3E','613644','A9734F','2E151C',nw=1.24,browk=.0078,arch=.9,eye=(.0168,.0086),lips=('A2605A','74403F','C48478'),lip=.0054,mw=1.08,vit=((.036,.050,.017),(.050,.118,.020),(-.004,.012,.014),(-.060,.176,.018)),vitc='EBC3A4',stub='2A181C',white='EEE2D6'),tint='9A7CA2'),
 LARS=dict(k=1.32,g=.78,hs=1.17,nl=.080,fw=.90,fh=1.10,jaw=-.04,hair='mohawk',hc=('F0D58A','B58A6C'),out='vest',neck='crew',coat=('2E2C3C','1B1928'),trim=('8A8FA6','555878'),pant=('7A8AA8','4A5478'),shoe=('3A2E3C','221A28'),ear=2,
  face=F('F6DACB','CF9C9C','FFF0E4','7C4850',tilt=-.10,eye=(.0155,.0078),browk=.0050,arch=.5,brow=('B98F55','DCB878'),iris=('3A5E78','7FB4CC','C4E2EA'),lips=('C98682','A5626A','E4AEA4'),mw=1.05,lip=.0028,nw=.86,freckles='D09A84',blush='EC8C80',blusha=60,stub='B08A66'),tint='B79AC0'),
 OMAR=dict(k=1.02,g=1.24,hs=1.20,nl=.060,fw=1.10,fh=.94,jaw=.20,belly=.34,hair='flatcap',hc=('2C2228','17111A'),capc=('6E6450','41394A'),out='sweater',neck='roll',nc=('E6D8B8','A3929C'),coat=('E6D8B8','A3929C'),stripe='3E5C8A',trim=('3E5C8A','283C66'),pant=('7A5A42','4A3440'),shoe=('4A3430','2A1E28'),
  face=F('C4875E','905248','DAA478','46202A',nw=1.36,nose=1,browk=.0100,arch=.4,brow=('241A1E','3E3034'),eye=(.0142,.0074),blush='D65E4C',blusha=80,lips=('B0605A','843F44','CC8478'),mw=.95,stub='4A2E34',lines=0,iris=B_IR,hairsh=.196),mous=1,tint='A4829E'),
 ZURI=dict(k=1.04,g=.82,hs=1.14,fw=1.0,fh=.98,hair='afro',hc=('33201E','1C1218'),out='varsity',neck='roll',nc=('2F4F9A','20306A'),coat=('2F4F9A','20306A'),sleeve=('F2EBDC','ACA2B6'),trim=('F0B93A','A66A3E'),pant=('B9536B','713254'),shoe=('F0B93A','A66A3E'),ear=3,
  face=F('7A4A33','52303A','96603F','26121A',girl=1,nw=1.20,eye=(.0180,.0108),lash=.0032,browk=.0060,arch=1.3,brow=('1E1418','34242A'),iris=B_IR,lips=('9E4C52','6E2F3A','C67A74'),lip=.0060,shadow='B8763C',blush='C0503C',blusha=50),tint='967AA2'),
 TOMAS=dict(k=1.20,g=1.02,hs=1.17,hair='swept',hc=('A19DA8','65607A'),out='coat',neck='scarf',nc=('8C3B38','552338'),coat=('5E4A48','37293A'),trim=('B08A5C','6F4E4E'),pant=('4A4C5C','2C2D42'),shoe=('3A3038','221B2A'),
  face={**MAN},tint='A38AAE',shade='6B4250'),
)
def darker(h,t):return ''.join('%02X'%int(int(h[i:i+2],16)*int(t[i:i+2],16)/255) for i in(0,2,4))
SHP={}
_h0=human.hpt
def hpt(y,a,off=0,beard=0):
    n=SHP.get('nose',1);p=_h0(y,a,off,beard);c,s=math.cos(a),math.sin(a)
    if s>0 and not off:p.z+=bump(p.x/SHP.get('nw',1)**.6,y)*n-bump(p.x,y)
    j=SHP.get('jaw',0)
    if j and y<.10:p.x*=1+j*min(1,(.10-y)/.06)
    return p
def stripes(m,c1,c2,fr,ph=0):   # knitted bands: the second colour is a tint of the first, so light and shade still work
    t=m.node_tree;n=t.nodes;L=t.links.new;e=[k for k in n if k.type=='EMISSION'][0];src=e.inputs[0].links[0].from_socket
    c=n.new('ShaderNodeTexCoord');x=n.new('ShaderNodeSeparateXYZ');L(c.outputs['Object'],x.inputs[0]);a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';L(x.outputs[1],a.inputs[0]);a.inputs[1].default_value=fr;a.inputs[2].default_value=ph+50
    q=n.new('ShaderNodeMath');q.operation='FRACT';L(a.outputs[0],q.inputs[0]);g=n.new('ShaderNodeMath');g.operation='GREATER_THAN';L(q.outputs[0],g.inputs[0]);g.inputs[1].default_value=.56
    r=[b/max(a_,.004) for a_,b in zip(lin(c1),lin(c2))][:3];v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY';L(src,v.inputs[0]);v.inputs[1].default_value=r
    mx=n.new('ShaderNodeMix');mx.data_type='VECTOR';L(g.outputs[0],mx.inputs[0]);L(src,mx.inputs[4]);L(v.outputs[0],mx.inputs[5]);L(mx.outputs[1],e.inputs[0]);return m
class Side(Hero):
    face_=Human.face_;place_at=Human.place_at
    def __init__(s,name,who):
        C_=CAST[who];s.C=C_;s.kind=who;FC=C_['face'];sk=(FC['skin'],C_.get('shade') or darker(FC['skin'],C_['tint']))
        LOOK[who]=dict(skin=sk,coat=C_['coat'],trim=C_['trim'],pant=C_['pant'],shoe=C_['shoe'],sole=C_.get('sole',('EADFC8','A897A6')),scarf=C_.get('nc',C_['coat']),hair=C_['hc'],head='none')
        super().__init__(name,who);SHP.clear();SHP.update(jaw=C_.get('jaw',0),nose=C_.get('nose',1),nw=FC.get('nw',1))
        k=s.k=C_['k'];g0=C_['g'];M=s.M;hs=C_['hs'];hk=hs/k;fw,fh=C_.get('fw',1),C_.get('fh',1);s.NL=C_.get('nl',.086);s.SY=.245-.030*max(0,g0-.75)/.55;L=LN*.62;O=C_['out'];r=random.Random(sum(map(ord,who)))
        by={}
        for p in s.parts:by.setdefault(p[1],[]).append(p)
        kill=[p for p in by['head']]+[by['neck'][1]]
        def drop(b,*i):kill.extend(by[b][j] for j in i)
        zipp=O in('jacket','vest','varsity','skirt')
        if not zipp:drop('chest',2)
        if O not in('jacket','varsity','coat','vest'):drop('chest',3,6)
        if O in('dress','dungarees','coat'):drop('chest',1)
        for q in('.L','.R'):
            if O!='jacket':drop('arm'+q,1)
            if O in('dungarees','shorts','vest'):
                drop('fore'+q,1,2,3);by['fore'+q][0][0].data.materials[0]=M['skin']
                if O=='vest':drop('arm'+q,2,3);by['arm'+q][0][0].data.materials[0]=M['skin']
            if O=='shorts':drop('shin'+q,1,2);by['shin'+q][0][0].data.materials[0]=M['skin']
        for p in kill:
            bpy.data.objects.remove(p[0]);p[3] and bpy.data.objects.remove(p[3])
        s.parts=[p for p in s.parts if p not in kill]
        for q in('coat','trim','pant','scarf','shoe'):texture(M[q],scale=11,lo=.91,hi=1.05)
        texture(M['skin'],scale=16,lo=.93,hi=1.04);nm=texture(mat(name+'nk',sk[1],sk[1],None),scale=14)
        if 'stripe' in C_:stripes(M['coat'],C_['coat'][0],C_['stripe'],14 if O=='sweater' else 17)
        if 'sleeve' in C_:
            sl=texture(mat(name+'slv',*C_['sleeve'],None),scale=11,lo=.91,hi=1.05)
            for q in('.L','.R'):
                for b in('arm','fore'):by[b+q][0][0].data.materials[0]=sl
        by['neck'][0][0].data.materials[0]=nm;bel=C_.get('belly',0)
        bare=O in('dungarees','shorts','vest')
        for p in s.parts:
            b=p[1];g=g0*(.92 if b[:4] in('neck','ches','hips') else .94)
            if b[:4]=='neck':g=.62+.38*g
            if b[:4] in('ches','hips','arm.','fore','thig','shin','neck'):
                for q in p[0].data.vertices:
                    w=g;yy=q.co.y
                    if b=='chest':w*=1+bel*math.exp(-((yy+.02)/.12)**2)
                    if b=='hips':w*=1+bel*max(0,min(1,(yy+.06)/.12))
                    z=w*(1+.7*bel*math.exp(-((yy+.0)/.12)**2) if b=='chest' and q.co.z>0 else 1)
                    if bare and b[:4]=='fore':w=z=g*(.74-.10*max(0,min(1,yy/.2)))
                    if O=='vest' and b[:4]=='arm.':w=z=g*.80
                    if O=='shorts' and b[:4]=='shin':w=z=g*.74
                    q.co.x*=w;q.co.z*=z
            elif b[:4]=='hand':
                hh=.90 if g0<1.2 else 1.04
                for q in p[0].data.vertices:q.co*=hh
                p[2]=Matrix.Translation(p[2].translation*(hh-1))@p[2]
        s.G=g0*.92;gg=g0*.92
        # ------------ clothes that change the outline
        ad=lambda b,geo,m,line=L*1.15,sh=True:s.add(b,geo,m,line=line,sh=sh)
        def tube(b,rows,m,ln=L*1.15):return ad(b,loft(smooth([(y,rx*gg,rz*gg,c) for y,rx,rz,c in rows],12),36),m,ln)
        def on2(x,y,d=.013):rx,rz=front(y);return (x*gg,y,rz*gg*math.sqrt(max(0,1-(x/rx)**2))+d)
        if O=='coat':
            for x in(1,-1):   # two open front panels: a long coat over the legs
                v,f=[],[]
                for i in range(13):
                    y=.115-.50*i/12;w=1.13+.26*(i/12)
                    for j in range(15):a=rad(84-j/14*176);v.append((x*.160*gg*w*math.cos(a)+x*.004,y,.128*gg*w*math.sin(a)*(1.05)))
                f=[(i*15+j,i*15+j+1,(i+1)*15+j+1,(i+1)*15+j) for i in range(12) for j in range(14)];f=f if x>0 else [tuple(reversed(q)) for q in f];o=ad('hips',(v,f),M['coat'])
                ad('chest',([on2(x*.004,.02),on2(x*.030,.09),on2(x*.075,.165),on2(x*.092,.205),on2(x*.066,.235),on2(x*.050,.275),on2(x*.020,.19),on2(x*.004,.10)],[(0,1,7),(1,2,6,7),(2,3,4,6),(4,5,6)] if x>0 else [(7,1,0),(7,6,2,1),(6,4,3,2),(6,5,4)]),M['trim'],L*.9,False)
            for y in(-.005,-.065):
                for x in(1,-1):ad('chest',sph(.011,12,8,on2(x*.040,y,.004),(1,1,.5)),M['trim'],L*.5,False)
        if O in('skirt','dress'):
            n_=.56 if O=='dress' else .46;w=1.42 if O=='dress' else 1.36
            v,f=[],[]
            for i in range(15):
                q=i/14;y=.10-(n_+.10)*q
                for j in range(56):a=2*math.pi*j/56;p_=1+(.055*q)*math.cos(a*9);w_=(1+(w-1)*q)*p_;v.append((.158*gg*w_*math.cos(a),y,.124*gg*w_*1.04*math.sin(a)))
            f=[(i*56+j,i*56+(j+1)%56,(i+1)*56+(j+1)%56,(i+1)*56+j) for i in range(14) for j in range(56)];ad('hips',(v,f),M['pant'])
            if O=='dress':tube('chest',[(-.075,.168,.128,0),(-.06,.172,.132,0),(-.035,.168,.128,0),(-.02,.160,.120,0)],M['trim'])
        if O=='dungarees':
            E_=lambda y:math.exp(-((y+.02)/.12)**2);on=lambda x,y,d=.016:(x*gg*(1+bel*E_(y)),y,front(y)[1]*gg*(1+bel*E_(y))*(1+.7*bel*math.exp(-(y/.12)**2))*math.sqrt(max(0,1-(x/front(y)[0])**2))+d)
            v=[on(-.082+.164*i/8,-.09+.24*j/8) for j in range(9) for i in range(9)];ad('chest',(v,[(j*9+i,j*9+i+1,(j+1)*9+i+1,(j+1)*9+i) for j in range(8) for i in range(8)]),M['trim'],L)
            v=[on(-.040+.080*i/4,.035+.07*j/3,.022) for j in range(4) for i in range(5)];ad('chest',(v,[(j*5+i,j*5+i+1,(j+1)*5+i+1,(j+1)*5+i) for j in range(3) for i in range(4)]),M['trim'],L*.8,False)
            for x in(1,-1):
                v=[]
                for i in range(9):y=.14+.155*i/8;c=on(x*(.070+.018*i/8),min(y,.29),.014);v+=[(c[0]-.017,y,c[2]),(c[0]+.017,y,c[2])]
                ad('chest',(v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)]),M['trim'],L,False);ad('chest',sph(.012,12,8,on(x*.070,.135,.022),(1,1,.5)),flat(name+'bt','E8C460'),L*.6,False)
        if O=='vest':
            for y,w in((-.06,1.10),(.02,1.12),(.10,1.14),(.18,1.20),(.25,1.10)):tube('chest',[(y-.044,.150*w,.112*w,0),(y-.02,.166*w,.128*w,0),(y+.02,.166*w,.128*w,0),(y+.044,.150*w,.112*w,0)],M['coat'])
        if O=='hoodie':
            for x in(1,-1):ad('chest',limb(.10,.0048,.0062,1,8,3),flat(name+'str','F6ECE4'),L*.4,False);s.parts[-1][2]=Matrix.Translation((x*.030,.255,.118*gg))@Matrix.Rotation(rad(180),4,'Z')
            ad('chest',([(-.085*gg,-.055,.126*gg),(.085*gg,-.055,.126*gg),(.105*gg,.005,.118*gg),(.055*gg,.075,.126*gg),(-.055*gg,.075,.126*gg),(-.105*gg,.005,.118*gg)],[(0,1,2,3,4,5)]),M['trim'],L*.9,False)
            v,f=sph(1,28,14,(0,.262,-.115*gg),(.150*gg,.075,.080));ad('chest',(v,f),M['coat'])
        if O=='varsity':ad('chest',([(.040,.10,.128*gg),(.072,.10,.122*gg),(.072,.155,.124*gg),(.056,.175,.120*gg),(.040,.155,.128*gg)],[(0,1,2,3,4)]),M['trim'],L*.6,False)
        # ------------ necklines
        nk=C_['neck'];ringm=dict(scarf=(.082,.040,.044,.020),crew=(.062,.013,.013,-.016),roll=(.060,.019,.030,.004),hood=(.092,.034,.034,.004),shirt=None,none=None)[nk]
        if ringm:
            R0,ra,rb,y0=ringm;u=.7+.3*g0;v,f=[],[]
            for i in range(40):
                for j in range(12):a=2*math.pi*i/40;b=2*math.pi*j/12;q=(R0+ra*math.cos(b))*u;v.append((q*math.cos(a)*1.05,y0+rb*math.sin(b)+(.010*math.sin(3*a) if nk=='scarf' else 0)-(.028*max(0,math.sin(a)) if nk in('hood','crew') else 0),q*math.sin(a)));f.append((i*12+j,i*12+(j+1)%12,((i+1)%40)*12+(j+1)%12,((i+1)%40)*12+j))
            ad('neck',(v,f),M['trim'] if nk=='crew' else M['scarf'],LN)
        if nk=='shirt':
            sn0=math.sin
            for x in(1,-1):
                u=.7+.3*g0;v=[];a0=[rad(90-x*q) for q in(6,30,60,95,130,170)]
                for i,a in enumerate(a0):q=.060*u;v+=[(q*math.cos(a),.034,q*math.sin(a)),((q+.040)*math.cos(a)*1.12,-.018-(.034 if i==0 else .020 if i==1 else 0),(q+.040)*math.sin(a)*1.12+(.016 if sn0(a)>.3 else 0))]
                f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(5)];ad('neck',(v,f if x>0 else [tuple(reversed(q)) for q in f]),M['scarf'],L,False)
        # ------------ head
        HM=texture(M['hair'],(1,.10,1),scale=62,lo=.72,hi=1.34,th=(.36,.66),fine=.05) if C_['hair'] not in('hijab','afro') else texture(M['hair'],scale=20,lo=.84,hi=1.12)
        SM,s.tex=skinmat(name+'face',C_['tint']);s.paint=Paint(FC,seed=len(who)+ord(who[0]));s.cache={};s.hs=hs
        def add(geo,m,line=L,sh=True):return s.add('head',([(x*hk*fw,y*hk*fh,z*hk) for x,y,z in geo[0]],geo[1]),m,line=line,sh=sh)
        U=112;v=[];uv=[];be='beard' in FC
        for y,*_ in HP:
            for j in range(U):a=2*math.pi*j/U;p=hpt(y,a,0,be);v.append(tuple(p));x0=p.x/(1+(SHP['jaw']*min(1,(.10-y)/.06) if y<.10 else 0));uv.append(((x0+.1)/.2,(y+.02)/.30) if p.z>-.035 else (.5,.93 if not be else .7))
        n=len(HP);f=[(i*U+j,(i+1)*U+j,(i+1)*U+(j+1)%U,i*U+(j+1)%U) for i in range(n-1) for j in range(U)]+[tuple(range(U)),tuple((n-1)*U+j for j in reversed(range(U)))]
        o=add((v,f),SM,L*1.25);l=o.data.uv_layers.new(name='UV');[setattr(l.data[i],'uv',uv[lp.vertex_index]) for i,lp in enumerate(o.data.loops)]
        H=C_['hair'];GO=flat(name+'gold','F2C14E')
        if H!='hijab':
            for x in(1,-1):
                add(sph(1,18,12,(x*.084,.116,-.012),(.010,.030,.019)),M['skin']);c=[V((x*(.0955-.0010*abs(i-5)),.116+.021*math.sin(-1.9+i*.42),-.012+.013*math.cos(-1.9+i*.42))) for i in range(11)];add(([tuple(p+V((0,.0011*e,.0011*e))) for p in c for e in(1,-1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(10)]),nm,0,False)
                er=C_.get('ear')
                if er==3:t=[(x*.090+.0025*math.cos(b),.062+(.022+.0025*math.sin(b))*math.cos(a),-.010+(.022+.0025*math.sin(b))*math.sin(a)) for a in[i/24*math.tau for i in range(24)] for b in[j/6*math.tau for j in range(6)]];add((t,[(i*6+j,((i+1)%24)*6+j,((i+1)%24)*6+(j+1)%6,i*6+(j+1)%6) for i in range(24) for j in range(6)]),GO,L*.4)
                elif er:[add(sph(.0045,10,6,(x*.094,.088+.018*q,-.008-.012*q)),GO,L*.4) for q in range(er if x<0 else 1)]
        def cap(hl,off,m,extra=None,ln=L):
            v=[];U=80;R_=18
            for j in range(U):
                a=2*math.pi*j/U;y0=hl(a)
                for i in range(R_+1):y=.268-(.268-y0)*(i/R_)**1.6;q=hpt(y,a,off)+V((0,off*.9*(1-i/R_),0));q=extra(q,a,i/R_) if extra else q;v.append(tuple(q) if i else (0,.268+off*1.05+(extra(V((0,0,0)),a,0).y if extra else 0),-.004))
            return add((v,[(j*(R_+1)+i,((j+1)%U)*(R_+1)+i,((j+1)%U)*(R_+1)+i+1,j*(R_+1)+i+1) for j in range(U) for i in range(R_)]),m,ln)
        def lock(p,d,rd,l,b,fl=.45,m=None):return tip(add(spike(p,d,rd,l,b,fl),m or HM))
        sn=math.sin;cs=math.cos;side=lambda a,f_=.205,b_=.045:f_+.012*cs(a) if sn(a)>.25 else (f_-(.25-sn(a))*1.5*(f_/.205)**4 if sn(a)>.14 else b_+.075*max(0,min(1,(sn(a)+.45)/.59))**2)
        short=lambda a,f_=.222:f_+.006*cs(3*a) if sn(a)>.35 else (f_-(.35-sn(a))*.24 if sn(a)>0 else .055+.05*max(0,1+sn(a)*4))
        if H=='pony':
            cap(side,.013,HM);P0=V((-.030,.262,.050))
            for dx,l,rd,b in((.16,.112,.026,(.012,-.050,.016)),(.42,.122,.027,(.014,-.052,.014)),(.75,.128,.027,(.010,-.060,.004)),(1.15,.135,.026,(.0,-.075,-.012))):lock(P0+V((.012*dx,0,.004)),V((dx,-.52,.52)).normalized(),rd,l,b)
            for dx,l,b in((-.55,.100,(-.004,-.05,.0)),(-.95,.105,(.0,-.07,-.018))):lock(P0,V((dx,-.55,.38)).normalized(),.026,l,b)
            for x in(1,-1):lock(V((x*.079,.215,.036)),(x*.13,-1,.10),.021,.185,(x*.006,0,-.012),.6);lock(V((x*.087,.165,.008)),(x*.06,-1,0),.014,.105,(x*.010,0,-.01),.6)
            for i in range(9):a=rad(202+136*i/8);lock(hpt(.066,a,.010),(cs(a)*.10,-1,sn(a)*.12),.022,r.uniform(.045,.075),(0,0,.012),.5)
            for i in range(7):lock(V((r.uniform(-.015,.015),.225,-.118)),(r.uniform(-.22,.22),-.10+r.uniform(-.1,.2),-.75),.036,r.uniform(.22,.31),(r.uniform(-.03,.05),-.20,.13),.8)
            add(sph(1,18,10,(0,.222,-.120),(.026,.026,.016)),M['scarf']);add(sph(1,16,8,(.066,.214,.064),(.017,.0055,.006)),GO)
        elif H=='swept':
            cap(short,.008,HM)
            for i in range(20):a=rad(20+140*(i%10)/9+r.uniform(-4,4));y=.225 if i<10 else .250;lock(hpt(y,a,.002),V((cs(a)*.35,.62 if i<10 else .30,-.55)),.021,r.uniform(.062,.090),(0,-.028,-.03),.5)
            for i in range(15 if 'beard' in FC else 0):a=rad(12+156*i/14);p=hpt(.012+.022*abs(i-7)/7,a,.0,1);lock(p-V((0,-.004,.006)),V((cs(a)*.35,-1,sn(a)*.30)),.017,r.uniform(.034,.052)*(1.25-abs(i-7)/12),(0,-.004,-.006),.7)
        elif H=='bald':cap(lambda a:short(a,.224),.0012,texture(mat(name+'fade',darker(FC['skin'],'9C8C92'),darker(sk[1],'8C8292'),None),scale=90,lo=.86,hi=1.14),None,0)
        elif H=='bun':
            cap(lambda a:side(a,.212),.012,HM);add(sph(1,28,18,(0,.292,-.052),(.050,.044,.050)),HM)
            for i in range(9):a=i/9*math.tau;lock(V((.030*cs(a),.292+.026*sn(a),-.010-.04*abs(cs(a)))),V((-sn(a),cs(a),.25)),.013,.050,(-.02*cs(a),-.02*sn(a),0),.6)
            for x in(1,-1):lock(V((x*.074,.212,.040)),(x*.20,-1,.0),.014,.105,(x*.014,0,-.012),.6);[lock(V((x*(.01+.02*i),.250-.006*i,.064-.012*i)),(x*(.55+.2*i),-.28,-.10),.022,.085,(x*.004,-.040,-.05),.4) for i in range(3)]
        elif H=='hijab':
            sc_=M['hair'];cap(lambda a:max(-.004,.206-.175*abs(cs(a))**2.6) if sn(a)>0 else -.004,.024,sc_)
            v,f=[],[]    # cloth framing the face, falling to the chest
            for i in range(64):
                a=i/64*math.tau;ex,ey_=.080*cs(a),.106+.103*sn(a);z=.074-.044*abs(cs(a))**2.2-.014*max(0,sn(a))**2
                for j in range(10):b=j/10*math.tau;rr=.0135;v.append((ex+cs(a)*rr*cs(b),ey_+sn(a)*rr*cs(b),z+rr*1.1*sn(b)));f.append((i*10+j,((i+1)%64)*10+j,((i+1)%64)*10+(j+1)%10,i*10+(j+1)%10))
            add((v,f),sc_);v,f=[],[]
            for i,(y,rx,rz,cz) in enumerate(smooth([(.050,.090,.092,-.012),(.010,.086,.086,-.006),(-.030,.098,.092,0),(-.075,.140,.112,.002),(-.110,.150,.120,.004)],12)):
                for j in range(48):a=j/48*math.tau;w=1+.03*sn(a*5+i*.5)*(i/12);v.append((rx*w*cs(a),y-.055*max(0,sn(a))*(i/12)**2,cz+rz*w*sn(a)))
            f=[(i*48+j,i*48+(j+1)%48,(i+1)*48+(j+1)%48,(i+1)*48+j) for i in range(12) for j in range(48)];add((v,f),sc_)
            fl=flat(name+'fl',C_['hc'][1])
            for q in range(3):add(([(x_*(.052+.016*q)*1.0,-.004-.021*q-.020*(1-x_**2),.088+.008*q+.012*(1-x_**2)+w) if 0 else ((.052+.016*q)*x_,-.012-.022*q-.022*(1-x_*x_)+w,(.104+.010*q)*math.sqrt(max(0,1-(x_*.55)**2))) for x_ in[-1+2*i/12 for i in range(13)] for w in(.0013,-.0013)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(12)]),fl,0,False)
        elif H=='bowl':
            cap(lambda a:.176+.004*cs(9*a) if sn(a)>.05 else (.120 if sn(a)>-.2 else .075),.019,HM,None)
            for i in range(9):a=rad(28+124*i/8);lock(hpt(.215,a,.014),V((cs(a)*.25,-1,sn(a)*.22)),.023,.060,(0,0,-.006),.4)
            lock(V((.004,.278,-.02)),(.3,1,-.2),.012,.050,(.03,-.01,0),.6)
        elif H=='long':
            cap(lambda a:side(a,.226),.014,HM);v,f=[],[]
            for i in range(17):    # one smooth sheet of hair down the back
                q=i/16;y=.20-.42*q
                for j in range(33):a=rad(172+196*j/32);w=1+.02*sn(j*1.7);p=hpt(max(.03,y),a,.020);e=min(1,q*1.6);v.append((p.x*(1-.0*e)*w+cs(a)*.012*e,y+.010*sn(j*2.1)*(q>.95),p.z*(1-.35*e)*w-.055*e*0-.030*e))
            f=[(i*33+j,i*33+j+1,(i+1)*33+j+1,(i+1)*33+j) for i in range(16) for j in range(32)];add((v,f),HM)
            for x in(1,-1):
                for q,(dx,l,rd) in enumerate(((.74,.130,.028),(1.0,.135,.030))):lock(V((x*.004,.272-.004*q,.040-.02*q)),V((x*dx,-.42,.34-.25*q)),rd,l,(-x*.022,-.075,-.040),.45)
                lock(V((x*.074,.222,.030)),(x*.10,-1,.08),.027,.350,(x*.004,0,.012),.5);lock(V((x*.088,.165,-.004)),(x*.08,-1,.04),.026,.330,(x*.002,0,.016),.5)
        elif H=='dreads':
            cap(lambda a:side(a,.220),.012,HM);bd=flat(name+'bd',C_['band'])
            for i in range(30):
                a=rad(-28+236*(i%15)/14+180+r.uniform(-3,3));y=.215 if i<15 else .250;p=hpt(y,a,.010);n_=9;v,f=[],[];ln_=r.uniform(.20,.30);wob=r.uniform(0,6)
                for q in range(n_*2+1):
                    t_=q/(n_*2);c=p+V((cs(a)*(.030*math.sin(min(1,t_*2.2)*1.57)+.012*t_),-ln_*t_**1.15+.012*math.sin(t_*3),sn(a)*(.030*math.sin(min(1,t_*2.2)*1.57))))+V((.005*sn(t_*7+wob),0,.005*cs(t_*6+wob)));rr=(.0098+.0016*(q%2))*(1 if 0<q<n_*2 else .4)
                    for j in range(8):b=j/8*math.tau;v.append((c.x+rr*cs(b),c.y,c.z+rr*sn(b)))
                f=[(q*8+j,q*8+(j+1)%8,(q+1)*8+(j+1)%8,(q+1)*8+j) for q in range(n_*2) for j in range(8)];add((v,f),HM,L*.7);r.random()<.25 and add(sph(.0125,10,6,tuple(p+V((cs(a)*.036,-ln_*.62,sn(a)*.034)))),GO,L*.5)
            v=[tuple(hpt(.205+q*.026-.010*(1-sn(a))*1,a,.018+.004*(q==.5))) for a in[i/60*math.tau for i in range(60)] for q in(0,.5,1)];add((v,[(i*3+j,i*3+j+1,((i+1)%60)*3+j+1,((i+1)%60)*3+j) for i in range(60) for j in range(2)]),texture(mat(name+'bnd',C_['band'],'2C6478',None),scale=14))
        elif H=='mohawk':
            cap(lambda a:short(a,.226),.0014,texture(mat(name+'fade',darker(FC['skin'],'D8C49C'),darker(sk[1],'C0AC94'),None),scale=90,lo=.92,hi=1.08),None,0);pk=texture(mat(name+'pk','E85A9A','8E3478',None),scale=20)
            for i in range(54):   # upright crest from the forehead to the nape, tips dyed pink
                q=(i//3)/17;an=rad(62+150*q);z=.082*cs(an)-.012;y=.150+.128*sn(an);x=(i%3-1)*.012+r.uniform(-.004,.004);d=V((x*4+r.uniform(-.12,.12),sn(an)+.25,cs(an)*.9-.10+r.uniform(-.10,.10)));l=(.120-.05*q)*r.uniform(.85,1.12);b=(0,.0,-.030);p=V((x,y-.012,z))
                lock(p,d,.017,l,b,1.0);dn=d.normalized();lock(p+dn*l*.52+V(b)*.27,(dn*l+V(b)*1.0)/l,.0125,l*.56,(0,0,-.012),1.0,pk)
        elif H=='flatcap':
            cap(lambda a:short(a,.215),.007,HM);cm=texture(mat(name+'cap',*C_['capc'],None),scale=26,lo=.80,hi=1.12,fine=.08)
            v,f=sph(1,40,18,(0,.236,.000),(.106,.050,.126));v=[(x,y+.020*(1-z/.13)*.5-(.012 if z>.06 else 0),z) for x,y,z in v];add((v,f),cm)
            v=[(.078*cs(a)*(.62+.38*q),.226-.018*q-.012*abs(cs(a))**2*q,.070+(.072*q)*sn(a)**.6) for a in[rad(6+168*i/20) for i in range(21)] for q in(0,.5,1)];add((v,[(i*3+j,i*3+j+1,(i+1)*3+j+1,(i+1)*3+j) for i in range(20) for j in range(2)]),cm);add(sph(.009,12,8,(0,.292,-.01),(1,.6,1)),cm)
        elif H=='afro':
            cap(lambda a:.202+.006*cs(5*a) if sn(a)>.30 else (.202-(.30-sn(a))*.36 if sn(a)>-.1 else .058),.028,HM,None)
            for i in range(170):   # tight curls packed over a ball
                y=1-2*(i+.5)/170;a=i*2.39996;q=math.sqrt(1-y*y);n_=V((q*cs(a),y,q*sn(a)));p=V((0,.196,-.030))+V((n_.x*.142,n_.y*.128,n_.z*.128))
                if p.z>.030 and p.y<.212+.16*max(0,p.z-.05):continue
                if p.y<.070:continue
                add(sph(1,12,8,tuple(p),(r.uniform(.026,.034),)*3),HM,L*.9,i%3==0)
        if C_.get('mous'):
            for x in(1,-1):[lock(V((x*(.002+.006*i),.0735-.001*i,.094-.002*i)),V((x*.95,-.42+.10*i,.12)),.0100,.034+.002*i,(x*.004,.004,-.010),.55) for i in range(3)]
        if 'glasses' in C_:
            gm=flat(name+'gl',C_['glasses']);es=FC.get('es',.034)
            for x in(1,-1):
                c=V((x*es,.126,.1055));add(([(c.x+(.0235+.0016*cs(b))*cs(a),c.y+(.0215+.0016*cs(b))*sn(a),c.z-.010*abs(cs(a))*(1 if cs(a)*x>0 else 0)+.0016*sn(b)) for a in[i/36*math.tau for i in range(36)] for b in[j/6*math.tau for j in range(6)]],[(i*6+j,((i+1)%36)*6+j,((i+1)%36)*6+(j+1)%6,i*6+(j+1)%6) for i in range(36) for j in range(6)]),gm,L*.35,False)
                add(([(x*(es+.0235),.130,.0955),(x*(es+.0235),.127,.0955),(x*.094,.122,-.010),(x*.094,.125,-.010)],[(0,1,2,3)]),gm,L*.3,False)
            add(([(-.0115,.131,.1065),(.0115,.131,.1065),(.0115,.128,.1065),(-.0115,.128,.1065)],[(0,1,2,3)]),gm,L*.3,False)
        s.face_({});s.gest('relax','relax')
