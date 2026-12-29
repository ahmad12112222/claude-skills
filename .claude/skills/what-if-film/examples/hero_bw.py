"""Black and white hero options. White ball head, ink eyes, grey-scale clothes, lavender shadow."""
from hero import *
import hero
W_=('F8F6FA','AFA9CB');K_=('2B2936','15131E');G_=('8E8CA0','5C5976');LG=('D3D1DE','8F8BAE')
def L(coat,trim,pant,shoe,sole,scarf,hair=K_):return dict(skin=W_,coat=coat,trim=trim,pant=pant,shoe=shoe,sole=sole,scarf=scarf,hair=hair,head='hood')
OPT={'1':L(LG,K_,K_,W_,K_,K_),'2':L(K_,G_,K_,K_,G_,K_),'3':L(K_,W_,G_,K_,W_,K_),'4':L(K_,G_,LG,K_,W_,K_),'5':L(W_,K_,K_,K_,W_,W_),'6':L(LG,K_,K_,W_,K_,LG)}
hero.LOOK.update(OPT);O=V((0,R-.02,0))
class BW(Hero):
    def __init__(s,name,look,g=.88):
        super().__init__(name,look);s.opt=look;M=s.M
        for p in list(s.parts):   # no red anywhere, and no scar unless the design asks for one
            m=p[0].data.materials[0].name if p[0].data.materials else ''
            if m.startswith(name+'scar'):bpy.data.objects.remove(p[0]);s.parts.remove(p)
            for a,c in((name+'in','15131E'),(name+'tg','8E8CA0')):
                if m.startswith(a):[k for k in p[0].data.materials[0].node_tree.nodes if k.type=='EMISSION'][0].inputs[0].default_value=lin(c)
        for p in s.parts:   # slimmer than before: thin neck, narrow shoulders
            b=p[1]
            if b[:4] in('ches','hips','arm.','fore','thig','shin'):
                q=g*(.94 if b[:4] in('ches','hips') else .90)
                for v in p[0].data.vertices:v.co.x*=q;v.co.z*=q
        s.G=g*.94;s.g=g;s.dress(look);s.express(1,0)
    def hair(s,k,M,add):pass
    def rm(s,b,*i):
        by=[p for p in s.parts if p[1]==b]
        for j in[q for q in i if q<len(by)]:p=by[j];bpy.data.objects.remove(p[0]);p[3] and bpy.data.objects.remove(p[3]);s.parts.remove(p)
    def at(s,x,y,z,k=1.):n=V((x,y,z)).normalized();return O+n*R*k,n
    def lock(s,p,d,r,l,b,fl=.5,m=None):return tip(s.add('head',spike(p,d,r,l,b,fl),m or s.M['hair']))
    def ink(s,pts,w,m=BLACK,k=1.006):   # brush line lying on the ball, pts = (x,y) on the face
        v=[];n=len(pts);P3=[O+V((x,y,math.sqrt(max(0,R*R-x*x-y*y)))).normalized()*R*k for x,y in pts]
        for i,p in enumerate(P3):t=(P3[min(n-1,i+1)]-P3[max(0,i-1)]);q=t.cross(p-O).normalized()*w[i];v+=[tuple(p+q),tuple(p-q)]
        s.add('head',(v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]),m,line=0,sh=False)
    def cloth(s,b,fn,nu,nv,m,line=None,two=True):   # thin sheet fn(u,v)
        v=[tuple(fn(i/nu,j/nv)) for j in range(nv+1) for i in range(nu+1)];f=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
        n=len(v)
        if two:   # give it thickness so the ink line closes round the edge
            me=bpy.data.meshes.new('t');me.from_pydata(v,[],f);me.update();nn=[x.normal.copy() for x in me.vertices];v+=[tuple(V(a)-c*.006) for a,c in zip(v,nn)];W=nu+1;f+=[tuple(n+q for q in reversed(k)) for k in f];e=[i for i in range(W)]+[j*W+nu for j in range(1,nv+1)]+[nv*W+i for i in range(nu-1,-1,-1)]+[j*W for j in range(nv-1,0,-1)]
            f+=[(a,n+a,n+c,c)[::-1] for a,c in zip(e,e[1:]+e[:1])]
        return s.add(b,(v,f),m,line=LN if line is None else line)
    def dress(s,o):
        M=s.M;r=random.Random(3);g=s.g;S_=math.sin;C_=math.cos;Wm=flat(s.name+'ww','F8F6FA');gm=mat(s.name+'gm',*G_,None);kk=mat(s.name+'kk',*K_,None);ww=mat(s.name+'wt',*W_,None)
        if o=='1':     # THE RUNNER: ink hair swept back like a brush stroke, long black scarf
            v,f=[],[]
            for i in range(40):
                for j in range(12):a=2*math.pi*i/40;b_=2*math.pi*j/12;q=.080+.036*C_(b_);v.append((q*C_(a)*1.05,.002+.040*S_(b_)+.009*S_(3*a),q*S_(a)));f.append((i*12+j,i*12+(j+1)%12,((i+1)%40)*12+(j+1)%12,((i+1)%40)*12+j))
            s.add('neck',(v,f),M['scarf'],line=LN)
            s.add('head',s.shell(R*1.03,lambda z,x:.10+.62*z-.10*x+(0 if z>0 else .30*z)),M['hair'])
            for i in range(24):
                a=rad(-72+144*(i%8)/7+r.uniform(-6,6));e=[.80,.55,.12][i//8];zz=[.30,-.45,-.85][i//8];p,n=s.at(S_(a)*.75,e,zz*C_(a)+.05,.96);s.lock(p,n*.45+V((S_(a)*.15,.30-.12*(i//8),-.75)),.060,r.uniform(.15,.24),(0,.02,-.05))
            for x,l in((-.55,.13),(-.28,.15),(.02,.12),(.42,.17),(.66,.12)):p,n=s.at(x,.74,.60,.99);s.lock(p,V((x*.5+.35,-.55,.30)),.042,l,(.03,-.03,-.02))
        if o=='2':     # THE SHADOW: pointed black hood and torn cloak
            v,f=s.shell(R*1.12,lambda z,x:(.70-.05*x if z>.62 else -.62+(z+.4)*1.25) if z>-.4 else -.80,rows=18,cols=80)
            v=[(x*(1+.02*S_(y*30)),y+max(0,y-.30)**1.0*.55*(1 if z<.12 else .75),z-max(0,y-.26)*.85+(.012 if z>.1 else 0)) for x,y,z in v];o_=s.add('head',(v,f),M['coat']);m_=o_.modifiers.new('t','SOLIDIFY');m_.thickness=.014;m_.offset=1;o_.modifiers.move(1,0)
            def ck(u,v):a=rad(205-230*u);w=1+.85*v+.10*S_(u*31)*v;y=.300-.72*v-(.060*abs(S_(u*22))+.035*abs(S_(u*51)))*max(0,v-.75)*4;q=min(1,v*5);return V(((.075+.150*q)*w*C_(a)*g*1.05,y,(.075+.075*q)*w*S_(a)*-1.0-.03*v))
            s.cloth('chest',ck,70,16,M['coat']);s.add('chest',sph(.020,16,10,(0,.285,.105),(1,1,.5)),ww)
            s.ew,s.eh=.95,.80
        if o=='3':     # THE RONIN: topknot, white headband, crossed robe, wrapped forearms
            s.add('head',s.shell(R*1.03,lambda z,x:.42+.30*z-.35*x if z>.0 else .42+.9*z-.30*x*(1+z)),M['hair'])
            for i in range(11):s.lock(V((r.uniform(-.012,.012),R*2+.010,-.075)),(r.uniform(-.32,.32),.85+r.uniform(-.25,.2),-.55+r.uniform(-.3,.2)),.030,r.uniform(.20,.29),(r.uniform(-.03,.03),-.17,-.10),.8)
            s.add('head',sph(1,18,10,(0,R*2+.004,-.070),(.034,.026,.034)),ww)
            v=[];n=64
            for i in range(n):
                a=i/n*2*math.pi
                for q in(0,.5,1):y=.44+.10*C_(a)-.02+q*.13;t=math.sqrt(1-min(.99,y*y));v.append((R*(1.045+.012*(q==.5))*t*S_(a),O.y+R*1.045*y,R*(1.045+.012*(q==.5))*t*C_(a)))
            s.add('head',(v,[(i*3+j,i*3+j+1,((i+1)%n)*3+j+1,((i+1)%n)*3+j)[::-1] for i in range(n) for j in(0,1)]),kk)
            for x in(-1,1):s.lock(V((x*.02,O.y+.075,-R*1.03)),(x*.35,-.25,-1),.024,.30,(x*.05,-.13,-.04),.25,kk)
            s.rm('chest',2,3,6)
            for x in(1,-1):
                pts=[(x*.075,.300),(x*.045,.235),(x*.004,.150),(-x*.055,.060),(-x*.105,-.045)];v=[]
                for i,(a,y) in enumerate(pts):rx,rz=front(y);z=lambda q:rz*g*.94*math.sqrt(max(0,1-(q/(rx*g*.94))**2))+.010+.004*(x>0);w=.017;v+=[(a-w,y,z(a-w)),(a+w,y,z(a+w))]
                s.add('chest',(v,[(2*i,2*i+1,2*i+3,2*i+2)[::-1] for i in range(4)]),ww,line=LN*.8,sh=False)
            for q in('.L','.R'):
                for i in range(5):y=.020+.030*i;s.add('fore'+q,loft([(y-.013,.047,.049,0),(y-.008,.052,.054,0),(y+.012,.052,.054,0),(y+.017,.047,.049,0)]),ww,line=LN*.7)
            for i in range(2):s.lockb=s.add('hips',spike((-.03+.05*i,.03,.105),(-.12+.3*i,-1,.12),.026,.20,(0,0,.01),.3),ww)
            s.ew,s.eh=1.0,.72
        if o=='4':     # THE CRACKED ONE: porcelain head, high collar, long coat
            for pts,w0 in(([(-.080,.040),(-.092,.075),(-.070,.100),(-.088,.135),(-.060,.165),(-.066,.200)],.0050),([(-.070,.100),(-.030,.118),(-.012,.150)],.0034),([(-.088,.135),(-.130,.140),(-.150,.165)],.0032),([(-.083,-.055),(-.098,-.085),(-.080,-.110),(-.090,-.140),(-.070,-.165)],.0042),([(-.080,-.110),(-.050,-.128)],.0028)):s.ink(pts,[w0*(1-.8*i/(len(pts)-1)) for i in range(len(pts))])
            sh=[(-.066,.200),(-.030,.190),(-.004,.216),(-.020,.240),(-.075,.232)];v=[tuple(O+V((x,y,math.sqrt(max(0,R*R-x*x-y*y)))).normalized()*R*1.008) for x,y in sh];s.add('head',(v,[(0,1,2,3,4)]),BLACK,line=0,sh=False)
            s.rm('neck',1);s.cloth('neck',lambda u,v:(lambda a,q:V((q*C_(a)*1.10,-.055+.150*v-.045*(1-abs(u-.5)*2)*v*0,q*S_(a)*1.05)))(rad(62-304*u),.098+.052*v),50,8,M['coat'])
            for x in(1,-1):
                def tl(u,v,x=x):a=rad(84-176*u);w=1.16+.62*v;return V((x*(.158*g*w*C_(a)+.004),.10-.56*v-.012*S_(u*9+1)*v,.126*g*w*S_(a)*1.20+.012*v))
                s.cloth('hips',(lambda u,v,t=tl:t(u,v)) if x<0 else (lambda u,v,t=tl:t(1-u,v)),18,14,M['coat'])
            for y in(.21,.13,.05):
                for x in(1,-1):s.add('chest',sph(.012,12,8,(x*.040,y,front(y)[1]*g*.94+.004),(1,1,.5)),ww,line=LN*.5,sh=False)
            s.ew,s.eh=.92,.92;s.lid=.62
        if o=='5':     # THE SPLIT: half white, half black, eyes swapped
            hd=[p for p in s.parts if p[1]=='head'][0][0];hd.data.materials.append(kk);hd.data.materials.append(INK)
            for f in hd.data.polygons:
                if f.center.x+.018*S_(f.center.y*26)<0 :f.material_index=2
            hd.modifiers['line'].material_offset=1;hd.modifiers['line'].use_flip_normals=True
            for nm in('chest','hips'):
                for p in [q for q in s.parts if q[1]==nm][:1]:
                    p[0].data.materials.append(kk if nm=='chest' else ww);p[0].data.materials.append(INK)
                    for f in p[0].data.polygons:
                        if (f.center.x<0)==(nm=='chest'):f.material_index=2
            for b in('arm.R','fore.R'):
                for p in [q for q in s.parts if q[1]==b][:2 if b[0]=='f' else 1]:p[0].data.materials[0]=kk
            [q for q in s.parts if q[1]=='fore.R'][1][0].data.materials[0]=ww
            for b in('thigh.L','shin.L'):[q for q in s.parts if q[1]==b][0][0].data.materials[0]=ww
            for p in s.parts:
                if p[1]=='hand.R':p[0].data.materials[0]=kk
            s.mouth.data.materials[0]=gm
            s.eyes[1][0].data.materials[0]=Wm;s.hi[1].data.materials[0]=flat(s.name+'bk','15131E');s.brow[1][0].data.materials[0]=Wm
            for x in(-1,1):p,n=s.at(x*.05,.985,-.10,.98);[s.lock(p,(x*(.25+.35*i),1,-.25-.1*i),.030,.17-.035*i,(x*.05,-.03,-.03),.6,kk if x>0 else ww) for i in range(3)]
            s.ew,s.eh=1.0,1.05
        if o=='6':     # THE KID: backwards cap, headphones, oversized hoodie
            v,f=s.shell(R*1.06,lambda z,x:.36+.10*z);s.add('head',(v,f),kk)
            def br(u,v):a=rad(180+70*(u-.5)*2);q=R*(1.0+.42*v);return V((q*S_(a)*.92,O.y+R*.33-.035*v-.03*(abs(u-.5)*2)**2,q*C_(a)))
            s.cloth('head',br,20,5,kk);s.add('head',sph(.016,12,8,(0,R*2+.0,0),(1,.6,1)),ww)
            v=[(R*1.0*S_(a)*.42,O.y+R*(.62+.0*a)+.035*C_(a)*0,0) for a in(0,)]
            s.cloth('head',lambda u,v:V((R*.40*S_(rad(-60+120*u))*1.0,O.y+R*(.965)*C_(rad(-22+44*u))+.0,R*.45)) if 0 else V((R*1.115*S_(rad(-88+176*u)),O.y+R*1.115*C_(rad(-88+176*u)),-.022+.044*v)),40,2,gm)
            for x in(1,-1):
                s.add('head',sph(1,28,16,(x*(R*1.05),O.y-.010,-.005),(.034,.074,.066)),gm);s.add('head',sph(1,24,14,(x*(R*1.05+.026),O.y-.010,-.005),(.016,.046,.040)),ww)
            s.rm('chest',2);v,f=sph(1,28,14,(0,.262,-.120*g),(.150*g,.078,.085));s.add('chest',(v,f),M['coat'])
            for x in(1,-1):s.add('chest',limb(.11,.0055,.0070,1,8,3),kk,line=0,sh=False);s.parts[-1][2]=Matrix.Translation((x*.030,.262,.118*g))@Matrix.Rotation(rad(180),4,'Z')
            v,f=[],[]
            for i in range(40):
                for j in range(12):a=2*math.pi*i/40;b_=2*math.pi*j/12;q=.088+.032*C_(b_);v.append((q*C_(a)*1.05,-.006+.030*S_(b_)-.028*max(0,S_(a)),q*S_(a)));f.append((i*12+j,i*12+(j+1)%12,((i+1)%40)*12+(j+1)%12,((i+1)%40)*12+j))
            s.add('neck',(v,f),M['coat'],line=LN)
            s.ew,s.eh=1.08,.95
if __name__=='__main__':
    S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
    SHADOW.node_tree.nodes['Emission'].inputs[0].default_value=lin('A7A4BC')
    for k in sys.argv[7]:
        h=BW('H'+k,k);sc=[ribbon('a',5,18,h.M['scarf']),ribbon('b',5,16,h.M['scarf'])] if k=='1' else None;b=dict(zip('123456',(0,-3,10,-8,4,-6)))[k];lid=getattr(h,'lid',1)
        for i in(0,1):
            yaw=(24,28)[i];P=dict(pelvis=V((0,0,.684)),hipR=(yaw,0,0),chestR=(yaw,1,0),headR=(yaw+(-6 if i==0 else 0),2,0));f=rot(yaw)
            for q,x in(('.L',1),('.R',-1)):P['hand'+q],P['handD'+q]=hang(h,P,x,4,16,.13);P['pole'+q]=f@V((x*.2,1,0));P['foot'+q]=(f@V((x*.105,.03*x,0))+V((0,0,.090)),yaw+x*12,0,0)
            h.gest('relax','fist' if k in'23' else 'relax');h.solve(P);h.express(lid,b);h.solve(P)
            if sc:scarf(h,sc,1.3,f@V((-1.6,.9,-.25)))
            c=h.headc.copy();h.lines(1 if i==0 else .8)
            if i==0:look(V((0,-6,.98)),V((-.02,0,.98)),36*6/2.06);S.render.resolution_x,S.render.resolution_y=int(H*.72),H
            else:look(c+V((0,-3,.02)),c+V((0,0,.02)),36*3/.86);S.render.resolution_x,S.render.resolution_y=int(H*.72),int(H*.72)
            S.render.filepath=f'{out}/{k}{i}.png';bpy.ops.render.render(write_still=True)
        for p in h.parts:p[0].hide_render=True;p[3] and setattr(p[3],'hide_render',True)
        if sc:[setattr(o[0],'hide_render',True) for o in sc]
