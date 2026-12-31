import sys,os,shutil,glob,json,subprocess,re
n=int(sys.argv[1]);test=sys.argv[2].split();B='/tmp/claude-0/s/438989015424/scratchpad';src=f'{B}/colab{n-1}/film';D=f'{B}/colab{n}/film';L=f'{B}/loose'
if not os.path.exists(D):shutil.copytree(src,D)
D+='/loose';lie=B
for f in glob.glob(D+'/*.py'):   # refresh anything that has moved on since the last part
    g=L+'/'+os.path.basename(f)
    if os.path.exists(g) and open(g,errors='ignore').read()!=open(f,errors='ignore').read() and os.path.basename(f) not in('run.py','go.py','join.py','gpu.py','people_first.py'):print('updated',os.path.basename(f));shutil.copy(g,f)
for f in(f'part{n}.py',f'worlds_part{n}.py'):shutil.copy(f'{L}/{f}',D)
if n>=5:[shutil.copy(f'{L}/{f}',D) for f in('crowd.py','mkfaces.py')];[shutil.copy(f,D+'/tex/') for p in('w_cr_*','w_fly*','w_mask*') for f in glob.glob(L+'/tex/'+p)]
for f in glob.glob(L+'/tex/*'):
    g=f'{D}/tex/'+os.path.basename(f)
    if not os.path.exists(g) and os.path.getmtime(f)>os.path.getmtime(L+f'/part{n-1}sound.py'):shutil.copy(f,g)
vo={4:'vo8',5:'vo9'}[n];shutil.copytree(f'{L}/{vo}',f'{D}/{vo}',dirs_exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{L}/part{n}.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100',D+'/sound.flac'],check=True)
F=json.load(open(D+'/film.json'));t=open(f'{L}/part{n}.py').read();O=re.search(r"^ORDER='(.*?)'",t,re.M).group(1).split();DU=eval('dict('+re.search(r'DU\.update\((.*?)\)\nSETS',t,re.S).group(1)+')')
w={}
for l in glob.glob(f'{L}/scp{n}/l*'):
    for m in re.finditer(r'^(\w\w) (\d+) ([\d.]+)$',open(l).read(),re.M):w[m[1]]=float(m[3])
old=F['shots'][0];print(old)
F.update(title=f'Inky legends - Part {n}',file=f'inky_legends_part{n}.mp4',test=test);F['shots']=[dict(old,name=k,script=f'part{n}.py',frames=int(round(DU[k]*30))) | ({'weight':w.get(k,1.5)} if 'weight' in old else {}) for k in O];json.dump(F,open(D+'/film.json','w'))
for p in glob.glob(f'{B}/colab{n}/**/__pycache__',recursive=True):shutil.rmtree(p)
Z=f'/home/user/videos/inky_film_part{n}.zip'
if os.path.exists(Z):os.remove(Z)
subprocess.run(['zip','-q','-r','-9',Z,'film'],cwd=f'{B}/colab{n}',check=True);print(Z,os.path.getsize(Z)//2**20,'MB',sum(s['frames'] for s in F['shots']),'frames');print('people',F.get('people'))
