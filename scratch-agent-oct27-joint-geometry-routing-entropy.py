"""Fresh finite actual-pass verification of RE1, without old validators."""
from collections import Counter
from pathlib import Path
from random import Random
import json
import math


def entropy(counts):
    n = sum(counts.values())
    return -sum(c / n * math.log2(c / n) for c in counts.values()) if n else 0


def main():
    rng = Random(271030)
    rows = []
    for n in range(2, 15):
        for trial in range(6):
            samples = []
            for s in range(9):
                a = list(range(n))
                rng.shuffle(a)
                samples.append(a)
            for g in range(1, n):
                before, after = Counter(), Counter()
                zi, zj, motion = Counter(), Counter(), Counter()
                moves = 0
                for sample, a in enumerate(samples):
                    b = a.copy()
                    for r in range(g):
                        b[r::g] = sorted(b[r::g])
                    destination = {x: i for i, x in enumerate(b)}
                    for i, key in enumerate(a):
                        auxiliary, color = sample % 3, key % 4
                        j = destination[key]
                        m = (j - i) // g
                        assert j - i == m * g
                        before[auxiliary, i, color] += 1
                        after[auxiliary, j, color] += 1
                        zi[auxiliary, i] += 1
                        zj[auxiliary, j] += 1
                        motion[auxiliary, m] += 1
                    moves += sum(a[i] > a[j] for i in range(n)
                                 for j in range(i + g, n, g))
                x0 = entropy(before) - entropy(zi)
                x1 = entropy(after) - entropy(zj)
                zcounts = Counter()
                for (z, m), count in motion.items():
                    zcounts[z] += count
                hm = entropy(motion) - entropy(zcounts)
                em = sum(abs(m) * count for (z, m), count in motion.items())
                em /= n * len(samples)
                assert abs(x1 - x0) <= hm + 1e-10
                assert hm <= math.log2(3) + em + 1e-10
                assert em <= 2 * moves / (n * len(samples)) + 1e-10
                rows.append(dict(n=n, g=g, entropy_change=x1 - x0,
                                 conditional_motion_entropy=hm,
                                 expected_abs_motion=em,
                                 mean_W=moves / len(samples)))
    result = dict(checkpoints=len(rows), rows=rows,
                  scope="Actual finite complete insertion endpoints, original laws "
                        "and immutable conditional auxiliary; no coupon service bound")
    Path("scratch-agent-oct27-joint-geometry-routing-entropy-audit.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(dict(checkpoints=len(rows))))


if __name__ == "__main__":
    main()
