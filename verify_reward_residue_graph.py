"""Root checks of the actual shared reward/residue-height graph budget."""
from fractions import Fraction
from random import Random


def word_to_ranks(word):
    ranks = [0] * len(word)
    for rank, token in enumerate(word):
        ranks[token] = rank
    return ranks


def extension(h, k, shifts, rng):
    n = 2 * k * h
    adjacency = [[] for _ in range(n)]
    indegree = [0] * n
    for gap in (k * h, *(k * h + s for s in shifts)):
        for i in range(n - gap):
            adjacency[i].append(i + gap)
            indegree[i + gap] += 1
    available = [i for i in range(n) if not indegree[i]]
    word = []
    while available:
        token = available.pop(rng.randrange(len(available)))
        word.append(token)
        for nxt in adjacency[token]:
            indegree[nxt] -= 1
            if not indegree[nxt]:
                available.append(nxt)
    assert len(word) == n
    return word_to_ranks(word)


def check(h, k, shifts, ranks):
    m = h * k
    n = 2 * m
    assert all(ranks[i] < ranks[i + gap]
               for gap in (m, *(m + s for s in shifts))
               for i in range(n - gap))
    reward = sum(ranks[i] > ranks[j] for c in range(h)
                 for i in range(c, n, h) for j in range(i + h, n, h))
    baseline = 3 * h * k * (k - 1) // 2
    deficit = baseline - reward
    assert deficit >= 0
    edges = {tuple(sorted((c, (c + s) % h)))
             for c in range(h) for s in shifts}
    degree = max(sum(c in edge for edge in edges) for c in range(h))
    normalized_gap = (Fraction(h, h - 1) if len(edges) == h * (h - 1) // 2
                      else Fraction(8, h * h))
    # Cycle normalized gap >=8/h², complete graph exactly h/(h−1).
    eta = [0] * m
    counts = [0] * h
    partial = [0] * h
    coarea = 0
    for t, token in enumerate(sorted(range(n), key=ranks.__getitem__), 1):
        r = token % m
        c = r % h
        assert eta[r] == (0 if token < m else 1)
        partial[c] += 1 if eta[r] == 0 else -1
        eta[r] += 1
        counts[c] += 1
        assert deficit >= sum(p * (p - 1) // 2 for p in partial)
        assert sum(p * p for p in partial) <= 3 * deficit + h
        for a, b in edges:
            assert abs(counts[a] - counts[b]) <= partial[a] + partial[b] + 2
        energy = sum((counts[a] - counts[b]) ** 2 for a, b in edges)
        assert energy <= 4 * degree * (3 * deficit + 2 * h)
        variance = sum((Fraction(v) - Fraction(t, h)) ** 2 for v in counts)
        assert normalized_gap * degree * variance <= energy
        q, r = divmod(t, h)
        hamming = sum(abs(v - q - (c < r)) for c, v in enumerate(counts))
        coarea += hamming
    output = [0] * n
    for c in range(h):
        output[c::h] = sorted(ranks[c::h])
    assert coarea == sum(abs(v - i) for i, v in enumerate(output))
    # Squared version of the sharp-rounding coarea inequality.
    excess = max(Fraction(0), Fraction(coarea, n * h) - Fraction(1, 2))
    assert excess * excess <= Fraction(4 * (3 * deficit + 2 * h), h) / normalized_gap
    return n


def maximum_reward_score(h, k, shifts):
    m = h * k
    offset = 2 * max(shifts) + 1
    scores = [-2 * r for r in range(m)] + [-2 * r + offset for r in range(m)]
    return word_to_ranks(sorted(range(2 * m), key=lambda r: (scores[r], r)))


def terminal_witness(h, k):
    m = h * k
    word = [r for base in (0, m) for c in range(h - 1, -1, -1)
            for r in range(base + c, base + m, h)]
    return word_to_ranks(word)


if __name__ == '__main__':
    rng = Random(20261010)
    cases = thresholds = 0
    for h in range(2, 9):
        for k in range(2, 9):
            for shifts in (sorted({1, h - 1}), list(range(1, h))):
                for ranks in (maximum_reward_score(h, k, shifts), terminal_witness(h, k),
                              *(extension(h, k, shifts, rng) for _ in range(8))):
                    thresholds += check(h, k, shifts, ranks)
                    cases += 1
    print({'actual_assignments': cases, 'shared_thresholds': thresholds,
           'cycle_and_complete_graphs': True, 'passed': True})
