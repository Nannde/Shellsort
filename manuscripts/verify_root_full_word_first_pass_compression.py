"""Independent first-pass source lift, whole-word compression and rank curl.

No imports from frozen sources. Covers arbitrary suffix orders/repetitions,
all permutations on small N, exact mask Bellman values, and exact Boolean
top-degree coefficients with integer arithmetic.
"""
from functools import lru_cache
from itertools import permutations, product
from math import comb
from pathlib import Path
import json
import random


def runpass(x, q):
    y = list(x)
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
    return tuple(y), w, c


def wordcost(x, word):
    y = tuple(x)
    ws = []
    cs = []
    for q in word:
        y, w, c = runpass(y, q)
        ws.append(w)
        cs.append(c)
    return tuple(ws), tuple(cs)


def reverse_chains(x, h):
    y = list(x)
    for r in range(min(h, len(y))):
        chain = list(range(r, len(y), h))
        for i, value in zip(chain, reversed([x[i] for i in chain])):
            y[i] = value
    return tuple(y)


def two_one_edge(n, mask, v):
    a = sum(mask >> i & 1 for i in range(0, n, 2))
    b = sum(mask >> i & 1 for i in range(1, n, 2))
    first = sum(not (mask >> i & 1) for i in range(v % 2, v, 2))
    final = max(0, a-b) if v % 2 == 0 else max(0, b+1-a)
    return first+final


def compact_remaining(n, mask):
    n0, n1 = (n+1)//2, n//2
    a = sum(mask >> i & 1 for i in range(0, n, 2))
    b = sum(mask >> i & 1 for i in range(1, n, 2))
    remaining0, remaining1 = n0-a, n1-b
    internal = comb(remaining0, 2)+comb(remaining1, 2)
    qa_twice = (n0-a)*(n0+a-2*b-1)
    qb_twice = (n1-b)*(n1+b-2*a+1)
    assert qa_twice % 2 == qb_twice % 2 == 0
    return internal+max(qa_twice, qb_twice)//2


def actual_first_collision_sign(n, low, u=0, v=1):
    # Four ordered colors: low, marker u, marker v, high. Stable tie-breaking
    # is harmless; the two markers are unique and neighboring colors.
    colors = [0 if i in low else 3 for i in range(n)]
    colors[u], colors[v] = 1, 2
    for q in (2, 1):
        a, b = colors.index(1), colors.index(2)
        if a % q == b % q:
            return 1 if a < b else -1
        updated = colors[:]
        for r in range(min(q, n)):
            chain = list(range(r, n, q))
            for i, value in zip(chain, sorted(colors[i] for i in chain)):
                updated[i] = value
        colors = updated
    raise AssertionError('final1 must meet')


def marked_weighted(n, word, mask, v, alpha, beta):
    result = 0
    for j, q in enumerate(word):
        r = v % q
        earlier = sum(mask >> u & 1 for u in range(r, v, q))
        moves = v//q-earlier
        result += (alpha[j]+beta[j])*moves+beta[j]*int(earlier > 0)
        nxt = 0
        new_v = None
        for residue in range(min(q, n)):
            count = sum(mask >> u & 1 for u in range(residue, n, q))
            for k in range(count):
                nxt |= 1 << (residue+k*q)
            if residue == r:
                new_v = residue+q*count
        assert new_v is not None
        mask, v = nxt, new_v
    return result


def conditional_compression_check(n, h, tail, alpha, beta):
    capacities = tuple(len(range(r, n, h)) for r in range(min(h, n)))
    word = (h,)+tuple(tail)
    full = (1 << n)-1

    @lru_cache(None)
    def residual(a):
        if a == capacities:
            return 0
        low = sum(1 << (r+h*k) for r, count in enumerate(a) for k in range(count))
        best = -1
        for r, count in enumerate(a):
            if count == capacities[r]:
                continue
            marker = r+h*count
            gain = marked_weighted(n, tail, low, marker, alpha[1:], beta[1:])
            nxt = list(a)
            nxt[r] += 1
            best = max(best, gain+residual(tuple(nxt)))
        return best

    def compressed(mask):
        counts = []
        a_first = 0
        for r, capacity in enumerate(capacities):
            chosen = [k for k in range(capacity) if mask >> (r+h*k) & 1]
            counts.append(len(chosen))
            remaining = capacity-len(chosen)
            least = min(chosen) if chosen else capacity
            a_first += (alpha[0]+beta[0])*comb(remaining, 2)+beta[0]*(remaining-least)
        return a_first+residual(tuple(counts))

    @lru_cache(None)
    def uncompressed(mask):
        if mask == full:
            return 0
        return max(marked_weighted(n, word, mask, v, alpha, beta)+uncompressed(mask | (1 << v))
                   for v in range(n) if not (mask >> v & 1))

    for mask in range(1 << n):
        assert compressed(mask) == uncompressed(mask)
    return (1 << n), residual.cache_info().currsize


def main():
    source_checks = whole_word_checks = 0
    for n in range(2, 7):
        perms = list(permutations(range(n)))
        max_length = 2 if n <= 5 else 1
        for h in range(1, n+2):
            capacity = sum(comb(len(range(r, n, h)), 2) for r in range(min(h, n)))
            fixed = []
            for y in perms:
                out, _, _ = runpass(y, h)
                if out != y:
                    continue
                x = reverse_chains(y, h)
                actual_y, w, c = runpass(x, h)
                assert actual_y == y and w == c == capacity
                source_checks += 1
                fixed.append(y)
            for length in range(max_length+1):
                for tail in product(range(1, n+2), repeat=length):
                    actual = [0, 0, 0]
                    after = [0, 0, 0]
                    for x in perms:
                        ws, cs = wordcost(x, (h,)+tail)
                        values = (sum(ws), sum(cs), sum(ws)+sum(cs))
                        actual = [max(a, b) for a, b in zip(actual, values)]
                    for y in fixed:
                        ws, cs = wordcost(y, tail)
                        values = (sum(ws), sum(cs), sum(ws)+sum(cs))
                        after = [max(a, b) for a, b in zip(after, values)]
                    assert actual == [capacity+after[0], capacity+after[1], 2*capacity+after[2]]
                    whole_word_checks += 3
        print(f'N={n}: reverse first-pass witnesses and full-word maxima passed', flush=True)

    mask_states = edge_inequalities = source_formula_cases = 0
    for n in range(2, 17):
        full = (1 << n)-1

        @lru_cache(None)
        def exact(mask):
            if mask == full:
                return 0
            return max(two_one_edge(n, mask, v)+exact(mask | (1 << v))
                       for v in range(n) if not (mask >> v & 1))

        assert compact_remaining(n, full) == 0
        for mask in range(1 << n):
            value = compact_remaining(n, mask)
            assert value == exact(mask)
            mask_states += 1
            equality = False
            for v in range(n):
                if mask >> v & 1:
                    continue
                next_value = compact_remaining(n, mask | (1 << v))
                assert value >= two_one_edge(n, mask, v)+next_value
                equality |= value == two_one_edge(n, mask, v)+next_value
                edge_inequalities += 1
            assert equality or mask == full
        m = n//2
        expected = (3*m*m-m)//2 if n % 2 == 0 else (3*m*m+m)//2
        assert compact_remaining(n, 0) == expected
        if n <= 8:
            maxw = maxc = 0
            for x in permutations(range(n)):
                ws, cs = wordcost(x, (2, 1))
                maxw, maxc = max(maxw, sum(ws)), max(maxc, sum(cs))
            expected_c = expected+n-2 if n % 2 == 0 else expected+n-1
            assert (maxw, maxc) == (expected, expected_c)
            source_formula_cases += 1
        if n in (8, 12, 16):
            print(f'N={n}: compact two-branch V equals complete mask DP at every state', flush=True)

    degree_cases = color_checks = 0
    degree_rows = []
    for k in range(1, 81):
        coefficient = sum((-1)**(2*k-a-b)*comb(k, a)*comb(k, b)
                          *(1 if a>b else -1)
                          for a in range(k+1) for b in range(k+1))
        assert coefficient == -comb(2*k, k) != 0
        if k <= 7:
            n = 2*k+2
            free = list(range(2, n))
            direct_coefficient = 0
            for mask in range(1 << len(free)):
                low = {v for i, v in enumerate(free) if mask >> i & 1}
                curl = -actual_first_collision_sign(n, low)
                a = sum(v % 2 == 0 for v in low)
                b = sum(v % 2 == 1 for v in low)
                assert curl == (1 if a>b else -1)
                direct_coefficient += (-1)**(len(free)-len(low))*curl
                color_checks += 1
            assert direct_coefficient == coefficient
        degree_cases += 1
        if k <= 6:
            degree_rows.append(dict(N=2*k+2, exact_boolean_degree=2*k,
                                    top_coefficient=coefficient))
    rng = random.Random(308)
    conditional_states = conditional_grids = 0
    for n in range(2, 9):
        for _ in range(32):
            h = rng.randrange(1, n+2)
            tail = tuple(rng.randrange(1, n+2) for _ in range(rng.randrange(0, 5)))
            alpha = tuple(rng.randrange(4) for _ in range(1+len(tail)))
            beta = tuple(rng.randrange(4) for _ in range(1+len(tail)))
            states, grids = conditional_compression_check(n, h, tail, alpha, beta)
            conditional_states += states
            conditional_grids += grids
    result = dict(first_pass_exact_source_witnesses=source_checks,
                  full_word_objective_max_checks=whole_word_checks,
                  exact_compact_remaining_mask_states=mask_states,
                  whole_word_potential_edge_inequalities=edge_inequalities,
                  full_two_one_source_formula_exhaustive_Nmax=8,
                  source_formula_Ncases=source_formula_cases,
                  integer_top_degree_coefficient_checks=degree_cases,
                  actual_four_color_curl_checks=color_checks,
                  conditional_full_mask_states_checked=conditional_states,
                  conditional_count_grid_states=conditional_grids,
                  arbitrary_pass_weighted_conditional_cases=224,
                  degree_examples=degree_rows, passed=True,
                  scope='Exact full-word first-pass source lift, compact fixed-width oracle, and two-branch full-input (2,1) potential; no new optimal asymptotic bound.')
    Path('scratch-root-full-word-first-pass-compression-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
