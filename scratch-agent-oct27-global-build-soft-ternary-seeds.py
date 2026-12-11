"""Actual soft-cap ternary seed rows with SH shadow accounting."""
import importlib.util
import itertools
import json
import math
from random import Random

spec = importlib.util.spec_from_file_location(
    'projection', 'scratch-agent-oct27-global-build-soft-projection.py')
projection = importlib.util.module_from_spec(spec)
spec.loader.exec_module(projection)


def held(a, g):
    return all(a[i] < a[i + g] for i in range(max(0, len(a) - g)))


def seed_word(n, H, R, coefficient=1):
    assert H > 0 and H & (H - 1) == 0
    top = 1
    depth = 0
    while top * H < 4 * R:
        top *= 3
        depth += 1
    if depth == 0:
        top, depth = 3, 1
    word = []
    multiplier = top // 3
    while multiplier:
        for v in range(H.bit_length() - 2, -1, -1):
            residue = coefficient * (1 << v) % H
            g = multiplier * (H + residue)
            if g < n:
                word.append(g)
        multiplier //= 3
    return word, depth


def verify(source, H, R, coefficient=1):
    assert coefficient % 2 == 1
    x = list(source)
    _, acquisition = projection.run(x, [H])
    projection.rawpass(x, H)
    assert held(x, H)
    y, evidence = projection.project(x, R)
    assert held(y, H)
    n = len(x)
    word, depth = seed_word(n, H, R, coefficient)
    shadow = y[:]
    shadow_fee = [0, 0, 0]
    for g in word:
        assert held(shadow, 2 * g) and held(shadow, 3 * g)
        before = shadow[:]
        w, c, s = projection.rawpass(shadow, g)
        assert w == sum(before[i] > before[i + g] for i in range(n - g))
        assert w <= n // 2
        for j, fee in enumerate((w, c, s)):
            shadow_fee[j] += fee
    actual, fee = projection.run(x, word)
    K = evidence['numeric_kendall']
    assert abs(fee[0] - shadow_fee[0]) <= K
    assert abs(fee[1] - shadow_fee[1]) <= K
    assert fee[2] == shadow_fee[2]
    assert fee[0] <= (n // 2) * len(word) + 2 * evidence['tail']
    assert sum(fee) <= 3 * n * (H.bit_length() - 1) * depth + 4 * evidence['tail']
    assert all(held(actual, H + (coefficient * (1 << v) % H))
               for v in range(H.bit_length() - 1))
    assert all(held(shadow, H + (coefficient * (1 << v) % H))
               for v in range(H.bit_length() - 1))
    sigma_num = sum((H + (coefficient * (1 << v) % H)) ** 2 - (1 << v) ** 2
                    for v in range(H.bit_length() - 1))
    assert 4 * sum((v - i) ** 2 for i, v in enumerate(shadow)) <= n * sigma_num
    assert 4 * sum((v - i) ** 2 for i, v in enumerate(actual)) <= n * sigma_num
    if coefficient % H == 1:
        assert sigma_num == (H.bit_length() - 1) * H * H + 2 * H * (H - 1)
    completed, full_cost = projection.run(actual, projection.smooth_word(n, max(1, H)))
    assert completed == list(range(n))
    return dict(n=n, H=H, R=R, coefficient=coefficient, depth=depth, passes=len(word),
                paid_acquisition=acquisition, actual_costs=fee,
                shadow_costs=shadow_fee, tail=evidence['tail'],
                metric=K, sigma_numerator=sigma_num,
                full_sort_costs=[fee[j] + full_cost[j] for j in range(3)],
                actual_terminal_orders=True,
                shadow_terminal_orders=True)


def switching_history(n, H, coefficients):
    h = H.bit_length() - 1
    width = (n + H - 1) // H
    raw = [width * int(format(i % H, '0' + str(h) + 'b')[::-1], 2) + i // H
           for i in range(n)]
    ranks = {v:r for r,v in enumerate(sorted(raw))}
    actual = [ranks[v] for v in raw]
    assert held(actual, H)
    rows = []
    sigma = n
    for c in coefficients:
        R = max(1, math.ceil(sigma * math.sqrt(4 * math.log(sigma + 2))))
        word, depth = seed_word(n, H, R, c)
        reference, evidence = projection.project(actual, R, check_all_pairs=False)
        shadow = reference[:]
        shadow_fee = [0, 0, 0]
        for g in word:
            assert held(shadow, 2*g) and held(shadow, 3*g)
            fees = projection.rawpass(shadow, g)
            shadow_fee = [a+b for a,b in zip(shadow_fee, fees)]
        actual, fees = projection.run(actual, word)
        assert abs(fees[0]-shadow_fee[0]) <= evidence['numeric_kendall']
        assert abs(fees[1]-shadow_fee[1]) <= evidence['numeric_kendall']
        assert all(held(actual, H+(c*(1 << v)%H)) for v in range(h))
        assert evidence['tail'] <= n
        sigma_sq = sum((H+(c*(1 << v)%H))**2-(1 << v)**2 for v in range(h))/4
        assert sum((v-i)**2 for i,v in enumerate(actual)) <= n*sigma_sq
        rows.append(dict(coefficient=c,R=R,depth=depth,passes=len(word),
                         costs=fees,tail=evidence['tail'],sigma_out_squared=sigma_sq))
        sigma = math.sqrt(sigma_sq)
    final, finish = projection.run(actual, [1])
    assert final == list(range(n))
    return dict(n=n,H=H,rows=rows,actual_final_insertion=finish,
                scope='complete actual history; finishing insertion fully counted')


def main():
    rows = []
    for n in range(2, 8):
        for x in itertools.permutations(range(n)):
            for H in (2, 4):
                if H < n:
                    for R in (1, 2, 3):
                        rows.append(verify(x, H, R))
    rng = Random(27102754)
    for n in (33, 65, 129, 257, 513, 1025):
        for H in (4, 8, 16):
            for trial in range(4):
                x = list(range(n))
                # Rare errors are deliberately beyond the chosen soft cap.
                for _ in range(n // 4):
                    i = rng.randrange(n); j = min(n - 1, i + rng.randrange(12))
                    x[i], x[j] = x[j], x[i]
                if trial % 2 == 0:
                    i, j = rng.randrange(n), rng.randrange(n)
                    x[i], x[j] = x[j], x[i]
                rows.append(verify(x, H, max(1, H // 2), coefficient=2 * trial + 1))
    result = dict(scope='H-held soft-cap actual seed module plus paid SH reference',
                  limitation='all terminal orders actually acquired; no final complexity improvement',
                  seed=27102754, histories=len(rows), rows=rows[-100:],
                  count_moves=sum(r['actual_costs'][0] for r in rows),
                  count_shadow_moves=sum(r['shadow_costs'][0] for r in rows),
                  zero_depth=sum(r['depth'] == 0 for r in rows))
    result['switching_histories'] = [switching_history(n,H,[1,3,5,7,11])
                                     for n,H in ((4097,8),(8193,16),(16385,32))]
    with open('scratch-agent-oct27-global-build-soft-ternary-seeds-audit.json', 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)
    print(json.dumps({k:v for k,v in result.items() if k != 'rows'}))


if __name__ == '__main__':
    main()
