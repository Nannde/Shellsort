"""Fresh CF ordinary-potential check; no frozen verifier imports."""
import itertools
import math
import random

C0 = math.log(4 / 3) / 2


def potential(left, right):
    q = len(left)
    m = sum(a >= q for a in left)
    if not m:
        return 0.0, 0
    phi = sum(math.log1p(sum(q <= b < a for b in right) / m)
              for a in left if a >= q)
    phi += sum(math.log1p(sum(b < a < q for a in left) / m)
               for b in right if b < q)
    return phi / C0 + (3 + 2 / C0) * m, m


def verify(left, right, matchings):
    q = len(left)
    psi, m = potential(left, right)
    sum_drop = 0.0
    sum_cost = 0
    fixes = 0
    for matching in matchings:
        out_left, out_right = left[:], right[:]
        cost = 0
        for i, j in enumerate(matching):
            a, b = left[i], right[j]
            if a > b:
                out_left[i], out_right[j] = b, a
                cost += 1
                fixes += a >= q > b
        after, _ = potential(out_left, out_right)
        sum_drop += psi - after
        sum_cost += cost
    assert fixes == m * m
    assert sum_drop + 1e-8 >= sum_cost, (left, right, sum_drop, sum_cost)
    return sum_cost


def main():
    states = costs = 0
    for q in (1, 2, 3, 4):
        factorizations = [[[((i + d) % q) for i in range(q)]
                           for d in range(q)]]
        if q == 4:
            factorizations.append([[i ^ d for i in range(q)] for d in range(q)])
        for matchings in factorizations:
            for perm in itertools.permutations(range(2 * q)):
                costs += verify(list(perm[:q]), list(perm[q:]), matchings)
                states += 1
    rng = random.Random(1919)
    for q in (8, 16, 32, 64):
        for _ in range(60):
            x = list(range(2 * q))
            rng.shuffle(x)
            source_order = list(range(q))
            sink_order = list(range(q))
            rng.shuffle(source_order)
            rng.shuffle(sink_order)
            matchings = []
            for d in range(q):
                matching = [None] * q
                for i in range(q):
                    matching[source_order[i]] = sink_order[(i + d) % q]
                matchings.append(matching)
            costs += verify(x[:q], x[q:], matchings)
            states += 1
    print(f"CF drift: {states} states; {costs} actual successful color gates; terminal 0")


if __name__ == '__main__':
    main()
