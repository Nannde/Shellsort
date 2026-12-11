"""Actual full-word list-block failure and exact ternary prefix asymptotics.

Independent implementations of insertion, rank-color input construction,
scalar folds, balanced digits and record maxima. No registered imports.
"""
from itertools import combinations, permutations
from pathlib import Path
import json
import math


def run(x, word):
    y = list(x)
    moves = comparisons = 0
    per_pass = []
    for q in word:
        w = c = 0
        for end in range(q, len(y)):
            key = y[end]
            j = end
            while j >= q:
                c += 1
                if y[j-q] < key:
                    break
                y[j] = y[j-q]
                j -= q
                w += 1
            y[j] = key
        moves += w
        comparisons += c
        per_pass.append((w, c))
    return tuple(y), moves, comparisons, tuple(per_pass)


def from_colors(colors):
    n = len(colors)
    cursor = [0, 1]
    x = [None]*n
    for rank, color in enumerate(colors):
        x[cursor[color]] = rank
        cursor[color] += 2
    assert all(x[i] < x[i+2] for i in range(n-2))
    return tuple(x)


def edge_action(e, word):
    action = 0
    for q in word:
        if q % 2 == 0:
            continue
        d = (e+(q-1)//2)//q
        action += abs(d)
        e = (-1 if d % 2 else 1)*(e-q*d)
    return action


def ternary_weight(e):
    value = 0
    while e:
        d = (e+1) % 3-1
        value += abs(d)
        e = (e-d)//3
    return value


def ternary_prefix(m):
    # Exact periodic count of nonzero centered digit j, without enumerating
    # e=1..m. Nonzero residues in a period3b are b..2b-1 after shifting by
    # (3b-1)/2 to turn centered residue into0..3b-1.
    result = 0
    b = 1
    while b <= 2*m:
        period = 3*b
        origin = (period-1)//2
        def nonzero_upto(t):
            # Nonzero j digits correspond to standard shifted residue in
            # [0,b) union[2b,3b); for digit zero the middle b residues.
            blocks, remainder = divmod(t, period)
            return blocks*2*b+min(remainder, b)+max(0, remainder-2*b)
        result += nonzero_upto(m+1+origin)-nonzero_upto(1+origin)
        b *= 3
    return result


def pure_three_word(n):
    q = 1
    word = []
    while q < n:
        word.append(q)
        q *= 3
    return tuple(reversed(word))


def record_maximum(m):
    best = -1
    chosen = None
    k = 1
    while (3**(k-1)+1)//2 <= m:
        j = (3**(k-1)+1)//2
        deficit = 0 if k == 1 else ((k+2)*3**(k-2)-k)//2
        value = k*m-deficit
        if value > best:
            best, chosen = value, j
        k += 1
    return best, chosen


def main():
    actual_block_checks = actual_peak_attainers = exhaustions = 0
    word_families = []
    for m in range(1, 65):
        for epsilon in (0, 1):
            n = 2*m+epsilon
            odd = tuple(range((n-1) if (n-1) % 2 else (n-2), 0, -2))
            cases = [pure_three_word(n), (1,), odd, tuple(reversed(odd))+(1,)]
            if n > 5:
                cases += [(5, 3, 1), (3, 5, 3, 1), (n+1, 3, 1)]
            for word in cases:
                ab = from_colors((0,)*(m+epsilon)+(1,)*m)
                ba = from_colors((1,)*m+(0,)*(m+epsilon))
                _, wab, _, _ = run(ab, word)
                _, wba, _, _ = run(ba, word)
                fees = [edge_action(e, word) for e in range(m+1)]
                total = sum(fees[1:])
                assert max(wab, wba) == total
                assert wba == total
                assert wab == (sum(fees[:-1]) if epsilon == 0 else total)
                actual_block_checks += 1
            word = pure_three_word(n)
            expected, j = record_maximum(m)
            colors = (1,)*j+(0, 1)*(m-j)+(0,)*(j+epsilon)
            x = from_colors(colors)
            out, w, c, passes = run(x, word)
            assert out == tuple(range(n)) and w == expected
            assert sum(ternary_weight(e) for e in range(1, m+1)) == ternary_prefix(m)
            assert max(run(from_colors((0,)*(m+epsilon)+(1,)*m), word)[1],
                       run(from_colors((1,)*m+(0,)*(m+epsilon)), word)[1]) == ternary_prefix(m)
            actual_peak_attainers += 1
            if m in (3, 9, 27, 64) and epsilon == 0:
                word_families.append(dict(N=n, word=word,
                                          best_block_moves=ternary_prefix(m),
                                          actual_worst_moves=expected,
                                          attaining_color_peak=j))
    for n in range(2, 11):
        m, epsilon = n//2, n % 2
        word = pure_three_word(n)
        maximum = 0
        for even_rank_positions in combinations(range(n), m+epsilon):
            chosen = set(even_rank_positions)
            colors = tuple(0 if rank in chosen else 1 for rank in range(n))
            x = from_colors(colors)
            maximum = max(maximum, run(x, word)[1])
            exhaustions += 1
        assert maximum == record_maximum(m)[0]

    prefix_checks = exact_balanced_windows = 0
    for m in range(1, 4097):
        assert ternary_prefix(m) == sum(ternary_weight(e) for e in range(1, m+1))
        prefix_checks += 1
    large_rows = []
    for k in range(1, 301):
        m = (3**k-1)//2
        block = ternary_prefix(m)
        worst, j = record_maximum(m)
        assert block == k*3**(k-1)
        assert worst >= block
        assert worst <= m*(k+1)
        exact_balanced_windows += 1
        if k in (1, 2, 3, 10, 30, 100, 300):
            large_rows.append(dict(k=k, N=str(2*m), exact_block_moves=str(block),
                                   exact_worst_moves=str(worst),
                                   worst_over_block_approx=float(worst/block)))
    # Explicit legal run-merging failure, independent of the max counter.
    source_order = (2, 5, 0, 3, 1, 8, 6, 4, 7)
    move_x = (2, 5, 0, 1, 8, 3, 6, 4, 7)
    move_y = (2, 5, 0, 3, 6, 1, 8, 4, 7)
    def from_token_order(order):
        x = [0]*len(order)
        for rank, position in enumerate(order):
            x[position] = rank
        assert all(x[i] < x[i+3] for i in range(len(x)-3))
        return tuple(x)
    x0, x1, x2 = map(from_token_order, (source_order, move_x, move_y))
    fees = tuple(run(x, (2,))[1] for x in (x0, x1, x2))
    assert fees[1] == fees[2] == fees[0]-1
    six_inputs = [x for x in permutations(range(6)) if all(x[i] < x[i+2] for i in range(4))]
    max_six = max(run(x, (3,1))[1] for x in six_inputs)
    block_six = max(run(from_colors(word), (3,1))[1] for word in ((0,0,0,1,1,1),(1,1,1,0,0,0)))
    assert (max_six, block_six) == (5, 4)
    risk_checks = 0
    risk_rows = []
    for n in range(2, 15):
        m, epsilon = n//2, n % 2
        word = pure_three_word(n)
        full_values = []
        for positions in combinations(range(n), m+epsilon):
            chosen = set(positions)
            colors = tuple(0 if rank in chosen else 1 for rank in range(n))
            full_values.append(run(from_colors(colors), word)[1])
        block_values = [run(from_colors(colors), word)[1]
                        for colors in ((0,)*(m+epsilon)+(1,)*m,
                                       (1,)*m+(0,)*(m+epsilon))]
        k, t0 = max(full_values), max(block_values)
        assert k == record_maximum(m)[0] and t0 == ternary_prefix(m)
        for base in (2, 3):
            zfull = sum(base**value for value in full_values)
            zblock = sum(base**value for value in block_values)
            # Ratio of normalized moments is 2 Zfull/(S Zblock).
            # exp(theta*(K-T))/S <= ratio <= 2exp(theta*(K-T)).
            assert 2*zfull >= base**(k-t0)*zblock
            assert zfull <= len(full_values)*base**(k-t0)*zblock
            risk_checks += 1
            if n in (6, 12, 14):
                risk_rows.append(dict(N=n, base=base, input_count=len(full_values),
                                      full_partition=zfull, block_partition=zblock,
                                      actual_worst=k, best_block=t0))
    result = dict(actual_complete_word_block_checks=actual_block_checks,
                  actual_ternary_worst_attainers=actual_peak_attainers,
                  exhaustive_two_sorted_actual_inputs=exhaustions,
                  exact_ternary_prefix_checks=prefix_checks,
                  exact_big_integer_balanced_windows=exact_balanced_windows,
                  normalized_risk_truncation_integer_checks=risk_checks,
                  finite_risk_examples=risk_rows,
                  finite_word_examples=word_families, asymptotic_ratio_examples=large_rows,
                  local_weighted_run_merging_failure=dict(N=9, entrance_gap=3, target_gap=2,
                                                         input=x0, merged_left=x1, merged_right=x2,
                                                         actual_moves=fees),
                  minimal_full_suffix_example=dict(N=6, entrance_gap=2, word=[3,1],
                                                   actual_max_moves=5, max_whole_list_blocks=4,
                                                   attaining_input=[2,0,4,1,5,3]),
                  passed=True,
                  scope='Full-word block restriction fails by asymptotic ratio3/2 on a specified existing ternary merger family; single-next-pass source block conjecture remains unproved.')
    Path('scratch-root-whole-list-block-compression-boundary-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k != 'asymptotic_ratio_examples'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
