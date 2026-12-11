"""Literal diagnostic for RB: raised NC word and ordinary fixed-role banks.

No registered or frozen verifier is imported. This check does not infer
an ordinary complexity bound from its finite histories.
"""
import json
import random
from scratch_joint_history_oct19b_single_cluster_sweep import order, apery


def insertion(a, g):
    swaps = []
    for i in range(g, len(a)):
        j = i
        while j >= g and a[j-g] > a[j]:
            a[j-g], a[j] = a[j], a[j-g]
            swaps.append((j-g, j))
            j -= g
    return swaps


def compile_banks(q, b):
    R = b*q+1
    coins = [q, R]
    w = [r*R for r in range(q)]
    banks = []
    active = None
    for r in order(q):
        scale = r & -r
        d = q//scale
        u = r//scale
        seed = u == pow(3, -1, d)
        if seed or d <= 4:
            label = (scale, 'single', r)
            lo = max((w[2*r % q]+1)//2, (w[3*r % q]+2)//3, r)
        else:
            label = (scale, u % 8)
            A = 4 if u % 8 in (7, 5) else 5
            lo = (scale*R+3*A*q+2)//3
        g = r+q*max(0, (lo-r+q-1)//q)
        assert 2*g >= w[2*g % q] and 3*g >= w[3*g % q]
        if label != active:
            banks.append(dict(label=label, support=[], word=[], entry=w.copy()))
            active = label
        banks[-1]['support'].append(g)
        if g < w[r]:
            banks[-1]['word'].append(g)
            coins.append(g)
            w = apery(q, coins)
    for bank in banks:
        for g in bank['support']:
            for h in bank['support']:
                for k in (g+h, h+2*g):
                    assert k >= bank['entry'][k % q], (q, b, bank['label'], k)
    for r in range(q):
        cap3 = R+18*q if r % 2 else 2*R+36*q
        assert 3*w[r] <= cap3
    return R, banks


def inverse_edges(a, support):
    return {(i, i+g) for g in support for i in range(len(a)-g)
            if a[i] > a[i+g]}


def check():
    rng = random.Random(191019603)
    runs = passes = shifts = checked_edges = 0
    for q in (2, 4, 8, 16, 32):
        for b in (1, 3, 20):
            R, banks = compile_banks(q, b)
            for trial in range(8):
                n = min(1800, 5*q*R+13)
                a = list(range(n))
                rng.shuffle(a)
                insertion(a, q)
                insertion(a, R)
                for bank in banks:
                    old = inverse_edges(a, bank['support'])
                    sources = {i for i, _ in old}
                    sinks = {j for _, j in old}
                    assert sources.isdisjoint(sinks)
                    checked_edges += len(old)
                    for g in bank['word']:
                        swaps = insertion(a, g)
                        flat = [x for pair in swaps for x in pair]
                        assert len(flat) == len(set(flat))
                        assert all(i in sources and j in sinks for i, j in swaps)
                        new = inverse_edges(a, bank['support'])
                        assert new <= old
                        old = new
                        passes += 1
                        shifts += len(swaps)
                runs += 1
    return dict(runs=runs, actual_passes=passes, actual_shifts=shifts,
                entry_inverse_edges=checked_edges)


if __name__ == '__main__':
    print(json.dumps(check()))
