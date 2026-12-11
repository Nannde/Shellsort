"""Actual ordinary long-chain swaps, exact footrule ledger, independent coins."""
from importlib.util import spec_from_file_location, module_from_spec
from random import Random


def load(name, path):
    spec = spec_from_file_location(name, path)
    out = module_from_spec(spec)
    spec.loader.exec_module(out)
    return out


P = load('radix', 'scratch-route-global-positive-radix-window.py')
I = load('independent', 'scratch-route-global-positive-sparse-paid-check.py')


def footrule(x):
    return sum(abs(a-i) for i, a in enumerate(x))


def pass_swaps(x, g):
    count = central = zero = drop = 0
    for i in range(g, len(x)):
        j = i
        while j >= g and x[j-g] > x[j]:
            left, right = j-g, j
            A, B = x[left], x[right]
            overlap = max(0, min(right, A)-max(left, B))
            actual = abs(A-left)+abs(B-right)-abs(B-left)-abs(A-right)
            assert actual == 2*overlap
            count += 1
            central += 4*overlap >= g
            zero += overlap == 0
            drop += actual
            x[left], x[right] = B, A
            j -= g
    return count, central, zero, drop


def run():
    rng = Random(261018)
    stats = dict(semigroups=0, histories=0, phases=0, ordinary_passes=0,
                 ordinary_moves=0, central_moves=0, zero_footrule_moves=0,
                 protected_periodic_passes=0)
    for q, B in ((16, 2), (16, 4), (64, 2), (64, 4), (64, 8)):
        R = q+1
        compiled = P.build(q, R, B)
        assert len(compiled['word']) == q-1
        w = I.apery(q, [q, R]+compiled['word'])
        for n in range(8*R):
            expected = n % q == 0 or (n >= R and n % B) or (n >= 2*R and not n % B)
            assert (n >= w[n % q]) == bool(expected)
        stats['semigroups'] += 1
        if q <= 16:
            v = [-(q-1)*r for r in range(q)]
            for g in compiled['word']:
                offsets = [a-r for r, a in enumerate(v)]
                spread = max(offsets)-min(offsets)
                padding = 4*(spread+g+q)
                protected = [v[p % q]+q*(p//q) for p in range(-padding, padding)]
                I.insertion(protected, g)
                actual, _ = P.complete(v, g)
                assert protected[padding:padding+q] == actual
                v = actual
                stats['protected_periodic_passes'] += 1
        size = 4*q*q+7
        sources = [I.entry(q, size, rng) for _ in range(2)]
        raw = [-(q-1)*(i % q)+q*(i//q) for i in range(size)]
        ranks = {a: i for i, a in enumerate(sorted(raw))}
        sources.append([ranks[a] for a in raw])
        for x in sources:
            assert I.held(x, q) and I.held(x, R)
            for phase in compiled['phases']:
                initial_F = footrule(x)
                capacity = 3*phase['stride']*B*R
                assert max(abs(a-i) for i, a in enumerate(x)) < capacity
                total_drop = central = 0
                for g in compiled['word'][phase['start']:phase['end']]:
                    paid, middle, zero, drop = pass_swaps(x, g)
                    total_drop += drop
                    central += middle
                    stats['ordinary_moves'] += paid
                    stats['central_moves'] += middle
                    stats['zero_footrule_moves'] += zero
                    stats['ordinary_passes'] += 1
                assert initial_F-footrule(x) == total_drop
                assert central*phase['stride']*R <= 2*initial_F
                stats['phases'] += 1
            assert all(I.held(x, g) for g in range(2*R, 2*R+q))
            stats['histories'] += 1
    print(stats)


if __name__ == '__main__':
    run()
