"""Root independent checks of growing-history partial-pair certificates."""
from itertools import combinations, permutations, product


def inversion(word):
    return sum(a > b for i, a in enumerate(word) for b in word[i + 1:])


def partial_pair():
    local = [p for p in permutations(range(4))
             if p.index(0) < p.index(2) and p.index(1) < p.index(3)]
    assert max(map(inversion, local)) == 3
    overlap = [p for p in local if set(p[:2]) == {0, 1}]
    assert max(map(inversion, overlap)) == 2
    return len(local), len(overlap)


def height_cuts():
    count = 0
    for k in range(2, 6):
        for eta in product(range(3), repeat=2 * k):
            if any(eta[r] == 2 and eta[r - 1] == 0
                   for r in range(1, 2 * k)):
                continue
            delta = sum(eta[::2]) - sum(eta[1::2])
            pe = eta[::2].count(1)
            po = eta[1::2].count(1)
            assert abs(delta) <= pe + po + 2
            deficiency = pe * (pe - 1) // 2 + po * (po - 1) // 2
            assert 4 * deficiency >= (pe + po - 1) ** 2 - 1
            count += 1
    return count


def witness(k):
    n = 4 * k
    rank_word = (list(range(1, 2 * k, 2)) + list(range(0, 2 * k, 2))
                 + list(range(2 * k + 1, n, 2))
                 + list(range(2 * k, n, 2)))
    ranks = [0] * n
    for rank, token in enumerate(rank_word):
        ranks[token] = rank
    assert all(ranks[i] < ranks[i + h] for h in (2 * k, 2 * k + 1)
               for i in range(n - h))
    output = [None] * n
    output[::2] = sorted(ranks[::2])
    output[1::2] = sorted(ranks[1::2])
    score = inversion(output)
    assert score == k * (k + 1)
    assert sum(abs(v - i) for i, v in enumerate(output)) == 2 * score


def d8_actual():
    count = 0
    for ranks in permutations(range(8)):
        if any(ranks[i] > ranks[i + h] for h in (4, 5)
               for i in range(8 - h)):
            continue
        reward = inversion(ranks[::2]) + inversion(ranks[1::2])
        deficiency = 6 - reward
        delta_max = 0
        for t in range(9):
            eta = tuple((ranks[r] < t) + (ranks[r + 4] < t)
                        for r in range(4))
            pe = eta[::2].count(1)
            po = eta[1::2].count(1)
            assert deficiency >= pe * (pe - 1) // 2 + po * (po - 1) // 2
            delta_max = max(delta_max,
                            abs(sum(eta[::2]) - sum(eta[1::2])))
        out = [None] * 8
        out[::2], out[1::2] = sorted(ranks[::2]), sorted(ranks[1::2])
        assert inversion(out) <= 4 * delta_max
        assert (delta_max - 3) ** 2 <= 4 * deficiency + 1 if delta_max >= 3 else True
        count += 1
    return count


if __name__ == '__main__':
    for k in range(2, 101):
        witness(k)
    print({'local_pair_orders': partial_pair(), 'legal_height_cuts': height_cuts(),
           'actual_d8_assignments': d8_actual(), 'witness_k': (2, 100), 'passed': True})
