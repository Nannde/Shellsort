"""Fresh ordinary checkpoints: HC1--4 and legal full-pass H drift."""
from math import log
from random import Random


def held(x, g):
    return all(x[i] < x[i+g] for i in range(len(x)-g))


def topo_entry(n, gaps, rng, mode='uniform'):
    predecessors = [sum(i >= g for g in gaps) for i in range(n)]
    available = [i for i in range(n) if not predecessors[i]]
    x = [-1]*n
    priorities = [rng.random() for _ in range(n)]
    for rank in range(n):
        k = (max(range(len(available)), key=lambda j: priorities[available[j]])
             if mode == 'fixed' else rng.randrange(len(available)))
        site = available[k]
        available[k] = available[-1]; available.pop()
        x[site] = rank
        for g in gaps:
            if site+g < n:
                predecessors[site+g] -= 1
                if not predecessors[site+g]: available.append(site+g)
    assert all(held(x, g) for g in gaps)
    return x


def clock(x, h, Q):
    assert held(x, h) and held(x, Q) and Q % h
    n = len(x)
    position = [0]*n
    for i, a in enumerate(x): position[a] = i
    L, c = divmod(Q, h)
    z = [0]*h
    H = 0.0; sum_d = E = 0
    F = sum(abs(i-a) for i, a in enumerate(x))
    for rank, site in enumerate(position):
        r = site % h; u = (r-Q) % h
        d = z[u]+L+int(u+c >= h)-z[r]
        e = sum(x[j] < rank for j in range(site+1, n)
                if (j-site+Q) % h == 0)
        assert z[r] == site//h
        assert 1 <= d <= e+L+1
        H += log(d); sum_d += d; E += e
        z[r] += 1
    assert E <= 4*F/h+2*n
    assert sum_d <= 4*F/h+(L+3)*n
    assert H <= n*log(L+3+4*F/(n*h))+1e-8
    return H, F


def complete_pass(x, g):
    y = x[:]; events = []
    for i in range(g, len(x)):
        j = i
        while j >= g and y[j-g] > y[j]:
            events.append((j-g, j, y[j-g], y[j]))
            y[j-g], y[j] = y[j], y[j-g]; j -= g
    return y, events


def harmonic_rail_H(x, h, Q):
    """The exact proposed HC8 linearization, evaluated on a held checkpoint."""
    n = len(x); L = Q//h
    value = n*log(L+1)
    k = 1
    while k*h-Q < n:
        lag = Q-k*h
        weight = log((k+1)/k)
        if lag > 0:
            value -= weight*sum(x[i] > x[i+lag] for i in range(n-lag))
        elif lag < 0:
            lag = -lag
            value += weight*sum(x[i] > x[i+lag] for i in range(n-lag))
        k += 1
    return value


def isolated_ratio(x, h, Q, gate):
    p, s, high, low = gate
    n = len(x)
    position = [0]*n
    for i, a in enumerate(x): position[a] = i
    initial = [Q//h+int(r+Q%h >= h) for r in range(h)]
    z = [0]*h
    for k in range(low): z[position[k] % h] += 1
    d = [z[r]+initial[r]-z[(r+Q) % h] for r in range(h)]
    A, B = (p-Q) % h, p % h
    C, D = (s-Q) % h, s % h
    assert len({A, B, C, D}) == 4
    a, b, c, dd = (d[r] for r in (A, B, C, D))
    alpha = gamma = u = v = 0
    for k in range(low+1, high):
        r = position[k] % h
        assert r not in (B, D)
        alpha += r == A; gamma += r == C
        u += (r-Q) % h == B; v += (r-Q) % h == D
    from fractions import Fraction
    ratio = (Fraction(a, a+alpha)*Fraction(c+gamma, c)
             *Fraction(b+1, b-u+1)*Fraction(dd-v+1, dd+1))
    return ratio, (a, b, c, dd, alpha, gamma, u, v)


def isolate_probe():
    rng = Random(19101925)
    for h, Q, g, n in [(8, 13, 25, 110), (16, 23, 67, 240)]:
        cycle_distance = min(min(j, h-j) for j in range(h)
                             if (j*Q-g) % h == 0)
        assert cycle_distance > 1
        for _ in range(150):
            x = topo_entry(n, [h, Q, 2*g, 3*g], rng)
            before, _ = clock(x, h, Q)
            assert abs(before-harmonic_rail_H(x, h, Q)) < 1e-8
            _, events = complete_pass(x, g)
            for p, s, a, b in events:
                y = x[:]; y[p], y[s] = y[s], y[p]
                if not held(y, h) or not held(y, Q): continue
                after, _ = clock(y, h, Q)
                ratio, ledger = isolated_ratio(x, h, Q, (p, s, a, b))
                assert abs(after-before-log(ratio)) < 1e-8
                if abs(after-before) > 1e-8:
                    def selected(x):
                        pos = [0]*n
                        for i, a in enumerate(x): pos[a] = i
                        z = [0]*h; out = []
                        for i in pos:
                            r = i % h; u = (r-Q) % h
                            d = z[u]+Q//h+int(u+Q%h >= h)-z[r]
                            out.append((i, u, d)); z[r] += 1
                        return out
                    sx, sy = selected(x), selected(y)
                    print(dict(h=h, Q=Q, g=g, n=n,
                               cycle_distance=cycle_distance, x=x,
                               gate=(p, s, a, b), H_before=before,
                               H_after=after, delta_H=after-before,
                               exact_ratio=str(ratio), four_queue_ledger=ledger,
                               affected_services=[(k, sx[k], sy[k])
                                                  for k in range(b, a+1)]))
                    return
    print('NO_NONZERO_ISOLATED_DRIFT_FOUND')


def mixed_micro_probe():
    rng = Random(19101926)
    histories = micros = units = illegal = 0
    for h, Q, g, n in [(8, 13, 25, 110), (16, 23, 67, 240)]:
        assert g % h not in (Q % h, (-Q) % h)
        for _ in range(35):
            x = topo_entry(n, [h, Q], rng, 'fixed')
            before, _ = clock(x, h, Q)
            rail = harmonic_rail_H(x, h, Q)
            assert abs(before-rail) < 1e-8
            nonunit_bill = total_variation = 0.0
            for i in range(g, n):
                j = i
                while j >= g and x[j-g] > x[j]:
                    delta = x[j-g]-x[j]
                    x[j-g], x[j] = x[j], x[j-g]
                    after = harmonic_rail_H(x, h, Q)
                    F = sum(abs(k-a) for k, a in enumerate(x))
                    L = Q//h
                    cap = n*log(L+1)+2*n*log(1+(2*F/(n*h)+1)/(L+1))
                    assert -1e-8 <= after <= cap+1e-8
                    change = abs(after-rail)
                    assert change <= 4*log(delta+1)+1e-8
                    if delta == 1:
                        assert change < 1e-8
                        units += 1
                    else:
                        nonunit_bill += 4*log(3)/log(2)*log(delta)
                    total_variation += change
                    rail = after; micros += 1
                    illegal += not (held(x, h) and held(x, Q))
                    j -= g
            assert held(x, h) and held(x, Q)
            after, _ = clock(x, h, Q)
            assert abs(after-rail) < 1e-8
            assert total_variation <= nonunit_bill+1e-8
            histories += 1
    print(dict(ordinary_nonmatching_fullpasses=histories,
               actual_micros=micros, unit_micros=units,
               intermediate_nonheld_states=illegal,
               status='HC8--13 exact boundary, mixed variation, all-micro positive cap PASS'))


def main():
    rng = Random(19101924)
    histories = ranksteps = successes = negative = positive = 0
    witness = None
    for h, Q, g, n in [(4, 7, 9, 45), (8, 13, 27, 110),
                        (16, 23, 67, 240), (32, 53, 139, 500)]:
        for _ in range(90):
            x = topo_entry(n, sorted(set([h, Q, 2*g, 3*g])), rng)
            before, _ = clock(x, h, Q)
            y, events = complete_pass(x, g)
            assert held(y, h) and held(y, Q)
            after, _ = clock(y, h, Q)
            assert abs(after-harmonic_rail_H(y, h, Q)) < 1e-8
            assert len({site for a, b, _, _ in events for site in (a, b)}) == 2*len(events)
            histories += 2; ranksteps += 2*n; successes += len(events)
            negative += after < before-1e-8
            positive += after > before+1e-8
            if witness is None and after < before-1e-8:
                witness = dict(h=h, Q=Q, g=g, n=n, x=x,
                               H_before=before, H_after=after, events=events)
    print(dict(checkpoints=histories, ranksteps=ranksteps,
               actual_matching_successes=successes, negative_batches=negative,
               positive_batches=positive, status='HC1--4 PASS'))
    if witness:
        print('LEGAL_NEGATIVE_MATCHING_BATCH', witness)


if __name__ == '__main__':
    import sys
    if '--isolated' in sys.argv: isolate_probe()
    elif '--mixed' in sys.argv: mixed_micro_probe()
    else: main()
