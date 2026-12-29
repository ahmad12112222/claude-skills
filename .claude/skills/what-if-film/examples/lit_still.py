"""Lit still: flat colours + real cast shadows + window rim light + depth, mixed like a painted anime frame.
args: W H SPP FRAMES OUT THREADS SHOT(action|close|wide)"""
from smash_shot import *
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
from bpy_extras.object_utils import world_to_camera_view as w2c
SHOT=sys.argv[7];VL=S.view_layers[0]
def sun(d,col,shadow):
    l=bpy.data.lights.new('s','SUN');l.energy=math.pi;l.angle=0;l.color=col;l.use_shadow=shadow;o=bpy.data.objects.new('s',l);C.objects.link(o);o.rotation_euler=(-V(d)).to_track_quat('-Z','Y').to_euler();LS.append(o);return o
LS=[];KEY=SUN.copy();sun(KEY,(1,0,0),True);sun(KEY,(0,1,0),False);sun(V((.55,.78,.42)).normalized(),(0,0,1),False)
clay=bpy.data.materials.new('clay');clay.use_nodes=True;n=clay.node_tree.nodes;n.clear();a=n.new('ShaderNodeBsdfDiffuse');a.inputs[0].default_value=(1,1,1,1);o=n.new('ShaderNodeOutputMaterial');clay.node_tree.links.new(a.outputs[0],o.inputs[0])
dep=bpy.data.materials.new('dep');dep.use_nodes=True;n=dep.node_tree.nodes;n.clear();c_=n.new('ShaderNodeCameraData');m_=n.new('ShaderNodeMath');m_.operation='DIVIDE';m_.inputs[1].default_value=40;e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial');dep.node_tree.links.new(c_.outputs[1],m_.inputs[0]);dep.node_tree.links.new(m_.outputs[0],e.inputs[0]);dep.node_tree.links.new(e.outputs[0],o.inputs[0])
S.world=bpy.data.worlds.new('w');S.world.color=(0,0,0)
def gobo(p,size,cells,ang=0):   # a window frame just outside the picture: its bars throw stripes of light and shade
    d=KEY;x=d.cross(V((0,0,1))).normalized();y=x.cross(d);x,y=x*math.cos(ang)+y*math.sin(ang),y*math.cos(ang)-x*math.sin(ang);c=V(p)+d*7;v,f=[],[]
    for a0,a1,b0,b1 in cells:q=len(v);v+=[tuple(c+x*a+y*b) for a,b in((a0,b0),(a1,b0),(a1,b1),(a0,b1))];f.append((q,q+1,q+2,q+3))
    o=obj('gobo',v,f,clay);o.visible_camera=False;return o
def rgb(h):return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32)
def shot(t):
    global SHP
    w=camera(t);width(w*(.72 if SHOT=='close' else 1));world(t);pose(t)
    for p in h.parts:p[3] and setattr(p[3],'hide_render',True)       # the old fake shadow is replaced by real ones
    if SHOT=='close':
        h.set('calm');c=h.headc;look(c+V((-1.15,-3.2,-.10)),c+V((-.36,0,-.10)),36*3.4/1.75)
    fs=[]
    def ren(tag):S.render.filepath=f'{out}/{SHOT}_{tag}.png';bpy.ops.render.render(write_still=True);return np.asarray(Image.open(S.render.filepath).convert('RGB') if tag!='z' else Image.open(S.render.filepath)).astype(np.float32)
    flat_=ren('flat')/255
    mods=[(o,m) for o in C.objects for m in o.modifiers if m.name=='line'];[setattr(m,'show_render',False) for _,m in mods]
    gb=[]
    if SHOT=='close':gb.append(gobo(h.headc,3,[(-3,-.07,-3,3),(-.07,3,-3,-.62)],.30))
    S.view_settings.view_transform='Raw';VL.material_override=clay;S.cycles.max_bounces=0;pp=[]
    for i in range(3):
        for j,o in enumerate(LS):o.hide_render=i!=j
        pp.append(ren(f'light{i}')[...,i]/255)
    lm=np.stack(pp,-1);S.cycles.samples=4;VL.material_override=dep;S.render.image_settings.color_depth='16';S.render.image_settings.color_mode='BW';z=ren('z');z=z/65535*40 if z.max()>255 else z/255*40
    VL.material_override=None;S.view_settings.view_transform='Standard';S.render.image_settings.color_depth='8';S.render.image_settings.color_mode='RGB';S.cycles.samples=SPP;[setattr(m,'show_render',True) for _,m in mods]
    np.savez_compressed(f'{out}/{SHOT}.npz',flat=flat_,lm=lm,z=z[...,0] if z.ndim>2 else z,win=[[w2c(S,cam,V((i*5.2+1.6+dx,15.8,q)))[:] for dx,q in((-1.25,.9),(1.25,.9),(1.25,8.2),(-1.25,8.2))] for i in range(-5,6)],head=w2c(S,cam,h.headc)[:])
shot(frames[0])
