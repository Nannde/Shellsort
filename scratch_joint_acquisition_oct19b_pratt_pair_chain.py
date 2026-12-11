"""Discovery check: repeated adjacent-rank Pratt gaps shrink by >=3/2?"""
from itertools import permutations
from random import Random
from scratch_joint_acquisition_oct19b_pair_population import gap, smooth


def check(x):
    a = list(x)
    prior = {}
    for h in smooth(6*len(a)):
        if h >= len(a):
            continue
        for p in gap(a, h):
            if p[1]-p[0] != 1:
                continue
            if p in prior and 3*h > 2*prior[p]:
                return p, prior[p], h
            prior[p] = h
    return None


count = 0
for n in range(2, 9):
    for x in permutations(range(n)):
        out = check(x)
        count += 1
        if out:
            print(dict(counter=x, pair_prior_gap_newgap=out, checked=count), flush=True)
            raise SystemExit
    print(dict(n=n, passed=True, cumulative=count), flush=True)
rng = Random(256619)
for n in (16, 32, 64, 128):
    for _ in range(2000):
        x = list(range(n))
        rng.shuffle(x)
        out = check(x)
        count += 1
        if out:
            print(dict(counter=x, pair_prior_gap_newgap=out, checked=count), flush=True)
            raise SystemExit
print(dict(no_counter=True, checked=count))
