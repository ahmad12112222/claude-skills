"""Rocks, slabs and rounded dust shared by the destruction shots."""
from hero_v4 import *
import bmesh
def _load():
    src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'smash_shot.py')).read();a=src.index('def tone(');b=src.index("STONE=tone(");c=src.index('def hull(');d=src.index('def boxpts(');e=src.index('def rockpts(');f=src.index('# ----',e);return src[a:b]+src[c:d]+src[e:f]
WORLD=[];R0=random.Random(7);exec(_load())
LD=(-.62,-.58,.62)
ROCKM=tone('rock',('2A3054','4E5880','8E9ABC','E6E4EE'),(-.15,.30,.70),LD,'FFA468',(.8,.5,.1),.72)
METAL=tone('metal',('2B2944','55527A','B4B0D0'),(-.05,.45),LD)
SLAB=tone('slab',('1C2140','3A416A','A7AECB'),(-.2,.60),(-.15,-.25,1))
PUFF=tone('puff',('6C639E','978AC2','DCCFE6'),(-.30,.22),(-.55,-.40,.70),crease=('FFF6EC',.55,.42))
def slab(top,th):
    bm=bmesh.new();vs=[bm.verts.new(p) for p in top]+[bm.verts.new(p*.93-V((0,0,th))) for p in top];m=len(top);bm.faces.new(vs[:m]);bm.faces.new(vs[m:][::-1]);[bm.faces.new((vs[i],vs[m+i],vs[m+(i+1)%m],vs[(i+1)%m])) for i in range(m)];bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.normal_update();return solid('slab',bm,SLAB,LN*1.25,.0055)
def rock(r,s,p,v,metal=False):
    o=solid('rk',hull(rockpts(s,r)),METAL if metal else ROCKM,LN*(1.0 if not metal else .8),.0045 if not metal else s*.05);return [o,V(p),s,V(v),V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1))).normalized(),r.uniform(3,11)]
def fall(g,q,p=None,slow=1):
    o,p0,s,v,ax,w=g;o.hide_render=q<0
    if q<0:return
    p=V(p) if p is not None else p0;v=v*slow;fz=s*.6;tl=(v.z+math.sqrt(max(0,v.z**2+19.6*max(0,p.z-fz))))/9.8
    if q<tl:c=p+v*q;c.z=p.z+v.z*q-4.9*q*q;a=w*q
    else:u=q-tl;vz=min(1.4,2+s*4);c=p+v*tl+V((v.x,v.y,0))*.2*(1-math.exp(-u*5));c.z=fz+max(0,vz*u-4.9*u*u);a=w*tl+w*.12*(1-math.exp(-u*6))
    o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(a,4,ax)
ME=[];MB=[]
for q in range(6):
    v,f=sph(1,40,24);z=random.Random(q);A=[(V((z.gauss(0,1),z.gauss(0,1),z.gauss(0,1))).normalized(),z.uniform(.16,.34)) for _ in range(20)]
    v=[tuple(V(p)*(1+max(max(0,(V(p).dot(a)-.78)/.22)**.5*h for a,h in A))) for p in v];o=obj('puffb',v,f,PUFF);MB.append(o.data);bpy.data.objects.remove(o)
    nv=len(v);o=obj('puffm',v+[tuple(V(p)*1.040) for p in v],f+[tuple(i+nv for i in g[::-1]) for g in f],PUFF);o.data.materials.append(flat('pi%d'%q,'4A4478',True));o.data.polygons.foreach_set('material_index',[0]*len(f)+[1]*len(f));ME.append(o.data);bpy.data.objects.remove(o)
def puff(r,p,d,dist,s,t0,life):
    o=bpy.data.objects.new('puff',r.choice(ME));C.objects.link(o);return (o,V(p),V(d),dist,s,t0,life,Euler((r.uniform(0,6),r.uniform(0,6),r.uniform(0,6))).to_matrix().to_4x4(),ME.index(o.data))
def puffat(g,q,ls,clear=None):
    o,p,d,dist,s,t0,life,R_,k=g;q=q-t0;o.hide_render=q<0 or q>life
    if o.hide_render:return
    e=1-math.exp(-q/5.2);sz=s*(.30+.80*e+.005*q)*(1 if q<life*.45 else max(0,1-(q-life*.45)/(life*.55))**.7);c=p+d*dist*(e+.0045*q);c.z=max(c.z+.003*q,sz*.30)
    if sz<.015 or (clear is not None and (c.x<clear+sz or c.y<.25+sz)):o.hide_render=True;return
    o.matrix_world=Matrix.Translation(c)@R_@Matrix.Rotation(q*.012,4,'Z')@Matrix.Scale(sz,4)
