"""Actual q-periodic one-pass spatial chip-bank fee diagnostics.

New mutable exploration only. Integer matching updates; no growing bound.
"""
from math import log,ceil
from random import Random


def bank(v):
    q=len(v)
    assert sorted(x%q for x in v)==list(range(q))
    assert all(v[(r+1)%q]+q*(1+int(r==q-1))>v[r] for r in range(q))
    a=[(-x+q-1)//q for x in v]
    pos=[0]*q
    for r,x in enumerate(v):pos[x%q]=r
    E=0.0
    for rank in range(q):
        z=(2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,q))
        assert min(z)>=0 and sum(z)==q+1
        E+=sum(x*log(x) for x in z if x)
        a[pos[rank]]+=1
    return E/(q*q)


def held(v,g):
    q=len(v)
    return all(v[r]<v[(r+g)%q]+q*((r+g)//q) for r in range(q))


def matching_pass(v,g):
    q=len(v);out=list(v);used=set();W=0
    assert held(v,2*g) and held(v,3*g)
    for r in range(q):
        turn,s=divmod(r+g,q);right=v[s]+q*turn
        if v[r]>right:
            assert r not in used and s not in used
            used.update((r,s));out[r]=right;out[s]=v[r]-q*turn;W+=1
    return tuple(out),W


def sample(q,rng):
    # chips mass q encodes actual q-periodic affine entries, distinct from
    # the mass q+1 of a single lower-rank ideal.
    z=[0]*q;sites=rng.sample(range(q),rng.randrange(2,min(12,q)+1))
    for _ in range(q):z[rng.choice(sites)]+=1
    a=[0]
    for r in range(1,q):a.append(a[-1]+1-z[r])
    assert 1+a[-1]-a[0]==z[0]
    return tuple(r-q*a[r] for r in range(q))


if __name__=='__main__':
    import sys
    rng=Random(2026101791)
    for q in tuple(map(int,sys.argv[1:])) or (8,16,32,64,128):
        best=(0,None);zero=None;tested=0
        for trial in range(45):
            v=sample(q,rng);before=bank(v)
            c=q*(q-1)
            gaps=set((q+1,c//2+q//3,c//2+2*q//3))
            gaps.update(rng.randrange(q+1,c) for _ in range(10))
            for g in sorted(gaps):
                if not (held(v,2*g) and held(v,3*g)):continue
                out,W=matching_pass(v,g)
                if not W:continue
                delta=before-bank(out);fee=W/q;tested+=1
                assert delta>=-1e-10
                if delta<1e-10:zero=(trial,g,W);break
                ratio=fee*fee/delta
                if ratio>best[0]:best=(ratio,dict(trial=trial,g=g,W=W,bank_drop_per_key=delta))
            if zero:break
        print(dict(q=q,nonzero_actual_passes=tested,max_ratio_found=best,
                   zero_witness=zero,scope='periodic samples only, no uniform fee bound'),flush=True)
