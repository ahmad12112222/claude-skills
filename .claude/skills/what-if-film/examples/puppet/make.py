"""Draw a clip and add its sound.   make.py 3 | make.py 4 | make.py test"""
import sys,os,subprocess,shutil
R=os.path.dirname(os.path.abspath(__file__));os.chdir(R+'/pup');P=sys.executable
def run(*a,quiet=0):
    p=subprocess.Popen([P,*a],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True);o=[]
    for l in p.stdout:
        if 'ontconfig' in l or not l.strip():continue
        o.append(l);quiet or print(l.rstrip(),flush=True)
    p.wait()
    if p.returncode:print(''.join(o)[-1800:]);sys.exit('PROBLEM: copy this message to Claude')
if sys.argv[1]=='test':
    run('third.py','-','a10.20,b10.20,b16.30',quiet=1);shutil.copy('z.jpg',R+'/test3.jpg');run('fourth.py','-','k7.20,s8.60,p12.30',quiet=1);shutil.copy('z.jpg',R+'/test4.jpg');print('TEST OK')
else:
    n=sys.argv[1];s={'3':'third','4':'fourth'}[n];print(f'Clip {n}: drawing',flush=True);run(s+'.py','run');print(f'Clip {n}: adding the sound',flush=True);out=f'{R}/dad_ninja_clip_{n}.mp4';run(s+'s.py',out);print('FINISHED',out,round(os.path.getsize(out)/1e6),'MB')
