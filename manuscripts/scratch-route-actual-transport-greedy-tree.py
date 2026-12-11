"""Sensitivity of one-pass-per-diagonal greedy bipartite matchings.

This isolates the real halfband's one-use LOW/hole resource, retaining
ordinary marker actions via two nested LOW sets. No asymptotic claim.
"""
from itertools import combinations
from random import Random


def median(values):
    if not values:
        return ()
    k = len(values)//2
    return (values[k],)+median(values[:k])+median(values[k+1:])


def matching_trace(B, marker, word, width):
    """Exact ordinary marker update on finite held-span binary field.

    B consists of lower ranks; adding marker gives the next true LOW set.
    Each chosen diagonal lies in [width,2width), so any inversion in
    these 2width sites is automatically an isolated adjacent g-pair.
    """
    total, lefts, rights, events = 0, 0, 0, []
    for step, g in enumerate(word):
        left = marker >= g and not (B >> (marker-g)) & 1
        right = marker+g < 2*width and (B >> (marker+g)) & 1
        assert not (left and right)
        if left or right:
            events.append((step, g, marker, 'L' if left else 'R'))
        if left:
            marker -= g
            lefts += 1
        elif right:
            marker += g
            rights += 1
        I = (~B) & (B >> g)
        assert not I & (I << g)
        B = (B | I) & ~(I << g)
        assert not (B >> marker) & 1
    return dict(left=lefts, right=rights, events=events, marker=marker)


def run(width, samples=10000):
    rng = Random(574141+width)
    words = dict(median=median(tuple(range(width, 2*width))),
                 ascending=tuple(range(width, 2*width)),
                 descending=tuple(range(2*width-1, width-1, -1)))
    best = {name: None for name in words}
    for trial in range(samples):
        marker = rng.randrange(2*width)
        B = rng.getrandbits(2*width) & ~(1 << marker)
        for name, word in words.items():
            record = matching_trace(B, marker, word, width)
            if best[name] is None or record['left'] > best[name]['left']:
                best[name] = dict(record, initial_B=B, initial_marker=marker)
    for name, witness in best.items():
        print(dict(width=width, samples=samples, order=name, **witness,
                   scope='arbitrary genuine halfband binary field, sampled marker only'),
              flush=True)


def dense_word(n):
    word = []
    h = 1 << (n-1).bit_length()
    while h > 1:
        h //= 2
        word.extend(median(tuple(range(h, min(2*h, n)))))
    return tuple(word)


def full_trace(B, marker, word, n, want_events=False):
    fee = 0
    events = []
    for step, g in enumerate(word):
        left = marker >= g and not (B >> (marker-g)) & 1
        right = marker+g < n and (B >> (marker+g)) & 1
        assert not (left and right)
        if want_events and (left or right):
            events.append((g, marker, 'L' if left else 'R'))
        marker += g*(right-left)
        fee += left
        I = (~B) & (B >> g)
        B = (B | I) & ~(I << g)
    return fee, events


def hill_dense(n, trials=4000, restarts=4):
    from math import exp, log2
    rng = Random(n+17419)
    word = dense_word(n)
    best = None
    for restart in range(restarts):
        marker = rng.randrange(n)
        B = rng.getrandbits(n) & ~(1 << marker)
        fee, _ = full_trace(B, marker, word, n)
        for trial in range(trials):
            if rng.random() < .1:
                newmarker = rng.randrange(n)
                newB = B & ~(1 << newmarker)
            else:
                site = rng.randrange(n)
                newmarker = marker
                newB = B ^ (1 << site) if site != marker else B
            f, _ = full_trace(newB, newmarker, word, n)
            temp = max(.05, .8*(1-trial/trials))
            if f >= fee or rng.random() < exp((f-fee)/temp):
                B, marker, fee = newB, newmarker, f
            if best is None or fee > best[0]:
                best = (fee, B, marker)
    fee, B, marker = best
    _, events = full_trace(B, marker, word, n, True)
    print(dict(n=n, trials=trials, restarts=restarts, max_found_marker=fee,
               over_log2=fee/log2(n), initial_marker=marker, initial_LOW=B,
               events=events,
               scope='one ordinary marker on arbitrary input, exact dense-word history'),
          flush=True)


def reverse_dense(n, trials=100):
    """Build only valid complete ordinary trajectories backward from sorted.

    Every tentative inverse comparator is checked against BOTH actual
    threshold ideals at the preceding checkpoint. This is adversarial
    source construction, not a new bound or an input-dependent gap word.
    """
    from math import log2
    rng = Random(n+29191)
    word = dense_word(n)
    best = None
    for trial in range(trials):
        rank = rng.randrange(n)
        B = (1 << rank)-1
        marker = rank
        fee = 0
        for step in range(len(word)-1, -1, -1):
            g = word[step]
            prior = word[:step]
            below = [sum(1 << (i-h) for h in prior if h <= i) for i in range(n)]
            above = [sum(1 << (i+h) for h in prior if i+h < n) for i in range(n)]
            after_B, after_marker = B, marker
            used = set()
            choices = []
            if marker+g < n and not (B >> (marker+g)) & 1:
                choices.append((marker, marker+g, 'L'))
            if marker >= g and (B >> (marker-g)) & 1:
                choices.append((marker-g, marker, 'R'))
            if rng.random() < .2:
                choices.reverse()
            for i, j, direction in choices:
                if direction == 'L':
                    z = (B | (1 << marker)) ^ (1 << i) ^ (1 << j)
                else:
                    z = B ^ (1 << i) ^ (1 << j)
                if z & above[i] or (~z) & below[j]:
                    continue
                if direction == 'L':
                    marker = j
                    fee += 1
                else:
                    B = z
                    marker = i
                used.update((i, j))
                break
            candidates = [i for i in range(n-g)
                          if i not in used and i+g not in used
                          and i != marker and i+g != marker
                          and (B >> i) & 1 and not (B >> (i+g)) & 1]
            rng.shuffle(candidates)
            for i in candidates:
                j = i+g
                if i in used or j in used or rng.random() < .25:
                    continue
                z = B ^ (1 << i) ^ (1 << j)
                zp = z | (1 << marker)
                if z & above[i] or (~z) & below[j]:
                    continue
                if zp & above[i] or (~zp) & below[j]:
                    continue
                B = z
                used.update((i, j))
            check_B = B
            left = marker >= g and not (B >> (marker-g)) & 1
            right = marker+g < n and (B >> (marker+g)) & 1
            check_marker = marker+g*(right-left)
            I = (~check_B) & (check_B >> g)
            check_B = (check_B | I) & ~(I << g)
            assert (check_B, check_marker) == (after_B, after_marker)
            assert all(not ((~B) & (B >> h))
                       and not ((~(B | (1 << marker))) & ((B | (1 << marker)) >> h))
                       for h in prior)
        forward_fee, events = full_trace(B, marker, word, n, True)
        assert forward_fee == fee
        if best is None or fee > best[0]:
            best = (fee, B, marker, rank, events)
    fee, B, marker, rank, events = best
    print(dict(n=n, trials=trials, constructed_max_marker=fee,
               over_log2=fee/log2(n), initial_LOW=B, initial_marker=marker,
               marker_rank=rank, events=events,
               scope='valid backward ordinary histories, no universal fee bound'),
          flush=True)


if __name__ == '__main__':
    import sys
    for width in tuple(map(int, sys.argv[1:])) or (8, 16, 32, 64, 128):
        run(width, 2000)
