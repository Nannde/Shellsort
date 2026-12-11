"""Actual Q-held ordinary rankpaths and arbitrary dyadic queue lumping."""
from math import log
from random import Random


def counts(x, Q, h):
    length = len(x)
    position = [0]*length
    for i, v in enumerate(x): position[v] = i
    initial = [Q//h+int(r+(Q % h) >= h) for r in range(h)]
    d = initial[:]
    z = [0]*h
    H = 0.0
    rows = [d[:]]
    for site in position:
        r = site % h
        predecessor = (r-Q) % h
        assert d[predecessor] > 0
        H += log(d[predecessor])
        d[predecessor] -= 1
        d[r] += 1
        z[r] += 1
        formula = [z[u]+initial[u]-z[(u+Q) % h] for u in range(h)]
        assert d == formula
        assert min(d) >= 0 and sum(d) == Q
        rows.append(d[:])
    return rows, H


def main():
    rng = Random(19101922)
    histories = ranksteps = pairs = 0
    for n in range(2, 100):
        for _ in range(8):
            Q = rng.choice(list(range(1, n+10, 2)))
            x = list(range(n)); rng.shuffle(x)
            # An actual complete Q-pass; Q may also be vacuous.
            for i in range(Q, n):
                j = i
                while j >= Q and x[j-Q] > x[j]:
                    x[j-Q], x[j] = x[j], x[j-Q]; j -= Q
            assert all(x[i] < x[i+Q] for i in range(n-Q))
            h = 1
            coarse, coarse_H = counts(x, Q, h)
            while h < 2*n:
                h *= 2
                fine, fine_H = counts(x, Q, h)
                for a, b in zip(coarse, fine):
                    assert a == [b[r]+b[r+h//2] for r in range(h//2)]
                    pairs += 1
                assert coarse_H+1e-8 >= fine_H
                coarse, coarse_H = fine, fine_H
            histories += 1; ranksteps += n
    print(dict(ordinary_histories=histories, ranksteps=ranksteps,
               exact_fine_coarse_states=pairs,
               status='OF3 actual rankpath nonnegative queues and exact lumping PASS'))


if __name__ == '__main__': main()
