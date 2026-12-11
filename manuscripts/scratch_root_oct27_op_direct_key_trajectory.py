"""Same-key actual trajectories of the entire OP direct word.

Classical two-sorted merge identity, not a new asymptotic theorem.
No random-word averaging or independent per-pass worst inputs.
"""
import importlib.util
from pathlib import Path
from random import Random
from collections import Counter
import json


def load():
    spec=importlib.util.spec_from_file_location('op','scratch-agent-oct27-global-build-odd-parent-geometric-package.py')
    op=importlib.util.module_from_spec(spec);spec.loader.exec_module(op);return op


def positions(a):
    p=[0]*len(a)
    for i,v in enumerate(a):p[v]=i
    return p


def track(a,g):
    n=len(a);before=positions(a);motion=[0]*n;counts=[0]*n;w=c=0
    for i in range(g,n):
        j=i
        while j>=g:
            c+=1
            if a[j-g]<a[j]:break
            large,small=a[j-g],a[j]
            assert motion[large]>=0 and motion[small]<=0
            motion[large]+=g;motion[small]-=g
            counts[large]+=1;counts[small]+=1
            a[j-g],a[j]=a[j],a[j-g];w+=1;j-=g
    after=positions(a)
    assert motion==[b-a for a,b in zip(before,after)]
    assert 2*g*w==sum(map(abs,motion))
    return w,c,max(0,n-g),motion,counts


def source(n,H,rng,kind):
    if kind=='reverse':x=list(reversed(range(n)))
    elif kind=='random':x=list(range(n));rng.shuffle(x)
    else:
        # An ordinary linear extension of the actual H,H+1 position poset.
        incoming=[int(i>=H)+int(i>=H+1) for i in range(n)]
        ready=[i for i in range(n) if incoming[i]==0];x=[0]*n
        for rank in range(n):
            index=max(range(len(ready)),key=lambda j:ready[j]) if kind=='rightmost' else rng.randrange(len(ready))
            p=ready.pop(index);x[p]=rank
            for d in (H,H+1):
                if p+d<n:
                    incoming[p+d]-=1
                    if incoming[p+d]==0:ready.append(p+d)
        return x,0
    op=load();fee=0
    for g in (H,H+1):fee+=sum(op.rawpass(x,g))
    return x,fee


def main():
    op=load();rng=Random(271038);histories=[];totals=Counter()
    for h in range(3,8):
        for t in sorted({3,min(h,5),h}):
            pg=op.construct(h,t);H=1<<h;n=4*H*H+3
            for kind in ('reverse','random','rightmost','extension'):
                a,prefix=source(n,H,rng,kind)
                oldsign=[0]*n;changes=[0]*n;totalsteps=[0]*n;rows=[]
                for idx,(g,_,_,_,_) in enumerate(pg['modules']):
                    assert op.held(a,2*g) and op.held(a,pg['ell']*g)
                    w,c,s,motion,steps=track(a,g)
                    changed=0
                    for key,delta in enumerate(motion):
                        if delta:
                            sign=1 if delta>0 else -1
                            if oldsign[key] and oldsign[key]!=sign:changes[key]+=1;changed+=1
                            oldsign[key]=sign
                        totalsteps[key]+=steps[key]
                    rows.append({'row':idx//h+1,'valuation':h-1-idx%h,'gap':g,'moves':w,'comparisons':c,'scans':s,
                                 'reversing_keys':changed,'max_runner_steps':max(steps,default=0)})
                    for name,value in zip(('moves','comparisons','scans'),(w,c,s)):totals[name]+=value
                    totals['passes']+=1
                histories.append({'h':h,'t':t,'n':n,'kind':kind,'separately_paid_entry':prefix,
                                  'rows':rows,'direction_reversals':sum(changes),'max_key_reversals':max(changes),
                                  'max_key_total_steps':max(totalsteps),'word_moves':sum(r['moves'] for r in rows)})
                totals['histories']+=1
    out={'counts':dict(totals),'histories':histories,
         'scope':'Exact same-key one-sided motion and whole direct history; classical identity verified, no global rate inferred.'}
    Path(__file__).with_name('scratch-root-oct27-op-direct-key-trajectory-lab.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps({'counts':dict(totals),'last_cases':[{k:v for k,v in r.items() if k!='rows'} for r in histories[-4:]]}),flush=True)


if __name__=='__main__':main()
