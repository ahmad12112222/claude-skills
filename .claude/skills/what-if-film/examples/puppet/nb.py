import json
md=lambda s:dict(cell_type='markdown',metadata={},source=s.splitlines(True));co=lambda s:dict(cell_type='code',metadata={'cellView':'form'},execution_count=None,outputs=[],source=s.splitlines(True))
C=[md("""# Dad Ninja: clips 3 and 4
**You do not need a GPU for these.** All the rooms are already painted, so Colab only has to draw the people. The free runtime works. A runtime with more processor cores is faster.

Press the ▶ button on each step, from top to bottom. Wait for one to finish before pressing the next."""),
co("""#@title Step 1. Load the clips (choose dad_ninja_clips_3_and_4.zip when it asks)
import os,glob,zipfile
Z=sorted(glob.glob('/content/dad_ninja_clips*.zip'),key=os.path.getmtime)
if not Z:
    from google.colab import files
    os.chdir('/content');files.upload();Z=sorted(glob.glob('/content/dad_ninja_clips*.zip'),key=os.path.getmtime)
assert Z,'No zip found. Run this step again and choose dad_ninja_clips_3_and_4.zip'
D='/content/dad_ninja'
with zipfile.ZipFile(Z[-1]) as z:z.extractall(D)
print('Loaded. Go to Step 2.')"""),
co("""#@title Step 2. Set up and draw six test pictures (about 3 minutes)
import subprocess,sys,shutil
from IPython.display import Image,display
ENV=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',PYTHONUNBUFFERED='1');ENV.pop('MPLBACKEND',None);ENV.pop('PYTHONPATH',None)
def sh(c,show=True):
    p=subprocess.Popen(c,shell=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,env=ENV);o=[]
    for l in p.stdout:
        o.append(l)
        if show and l.strip():print(l.rstrip(),flush=True)
    p.wait();return p.returncode,''.join(o)
r,o=sh('apt-get update -qq; DEBIAN_FRONTEND=noninteractive apt-get install -y -qq libegl1 libgl1 libgles2 libfontconfig1 ffmpeg fontconfig',False)
if r:print(o[-1500:]);raise SystemExit('Setup stopped. Run this step again.')
os.makedirs('/usr/share/fonts/dadninja',exist_ok=True);[shutil.copy(f,'/usr/share/fonts/dadninja/') for f in glob.glob(D+'/fonts/*')];sh('fc-cache -f',False)
r,o=sh(f'"{sys.executable}" -m pip install -q uv; "{sys.executable}" -m uv venv -q --allow-existing --python 3.13 /content/inkyenv && "{sys.executable}" -m uv pip install -q --python /content/inkyenv/bin/python numpy==2.5.3 opencv-python-headless==5.1.0.95 skia-python==144.1',False)
if r:print(o[-1500:]);raise SystemExit('Setup stopped. Run this step again.')
PY='/content/inkyenv/bin/python';r,o=sh(f'{PY} {D}/make.py test',False)
if r or 'TEST OK' not in o:print('PROBLEM. Copy this to Claude:\\n',o[-2000:])
else:
    [display(Image(f'{D}/test{n}.jpg',width=1100)) for n in(3,4)];print('Processor cores:',os.cpu_count());print('Do these look right? Go to Step 3.')"""),
co("""#@title Step 3. Draw the clips in 1080p and download them (keep this tab open)
WHICH = "Both" #@param ["Both", "Clip 3", "Clip 4"]
from google.colab import files
for n in ([3,4] if WHICH=='Both' else [int(WHICH[-1])]):
    r,_=sh(f'{PY} {D}/make.py {n}')
    if r:print('Copy the message above to Claude.');break
    files.download(f'{D}/dad_ninja_clip_{n}.mp4')
else:print('All done. The videos are downloading. If your browser asks, allow more than one download.')""")]
json.dump(dict(cells=C,metadata=dict(kernelspec=dict(name='python3',display_name='Python 3'),language_info=dict(name='python'),colab=dict(provenance=[])),nbformat=4,nbformat_minor=0),open('/home/user/videos/dad_ninja_colab.ipynb','w'),indent=1)
for c in C[1:]:compile(''.join(c['source']),'cell','exec')
print('notebook ok')
