"""Oracle-free exact audit of divisor risk closure and completed barriers.

Existing report 29 already gives value-growth chain counters. This verifier
implements their move/record increments independently and adds cumulative
risk mass, barrier independence, and actual nondivisor density tests.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product, combinations
from math import factorial
from pathlib import Path
import hashlib
import json


def pas(x, gap):
    a = list(x)
    w = c = 0
    for i in range(gap, len(a)):
        j = i
        while j >= gap:
            c += 1
            if a[j - gap] <= a[j]:
                break
            a[j - gap], a[j] = a[j], a[j - gap]
            w += 1
            j -= gap
    return tuple(a), w, c


def run(x, word, mode='moves'):
    a = x
    costs = []
    for gap in word:
        a, w, c = pas(a, gap)
        costs.append(w if mode == 'moves' else c)
    return a, tuple(costs)


def fixed(x, gap):
    return all(x[i] < x[i + gap] for i in range(len(x) - gap))


def mul(a, b):
    ans = Counter()
    for i, u in a.items():
        for j, v in b.items():
            ans[i + j] += u * v
    return ans


def prodpolys(ps):
    a = Counter({0: 1})
    for p in ps:
        a = mul(a, p)
    return a


def pjson(p):
    return {str(k): v for k, v in sorted(p.items())}


def evaluate(p, z):
    return sum(v * z ** k for k, v in p.items())


def lengths(n, gap):
    return tuple(len(range(r, n, gap)) for r in range(min(n, gap)))


@lru_cache(None)
def inversion_factorial(m):
    return prodpolys(Counter({j: 1 for j in range(a)}) for a in range(1, m + 1))


@lru_cache(None)
def residue_extension_poly(m, stride, mode='moves'):
    """Increasing-rank DP; no remaining-cost oracle or permutation enumeration."""
    caps = lengths(m, stride)
    start = (0,) * len(caps)
    dp = {start: Counter({0: 1})}
    transitions = 0
    for total in range(m):
        current = [(u, p) for u, p in dp.items() if sum(u) == total]
        for u, poly in current:
            for a, cap in enumerate(caps):
                if u[a] >= cap:
                    continue
                pos = a + stride * u[a]
                # Previously assigned ranks are smaller. Those to the right
                # give exactly the new inversions of the newly largest rank.
                delta = sum(max(0, u[b] - u[a] - (b <= a))
                            for b in range(len(caps)) if b != a)
                if mode == 'comparisons':
                    # A failed insertion comparison occurs iff a smaller
                    # rank has already been assigned at a preceding site.
                    earlier = any(b + stride * j < pos
                                  for b in range(len(caps)) for j in range(u[b]))
                    delta += int(earlier)
                v = list(u)
                v[a] += 1
                v = tuple(v)
                dest = dp.setdefault(v, Counter())
                for degree, coefficient in poly.items():
                    dest[degree + delta] += coefficient
                transitions += 1
    out = dp.get(caps, Counter({0: 1}))
    assert sum(out.values()) == factorial(m) // prod_int(factorial(c) for c in caps)
    return out, len(dp), transitions


def prod_int(xs):
    p = 1
    for x in xs:
        p *= x
    return p


def extension_dp_audit():
    cases = states = transitions = 0
    for m in range(0, 9):
        perms = list(permutations(range(m)))
        for stride in range(1, max(2, m + 1)):
            for mode in ('moves', 'comparisons'):
                direct = Counter()
                for x in perms:
                    if fixed(x, stride):
                        _, w, c = pas(x, 1)
                        direct[w if mode == 'moves' else c] += 1
                dp, s, t = residue_extension_poly(m, stride, mode)
                assert dp == direct, (m, stride, mode, dp, direct)
                cases += 1
                states += s
                transitions += t
            if stride >= m:
                assert residue_extension_poly(m, stride)[0] == inversion_factorial(m)
    assert residue_extension_poly(4, 2)[0] == Counter({0: 1, 1: 3, 2: 1, 3: 1})
    gaussian = Counter({0: 1, 1: 1, 2: 2, 3: 1, 4: 1})
    assert residue_extension_poly(4, 2)[0] != gaussian
    return {'move_and_comparison_polynomial_cases': cases,
            'dp_states_total': states, 'dp_transitions_total': transitions,
            'E_4_2': pjson(residue_extension_poly(4, 2)[0]),
            'gaussian_binomial_4_2': pjson(gaussian)}


def divisor_word_factors(n, word, mode='moves'):
    first = word[0]
    if mode == 'moves':
        initial = prodpolys(inversion_factorial(m) for m in lengths(n, first))
    else:
        initial = prodpolys(residue_extension_poly(m, max(1, m), mode)[0]
                            for m in lengths(n, first))
    factors = [initial]
    for q, p in zip(word, word[1:]):
        assert q % p == 0
        factors.append(prodpolys(residue_extension_poly(m, q // p, mode)[0]
                                 for m in lengths(n, p)))
    return factors


def word_risk_by_output(n, word, mode='moves', joint=False):
    fibers = defaultdict(Counter)
    for x in permutations(range(n)):
        y, costs = run(x, word, mode)
        fibers[y][costs if joint else sum(costs)] += 1
    return fibers


def divisor_audit():
    cases = original_inputs = output_fibers = joint_checks = 0
    examples = []
    for n in range(2, 8):
        words = [(q,) for q in range(1, n)]
        words += [(q, p) for q in range(2, n)
                  for p in range(1, q) if q % p == 0]
        for word in words:
            for mode in ('moves', 'comparisons'):
                actual = word_risk_by_output(n, word, mode)
                expected = prodpolys(divisor_word_factors(n, word, mode))
                assert set(actual) == {x for x in permutations(range(n))
                                       if fixed(x, word[-1])}
                assert all(poly == expected for poly in actual.values())
                cases += 1
                original_inputs += factorial(n)
                output_fibers += len(actual)
    for n, word in ((4, (2, 1)), (6, (3, 1)), (8, (4, 2, 1))):
        factors = divisor_word_factors(n, word)
        joint = word_risk_by_output(n, word, joint=True)
        expected = Counter({degrees: prod_int(factors[j][degree]
                                             for j, degree in enumerate(degrees))
                            for degrees in product(*(p.keys() for p in factors))})
        assert all(poly == expected for poly in joint.values())
        joint_checks += len(joint)
        examples.append({'n': n, 'word': word,
                         'stage_factors': [pjson(p) for p in factors],
                         'total_poly': pjson(prodpolys(factors)),
                         'worst_moves': max(prodpolys(factors)),
                         'output_fibers': len(joint)})
    return {'cumulative_move_or_comparison_cases': cases,
            'original_input_runs': original_inputs,
            'equal_polynomial_output_fibers': output_fibers,
            'joint_cost_vector_fiber_checks': joint_checks,
            'examples': examples}


def local_word_poly(m, word, mode='moves'):
    return Counter(sum(run(x, word, mode)[1]) for x in permutations(range(m)))


def barrier_audit():
    rows = []
    cases = fibers_checked = independence_checks = 0
    # (6,4,2) and (4,6,4,2) contain nondivisor local transitions but
    # complete every parity class. Uniform risk is restored at the barrier.
    for n, g, word in ((6, 2, (4, 2)), (7, 2, (6, 4, 2)),
                       (8, 2, (6, 4, 2)), (8, 2, (4, 6, 4, 2)),
                       (8, 3, (6, 3))):
        scaled = tuple(q // g for q in word)
        assert all(q % g == 0 for q in word) and word[-1] == g
        for mode in ('moves', 'comparisons'):
            expected = prodpolys(local_word_poly(m, scaled, mode)
                                 for m in lengths(n, g))
            actual = word_risk_by_output(n, word, mode)
            expected_outputs = {x for x in permutations(range(n)) if fixed(x, g)}
            assert set(actual) == expected_outputs
            assert all(poly == expected for poly in actual.values())
            assert sum(expected.values()) == prod_int(factorial(m) for m in lengths(n, g))
            # Full empirical joint law equals the product of the prefix
            # cost law and the law of any output-based suffix cost.
            joint = Counter()
            suffix = Counter()
            for y in expected_outputs:
                suffix[sum(run(y, (1,), mode)[1])] += 1
            for x in permutations(range(n)):
                y, costs = run(x, word, mode)
                s = sum(run(y, (1,), mode)[1])
                joint[(sum(costs), s)] += 1
            expected_joint = Counter({(c, s): v * u for c, v in expected.items()
                                      for s, u in suffix.items()})
            assert joint == expected_joint
            assert max(c + s for c, s in joint) == max(expected) + max(suffix)
            independence_checks += 1
            cases += 1
            fibers_checked += len(actual)
            rows.append({'n': n, 'g': g, 'word': word, 'mode': mode,
                         'outputs': len(actual), 'fiber_poly': pjson(expected),
                         'prefix_max': max(expected), 'suffix_max': max(suffix),
                         'joint_max': max(c + s for c, s in joint)})
    return {'barrier_cases': cases, 'constant_output_fibers': fibers_checked,
            'prefix_suffix_independence_checks': independence_checks,
            'rows': rows}


def nondivisor_audit():
    rows = []
    for n in (4, 5):
        fibers = word_risk_by_output(n, (3, 2))
        assert len({tuple(sorted(p.items())) for p in fibers.values()}) > 1
        total = sum(fibers.values(), Counter())
        ztotal = evaluate(total, 2)
        data = []
        for y, poly in sorted(fibers.items()):
            raw = sum(poly.values())
            risk = evaluate(poly, 2)
            data.append({'output': y, 'poly': pjson(poly), 'raw_mass': raw,
                         'risk_mass_at_2': risk,
                         'raw_probability': str(Fraction(raw, factorial(n))),
                         'normalized_risk_probability_at_2': str(Fraction(risk, ztotal))})
        rows.append({'n': n, 'word': [3, 2], 'total_poly': pjson(total),
                     'total_risk_at_2': ztotal, 'fibers': data})
    n5 = {tuple(r['output']): r for r in rows[1]['fibers']}
    a, b = n5[(0, 1, 2, 3, 4)], n5[(0, 1, 2, 4, 3)]
    assert a['raw_mass'] == b['raw_mass'] == 16
    assert (a['risk_mass_at_2'], b['risk_mass_at_2']) == (63, 81)
    assert a['raw_probability'] == b['raw_probability'] == '2/15'
    assert (a['normalized_risk_probability_at_2'],
            b['normalized_risk_probability_at_2']) == ('1/10', '9/70')
    return rows


def halving_witness(n):
    if n == 1:
        return (0,)
    k = n // 2
    a = halving_witness(k)
    return tuple(v for i in range(k) for v in (k + a[i], a[i]))


def halving_audit():
    rows = []
    for m in range(0, 11):
        n = 1 << m
        word = tuple(1 << j for j in range(m - 1, -1, -1))
        x = halving_witness(n)
        y, costs = run(x, word)
        expected = (n * n + n * (m - 1)) // 4 if m else 0
        assert y == tuple(range(n)) and sum(costs) == expected
        # Directly check the conventional bit-reversal expression.
        bitrev = lambda i: int(format(i, f'0{m}b')[::-1], 2) if m else 0
        assert x == tuple(n - 1 - bitrev(i) for i in range(n))
        if n <= 8:
            worst = max(sum(run(p, word)[1]) for p in permutations(range(n)))
            assert worst == expected
        rows.append({'n': n, 'word': word, 'moves': expected,
                     'per_pass_moves': costs, 'exhaustive_max_checked': n <= 8})
    # Two-chain maxima, without enumerating arbitrary N! inputs.
    two_chain_cases = 0
    for k in range(1, 9):
        n = 2 * k
        maximum = -1
        for aa in combinations(range(n), k):
            aset = set(aa)
            bb = [v for v in range(n) if v not in aset]
            x = tuple(v for i in range(k) for v in (aa[i], bb[i]))
            _, inv, _ = pas(x, 1)
            assert inv <= k * (k + 1) // 2
            maximum = max(maximum, inv)
            two_chain_cases += 1
        assert maximum == k * (k + 1) // 2
    return {'actual_recursive_sources': rows,
            'two_chain_allocation_cases': two_chain_cases}


def main():
    report = {'status': 'PASS',
              'scope': 'Exact risk closure and failure boundary; no matching asymptotic claim.',
              'prior_local_source': '29-three-pass-weighted-linear-extensions.md',
              'extension_dp': extension_dp_audit(),
              'divisor_closure': divisor_audit(),
              'completed_barrier': barrier_audit(),
              'nondivisor_density': nondivisor_audit(),
              'halving': halving_audit()}
    report['verifier_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    out = Path(__file__).with_name('scratch-agent-divisor-risk-closure-audit-61.json')
    out.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items()
                      if k in ('status', 'scope', 'extension_dp')}, indent=2))
    print(json.dumps({'divisor_cases': report['divisor_closure']['cumulative_move_or_comparison_cases'],
                      'barrier_cases': report['completed_barrier']['barrier_cases'],
                      'barrier_output_fibers': report['completed_barrier']['constant_output_fibers'],
                      'two_chain_allocation_cases': report['halving']['two_chain_allocation_cases'],
                      'audit': str(out)}, indent=2))


if __name__ == '__main__':
    main()