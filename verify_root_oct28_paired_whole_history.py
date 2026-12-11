"""All-input history audit of the new paired family's deterministic ceiling."""
from fractions import Fraction
from math import isqrt
from pathlib import Path
from random import Random
import json


def complete(a, g):
    a = list(a)
    W = C = B = 0
    for i in range(g, len(a)):
        B += 1
        key, j = a[i], i
        while j >= g:
            C += 1
            if a[j-g] <= key:
                break
            a[j] = a[j-g]
            j -= g
            W += 1
        a[j] = key
    return a, (W, C, B)


def pair_schedule(n, K, H, rng):
    h = (n-1)//2
    while h >= H:
        first = h if h % 2 else h+1
        count = (h+h//K)//2-h//2
        q = first+2*rng.randrange(count)
        yield h, q
        h = K*h//(K+1)-2


def main():
    rng = Random(28811)
    counts = dict(conductor_certificates=0, whole_histories=0,
                  actual_pair_blocks=0, entry_span_checks=0,
                  geometric_sum_checks=0, final_passes=0)
    for q in range(5, 121, 2):
        p = q-2
        conductor = (q-1)*(q-3)
        representatives = [None]*p
        for a in range(p):
            representatives[a*q % p] = a*q
        assert max(representatives)-p+1 == conductor
        for t in range(conductor, conductor+2*q):
            assert representatives[t % p] <= t
        # The preceding integer is a genuine hole, certifying sharpness
        # of this two-generator conductor rather than of sorting cost.
        assert representatives[(conductor-1) % p] > conductor-1
        counts['conductor_certificates'] += 1
    examples = []
    for n in [64, 96, 129, 257, 513, 1025]:
        K, H = 8, 32
        for sample in range(12):
            if sample == 0:
                original = list(range(n-1, -1, -1))
            elif sample == 1:
                original = list(range(n//2, n))+list(range(n//2))
            else:
                original = list(range(n))
                rng.shuffle(original)
            schedule = list(pair_schedule(n, K, H, rng))
            a = original
            previous_q = None
            history_total = 0
            local_bounds = []
            for h, q in schedule:
                if previous_q is not None:
                    conductor = (previous_q-1)*(previous_q-3)
                    assert conductor < 16*h*h
                    for lag in range(conductor, n):
                        assert all(a[i] < a[i+lag] for i in range(n-lag))
                    counts['entry_span_checks'] += 1
                b, cost1 = complete(a, q)
                a, cost2 = complete(b, q-2)
                total = sum(cost1)+sum(cost2)
                general = Fraction(4*n*n, h)+4*n
                assert total <= general
                if previous_q is not None:
                    assert total <= 128*n*h+4*n
                bound = 128*n*min(Fraction(n, h), h)+4*n
                assert total <= bound
                assert all(a[i] < a[i+q] for i in range(n-q))
                assert all(a[i] < a[i+q-2] for i in range(n-q+2))
                local_bounds.append(bound)
                previous_q = q
                history_total += total
                counts['actual_pair_blocks'] += 1
            a, final = complete(a, 1)
            assert a == list(range(n))
            history_total += sum(final)
            if schedule:
                assert sum(final) <= 32*n*H*H+2*n
            else:
                assert n <= 2*H and sum(final) <= n*(n+1)
            s = isqrt(n)
            if s*s < n:
                s += 1
            shape_sum = sum(min(Fraction(n, h), h) for h, _ in schedule)
            assert shape_sum <= 2*(K+1)*s
            assert history_total <= 256*(K+1)*n*s+4*n*len(schedule)+32*n*H*H+2*n
            counts['whole_histories'] += 1
            counts['geometric_sum_checks'] += 1
            counts['final_passes'] += 1
            if sample < 2:
                examples.append(dict(n=n, input='reverse' if sample == 0 else 'half rotation',
                                     pairs=len(schedule), actual_TOTAL=history_total))
    result = dict(status='PASS', counts=counts, examples=examples,
                  scope='structural all-input O(N^1.5) ceiling for paired support; no matching lower or improved global optimum')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'examples'}))


if __name__ == '__main__':
    main()
