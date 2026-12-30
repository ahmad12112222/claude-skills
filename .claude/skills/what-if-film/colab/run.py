"""Runs one film script on any graphics driver.  run.py script.py OUT SCALE STEP shots"""
import sys,os,runpy,cv2,moderngl
P=moderngl.Program;_g=P.__getitem__
class _No:   # a setting this graphics driver has optimised away
    value=None
    def write(s,*a,**k):pass
def _get(s,k):
    try:return _g(s,k)
    except KeyError:return _No()
def _set(s,k,v):
    try:_g(s,k).value=v
    except KeyError:pass
P.__getitem__=_get;P.__setitem__=_set
_w=cv2.imwrite
def _safe(f,im,*a):   # never leave half a picture behind
    b,e=os.path.splitext(f);t=f'{b}.{os.getpid()}{e}';ok=_w(t,im,*a);os.replace(t,f);return ok
cv2.imwrite=_safe
if __name__=='__main__':
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name='__main__')
