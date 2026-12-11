"""Independent exact checks of the natural two-list cap theorem."""

from itertools import combinations_with_replacement, permutations
from random import Random


def dp_max(caps, physical=None):
    """Maximize sum abs(x_i-p_i) under isotonic integer upper caps."""
    if physical is None:
        physical = range(len(caps))
    b = max(caps, default=0)
    values = [0] * (b + 1)
    for u, p in zip(caps, physical):
        new_values = [-10**9] * (b + 1)
        prefix_max = -10**9
        for x in range(b + 1):
            prefix_max = max(prefix_max, values[x])
            if x <= u:
                new_values[x] = prefix_max + abs(x - p)
        values = new_values
    return max(values)


def check_caps(a, b, caps):
    exact = dp_max(caps)
    a_first = a * (a - 1) // 2
    b_first = b * (b + 1) // 2
    forced_area = sum(b - u for u in caps)
    endpoint = max(a_first, sum(abs(u - i) for i, u in enumerate(caps)))
    priced = max(a_first, b_first - forced_area)
    assert exact == endpoint == priced, (a, b, caps, exact, endpoint, priced)
    if a == b:
        # A cap on or below the diagonal already enforces the barrier.
        if any(u <= i for i, u in enumerate(caps)):
            assert exact == a_first
            assert forced_area >= b


def verify_actual_corridor_counterexample():
    values = (0, 1, 3, 6, 2, 5, 7, 4)
    order = list(range(8))
    arcs = set()
    for gap in (3, 2):
        for i in range(gap, 8):
            key = order[i]
            j = i
            while j >= gap:
                previous = order[j - gap]
                if values[key] < values[previous]:
                    arcs.add((key, previous))
                    order[j] = previous
                    j -= gap
                else:
                    arcs.add((previous, key))
                    break
            order[j] = key
    assert order == [0, 1, 4, 7, 2, 5, 6, 3]
    reach = [0] * 8
    for source, target in arcs:
        reach[source] |= 1 << target
    for k in range(8):
        for source in range(8):
            if reach[source] >> k & 1:
                reach[source] |= reach[k]
    aa, bb = order[::2], order[1::2]
    lower = [max([j + 1 for j, b in enumerate(bb)
                  if reach[b] >> a & 1], default=0) for a in aa]
    upper = [min([j for j, b in enumerate(bb)
                  if reach[a] >> b & 1], default=4) for a in aa]
    assert lower == [0, 1, 1, 4]
    assert upper == [1, 1, 2, 4]
    assert sum(abs(x - i) for i, x in enumerate(lower)) == 2
    assert sum(abs(x - i) for i, x in enumerate(upper)) == 2
    extension_values = []
    for word in permutations(range(8)):
        rank = [0] * 8
        for i, token in enumerate(word):
            rank[token] = i
        if any(rank[source] > rank[target] for source, target in arcs):
            continue
        extension_values.append(sum(rank[order[i]] > rank[order[j]]
                                    for i in range(8) for j in range(i + 1, 8)))
    assert sorted(extension_values) == [1, 2, 2, 3]
    print("actual D8 prefix(3,2) bidirectional counterexample verified: "
          "L/U values 2/2, exactly four extensions with values 1/2/2/3")


def main():
    exhaustive = random_cases = 0
    for b in range(1, 11):
        for a in (b, b + 1):
            for caps in combinations_with_replacement(range(b + 1), a):
                check_caps(a, b, caps)
                exhaustive += 1
    rng = Random(610140)
    for b in (16, 32, 64, 100):
        for a in (b, b + 1):
            for _ in range(1000):
                caps = sorted(rng.randrange(b + 1) for _ in range(a))
                check_caps(a, b, caps)
                random_cases += 1
    caps = (10, 99, 100)
    physical = (0, 0, 100)
    witness = (10, 10, 10)
    witness_value = sum(abs(x - p) for x, p in zip(witness, physical))
    gate_values = [sum(abs(x - p) for x, p in zip(
        (0,) * gate + caps[gate:], physical)) for gate in range(4)]
    assert witness_value == 110 > max(gate_values) == 109
    assert dp_max(caps, physical) >= witness_value
    print(f"passed {exhaustive} exhaustive monotone caps (b<=10), "
          f"{random_cases} deterministic random caps (b<=100)")
    print("arbitrary physical counterexample verified: witness 110, "
          f"gate values {gate_values}, exact {dp_max(caps, physical)}")
    verify_actual_corridor_counterexample()


if __name__ == "__main__":
    main()
