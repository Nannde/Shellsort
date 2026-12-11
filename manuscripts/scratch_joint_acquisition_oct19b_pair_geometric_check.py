"""Fresh actual ANY-pair PG1--PG4 checks, including external-key recourse."""
from collections import defaultdict
from itertools import permutations
from math import log
from random import Random
from scratch_root_oct19_digital_origin_entropy_check import execute
from scratch_joint_acquisition_oct19b_pair_population import smooth

def check(x):
    a = list(x)
    histories = defaultdict(list)
    hs = smooth(6*len(a))
    moves = 0
    for h in hs:
        if h >= len(a):
            continue
        pairs, matching = execute(a, h)
        assert matching
        for p in pairs:
            if histories[p]:
                assert 3*h <= 2*histories[p][-1], (x, p, histories[p], h)
            histories[p].append(h)
        moves += len(pairs)
    assert a == list(range(len(a)))
    return len(histories), moves, max(map(len, histories.values()), default=0)

histories = pairs = moves = max_repeat = 0
for n in range(2, 9):
    for x in permutations(range(n)):
        p, w, r = check(x)
        histories += 1
        pairs += p
        moves += w
        max_repeat = max(max_repeat, r)
rng = Random(610191)
for n in (16, 32, 64, 128, 256):
    for _ in range(100):
        x = list(range(n))
        rng.shuffle(x)
        p, w, r = check(x)
        histories += 1
        pairs += p
        moves += w
        max_repeat = max(max_repeat, r)
print(dict(actual_histories=histories, original_pairs=pairs, successes=moves,
           maximum_samepair_recourse=max_repeat, all_geometric_checks=True))
