"""Exact quotient Mallows volume and same-source suffix risk checks.

The Gaussian multinomial here is a DISTANCE volume, not the interleaved
inversion-cost polynomial E in271. Standard-library independent calculations.
"""
from itertools import permutations, product
from functools import lru_cache
from math import factorial
from pathlib import Path
import json


def convolve(p, q):
    result = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i+j] += a*b
    return result


def mahonian(n):
    out = [1]
    for j in range(1, n+1):
        out = convolve(out, [1]*j)
    return out


def poly_at(p, t):
    return sum(value*t**j for j, value in enumerate(p))


def interleavings(counts):
    if sum(counts) == 0:
        yield ()
        return
    for r, count in enumerate(counts):
        if count:
            nxt = list(counts)
            nxt[r] -= 1
            for word in interleavings(tuple(nxt)):
                yield (r,)+word


def stable_distance(x, y):
    queues = {r: [i for i, color in enumerate(x) if color == r] for r in set(x)}
    indices = {r: 0 for r in queues}
    relative = []
    for r in y:
        relative.append(queues[r][indices[r]])
        indices[r] += 1
    return sum(relative[i] > relative[j] for i in range(len(relative)) for j in range(i+1, len(relative)))


def wordcost(x, word):
    y = list(x)
    w = c = 0
    for q in word:
        for end in range(q, len(y)):
            key = y[end]
            j = end
            while j >= q:
                c += 1
                if y[j-q] < key:
                    break
                y[j] = y[j-q]
                j -= q
                w += 1
            y[j] = key
    return w, c


def ranks_from_colors(counts, colorword):
    # Round-robin physical lists, each internally increasing.
    positions = [[] for _ in counts]
    cursor = 0
    for level in range(max(counts, default=0)):
        for r, count in enumerate(counts):
            if level < count:
                positions[r].append(cursor)
                cursor += 1
    used = [0]*len(counts)
    x = [None]*sum(counts)
    for rank, r in enumerate(colorword):
        x[positions[r][used[r]]] = rank
        used[r] += 1
    return tuple(x)


def main():
    shapes = [(1,1), (2,2), (3,3), (4,3), (2,2,2), (3,2,2), (2,2,1,1),
              (4,1,1), (3,3,1), (0,2,1), (5,0,1), (1,1,1,1), (6,), (0,)]
    centers_checked = pairs = partition_checks = sharp_checks = 0
    for counts in shapes:
        words = list(interleavings(counts))
        n = sum(counts)
        cross = (n*n-sum(m*m for m in counts))//2
        mn = mahonian(n)
        internal = [1]
        for m in counts:
            internal = convolve(internal, mahonian(m))
        block = tuple(r for r, m in enumerate(counts) for _ in range(m))
        block_index = words.index(block)
        distances = [[stable_distance(x, y) for y in words] for x in words]
        assert all(d <= cross for row in distances for d in row)
        for row_index, row in enumerate(distances):
            centers_checked += 1
            pairs += len(row)
            for t in (2, 3):
                # Vcenter(1/t) >= M_n(1/t)/prod M_m(1/t).
                # Gaussian reciprocal symmetry allows integer clearing.
                volume_scaled = sum(t**(cross-d) for d in row)
                assert volume_scaled*poly_at(internal, t) >= poly_at(mn, t)
                if row_index == block_index:
                    assert volume_scaled*poly_at(internal, t) == poly_at(mn, t)
                    sharp_checks += 1
        if n <= 7 and len(counts) > 1:
            for length in range(3):
                for word in product(range(1, n+2), repeat=length):
                    values = [wordcost(ranks_from_colors(counts, colorword), word) for colorword in words]
                    for objective in (0, 1):
                        f = [cost[objective] for cost in values]
                        maximum = max(f)
                        for t in (2, 3):
                            z = sum(t**value for value in f)
                            assert z*t**cross*poly_at(internal, t) >= t**maximum*poly_at(mn, t)
                            partition_checks += 1
        print(f'counts={counts}: all center quotient volumes and suffix risks passed', flush=True)

    # Direct chain-sort injection: reindex sites by the ranks of an arbitrary
    # center extension, then sort within each fixed list. Global distance
    # decreases by at least the number of local successful exchanges.
    sort_injections = 0
    for counts in [(2,2), (3,2), (2,2,2), (3,3)]:
        colorwords = list(interleavings(counts))
        n = sum(counts)
        positions = []
        offset = 0
        for count in counts:
            positions.append(list(range(offset, offset+count)))
            offset += count
        centers = []
        for colorword in colorwords:
            used = [0]*len(counts)
            center = [None]*n
            for rank, r in enumerate(colorword):
                center[positions[r][used[r]]] = rank
                used[r] += 1
            centers.append(center)
        for center in centers:
            rank_sites = sorted(range(n), key=lambda site: center[site])
            for x in permutations(range(n)):
                y = list(x)
                internal_inv = 0
                for chain in positions:
                    values = [x[i] for i in chain]
                    internal_inv += sum(values[i] > values[j] for i in range(len(values)) for j in range(i+1,len(values)))
                    for site, rank in zip(chain, sorted(values)):
                        y[site] = rank
                xx = [x[i] for i in rank_sites]
                yy = [y[i] for i in rank_sites]
                dx = sum(xx[i] > xx[j] for i in range(n) for j in range(i+1,n))
                dy = sum(yy[i] > yy[j] for i in range(n) for j in range(i+1,n))
                assert dx >= dy+internal_inv
                sort_injections += 1
    result = dict(chain_length_shapes=len(shapes), exact_center_volumes=centers_checked,
                  exact_pair_distances=pairs, sharp_block_center_equalities=sharp_checks,
                  exact_suffix_partition_checks=partition_checks,
                  direct_global_inv_chain_sort_injections=sort_injections,
                  passed=True,
                  scope='Universal sharp Gaussian DISTANCE volume for disjoint-chain extensions, not their physical interleaved cost law; no fixed-word small-moment theorem.')
    Path('scratch-root-chain-quotient-risk-volume-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
