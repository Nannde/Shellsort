"""Independent exact checks for the direct D8 growth limitation."""

import argparse
from fractions import Fraction
from itertools import product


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


def chain_word(h):
    word = [h - 2, h - 1, h - 1, h - 1]
    for c in range(h - 3, -1, -1):
        word.extend((c, c + 1, c + 1, c + 2))
    word.extend((0, 0, 0, 1))
    return word


def terminal_envelope(h, t):
    k, r = divmod(t, h)
    return Fraction((4 - k) * t - max(0, t - 4 * (h - r)), 2)


def construction(h):
    word = chain_word(h)
    assert len(word) == 4 * h
    occurrence = [0] * h
    values = [-1] * (4 * h)
    rank_positions = [[] for _ in range(h)]
    for rank, c in enumerate(word):
        token = (c + h, c + 3 * h, c, c + 2 * h)[occurrence[c]]
        values[token] = rank
        occurrence[c] += 1
        rank_positions[c].append(rank)
    assert occurrence == [4] * h
    assert sorted(values) == list(range(4 * h))
    for gap in (2 * h + 1, 2 * h):
        assert all(values[i] < values[i + gap]
                   for i in range(4 * h - gap))
        output, moves = insertion(values, gap)
        assert moves == 0 and output == values
    output, reward = insertion(values, h)
    assert reward == 3 * h
    footrule = sum(abs(rank - position) for position, rank in enumerate(output))
    reverse_block = sum(abs((h - 1) * (4 - level) - 5 * c)
                        for c in range(h) for level in range(4))
    distance_by_chain = [sum(abs(rank_positions[c][level]
                                 - (4 * (h - 1 - c) + level))
                             for level in range(4)) for c in range(h)]
    assert distance_by_chain[0] == distance_by_chain[-1] == 7
    assert all(value == 8 for value in distance_by_chain[1:-1])
    assert sum(distance_by_chain) == 8 * h - 2
    assert reverse_block >= 6 * h * h - 2 * h - 4
    assert footrule >= reverse_block - (8 * h - 2)
    assert footrule >= 6 * h * h - 10 * h - 2
    assert footrule <= 6 * h * h
    return reward, footrule


def exact_diagnostic(h):
    """Literal global ideal DP with every observed cross-chain arc."""
    q = 2 * h
    size = 3**q
    powers = [3**r for r in range(q)]
    reward = [-1] * size
    footrule = [-1] * size
    joint = [-1] * size
    reward[0] = footrule[0] = joint[0] = 0
    nodes = 0
    for state in range(size):
        if reward[state] < 0:
            continue
        heights = []
        quotient = state
        for _ in range(q):
            heights.append(quotient % 3)
            quotient //= 3
        t = sum(heights)
        hh = sum(abs(heights[c] + heights[c + h]
                     - max(0, min(4, (t + h - 1 - c) // h)))
                 for c in range(h))
        nodes += 1
        for r, used in enumerate(heights):
            if used == 2 or (used == 1 and r and heights[r - 1] == 0):
                continue
            c = r % h
            i, j = heights[c], heights[c + h]
            gain = max(i - j, 0) if r < h else max(j + 1 - i, 0)
            following = state + powers[r]
            reward[following] = max(reward[following], reward[state] + gain)
            footrule[following] = max(footrule[following], footrule[state] + hh)
            joint[following] = max(joint[following], joint[state] + h * gain + 4 * hh)
    return nodes, reward[-1], footrule[-1], joint[-1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-construction-h", type=int, default=500)
    parser.add_argument("--max-exact-h", type=int, default=6)
    args = parser.parse_args()
    for h in range(3, args.max_construction_h + 1):
        construction(h)
    print(f"actual compatible constructions h=3..{args.max_construction_h} "
          "passed all arcs, pass replays, maximal R, rank-distance and F bounds")
    height_fields = 0
    for h in range(1, 6):
        for heights in product(range(5), repeat=h):
            t = sum(heights)
            reference = [max(0, min(4, (t + h - 1 - c) // h)) for c in range(h)]
            hh = sum(abs(n - a) for n, a in zip(heights, reference))
            assert hh <= terminal_envelope(h, t)
            height_fields += 1
    for h in range(1, args.max_construction_h + 1):
        sampled = sum(terminal_envelope(h, t) for t in range(1, 4 * h))
        assert sampled <= 6 * h * h
        knots = sorted(set([Fraction(k * h) for k in range(5)]
                           + [Fraction(4 * h * k, 5) for k in range(1, 5)]))
        def envelope_at(t):
            k = int(t // h)
            return ((4 - k) * t - max(0, 5 * t - 4 * h * (k + 1))) / 2
        integral = sum((right - left) * (envelope_at(left) + envelope_at(right)) / 2
                       for left, right in zip(knots, knots[1:]))
        assert integral == 6 * h * h
    print(f"universal terminal envelope passed {height_fields} height fields; "
          "exact rational integrals and sampled trapezoids verified")
    expected = {2: (55, 6, 14, 64), 3: (377, 9, 36, 162),
                4: (2584, 12, 74, 336), 5: (17711, 15, 124, 556),
                6: (121393, 18, 186, 828), 7: (832040, 21, 260, 1152)}
    for h in range(2, args.max_exact_h + 1):
        result = exact_diagnostic(h)
        assert result == expected[h]
        nodes, reward, footrule, joint = result
        separate = h * reward + 4 * footrule
        assert 0 <= separate - joint <= 40 * h + 8
        print(f"h={h}: {nodes} actual legal ideals, R={reward}, F={footrule}, "
              f"max(hR+4F)={joint}, unnormalized deficit={separate-joint}")


if __name__ == "__main__":
    main()
