"""Independent root checks of the reflected unimodal affine domain.
The tested theorem is shape preservation, not a multiband amplitude floor.
"""
import itertools,json,random,hashlib
from pathlib import Path
from verify_agent_affine_closed_cost_61 import cycles_fold as fold
from verify_agent_affine_nested_anchor_search_61 import reflection_source,unimodal

def check(v,q,counts):
    d=len(v);diff=[v[(a+1)%d]-v[a] for a in range(d)]
    if not unimodal(v):return
    if min(diff)>=-2*q:
        out=fold(v,q)
        assert unimodal(out),(v,q,out)
        counts['positive_domain_passes']+=1
    qneg=q-2 if q>2 else d-1
    if qneg>0 and qneg%d==d-1 and max(diff)<=2*qneg:
        out=fold(v,qneg)
        assert unimodal(out),(v,qneg,out)
        counts['negative_domain_passes']+=1

def main():
    counts=dict(exhaustive_windows=0,random_windows=0,positive_domain_passes=0,
                negative_domain_passes=0,reflected_passes=0,inert_prefix_passes=0)
    for d in (3,4,5):
        for pi in itertools.permutations(range(d)):
            for prefix in itertools.product((-1,0,1),repeat=d-1):
                k=(*prefix,-sum(prefix));v=[pi[a]-a+d*k[a] for a in range(d)]
                counts['exhaustive_windows']+=1
                for q in (1,d+1,2*d+1):check(v,q,counts)
    rng=random.Random(202610117)
    for d in (6,8,16,32):
        for _ in range(2500):
            pi=list(range(d));rng.shuffle(pi)
            k=[rng.randrange(-3,4) for a in range(d-1)];k.append(-sum(k))
            v=[pi[a]-a+d*k[a] for a in range(d)]
            counts['random_windows']+=1
            check(v,d*rng.randrange(1,8)+1,counts)
    for d in (4,8,16,32):
        m=1024*d;v=reflection_source(m,d);C=d//2-1
        for q in (m-1,m+1,2*m-1,2*m+1,3*m):
            assert fold(v,q)==v
            counts['inert_prefix_passes']+=1
        for _ in range(250):
            s=rng.choice((1,d-1));q=d*rng.randrange(1,2048)+s
            v=fold(v,q)
            assert all(v[a]+v[(C-a)%d]==0 for a in range(d))
            counts['reflected_passes']+=1
    result=dict(all_checks_passed=True,counts=counts,seed=202610117,
                scope='exact reflection and unimodality preservation; no quantitative reserve')
    Path('scratch-root-affine-reflected-domain-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
