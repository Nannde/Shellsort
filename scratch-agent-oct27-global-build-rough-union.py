"""Exact rough-core parent union and a smooth shared-center construction.

Reads only this task's new mutable literal driver as a library. It never
runs a registered verifier or overwrites the preceding task's audit.
"""
import importlib.util
import itertools
import json
from random import Random

spec = importlib.util.spec_from_file_location(
    'new_boundary', 'scratch-agent-oct27-global-build-paid-boundary.py')
boundary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(boundary)


def rough(g):
    a = b = 0
    while g % 2 == 0:
        a += 1
        g //= 2
    while g % 3 == 0:
        b += 1
        g //= 3
    return g, a, b


def union_staircase(targets, cutoff):
    grouped = {}
    for g in targets:
        if g < cutoff:
            r, a, b = rough(g)
            grouped.setdefault(r, set()).add((a, b))
    rows = []
    count = gap_sum = 0
    for r, starts in sorted(grouped.items()):
        antichain = []
        best_b = None
        for a, b in sorted(starts):
            if best_b is None or b < best_b:
                antichain.append((a, b))
                best_b = b
        # Increasing a and strictly decreasing b are precisely the minimal
        # coordinatewise generators of the upward exponent ideal.
        row_count = row_sum = 0
        columns = []
        for a in range(((cutoff - 1) // r).bit_length()):
            bs = [b for a0, b in antichain if a0 <= a]
            if not bs:
                continue
            lower = min(bs)
            remaining = (cutoff - 1) // (r * (1 << a))
            power = 1
            upper = -1
            while power <= remaining:
                upper += 1
                power *= 3
            amount = max(0, upper - lower + 1)
            if amount:
                contribution = r * (1 << a) * (3 ** (upper + 1) - 3 ** lower) // 2
                row_count += amount
                row_sum += contribution
                columns.append([a, lower, upper])
        count += row_count
        gap_sum += row_sum
        rows.append(dict(rough_core=r, antichain=antichain, columns=columns,
                         passes=row_count, gap_sum=row_sum))
    return dict(passes=count, gap_sum=gap_sum, rough_rows=rows)


def smooth_tree(k, rng, affine=False, radius=2, root=0):
    centers = [2 * 3 ** (k - j) - 1 for j in range(k)]
    errors = [min(radius, (m - 3) // 4) for m in centers]
    if affine:
        coefficients = [rng.choice((-1, 1)) * (m + 2 * rng.randint(-e, e))
                        for m, e in zip(centers, errors)]
        offsets = [root + sum((1 << j) * (coefficients[j] - 1)
                              for j in range(k) if bits >> j & 1)
                   for bits in range(1 << k)]
        d = abs(root) + sum((1 << j) * (m + 2 * e + 1)
                            for j, (m, e) in enumerate(zip(centers, errors)))
    else:
        offsets = [root]
        for j, (m, e) in enumerate(zip(centers, errors)):
            a = 1 << j
            child = [0] * (2 * a)
            for r in range(a):
                c = rng.choice((-1, 1)) * (m + 2 * rng.randint(-e, e))
                shift = a * ((c - 1) // 2)
                child[r], child[r + a] = offsets[r] - shift, offsets[r] + shift
            offsets = child
        d = abs(root) + sum((1 << j) * (m + 2 * e + 1) // 2
                            for j, (m, e) in enumerate(zip(centers, errors)))
    lift = boundary.inverse_positions(offsets)
    word = boundary.common_word(centers, errors)
    assert all(rough(g)[0] == 1 for g in word)
    return lift, word, d, centers, errors


def explicit_smooth(cutoff):
    result = set()
    power2 = 1
    while power2 < cutoff:
        value = power2
        while value < cutoff:
            result.add(value)
            value *= 3
        power2 *= 2
    return result


def ratio_count(numerator, denominator=1):
    # Strict 2^a3^b * denominator < numerator, over exact integers.
    return len(explicit_smooth((numerator - 1) // denominator + 1))


def rc_formula(k, cutoff):
    return ratio_count(cutoff) + sum(
        ratio_count(cutoff, (1 << (k - d)) * ((3 ** d + (-1) ** d) // 2))
        for d in range(2, k + 1))


def old_sa_formula(k, cutoff):
    result = ratio_count(cutoff)
    for s in range(1, k // 2 + 1):
        r = (3 ** (2 * s) + 1) // 2
        assert rough(r)[0] == r
        if 2 * s < k:
            base = (1 << (k - 2 * s - 1)) * r
            result += ratio_count(cutoff, base) - int(base < cutoff)
        else:
            result += ratio_count(cutoff, r)
    return result


def main():
    checks = 0
    for length in range(4):
        for word in itertools.product(range(1, 8), repeat=length):
            for cutoff in (2, 3, 5, 11, 19, 37, 64, 97):
                targets = list(word) + [1]
                formula = union_staircase(targets, cutoff)
                modules = boundary.compile_modules(list(word), cutoff)
                actual = [h for module in modules for h in module]
                expected = {g * s for g in targets for s in explicit_smooth(cutoff)
                            if g * s < cutoff}
                assert len(actual) == len(set(actual)) == formula['passes']
                assert set(actual) == expected
                assert sum(actual) == formula['gap_sum']
                checks += 1
    profiles = []
    for k in range(1, 65):
        _, rc_word, rc_d = boundary.rc(k) if k < 14 else (None, None, None)
        if rc_word is None:
            rc_word = [2 ** j * 3 ** (k - j) for j in range(k)]
            for j in range(k - 1, -1, -1):
                d = k - j
                rc_word.append(2 ** j * ((3 ** d + (-1) ** d) // 2))
                if d % 2 == 0:
                    rc_word.append(1 << j)
            rc_d = 3 ** (k + 1)
        rc_profile = union_staircase(rc_word + [1], 2 * rc_d)
        assert rc_profile['passes'] == rc_formula(k, 2 * rc_d)
        assert len(rc_profile['rough_rows']) == k
        old_centers = [3 ** (k - j) for j in range(k)]
        old_errors = [min(2, (m - 3) // 4) for m in old_centers]
        old_word = boundary.common_word(old_centers, old_errors)
        old_d = sum((1 << j) * (m + 2 * e + 1) // 2
                    for j, (m, e) in enumerate(zip(old_centers, old_errors)))
        old_profile = union_staircase(old_word + [1], 2 * old_d)
        assert old_profile['passes'] == old_sa_formula(k, 2 * old_d)
        assert len(old_profile['rough_rows']) == k // 2 + 1
        # Shared-center targets do not need a huge actual tree to construct
        # their exact all-N word or its resource certificate.
        centers = [2 * 3 ** (k - j) - 1 for j in range(k)]
        errors = [min(2, (m - 3) // 4) for m in centers]
        word = boundary.common_word(centers, errors)
        d = sum((1 << j) * (m + 2 * e + 1) // 2
                for j, (m, e) in enumerate(zip(centers, errors)))
        new_profile = union_staircase(word + [1], 2 * d)
        assert len(new_profile['rough_rows']) == 1
        assert new_profile['rough_rows'][0]['rough_core'] == 1
        assert new_profile['passes'] == len(explicit_smooth(2 * d))
        profiles.append(dict(k=k, RC=rc_profile, shared_center=new_profile,
                             old_SA_TO=old_profile,
                             shared_D=d, shared_original_passes=len(word)))
    rng = Random(27102749)
    histories = []
    for family in ('shared_SA', 'shared_TO'):
        for k in range(1, 7):
            for trial in range(2):
                root = rng.randrange(-10, 11)
                lift, word, d, centers, errors = smooth_tree(
                    k, rng, affine=family == 'shared_SA', root=root)
                n = 4 * d + 17 if trial == 0 else 2 * d + 3
                actual = boundary.verify_compiled(lift, word, d, n, family, k)
                formula = union_staircase(word + [1], min(n, 2 * d))
                assert actual['compiled_passes'] == formula['passes']
                assert actual['scans'] == n * formula['passes'] - formula['gap_sum']
                actual.update(centers=centers, errors=errors, root=root)
                histories.append(actual)
    result = dict(scope='exact parent-union arithmetic and shared-center source classes',
                  inherited='BM compiler and SA/TO scalar normalization; not all-input upper',
                  union_checks=checks, seed=27102749, profiles=profiles, histories=histories)
    with open('scratch-agent-oct27-global-build-rough-union-audit.json', 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)
    print(json.dumps(dict(union_checks=checks, profiles=len(profiles),
                         histories=len(histories),
                         moves=sum(h['moves'] for h in histories),
                         parent_checks=sum(h['parent_checks'] for h in histories),
                         scale_rows=[dict(k=p['k'], rc_T=p['RC']['passes'],
                                          rc_rough=len(p['RC']['rough_rows']),
                                          old_sa_T=p['old_SA_TO']['passes'],
                                          shared_T=p['shared_center']['passes'])
                                     for p in profiles if p['k'] in (4,8,16,32,64)],
                         last_histories=histories[-2:])))


if __name__ == '__main__':
    main()
