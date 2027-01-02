"""The real narrator, cut into lines and nothing else: where each line starts and stops in his recording, and how long it is."""
import sys,json;sys.path.insert(0,'nv');from vm import *
import re;s=open('nv/cut.py').read();T=eval(re.search(r'^T=(dict\(.*?\)\))\n',s,re.S|re.M)[1]);O={}
for k,(f,a,b) in T.items():
    if k[0] not in 'np':continue
    x=load(f'bld/vo/{f}.mp3',a,b-a);e=np.sqrt(np.convolve(x**2,np.ones(240)/240,'same'));on=np.where(e>.018*np.percentile(e,98))[0];O[k]=(f,round(max(0,a+on[0]/SR-.05),3),round(min(b+.05,a+on[-1]/SR+.10),3))
for k,(f,a,b) in O.items():print(k,f,a,b,'long',round(b-a,2))
json.dump(O,open('nv/raw.json','w'))
