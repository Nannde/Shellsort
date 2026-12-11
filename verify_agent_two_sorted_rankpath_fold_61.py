"""Independent fold/action audit with actual complete insertion and rank walks.

No existing verifier or future-cost oracle is imported. The audit uses direct
per-rank physical inversion counts, signed padding templates, dynamic polynomial
transfer, and direct output fibers as checks on the analytic formulas.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import hashlib
import json


def pas(x, q, incidence=False):
    a = list(x)
    moves = comparisons = 0
    count = Counter()
    for i in range(q, len(a)):
        j = i
        while j >= q:
            comparisons += 1
            if a[j - q] <= a[j]:
                break
            if incidence:
                count[a[j - q]] += 1
                count[a[j]] += 1
            a[j - q], a[j] = a[j], a[j - q]
            moves += 1
            j -= q
    return tuple(a), moves, comparisons, count


def run(x, word):
    a = x
    ws = []
    cs = []
    for q in word:
        a, w, c, _ = pas(a, q)
        ws.append(w)
        cs.append(c)
    return a, tuple(ws), tuple(cs)


def fixed(x, q):
    return all(x[i] <= x[i + q] for i in range(len(x) - q))


def two_sorted_inputs(n):
    for aa in combinations(range(n), (n + 1) // 2):
        aset = set(aa)
        bb = [i for i in range(n) if i not in aset]
        x = [None] * n
        x[::2], x[1::2] = aa, bb
        yield tuple(x)


def path(x):
    pos = {v: i for i, v in enumerate(x)}
    slopes = tuple(1 if pos[r] % 2 == 0 else -1 for r in range(len(x)))
    heights = [0]
    for s in slopes:
        heights.append(heights[-1] + s)
    return slopes, tuple(heights)


def array_from_slopes(slopes):
    aa = [i for i, s in enumerate(slopes) if s == 1]
    bb = [i for i, s in enumerate(slopes) if s == -1]
    x = [None] * len(slopes)
    x[::2], x[1::2] = aa, bb
    return tuple(x)


def fold(h, q):
    r = q // 2
    u = (h + r) % (2 * q)
    return -r + min(u, 2 * q - u)


def folded_edge(e, q):
    return min(fold(e, q), fold(e + 1, q))


def nearest_fold(e, q):
    d = (e + q // 2) // q
    u = e - q * d
    return (-u if d % 2 else u), abs(d)


def gross_g(h, slope, q):
    r = q // 2
    numerator = -h - r if slope == 1 else h - r - 1
    return max(0, (numerator + q - 1) // q)


def failed_g(tau, h, slope, q):
    assert (tau + h) % 2 == 0
    a, b = (tau + h) // 2, (tau - h) // 2
    r = q // 2
    if slope == 1:
        return int(a >= q or (a + r) % q < min(a, b))
    return int(b >= q or (b + r + 1) % q <= min(b, a - 1))


def local_word_action(tau, h, slope, word, mode='moves'):
    a, b = h, h + slope
    value = 0
    for q in word:
        s = b - a
        assert abs(s) == 1
        value += gross_g(a, s, q)
        if mode == 'comparisons':
            value += failed_g(tau, a, s, q)
        a, b = fold(a, q), fold(b, q)
    return value, b - a


def word_fee(e, word):
    value = 0
    for q in word:
        e, fee = nearest_fold(e, q)
        value += fee
    return value


def exact_max(n, word):
    k = n // 2
    if not k:
        return 0, 0, []
    fees = [word_fee(j, word) for j in range(1, k + 1)]
    prefix = 0
    best = -1
    arg = 0
    for j, v in enumerate(fees, 1):
        prefix += v
        candidate = prefix + (k - j) * v
        if candidate > best:
            best, arg = candidate, j
    return best, arg, fees


def template(n, j):
    k = n // 2
    if j == 0:
        return tuple(range(n))
    slopes = (-1,) * j + (1, -1) * (k - j) + (1,) * (j + n % 2)
    return array_from_slopes(slopes)


def transfer_poly(n, word, mode='moves', output_slopes=None):
    """Finite rank-walk transfer, with integer costs and no suffix oracle."""
    end = n % 2
    dp = {0: Counter({0: 1})}
    states = 1
    for tau in range(n):
        nxt = defaultdict(Counter)
        for h, poly in dp.items():
            for slope in (-1, 1):
                v = h + slope
                remaining = n - tau - 1
                if abs(end - v) > remaining or (end - v - remaining) % 2:
                    continue
                value, final_slope = local_word_action(tau, h, slope, word, mode)
                if output_slopes is not None and final_slope != output_slopes[tau]:
                    continue
                for c, mass in poly.items():
                    nxt[v][c + value] += mass
        dp = dict(nxt)
        states += len(dp)
    return dp.get(end, Counter()), states


def descending_normal_form(n, word):
    out = []
    smallest = n + 1
    for q in word:
        if q % 2 == 0 or q >= n:
            continue
        if q < smallest:
            out.append(q)
            smallest = q
    return tuple(out)


def single_pass_audit():
    passes = rankedges = direct_rank_counts = matching_cases = 0
    for n in range(1, 15):
        for x in two_sorted_inputs(n):
            slopes, hs = path(x)
            pos = {v: i for i, v in enumerate(x)}
            for q in range(1, n + 3, 2):
                y, w, c, _ = pas(x, q)
                ys, yh = path(y)
                assert fixed(y, 2)
                assert yh == tuple(fold(h, q) for h in hs)
                gross = failed = edge_fee = flips = 0
                for tau, slope in enumerate(slopes):
                    h = hs[tau]
                    direct_w = sum(1 for smaller in range(tau)
                                   if pos[smaller] > pos[tau]
                                   and (pos[smaller] - pos[tau]) % q == 0)
                    direct_f = int(any(pos[smaller] < pos[tau]
                                       and (pos[tau] - pos[smaller]) % q == 0
                                       for smaller in range(tau)))
                    assert direct_w == gross_g(h, slope, q)
                    assert direct_f == failed_g(tau, h, slope, q)
                    gross += direct_w
                    failed += direct_f
                    e = min(h, hs[tau + 1])
                    e2, fee = nearest_fold(e, q)
                    assert e2 == folded_edge(e, q)
                    assert abs(folded_edge(-e, q) + e2) == 0
                    assert fold(e + 1, q) - fold(e, q) == (-1 if fee % 2 else 1)
                    edge_fee += fee
                    flips += int(ys[tau] != slope)
                    rankedges += 1
                    direct_rank_counts += 2
                assert gross == w and gross + failed == c
                assert edge_fee == 2 * w
                assert w - flips // 2 == sum(nearest_fold(min(hs[t], hs[t + 1]), q)[1] // 2
                                              for t in range(n))
                for p in range(1, n + 3, 2):
                    if p <= 3 * q and fixed(x, p):
                        assert w == flips // 2 and w <= n // 2
                        matching_cases += 1
                passes += 1
    return {'actual_complete_passes': passes, 'rank_edges': rankedges,
            'direct_physical_per_rank_checks': direct_rank_counts,
            'retained_p_matching_cases': matching_cases}


def signed_padding_audit():
    cases = 0
    for a, b, q in product(range(-5, 6), range(-5, 6), range(1, 12, 2)):
        pad = max(abs(a), abs(b)) + 2 * q + 3
        left, right = -2 * pad, 2 * pad
        source = tuple(0 if (i % 2 == 0 and i // 2 < a)
                       or (i % 2 != 0 and (i - 1) // 2 < b) else 1
                       for i in range(left, right))
        out, _, _, _ = pas(source, q)
        aa = sum(out[i] == 0 for i in range(0, len(out), 2)) - pad
        bb = sum(out[i] == 0 for i in range(1, len(out), 2)) - pad
        assert aa - bb == fold(a - b, q)
        assert fixed(out, 2)
        assert sum(out) == sum(source)
        cases += 1
    return cases


def word_audit():
    word_cases = input_runs = normal_cases = 0
    rows = []
    for n in range(2, 11):
        odd = tuple(range(3, n, 2))
        words = [tuple(p) + (1,) for size in range(len(odd) + 1)
                 for subset in combinations(odd, size) for p in permutations(subset)]
        for word in words:
            best = -1
            witness = None
            for x in two_sorted_inputs(n):
                y, ws, cs = run(x, word)
                assert y == tuple(range(n))
                ss, hh = path(x)
                ma = sum(local_word_action(t, hh[t], ss[t], word)[0] for t in range(n))
                ca = sum(local_word_action(t, hh[t], ss[t], word, 'comparisons')[0]
                         for t in range(n))
                ef = sum(word_fee(min(hh[t], hh[t + 1]), word) for t in range(n))
                assert ma == sum(ws) and ca == sum(cs) and ef == 2 * sum(ws)
                if sum(ws) > best:
                    best, witness = sum(ws), x
                norm = descending_normal_form(n, word)
                yy, ww, cc = run(x, norm)
                assert yy == y and sum(ww) == sum(ws) and sum(cc) <= sum(cs)
                normal_cases += 1
                input_runs += 1
            exact, j, fees = exact_max(n, word)
            assert exact == best
            tx = template(n, j)
            assert sum(run(tx, word)[1]) == exact
            word_cases += 1
        if n in (4, 6, 8, 10):
            optimum = min((exact_max(n, w)[0], w) for w in words)
            rows.append({'n': n, 'finite_best_moves': optimum[0],
                         'one_best_word': optimum[1]})
    for n in range(2, 11):
        word = (7, 3, 5, 3, 2, 1, 9)
        for x in two_sorted_inputs(n):
            y, ws, cs = run(x, word)
            yy, ww, cc = run(x, descending_normal_form(n, word))
            assert y == yy and sum(ws) == sum(ww) and sum(cc) <= sum(cs)
            normal_cases += 1
    return {'whole_odd_word_cases': word_cases, 'actual_input_runs': input_runs,
            'normal_form_input_checks': normal_cases, 'finite_optima_only': rows}


def polynomial_audit():
    cases = fiber_cases = 0
    examples = []
    words = ((1,), (3, 1), (5, 3, 1), (3, 5, 3, 1), (5, 3), (3, 3))
    for n in range(1, 13):
        for word in words:
            for mode in ('moves', 'comparisons'):
                direct = Counter()
                for x in two_sorted_inputs(n):
                    _, ws, cs = run(x, word)
                    direct[sum(ws if mode == 'moves' else cs)] += 1
                result, _ = transfer_poly(n, word, mode)
                assert result == direct
                assert sum(result.values()) == comb(n, (n + 1) // 2)
                if mode == 'moves':
                    assert max(result) == exact_max(n, word)[0]
                cases += 1
            if n <= 8:
                fibers = defaultdict(Counter)
                for x in two_sorted_inputs(n):
                    y, ws, _ = run(x, word)
                    fibers[path(y)[0]][sum(ws)] += 1
                for slopes, mass in fibers.items():
                    result, _ = transfer_poly(n, word, output_slopes=slopes)
                    assert result == mass
                    fiber_cases += 1
            if n == 8 and word == (5, 3, 1):
                examples.append({'n': n, 'word': word,
                                 'move_poly': {str(k): v for k, v in sorted(transfer_poly(n, word)[0].items())},
                                 'comparison_poly': {str(k): v for k, v in sorted(transfer_poly(n, word, 'comparisons')[0].items())}})
    return {'partition_polynomial_cases': cases,
            'actual_output_risk_fiber_checks': fiber_cases, 'examples': examples}


def winding_and_family_audit():
    x = tuple(v for i in range(5) for v in (5 + i, i))
    y, w, _, incidence = pas(x, 3, True)
    slopes, hs = path(x)
    outs, _ = path(y)
    flips = sum(a != b for a, b in zip(slopes, outs))
    assert w == 5 and flips == 6
    assert incidence[4] == incidence[5] == 2
    assert slopes[4] == outs[4] and slopes[5] == outs[5]
    rows = []
    for n in (8, 16, 32, 64, 128, 256, 1024):
        gaps = []
        power = 2
        while power + 1 < n:
            gaps.append(power + 1)
            power *= 2
        word = tuple(reversed(gaps)) + (1,)
        value, j, fees = exact_max(n, word)
        source = template(n, j)
        out, ws, cs = run(source, word)
        assert out == tuple(range(n)) and sum(ws) == value
        assert all(w <= n // 2 for w in ws)
        assert all(c <= n + n // 2 for c in cs)
        rows.append({'n': n, 'word': word, 'exact_worst_moves': value,
                     'maximizing_template_j': j, 'per_pass_moves': ws})
    return {'multiwinding_counterexample': {'n': 10, 'gap': 3, 'input': x,
             'output': y, 'moves': w, 'flipped_ranks': flips,
             'endpoint_flip_estimate': flips // 2,
             'unchanged_color_twice_moved_ranks': [4, 5]},
            'binary_plus_one_family': rows}


def main():
    report = {'status': 'PASS',
              'scope': 'Exact two-sorted fold, unweighted action, finite transfer and word maximum; no asymptotic optimum claim.',
              'single_pass': single_pass_audit(),
              'signed_padding_cases': signed_padding_audit(),
              'whole_words': word_audit(),
              'risk_transfer': polynomial_audit(),
              'examples': winding_and_family_audit()}
    report['verifier_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    target = Path(__file__).with_name('scratch-agent-two-sorted-rankpath-fold-audit-61.json')
    target.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items()
                      if k in ('status', 'scope', 'single_pass', 'signed_padding_cases')}, indent=2))
    print(json.dumps({'whole_words': report['whole_words'],
                      'risk_transfer_cases': report['risk_transfer']['partition_polynomial_cases'],
                      'output_risk_fibers': report['risk_transfer']['actual_output_risk_fiber_checks'],
                      'audit': str(target)}, indent=2))


if __name__ == '__main__':
    main()