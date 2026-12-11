"""Common fixed program for independent unknown ternary exponent trees."""
import importlib.util
import json
from random import Random

spec = importlib.util.spec_from_file_location(
    'new_chunks', 'scratch-agent-oct27-global-build-chunked-centers.py')
chunks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chunks)
boundary, union = chunks.boundary, chunks.union


def exponent_word(k, error, digits):
    base = 0
    while 3 ** base < 16 * (error + 1):
        base += 1
    radix = 2
    while radix ** digits <= k // 2:
        radix += 1
    word = []
    stages = []
    cleanup_constant = 0
    for j in range(k - 1, -1, -1):
        maximum = k - j
        stage = []
        for exponent in range(maximum, base + 1, -1):
            bottom = base + (exponent - base) % 2
            half = (exponent - bottom) // 2
            place = 1
            value = half
            while value >= radix:
                value //= radix
                place *= radix
            t = 2 * value * place
            assert 2 <= t <= exponent - base and t % 2 == 0
            stage.append((1 << j) * ((3 ** t + 1) // 2) * 3 ** (exponent - t))
        radius = 3 ** min(maximum, base + 1) + 2 * error + 1
        power = 1
        while power < radius:
            power *= 3
        power //= 3
        cleanup = []
        while power:
            cleanup.append((1 << j) * power)
            power //= 3
        cleanup_constant = max(cleanup_constant, len(cleanup))
        stage += cleanup
        stages.append(dict(j=j, word=stage, cleanup=cleanup))
        word += stage
    return word, stages, dict(base=base, radix=radix,
                              participation_bound=k * (digits + cleanup_constant))


def random_exponent_tree(k, error, rng):
    root = rng.randrange(-5, 6)
    offsets = [root]
    levels = [offsets]
    exponents = []
    for j in range(k):
        a = 1 << j
        child = [0] * (2 * a)
        ds = []
        for r in range(a):
            d = rng.randrange(k - j + 1)
            ds.append(d)
            c = rng.choice((-1, 1)) * 3 ** d + 2 * rng.randint(-error, error)
            shift = a * ((c - 1) // 2)
            child[r], child[r + a] = offsets[r] - shift, offsets[r] + shift
        offsets = child
        levels.append(offsets)
        exponents.append(ds)
    bound = abs(root) + sum((1 << j) * (3 ** (k - j) + 2 * error + 1) // 2
                            for j in range(k))
    return boundary.inverse_positions(offsets), bound, levels, exponents


def verify_participation(lift, stages, levels, cap):
    state = lift[:]
    counts = [0] * len(lift)
    stage_counts = []
    for stage in stages:
        before_counts = counts[:]
        for g in stage['word']:
            out = boundary.matching(state, g)
            for i, old in enumerate(state):
                if out[i] != old:
                    counts[old % len(lift)] += 1
            state = out
        offsets = levels[stage['j']]
        expected = [offsets[i % len(offsets)] for i in range(len(lift))]
        assert state == boundary.inverse_positions(expected)
        stage_counts.append(max(a - b for a, b in zip(counts, before_counts)))
    assert max(counts) <= cap
    assert all(state[i] - i == state[0] for i in range(len(state)))
    return max(counts), stage_counts


def main():
    rng = Random(27102751)
    periodic = []
    finite = []
    for error in (0, 2):
        for digits in (1, 2, 3):
            for k in range(1, 10):
                lift, d, levels, exponents = random_exponent_tree(k, error, rng)
                word, stages, resources = exponent_word(k, error, digits)
                max_visits, stage_counts = verify_participation(
                    lift, stages, levels, resources['participation_bound'])
                profile = union.union_staircase(word + [1], 2 * d)
                assert len(profile['rough_rows']) <= 1 + digits * (resources['radix'] - 1)
                periodic.append(dict(error=error, digits=digits, k=k, D=d,
                                     formal_passes=len(word), compiled_T=profile['passes'],
                                     max_key_participation=max_visits,
                                     participation_bound=resources['participation_bound'],
                                     stage_participation=stage_counts))
                if k <= 6 and digits == 2:
                    n = 4 * d + 19
                    actual = boundary.verify_compiled(lift, word, d, n, 'unknown_exponents', k)
                    core_bound = (max(0, n - 2 * d) * resources['participation_bound']) // 2
                    assert actual['core_moves'] <= core_bound
                    bound = core_bound + min(actual['initial_boundary_reserve'],
                                             min(n, 2 * d) * actual['compiled_passes'])
                    assert actual['moves'] <= bound
                    actual.update(max_key_participation=max_visits,
                                  participation_bound=resources['participation_bound'],
                                  participation_move_bound=bound, exponents=exponents)
                    finite.append(actual)
    result = dict(scope='independent unknown-exponent signed/error tree source class',
                  limitation='no all-input rank-profile acquisition bound',
                  seed=27102751, periodic=periodic, histories=finite)
    with open('scratch-agent-oct27-global-build-unknown-exponents-audit.json', 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)
    print(json.dumps(dict(periodic_profiles=len(periodic), finite_histories=len(finite),
                         moves=sum(r['moves'] for r in finite),
                         max_k_profiles=[p for p in periodic if p['k'] == 9],
                         last=finite[-1])))


if __name__ == '__main__':
    main()
