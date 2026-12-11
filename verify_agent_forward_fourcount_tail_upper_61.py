"""Exact forward-potential checks, independent of the backward certificate."""

from fractions import Fraction as F
from itertools import product
from random import Random

PAIRS = [(i,j) for i in range(4) for j in range(i,4)]
COEFFS = [
    (0,1,0,0,F(1,2),-1,-1,0,1,0),
    (0,1,0,0,F(-1,2),0,0,0,0,0),
    (F(1,2),1,-1,-1,F(1,2),-1,-1,F(1,2),2,0),
    (F(1,2),2,-1,-1,0,-1,-1,F(1,2),1,F(1,2)),
    (0,0,0,0,0,0,0,0,1,F(-1,2)),
    (0,1,0,-1,0,0,-1,0,1,F(1,2)),
]


def cells(x):
    a,b,c,d = x
    z = a+b-c-d
    out = []
    if z >= 0:
        if a >= c and b >= d: out.append(0)
        if a >= c and b <= d: out.append(1)
        if a <= c and b >= d: out.append(2)
    if z <= 0:
        if a >= c and b <= d: out.append(3)
        if a <= c and b >= d: out.append(4)
        if a <= c and b <= d: out.append(5)
    assert out
    return out


def polynomial(x, cell):
    return sum(coef*x[i]*x[j] for coef,(i,j) in zip(COEFFS[cell],PAIRS))


def potential(x):
    values = [polynomial(x,cell) for cell in cells(x)]
    assert len(set(values)) == 1
    return values[0]


def derivative(x,cell,z):
    return sum(coef*((i==z)*x[j]+(j==z)*x[i])
               for coef,(i,j) in zip(COEFFS[cell],PAIRS))


def continuous_profit(x,z):
    a,b,c,d = x
    delta = a+b-c-d
    gain = max(delta,0) if z < 2 else max(-delta,0)
    if z == 0: gain -= a-b
    if z == 2: gain -= c-d
    return gain


def check_derivatives(x):
    a,b,c,d = x
    assert b <= min(a,c) and d <= min(a,c)
    residuals = [
        (c+d-b,0,c-b,c-b),
        (c+d-b,c+d-2*b,c-d,0),
        (a-b,0,2*c+d-a-b,2*c-a-b),
        (2*a+b-c-d,2*a-c-d,c-d,0),
        (a-b,0,a+b-d,a+b-2*d),
        (a-d,a-d,a+b-d,0),
    ]
    potential(x)
    for cell in cells(x):
        for z in range(4):
            residual = derivative(x,cell,z)-continuous_profit(x,z)
            assert residual == residuals[cell][z] and residual >= 0


def actual_profit(x,z):
    a,b,c,d = x
    delta = a+b-c-d
    gain = max(delta,0) if z < 2 else max(1-delta,0)
    if z == 0: gain -= a-b
    if z == 2: gain -= c-d
    return gain


def symmetric(x):
    a,b,c,d = x
    return b <= min(a,c) and d <= min(a,c)


def actual(x):
    a,b,c,d = x
    return b <= a and d <= c and d <= a and b <= c+1


def shift(x):
    a,b,c,d = x
    return (a,b,c+1,d)


def insertion(values,gap):
    values = list(values)
    moves = 0
    for i in range(gap,len(values)):
        key = values[i]
        j = i
        while j >= gap and values[j-gap] > key:
            values[j] = values[j-gap]
            j -= gap
            moves += 1
        values[j] = key
    return values,moves


def random_values(k,rng):
    half = 2*k
    available = list(range(half))
    pred = [1+(r>0) for r in range(half)]
    values = [-1]*(2*half)
    for rank in range(2*half):
        token = available.pop(rng.randrange(len(available)))
        values[token] = rank
        if token < half:
            for r in (token,token+1):
                if r < half:
                    pred[r] -= 1
                    if not pred[r]: available.append(r+half)
    return values


def assignment_check(values):
    k = len(values)//4
    for gap in (2*k+1,2*k):
        assert all(values[r] < values[r+gap] for r in range(4*k-gap))
        output,moves = insertion(values,gap)
        assert moves == 0 and output == values
    output,reward = insertion(values,2)
    cross = overlaps = 0
    layer_inversions = 0
    for parity in (0,1):
        first = [2*a+parity for a in range(k)]
        second = [r+2*k for r in first]
        for group in (first,second):
            layer_inversions += sum(values[u]>values[v]
                                    for i,u in enumerate(group) for v in group[i+1:])
        cross += sum(values[v]<values[u] for u in first for v in second)
        overlaps += sum(not(values[second[a]]<values[first[b]]
                            or values[second[b]]<values[first[a]])
                        for a in range(k) for b in range(a+1,k))
    assert reward == layer_inversions+cross
    assert cross == k*(k-1)-overlaps
    counts = [0]*4
    s_edges = o_edges = 0
    for token in sorted(range(4*k),key=values.__getitem__):
        a,b,c,d = counts
        delta = a+b-c-d
        z = (token%2)*2+(token//(2*k))
        s_edges += max(delta,0) if z<2 else max(1-delta,0)
        if z == 0: o_edges += a-b
        if z == 2: o_edges += c-d
        counts[z] += 1
        assert actual(counts)
    ordinary = sum(output[i]>output[j] for i in range(4*k) for j in range(i+1,4*k))
    assert ordinary == s_edges
    assert overlaps == o_edges
    _,tail = insertion(output,1)
    assert tail == ordinary
    assert ordinary-overlaps <= F(k*k,2)+5*k
    assert reward+tail <= F(7*k*k,2)+2*k


def main():
    derivative_points = edges = actual_cases = 0
    for x in product(range(9),repeat=4):
        if symmetric(x):
            check_derivatives(x)
            derivative_points += 1
    for k in range(1,11):
        assert potential((0,0,1,0)) == 0
        assert potential((k,k,k+1,k)) == F(k*k,2)+k
        for x in product(range(k+1),repeat=4):
            if not actual(x): continue
            for z in range(4):
                if x[z] == k: continue
                y = list(x)
                y[z] += 1
                if not actual(y): continue
                xx,yy = shift(x),shift(y)
                for frac in (F(1,4),F(1,2),F(3,4)):
                    point = tuple(a+frac*(b-a) for a,b in zip(xx,yy))
                    assert symmetric(point)
                    check_derivatives(point)
                correction = (F(3,2),1,F(3,2),0)[z]
                assert actual_profit(x,z) <= potential(yy)-potential(xx)+correction
                edges += 1
    rng = Random(610155)
    for k in range(2,65):
        for _ in range(10):
            assignment_check(random_values(k,rng))
            actual_cases += 1
    print(f"passed {derivative_points} exact cone points, {edges} whole-unit "
          f"carry edges, {actual_cases} literal actual-history assignments")
    print("six forward branches agree on all checked boundaries; residual "
          "table, discrete correction, exact interval decomposition, actual "
          "(2,1) tail and leading upper all verified with fractions")


if __name__ == '__main__':
    main()
