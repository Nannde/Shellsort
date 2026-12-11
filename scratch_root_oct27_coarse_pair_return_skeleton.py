"""Exact paired-rank regeneration skeleton on complete insertion words.

Fresh unregistered research. The expanded gates are ONLY an analysis
network; actual comparisons are always obtained from literal insertion.
"""
import json
from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path
from random import Random


def literal(source, word):
    a = list(source)
    w = c = s = 0
    for g in word:
        assert g > 0
        s += max(0, len(a) - g)
        for i in range(g, len(a)):
            j = i
            while j >= g:
                c += 1
                if a[j-g] <= a[j]:
                    break
                a[j-g], a[j] = a[j], a[j-g]
                w += 1
                j -= g
    return (w, c, s), a


def skeleton(coarse, word):
    n = len(coarse)
    counts = Counter(coarse)
    assert set(counts) == set(range(len(counts)))
    assert all(v in (1, 2) for v in counts.values())
    initial_sites = {v: [i for i, z in enumerate(coarse) if z == v]
                     for v in counts}
    a = list(coarse)
    wires = list(range(n))
    records = {}
    gate_w = gate_root = 0
    equal_gates = 0
    for pass_index, g in enumerate(word):
        assert g > 0
        for i in range(g, n):
            for right in range(i, g-1, -g):
                left = right-g
                if a[left] > a[right]:
                    gate_w += 1
                    gate_root += left < g
                    a[left], a[right] = a[right], a[left]
                    wires[left], wires[right] = wires[right], wires[left]
                elif a[left] == a[right]:
                    equal_gates += 1
                    v = a[left]
                    assert counts[v] == 2
                    high_wire = wires[right]
                    chi = int(left >= g)
                    if v not in records:
                        records[v] = dict(first_high=high_wire,
                                          first_chi=chi, last_high=high_wire,
                                          reversals_w=0, reversals_c=0,
                                          first_pass=pass_index, gates=0)
                    else:
                        rec = records[v]
                        if rec['last_high'] != high_wire:
                            rec['reversals_w'] += 1
                            rec['reversals_c'] += chi
                        rec['last_high'] = high_wire
                    records[v]['gates'] += 1
    base, endpoint = literal(coarse, word)
    assert a == endpoint and base[0] == gate_w
    assert base[1] == gate_w + base[2] - gate_root
    return dict(coarse=list(coarse), word=list(word), base=base,
                sites=initial_sites, records=records,
                equal_gates=equal_gates)


def prediction(sk, source):
    w, c, s = sk['base']
    for v, rec in sk['records'].items():
        i, j = sk['sites'][v]
        initial_high = i if source[i] > source[j] else j
        first = int(initial_high != rec['first_high'])
        w += rec['reversals_w'] + first
        c += rec['reversals_c'] + first*rec['first_chi']
    return w, c, s


def lift(sk, maximize, bits=None):
    result = [None] * len(sk['coarse'])
    rank = 0
    for v in sorted(sk['sites']):
        sites = sk['sites'][v]
        if len(sites) == 1:
            result[sites[0]] = rank
        else:
            rec = sk['records'].get(v)
            high = rec['first_high'] if rec else sites[1]
            if maximize and rec:
                high = next(i for i in sites if i != high)
            if bits is not None:
                high = sites[bits[v]]
            for i in sites:
                result[i] = rank + int(i == high)
        rank += len(sites)
    return result


def spectrum(sk):
    """Unnormalized exact joint (W,C) law over ALL compatible lifts."""
    w, c, _ = sk['base']
    w += sum(r['reversals_w'] for r in sk['records'].values())
    c += sum(r['reversals_c'] for r in sk['records'].values())
    poly = Counter({(w, c): 1})
    for v, sites in sk['sites'].items():
        if len(sites) != 2:
            continue
        rec = sk['records'].get(v)
        if rec is None:
            poly = Counter({k: 2*z for k, z in poly.items()})
        else:
            new = Counter(poly)
            for (w, c), z in poly.items():
                new[w+1, c+rec['first_chi']] += z
            poly = new
    return poly


def marked_return(coarse, color, word):
    """Three-color, stable whole-pass oracle; keeps both marker identities."""
    a = [(int(v > color) + int(v >= color), i)
         for i, v in enumerate(coarse)]
    rec = None
    for pass_index, g in enumerate(word):
        marks = [i for i, (v, _) in enumerate(a) if v == 1]
        assert len(marks) == 2
        left, right = marks
        if left % g == right % g:
            high = a[right][1]
            chi = int(any(a[i][0] == 0 for i in range(right % g, right, g)))
            if rec is None:
                rec = dict(first_high=high, first_chi=chi,
                           first_pass=pass_index, last_high=high,
                           reversals_w=0, reversals_c=0)
            else:
                if high != rec['last_high']:
                    rec['reversals_w'] += 1
                    rec['reversals_c'] += chi
                rec['last_high'] = high
        for residue in range(min(g, len(a))):
            sites = list(range(residue, len(a), g))
            values = sorted((a[i] for i in sites), key=lambda z: z[0])
            for i, value in zip(sites, values):
                a[i] = value
    return rec


def check_fiber(coarse, word):
    sk = skeleton(coarse, word)
    paired = [v for v in sk['sites'] if len(sk['sites'][v]) == 2]
    for v in paired:
        marked = marked_return(coarse, v, word)
        if marked is None:
            assert v not in sk['records']
        else:
            assert all(sk['records'][v][k] == z for k, z in marked.items())
    observed = Counter()
    for values in product((0, 1), repeat=len(paired)):
        source = lift(sk, False, dict(zip(paired, values)))
        actual, _ = literal(source, word)
        assert actual == prediction(sk, source)
        observed[actual[:2]] += 1
    assert observed == spectrum(sk)
    maximum, _ = literal(lift(sk, True), word)
    minimum, _ = literal(lift(sk, False), word)
    assert maximum[:2] == tuple(max(k[i] for k in observed) for i in (0, 1))
    assert minimum[:2] == tuple(min(k[i] for k in observed) for i in (0, 1))
    return len(observed), sum(observed.values()), len(sk['records'])


def run():
    totals = Counter()
    # Enumerate quotient inputs, then independently enumerate every fine lift.
    for n in range(2, 8):
        quotients = sorted(set(tuple(v//2 for v in x)
                               for x in permutations(range(n))))
        words = {(1,), (n-1, 1), (2, 3, 2, 1), (3, 2, 3, 1),
                 tuple(range(n-1, 0, -1)), (n+1, 2, 1, 2),
                 (2,), (3, 2)}
        for word in sorted(words):
            for coarse in quotients:
                terms, lifts, active = check_fiber(coarse, word)
                totals['exhaustive_fibers'] += 1
                totals['literal_fine_histories'] += lifts
                totals['joint_spectrum_terms'] += terms
                totals['active_pairs'] += active
    rng = Random(271054)
    for n in (9, 17, 33, 65):
        for _ in range(12):
            source = list(range(n)); rng.shuffle(source)
            word = [rng.randrange(1, n+5) for _ in range(12)] + [1]
            sk = skeleton([v//2 for v in source], word)
            for x in (source, lift(sk, True), lift(sk, False)):
                actual, _ = literal(x, word)
                assert actual == prediction(sk, x)
                totals['larger_literal_histories'] += 1
    # Existing constructors are imported as pure functions; never run audits.
    from scratch_root_oct27_gray_residue_record_compiler import word as gray_word
    rows = [json.loads(s) for s in Path(
        'scratch-root-oct27-gray-wholeword-witnesses.jsonl').read_text(
            encoding='utf-8-sig').splitlines() if s.strip()]
    summaries = []
    for row in rows:
        n = row['n']; source = row['input']
        word = gray_word(n, row['B'].bit_length()-1, False)[0]
        sk = skeleton([v//2 for v in source], word)
        for v, sites in sk['sites'].items():
            if len(sites) == 2:
                marked = marked_return(sk['coarse'], v, word)
                assert all(sk['records'][v][k] == z for k, z in marked.items())
        actual, _ = literal(source, word)
        assert actual == prediction(sk, source)
        maximum, _ = literal(lift(sk, True), word)
        minimum, _ = literal(lift(sk, False), word)
        assert maximum == prediction(sk, lift(sk, True))
        assert minimum == prediction(sk, lift(sk, False))
        summaries.append(dict(n=n, B=row['B'], actual=actual,
                              coarse=sk['base'], conditional_max=maximum,
                              conditional_min=minimum,
                              reversal_moves=sum(r['reversals_w'] for r in sk['records'].values()),
                              reversal_comparisons=sum(r['reversals_c'] for r in sk['records'].values()),
                              active=len(sk['records']),
                              first_comparison_flags=sum(r['first_chi'] for r in sk['records'].values())))
        totals['saved_gray_histories'] += 3
    result = dict(counts=dict(totals), gray=summaries,
                  scope='Exact conditional laws and literal finite checks; no asymptotic bound on reversal counts; not Lean verified.')
    path = Path(__file__).with_name('scratch-root-oct27-coarse-pair-return-skeleton-audit.json')
    path.write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(dict(counts=totals, largest=[r for r in summaries if r['n']==256])))


if __name__ == '__main__':
    run()
