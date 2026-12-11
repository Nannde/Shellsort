"""Complete-pass adjacent-rank transport inside actual Gray valuation blocks.

Fresh mutable research verifier. No old validator is run or audit overwritten.
All assertions concern the one literal compiled history, not isolated triples.
"""
import json
import argparse
from itertools import permutations
from collections import Counter
from verify_root_oct27_gray_wholeword_witnesses import gray


def valuation(x):
    assert x > 0
    return (x & -x).bit_length() - 1


def passes(n, B):
    C = 1
    while C < n:
        C *= B
    while C > 1:
        H = C // B
        for original in gray(C):
            if not H <= original < min(C, n):
                continue
            gs = [original]
            if original == 3 * (original & -original) and 3 * original < C:
                gs = []
                h = original
                while h < C:
                    gs.append(h)
                    h *= 3
                gs.reverse()
            for g in gs:
                if g < n:
                    yield H, C, valuation(g), g
        C = H


def analyze(row):
    n, B = row['n'], row['B']
    a = row['input'][:]
    pos = [0] * n
    for i, v in enumerate(a):
        pos[v] = i
    stats = Counter()
    last_block = None
    reservoir = {}
    park_serial = 0
    used_parks = set()
    samples = {}
    nonunit_total = 0
    for pid, (H, C, v, g) in enumerate(passes(n, B)):
        # Explicitly check the genuinely acquired higher-valuation orders.
        assert all(a[i] < a[i + h] for h in range(H, n)
                   if h >= C or valuation(h) > v for i in range(n - h))
        assert all(a[i] < a[i + h] for h in (2*g, 3*g)
                   for i in range(max(0, n-h)))
        if last_block != (H, v):
            reservoir = {
                k: ('entry', None) for k in range(n-1)
                if 0 < pos[k] - pos[k+1] < H
                and valuation(pos[k] - pos[k+1]) > v
            }
            last_block = (H, v)
        old = pos[:]
        moved = {}
        events = []
        for i in range(g, n):
            j = i
            while j >= g and a[j-g] > a[j]:
                p, q = j-g, j
                A, b = a[p], a[q]
                assert A not in moved and b not in moved
                eid = len(events)
                events.append((A, b))
                moved[A] = moved[b] = eid
                a[p], a[q] = b, A
                pos[b], pos[A] = p, q
                j -= g
        nonunit = sum(A-b > 1 for A, b in events)
        nonunit_total += nonunit
        stats['passes'] += 1
        stats['moves'] += len(events)
        stats['unit_moves'] += len(events)-nonunit
        assigned = Counter()
        for k in range(n-1):
            h = old[k] - old[k+1]
            hnew = pos[k] - pos[k+1]
            high_dx, low_dx = pos[k+1]-old[k+1], pos[k]-old[k]
            assert high_dx in (-g, 0, g) and low_dx in (-g, 0, g)
            endpoint_events = {moved[z] for z in (k, k+1) if z in moved}
            external_nonunit = [e for e in endpoint_events if events[e][0]-events[e][1] > 1]
            if h > 0 and valuation(h) == v:
                # Held h+g prohibits either endpoint moving outwards.
                assert high_dx >= 0 and low_dx <= 0
                assert hnew <= h
                stats['compatible_inversions'] += 1
                if not external_nonunit:
                    own = [e for e in endpoint_events if events[e] == (k+1, k)]
                    if own:
                        assert h == g and hnew == -h
                        stats['frozen_consumptions'] += 1
                    else:
                        assert not endpoint_events
                        assert high_dx == low_dx == 0 and hnew == h
                        stats['frozen_survivals'] += 1
            if h > 0 and 0 < hnew < h:
                # Surviving contraction of an adjacent numeric pair requires
                # a nonunit crossing of one of its numerical inner neighbors.
                choices = []
                if high_dx > 0:
                    e = moved[k+1]
                    assert events[e][0] == k+1 and events[e][1] < k
                    choices.append(e)
                if low_dx < 0:
                    e = moved[k]
                    assert events[e][1] == k and events[e][0] > k+1
                    choices.append(e)
                assert choices
                e = min(choices)
                assigned[e] += 1
                stats['surviving_contractions'] += 1
            pre_hidden = h > 0 and h < H and valuation(h) > v
            post_hidden = hnew > 0 and hnew < H and valuation(hnew) > v
            pre_active = h >= H and valuation(h) == v
            post_active = hnew >= H and valuation(hnew) == v
            if h > 0 and hnew > h and post_active:
                assert pre_hidden and hnew == h+g
                assert abs(high_dx)+abs(low_dx) == g
                stats['activations'] += 1
                origin, token = reservoir[k]
                stats['activation_from_'+origin] += 1
                if origin == 'park':
                    assert token not in used_parks
                    used_parks.add(token)
                if origin not in samples:
                    samples[origin] = dict(pass_index=pid, H=H, valuation=v,
                                           gap=g, pair=k, old_span=h, new_span=hnew)
            if pre_hidden and hnew > 0:
                assert post_hidden or post_active
                if post_hidden:
                    assert hnew == h
                    if not external_nonunit:
                        assert high_dx == low_dx == 0
                else:
                    assert hnew == h+g
            if pre_active and post_hidden:
                assert hnew == h-g and external_nonunit
                park_serial += 1
                reservoir[k] = ('park', park_serial)
                stats['parks'] += 1
            elif post_hidden:
                if not pre_hidden:
                    # It cannot enter the high-valuation reservoir from an
                    # inverted lower-valuation pair by a multiple of 2**v.
                    assert h <= 0
                    reservoir[k] = ('birth', None)
                    stats['checkpoint_hidden_births'] += 1
                else:
                    assert k in reservoir
            else:
                reservoir.pop(k, None)
        assert all(load <= 2 for load in assigned.values())
        assert sum(assigned.values()) <= 2*nonunit
    assert a == list(range(n))
    assert stats['activation_from_park'] <= stats['parks'] <= stats['surviving_contractions'] <= 2*nonunit_total
    return dict(n=n, B=B, nonunit_moves=nonunit_total,
                **stats, samples=samples)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--exhaustive', type=int, default=0)
    args = parser.parse_args()
    if args.exhaustive:
        counts = Counter()
        for n in range(2, args.exhaustive+1):
            for B in (2, 4, 8):
                for a in permutations(range(n)):
                    r = analyze(dict(n=n, B=B, input=list(a)))
                    counts['histories'] += 1
                    counts['moves'] += r['moves']
            print(json.dumps(dict(n=n, **counts)), flush=True)
        raise SystemExit(0)
    with open('scratch-root-oct27-gray-wholeword-witnesses.jsonl', encoding='utf-8-sig') as f:
        rows = [json.loads(line) for line in f]
    results = [analyze(row) for row in rows]
    output = dict(histories=len(results), results=results,
                  scope='finite literal validation; reservoir births and mixed residual cost remain unbounded')
    with open('scratch-root-oct27-unit-reservoir-transport-audit.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2)
    print(json.dumps(dict(histories=len(results), largest=[r for r in results if r['n']==256])))
