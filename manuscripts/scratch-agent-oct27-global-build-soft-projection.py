"""Sharp first-tail-moment soft reference and full W/C/scan compiler.

Standalone fresh implementation. No old project verifier is imported.
"""
import itertools
import json
import math
from fractions import Fraction
from random import Random


def inversions(a):
    bit = [0] * (len(a) + 1)
    total = seen = 0
    for v in a:
        r = v + 1
        count = 0
        t = r
        while t:
            count += bit[t]
            t -= t & -t
        total += seen - count
        t = r
        while t < len(bit):
            bit[t] += 1
            t += t & -t
        seen += 1
    return total


def project(x, radius, check_all_pairs=True):
    z = [min(max(v, i - radius), i + radius) for i, v in enumerate(x)]
    ordering = sorted(range(len(x)), key=lambda i: (z[i], i))
    y = [0] * len(x)
    for rank, site in enumerate(ordering):
        y[site] = rank
    transport = [0] * len(x)
    for a, b in zip(x, y):
        transport[a] = b
    kendall = inversions(transport)
    tail = sum(max(0, abs(v - i) - radius) for i, v in enumerate(x))
    l1 = sum(abs(a - b) for a, b in zip(x, y))
    clipping = sum(abs(a - b) for a, b in zip(x, z))
    ranking = sum(abs(a - b) for a, b in zip(z, y))
    assert clipping == tail
    assert ranking <= tail
    assert kendall <= l1 <= 2 * tail
    assert max((abs(v - i) for i, v in enumerate(y)), default=0) <= 2 * radius
    if check_all_pairs:
        assert all(y[i] < y[j] for i in range(len(x)) for j in range(i + 1, len(x))
                   if x[i] < x[j])
    assert kendall == inversions(x) - inversions(y)
    old_displacements = sorted((v - i for i, v in enumerate(x)), reverse=True)
    new_displacements = sorted((v - i for i, v in enumerate(y)), reverse=True)
    old_sum = new_sum = 0
    for old_d, new_d in zip(old_displacements, new_displacements):
        old_sum += old_d
        new_sum += new_d
        assert new_sum <= old_sum
    assert old_sum == new_sum == 0
    return y, dict(tail=tail, numeric_kendall=kendall, label_l1=l1,
                   clipping_l1=clipping, ranking_l1=ranking)


def rawpass(a, g):
    w = c = 0
    for root in range(g, len(a)):
        i = root
        while i >= g:
            c += 1
            if a[i - g] < a[i]:
                break
            a[i - g], a[i] = a[i], a[i - g]
            w += 1
            i -= g
    return w, c, max(0, len(a) - g)


def run(x, word):
    a = list(x)
    total = [0, 0, 0]
    for g in word:
        for j, value in enumerate(rawpass(a, g)):
            total[j] += value
    return a, total


def smooth_word(n, radius):
    support = set()
    p = 1
    while p < min(n, 4 * radius):
        value = p
        while value < min(n, 4 * radius):
            support.add(value)
            value *= 3
        p *= 2
    return sorted(support, reverse=True)


def verify_word(x, radius, word, complete=False):
    y, evidence = project(x, radius)
    ax, cx = run(x, word)
    ay, cy = run(y, word)
    k = evidence['numeric_kendall']
    assert abs(cx[0] - cy[0]) <= k
    assert abs(cx[1] - cy[1]) <= k
    assert cx[2] == cy[2]
    if complete:
        assert ax == ay == list(range(len(x)))
        reference = y[:]
        for g in word:
            assert all(reference[i] < reference[i + h]
                       for h in (2 * g, 3 * g)
                       for i in range(max(0, len(x) - h)))
            old = reference[:]
            w, c, s = rawpass(reference, g)
            assert w == sum(old[i] > old[i + g] for i in range(len(x) - g))
            assert w <= len(x) // 2
        assert cx[0] <= (len(x) // 2) * len(word) + 2 * evidence['tail']
        assert cx[1] <= (len(x) // 2) * len(word) + cy[2] + 2 * evidence['tail']
    return dict(n=len(x), R=radius, passes=len(word), costs=cx,
                reference_costs=cy, **evidence)


def verify_real_repair(x, radius):
    a = list(x)
    initial_tail = sum(max(0, abs(v - i) - radius) for i, v in enumerate(a))
    W = span = comparisons = scans = checks = 0
    for g in range(len(a) - 1, 2 * radius - 1, -1):
        scans += len(a) - g
        for root in range(g, len(a)):
            site = root
            while site >= g:
                comparisons += 1
                if a[site - g] < a[site]:
                    break
                i, j = site - g, site
                high, low = a[i], a[j]
                assert i <= low < high <= j
                delta = high - low
                old = max(0, abs(high - i) - radius) + max(0, abs(low - j) - radius)
                new = max(0, abs(low - i) - radius) + max(0, abs(high - j) - radius)
                assert old - new >= delta
                a[i], a[j] = low, high
                W += 1; span += delta; checks += 1
                site -= g
    assert span <= initial_tail
    assert max((abs(v - i) for i, v in enumerate(a)), default=0) < 2 * radius
    assert all(a[i] < a[j] for i in range(len(a)) for j in range(i + 2 * radius, len(a)))
    assert comparisons <= W + scans
    return dict(n=len(x), R=radius, moves=W, weighted_rank_span=span,
                original_tail=initial_tail, comparisons=comparisons,
                scans=scans, exchange_checks=checks)


def verify_exact_runner_kernel(x, gap, radius):
    runner_data = []
    reference = list(x)
    total_tail = total_metric = local_square = 0
    for r in range(min(gap, len(x))):
        keys = list(x[r::gap])
        ranks = {v:i for i,v in enumerate(sorted(keys))}
        local = [ranks[v] for v in keys]
        y, evidence = project(local, radius)
        sorted_keys = sorted(keys)
        reference[r::gap] = [sorted_keys[v] for v in y]
        total_tail += evidence['tail']
        total_metric += evidence['numeric_kendall']
        local_square += sum((v-i)**2 for i,v in enumerate(local))
        runner_data.append((local, y))
    global_square = sum((v-i)**2 for i,v in enumerate(x))
    assert gap*gap*local_square <= 4*global_square
    local_word = smooth_word(max(len(a) for a,b in runner_data), radius)
    word = [gap*g for g in local_word]
    out, fee = run(x, word)
    shadow_out, shadow_fee = run(reference, word)
    direct_out, direct_fee = run(x, [gap])
    assert out == shadow_out == direct_out
    assert fee[0] <= direct_fee[0]
    assert abs(fee[0]-shadow_fee[0]) <= total_metric
    assert abs(fee[1]-shadow_fee[1]) <= total_metric
    assert fee[2] == shadow_fee[2]
    assert fee[0] <= (len(x)//2)*len(local_word)+2*total_tail
    position_before = [0]*len(x)
    position_after = [0]*len(x)
    for i,v in enumerate(x): position_before[v] = i
    for i,v in enumerate(direct_out): position_after[v] = i
    d0 = [position_before[v]-v for v in range(len(x))]
    d1 = [position_after[v]-v for v in range(len(x))]
    for sign in (-1,1):
        # theta = sign*g*ln2 makes every exponent integral; use exact
        # rationals to verify the aggregate Cauchy step, with no per-runner
        # concentration assumption.
        left = sum(Fraction(2) ** (sign*(a-b)) for a,b in zip(d0,d1))
        first = sum(Fraction(4) ** (sign*a) for a in d0)
        second = sum(Fraction(4) ** (-sign*b) for b in d1)
        original_second = sum(Fraction(4) ** (-sign*a) for a in d0)
        assert left*left <= first*second
        assert second <= original_second
    return dict(n=len(x),gap=gap,R=radius,passes=len(local_word),
                costs=fee,direct_costs=direct_fee,total_tail=total_tail,
                intrinsic_metric=total_metric,local_square=local_square,
                global_square=global_square)


def main():
    projection_checks = 0
    witness = None
    for n in range(1, 9):
        for x in itertools.permutations(range(n)):
            for radius in range(1, n + 1):
                y, evidence = project(x, radius)
                projection_checks += 1
                if witness is None and evidence['tail'] and evidence['numeric_kendall']:
                    witness = dict(x=x, y=y, R=radius, **evidence)
    rng = Random(27102753)
    arbitrary = []
    complete = []
    for n in range(2, 8):
        for x in itertools.permutations(range(n)):
            radius = 1 + rng.randrange(n)
            word = [1 + rng.randrange(n + 2) for _ in range(5)]
            arbitrary.append(verify_word(x, radius, word))
            complete.append(verify_word(x, radius, smooth_word(n, radius), complete=True))
    moment = []
    for n in (17, 33, 64, 129, 256, 513, 1024):
        for trial in range(12):
            x = list(range(n))
            # Include many local swaps and rare distant errors. None is
            # turned into a hard displacement hypothesis on the actual x.
            for _ in range(n // 3):
                i = rng.randrange(n)
                j = min(n - 1, max(0, i + rng.randrange(-5, 6)))
                x[i], x[j] = x[j], x[i]
            if trial % 3 == 0:
                i, j = rng.randrange(n), rng.randrange(n)
                x[i], x[j] = x[j], x[i]
            square = sum((v - i) ** 2 for i, v in enumerate(x))
            radius = max(1, (square + n - 1) // n)
            result = verify_word(x, radius, smooth_word(n, radius), complete=True)
            assert 4 * radius * result['tail'] <= square
            result.update(second_moment_numerator=square,
                          max_actual_displacement=max(abs(v - i) for i, v in enumerate(x)))
            moment.append(result)
    repairs = []
    for n in range(2, 8):
        for x in itertools.permutations(range(n)):
            for radius in range(1, (n + 1) // 2 + 1):
                repairs.append(verify_real_repair(x, radius))
    runner_kernels = []
    for n in range(2, 8):
        for x in itertools.permutations(range(n)):
            for gap in range(1, n+1):
                radius = 1 + ((n + gap) % 3)
                runner_kernels.append(verify_exact_runner_kernel(x, gap, radius))
    result = dict(scope='sharp analytic soft reference plus actual complete W/C/scans',
                  inherited='CB5 soft-reference framework and section307 numeric-label Lipschitz',
                  seed=27102753, projection_checks=projection_checks,
                  arbitrary_word_checks=len(arbitrary), complete_word_checks=len(complete),
                  witness=witness, moment_histories=moment)
    result.update(real_repair_histories=len(repairs),
                  real_repair_exchange_checks=sum(r['exchange_checks'] for r in repairs),
                  real_repair_moves=sum(r['moves'] for r in repairs))
    result.update(exact_runner_kernel_histories=len(runner_kernels),
                  exact_runner_kernel_moves=sum(r['costs'][0] for r in runner_kernels))
    with open('scratch-agent-oct27-global-build-soft-projection-audit.json', 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)
    print(json.dumps(dict(projection_checks=projection_checks,
                         arbitrary_word_checks=len(arbitrary),
                         complete_word_checks=len(complete), moment_histories=len(moment),
                         actual_moves=sum(r['costs'][0] for r in moment),
                         real_repair_histories=len(repairs),
                         real_repair_exchange_checks=sum(r['exchange_checks'] for r in repairs),
                         exact_runner_kernel_histories=len(runner_kernels),
                         soft_not_hard=sum(r['max_actual_displacement'] > 2*r['R'] for r in moment),
                         witness=witness)))


if __name__ == '__main__':
    main()
