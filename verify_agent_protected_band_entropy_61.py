"""Small exact audit for sparse restricted insertion coding and birth packing.
No asymptotic growth scan. All costs count unit chain insertions.
"""
import itertools
import json
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path
from diagnose_agent_modified_birth_bands_61 import birth_data


def chains(positions, gap):
    groups = {}
    for i, pos in enumerate(positions):
        groups.setdefault(pos % gap, []).append(i)
    return list(groups.values())


def layout(positions, word):
    return [chains(positions, gap) for gap in word]


def encode(values, passes):
    state = list(values)
    codes = []
    inputs = []
    for groups in passes:
        inputs.append(tuple(state))
        for chain in groups:
            for k in range(1, len(chain)):
                value = state[chain[k]]
                r = k
                while r and state[chain[r - 1]] > value:
                    state[chain[r]] = state[chain[r - 1]]
                    r -= 1
                state[chain[r]] = value
                codes.append(k - r)
    return tuple(state), tuple(codes), inputs


def decode(output, codes, passes):
    state = list(output)
    cursor = len(codes)
    for groups in reversed(passes):
        for chain in reversed(groups):
            for k in range(len(chain) - 1, 0, -1):
                cursor -= 1
                r = k - codes[cursor]
                value = state[chain[r]]
                for i in range(r, k):
                    state[chain[i]] = state[chain[i + 1]]
                state[chain[k]] = value
    assert cursor == 0
    return tuple(state)


def capacities(passes):
    return [k for groups in passes for chain in groups
            for k in range(1, len(chain))]


def polynomial(bounds):
    out = [1]
    for upper in bounds:
        nxt = [0] * (len(out) + upper)
        for degree, count in enumerate(out):
            for shift in range(upper + 1):
                nxt[degree + shift] += count
        out = nxt
    return out


def g(mean):
    if not mean:
        return 0.0
    return math.log1p(mean) + mean * math.log1p(1.0 / mean)


def geometric_lower(info, coordinates):
    if not coordinates or info <= 1e-14:
        return 0.0
    low, high = 0.0, 1.0
    while g(high) < info / coordinates:
        high *= 2
    for _ in range(80):
        middle = (low + high) / 2
        if g(middle) < info / coordinates:
            low = middle
        else:
            high = middle
    return coordinates * (low + high) / 2


def capacity_lower(info, bounds):
    if not bounds or info <= 1e-14:
        return 0.0
    def tilted(rate):
        logz = mean = 0.0
        for upper in bounds:
            weights = [math.exp(-rate * i) for i in range(upper + 1)]
            total = sum(weights)
            logz += math.log(total)
            mean += sum(i * w for i, w in enumerate(weights)) / total
        return logz, mean
    entropy0 = sum(math.log(upper + 1) for upper in bounds)
    assert info <= entropy0 + 1e-10
    if info >= entropy0 - 1e-12:
        return sum(bounds) / 2
    low, high = 0.0, 1.0
    while True:
        logz, mean = tilted(high)
        if logz + high * mean <= info:
            break
        high *= 2
    for _ in range(80):
        middle = (low + high) / 2
        logz, mean = tilted(middle)
        if logz + middle * mean > info:
            low = middle
        else:
            high = middle
    return tilted((low + high) / 2)[1]


def tail_lower(image_size, input_size, coefficients):
    cumulative = 0
    numerator = 0
    for coefficient in coefficients[:-1]:
        cumulative += coefficient
        numerator += max(0, input_size - image_size * cumulative)
    return Fraction(numerator, input_size)


def audit_instance(positions, word):
    m = len(positions)
    passes = layout(positions, word)
    bounds = capacities(passes)
    records = []
    keys = set()
    outputs = set()
    for values in itertools.permutations(range(m)):
        output, code, inputs = encode(values, passes)
        assert decode(output, code, passes) == values
        assert len(code) == len(bounds)
        assert all(0 <= value <= upper for value, upper in zip(code, bounds))
        assert (output, code) not in keys
        keys.add((output, code))
        outputs.add(output)
        records.append((values, output, sum(code), inputs))
    size = math.factorial(m)
    mean = Fraction(sum(record[2] for record in records), size)
    image_size = len(outputs)
    info = math.log(size / image_size)
    coefficients = polynomial(bounds)
    tail = tail_lower(image_size, size, coefficients)
    geometric = geometric_lower(info, len(bounds))
    capped = capacity_lower(info, bounds)
    assert float(mean) + 1e-10 >= max(float(tail), geometric, capped)
    assert capped + 1e-10 >= geometric
    for budget in range(len(coefficients)):
        actual_low = sum(record[2] <= budget for record in records)
        assert actual_low <= image_size * sum(coefficients[:budget + 1])
    for rate in (0.2, 0.7, 2.0):
        empirical = sum(math.exp(-rate * record[2]) for record in records) / size
        formal = image_size / size * sum(count * math.exp(-rate * degree)
                                       for degree, count in enumerate(coefficients))
        assert empirical <= formal + 1e-10
    first_touch = Fraction(0)
    checkpoint_capacity = checkpoint_geometric = 0.0
    checkpoint_counting = Fraction(0)
    checkpoint_inputs = size
    for stage, groups in enumerate(passes):
        pairs = sum(len(chain) * (len(chain) - 1) // 2 for chain in groups)
        if not pairs:
            continue
        first_touch = Fraction(pairs, 2)
        fibres = math.prod(math.factorial(len(chain)) for chain in groups)
        checkpoint_inputs = size // fibres
        tail_bounds = capacities(passes[stage + 1:])
        tail_info = math.log(checkpoint_inputs / image_size)
        checkpoint_capacity = float(first_touch) + capacity_lower(tail_info, tail_bounds)
        checkpoint_geometric = float(first_touch) + geometric_lower(tail_info, len(tail_bounds))
        checkpoint_counting = first_touch + tail_lower(image_size, checkpoint_inputs,
                                                        polynomial(tail_bounds))
        checkpoint_states = Counter(encode(values, passes[:stage + 1])[0]
                                    for values, _, _, _ in records)
        assert len(checkpoint_states) == checkpoint_inputs
        assert set(checkpoint_states.values()) == {fibres}
        assert float(mean) + 1e-10 >= max(checkpoint_capacity,
                                        checkpoint_geometric, float(checkpoint_counting))
        assert checkpoint_capacity + 1e-10 >= capped
        break
    # Every final output obeys the last pass's chains; no earlier-order assumption.
    last_ratio = math.prod(math.factorial(len(chain)) for chain in passes[-1]) if passes else 1
    assert image_size <= size // last_ratio
    chain_upper = min((size // math.prod(math.factorial(len(chain)) for chain in groups)
                       for groups in passes), default=size)
    assert image_size <= chain_upper
    relations = [(i, j) for i in range(m) for j in range(m) if i != j
                 and all(output[i] < output[j] for output in outputs)]
    extensions = sum(all(values[i] < values[j] for i, j in relations)
                     for values in itertools.permutations(range(m)))
    assert image_size <= extensions
    loss = None
    if len(passes) >= 2:
        old_pairs = [(a, b) for chain in passes[0]
                     for a, b in itertools.combinations(chain, 2)]
        for values, output, _, inputs in records:
            if any(output[a] > output[b] for a, b in old_pairs):
                loss = dict(input=values, after_first=inputs[1], output=output,
                            violated=[(positions[a], positions[b]) for a, b in old_pairs
                                      if output[a] > output[b]])
                break
    return dict(positions=positions, word=word, m=m, coordinates=len(bounds),
                capacities=bounds, image=image_size, universal_poset_extensions=extensions,
                mean=str(mean), first_touch_mean=str(first_touch),
                geometric=geometric, capacity=capped, counting=str(tail),
                first_touch_output_count=checkpoint_inputs,
                checkpoint_geometric=checkpoint_geometric,
                checkpoint_capacity=checkpoint_capacity,
                checkpoint_counting=str(checkpoint_counting),
                sparse_order_loss=loss)


def audit_birth(n, word):
    _, births, gamma = birth_data(n, word)
    groups = {}
    for pos in range(n):
        groups.setdefault(births[n - 1 - pos], []).append(pos)
    rank_band = {}
    start = 0
    choices = []
    restricted = []
    reports = []
    for birth, positions in sorted(groups.items()):
        values = list(range(start, start + len(positions)))
        start += len(values)
        for value in values:
            rank_band[value] = birth
        choices.append(list(itertools.permutations(values)))
        prefix = word[:min(birth, len(word))]
        passes = layout(positions, prefix)
        restricted.append((birth, positions, passes))
        if birth:
            reports.append(audit_instance(positions, prefix))
    physical_total = protected_total = 0
    assignments = 0
    for selection in itertools.product(*choices):
        physical = [0] * n
        histories = {}
        protected = 0
        for (birth, positions, passes), values in zip(restricted, selection):
            for pos, value in zip(positions, values):
                physical[pos] = value
            _, code, inputs = encode(values, passes)
            protected += sum(code)
            histories[birth] = inputs
        moves = 0
        for stage, gap in enumerate(word, 1):
            for birth, positions, _ in restricted:
                if birth >= stage:
                    assert tuple(physical[pos] for pos in positions) == histories[birth][stage - 1]
            counts = Counter()
            for chain in chains(list(range(n)), gap):
                for a, b in itertools.combinations(chain, 2):
                    if physical[a] <= physical[b]:
                        continue
                    x, y = rank_band[physical[a]], rank_band[physical[b]]
                    if x < stage and y < stage:
                        counts['old'] += 1
                    elif x == y:
                        assert x >= stage
                        counts['protected'] += 1
                    else:
                        assert x == stage and y < stage
                        counts['green'] += 1
            assert counts['green'] == gamma[stage - 1]
            output, code, _ = encode(physical, layout(list(range(n)), [gap]))
            assert sum(code) == sum(counts.values())
            physical = list(output)
            moves += sum(code)
        assert moves >= sum(gamma) + protected
        physical_total += moves
        protected_total += protected
        assignments += 1
    protected_mean = Fraction(protected_total, assignments)
    assert protected_mean == sum(Fraction(report['mean']) for report in reports)
    return dict(B=n, word=word, assignments=assignments, green=sum(gamma),
                physical_mean=str(Fraction(physical_total, assignments)),
                protected_mean=str(protected_mean), bands=reports)


def main():
    instances = permutations = 0
    loss = image_gap = None
    for m in range(2, 5):
        for positions in itertools.combinations(range(6), m):
            for word in itertools.product(range(1, 6), repeat=2):
                row = audit_instance(positions, word)
                instances += 1
                permutations += math.factorial(m)
                if loss is None and row['sparse_order_loss']:
                    loss = row
                if image_gap is None and row['image'] < row['universal_poset_extensions']:
                    image_gap = row
    for positions in ((0, 1, 2, 3), (0, 1, 3, 4), (0, 2, 3, 5), (0, 1, 2, 4, 5)):
        for word in ((5, 3, 1), (4, 3, 2), (3, 2, 1), (2, 3, 2), (1, 3, 2), (), (8, 8)):
            audit_instance(positions, word)
            instances += 1
            permutations += math.factorial(len(positions))
    birth_examples = [audit_birth(n, word) for n, word in
                      ((7, (6, 4, 1)), (6, (5, 3, 1)), (7, (5, 3, 2, 1)))]
    result = dict(instances=instances, permutations=permutations,
                  sparse_preservation_counterexample=loss,
                  descending_sparse_preservation_counterexample=audit_instance((0, 2, 5), (3, 2)),
                  image_strictly_smaller_than_universal_poset=image_gap,
                  birth_examples=birth_examples, all_checks_passed=True)
    Path('scratch-agent-protected-band-entropy-audit-61.json').write_text(
        json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(dict(instances=instances, permutations=permutations,
                          birth_assignments=sum(row['assignments'] for row in birth_examples),
                          exact_beyond_first_touch=birth_examples[0]['bands'][-1]['checkpoint_counting'],
                          all_checks_passed=True)))


if __name__ == '__main__':
    main()
