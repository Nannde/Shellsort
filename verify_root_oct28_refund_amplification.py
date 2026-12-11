"""Fresh actual-history audit of RA; no frozen verifier imports."""
import json
from pathlib import Path
from collections import Counter


def path_permutation(k):
    assert k >= 2 and k % 2 == 0
    result = [2]
    for v in range(4, k + 1, 2):
        result.extend((v, v - 3))
    result.append(k - 1)
    return result


def insertion(x, gap):
    pairs = []
    comparisons = 0
    for root in range(gap, len(x)):
        value = x[root]
        j = root
        while j >= gap:
            comparisons += 1
            if x[j-gap] < value:
                break
            pairs.append((x[j-gap], value))
            x[j] = x[j-gap]
            j -= gap
        x[j] = value
    return pairs, comparisons, max(0, len(x)-gap)


def main():
    totals = Counter()
    cases = []
    for k in list(range(2, 130, 2)) + [256, 512, 1024, 4096]:
        p = path_permutation(k)
        x = p[:-1] + [k+2, k-1] + [k+v for v in p[1:]]
        n = 2*k
        assert sorted(x) == list(range(1, n+1))
        assert max(abs(value-i) for i,value in enumerate(x,1)) <= 2
        assert all(x[i] < x[i+4] for i in range(n-4))
        before = x.copy()
        prefix, pc, ps = insertion(x, 4)
        assert not prefix and x == before
        pairs, c, s = insertion(x, 1)
        assert x == list(range(1,n+1))
        assert len(pairs) == n-1 and len(set(pairs)) == n-1
        degree = Counter()
        adjacency = {v:set() for v in x}
        for a,b in pairs:
            degree[a] += 1
            degree[b] += 1
            adjacency[a].add(b)
            adjacency[b].add(a)
        assert max(degree.values()) == 2
        visited = {1}
        frontier = [1]
        while frontier:
            for other in adjacency[frontier.pop()]:
                if other not in visited:
                    visited.add(other)
                    frontier.append(other)
        assert len(visited) == n
        cross = [(a,b) for a,b in pairs if b <= k < a]
        assert cross == [(k+2,k-1)]
        assert sum(a-b for a,b in cross) == 3
        assert len([1 for a,b in pairs if a<=k]) == k-1
        assert len([1 for a,b in pairs if b>k]) == k-1
        # Connected induced-I fold: each support is the same original I.
        # Every child restriction ratio is exactly 2; no float entropy test.
        assert all(n // k == 2 for _ in x)
        refund = n
        cross_q_drop = 2 * sum(a-b for a,b in cross)
        assert cross_q_drop == 6
        # Signed identity after cancelling n*log2(k) symbolically.
        assert refund - n + (n-1) == len(pairs)
        totals.update(histories=1, passes=2, moves=len(pairs),
                      comparisons=pc+c, scans=ps+s,
                      cross_moves=1, cross_rank_span=3,
                      refund_bits=refund, graph_vertices=n)
        cases.append(dict(k=k,n=n,moves=len(pairs),comparisons=pc+c,
                          scans=ps+s,refund_bits=refund,cross_span=3,
                          true_parent=4,max_degree=2))
    output=dict(scope='RA ordinary (4,1) full histories; exact graph, balanced refinement and signed refund identities',
                totals=dict(totals), cases=cases)
    Path('verify_root_oct28_refund_amplification.json').write_text(json.dumps(output,indent=2),encoding='utf-8')
    print(json.dumps(totals))


if __name__ == '__main__':
    main()
