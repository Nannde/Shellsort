"""Exact integer verification of the rank-Lipschitz Mahonian risk correction.

No registered imports. For integer t, all partition inequalities are checked
after multiplying by t^(L*N(N-1)/2), so no floating-point log estimates enter.
"""
from itertools import permutations, product
from math import factorial
from pathlib import Path
import json


def wordcost(x, word):
    y = list(x)
    w = c = 0
    for q in word:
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
    return w, c


def mahonian(n, t):
    result = 1
    for j in range(1, n+1):
        result *= sum(t**k for k in range(j))
    return result


def inv(x):
    return sum(x[i] > x[j] for i in range(len(x)) for j in range(i+1, len(x)))


def rank_distance(x, y):
    inverse_x = [0]*len(x)
    for position, value in enumerate(x):
        inverse_x[value] = position
    relative = [y[inverse_x[value]] for value in range(len(x))]
    return inv(relative)


def main():
    word_cases = actual_runs = local_rank_edges = partition_checks = 0
    sharp_move_equalities = 0
    volume_center_checks = 0
    for n in range(2, 7):
        inputs = list(permutations(range(n)))
        index = {x: i for i, x in enumerate(inputs)}
        k = n*(n-1)//2
        for length in range(4):
            for word in product(range(1, n+2), repeat=length):
                costs = [wordcost(x, word) for x in inputs]
                overhead = sum(max(0, n-q) for q in word)
                for x, (w, c) in zip(inputs, costs):
                    for rank in range(n-1):
                        y = list(x)
                        i, j = y.index(rank), y.index(rank+1)
                        y[i], y[j] = y[j], y[i]
                        ww, cc = costs[index[tuple(y)]]
                        assert abs(ww-w) <= 1 and abs(cc-c) <= 1
                        local_rank_edges += 1
                for t in (2, 3):
                    objectives = [([w for w, c in costs], 1),
                                  ([c for w, c in costs], 1),
                                  ([w+overhead for w, c in costs], 1),
                                  ([w+c for w, c in costs], 2)]
                    for values, lipschitz in objectives:
                        z = sum(t**value for value in values)
                        maximum = max(values)
                        volume_scaled = mahonian(n, t**lipschitz)
                        assert z*t**(lipschitz*k) >= t**maximum*volume_scaled
                        partition_checks += 1
                    if word == (1,):
                        values = [w for w, c in costs]
                        assert sum(t**v for v in values)*t**k == t**k*mahonian(n, t)
                        assert max(values) == k
                        sharp_move_equalities += 1
                word_cases += 1
                actual_runs += len(inputs)
        # The rank Cayley graph is vertex-transitive. Check the actual
        # distance generating function about EVERY small center independently.
        centers = inputs if n <= 5 else inputs[::47]
        for center in centers:
            for t in (2, 3):
                scaled = sum(t**(k-rank_distance(center, y)) for y in inputs)
                assert scaled == mahonian(n, t)
                volume_center_checks += 1
        print(f'N={n}: local cost Lipschitz, exact risk bounds and Cayley volumes passed', flush=True)

    mixture_checks = 0
    examples = []
    for n, words in [(4, [(2, 3, 1), (3, 2, 1)]),
                     (6, [tuple(order)+(1,) for order in permutations((3, 4, 5))])]:
        inputs = list(permutations(range(n)))
        k = n*(n-1)//2
        for objective in (0, 1):
            values = [[wordcost(x, word)[objective] for x in inputs] for word in words]
            maxima = [max(row) for row in values]
            for t in (2, 3):
                total_z = sum(t**v for row in values for v in row)
                volume_scaled = mahonian(n, t)
                # One COMMON word, not choosing a good word for each input.
                assert len(words)*t**min(maxima)*volume_scaled <= total_z*t**k
                for integer_u in (1, 2, 3):
                    # Strict tail event t^max > u * E[Z]/Mall volume.
                    bad = sum(len(words)*t**m*volume_scaled > integer_u*total_z*t**k
                              for m in maxima)
                    assert integer_u*bad <= len(words)
                    mixture_checks += 1
                examples.append(dict(N=n, objective='moves' if objective == 0 else 'comparisons',
                                     t=t, word_count=len(words), actual_word_maxima=maxima,
                                     total_partition=total_z, mahonian_scaled=volume_scaled,
                                     volume_scale_exponent=k))
    result = dict(exhaustive_fixed_words=word_cases, actual_input_runs=actual_runs,
                  adjacent_numerical_rank_cost_edges=local_rank_edges,
                  exact_integer_partition_inequalities=partition_checks,
                  sharp_single_gap1_move_equalities=sharp_move_equalities,
                  exact_Cayley_center_volume_checks=volume_center_checks,
                  common_word_mixture_tail_checks=mixture_checks,
                  mixture_examples=examples, passed=True,
                  scope='Universal exact risk-to-worst correction using rank Lipschitz geometry; does not prove a small candidate-word moment or change Poonen/Pratt asymptotic gap.')
    Path('scratch-root-mahonian-risk-transfer-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({key: value for key, value in result.items() if key != 'mixture_examples'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
