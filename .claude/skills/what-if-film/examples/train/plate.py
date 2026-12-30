"""Empty gym from the camera of one shot.  plate.py SHOT W H THREADS"""
import sys,os,json
N0,W0,H0,T0=sys.argv[1:5];D0=os.path.dirname(os.path.abspath(__file__));I=os.path.join(D0,'..');I=os.path.abspath(I);sys.path.insert(0,I);__file__=I+'/film_scene.py';os.environ['SHINE']='0'
import filmshots as FS
FS.SHOTS['pl']=dict(set='gym',f0=0,dur=1.,n=12);sys.argv=['film.py',W0,H0,'5','pl',D0+'/pl/'+N0,T0,'[0]'];os.makedirs(D0+'/pl/'+N0,exist_ok=True);src=open(I+'/film_scene.py').read();cj=json.load(open(f'{D0}/pl/{N0}.json'))
add='''
def _pl():
    if N0 in('pushups','onehand','situps'):
        box('gmt',(-1.45,-.52,0),(1.45,.62,.006),mat('gmt','3FA79C','236A78',None),.012);[box('gms',(x-.03,-.52,0),(x+.03,.62,.0075),mat('gms','F4FBF6','A9C6D0',None),0) for x in(-1.28,1.28)]
    def f(t,u):cam.location=cj['loc'];cam.rotation_euler=cj['rot'];cam.data.lens=cj['lens'];globals()['near']=7
    return f
ACTS['pl']=_pl;h=None
'''
src=src.replace("setup();N_=",add+"setup();N_=");exec(src)
