"""Exact positive witnesses and independent small residue closures."""
from heapq import heappop, heappush
from pathlib import Path
from random import Random
import json


def gens(h, t):
    H = 1 << h
    return [H]+[H+(1 << e) for e in range(0, h, t)]


def apery(H, gs):
    inf = H*max(gs)+1
    w = [0]+[inf]*(H-1)
    todo = [(0, 0)]
    while todo:
        value, r = heappop(todo)
        if w[r] != value:
            continue
        for g in gs:
            s = (r+g) % H
            if value+g < w[s]:
                w[s] = value+g
                heappush(todo, (value+g, s))
    return w


def run():
    stats = dict(positive_generator_witnesses=0, independent_inclusions=0,
                 full_history_equalities=0, encoded_large_witnesses=0)
    for h in range(2, 9):
        H = 1 << h
        for t in range(1, h+1):
            w = apery(H, gens(h, t))
            for k in range(h, h+t+3):
                K = 1 << k
                for e in range(k):
                    if e >= h:
                        assert (K+(1 << e)) % H == 0
                    else:
                        j, u = divmod(e, t)
                        if k-h < u:
                            continue
                        a, b = 1 << u, (1 << (k-h))-(1 << u)
                        assert b >= 0
                        assert a*(H+(1 << (j*t)))+b*H == K+(1 << e)
                    assert K+(1 << e) >= w[(K+(1 << e)) % H]
                    stats['positive_generator_witnesses'] += 1
                for oldt in range(1, k+1):
                    if k-h >= t-1 or oldt == t:
                        assert all(g >= w[g % H] for g in gens(k, oldt))
                        stats['independent_inclusions'] += 1
    rng = Random(27102799)
    for _ in range(150):
        hs = sorted(rng.sample(range(2, 11), rng.randrange(2, 6)), reverse=True)
        history = [(h, rng.randrange(1, h+1)) for h in hs]
        h, t = history[-1]
        full = [g for k, oldt in history for g in gens(k, oldt)]
        retained = gens(h, t)+[g for k, oldt in history[:-1]
                              if k-h < t-1 and oldt != t for g in gens(k, oldt)]
        assert apery(1 << h, full) == apery(1 << h, retained)
        stats['full_history_equalities'] += 1
    for h in (64, 127, 256, 1024, 4096):
        for t in (1, 3, 8, 31):
            k = h+t-1
            for e in (0, h//2, h-1):
                j, u = divmod(e, t)
                H, K = 1 << h, 1 << k
                assert (1 << u)*(H+(1 << (j*t)))+((1 << (k-h))-(1 << u))*H == K+(1 << e)
                stats['encoded_large_witnesses'] += 1
    Path(__file__).with_suffix('.json').write_text(json.dumps(stats, indent=2))
    print(json.dumps(stats))


if __name__ == '__main__':
    run()
