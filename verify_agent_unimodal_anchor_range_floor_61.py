"""Finite checks of the independently proved one-pass anchor range floor."""
import json,random
from pathlib import Path
from verify_agent_affine_long_anchor_orbit_61 import fold
from verify_agent_affine_nested_anchor_search_61 import unimodal

def main():
    rng=random.Random(61);cases=0;nontrivial=0;minimum=None
    for d in (8,16,32,64,128):
        for _ in range(2000):
            peak=rng.randrange(1,d-1)
            h=[0]+sorted(rng.randrange(1,10000) for _ in range(peak-1))+[10000]
            h+=sorted((rng.randrange(1,10000) for _ in range(d-peak-2)),reverse=True)+[0]
            v=[d*x-sum(h) for x in h]
            diffs=[v[(a+1)%d]-v[a] for a in range(d)]
            q=max(-min(diffs),(max(diffs)+1)//2);q+=((d-1-q)%d)
            out=fold(v,q);R=max(v)-min(v);Rp=max(out)-min(out)
            assert unimodal(v) and unimodal(out) and 2*Rp>=R-10*q
            cases+=1;nontrivial+=R>10*q
            minimum=(Rp/R if minimum is None else min(minimum,Rp/R))
    # Broad near-factor-two examples, with arbitrary-key ties broken by residue.
    broad=[]
    for d in (64,128,256,1024):
        unit=100000;q=d*unit-1;h=d//3;c=unit-4
        H=[2*a if a<=h else max(0,3*h-a) for a in range(d)]
        order=sorted(range(d),key=lambda a:(-H[a],a));pi=[0]*d
        for j,a in enumerate(order):pi[a]=j
        v=[d*c*H[a]+pi[a]-a-c*sum(H) for a in range(d)]
        out=fold(v,q);R=max(v)-min(v);Rp=max(out)-min(out)
        assert unimodal(v) and unimodal(out) and 2*Rp>=R-10*q
        broad.append(dict(d=d,q=q,R=R,Rpost=Rp,ratio=Rp/R))
    q=7;v=[0,0,-q,q];out=fold(v,q)
    assert out==[0]*4
    audit=dict(general_unimodal_checks=cases,nontrivial_positive_floor_checks=nontrivial,
               minimum_observed_range_ratio=minimum,broad_examples=broad,
               finite_additive_term_example=dict(v=v,q=q,out=out))
    Path('scratch-agent-unimodal-anchor-range-floor-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(json.dumps(audit,indent=2))

if __name__=='__main__':main()
