"""Independent literal orbits and fast finite coset checkpoint audit.

Never imports or reruns frozen registered verifiers. Finite examples need not
meet the conservative protected-interior margin used in the analytic theorem.
"""
from pathlib import Path
import itertools
import json
import random
import subprocess
from fractions import Fraction

ROOT = Path(__file__).resolve().parent


def literal_pass(x, q):
    x = x[:]
    w = 0
    for i in range(q, len(x)):
        a, j = x[i], i
        while j >= q and x[j-q] > a:
            x[j] = x[j-q]
            j -= q
            w += 1
        x[j] = a
    return x, w


def positions_energy(x, m):
    assert all(x[i] < x[i+m] for i in range(len(x)-m))
    pos = [0]*len(x)
    for i, a in enumerate(x):
        pos[a] = i
    heights, E = [0]*m, [0]
    for a in range(len(x)):
        c = pos[a] % m
        assert heights[c] == pos[a]//m
        E.append(E[-1] + 2*heights[c] + 1)
        heights[c] += 1
    return pos, E


def audit_literal(x, m, qs):
    n = len(x)
    pos, E = positions_energy(x, m)
    first, E0 = pos[:], E[:]
    up, down, sumD = [0]*n, [0]*n, [0]*(n+1)
    total, count, moves = 0, 0, 0
    for q in qs:
        old, Eold = pos, E
        # Independent chain inversion enumeration versus literal insertion.
        inv = sum(x[i] > x[j] for i in range(n)
                  for j in range(i+q, n, q))
        x, w = literal_pass(x, q)
        assert inv == w
        pos, E = positions_energy(x, m)
        D = [a-b for a, b in zip(Eold, E)]
        assert min(D) >= 0
        tv = sum(abs(D[a+1]-D[a]) for a in range(n))
        assert tv == 2*sum(abs(old[a]//m-pos[a]//m) for a in range(n))
        assert w <= n+tv
        assert m*tv <= 4*q*w+2*m*n
        for a in range(n):
            dk = pos[a]//m-old[a]//m
            assert D[a+1]-D[a] == -2*dk
            up[a] += max(dk, 0)
            down[a] += max(-dk, 0)
        sumD = [a+b for a, b in zip(sumD, D)]
        total += tv
        moves += w
        count += 1
    assert sumD == [a-b for a, b in zip(E0, E)]
    net = sum(abs(sumD[a+1]-sumD[a]) for a in range(n))
    occupation = sum(min(a, b) for a, b in zip(up, down))
    assert total == net+4*occupation
    assert net == 2*sum(abs(first[a]//m-pos[a]//m) for a in range(n))
    assert moves <= n*len(qs)+net+4*occupation
    return count, occupation


def phase(m, r, d):
    qs = []
    for j in range(r):
        lo = m//2+j*(m//2)//r
        hi = m//2+(j+1)*(m//2)//r
        w = hi-lo
        left, right = lo+(w+3)//4, lo+3*w//4
        first = left+(1-left) % d
        count = (right-first)//d+1
        assert count > 0
        qs.append(first+d*(count//2))
    qs.reverse()
    assert all(q % d == 1 for q in qs)
    assert all(m//2 < q < m for q in qs)
    prev = m+1
    for q in qs:
        assert 0 < prev-q <= Fraction(2*m, r)
        prev = q
    assert m-qs[0] <= Fraction(m, r)
    assert qs[-1]-m//2 <= Fraction(m, r)
    return qs


def main():
    rng = random.Random(20261011331)
    histories = passes = positive = 0
    # Every m-sorted permutation at N<=7, then nontrivial long-column cases.
    for n in range(2, 8):
        for m in range(2, n+1):
            qs = list(range(m-1, (m+1)//2-1, -1))
            for x in itertools.permutations(range(n)):
                if not all(x[i] < x[i+m] for i in range(n-m)):
                    continue
                c, o = audit_literal(list(x), m, qs)
                histories += 1
                passes += c
                positive += o > 0
    for _ in range(250):
        n = rng.randrange(12, 90)
        m = rng.randrange(3, min(18, n))
        x = list(range(n))
        rng.shuffle(x)
        x, _ = literal_pass(x, m)
        qs = list(range(m-1, (m+1)//2-1, -1))
        rng.shuffle(qs)  # Identity also holds for arbitrary order/repeats.
        qs += qs[:rng.randrange(len(qs)+1)]
        c, o = audit_literal(x, m, qs)
        histories += 1
        passes += c
        positive += o > 0
    cpp = ROOT/'scratch_root_temporal_rankdrop_occupation.cpp'
    exe = cpp.with_suffix('.exe')
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe', '-O2', '-std=c++17',
                    str(cpp), '-o', str(exe)], check=True, capture_output=True)
    rows = []
    for n, m, r, d in [(262144, 512, 8, 4),
                        (262144, 8192, 128, 16),
                        (524288, 8192, 128, 16),
                        (1048576, 32768, 256, 32)]:
        qs = phase(m, r, d)
        payload = f'{n} {m} {d} {r}\n'+' '.join(map(str, qs))+'\n'
        p = subprocess.run([str(exe)], input=payload, text=True,
                           capture_output=True, check=True)
        row = json.loads(p.stdout)
        row['certifiedBoundaryMargin'] = n >= 64*(r+1)*row['V']
        row['temporalToNet'] = str(Fraction(row['temporalTV'], row['netTV']))
        row['temporalToScanPlusNet'] = str(Fraction(
            row['temporalTV'], n*r+row['netTV']))
        rows.append(row)
    # Exact asymptotic constants, no floating extrapolation or huge arrays.
    constant_rows = []
    for d in [8192, 16384, 65536, 1048576]:
        r = 8*d
        m = 32*d*d
        qfirst, qlast = m-d+1, m//2+d+1
        assert qfirst-(r-1)*2*d == qlast
        assert qfirst % d == qlast % d == 1
        assert d-1 <= Fraction(m, r) and d+1 <= Fraction(m, r)
        assert 2*d <= Fraction(m, r)
        lower = r*(Fraction(d, 3072)-1)
        upper_net = d+2
        assert lower/upper_net >= Fraction(r, 8192)
        assert lower/(r+upper_net) >= Fraction(d, 8192)
        assert (lower-upper_net)/4 >= Fraction(r*d, 32768)
        constant_rows.append(dict(d=d, r=r, m=m, firstGap=qfirst, lastGap=qlast,
                                  lowerTemporalPerN=str(lower),
                                  upperNetPerN=upper_net))
    result = dict(literalHistories=histories, literalPasses=passes,
                  positiveOccupationHistories=positive,
                  finiteCosetOrbits=rows, exactAsymptoticConstants=constant_rows,
                  scope='Fixed-anchor band cancellation only; no universal lower.')
    (ROOT/'scratch-root-temporal-rankdrop-occupation-audit.json').write_text(
        json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
