"""Literal ordinary histories plus independent numerical-semigroup checks."""
from importlib.util import spec_from_file_location, module_from_spec
from random import Random


def load(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


B = load('banks', 'scratch-route-global-positive-two-bank.py')
I = load('independent', 'scratch-route-global-positive-sparse-paid-check.py')


def run():
    rng = Random(261018)
    stats = dict(semigroups=0, actual_acquisitions=0, histories=0,
                 ordinary_banks=0, ordinary_passes=0, ordinary_moves=0)
    for J in range(2, 8):
        q = 2**J
        for b in (1, 2, 4):
            R = b*q+1
            compiled = B.build(q, R)
            coins, w = [q, R], I.apery(q, [q, R])
            for g in compiled['word']:
                assert g < w[g % q]
                assert all(z*g >= w[z*g % q] for z in (2, 3))
                coins.append(g)
                w = I.apery(q, coins)
                stats['actual_acquisitions'] += 1
            assert w == compiled['apery']
            assert compiled['conductor'] == 2*R-3
            assert len(compiled['word']) == 3*q//2-2*J-1
            for n in range(6*R+q):
                expected = n % q == 0 or (n % 2 and n >= R) or (not n % 2 and n >= 2*R)
                assert (n >= w[n % q]) == bool(expected)
            stats['semigroups'] += 1
        if J > 6:
            continue
        compiled = B.build(q, q+1)
        for trial in range(3):
            x = I.entry(q, 4*q*q+7, rng)
            assert I.held(x, q) and I.held(x, q+1)
            for phase in compiled['phases']:
                for start, end in ((phase['start'], phase['middle']),
                                   (phase['middle'], phase['end'])):
                    gaps = compiled['word'][start:end]
                    left, right = set(), set()
                    initial = x[:]
                    for g in gaps:
                        for p in range(max(0, len(x)-g)):
                            if x[p] > x[p+g]:
                                left.add(p)
                                right.add(p+g)
                    assert not left & right
                    for g in gaps:
                        assert I.held(x, 2*g) and I.held(x, 3*g)
                        mask = [(p, p+g) for p in range(max(0, len(x)-g)) if x[p] > x[p+g]]
                        assert all(p in left and r in right for p, r in mask)
                        paid = I.insertion(x, g)
                        assert paid == len(mask)
                        stats['ordinary_moves'] += paid
                        stats['ordinary_passes'] += 1
                    assert all(x[p] <= initial[p] for p in left)
                    assert all(x[p] >= initial[p] for p in right)
                    stats['ordinary_banks'] += 1
            assert all(I.held(x, g) for g in range(compiled['conductor'],
                                                   compiled['conductor']+q))
            stats['histories'] += 1
    print(stats)


if __name__ == '__main__':
    run()
