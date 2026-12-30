import json,textwrap
C=[]
md=lambda s:C.append(dict(cell_type='markdown',metadata={},source=textwrap.dedent(s).strip().splitlines(True)))
def code(s):C.append(dict(cell_type='code',metadata={'cellView':'form'},execution_count=None,outputs=[],source=textwrap.dedent(s).strip().splitlines(True)))
md('''
# Inky film renderer
**Before you start:** menu **Runtime → Change runtime type → A100 GPU** (or **L4 GPU**) → Save.

Then press the ▶ button on each step below, from top to bottom. Wait for one to finish before pressing the next.

The free T4 GPU also works, but it has very few processor cores, so it is much slower.
''')
code('''
#@title Step 1. Load the film (choose the .zip file when it asks)
import os,glob,zipfile,json,shutil
Z=sorted(glob.glob('/content/inky_film*.zip'),key=os.path.getmtime)
if not Z:
    from google.colab import files
    os.chdir('/content');files.upload();Z=sorted(glob.glob('/content/inky_film*.zip'),key=os.path.getmtime)
assert Z,'No film found. Run this step again and choose the inky_film .zip file from Claude'
NAME=os.path.basename(Z[-1])[:-4].split(' ')[0];ROOT='/content/'+NAME;D=ROOT+'/film/loose'
with zipfile.ZipFile(Z[-1]) as z:z.extractall(ROOT)
F=json.load(open(D+'/film.json'));print('Loaded:',F['title'],'-',sum(s['frames'] for s in F['shots']),'frames')
''')
code('''
#@title Step 2. Set up and check the GPU (about 2 minutes)
import subprocess,sys
def sh(c,show=True,cwd=None):
    p=subprocess.Popen(c,shell=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,cwd=cwd,env=ENV);o=[]
    for l in p.stdout:
        o.append(l)
        if show and 'ontconfig' not in l and l.strip():print(l.rstrip(),flush=True)
    p.wait();return p.returncode,''.join(o)
ENV=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',PYTHONUNBUFFERED='1');ENV.pop('MPLBACKEND',None);ENV.pop('PYTHONPATH',None)
r,o=sh('apt-get update -qq; DEBIAN_FRONTEND=noninteractive apt-get install -y -qq libegl1 libgl1 libgles2 libglvnd0 libfontconfig1 ffmpeg fontconfig fonts-dejavu-core fonts-liberation fonts-ipafont-gothic',False)
if r:print(o[-1500:]);raise SystemExit('Setup stopped. Run this step again.')
r,o=sh(f'"{sys.executable}" -m pip install -q uv; "{sys.executable}" -m uv venv -q --allow-existing --python 3.13 /content/inkyenv && "{sys.executable}" -m uv pip install -q --python /content/inkyenv/bin/python numpy==2.5.3 scipy==1.18.1 scikit-image==0.26.0 opencv-python-headless==5.1.0.95 moderngl==5.13.0 glcontext==3.3.0 skia-python==144.1',False)
if r:print(o[-1500:]);raise SystemExit('Setup stopped. Run this step again.')
PY='/content/inkyenv/bin/python'
V='/usr/share/glvnd/egl_vendor.d/10_nvidia.json'   # tell the drawing library to use the NVIDIA card
if os.path.exists('/usr/bin/nvidia-smi') or os.path.exists('/opt/bin/nvidia-smi') or shutil.which('nvidia-smi'):
    if not os.path.exists(V):
        os.makedirs(os.path.dirname(V),exist_ok=True);open(V,'w').write('{"file_format_version":"1.0.0","ICD":{"library_path":"libEGL_nvidia.so.0"}}')
    ENV['__EGL_VENDOR_LIBRARY_FILENAMES']=V
    ENV['LD_LIBRARY_PATH']='/usr/lib64-nvidia:'+ENV.get('LD_LIBRARY_PATH','')
r,o=sh(f'{PY} gpu.py',False,D);CARD=o.strip().splitlines()[-1] if o.strip() else 'nothing'
cores=os.cpu_count();print('Graphics card:',CARD);print('Processor cores:',cores)
if r or 'NVIDIA' not in CARD:print('\\nThe GPU is NOT being used. Choose Runtime > Change runtime type > A100 GPU, then start again from Step 1. If you already did, copy this whole message to Claude:\\n',o[-1200:])
else:print('\\nThe GPU is working. Go to Step 3.')
''')
code('''
#@title Step 3. Draw three test pictures (about 2 minutes)
from IPython.display import Image,display
import time
r,_=sh(f'{PY} people_first.py {max(1,min(cores,8))}',True,D)
shutil.rmtree(D+'/test',ignore_errors=True);bad=False
for n in F['test']:
    s=next(s for s in F['shots'] if s['name']==n);r,o=sh(f"{PY} run.py {s['script']} test 1 {s['frames']//2} {n}",False,D);p=sorted(glob.glob(f'{D}/test/{n}_*.jpg'))
    if not p or 'ERR' in o:bad=True;print('PROBLEM. Copy this to Claude:\\n',o[-1500:])
    else:display(Image(p[len(p)//2],width=900))
print('Do these look right? If yes, go to Step 4.' if not bad else 'Please stop here and send Claude the message above.')
''')
code('''
#@title Step 4. Draw the whole film (keep this tab open)
#@markdown If it stops for any reason, press ▶ again. It carries on from where it was.
r,_=sh(f'{PY} go.py',True,D)
print('Go to Step 5.' if r==0 else 'Some shots are missing. Press ▶ on this step once more. If it happens again, copy the message above to Claude.')
''')
code('''
#@title Step 5. Add the sound and download the video
SAVE_TO_GOOGLE_DRIVE = False #@param {type:"boolean"}
OUT='/content/'+F['file'];r,_=sh(f'{PY} join.py "{OUT}"',True,D)
if r==0:
    if SAVE_TO_GOOGLE_DRIVE:
        from google.colab import drive
        drive.mount('/content/drive');shutil.copy(OUT,'/content/drive/MyDrive/');print('Saved in your Google Drive as',F['file'])
    from google.colab import files
    files.download(OUT)
    print('Your video is downloading. To save credits, choose Runtime > Disconnect and delete runtime when it has finished.')
''')
json.dump(dict(cells=C,metadata=dict(accelerator='GPU',colab=dict(name='inky_colab_render.ipynb',provenance=[],gpuType='A100',toc_visible=False),kernelspec=dict(name='python3',display_name='Python 3'),language_info=dict(name='python')),nbformat=4,nbformat_minor=0),open('inky_colab_render.ipynb','w'),indent=1)
import ast;[ast.parse(''.join(c['source'])) for c in C if c['cell_type']=='code'];print(len(C),'cells ok')
