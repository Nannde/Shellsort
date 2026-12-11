"""Literal-history checks of the common-deficiency residue-graph budget."""

from fractions import Fraction
from random import Random


def insertion(values, gap):
    values = list(values)
    moves = 0
    for i in range(gap, len(values)):
        key = values[i]
        j = i
        while j >= gap and values[j-gap] > key:
            values[j] = values[j-gap]
            j -= gap
            moves += 1
        values[j] = key
    return values, moves


def graph_data(h, offsets):
    edges = {tuple(sorted((c, (c+s) % h)))
             for c in range(h) for s in offsets}
    delta = max(sum(c in edge for edge in edges) for c in range(h))
    if set(offsets) == set(range(1, h)):
        gamma = Fraction(h)
    else:
        assert set(offsets) == {1, h-1}
        # Cycle gap 4sin²(pi/h)>=16/h² for h>=3. Use weaker8/h²;
        # h=2 has one simple edge and exact gap2.
        gamma = Fraction(2) if h == 2 else Fraction(8, h*h)
    return edges, delta, gamma


def arcs_for(h, k, offsets):
    half = k*h
    return [(r, r+half+s) for s in (0,)+tuple(offsets)
            for r in range(half-s)]


def random_extension(h, k, offsets, rng):
    half = h*k
    succ = [[] for _ in range(2*half)]
    pred = [0]*(2*half)
    for u,v in arcs_for(h,k,offsets):
        succ[u].append(v)
        pred[v] += 1
    available = [r for r in range(2*half) if not pred[r]]
    values = [-1]*(2*half)
    for rank in range(2*half):
        r = available.pop(rng.randrange(len(available)))
        values[r] = rank
        for v in succ[r]:
            pred[v] -= 1
            if not pred[v]:
                available.append(v)
    return values


def check(h,k,offsets,values):
    half = h*k
    edges, degree, gamma = graph_data(h, offsets)
    assert all(values[u] < values[v] for u,v in arcs_for(h,k,offsets))
    current = list(values)
    for gap in sorted([half]+[half+s for s in offsets], reverse=True):
        current,moves = insertion(current,gap)
        assert moves == 0 and current == values
    output,reward = insertion(values,h)
    r0 = 3*h*k*(k-1)//2
    deficiency = r0-reward
    assert deficiency >= 0
    eta = [0]*half
    nn = [0]*h
    pp = [0]*h
    hamming_sum = 0
    for t,token in enumerate(sorted(range(2*half),key=values.__getitem__),1):
        r,c = token % half, token % h
        pp[c] += 1 if eta[r] == 0 else -1
        eta[r] += 1
        nn[c] += 1
        assert deficiency >= sum(p*(p-1)//2 for p in pp)
        assert sum(p*p for p in pp) <= 3*deficiency+h
        for s in offsets:
            assert all(eta[r] != 2 or eta[r-s] >= 1 for r in range(s,half))
            for c in range(h):
                b = (c+s)%h
                assert nn[b]-nn[c] <= pp[c]+pp[b]+2*(c+s>=h)
        energy = sum((nn[c]-nn[b])**2 for c,b in edges)
        assert energy <= 4*degree*(3*deficiency+2*h)
        variance = sum(Fraction((h*n-t)**2,h*h) for n in nn)
        assert gamma*variance <= energy
        reference = [max(0,min(2*k,(t+h-1-c)//h)) for c in range(h)]
        hh = sum(abs(n-a) for n,a in zip(nn,reference))
        if hh > h:
            assert gamma*(hh-h)**2 <= h*energy
        hamming_sum += hh
    footrule = sum(abs(rank-position) for position,rank in enumerate(output))
    assert footrule == hamming_sum
    terminal = Fraction(footrule,h)
    if terminal > 2*k*h:
        assert gamma*(terminal-2*k*h)**2 <= 16*k*k*h*degree*(3*deficiency+2*h)
    next_gap = max(1,h//2)
    following,next_moves = insertion(output,next_gap)
    assert next_moves*next_gap <= 2*footrule
    assert reward+next_moves <= r0-deficiency+Fraction(2*footrule,next_gap)
    return reward, terminal, 2*half


def main():
    rng = Random(610152)
    cases = cuts = 0
    for h in range(2,10):
        for offsets in ({1,h-1},set(range(1,h))):
            offsets = tuple(sorted(offsets))
            for k in (2,3,8,16):
                half = h*k
                smax = max(offsets)
                score_order = sorted(range(2*half), key=lambda r:
                                     (-2*(r%half)+(2*smax+1)*(r//half),r))
                values = [0]*(2*half)
                for rank,r in enumerate(score_order):
                    values[r] = rank
                rr,_,cc = check(h,k,offsets,values)
                assert rr == 3*h*k*(k-1)//2
                cases += 1
                cuts += cc
                values = [0]*(2*half)
                for c in range(h):
                    for a in range(k):
                        values[c+a*h] = k*(h-1-c)+a
                        values[c+(a+k)*h] = half+k*(h-1-c)+a
                _,tt,cc = check(h,k,offsets,values)
                assert tt >= Fraction(4*k*(k+1)*h,9)
                cases += 1
                cuts += cc
                for _ in range(5):
                    _,_,cc = check(h,k,offsets,random_extension(h,k,offsets,rng))
                    cases += 1
                    cuts += cc
    # Exact algebra checking the sufficient-gain threshold over rationalrho.
    # Choosek using an integer rational upper for sqrt(2/rho).
    for h in range(2,30):
        for offsets in ({1,h-1},set(range(1,h))):
            _,degree,gamma = graph_data(h,tuple(offsets))
            rho = gamma/degree
            root_bound = 1
            while root_bound*root_bound < 2/rho:
                root_bound += 1
            k = 32*(1+2*root_bound)
            assert Fraction(2+4*root_bound,k) <= Fraction(1,16)
            assert Fraction(5,12)-Fraction(1,8) >= Fraction(1,4)
    print(f"passed {cases} actual assignments, {cuts} common rank cuts "
          "on symmetric cycle/complete residue graphs")
    print("all literal arcs, no-move prefix replays, partial-pair deficiency, "
          "directed carries, Dirichlet/Poincare/Hamming/coarea bounds and "
          "actual subsequent-pass composition passed")


if __name__ == '__main__':
    main()
