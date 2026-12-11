"""Fresh hard-cap phase checker for HM1--2; no frozen tools invoked."""
from math import gcd
from random import Random
from scratch_root_oct19_digital_origin_entropy_check import execute
from scratch_joint_acquisition_oct19b_pair_population import smooth

histories = passes = moves = boundary_moves = repeated_moves = 0
for B, t, rows in ((2, 4, 16), (4, 3, 8), (8, 2, 8)):
    K = B**t
    n = K*rows
    R = 4*K
    m = 6*R//K
    hs = smooth(m)
    for seed in range(12):
        rng = Random(6101900+seed)
        a = list(range(n))
        for start in range(0, n, R):
            block = a[start:start+R]
            rng.shuffle(block)
            a[start:start+R] = block
        assert max(abs(i-v) for i, v in enumerate(a)) <= R
        cores = [K]
        for j in range(t):
            step = B**j
            c = rng.choice([v for v in range(1, K//step) if gcd(v, B) == 1])
            cores.append(K+step*c)
        anchor_gaps = []
        for core in cores:
            entry = a[:]
            for h in hs:
                gap = h*core
                if gap >= n:
                    continue
                swaps, matching = execute(a, gap)
                assert matching
                if 3*h >= m:
                    assert not swaps
                    boundary_moves += len(swaps)
                passes += 1
                moves += len(swaps)
                assert max(abs(i-v) for i, v in enumerate(a)) <= R
                if core == K:
                    anchor_gaps.append(gap)
            direct = entry[:]
            execute(direct, core)
            assert direct == a
        for gap in anchor_gaps:
            swaps, matching = execute(a, gap)
            assert not swaps
            repeated_moves += len(swaps)
        histories += 1
print(dict(hard_actual_histories=histories, literal_passes=passes,
           matching_moves=moves, boundary_moves=boundary_moves,
           repeated_anchor_moves=repeated_moves))
