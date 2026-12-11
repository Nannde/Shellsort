"""Independent exact semigroup postconditions and paid ordinary replay.

Pure output only. Does not rewrite registered artifacts or claim a fee gain.
"""
from heapq import heappush,heappop
from random import Random
from importlib.util import spec_from_file_location,module_from_spec

spec=spec_from_file_location('SWEEP','scratch-route-global-word-continuation-residue-sweep.py')
SWEEP=module_from_spec(spec);spec.loader.exec_module(SWEEP)

def apery(q,gens):
    dist=[None]*q;dist[0]=0;queue=[(0,0)]
    while queue:
        x,r=heappop(queue)
        if x!=dist[r]:continue
        for g in gens:
            y=x+g;s=y%q
            if dist[s] is None or y<dist[s]:dist[s]=y;heappush(queue,(y,s))
    assert all(v is not None for v in dist)
    return tuple(dist)

def check():
    cases=passes=histories=0;rng=Random(2026101782)
    for J in range(1,9):
        q=2**J
        for b in(1,2,3,5,8,13):
            R=b*q+1;data=SWEEP.build(q,b=b);gens=[q,R]
            for r,g,_,_ in data['trace']:
                w=apery(q,gens)
                assert g%q==r and g<w[r]
                assert all(h>=w[h%q]for h in(2*g,3*g))
                for h in range(r,g,q):
                    assert not all(k>=w[k%q]for k in(2*h,3*h))
                gens.append(g);passes+=1
            w=apery(q,gens)
            assert w==data['apery']
            assert max(w)-q+1<=J*R
            cases+=1
            if q<=16:
                for n in(3*q,5*q+1,2*q*q+3):
                    x=list(range(n));rng.shuffle(x)
                    def do(g):
                        for i in range(g,n):
                            v=x[i];j=i
                            while j>=g and x[j-g]>v:x[j]=x[j-g];j-=g
                            x[j]=v
                    do(q);do(R)
                    for g in data['word']:
                        assert all(x[i]<x[i+h]for h in(2*g,3*g)for i in range(n-h))
                        do(g)
                    assert all(x[i]<x[i+g]for g in range(data['conductor'],n)if g>0 for i in range(n-g))
                    histories+=1
    print(dict(exact_semigroup_sweeps=cases,literal_fundamental_acquisitions=passes,
               actual_paid_ordinary_histories=histories,
               scope='conductor and matching-parent verification only; no small-moves assertion'))

if __name__=='__main__':check()
