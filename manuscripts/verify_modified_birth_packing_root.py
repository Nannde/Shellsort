"""Independent exhaustive audit of arbitrary ties and same-input band packing.

No agent implementation is imported. Enumerate every internal assignment for
small birth partitions, and independently maximize their sparse prefix costs.
"""
from itertools import permutations, product
from math import comb, factorial, prod
from fractions import Fraction


def pass_sort(values, gap):
    result = list(values)
    moves = 0
    for end in range(gap, len(result)):
        value = result[end]
        pos = end
        while pos >= gap and result[pos-gap] > value:
            result[pos] = result[pos-gap]
            moves += 1
            pos -= gap
        result[pos] = value
    return result, moves


def structure(size, word):
    closed = {0}
    labels = [len(word)+1] * size
    labels[size-1] = 0
    green = []
    for stage, gap in enumerate(word, 1):
        low = {size-1-u for u in closed}
        green.append(sum(i not in low and j in low
                         for i in range(size)
                         for j in range(i+gap, size, gap)))
        following = {u+a*gap for u in closed
                     for a in range(size//gap+1) if u+a*gap < size}
        for u in following-closed:
            labels[size-1-u] = stage
        closed = following
    groups = {}
    for pos, label in enumerate(labels):
        groups.setdefault(label, []).append(pos)
    return labels, groups, green


def sparse_cost(positions, values, word):
    state = dict(zip(positions, values))
    total = 0
    for gap in word:
        chains = {}
        for pos in positions:
            chains.setdefault(pos % gap, []).append(pos)
        for chain in chains.values():
            ranks = [state[i] for i in chain]
            total += sum(a > b for j, a in enumerate(ranks)
                         for b in ranks[j+1:])
            state.update(zip(chain, sorted(ranks)))
    return total


def static_threshold(positions, word):
    coefficients = [1]
    image_ratio = 1
    for gap in word:
        sizes = {}
        for pos in positions:
            sizes[pos % gap] = sizes.get(pos % gap, 0)+1
        image_ratio = max(image_ratio,
                          prod(factorial(size) for size in sizes.values()))
        for size in sizes.values():
            for capacity in range(1, size):
                following = [0]*(len(coefficients)+capacity)
                for degree, count in enumerate(coefficients):
                    for shift in range(capacity+1):
                        following[degree+shift] += count
                coefficients = following
    cumulative = 0
    for degree, count in enumerate(coefficients):
        cumulative += count
        if cumulative >= image_ratio:
            return degree
    raise AssertionError("Coordinate capacity insufficient for safe image ratio")


def audit_assignment(size, word, labels, groups, green, choices):
    value_labels = {}
    initial = [-1]*size
    offset = 0
    independent = 0
    for (label, positions), choice in zip(sorted(groups.items()), choices):
        for pos, relative in zip(positions, choice):
            initial[pos] = offset+relative
            value_labels[offset+relative] = label
        independent += sparse_cost(positions, choice, word[:label])
        offset += len(positions)
    actual = initial[:]
    restricted = initial[:]
    protected = total = 0
    for stage, gap in enumerate(word, 1):
        for label, positions in groups.items():
            if label >= stage:
                assert {i for i in range(size)
                        if value_labels[actual[i]] == label} == set(positions)
                assert all(actual[i] == restricted[i] for i in positions)
        old = cross = internal = 0
        for i in range(size):
            for j in range(i+gap, size, gap):
                if actual[i] <= actual[j]:
                    continue
                left, right = value_labels[actual[i]], value_labels[actual[j]]
                if left < stage and right < stage:
                    old += 1
                elif left == right:
                    assert left >= stage
                    internal += 1
                else:
                    assert left == stage and right < stage
                    cross += 1
        assert cross == green[stage-1]
        actual, moves = pass_sort(actual, gap)
        assert moves == old+cross+internal
        restricted_internal = 0
        for label, positions in groups.items():
            if label < stage:
                continue
            chains = {}
            for pos in positions:
                chains.setdefault(pos % gap, []).append(pos)
            for chain in chains.values():
                ranks = [restricted[i] for i in chain]
                restricted_internal += sum(a > b for j, a in enumerate(ranks)
                                           for b in ranks[j+1:])
                for pos, rank in zip(chain, sorted(ranks)):
                    restricted[pos] = rank
        assert restricted_internal == internal
        protected += internal
        total += moves
    assert protected == independent
    assert total >= sum(green)+protected
    return protected, total


def main():
    word_count = assignments = optimizer_checks = stages = 0
    for size in range(1, 7):
        for length in range(3):
            for word in product(range(1, size+2), repeat=length):
                labels, groups, green = structure(size, word)
                variants = [list(permutations(range(len(positions))))
                            for _, positions in sorted(groups.items())]
                local_max = sum(max(sparse_cost(positions, choice, word[:label])
                                    for choice in variants[index])
                                for index, (label, positions)
                                in enumerate(sorted(groups.items())))
                best_protected = -1
                best_actual = -1
                for choices in product(*variants):
                    protected, actual = audit_assignment(
                        size, word, labels, groups, green, choices)
                    best_protected = max(best_protected, protected)
                    best_actual = max(best_actual, actual)
                    assignments += 1
                    stages += length
                assert best_protected == local_max
                assert best_actual >= sum(green)+local_max
                static_lower = sum(static_threshold(positions, word[:label])
                                   for label, positions in groups.items())
                assert local_max >= static_lower
                assert best_actual >= sum(green)+static_lower
                optimizer_checks += 1
                word_count += 1
    # Arbitrary ties include all optimizer choices, not merely reverse ties.
    for size in range(3, 65):
        labels, groups, green = structure(size, (size-1, 1))
        choices = [tuple(reversed(range(len(positions))))
                   for _, positions in sorted(groups.items())]
        _, actual = audit_assignment(
            size, (size-1, 1), labels, groups, green, choices)
        assert actual == 1+comb(size-1, 2)
    labels, groups, green = structure(7, (6, 4, 1))
    assert groups[3] == [1, 3, 4, 5] and sum(green) == 7
    variants = [list(permutations(range(len(positions))))
                for _, positions in sorted(groups.items())]
    totals = [audit_assignment(7, (6, 4, 1), labels, groups, green, choices)
              for choices in product(*variants)]
    assert len(totals) == 24
    assert Fraction(sum(row[0] for row in totals), 24) == Fraction(7, 3)
    assert Fraction(sum(row[1] for row in totals), 24) == Fraction(28, 3)
    # Independently form the tail inversion-code polynomial and count bound.
    coefficients = [1]
    for capacity in (1, 2, 3):
        following = [0]*(len(coefficients)+capacity)
        for degree, count in enumerate(coefficients):
            for shift in range(capacity+1):
                following[degree+shift] += count
        coefficients = following
    cumulative = 0
    checkpoint_lower = Fraction(1, 2)
    for count in coefficients[:-1]:
        cumulative += count
        checkpoint_lower += max(Fraction(0), 1-Fraction(cumulative, 12))
    assert checkpoint_lower == Fraction(7, 3)
    flag_checks = flag_assignments = 0
    for size in range(1, 5):
        for word in product(range(1, size+2), repeat=2):
            for labels in product(range(4), repeat=size):
                # Label 0 is J0; labels 1,2 are births; 3 is never born.
                if any(labels[i] > cut and labels[i+gap] <= cut
                       for cut in (1, 2)
                       for gap in word[:cut] for i in range(size-gap)):
                    continue
                groups = {}
                for pos, label in enumerate(labels):
                    groups.setdefault(label, []).append(pos)
                green = [sum(labels[i] >= stage and labels[j] < stage
                             for i in range(size)
                             for j in range(i+gap, size, gap))
                         for stage, gap in enumerate(word, 1)]
                variants = [list(permutations(range(len(positions))))
                            for _, positions in sorted(groups.items())]
                best_protected = -1
                local_max = sum(max(sparse_cost(positions, choice, word[:label])
                                    for choice in variants[index])
                                for index, (label, positions)
                                in enumerate(sorted(groups.items())) if label > 0)
                for choices in product(*variants):
                    protected, _ = audit_assignment(
                        size, word, labels, groups, green, choices)
                    best_protected = max(best_protected, protected)
                    flag_assignments += 1
                assert best_protected == local_max
                flag_checks += 1
    block_lifts = 0
    for size in range(2, 9):
        for word in [(size-1, 1), (size+1, 3, 2, 1), (2, 3, 1)]:
            labels, groups, green = structure(size, word)
            original = [-1]*size
            offset = 0
            for _, positions in sorted(groups.items()):
                for pos, value in zip(positions, reversed(range(len(positions)))):
                    original[pos] = offset+value
                offset += len(positions)
            single = original
            single_moves = 0
            for gap in word:
                single, moves = pass_sort(single, gap)
                single_moves += moves
            for copies in (2, 3):
                for remainder in range(size):
                    lifted = [value+block*size for block in range(copies)
                              for value in original]
                    lifted += list(range(copies*size, copies*size+remainder))
                    lifted_moves = 0
                    for gap in word:
                        lifted, moves = pass_sort(lifted, gap)
                        lifted_moves += moves
                    assert lifted_moves == copies*single_moves
                    expected = [value+block*size for block in range(copies)
                                for value in single]
                    expected += list(range(copies*size, copies*size+remainder))
                    assert lifted == expected
                    block_lifts += 1
    print(dict(words=word_count, arbitrary_tie_assignments=assignments,
               exact_stages=stages, separable_optimizer_checks=optimizer_checks,
               quadratic_families=62, general_ideal_flags=flag_checks,
               arbitrary_flag_assignments=flag_assignments,
               block_lifts=block_lifts, beyond_first_touch_mean=str(checkpoint_lower),
               static_quantile_words=word_count, passed=True))


if __name__ == "__main__":
    main()
