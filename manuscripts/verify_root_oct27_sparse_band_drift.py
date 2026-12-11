"""Fresh exact ordinary witnesses for SB; no previous verifier imports."""
from fractions import Fraction as F
from pathlib import Path
import json


def iroot(n, m):
    lo, hi = 0, n+1
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**m <= n:
            lo = mid
        else:
            hi = mid
    return lo


def run(h, targets, extra):
    G = sorted(set(targets) | ({h, h+1} if extra else set()))
    P, m = h//16, len(G)
    b = iroot(P-1, m)
    if b < 2:
        return None
    seen = {}
    k = None
    for j in range(P):
        box = tuple(((j*g) % P)*b//P for g in G)
        if box in seen:
            k = j-seen[box]
            break
        seen[box] = j
    assert k is not None and 0 < k < P
    assert all(b*min((k*g) % P, (-k*g) % P) <= P for g in G)
    f = [F(min(k*r % P, (-k*r) % P), P) for r in range(P)]
    meanf = sum(f)/P
    varf = sum((s-meanf)**2 for s in f)/P
    assert varf >= F(1, 48)
    A = F(h*b, 4)
    z = [(A*t/P).__floor__() for t in f]
    mu = sum(z)
    v = [P*t-mu for t in z]
    assert sum(v) == 0
    assert len({(r+v[r]) % P for r in range(P)}) == P
    assert all(abs(v[(r+g) % P]-v[r]) < g for r in range(P) for g in G)
    var = F(sum(t*t for t in v), P)
    assert var >= F(h*h*b*b, 3072)
    D = max(abs(t) for t in v)
    N = -(-max(2*h, 8*D+4*P)//P)*P
    raw = [i+v[i % P] for i in range(N)]
    ranks = {key: rank for rank, key in enumerate(sorted(raw))}
    assert len(ranks) == N
    x = [ranks[key] for key in raw]
    assert all(x[i]-i == v[i % P] for i in range(2*D, N-2*D))
    energy = sum((key-i)**2 for i, key in enumerate(x))
    assert energy >= F(N*h*h*b*b, 6144)
    comparisons = scans = moves = 0
    before = x[:]
    # A nonmonotone repeated fixed word from the target support.
    word = G+list(reversed(G))+G[:1]
    for g in word:
        for i in range(g, N):
            key, j = x[i], i
            scans += 1
            while j >= g:
                comparisons += 1
                if x[j-g] < key:
                    break
                x[j] = x[j-g]
                moves += 1
                j -= g
            x[j] = key
        assert x == before
    assert moves == 0 and comparisons == scans
    return dict(h=h, m=m, period=P, approximation=b, frequency=k,
                entry_h_hplus1=extra, N=N, energy=energy,
                normalized_energy=str(F(energy, N*h*h)),
                target_gaps=G, executed_passes=len(word),
                moves=moves, comparisons=comparisons, scans=scans)


def main():
    rows = []
    for h in (64, 128, 256, 512, 1024):
        for size in range(1, 5):
            targets = [h+2*j+1 for j in range(size)]
            for extra in (False, True):
                row = run(h, targets, extra)
                if row is not None:
                    rows.append(row)
    result = dict(scope='Exact ordinary SB witnesses; asymptotic support bound uses the written proof.',
                  cases=len(rows), total_ordinary_keys=sum(r['N'] for r in rows),
                  total_passes=sum(r['executed_passes'] for r in rows),
                  total_comparisons=sum(r['comparisons'] for r in rows), rows=rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2))
    print(json.dumps({k: v for k, v in result.items() if k != 'rows'}))


if __name__ == '__main__':
    main()
