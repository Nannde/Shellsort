"""Exact coefficient audit: conditional first-pass risk and whole-word counts.

Independent from all registered verifiers. Bivariate coefficient dictionaries
encode remaining-rank moves and actual key comparisons, not an upper bound.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import comb, factorial, prod
from pathlib import Path
import json
import random


def multiply(p, q):
    out = Counter()
    for (w0, c0), a in p.items():
        for (w1, c1), b in q.items():
            out[w0+w1, c0+c1] += a*b
    return dict(out)


def shift(p, w, c):
    return {(a+w, b+c): v for (a, b), v in p.items()}


@lru_cache(None)
def gaussian(m, ell):
    if ell < 0 or ell > m:
        return {}
    if ell == 0 or ell == m:
        return {0: 1}
    out = Counter(gaussian(m-1, ell))
    for degree, coefficient in gaussian(m-1, ell-1).items():
        out[degree+m-ell] += coefficient
    return dict(out)


def local_formula(m, ell):
    assert 0 <= ell <= m
    p = {(0, m-ell): 1}
    p = multiply(p, {(d, d): c for d, c in gaussian(m, ell).items()})
    for j in range(1, m-ell+1):
        p = multiply(p, {(d, d): 1 for d in range(j)})
    for j in range(1, ell+1):
        factor = {(j-1, j-1): 1}
        for d in range(j-1):
            factor[d, d+1] = 1
        p = multiply(p, factor)
    return p


def actual_rank_costs(x, word):
    y = list(x)
    w = [0]*len(x)
    c = [0]*len(x)
    for q in word:
        for end in range(q, len(y)):
            key = y[end]
            j = end
            while j >= q:
                c[key] += 1
                if y[j-q] < key:
                    break
                y[j] = y[j-q]
                j -= q
                w[key] += 1
            y[j] = key
    return w, c


def low_sort(n, mask, q):
    out = 0
    for r in range(min(q, n)):
        count = sum(mask >> i & 1 for i in range(r, n, q))
        for k in range(count):
            out |= 1 << (r+k*q)
    return out


def tail_edge(n, tail, mask, marker):
    w = c = 0
    for q in tail:
        r = marker % q
        lower_before = sum(mask >> i & 1 for i in range(r, marker, q))
        moves = marker//q-lower_before
        w += moves
        c += moves+int(lower_before > 0)
        count = sum(mask >> i & 1 for i in range(r, n, q))
        marker = r+q*count
        mask = low_sort(n, mask, q)
    return w, c


def count_risk(n, h, tail):
    capacities = tuple(len(range(r, n, h)) for r in range(min(n, h)))

    @lru_cache(None)
    def risk(a):
        if a == capacities:
            return {(0, 0): 1}
        mask = sum(1 << (r+h*k) for r, count in enumerate(a) for k in range(count))
        out = Counter()
        for r, count in enumerate(a):
            if count == capacities[r]:
                continue
            wm, cc = tail_edge(n, tail, mask, r+h*count)
            nxt = list(a)
            nxt[r] += 1
            out.update(shift(risk(tuple(nxt)), wm, cc))
        return dict(out)
    return capacities, risk


def actual_conditional(n, word, mask):
    chosen = [i for i in range(n) if mask >> i & 1]
    unknown = [i for i in range(n) if not (mask >> i & 1)]
    result = Counter()
    x = [None]*n
    for rank, v in enumerate(chosen):
        x[v] = rank
    for order in permutations(unknown):
        for rank, v in enumerate(order, len(chosen)):
            x[v] = rank
        wm, cc = actual_rank_costs(x, word)
        result[sum(wm[len(chosen):]), sum(cc[len(chosen):])] += 1
    return dict(result)


def main():
    local_cases = local_permutations = 0
    for m in range(9):
        for ell in range(m+1):
            actual = Counter()
            for pi in permutations(range(m)):
                inv = sum(pi[i] > pi[j] for i in range(m) for j in range(i+1, m))
                records = sum(all(pi[j] < pi[i] for i in range(j)) for j in range(ell))
                actual[inv, inv+m-records] += 1
                local_permutations += 1
            predicted = local_formula(m, ell)
            assert dict(actual) == predicted and sum(predicted.values()) == factorial(m)
            assert max(w for w, _ in predicted) == comb(m, 2)
            assert max(c for _, c in predicted) == comb(m, 2)+m-ell
            assert (comb(m, 2), comb(m, 2)+m-ell) in predicted
            local_cases += 1

    rng = random.Random(309)
    word_cases = conditional_cases = actual_completions = 0
    fiber_checks = 0
    risk_difference_example = None
    for n in range(2, 8):
        for rep in range(24):
            h = rng.randrange(1, n+2)
            tail = tuple(rng.randrange(1, n+3) for _ in range(rng.randrange(0, 5)))
            capacities, risk = count_risk(n, h, tail)
            all_rows = {}
            for mask in range(1 << n):
                counts = []
                ell_values = []
                first = {(0, 0): 1}
                total_remaining = 0
                for r, nr in enumerate(capacities):
                    selected = [k for k in range(nr) if mask >> (r+h*k) & 1]
                    count = len(selected)
                    mr = nr-count
                    ell = min(selected) if selected else nr
                    counts.append(count)
                    ell_values.append(ell)
                    first = multiply(first, local_formula(mr, ell))
                    total_remaining += mr
                counts = tuple(counts)
                suffix = risk(counts)
                predicted = multiply(first, suffix)
                actual = actual_conditional(n, (h,)+tail, mask)
                assert actual == predicted
                assert sum(predicted.values()) == factorial(total_remaining)
                assert sum(suffix.values()) == factorial(total_remaining)//prod(
                    factorial(nr-count) for nr, count in zip(capacities, counts))
                all_rows[mask] = (first, suffix, actual)
                conditional_cases += 1
                actual_completions += factorial(total_remaining)
            word_cases += 1
            # Source cost vector is independent of which h-sorted output
            # allocation is requested. This is already271 for I=empty;
            # check it here to connect the new conditional formula.
            if n <= 6 and rep < 3:
                fibers = {}
                for x in permutations(range(n)):
                    y = list(x)
                    for r in range(min(h, n)):
                        positions = list(range(r, n, h))
                        for i, value in zip(positions, sorted(x[i] for i in positions)):
                            y[i] = value
                    wm, cc = actual_rank_costs(x, (h,))
                    fibers.setdefault(tuple(y), Counter())[sum(wm), sum(cc)] += 1
                expected = all_rows[0][0]
                assert all(dict(row) == expected for row in fibers.values())
                fiber_checks += len(fibers)
        print(f'N={n}: all conditional masks for24 arbitrary words factor coefficientwise', flush=True)
    # A transparent conditional distinction: identical counts, different
    # earliest selected site, so comparison risk genuinely needs ell.
    p0 = actual_conditional(5, (2, 3, 1), 1 << 0)
    p2 = actual_conditional(5, (2, 3, 1), 1 << 2)
    assert p0 != p2
    # Move marginals agree, because first-pass unknown inv polynomial only
    # depends on M, not ell; all suffix count paths are the same.
    move0 = Counter()
    move2 = Counter()
    for (w, c), value in p0.items():
        move0[w] += value
    for (w, c), value in p2.items():
        move2[w] += value
    assert move0 == move2
    risk_difference_example = dict(N=5, word=[2, 3, 1], masks=[1, 4],
                                   risk_at_X1_Y2=[sum(v*2**c for (w, c), v in p.items()) for p in (p0, p2)])
    result = dict(local_partial_record_laws=local_cases,
                  local_permutations_counted=local_permutations,
                  arbitrary_whole_words=word_cases,
                  full_conditional_mask_risk_checks=conditional_cases,
                  actual_remaining_rank_completions=actual_completions,
                  initial_first_pass_output_fibers=fiber_checks,
                  same_counts_different_ell_example=risk_difference_example,
                  passed=True,
                  scope='Coefficientwise conditional common-rank risk; no uniform risk-density claim after a nondivisor pass and no optimal asymptotic bound.')
    Path('scratch-root-conditional-rank-risk-factorization-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
