"""Independent symbolic and integer audit of the six-region actual-tail proof."""
from fractions import Fraction as Q
from itertools import product
from random import Random
import sympy as sp


def potential(x, k):
    a, b, c, d = x
    if a + b < c + d:
        a, b, c, d = c, d, a, b
    value = Q(3 * k * k, 2) + Q(-a*a+c*c+b*b+d*d, 4)
    value -= Q(a*b+a*c+a*d+b*c+c*d-b*d, 2)
    if a < c:
        value += (a-c)*(c-b+d)
    elif b < d:
        value += Q((b-d)**2, 2)
    return value


def symbolic():
    a,b,c,d,k = sp.symbols('a b c d k', real=True)
    delta = a+b-c-d
    u0 = sp.Rational(3,2)*k*k+(-a*a+c*c+b*b+d*d)/4
    u0 -= (a*b+a*c+a*d+b*c+c*d-b*d)/2
    u2 = u0+(a-c)*(c-b+d)
    u4 = u0+(b-d)**2/2
    expected = ((c+d-b,c-b,0,c-b), (0,a-b,2*c-a-b+d,2*c-a-b),
                (c+d-b,c+d-2*b,0,c-d))
    for u, row in zip((u0,u2,u4), expected):
        for variable,reward,residual in zip((a,b,c,d),(b,0,d,0),row):
            assert sp.expand(-sp.diff(u,variable)-delta/2-reward-residual)==0
    swapped = {a:c,b:d,c:a,d:b}
    assert sp.expand(u2-u4.xreplace(swapped)+delta**2/2)==0
    assert sp.expand(u4-u2.xreplace(swapped)-delta**2/2)==0
    assert sp.expand(u2-u0).subs(a,c)==0
    assert sp.expand(u4-u0).subs(b,d)==0
    return 16


def permitted(x, k):
    a,b,c,d=x
    return (all(0<=v<=k for v in x) and b<=a and d<=c and d<=a and b<=c+1)


def shifted(x):
    a,b,c,d=x
    return a,b,c+1,d


def graph_edges():
    edges=0
    for k in range(1,13):
        assert potential((0,0,1,0),k)-potential((k,k,k+1,k),k)==Q(3*k*k,2)+2*k
        for x in product(range(k+1),repeat=4):
            if not permitted(x,k):continue
            for axis in range(4):
                y=list(x);y[axis]+=1
                if not permitted(y,k):continue
                left=x[0]+x[1]-x[2]-x[3]-1
                right=y[0]+y[1]-y[2]-y[3]-1
                gain=x[1] if axis==0 else x[3] if axis==2 else 0
                # On an integer unit edge absolute imbalance has no interior kink.
                integral=Q(abs(left)+abs(right),4)
                assert potential(shifted(x),k)-potential(shifted(y),k)>=integral+gain
                edges+=1
    return edges


def shell(values,gap):
    values=list(values);moves=comparisons=0
    for end in range(gap,len(values)):
        key=values[end];at=end
        while at>=gap:
            comparisons+=1
            if values[at-gap]<key:break
            values[at]=values[at-gap];at-=gap;moves+=1
        values[at]=key
    assert moves<=comparisons<=moves+len(values)-gap
    return values,moves,comparisons


def all_input():
    rng=Random(2026101004);checks=0
    for k in range(2,65):
        for _ in range(10):
            values=list(range(4*k));rng.shuffle(values)
            prefix=total=cmp=0
            for gap in (2*k+1,2*k,2,1):
                values,m,c=shell(values,gap)
                total+=m;cmp+=c
                if gap>2:prefix+=m
            assert values==list(range(4*k))
            assert prefix<=4*k-1
            assert total<=Q(7*k*k,2)+5*k-2
            assert cmp<=Q(7*k*k,2)+17*k-6
            checks+=1
    return checks


if __name__=='__main__':
    print({'symbolic_derivative_and_boundary_identities':symbolic(),
           'exact_rational_relaxation_edges':graph_edges(),
           'arbitrary_full_word_inputs':all_input(),'passed':True})
