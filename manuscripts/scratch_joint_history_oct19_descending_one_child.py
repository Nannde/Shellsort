"""Literal DR1--4, all Catalan entries/small priority permutations."""
from itertools import combinations, permutations
from random import Random
from scratch_joint_history_oct19_affine_one_child import tree_height


def check(source, order, every_future):
    q = len(source)//2
    x = source[:]
    lo = so = 0
    m = q
    moves = pivots = lefts = rights = 0
    for absolute in order:
        b = absolute-(so-lo)
        literal = {i for i in range(q-absolute)
                   if x[i] > x[q+i+absolute]}
        expected = ({lo+i for i in range(m-b)
                     if x[lo+i] > x[q+so+i+b]}
                    if 0 < b < m else set())
        assert literal == expected
        g = q+absolute
        count = 0
        for end in range(g, 2*q):
            j = end
            while j >= g and x[j-g] > x[j]:
                assert j == end
                x[j-g], x[j] = x[j], x[j-g]
                j -= g
                count += 1
                moves += 1
        assert count == len(expected)
        if count:
            pivots += 1
            left = right = False
            for other in order:
                if any(x[i] > x[q+i+other] for i in range(q-other)):
                    left |= other < absolute
                    right |= other > absolute
            assert not (left and right)
            if right:
                so += b
                m -= b
                rights += 1
            elif left:
                shift = m-b
                lo += shift
                so += shift
                m = 2*b-m
                lefts += 1
            else:
                m = 0
        if m:
            l = x[lo:lo+m]
            r = x[q+so:q+so+m]
            assert all(l[i] > l[i+1] for i in range(m-1))
            assert all(r[i] > r[i+1] for i in range(m-1))
            assert all(a < b for a, b in zip(l, r))
        if every_future:
            alive = []
            for other in range(1, q):
                b = other-(so-lo)
                expected = ({lo+i for i in range(m-b)
                             if x[lo+i] > x[q+so+i+b]}
                            if 0 < b < m else set())
                literal = {i for i in range(q-other)
                           if x[i] > x[q+i+other]}
                assert literal == expected
                if literal:
                    alive.append(other)
            assert not alive or alive == list(range(min(alive), max(alive)+1))
    h = tree_height(order)
    assert pivots <= h
    assert moves <= q*h
    return len(order), moves, pivots, lefts, rights


def entries(q):
    universe = set(range(2*q))
    for selected in combinations(range(2*q), q):
        l = sorted(selected, reverse=True)
        r = sorted(universe-set(selected), reverse=True)
        if all(a < b for a, b in zip(l, r)):
            yield l+r


def main():
    rng = Random(19101921)
    totals = [0]*6
    for q in range(2, 8):
        orders = list(permutations(range(1, q))) if q <= 5 else None
        for source in entries(q):
            chosen = orders if orders is not None else [rng.sample(range(1,q),q-1) for _ in range(7)]
            for order in chosen:
                row = check(source, order, True)
                totals[0] += 1
                for j, value in enumerate(row,1): totals[j] += value
    print(dict(zip(('histories','passes','successes','pivots','left_children','right_children'),totals)))
    print('DR1--DR4 complete ordinary two-descending-row one-child theorem PASS')


if __name__ == '__main__':
    main()
