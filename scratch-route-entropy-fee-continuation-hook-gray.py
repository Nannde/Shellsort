"""Same actual Gray orbit: hook rank-edge dual calibration in swapped anchor.

Only numeric diagnostics; no theorem is inferred from finite residuals.
"""
from importlib.util import spec_from_file_location,module_from_spec
from math import log
from random import Random


def load(name,file):
    s=spec_from_file_location(name,file);m=module_from_spec(s);s.loader.exec_module(m);return m
G=load('gray','scratch-route-global-word-continuation-gray-word.py')
T=load('tree','scratch-route-entropy-fee-continuation-tree-lift.py')


def hooks(a):
    m=len(a);pa=T.parents(a);sz=[1]*m;root=a.index(min(a));order=[(root+j)%m for j in range(m)]
    for r in reversed(order):
        if pa[r] is not None:sz[pa[r]]+=sz[r]
    return sum(log(x) for x in sz)


def run(q,trials=100):
    rng=Random(q+2026101787);word=G.build(q)['word'];best={s:(-1,None) for s in (-1,0,1)}
    for tr in range(trials):
        z=[0]*(q+1)
        if tr==0:z[0]=q
        else:
            sites=rng.sample(range(q+1),rng.randint(2,min(q,16)))
            for _ in range(q):z[rng.choice(sites)]+=1
        a=T.counts(z);base=hooks(a)
        ids=[r for r,x in enumerate(z) if x];pos=ids[:];fees=[0]*len(ids)
        initial=[]
        for r in ids:initial.append(hooks(tuple(v+(j==r) for j,v in enumerate(a)))-base)
        for g in word:
            m=q+1;t,s=divmod(g,m)
            e=tuple(a[j]-a[(j-s)%m]-t-(j<s) for j in range(m));u=tuple(max(0,x) for x in e)
            for j,r in enumerate(pos):
                left=e[r]>=0;right=e[(r+s)%m]>0;assert not(left and right)
                fees[j]+=left;pos[j]=(r-s*left+s*right)%m
            a=tuple(a[j]-u[j]+u[(j+s)%m] for j in range(m))
        base=hooks(a)
        for j,r in enumerate(pos):
            final=hooks(tuple(v+(i==r) for i,v in enumerate(a)))-base
            for sign in (-1,0,1):
                residual=fees[j]-initial[j]+sign*final
                if residual>best[sign][0]:best[sign]=(residual,dict(trial=tr,fee=fees[j],initial=initial[j],final=final,sign=sign))
    print(dict(q=q,passes=len(word),max_hook_residual=best,over_log={s:v[0]/log(q) for s,v in best.items()}),flush=True)


def census(q):
    from collections import deque,Counter
    m=q+1;word=G.build(q)['word'];start=(0,)*m
    states=[start];index={start:0};todo=deque([0]);best=(-1,None);count=0
    normalized_max=(-1,None);histo=Counter()
    while todo:
        a=states[todo.popleft()];z=T.chips(a);base=hooks(a)
        for r,x in enumerate(z):
            if not x:continue
            raw=tuple(v+(j==r) for j,v in enumerate(a))
            assert T.held(raw,q)
            b=raw[1:]+(raw[0]-1,);common=min(b);b=tuple(v-common for v in b)
            if b not in index:index[b]=len(states);states.append(b);todo.append(index[b])
            d=hooks(raw)-base;aa=a;rr=r;f=0
            for g in word:
                aa,rr,action=T.pass_marked(aa,rr,g);f+=action=='L'
            residual=f-d;count+=1
            histo[f]+=1
            if residual>best[0]:best=(residual,dict(state=a,residue=r,fee=f,hookedge=d))
    print(dict(exact_gray_q=q,states=len(states),edges=count,best_hook_dual_residual=best,
               residual_over_log=best[0]/log(q),fee_histogram=dict(sorted(histo.items()))),flush=True)


if __name__=='__main__':
    import sys
    if '--census' in sys.argv:
        for q in tuple(map(int,sys.argv[1:-1])):census(q)
    else:
        for q in tuple(map(int,sys.argv[1:])) or (8,16,32,64,128):run(q)
