"""Paint a tall, extra-wide picture of a set AND measure how far away everything in it is, so a live camera can move about inside it."""
import bpy,numpy as np,math,time,os,sys
from mathutils import Vector
from kit import shoot
ST=3
def paint(out,eye,tgt,lens=18,W=1440,H=2560,sp=28):
    S=bpy.context.scene;t=time.time();Q=float(os.environ.get('Q','1'));W,H=int(W*Q)//6*6,int(H*Q)//6*6
    shoot(eye,tgt,lens,out+'.png',W,H,sp);t1=time.time();q=os.environ.get('DEP','sp')+'/'+os.path.basename(out)+'.npz'
    if os.path.exists(q) and q!=out+'.npz':import shutil;shutil.copy(q,out+'.npz');print(os.path.basename(out),'painted',round(t1-t),flush=True);return
    if os.environ.get('NOD'):return
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();M=np.array(S.camera.matrix_world);R=M[:3,:3];e=M[:3,3];k=18/lens
    gw,gh=480,854;V=S.view_layers[0];m=bpy.data.materials.new('dist');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.clear();cd=N.new('ShaderNodeCameraData');em=N.new('ShaderNodeEmission');out_=N.new('ShaderNodeOutputMaterial');L.new(cd.outputs['View Z Depth'],em.inputs['Color']);L.new(em.outputs[0],out_.inputs['Surface'])
    V.material_override=m;r=S.render;w0=S.world;S.world=bpy.data.worlds.new('none');S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[1].default_value=0.
    c=S.cycles;old=(c.samples,c.use_denoising,c.use_adaptive_sampling,c.max_bounces,r.filter_size if hasattr(r,'filter_size') else 1.5);c.samples=1;c.use_denoising=False;c.use_adaptive_sampling=False;c.max_bounces=0
    c.pixel_filter_type='BOX';c.filter_width=.01;r.resolution_x,r.resolution_y=gw+1,gh+1;r.image_settings.file_format='OPEN_EXR';r.image_settings.color_depth='32';r.filepath=out+'_z.exr';bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(out+'_z.exr');im.colorspace_settings.name='Non-Color';a=np.empty(len(im.pixels),np.float32);im.pixels.foreach_get(a);a=a.reshape(im.size[1],im.size[0],-1)[::-1,:,0];D=np.where(a<=1e-4,80.,np.minimum(a,80.)).astype(np.float32);os.remove(out+'_z.exr')
    np.savez_compressed(out+'.npz',D=D,R=R,e=e,k=k,asp=W/H);print(os.path.basename(out),'painted',round(t1-t),'measured',round(time.time()-t1),flush=True)
def go(CAMS,hide=None):
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for q in sys.argv[2:]:
        if hide:hide(q)
        c=CAMS[q];paint(f'{o}/{q}',*c[:3],sp=int(os.environ.get('SP','28')))
