"""Fresh finite checker for the all-size feasible logit argument.

Subset principal partition is exponential and is only a discovery checker.
It is not a schedule implementation, production optimizer, or verifier of
an unproved color-summed service inequality. No registered files are used.
"""
import math
import random


def principal(left, right):
    q = len(left)
    nbr = [sum(1 << j for j in range(i, q) if left[i] > right[j])
           for i in range(q)]
    live_l = live_r = (1 << q) - 1
    xl = [1.] * q
    xr = [1.] * q
    while live_l:
        chosen = nb = best_a = 0
        best_b = 1
        subset = live_l
        while subset:
            bits = subset
            n = 0
            while bits:
                low = bits & -bits
                n |= nbr[low.bit_length() - 1]
                bits -= low
            n &= live_r
            a, b = subset.bit_count(), n.bit_count()
            cmp = a * best_b - best_a * b
            if cmp > 0:
                chosen, nb, best_a, best_b = subset, n, a, b
            elif cmp == 0:
                chosen |= subset
                nb |= n
            subset = (subset - 1) & live_l
        a, b = chosen.bit_count(), nb.bit_count()
        assert a
        for i in range(q):
            if chosen >> i & 1:
                xl[i] = a / (a + b)
            if nb >> i & 1:
                xr[i] = b / (a + b)
        live_l &= ~chosen
        live_r &= ~nb
    assert all(xl[i] + xr[j] <= 1 + 1e-12
               for i in range(q) for j in range(i, q)
               if left[i] > right[j])
    return -sum(math.log(x) for x in xl + xr), xl, xr


def color(left, right, d):
    a, b = list(left), list(right)
    gates = []
    for i in range(len(left) - d):
        j = i + d
        if left[i] > right[j]:
            a[i], b[j] = right[j], left[i]
            gates.append((i, j))
    return a, b, gates


def isotonic_certificate(left, right, xl, xr):
    """Optimize the whole monotone-logit family by scalar convex PAVA.

    A numerical lower certificate only: the candidate is checked monotone,
    and its explicit objective supplies the bound. Correctness of a claimed
    numerical global optimum is not needed for that lower certificate.
    """
    data = sorted([(z, -1, x) for z, x in zip(left, xl)]
                  + [(z, 1, x) for z, x in zip(right, xr)])

    def derivative(items, value):
        total = 0.
        for _, sign, x in items:
            if x == 1:
                continue
            s = sign * value + math.log1p(-x) - math.log(x)
            if s >= 0:
                a = 1 / (1 + math.exp(-s))
            else:
                es = math.exp(s)
                a = es / (1 + es)
            total += sign * a
        return total

    def minimizer(items):
        lo, hi = -40., 40.
        if derivative(items, lo) >= 0:
            return lo
        if derivative(items, hi) <= 0:
            return hi
        for _ in range(65):
            mid = (lo + hi) / 2
            if derivative(items, mid) > 0:
                hi = mid
            else:
                lo = mid
        return (lo + hi) / 2

    blocks = []
    for item in data:
        if item[2] == 1:
            continue
        block = [item]
        blocks.append((block, minimizer(block)))
        while len(blocks) >= 2 and blocks[-2][1] < blocks[-1][1]:
            second, _ = blocks.pop()
            first, _ = blocks.pop()
            joined = first + second
            blocks.append((joined, minimizer(joined)))
    assert all(blocks[i][1] >= blocks[i+1][1]
               for i in range(len(blocks)-1))
    loss = 0.
    for items, value in blocks:
        for _, sign, x in items:
            s = sign * value
            # Stable log(x+(1-x)exp(s)).
            offset = max(0., s)
            loss += offset + math.log(x*math.exp(-offset)
                                      + (1-x)*math.exp(s-offset))
    return max(0., -loss)


def certificate(left, right, out_l, out_r, gates, xl, xr):
    q = len(left)
    best = 0.
    tested = 0
    for t in range(2 * q + 1):
        old_t = sum(1-xl[i] for i in range(q) if left[i] < t)
        old_t -= sum(1-xr[i] for i in range(q) if right[i] < t)
        new_t = sum(1-xl[i] for i in range(q) if out_l[i] < t)
        new_t -= sum(1-xr[i] for i in range(q) if out_r[i] < t)
        crossing = sum(2-xl[i]-xr[j] for i, j in gates
                       if right[j] < t <= left[i])
        assert abs(new_t - old_t - crossing) < 1e-10
        assert old_t <= 1e-10
        variance = sum(xl[i]*(1-xl[i]) for i in range(q) if out_l[i] < t)
        variance += sum(xr[i]*(1-xr[i]) for i in range(q) if out_r[i] < t)
        if new_t <= 1e-12:
            continue
        assert variance > 0
        eps = math.log1p(new_t / variance)
        lower = (variance + new_t) * eps - new_t
        exact = -sum(math.log(xl[i] + (1-xl[i])*math.exp(-eps))
                     for i in range(q) if out_l[i] < t)
        exact -= sum(math.log(xr[i] + (1-xr[i])*math.exp(eps))
                     for i in range(q) if out_r[i] < t)
        assert exact + 1e-10 >= lower
        yl = [xl[i] / (xl[i] + (1-xl[i]) * math.exp(-eps))
              if out_l[i] < t else xl[i] for i in range(q)]
        yr = [xr[i] / (xr[i] + (1-xr[i]) * math.exp(eps))
              if out_r[i] < t else xr[i] for i in range(q)]
        assert all(yl[i]+yr[j] <= 1+1e-10
                   for i in range(q) for j in range(i, q)
                   if out_l[i] > out_r[j])
        best = max(best, lower)
        tested += 1
    return best, tested


def check():
    rng = random.Random(1910191235)
    histories = thresholds = 0
    ratios = {}
    for q in (3, 4, 6, 8):
        worst = float('inf')
        for _ in range(80):
            p = rng.sample(range(2*q), 2*q)
            left = [min(p[i], p[q+i]) for i in range(q)]
            right = [max(p[i], p[q+i]) for i in range(q)]
            before, xl, xr = principal(left, right)
            total_cert = total_w = 0
            for d in range(1, q):
                a, b, gates = color(left, right, d)
                after, _, _ = principal(a, b)
                bound, tested = certificate(left, right, a, b, gates, xl, xr)
                assert before - after + 1e-9 >= bound
                total_cert += bound
                total_w += len(gates)
                histories += 1
                thresholds += tested
            if total_w:
                worst = min(worst, total_cert / total_w)
        ratios[q] = worst
    print(dict(actual_colors=histories, positive_cut_certificates=thresholds,
               worst_certificate_sum_per_edge=ratios,
               scope='finite checks only; no all-size color service asserted'))


if __name__ == '__main__':
    check()
