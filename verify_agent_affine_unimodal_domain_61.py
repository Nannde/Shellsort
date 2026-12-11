"""Audit the geometric unimodality lemma and the exact reflected source."""
import itertools,json,random
from pathlib import Path
from verify_agent_affine_long_anchor_orbit_61 import fold
from verify_agent_affine_nested_anchor_search_61 import reflection_source,unimodal

def hypothesis(v,q):
    d=len(v);s=q%d
    if s not in (1,d-1) or not unimodal(v):return False
    # Every falling increment in the residue-cycle orientation is >=-2q.
    return all(v[(a+s)%d]-v[a]>=-2*q for a in range(d))

def main():
    exhaustive=0;raw=0;random_cases=0;rng=random.Random(61)
    for d in (4,5):
        heights=[h for h in itertools.product((-1,0,1),repeat=d) if sum(h)==0]
        for pi in itertools.permutations(range(d)):
            for h in heights:
                v=[pi[a]-a+d*h[a] for a in range(d)];raw+=1
                for q in (1,d-1,d+1,2*d-1,2*d+1):
                    if not hypothesis(v,q):continue
                    assert unimodal(fold(v,q));exhaustive+=1
    for d in (8,16,32):
        for _ in range(20000):
            peak=rng.randrange(1,d-1)
            h=[0]+sorted(rng.randrange(1,100) for _ in range(peak-1))+[100]
            h+=sorted((rng.randrange(1,100) for _ in range(d-peak-2)),reverse=True)+[0]
            v=[d*x-sum(h) for x in h]
            diffs=[v[(a+1)%d]-v[a] for a in range(d)]
            s=rng.choice((1,d-1))
            oriented=[s*x for x in diffs]
            q=(-min(oriented)+1)//2;q+=((s-q)%d)
            if q<=0:q+=d
            assert hypothesis(v,q) and unimodal(fold(v,q));random_cases+=1
    source_checks=0
    for d in (4,8,16,32):
        m=64*d;v=reflection_source(m,d)
        for g in range(m-1,3*m):
            if g%d not in (0,1,d-1):continue
            assert all(g+v[(a+g)%d]-v[a]>0 for a in range(d));source_checks+=1
    # A real failure when the falling slope hypothesis is omitted.
    bad=[-263,-191,-79,-15,217,537,57,-263];q=97;out=fold(bad,q)
    assert unimodal(bad) and not unimodal(out) and not hypothesis(bad,q)
    audit=dict(exhaustive_affine_windows=raw,exhaustive_admissible_q_checks=exhaustive,
               random_admissible_unimodal_q_checks=random_cases,inert_source_lag_checks=source_checks,
               omitted_slope_counterexample=dict(v=bad,q=q,out=out))
    Path('scratch-agent-affine-unimodal-domain-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(json.dumps(audit,indent=2))

if __name__=='__main__':main()
