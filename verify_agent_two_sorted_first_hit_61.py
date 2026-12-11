"""Independent finite audit of exact first-hit recursion and conjectured capacities.

No asymptotic lower bound is inferred from this program.
"""
from itertools import combinations
from pathlib import Path
import hashlib
import json


def fee(word, edge):
    total = 0
    for q in word:
        r = (q - 1) // 2
        digit = (edge + r) // q
        total += abs(digit)
        edge = (-1 if digit % 2 else 1) * (edge - q * digit)
    assert edge == 0
    return total


def profile(word, length):
    return [fee(word, e) for e in range(length + 1)]


def first_bad(word, budget):
    # First pass alone costs budget+1 at some edge below this bound.
    bound = (budget + 1) * word[0]
    for e in range(bound + 1):
        if fee(word, e) > budget:
            return e
    raise AssertionError((word, budget, bound))


def audit():
    odds = list(range(3, 28, 2))
    words = 0
    prefixes = 0
    recursion_checks = 0
    lastmax_checks = 0
    endpoint_checks = 0
    capacity_checks = 0
    for count in range(len(odds) + 1):
        for selected in combinations(odds, count):
            word = tuple(reversed(selected)) + (1,)
            words += 1
            values = profile(word, 14)
            h = 0
            last = 0
            for length, a in enumerate(values):
                prefixes += 1
                if a >= h:
                    h = a
                    last = length
                assert 2 * length - last <= (3 ** h - 1) // 2, (word, length)
                lastmax_checks += 1
                assert 2 * length + 3 ** (h - a) <= 3 ** h, (word, length)
                endpoint_checks += 1
            for budget in range(8):
                actual = first_bad(word, budget) - 1
                assert actual <= (3 ** budget - 1) // 2, (word, budget)
                capacity_checks += 1
                if len(word) == 1:
                    assert actual == budget
                    continue
                q = word[0]
                r = (q - 1) // 2
                tail = word[1:]
                tail_first = first_bad(tail, budget)
                if tail_first <= r:
                    predicted = tail_first - 1
                else:
                    tail_values = profile(tail, r)
                    h = max(tail_values)
                    last = max(e for e, a in enumerate(tail_values) if a == h)
                    assert budget >= h
                    predicted = (budget - h + 1) * q - last - 1
                assert actual == predicted, (word, budget, actual, predicted)
                recursion_checks += 1
    failures = {}
    w = (13, 5, 1)
    f3, f4 = first_bad(w, 2), first_bad(w, 3)
    assert (f3, f4) == (3, 10) and f4 > 3 * f3 - 1
    failures['local_first_hit_recurrence'] = {'word': w, 'first_fee_3': f3, 'first_fee_4': f4}
    w = (5, 1)
    values = profile(w, 6)
    h = max(values)
    last = max(e for e, a in enumerate(values) if a == h)
    f = first_bad(w, h - 1)
    assert 2 * 6 - last == 9 > 3 * f - 2 == 7
    failures['first_hit_based_lastmax'] = {'word': w, 'length': 6, 'maximum': h, 'last': last}
    w = (13, 9, 3, 1)
    assert profile(w, 7)[1:] == [1, 2, 1, 2, 3, 2, 3]
    failures['active_pass_count'] = {'word': w, 'length': 7, 'maximum': 3, 'passes': 4}
    w = (27, 23, 21, 15, 13, 11, 5, 3, 1)
    assert profile(w, 14)[1:] == [1, 2, 3, 2, 1, 2, 3, 4, 3, 2, 3, 4, 3, 4]
    failures['twice_maximum_active_pass_count'] = {'word': w, 'length': 14, 'maximum': 4, 'passes': 9}
    return {
        'status': 'passed',
        'scope': 'All subsets of odd gaps 3..27 in decreasing order, followed by 1; prefix checks L=0..14; first-hit budgets k=0..7.',
        'words': words,
        'prefixes': prefixes,
        'lastmax_checks': lastmax_checks,
        'endpoint_checks': endpoint_checks,
        'first_hit_capacity_checks': capacity_checks,
        'exact_recursion_checks': recursion_checks,
        'counterexamples': failures,
        'interpretation': 'Exact recursion has a written proof. Lastmax, endpoint, and universal first-hit capacities remain conjectures; these finite checks do not prove them.',
    }


if __name__ == '__main__':
    result = audit()
    here = Path(__file__).resolve().parent
    source = Path(__file__).resolve()
    result['verifier_sha256'] = hashlib.sha256(source.read_bytes()).hexdigest()
    target = here / 'scratch-agent-two-sorted-first-hit-audit-61.json'
    target.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2))
