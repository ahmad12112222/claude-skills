"""Every spoken line in the film: when, who, and how long."""
import json,re,sys,io,contextlib
O=dict(first=('firsts',0),second=('seconds',64.84),third=('thirds',127.36),fourth=('fourths',181.56),fifth=('fifths',244.72),sixth=('sixths',286.48),seventh=('sevenths',328.44),eighth=('eighths',360.96),ninth=('ninths',408.80));A=[]
import numpy as np
for k,(f,o) in O.items():
    s=open(f+'.py').read().replace("exec(open('sndkit.py').read())","exec(open('sndkit.py').read().split('def finish(OUT):')[0]+'\\nLOG=[]\\n_v0=voice\\ndef voice(f,a,e,t,g=1.):LOG.append((f,a,e,t))\\ndef finish(x):pass\\n')")
    if 'sndkit' not in s:
        i=s.index('def voice(');j=s.index('\n',s.index('\n',i)+1);m=re.search(r'\n(?=\S)',s[i:]);e=i+m.start();s=s[:e]+"\nLOG=[]\ndef voice(f,a,e,t,g=1.):LOG.append((f,a,e,t))\n"+s[e:];c=s.index('\nQ=sorted(SP') if '\nQ=sorted(SP' in s else s.index('\nfor ',s.rindex('vc(')) if 0 else len(s);s=s[:c]
    G={'__name__':'x'};sys.argv=['x','/dev/null']
    try:
        with contextlib.redirect_stdout(io.StringIO()):exec(s,G)
    except Exception as ex:print(k,repr(ex)[:160])
    L=G.get('LOG',[]);print(k,len(L));A+=[(round(o+t,3),round(b-a,3),fl,a,b) for fl,a,b,t in L]
A.sort();json.dump(A,open('../tk/lines.json','w'))
