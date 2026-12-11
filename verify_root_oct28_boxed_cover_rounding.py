"""Exact diagnostics for capped doubling with signed CG aggregations.

The universal all-CG assertion is analytic; sampled rows do not replace it.
Unlike the preceding test this includes x_i<=1 and negative normals.
"""
from fractions import Fraction as F
from collections import deque
from pathlib import Path
import random,json


def ceiling(q):return -((-q.numerator)//q.denominator)


def main():
    n=20;d=n-1;mask=(1<<n)-1;queue=deque([1]);seen={1};edges=[]
    while queue:
        S=queue.popleft()
        if S&2:continue
        edge=[g for g in range(1,n) if not(S>>g&1) and all(t>=n or S>>t&1 for t in (2*g,3*g))]
        edges.append(tuple(g-1 for g in edge))
        for g in edge:
            T=(S|S<<g)&mask
            if T not in seen:seen.add(T);queue.append(T)
    certificate=json.loads(Path('scratch-root-oct28-matching-cut-fractional-certificate.json').read_text())
    x=list(map(F,certificate['primal']))
    rows=[(tuple(int(i in E) for i in range(d)),1) for E in edges]
    bounds=[]
    for i in range(d):
        e=tuple(int(j==i) for j in range(d))
        bounds.extend([(e,0),(tuple(-v for v in e),-1)])
    pool=rows+bounds;rng=random.Random(281035);out=[]
    negative=clipped=0
    for depth in range(1,5):
        y=[min(F(1),2*v) for v in x]
        clipped+=sum(2*v>1 for v in x)
        new=[]
        for _ in range(1400):
            denominator=rng.randrange(2,9)
            selected=rng.choices(pool,k=rng.randrange(1,5))+rng.choices(bounds,k=rng.randrange(1,8))
            normal=tuple(ceiling(F(sum(a[i] for a,b in selected),denominator)) for i in range(d))
            beta=F(sum(b for a,b in selected),denominator)
            rhs=ceiling(beta)
            assert sum(a*v for a,v in zip(normal,y))>=rhs
            negative+=any(a<0 for a in normal)
            new.append((normal,rhs))
        pool.extend(new)
        assert all(sum(a*v for a,v in zip(normal,y))>=rhs for normal,rhs in pool)
        out.append(dict(round=depth,sampled_new_rows=len(new),total_rows=len(pool),
                        scan_price=str(sum((n-g)*y[g-1] for g in range(1,n)))))
        x=y
    # Check the face zero-witness argument on arbitrary H,U with H disjoint U.
    facecases=0;forced=0;zero=0
    for _ in range(4000):
        H={i for i in range(d) if rng.randrange(3)==0}
        U={i for i in range(d) if i not in H and rng.randrange(2)==0}
        relevant=[E for E in edges if not set(E)&H]
        obstruction=next((E for E in relevant if set(E)<=U),None)
        if obstruction is not None:
            assert not set(obstruction)&H and set(obstruction)<=U;forced+=1
        else:
            v=[int(i not in U) for i in range(d)]
            assert all(v[i]==1 for i in H)
            assert all(sum(v[i] for i in E)>=1 for E in edges)
            assert sum(v[i] for i in U)==0;zero+=1
        facecases+=1
    assert negative>0 and clipped>0 and forced>0 and zero>0
    result=dict(status='PASS',rounds=out,signed_negative_rows=negative,
                clipped_coordinates=clipped,face_cases=facecases,forced_cases=forced,zero_cases=zero,
                scope='Exact diagnostic samples including upper bounds; universal proof is not numerical')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='rounds'}))


if __name__=='__main__':main()
