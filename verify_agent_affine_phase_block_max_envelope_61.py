"""Exact generic phase-block count audit; not a multiband theorem."""
import json,random
from pathlib import Path

def check(v,q,P):
    d=len(v);circle=d*q
    w=[q*j-v[j]+v[0] for j in range(P+1)]
    assert all(abs(b-a)<=q for a,b in zip(w,w[1:]))
    lo=min(w);hi=max(w);assert hi-lo<circle
    A=0;running=w[0]
    for x in w[1:]:A=max(A,x-running);running=min(running,x)
    negative=[v[j]-v[(j+1)%d] for j in range(P,d)]
    assert min(negative)>=0
    eta=max(0,max(negative)-q)
    vertices=[]
    for a in range(d):
        base=q*a-v[a]+v[0]
        lift=base+((lo-base)//circle)*circle
        if lift<lo:lift+=circle
        if lift<=hi:vertices.append(lift)
    assert len(set(vertices))==len(vertices)
    vertices.sort();pairs=0;maxexcess=None
    for i,x in enumerate(vertices):
        for j in range(i+1,len(vertices)):
            z=vertices[j]-x;n=j-i
            lhs=4*z-2*q*n;rhs=max(2*A,8*q+eta*d)
            assert lhs<=rhs,(v,q,P,w,vertices,i,j,lhs,rhs)
            pairs+=1
    return pairs,A,eta

def main():
    rng=random.Random(2026101162);checked=pairs=nonzero=0;rows=[]
    for d in (4,8,16,32,64):
        local=0;localpairs=0
        for _ in range(4000):
            P=rng.randrange(1,d)
            # Arbitrary weakly unimodal integer affine vector with identity residues.
            rise=sorted([0]+[rng.randrange(0,100000) for _ in range(P-1)]+[100000])
            fall=sorted([rng.randrange(0,100000) for _ in range(d-P-1)],reverse=True)
            h=rise+fall
            v=[d*x-sum(h) for x in h]
            # X_a=a+v_a has distinct residues mod d.
            positive=max(v[a+1]-v[a] for a in range(P))
            q=max(1,(positive+1)//2);q+=(d-1-q)%d
            count,A,eta=check(v,q,P)
            checked+=1;pairs+=count;local+=1;localpairs+=count;nonzero+=eta>0
        rows.append(dict(d=d,windows=local,phase_endpoint_pairs=localpairs))
        print(rows[-1],flush=True)
    audit=dict(seed=2026101162,generic_not_source_orbit=True,windows=checked,
               phase_endpoint_pairs=pairs,positive_falling_cap_excess_windows=nonzero,rows=rows)
    Path('scratch-agent-affine-phase-block-max-envelope-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(json.dumps(audit,indent=2))

if __name__=='__main__':main()
