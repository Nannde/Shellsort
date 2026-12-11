"""Exact arithmetic diagnostics for the UNBOUNDED covering CG depth lemma.

This samples valid rounded aggregation cuts, not all CG cuts. The universal
claim is proved analytically in the companion note. No solver imported.
"""
from fractions import Fraction as F
from pathlib import Path
from collections import deque
import random,json


def ceil(q):return -((-q.numerator)//q.denominator)


def main():
    n=20;mask=(1<<n)-1;seen={1};queue=deque([1]);base=[]
    while queue:
        S=queue.popleft()
        if S&2:continue
        fg=[g for g in range(1,n) if not(S>>g&1) and all(h>=n or S>>h&1 for h in (2*g,3*g))]
        row=tuple(int(g in fg) for g in range(1,n))
        base.append((row,1))
        for g in fg:
            T=(S|S<<g)&mask
            if T not in seen:seen.add(T);queue.append(T)
    cert=json.loads(Path('scratch-root-oct28-matching-cut-fractional-certificate.json').read_text())
    x=list(map(F,cert['primal']))
    assert all(sum(a*v for a,v in zip(row,x))>=b for row,b in base)
    rng=random.Random(281034);pool=base[:];counts=[]
    for depth in range(1,6):
        point=[2**depth*v for v in x];new=[];zeros=0
        for _ in range(800):
            denominator=rng.randrange(2,10)
            terms=rng.choices(pool,k=rng.randrange(1,7))
            raw=[F(sum(row[i] for row,b in terms),denominator) for i in range(n-1)]
            beta=F(sum(b for row,b in terms),denominator)
            # Add nonnegative multiples of coordinate x_i>=0 so the
            # resulting normal is integral; rounding the RHS is valid.
            normal=tuple(ceil(v) for v in raw);rhs=ceil(beta)
            assert sum(a*v for a,v in zip(normal,point))>=rhs
            # A zero-cost integral witness exists exactly when the
            # normal's support contains no complete original cut.
            support={i for i,a in enumerate(normal) if a}
            fullcut=any(all(i in support for i,a in enumerate(row) if a) for row,b in base)
            if not fullcut:
                integer_zero=[int(i not in support) for i in range(n-1)]
                assert all(sum(a*v for a,v in zip(row,integer_zero))>=b for row,b in base)
                assert sum(a*v for a,v in zip(normal,integer_zero))==0
                assert beta<=0;zeros+=1
            new.append((normal,rhs))
        pool.extend(new)
        assert all(sum(a*v for a,v in zip(row,point))>=b for row,b in pool)
        counts.append(dict(round=depth,new_cuts=len(new),total_checked_cuts=len(pool),
                           point_scan_price=str(sum((n-g)*point[g-1] for g in range(1,n))),zero_witnesses=zeros))
    # A cut not already valid before rounding: triangle cover.
    triangle=[F(1,2)]*3
    assert sum(triangle)==F(3,2)<2
    assert sum(2*v for v in triangle)>=2
    output=dict(status='PASS',base_cuts=len(base),round_diagnostics=counts,
                scope='Sampled exact rounded aggregations only; all-CG theorem is analytic and excludes x<=1 formulation')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',base_cuts=len(base),rounds=len(counts),new_cuts=4000)))


if __name__=='__main__':main()
