"""Exact generic reflected-core cone and domain audit; not a full-word claim."""
import json,random
from pathlib import Path
from verify_agent_affine_long_anchor_orbit_61 import fold

def rising(v):
    d=len(v)
    if max(v)==min(v):return []
    start=next(a for a in range(d) if v[a]==min(v) and v[(a+1)%d]>v[a])
    result=[start]
    while v[result[-1]]!=max(v):result.append((result[-1]+1)%d)
    return result

def coredefect2(v,Q):
    path=rising(v)[1:-1];running=best=0
    for a,b in zip(path,path[1:]):
        running=max(0,running+Q-2*(v[b]-v[a]));best=max(best,running)
    return best

def check(v,q):
    d=len(v);Q=2*q+1;path=rising(v);P=len(path)-1
    assert P%2==1
    a0=path[0];w=[q*j-v[a]+v[a0] for j,a in enumerate(path)]
    assert all(abs(b-a)<=q for a,b in zip(w,w[1:]))
    E=w[-1];oldD2=coredefect2(v,Q)
    eta=max(0,max(v[a]-v[(a+1)%d] for a in range(d))-q)
    out=fold(v,q);newD2=coredefect2(out,q)
    # Multiply RC1 by four for exact arithmetic, avoiding quarter units.
    assert 2*newD2<=max(oldD2,12*q+d*eta),(v,q,out,oldD2,newD2,eta)
    if E>=0 and P>=3:
        lo=min(w[1:-1]);hi=max(w[1:-1]);circle=d*q
        for a in rising(out)[1:-1]:
            base=q*(a-a0)-out[a]+v[a0]
            lift=base+((lo-base)//circle)*circle
            if lift<lo:lift+=circle
            assert lift<=hi,(v,q,out,path,rising(out),E,lo,hi,base)
    return E>=0,eta>0,newD2/(2*q)

def main():
    rng=random.Random(2026101163);rows=[];count=positive=excess=0
    for d in (4,8,16,32,64):
        local=0;maxdefect=0
        for _ in range(5000):
            P=rng.randrange(d//2)*2+1;L=d-P
            hp=[rng.randrange(0,100000) for _ in range(P//2)]
            hn=[rng.randrange(0,100000) for _ in range(L//2)]
            pos=hp+[rng.randrange(1,100000)]+hp[::-1]
            neg=hn+[rng.randrange(1,100000)]+hn[::-1]
            S=sum(pos);T=sum(neg)
            rp=[d*T*w for w in pos];rn=[-d*S*w for w in neg]
            R=sum(rp);v=[-R//2];value=v[0]
            for edge in (rp+rn)[:-1]:value+=edge;v.append(value)
            assert sum(v)==0 and all(v[a]+v[(P-a)%d]==0 for a in range(d))
            q=max(1,(max(rp)+1)//2);q+=(d-1-q)%d
            p,e,defect=check(v,q)
            local+=1;count+=1;positive+=p;excess+=e;maxdefect=max(maxdefect,defect)
        rows.append(dict(d=d,windows=local,max_new_core_defect_over_q=maxdefect))
        print(rows[-1],flush=True)
    audit=dict(seed=2026101163,generic_not_source_orbit=True,windows=count,
               nonnegative_endpoint_net_windows=positive,positive_falling_excess_windows=excess,rows=rows)
    Path('scratch-agent-affine-trimmed-rising-max-cone-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(json.dumps(audit,indent=2))

if __name__=='__main__':main()
