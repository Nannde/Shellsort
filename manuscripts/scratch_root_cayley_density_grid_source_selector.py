"""Polynomial exact density-grid selector for the full common Cayley cone.

Approximation guarantee proved in384, not a Shellsort algorithm cost upper.
Reuses frozen383 exact expectation/conditional-selection implementation.
"""
from fractions import Fraction
from scratch_root_distance_ball_source_selection import expected_inventory,select_source


def select_density_grid(D,N):
    d=len(D);q=N//d;assert d>=2 and q>=2
    for r in range(d):
        assert D[r]==[D[0][(s-r)%d] for s in range(d)],'Cayley premise required'
    t=1+(d-1).bit_length()
    values=[]
    for j in range(t):
        p=Fraction(1,2*(1<<j));mean=expected_inventory(D,N,p)
        values.append((mean,p))
    mean,p=max(values,key=lambda v:v[0])
    selection=select_source(D,N,p)
    ordered=sorted([v for v in D[0] if v is not None])
    radius=q if len(ordered)<=d//2 else min(q,ordered[d//2])
    assert selection['inventory']>=mean
    assert Fraction(q*d*d*radius,128*t)<=mean
    return dict(N=N,d=d,densityCount=t,halfCoverCappedRadius=radius,
                guaranteedFullConeApproximationDenominator=192*t,
                densityExpectations=[dict(p=str(prob),mean=str(avg)) for avg,prob in values],
                selection=selection,
                scope='Complete common-cone finite inventory within proved logarithmic factor; no actual cost upper')
