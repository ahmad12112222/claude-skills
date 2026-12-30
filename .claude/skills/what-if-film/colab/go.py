"""Draws the whole film, several shots at once.  Safe to stop and start again: finished frames are kept."""
import json,os,subprocess,sys,time,glob
F=json.load(open('film.json'));OUT='ch';os.makedirs(OUT,exist_ok=True);os.makedirs('log',exist_ok=True)
def lanes():
    m={l.split(':')[0]:int(l.split()[1]) for l in open('/proc/meminfo') if ':' in l and len(l.split())>1}['MemAvailable']/1e6
    return max(1,min(os.cpu_count(),int((m-2)/2.9)))
def main(K):
    J=sorted(F['shots'],key=lambda s:-s['frames']*s['weight']);tot=sum(s['frames'] for s in J);have=lambda s:len(glob.glob(f"{OUT}/{s['name']}_[0-9][0-9][0-9].jpg"))
    J=[s for s in J if have(s)<s['frames']];st=sum(have(s) for s in F['shots']);t0=time.time();R={};bad=[];tries={};last=0;print(f'{tot} frames, {st} already done, {K} shots at a time',flush=True)
    while J or R:
        while J and len(R)<K:
            s=J.pop(0);R[s['name']]=(s,subprocess.Popen([sys.executable,'run.py',s['script'],OUT,'1','1',s['name']],stdout=open(f"log/{s['name']}.txt",'a'),stderr=subprocess.STDOUT))
        time.sleep(1)
        for n,(s,p) in list(R.items()):
            if p.poll() is None:continue
            del R[n]
            if have(s)<s['frames']:
                tries[n]=tries.get(n,0)+1
                if tries[n]<3:J.append(s)
                else:bad.append(n);print('PROBLEM with shot',n,open(f'log/{n}.txt').read()[-900:],flush=True)
        if time.time()-last>15:
            last=time.time();d=sum(have(s) for s in F['shots']);v=(d-st)/max(1,last-t0);print(f'{d}/{tot} frames  {100*d/tot:.0f}%  {v:.1f} frames a second  '+(f'about {(tot-d)/v/60:.0f} min left' if v>.05 and last-t0>40 else 'getting started'),flush=True)
    print('ALL DRAWN' if not bad else f'NOT FINISHED: {bad}',f'in {(time.time()-t0)/60:.1f} min',flush=True);return 1 if bad else 0
if __name__=='__main__':sys.exit(main(int(sys.argv[1]) if len(sys.argv)>1 else lanes()))
