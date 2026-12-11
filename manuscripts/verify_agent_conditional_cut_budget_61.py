"""Independent integer checks for exact marked-cut budgets and D8 tradeoff."""

from itertools import combinations, combinations_with_replacement, permutations
from fractions import Fraction
from random import Random


def tri(z):
    z = max(z, 0)
    return z * (z + 1) // 2


def inv(word):
    return sum(x > y for i, x in enumerate(word) for y in word[i + 1:])


def merges(aa, bb):
    n = len(aa) + len(bb)
    for apos in combinations(range(n), len(aa)):
        aset = set(apos)
        ai = bi = 0
        word = []
        for position in range(n):
            if position in aset:
                word.append(aa[ai])
                ai += 1
            else:
                word.append(bb[bi])
                bi += 1
        yield tuple(word)


def respects(word, arcs):
    rank = {token: i for i, token in enumerate(word)}
    return all(rank[x] < rank[y] for x, y in arcs
               if x in rank and y in rank)


def verify_corridor(m, lower, upper):
    aa, bb = list(range(0, 2 * m, 2)), list(range(1, 2 * m, 2))
    arcs = []
    for i, (lo, up) in enumerate(zip(lower, upper)):
        if lo:
            arcs.append((bb[lo - 1], aa[i]))
        if up < m:
            arcs.append((aa[i], bb[up]))
    words = [word for word in merges(aa, bb) if respects(word, arcs)]
    assert words
    cache = {}

    def induced_max(selected):
        selected = frozenset(selected)
        if selected not in cache:
            cache[selected] = max(inv(word) for word in merges(
                [x for x in aa if x in selected],
                [x for x in bb if x in selected]) if respects(word, arcs))
        return cache[selected]

    groups = {}
    marked_groups = {}
    n = 2 * m
    marks = (n // 3, 2 * n // 3)
    for word in words:
        score = inv(word)
        for t in range(n + 1):
            selected = frozenset(word[:t])
            groups[selected] = max(groups.get(selected, -1), score)
        key = tuple(frozenset(word[:t]) for t in marks)
        marked_groups[key] = max(marked_groups.get(key, -1), score)
    full = frozenset(range(n))
    for selected, exact in groups.items():
        remaining = full - selected
        ii = sum(x in selected for x in aa)
        jj = sum(x in selected for x in bb)
        cross = sum(x > y for x in selected for y in remaining)
        assert cross == tri(ii - jj - 1) + tri(jj - ii)
        budget = induced_max(selected) + cross + induced_max(remaining)
        assert budget == exact, (m, lower, upper, selected, budget, exact)
    for marked, exact in marked_groups.items():
        cuts = (frozenset(),) + marked + (full,)
        rank_blocks = [cuts[i + 1] - cuts[i] for i in range(len(cuts) - 1)]
        cross = sum(x > y for k, block in enumerate(rank_blocks)
                    for later in rank_blocks[k + 1:]
                    for x in block for y in later)
        formula = 0
        for previous, selected in zip(cuts, cuts[1:]):
            ip = sum(x in previous for x in aa)
            jp = sum(x in previous for x in bb)
            ii = sum(x in selected for x in aa)
            jj = sum(x in selected for x in bb)
            formula += (tri(ii - jj - 1) - tri(ip - jj - 1)
                        + tri(jj - ii) - tri(jp - ii))
        assert formula == cross
        budget = sum(induced_max(block) for block in rank_blocks) + cross
        assert budget == exact
    return len(groups), len(marked_groups), len(words)


def insertion(values, gap):
    values = list(values)
    moves = 0
    for i in range(gap, len(values)):
        key = values[i]
        j = i
        while j >= gap and values[j - gap] > key:
            values[j] = values[j - gap]
            j -= gap
            moves += 1
        values[j] = key
    return values, moves


def verify_d8():
    arcs = [(i, i + g) for g in (5, 4) for i in range(8 - g)]
    pareto = {}
    pairs = set()
    count = 0
    for values in permutations(range(8)):
        if any(values[i] > values[j] for i, j in arcs):
            continue
        after5, moves5 = insertion(values, 5)
        after4, moves4 = insertion(after5, 4)
        assert moves5 == moves4 == 0 and after4 == list(values)
        after2, reward = insertion(after4, 2)
        footrule = sum(abs(x - i) for i, x in enumerate(after2))
        post_inv = inv(after2)
        assert footrule == 2 * post_inv
        assert reward <= 6 and post_inv <= 7 and reward + post_inv <= 11
        if post_inv == 7:
            assert reward <= 4
            assert {values[i] for i in range(0, 8, 2)} == {2, 4, 6, 7}
        if reward == 6:
            assert post_inv <= 5
        pairs.add((reward, footrule))
        pareto[footrule] = max(pareto.get(footrule, -1), reward)
        count += 1
    assert count == 1385
    assert (6, 10) in pairs and (4, 14) in pairs
    assert max(r + 2 * f for r, f in pairs) == 32
    assert max(r for r, _ in pairs) + 2 * max(f for _, f in pairs) == 34
    for weight in (Fraction(0), Fraction(1, 4), Fraction(1, 2),
                   Fraction(1), Fraction(2), Fraction(3)):
        assert max(r + weight * f for r, f in pairs) == max(
            6 + 10 * weight, 4 + 14 * weight)
    for values, expected in (
            ((5, 3, 1, 0, 7, 6, 4, 2), (6, 10)),
            ((4, 1, 2, 0, 7, 5, 6, 3), (4, 14))):
        assert all(values[i] < values[j] for i, j in arcs)
        output, reward = insertion(values, 2)
        assert (reward, sum(abs(x - i) for i, x in enumerate(output))) == expected
    return count, sorted(pareto.items())


def main():
    cases = cuts = marked = words = 0
    for m in range(1, 4):
        caps = list(combinations_with_replacement(range(m + 1), m))
        for lower in caps:
            for upper in caps:
                if all(l <= u for l, u in zip(lower, upper)):
                    cc, mm, ww = verify_corridor(m, lower, upper)
                    cuts += cc
                    marked += mm
                    words += ww
                    cases += 1
    rng = Random(610143)
    for m in (4, 5):
        for _ in range(100):
            lower = sorted(rng.randrange(m + 1) for _ in range(m))
            other = sorted(rng.randrange(m + 1) for _ in range(m))
            upper = [max(l, u) for l, u in zip(lower, other)]
            cc, mm, ww = verify_corridor(m, lower, upper)
            cuts += cc
            marked += mm
            words += ww
            cases += 1
    print(f"conditional identities passed: {cases} corridors, {words} "
          f"complete merges, {cuts} single cuts, {marked} two-mark laws")
    count, frontier = verify_d8()
    print(f"actual D8 prefix(5,4)->2 passed: {count} assignments; "
          f"F-conditioned R maxima {frontier}; exact joint 32 vs separate 34")


if __name__ == "__main__":
    main()
