"""Independent actual-pass and globally clocked merge-ledger verification."""
from random import Random


def shell(x, gap):
    x = x[:]
    moves = 0
    for i in range(gap, len(x)):
        v = x[i]
        j = i
        while j >= gap and x[j - gap] > v:
            x[j] = x[j - gap]
            j -= gap
            moves += 1
        x[j] = v
    return x, moves


def global_merge_price(original, old_gap, new_gap):
    assert old_gap == 2 * new_gap
    rank_positions = sorted(range(len(original)), key=original.__getitem__)
    counts = [0] * old_gap
    twice = 0
    for pos in rank_positions:
        residue = pos % old_gap
        c = residue % new_gap
        a, b = counts[c], counts[c + new_gap]
        twice += abs(a - b - ((a + b) % 2))
        counts[residue] += 1
    assert twice % 2 == 0
    return twice // 2


def tree_price(original, top_gap, levels):
    rank_positions = sorted(range(len(original)), key=original.__getitem__)
    top_counts = [0] * top_gap
    twice = 0
    for pos in rank_positions:
        top_residue = pos % top_gap
        for level in range(1, levels + 1):
            new_gap = top_gap // (2 ** level)
            old_gap = 2 * new_gap
            c = pos % new_gap
            a = sum(top_counts[r] for r in range(c, top_gap, old_gap))
            b = sum(top_counts[r] for r in range(c + new_gap, top_gap, old_gap))
            twice += abs(a - b - ((a + b) % 2))
        top_counts[top_residue] += 1
    assert twice % 2 == 0
    return twice // 2


def main():
    rng = Random(610156)
    transitions = tails = 0
    for size in range(2, 97):
        for top_gap in (2, 4, 8, 16):
            if top_gap >= size:
                continue
            levels = top_gap.bit_length() - 1
            for _ in range(10):
                original = list(range(size))
                rng.shuffle(original)
                actual, _ = shell(original, top_gap)
                current = top_gap
                total = 0
                for _ in range(levels):
                    following = current // 2
                    expected = global_merge_price(actual, current, following)
                    actual, cost = shell(actual, following)
                    assert expected == cost
                    total += cost
                    current = following
                    transitions += 1
                assert total == tree_price(original, top_gap, levels)
                tails += 1
    for k in range(2, 201):
        original = [-1] * (4 * k)
        for a in range(k):
            original[2 * a] = 4 * k - 2 - 2 * a
            original[2 * a + 2 * k] = 4 * k - 1 - 2 * a
            original[2 * a + 1] = 2 * k - 2 - 2 * a
            original[2 * a + 1 + 2 * k] = 2 * k - 1 - 2 * a
        actual, prefix = shell(original, 2 * k)
        assert prefix == 0
        actual, reward = shell(actual, 2)
        assert reward == 3 * k * (k - 1)
        expected = global_merge_price(actual, 2, 1)
        actual, terminal = shell(actual, 1)
        assert terminal == expected == k * (2 * k + 1)
    print(f"passed {transitions} actual one-level transitions, {tails} exact "
          "globally clocked dyadic tails with ragged lengths, and "
          "199 zero-deficiency three-layer counterexamples")


if __name__ == "__main__":
    main()
