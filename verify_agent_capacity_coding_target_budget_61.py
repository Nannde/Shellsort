"""Small audit of finite code thresholds, capacity ceilings, and halving formulas.
No large finite growth table or input optimizer.
"""
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path
from verify_agent_protected_band_entropy_61 import (
    audit_instance, capacities, layout, polynomial, tail_lower, capacity_lower)
from diagnose_agent_modified_birth_bands_61 import birth_data


def threshold(coefficients, target):
    total = 0
    for degree, count in enumerate(coefficients):
        total += count
        if total >= target:
            return degree
    raise AssertionError('Insufficient volume')


def audit_truncations():
    cases = vectors = 0
    for bounds in ((), (1,), (2,), (1, 1), (1, 2), (1, 2, 3), (1, 1, 2), (3, 4)):
        coefficients = polynomial(bounds)
        for cut in itertools.product(*(range(upper + 1) for upper in bounds)):
            volume = math.prod(upper + 1 for upper in cut)
            capacity = sum(cut)
            for target in range(1, volume + 1):
                assert tail_lower(1, target, coefficients) <= Fraction(capacity, 2)
                assert threshold(coefficients, target) <= capacity
                assert capacity_lower(math.log(target), bounds) <= capacity / 2 + 1e-9
                vectors += 1
            cases += 1
    return cases, vectors


def audit_halving():
    cases = 0
    for k in range(1, 9):
        n = 2 ** k
        word = [2 ** a for a in range(k - 1, -1, -1)]
        _, births, _ = birth_data(n, word)
        total_a = 0
        for t in range(1, k + 1):
            positions = [pos for pos in range(n) if births[n - 1 - pos] == t]
            m = 2 ** (t - 1)
            assert len(positions) == m
            assert all(b - a == 2 * word[t - 1] for a, b in zip(positions, positions[1:]))
            bounds = capacities(layout(positions, word[:t]))
            a = t - 1
            if m == 1:
                assert bounds == []
                continue
            assert len(bounds) == a * m
            assert bounds.count(1) == m
            truncated = [min(upper, 2) for upper in bounds]
            volume = math.prod(upper + 1 for upper in truncated)
            assert volume >= math.factorial(m)
            assert Fraction(sum(truncated), 2) == a * m - Fraction(m, 2)
            first_pairs = m // 2
            assert bounds[:first_pairs] == [1] * first_pairs
            tail = truncated[first_pairs:]
            assert math.prod(upper + 1 for upper in tail) >= math.factorial(m) // 2 ** first_pairs
            assert Fraction(m, 4) + Fraction(sum(tail), 2) == a * m - Fraction(m, 2)
            reduced = bounds[:-(m - 1)]
            assert len(reduced) == (a - 1) * m + 1
            assert reduced.count(1) == m - 1
            assert math.prod(min(upper, 2) + 1 for upper in reduced) >= math.factorial(m)
            total_a += len(bounds)
            cases += 1
        assert total_a == (k - 2) * n + 2
    return cases


def audit_birth_threshold():
    n = 7
    word = [6, 4, 1]
    _, births, gamma = birth_data(n, word)
    thresholds = []
    for birth in sorted(set(births)):
        if birth == 0:
            continue
        positions = [pos for pos in range(n) if births[n - 1 - pos] == birth]
        prefix = word[:min(birth, len(word))]
        report = audit_instance(positions, prefix)
        coeff = polynomial(report['capacities'])
        target = math.factorial(len(positions)) // report['image']
        h = threshold(coeff, target)
        costs = []
        from verify_agent_protected_band_entropy_61 import encode
        for values in itertools.permutations(range(len(positions))):
            _, codes, _ = encode(values, layout(positions, prefix))
            costs.append(sum(codes))
        assert max(costs) >= h
        thresholds.append(h)
    assert sum(gamma) == 7 and sum(thresholds) == 3
    return dict(B=n, word=word, green=sum(gamma), thresholds=thresholds,
                certified_worst_lower=sum(gamma) + sum(thresholds))


def main():
    cuts, targets = audit_truncations()
    result = dict(truncation_vectors=cuts, target_volume_checks=targets,
                  halving_band_checks=audit_halving(), birth_quantile=audit_birth_threshold(),
                  all_checks_passed=True)
    Path('scratch-agent-capacity-coding-target-budget-audit-61.json').write_text(
        json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
