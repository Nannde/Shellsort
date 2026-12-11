"""All-input actual rank-window accounting for a fixed rough binary word.

Uses the existing exact ordinary two-chain fold, no affine alignment premise.
The measured defect is not assumed small in the worst case.
"""
import json
from random import Random
from scratch_root_oct27_gray_prefix_module import execute


def log3ceil(x):
    ans=0;p=1
    while p<x:
        p*=3;ans+=1
    return ans


def fold(u,g):
    assert abs(u)<=3*g
    return u if abs(u)<=g else (1 if u>0 else -1)*(2*g-abs(u))


def rank_path(chain):
    e=0;u=[-1]
    for index in sorted(range(len(chain)),key=chain.__getitem__):
        e+=1 if index%2==0 else -1
        u.append(2*e-1)
    return u


def stage_word(n,a):
    m=(n+a-1)//a
    g=(m+3)//3
    if g%2==0:g+=1
    tail=[];p=1
    while p<g:
        tail.append(p);p*=3
    return g,list(reversed(tail))


def analyze(original):
    n=len(original);a=1
    while 2*a<n:a*=2
    x=original[:];stages=[];totalW=totalC=totalS=0;total_bound2=0
    while a>=1 and n>1:
        g,tail=stage_word(n,a)
        assert all(x[i]<x[i+2*a] for i in range(max(0,n-2*a)))
        paths=[rank_path(x[r::a]) for r in range(a)]
        folded=[[fold(u,g) for u in p] for p in paths]
        radii=[max(abs(u),abs(v)) for p in folded for u,v in zip(p,p[1:])]
        assert len(radii)==n and all(1<=r<=g for r in radii)
        edge_fee=sum(log3ceil(r) for r in radii)
        bad=sum(r>1 for r in radii)
        assert edge_fee<=bad*log3ceil(g)
        fees=execute(x,[a*g])
        actual_folded=[rank_path(x[r::a]) for r in range(a)]
        assert actual_folded==folded
        W=fees['moves'];C=fees['comparisons'];S=fees['scans']
        assert 2*W<=n
        after_coarse=W
        for h in tail:
            assert all(x[i]<x[i+z] for z in (2*a*h,3*a*h) for i in range(max(0,n-z)))
            fee=execute(x,[a*h]);W+=fee['moves'];C+=fee['comparisons'];S+=fee['scans']
        assert all(x[i]<x[i+a] for i in range(n-a))
        assert 2*(W-after_coarse)<=edge_fee
        assert 2*W<=n+edge_fee
        totalW+=W;totalC+=C;totalS+=S;total_bound2+=n+edge_fee
        stages.append(dict(a=a,q=g,passes=1+len(tail),coarse_moves=after_coarse,
                           moves=W,bad_edges=bad,edge_log_fee=edge_fee))
        a//=2
    assert x==sorted(original)
    assert 2*totalW<=total_bound2
    assert totalC<=totalW+totalS
    return dict(n=n,moves=totalW,comparisons=totalC,scans=totalS,
                move_bound2=total_bound2,stages=stages)


if __name__=='__main__':
    rng=Random(271036);results=[]
    for n in (2,3,5,8,17,32,65,128,257):
        for trial in range(12):
            a=list(range(n));rng.shuffle(a)
            results.append(analyze(a))
    with open('scratch-root-oct27-rank-window-word-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(results=results,scope='all-input identity/bounds; worst window occupation unproved'),f,indent=2)
    print(json.dumps(dict(histories=len(results),stages=sum(len(r['stages']) for r in results),
                         moves=sum(r['moves'] for r in results))))
