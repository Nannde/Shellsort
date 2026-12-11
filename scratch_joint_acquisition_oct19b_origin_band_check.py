"""Fresh actual band-origin supports, including external I transport."""
from math import log, floor
from random import Random
from scratch_joint_acquisition_oct19b_pair_population import smooth

histories = intervals = bands = moves = transports = 0
rng = Random(610192)
for n in (16, 32, 64, 128, 256):
    for trial in range(16):
        entry = list(range(n))
        rng.shuffle(entry)
        for lo, hi in ((0, n), (n//3, n//3+2), (n//4, n//2),
                       (n//3, 2*n//3), (0, n//2)):
            a = entry[:]
            supports = {}
            current_band = None
            inband = 0
            k = hi-lo
            for h in smooth(6*n):
                if h >= n:
                    continue
                b = floor(log(h)/log(4/3))
                if b != current_band:
                    if current_band is not None:
                        assert 2*log(2)*inband <= k*log(k)+1e-8
                    current_band = b
                    supports = {p: {v} for p, v in enumerate(a) if lo <= v < hi}
                    inband = 0
                    bands += 1
                touched = set()
                for i in range(h, n):
                    j = i
                    while j >= h and a[j-h] > a[j]:
                        p, q = j-h, j
                        assert p not in touched and q not in touched
                        touched.update((p,q))
                        sp, sq = supports.pop(p, None), supports.pop(q, None)
                        if sp is not None and sq is not None:
                            assert sp.isdisjoint(sq)
                            union = sp | sq
                            supports[p] = union
                            supports[q] = union
                            inband += 1
                            moves += 1
                        elif sp is not None:
                            supports[q] = sp
                            transports += 1
                        elif sq is not None:
                            supports[p] = sq
                            transports += 1
                        a[p], a[q] = a[q], a[p]
                        j -= h
                assert set(supports) == {p for p,v in enumerate(a) if lo<=v<hi}
                phi = sum(log(len(s)) for s in supports.values())
                assert 2*log(2)*inband <= phi+1e-8
                assert phi <= k*log(k)+1e-8
            assert a == list(range(n))
            assert 2*log(2)*inband <= k*log(k)+1e-8
            intervals += 1
        histories += 1
print(dict(actual_histories=histories, original_intervals=intervals,
           actual_band_entries=bands, internal_successes=moves,
           external_transports=transports, all_origin_disjointness=True))
