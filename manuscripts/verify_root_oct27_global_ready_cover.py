"""Fresh physical executions and independent residue shortest paths."""
from heapq import heappop, heappush
from pathlib import Path
from random import Random
import json


def distances(H, generators):
    inf = H*max(generators)+1
    w = [0]+[inf]*(H-1)
    queue = [(0, 0)]
    while queue:
        value, r = heappop(queue)
        if w[r] != value:
            continue
        for g in generators:
            s = (r+g) % H
            if value+g < w[s]:
                w[s] = value+g
                heappush(queue, (value+g, s))
    return w


def ordered(x, g):
    return all(x[i] < x[i+g] for i in range(max(0, len(x)-g)))


def insertion(x, g):
    W = C = 0
    for i in range(g, len(x)):
        key, j = x[i], i
        while j >= g:
            C += 1
            if x[j-g] < key:
                break
            x[j] = x[j-g]
            j -= g
            W += 1
        x[j] = key
    return W, C, max(0, len(x)-g)


def main():
    data = json.loads(Path('scratch_root_oct27_global_ready_cover.json').read_text())
    counts = dict(words=0, independent_apery_states=0, histories=0,
                  actual_passes=0, parent_checks=0, moves=0, comparisons=0,
                  scans=0, separately_paid_entry_total=0)
    rng = Random(27102741)
    for row in data['results']:
        H = 1 << row['h']
        generators = [H, H+1]
        w = distances(H, generators)
        for g in row['word']:
            assert g < w[g % H]
            assert 2*g >= w[2*g % H] and 3*g >= w[3*g % H]
            generators.append(g)
            w = distances(H, generators)
            counts['independent_apery_states'] += 1
        assert max(w)-H+1 == row['conductor']
        assert all(g >= w[g % H] for g in row['near_table'])
        counts['words'] += 1
        lengths = [3*H+17]
        if H <= 64:
            lengths.append(H*H+H+3)
        for n in lengths:
            x = list(range(n))
            rng.shuffle(x)
            for g in (H, H+1):
                counts['separately_paid_entry_total'] += sum(insertion(x, g))
            for g in row['word']:
                assert ordered(x, 2*g) and ordered(x, 3*g)
                counts['parent_checks'] += 2
                W, C, scans = insertion(x, g)
                assert W <= n//2 and C <= W+scans
                assert W+C+scans <= 3*n
                counts['moves'] += W
                counts['comparisons'] += C
                counts['scans'] += scans
                counts['actual_passes'] += 1
            assert all(ordered(x, g) for g in row['near_table'])
            counts['histories'] += 1
    Path(__file__).with_suffix('.json').write_text(json.dumps(counts, indent=2))
    print(json.dumps(counts))


if __name__ == '__main__':
    main()
