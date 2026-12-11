"""One rough core removes a whole even block of a ternary exponent.

New full common words for the original signed/tree 3^d-center classes.
Imports only this task's new mutable implementations, never old audits.
"""
import importlib.util
import json
from random import Random

spec = importlib.util.spec_from_file_location(
    'new_union', 'scratch-agent-oct27-global-build-rough-union.py')
union = importlib.util.module_from_spec(spec)
spec.loader.exec_module(union)
boundary = union.boundary


def chunk_word(k, error=2, block_digits=None):
    base = 0
    while 3 ** base < 16 * (error + 1):
        base += 1
    word = []
    stages = []
    radix = 2
    if block_digits is not None:
        assert block_digits >= 1
        while radix ** block_digits <= k // 2:
            radix += 1
    for j in range(k - 1, -1, -1):
        current = k - j
        stage = []
        chunks = []
        if current >= base:
            target_base = base + (current - base) % 2
            remaining = current - target_base
            block_list = []
            if block_digits is None:
                while remaining:
                    t = 1 << (remaining.bit_length() - 1)
                    block_list.append(t)
                    remaining -= t
            else:
                half = remaining // 2
                place = 1
                while half:
                    digit = half % radix
                    if digit:
                        block_list.append(2 * digit * place)
                    half //= radix
                    place *= radix
                block_list.reverse()
                assert len(block_list) <= block_digits
            for t in block_list:
                assert t >= 2 and t % 2 == 0
                r = (3 ** t + 1) // 2
                g = (1 << j) * r * 3 ** (current - t)
                stage.append(g)
                chunks.append([current, t, r, g])
                current -= t
        radius = 3 ** current + 2 * error + 1
        power = 1
        while power < radius:
            power *= 3
        power //= 3
        cleanup = []
        while power:
            cleanup.append((1 << j) * power)
            power //= 3
        stage += cleanup
        word += stage
        stages.append(dict(j=j, chunks=chunks, final_exponent=current,
                           cleanup=cleanup, word=stage, radix=radix,
                           block_digits=block_digits))
    return word, stages, base


def old_tree_source(k, rng, affine=False, error=2, root=0):
    centers = [3 ** (k - j) for j in range(k)]
    errors = [min(error, (m - 3) // 4) for m in centers]
    if affine:
        coefficients = [rng.choice((-1, 1)) * (m + 2 * rng.randint(-e, e))
                        for m, e in zip(centers, errors)]
        offsets = [root + sum((1 << j) * (coefficients[j] - 1)
                              for j in range(k) if bits >> j & 1)
                   for bits in range(1 << k)]
        d = abs(root) + sum((1 << j) * (m + 2 * e + 1)
                            for j, (m, e) in enumerate(zip(centers, errors)))
        levels = None
    else:
        offsets = [root]
        levels = [offsets]
        for j, (m, e) in enumerate(zip(centers, errors)):
            a = 1 << j
            child = [0] * (2 * a)
            for r in range(a):
                c = rng.choice((-1, 1)) * (m + 2 * rng.randint(-e, e))
                shift = a * ((c - 1) // 2)
                child[r], child[r + a] = offsets[r] - shift, offsets[r] + shift
            offsets = child
            levels.append(offsets)
        d = abs(root) + sum((1 << j) * (m + 2 * e + 1) // 2
                            for j, (m, e) in enumerate(zip(centers, errors)))
    return boundary.inverse_positions(offsets), d, levels


def verify_periodic(lift, word, stages, levels=None):
    state = lift[:]
    count = 0
    for stage in stages:
        for g in stage['word']:
            assert boundary.held(state, 2 * g) and boundary.held(state, 3 * g)
            state = boundary.matching(state, g)
            count += 1
        if levels is not None:
            offsets = levels[stage['j']]
            full = [offsets[i % len(offsets)] for i in range(len(lift))]
            assert state == boundary.inverse_positions(full)
    assert count == len(word)
    assert all(state[i] - i == state[0] for i in range(len(state)))
    return count


def main():
    rng = Random(27102750)
    scalar = 0
    for error in range(5):
        _, _, base = chunk_word(1, error)
        for d in range(base + 2, 39):
            for t in (2, 4, 8, 16, 32):
                if d - t < base:
                    continue
                a, b = 3 ** d, 3 ** (d - t)
                q = ((3 ** t + 1) // 2) * b
                for sign in (-1, 1):
                    for delta in range(-2 * error, 2 * error + 1):
                        c = sign * a + delta
                        assert 3 * q >= abs(c - 1) > q
                        updated = c - sign * 2 * q
                        assert updated == -sign * b + delta
                        scalar += 1
    periodic = []
    finite = []
    for error in (0, 2):
        for k in range(1, 11):
            word, stages, base = chunk_word(k, error)
            for family in ('chunk_SA', 'chunk_TO'):
                lift, d, levels = old_tree_source(
                    k, rng, affine=family == 'chunk_SA', error=error,
                    root=rng.randrange(-7, 8))
                p = verify_periodic(lift, word, stages, levels)
                profile = union.union_staircase(word + [1], 2 * d)
                periodic.append(dict(family=family, error=error, k=k,
                                     passes=p, D=d, compiled_T=profile['passes'],
                                     rough_cores=[r['rough_core'] for r in profile['rough_rows']]))
                if k <= 6:
                    n = 4 * d + 23
                    finite.append(boundary.verify_compiled(lift, word, d, n, family, k))
    # Same original RC/AW lift, with its genuine original top layer paid.
    for k in range(1, 8):
        lift, _, d = boundary.rc(k)
        top = [2 ** j * 3 ** (k - j) for j in range(k)]
        tail, _, _ = chunk_word(k, 0)
        word = top + tail
        finite.append(boundary.verify_compiled(
            lift, word, d, 4 * 3 ** k + 23, 'chunk_RC', k))
    large_profiles = []
    for k in (16, 32, 64, 128, 256):
        word, _, base = chunk_word(k, 2)
        d = 4 * 3 ** (k + 1)
        profile = union.union_staircase(word + [1], 2 * d)
        large_profiles.append(dict(k=k, passes=len(word),
                                   compiled_T=profile['passes'],
                                   rough_core_count=len(profile['rough_rows'])))
    fixed_digit_histories = []
    fixed_digit_profiles = []
    for digits in (1, 2, 3, 4):
        for k in (8, 16, 32, 64, 128):
            word, stages, base = chunk_word(k, 2, block_digits=digits)
            d = 4 * 3 ** (k + 1)
            profile = union.union_staircase(word + [1], 2 * d)
            assert len(profile['rough_rows']) <= 1 + digits * (stages[0]['radix'] - 1)
            fixed_digit_profiles.append(dict(k=k, h=digits, radix=stages[0]['radix'],
                                             passes=len(word), compiled_T=profile['passes'],
                                             rough_core_count=len(profile['rough_rows'])))
        for k in (4, 6, 8):
            word, stages, base = chunk_word(k, 0, block_digits=digits)
            lift, d, levels = old_tree_source(k, rng, error=0)
            verify_periodic(lift, word, stages, levels)
            fixed_digit_histories.append(boundary.verify_compiled(
                lift, word, d, 3 * d + 29, 'fixed_digits_TO_h' + str(digits), k))
    result = dict(scope='chunked complete source-class programs; not all-input upper',
                  seed=27102750, scalar_checks=scalar, periodic=periodic,
                  histories=finite, large_profiles=large_profiles)
    result.update(fixed_digit_profiles=fixed_digit_profiles,
                  fixed_digit_histories=fixed_digit_histories)
    with open('scratch-agent-oct27-global-build-chunked-centers-audit.json', 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)
    print(json.dumps(dict(scalar_checks=scalar, periodic_profiles=len(periodic),
                         finite_histories=len(finite),
                         moves=sum(r['moves'] for r in finite),
                         parent_checks=sum(r['parent_checks'] for r in finite),
                         large_profiles=large_profiles,
                         fixed_digit_histories=len(fixed_digit_histories),
                         fixed_digit_moves=sum(r['moves'] for r in fixed_digit_histories),
                         fixed_digit_profiles=[r for r in fixed_digit_profiles if r['k'] == 128],
                         last_rc=finite[-2:])))


if __name__ == '__main__':
    main()
