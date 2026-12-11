"""Complete same-input prefix/suffix costs, not isolated closure prices."""
import json
from scratch_root_oct26_apery_compression import search
from scratch_root_oct26_staircase_compiler import Staircase
from scratch_root_oct26_joint_binary_history import source,insertion,run


def complete_word(q):
    result=search(q,1.3,mode='genus')
    word=result['word'][:]
    state=Staircase(q)
    for g in word:
        state=state.acquire(g)
    conductor=state.stats()[0]
    candidates=set()
    a=1
    while a<conductor:
        g=a
        while g<conductor:
            candidates.add(g)
            g*=3
        a*=2
    suffix=[]
    for g in sorted(candidates,reverse=True):
        if g>=state.apery(g%q):
            continue
        state=state.acquire(g)
        suffix.append(g)
    assert state.stats()[0]==0
    return word,suffix,conductor


def actual(q,factor=4):
    prefix,suffix,c=complete_word(q)
    n=factor*q*q
    a=source(n,q)
    phases=[]
    for label,word in [('prefix',prefix),('suffix',suffix)]:
        fees=[]
        for g in word:
            assert all(a[i]<a[i+k] for k in (2*g,3*g) for i in range(max(0,n-k)))
            w,cc=insertion(a,g)
            assert w<=n//2
            fees.append([g,w,cc])
        phases.append(dict(label=label,passes=len(word),moves=sum(f[1] for f in fees),
                           comparisons=sum(f[2] for f in fees),fees=fees))
    assert a==list(range(n))
    baseline=run(q,factor)
    return dict(q=q,n=n,prefix_conductor=c,phases=phases,
                moves=sum(p['moves'] for p in phases),
                comparisons=sum(p['comparisons'] for p in phases),
                binary_moves=baseline['moves'],binary_comparisons=baseline['comparisons'],
                scope='exact same ordinary input, full sorting and all acquisitions paid; finite only')


if __name__=='__main__':
    results=[]
    for q in (16,32,64,128):
        r=actual(q)
        results.append(r)
        print(json.dumps({k:v for k,v in r.items() if k!='phases'}),flush=True)
    with open('scratch-root-oct26-prefix-actual-completion-lab.json','w',encoding='utf-8') as f:
        json.dump(results,f,indent=2)
