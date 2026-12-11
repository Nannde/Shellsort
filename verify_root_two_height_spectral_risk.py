"""Unregistered exact calibration. No registered files or audits are written."""
from itertools import combinations
from fractions import Fraction
from random import Random
from scratch_root_fast_affine_pass import step

def shapes(q):
    for positive in combinations(range(q),q//2):
        positive=set(positive)
        yield tuple(1 if i in positive else -1 for i in range(q))

def corr(f):
    q=len(f)
    return tuple(sum(f[i]*f[(i+s)%q] for i in range(q)) for s in range(q))

def literal(a,g):
    a=list(a);moves=0
    for i in range(g,len(a)):
        z=a[i];j=i
        while j>=g and a[j-g]>z:
            a[j]=a[j-g];j-=g;moves+=1
        a[j]=z
    return a,moves

def main():
    counts=dict(shapes=0,actual_passes=0,covariances=0,protected_core_keys=0)
    for q in range(2,14,2):
        H=4*q;allf=list(shapes(q));data=[]
        for f in allf:
            C=corr(f);K=tuple((q-c)//4 for c in C)
            assert all((q-c)%4==0 for c in C)
            assert sum(K)==q*q//4
            assert Fraction(sum((4*k-q)**2 for k in K),16*q)==Fraction(sum(c*c for c in C),16*q)
            counts['shapes']+=1;data.append((C,K))
            for s in range(q):
                g=H+s;v=[H*a for a in f]
                out,w,rankspan=step(v,g)
                assert w==K[s]
                assert rankspan==(2*H-g)*w
                assert sum(a*a for a in v)-sum(a*a for a in out)==2*g*(2*H-g)*w
                counts['actual_passes']+=1
        if q<=8:
            for C,K in data:
                for D,J in data:
                    covariance=Fraction(sum((4*k-q)*(4*j-q) for k,j in zip(K,J)),16*q)
                    assert covariance==Fraction(sum(c*d for c,d in zip(C,D)),16*q)
                    assert covariance>=0
                    counts['covariances']+=1
    rng=Random(20261017)
    for q in (2,4,6,8,10,12,16,20):
        H=4*q;f=list(next(shapes(q)));rng.shuffle(f);v=[H*a for a in f]
        for s in range(q):
            g=H+s;out,fee,_=step(v,g)
            n=80*q;raw=[i+v[i%q] for i in range(n)]
            finite,moves=literal(raw,g)
            # A single g-pass with range(v)=2H has only disjoint one-lag
            # swaps. At distance 2H from both boundaries it agrees literally.
            core=range(2*H,n-2*H)
            assert all(finite[i]==i+out[i%q] for i in core)
            counts['protected_core_keys']+=len(core)
    print(counts)

if __name__=='__main__':main()
