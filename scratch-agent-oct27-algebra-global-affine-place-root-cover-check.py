"""New AC positive cover verification with arbitrary true physical weights."""
from heapq import heappop, heappush
from itertools import product
from pathlib import Path
from random import Random
import json


def digits(q, radices):
    following = []
    for b in radices:
        following.append(q % b)
        q //= b
    return following


def apery(H, gaps):
    infinity = 1+H*max(gaps)
    w = [infinity]*H
    w[0] = 0
    queue = [(0, 0)]
    while queue:
        distance, residue = heappop(queue)
        if distance != w[residue]:
            continue
        for g in gaps:
            value = distance+g
            s = value % H
            if value < w[s]:
                w[s] = value
                heappush(queue, (value, s))
    return w


def main():
    counts = dict(radix_boxes=0, nonmonotone_paths=0, physical_states=0,
                  residue_representations=0, conductor_checks=0)
    rng = Random(271028)
    for length in range(1, 5):
        for radices in product(range(2, 5), repeat=length):
            places = [1]
            for b in radices:
                places.append(places[-1]*b)
            Q = places[-1]
            records = []
            for q in range(Q):
                ds = digits(q, radices)
                records.append((q+sum(ds), ds))
            counts['radix_boxes'] += 1
            if any(records[i+1][0] < records[i][0] for i in range(Q-1)):
                counts['nonmonotone_paths'] += 1
            for H in sorted({2, min(Q, 7), min(Q, 19), Q}):
                if H > Q:
                    continue
                U = 1+rng.randrange(1, 6)*H
                gaps = [(1+P) % H + rng.randrange(1, 6)*H for P in places[:-1]]
                gaps[0] = 2*U
                M = U+sum((b-1)*g for b, g in zip(radices, gaps))
                for r in range(H):
                    q = next(q for q, (f, ds) in enumerate(records) if f >= r)
                    extra = 0
                    if records[q][0] != r:
                        q -= 1
                        extra = 1
                    ds = records[q][1]
                    representative = extra*U+sum(a*g for a, g in zip(ds, gaps))
                    assert representative % H == r and representative <= M
                    counts['residue_representations'] += 1
                w = apery(H, [H, U, *gaps])
                assert max(w) <= M
                assert max(w)-H+1 <= max(0, M-H+1)
                counts['physical_states'] += 1
                counts['conductor_checks'] += 1
    result = dict(scope='new affine mixed-radix positive cover only', counts=counts)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
