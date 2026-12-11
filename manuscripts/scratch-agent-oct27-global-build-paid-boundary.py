"""New application of existing sections 345/348 to complete rough words.

Standalone literal insertion, exact inversions, and independent periodic
matching implementation. Does not import or rerun a registered verifier.
Writes only its own new JSON. Source-family upper, not arbitrary-input upper.
"""
import argparse
import json
from random import Random


def inv(a):
    ranks = {v: i + 1 for i, v in enumerate(sorted(a))}
    bit = [0] * (len(a) + 1)
    result = seen = 0
    for v in a:
        r = ranks[v]
        t, less = r, 0
        while t:
            less += bit[t]
            t -= t & -t
        result += seen - less
        t = r
        while t < len(bit):
            bit[t] += 1
            t += t & -t
        seen += 1
    return result


def at(lift, i):
    q = len(lift)
    return lift[i % q] + q * (i // q)


def held(lift, h):
    return all(at(lift, i) < at(lift, i + h) for i in range(len(lift)))


def matching(lift, h):
    assert held(lift, 2 * h) and held(lift, 3 * h)
    out = lift[:]
    for i in range(len(lift)):
        a, b, c = at(lift, i - h), lift[i], at(lift, i + h)
        assert not (a > b > c)
        if b > c:
            out[i] = c
        elif a > b:
            out[i] = a
    assert held(out, h)
    return out


def literal(a, h, core):
    w = c = wa = we = 0
    for root in range(h, len(a)):
        i = root
        while i >= h:
            c += 1
            if a[i - h] <= a[i]:
                break
            if core(a[i - h]) and core(a[i]):
                wa += 1
            else:
                we += 1
            a[i - h], a[i] = a[i], a[i - h]
            w += 1
            i -= h
    return w, c, max(0, len(a) - h), wa, we


def inverse_positions(offsets):
    q = len(offsets)
    lift = [None] * q
    for m, d in enumerate(offsets):
        position = m + d
        r = position % q
        assert lift[r] is None
        lift[r] = m + r - position
    return lift


def rc(k):
    q = 1 << k
    weights = [2 ** j * 3 ** (k - j) for j in range(k)]
    lift = [None] * q
    for bits in range(q):
        w = sum(g for j, g in enumerate(weights) if bits >> j & 1)
        r = w % q
        assert lift[r] is None
        lift[r] = r - w + q - 1 - bits
    word = weights[:]
    for j in range(k - 1, -1, -1):
        d = k - j
        word.append((1 << j) * ((3 ** d + (-1) ** d) // 2))
        if d % 2 == 0:
            word.append(1 << j)
    return lift, word, 3 ** (k + 1)


def common_word(centers, errors):
    word = []
    for j in range(len(centers) - 1, -1, -1):
        q = (centers[j] + 1) // 2
        if q % 2 == 0:
            q += 1
        radius = 2 * errors[j] + 4
        power = 1
        while power < radius:
            power *= 3
        word.append((1 << j) * q)
        power //= 3
        while power:
            word.append((1 << j) * power)
            power //= 3
    return word


def tree(k, trial, rng, affine=False):
    centers = [3 ** (k - j) for j in range(k)]
    errors = [min(2, (m - 3) // 4) for m in centers]
    if affine:
        cs = [rng.choice((-1, 1)) * (m + 2 * rng.randint(-e, e))
              for m, e in zip(centers, errors)]
        translation = rng.randrange(-10, 11)
        offsets = [translation + sum((1 << j) * (cs[j] - 1)
                                     for j in range(k) if m >> j & 1)
                   for m in range(1 << k)]
        bound = 10 + sum((1 << j) * (m + 2 * e + 1)
                         for j, (m, e) in enumerate(zip(centers, errors)))
    else:
        offsets = [rng.randrange(-10, 11)]
        for j, (m, e) in enumerate(zip(centers, errors)):
            a = 1 << j
            next_offsets = [0] * (2 * a)
            for r in range(a):
                c = rng.choice((-1, 1)) * (m + 2 * rng.randint(-e, e))
                d = a * ((c - 1) // 2)
                next_offsets[r] = offsets[r] - d
                next_offsets[r + a] = offsets[r] + d
            offsets = next_offsets
        bound = 10 + sum((1 << j) * (m + 2 * e + 1) // 2
                         for j, (m, e) in enumerate(zip(centers, errors)))
    return inverse_positions(offsets), common_word(centers, errors), bound


def verify(lift, word, d, n, family, k):
    assert max(abs(v - i) for i, v in enumerate(lift)) <= d
    a = [at(lift, i) for i in range(n)]
    initial = a[:]
    core = lambda v: d <= v < n - d
    initial_reserve = inv(a) - inv([v for v in a if core(v)])
    assert initial_reserve <= 2 * (min(n, 2 * d) * (min(n, 2 * d) - 1) // 2)
    w = c = scans = wa = we = core_checks = 0
    periodic = lift[:]
    for h in word:
        # §345 permits permanent numeric-key agreement before each pass.
        for i, v in enumerate(a):
            if core(v):
                assert at(periodic, i) == v
                core_checks += 1
        predicted = sum(core(v) and core(at(periodic, i + h))
                        and v > at(periodic, i + h) for i, v in enumerate(a))
        periodic = matching(periodic, h)
        dw, dc, ds, dwa, dwe = literal(a, h, core)
        assert dwa == predicted <= max(0, n - 2 * d) // 2
        w += dw; c += dc; scans += ds; wa += dwa; we += dwe
        reserve = inv(a) - inv([v for v in a if core(v)])
        assert we + reserve <= initial_reserve
    assert all(periodic[i] - i == periodic[0] for i in range(len(periodic)))
    dw, dc, ds, dwa, dwe = literal(a, 1, core)
    assert dwa == 0
    w += dw; c += dc; scans += ds; wa += dwa; we += dwe
    assert a == sorted(initial)
    assert we <= initial_reserve
    p = len(word)
    core_bound = p * (max(0, n - 2 * d) // 2)
    new_bound = core_bound + initial_reserve
    uniform_bound = core_bound + 4 * d * d - 2 * d
    old_bound = n * p // 2 + 8 * d * d * (p + 1) ** 2
    assert w <= new_bound <= uniform_bound
    assert c <= w + scans
    assert scans == sum(max(0, n - h) for h in word + [1])
    return dict(family=family, k=k, n=n, D=d, passes=p + 1,
                moves=w, comparisons=c, scans=scans, core_moves=wa,
                boundary_moves=we, initial_boundary_reserve=initial_reserve,
                cleanup_moves=dw, core_position_checks=core_checks,
                new_reserve_bound=new_bound, new_uniform_bound=uniform_bound,
                old_uniform_bound=old_bound)


def compile_modules(word, cutoff):
    seen = set()
    modules = []
    for target in word + [1]:
        module = []
        def acquire(h):
            if h >= cutoff or h in seen:
                return
            acquire(2 * h)
            acquire(3 * h)
            seen.add(h)
            module.append(h)
        acquire(target)
        modules.append(module)
    return modules


def verify_compiled(lift, word, d, n, family, k):
    a = [at(lift, i) for i in range(n)]
    direct = a[:]
    initial = a[:]
    core = lambda v: d <= v < n - d
    boundary_keys = sum(not core(v) for v in a)
    assert boundary_keys == min(n, 2 * d)
    initial_reserve = inv(a) - inv([v for v in a if core(v)])
    periodic = lift[:]
    modules = compile_modules(word, min(n, 2 * d))
    w = c = scans = wa = we = helper_moves = parent_checks = 0
    direct_w = 0
    for target, module in zip(word + [1], modules):
        # The current infinite reference already holds every nontrivial
        # multiple of target. The last target is 1 on its sorted endpoint.
        assert held(periodic, 2 * target) and held(periodic, 3 * target)
        for h in module:
            assert all(a[i] < a[i + 2 * h] for i in range(max(0, n - 2 * h)))
            assert all(a[i] < a[i + 3 * h] for i in range(max(0, n - 3 * h)))
            parent_checks += 2
            is_helper = h != target
            if is_helper:
                assert held(periodic, h)
            before = a[:]
            dw, dc, ds, dwa, dwe = literal(a, h, core)
            # Literal matching, not simply inferred from finite diagnostics.
            assert dw == sum(before[i] > before[i + h] for i in range(n - h))
            assert dwe <= boundary_keys
            if is_helper:
                assert dwa == 0
                helper_moves += dw
            w += dw; c += dc; scans += ds; wa += dwa; we += dwe
            assert we + inv(a) - inv([v for v in a if core(v)]) <= initial_reserve
        direct_w += literal(direct, target, core)[0]
        assert a == direct
        periodic = matching(periodic, target)
        for i, v in enumerate(a):
            if core(v):
                assert at(periodic, i) == v
    assert a == sorted(initial)
    t = sum(map(len, modules))
    core_bound = len(word) * (max(0, n - 2 * d) // 2)
    boundary_bound = min(initial_reserve, boundary_keys * t)
    assert w <= core_bound + boundary_bound
    assert w <= direct_w
    assert c <= w + scans
    return dict(family=family, k=k, n=n, D=d, original_passes=len(word) + 1,
                compiled_passes=t, moves=w, comparisons=c, scans=scans,
                core_moves=wa, boundary_moves=we, helper_moves=helper_moves,
                initial_boundary_reserve=initial_reserve,
                compiled_uniform_bound=core_bound + boundary_keys * t,
                compiled_reserve_bound=core_bound + boundary_bound,
                direct_moves=direct_w, parent_checks=parent_checks)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-rc', type=int, default=4)
    args = ap.parse_args()
    rng = Random(27102748)
    rows = []
    for k in range(1, args.max_rc + 1):
        lift, word, d = rc(k)
        # A substantially smaller whole-array regime than old RC3:
        # 4D² <= Nk, so the one-time boundary price is <= Nk.
        n = (4 * d * d + k - 1) // k
        rows.append(verify(lift, word, d, n, 'RC', k))
    for family in ('SA', 'TO'):
        for k in range(1, 7):
            for trial in range(3):
                lift, word, d = tree(k, trial, rng, affine=family == 'SA')
                # Include empty, overlapping, and sizeable permanent cores.
                n = (d // 2, 2 * d + 3, 8 * d + 137)[trial]
                rows.append(verify(lift, word, d, n, family, k))
    compiled = []
    for k in range(1, 8):
        lift, word, d = rc(k)
        compiled.append(verify_compiled(lift, word, d, 4 * 3 ** k + 7, 'RC', k))
    for family in ('SA', 'TO'):
        for k in range(1, 6):
            lift, word, d = tree(k, 0, rng, affine=family == 'SA')
            compiled.append(verify_compiled(lift, word, d, 5 * d + 17, family, k))
    result = dict(scope='complete RC/SA/TO source-family histories; not all inputs',
                  inherited='sections 345 and 348; new application only',
                  seed=27102748, rows=rows, compiled=compiled)
    path = 'scratch-agent-oct27-global-build-paid-boundary-audit.json'
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)
    print(json.dumps(dict(histories=len(rows), moves=sum(r['moves'] for r in rows),
                         core_position_checks=sum(r['core_position_checks'] for r in rows),
                         compiled_histories=len(compiled),
                         compiled_moves=sum(r['moves'] for r in compiled),
                         compiled_parent_checks=sum(r['parent_checks'] for r in compiled),
                         compiled_rc=[r for r in compiled if r['family'] == 'RC'],
                         rc=[r for r in rows if r['family'] == 'RC'])))


if __name__ == '__main__':
    main()
