"""Literal complete-insertion extension of color-once repeat separation.

Independent research check, no registered imports and no matching premise.
"""
from collections import Counter
from random import Random


def positions(x):
    p = [None]*len(x)
    for i, a in enumerate(x):
        p[a] = i
    return p


def check(source, gaps):
    assert len(gaps) == len(set(gaps))
    x = source[:]
    events = []
    starts = []
    ends = []
    for phase, g in enumerate(gaps):
        starts.append(positions(x))
        for i in range(g, len(x)):
            j = i
            while j >= g and x[j-g] > x[j]:
                a, b = x[j-g], x[j]
                events.append((phase, g, a, b))
                x[j-g], x[j] = b, a
                j -= g
        ends.append(positions(x))
        assert all(x[i] < x[i+g] for i in range(len(x)-g))
    assert x == sorted(x)
    last = {}
    repeats = 0
    extended = 0
    max_multiplier = 1
    marks = []
    for t, (phase, f, a, b) in enumerate(events):
        pair = (a, b)
        if pair in last:
            u = last[pair]
            oldphase, g, aa, bb = events[u]
            assert oldphase < phase
            assert (aa, bb) == pair
            sep_end = ends[oldphase][a]-ends[oldphase][b]
            sep_start = starts[phase][b]-starts[phase][a]
            assert sep_end > 0 and sep_end % g == 0
            assert sep_start > 0 and sep_start % f == 0
            k, ell = sep_end//g, sep_start//f
            assert k <= a-b
            coeff = Counter()
            tail = head = middle = total = 0
            for v in range(u+1, t):
                pp, h, c, d = events[v]
                load = int(a in (c, d))+int(b in (c, d))
                if not load:
                    continue
                assert load == 1
                total += load
                marks.append((a-b, v))
                if pp == oldphase:
                    tail += load
                elif pp == phase:
                    head += load
                else:
                    assert oldphase < pp < phase
                    middle += load
                    move_a = int(c == a)-int(d == a)
                    move_b = int(c == b)-int(d == b)
                    coeff[h] += move_b-move_a
            assert tail >= k-1 and head >= ell-1
            assert g not in coeff and f not in coeff
            assert sum(h*c for h, c in coeff.items()) == k*g+ell*f
            relation_length = k+ell+sum(abs(c) for c in coeff.values())
            assert relation_length <= total+2
            assert sum(abs(c) for c in coeff.values()) <= middle
            repeats += 1
            extended += (k > 1 or ell > 1 or tail > 0 or head > 0)
            max_multiplier = max(max_multiplier, k, ell)
        last[pair] = t
    for K in (1, 2, 4, 8, 16, 32):
        load = Counter(v for span, v in marks if span <= K)
        assert max(load.values(), default=0) <= 4*K
    return len(events), repeats, extended, max_multiplier


if __name__ == '__main__':
    rng = Random(1919307)
    totals = [0, 0, 0]
    max_multiplier = 1
    histories = 0
    for n in range(3, 71):
        for trial in range(7):
            x = list(range(n))
            rng.shuffle(x)
            gaps = list(range(2, n))
            rng.shuffle(gaps)
            gaps = gaps[:max(1, n//4)]+[1]
            w, r, e, mm = check(x, gaps)
            totals = [u+v for u, v in zip(totals, (w, r, e))]
            max_multiplier = max(max_multiplier, mm)
            histories += 1
    assert totals[2] > 0 and max_multiplier > 1
    print({'histories': histories, 'successes': totals[0],
           'repeated_pairs': totals[1],
           'nonmatching_extensions': totals[2],
           'max_endpoint_multiplier': max_multiplier,
           'status': 'DT2--DT6 exact complete-pass identities PASS'})
