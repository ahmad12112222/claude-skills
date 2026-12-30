import sys;Q=sys.argv[1:];sys.argv=['x','hq','1','1']
exec(open('film3.py').read().split("if __name__=='__main__'")[0])
import timing as TM
for q in Q:
    n,i=q.split(':');f=SH[n](TM.DUR[n]);cv2.imwrite(f'hq/{n}.png',(f.frame(int(i)/30)[...,::-1]*255).astype(np.uint8))
