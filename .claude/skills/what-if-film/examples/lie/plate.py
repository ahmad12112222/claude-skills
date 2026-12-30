"""Empty set from the camera of a shot.  plate.py SHOT W H THREADS [set]  -> pl/SHOT.png, pl/SHOT_fg.png (what stands in front), pl/SHOT.json (window corners)"""
import sys,os,json
N0,W0,H0,T0=sys.argv[1:5];D0=os.path.dirname(os.path.abspath(__file__));I=os.path.abspath(os.path.join(D0,'..'));sys.path.insert(0,I);sys.path.insert(0,D0);os.environ['SHINE']='0'
import shotinfo
SET0=sys.argv[5] if len(sys.argv)>5 else shotinfo.SETOF[N0];OUTC=f'{D0}/pl/x_{N0}'
import filmshots as FS
OLD=SET0 in('gym','canteen','front');FS.SHOTS['pl']=dict(set=SET0 if OLD else 'lie',f0=0,dur=1.,n=12);sys.argv=['film.py',W0,H0,'5','pl',OUTC,T0,'[0]'];os.makedirs(OUTC,exist_ok=True);__file__=I+'/film_scene.py'
if SET0 in('shore','town'):os.environ['CITYTIME']='sunset'
src=open(I+'/film_scene.py').read();cj=json.load(open(f'{D0}/cam/{N0}.json'));setsrc=open(D0+'/sets.py').read()
add='''
exec(setsrc)
_near=[7]
if not OLD:_near[0]=SETS[SET0]()
def _pl():
    def f(t,u):cam.location=cj['loc'];cam.rotation_euler=cj['rot'];cam.data.lens=cj['lens'];globals()['near']=_near[0]
    return f
ACTS['pl']=_pl;h=None
'''
src=src.replace("setup();N_=","setup();"+add+"N_=");exec(src)
os.replace(f'{OUTC}/pl_000.png',f'{D0}/pl/{N0}.png')
W_,H_=int(W0),int(H0);bpy.context.view_layer.update();ho={k:[list(proj(V(p))[:2]) for p in v] for k,v in HOLES.items()};json.dump(ho,open(f'{D0}/pl/{N0}.json','w'))
if FG:
    ids={o.name for o in FG if o}
    for o in C.objects:
        if o.type=='MESH' and o.name not in ids:o.hide_render=True
    S.render.film_transparent=True;IS.file_format='PNG';IS.color_mode='RGBA';VL.material_override=None;S.cycles.samples=6;S.render.filepath=f'{D0}/pl/{N0}_fg.png';bpy.ops.render.render(write_still=True)
print('PLATE',N0)
