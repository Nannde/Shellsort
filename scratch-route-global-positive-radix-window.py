"""Growing-radix genuine complete passes; output c<=2R, actual fees retained."""
from random import Random
from importlib.util import spec_from_file_location, module_from_spec


def gray(d):
    if d == 1:
        return [0]
    child = gray(d//2)
    return [2*r for r in child]+[2*r+1 for r in child[::-1]]


def build(d, R, radix):
    assert radix >= 2 and not radix & (radix-1)
    assert R % d == 1 % d
    if d == 1:
        return dict(word=[], phases=[])
    assert d % radix == 0
    child = build(d//radix, R, radix)
    word = [radix*g for g in child['word']]
    start = len(word)
    word.extend(R+(r-R) % d for r in gray(d) if r % radix)
    phases = [dict(p, stride=radix*p['stride']) for p in child['phases']]
    phases.append(dict(d=d, R=R, stride=1, start=start, end=len(word)))
    return dict(word=word, phases=phases)


def held(v, g):
    q = len(v)
    return all(v[r] < v[(r+g) % q]+q*((r+g)//q) for r in range(q))


def complete(v, g, charges=None):
    """Exact infinite periodic complete insertion pass, via every inversion.

    A key moves left once per earlier larger key and right once per later
    smaller key. The final target is p+g*(later_smaller-earlier_larger).
    Covariance makes the returned q-vector the literal full sorted output.
    """
    q = len(v)
    offsets = [value-r for r, value in enumerate(v)]
    steps = (max(offsets)-min(offsets))//g+1
    output = [None]*q
    count = 0
    for r, value in enumerate(v):
        alpha = beta = 0
        for k in range(1, steps+1):
            lift, s = divmod(r-k*g, q)
            alpha += v[s]+q*lift > value
            lift, s = divmod(r+k*g, q)
            beta += v[s]+q*lift < value
        count += alpha
        if charges is not None:
            charges[value % q] += alpha
        lift, s = divmod(r+g*(beta-alpha), q)
        assert output[s] is None
        output[s] = value-q*lift
    assert held(output, g)
    return output, count


if __name__ == '__main__':
    spec = spec_from_file_location('banks', 'scratch-route-global-positive-two-bank.py')
    banks = module_from_spec(spec)
    spec.loader.exec_module(banks)
    rng = Random(261018)
    for q, radix in ((16, 2), (16, 4), (64, 2), (64, 4), (64, 8),
                     (256, 2), (256, 4), (256, 16), (1024, 4)):
        compiled = build(q, q+1, radix)
        fees, phases = [], []
        for trial, source in enumerate(banks.samples(q, rng)):
            current, total, row = source, 0, []
            assert held(current, q) and held(current, q+1)
            for p in compiled['phases']:
                before = total
                for g in compiled['word'][p['start']:p['end']]:
                    if held(current, 2*g) and held(current, 3*g):
                        exact, matching_count = banks.matching(current, g)
                    else:
                        exact = None
                    current, paid = complete(current, g)
                    if exact is not None:
                        assert current == exact and paid == matching_count
                    total += paid
                row.append((total-before)/q)
            assert all(held(current, g) for g in range(2*(q+1), 3*q+2))
            fees.append(total/q)
            phases.append(row)
        print(dict(q=q, radix=radix, formal_passes=len(compiled['word']),
                   canonical=fees[0], sampled_max=max(fees),
                   hardest_phases=phases[fees.index(max(fees))]), flush=True)
