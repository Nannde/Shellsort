"""Fresh discovery of SAME original adjacent-pair recourse in actual Pratt."""
from collections import Counter
from random import Random
from math import log2
from scratch_joint_acquisition_oct19b_pair_population import gap, smooth


def target_score(x, hs, pair):
    a = x[:]
    hits = []
    for h in hs:
        if h < len(a) and pair in gap(a, h):
            hits.append(h)
    return len(hits), hits

rng = Random(190619)
for n in (16, 32, 64, 128, 256):
    hs = smooth(6*n)
    best = 0
    witness = None
    for trial in range(1200):
        x = list(range(n))
        rng.shuffle(x)
        counts = Counter()
        for h in hs:
            if h < n:
                counts.update(p for p in gap(x, h) if p[1]-p[0] == 1)
        score = max(counts.values(), default=0)
        if score > best:
            best = score
            witness = counts.most_common(1)[0]
    print(dict(n=n, P=sum(h<n for h in hs), max_repeat=best, witness=witness), flush=True)

for n in (32, 64, 128):
    hs = smooth(6*n)
    pair = (n//2, n//2+1)
    best = 0
    best_hits = []
    for restart in range(8):
        x = list(range(n))
        rng.shuffle(x)
        score, hits = target_score(x, hs, pair)
        for trial in range(2500):
            i, j = rng.sample(range(n), 2)
            x[i], x[j] = x[j], x[i]
            candidate, new_hits = target_score(x, hs, pair)
            if candidate >= score or rng.random() < 0.015:
                score, hits = candidate, new_hits
            else:
                x[i], x[j] = x[j], x[i]
            if score > best:
                best, best_hits = score, hits
    print(dict(hill_n=n, P=sum(h<n for h in hs), best_repeat=best, hits=best_hits), flush=True)
