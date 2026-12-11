"""Actual dyadic complete folds of Fix(p,R), all true old-parent checks."""
from importlib.util import module_from_spec, spec_from_file_location
from random import Random


def load(name, path):
    spec = spec_from_file_location(name, path)
    out = module_from_spec(spec)
    spec.loader.exec_module(out)
    return out


P = load('full', 'scratch-route-global-positive-radix-window.py')


def word(p, R):
    h = 1
    while h < (p-1)*(R-1):
        h *= 2
    result = []
    while h:
        result.append(h)
        h //= 2
    return result


def run():
    rng = Random(261018171)
    for p in (3, 5, 7, 11, 17, 31, 61):
        for b in (8, 64, 512, 4096, 2**32-1, (2**64-1)//3):
            R = b*p+1
            sources = [[-(R-2)*r for r in range(p)]]
            for _ in range(4):
                a = [0]*p
                for _ in range(p):
                    a[rng.randrange(p)] += b
                # chip differences produce every R-held period-p profile.
                z = [0]
                for r in range(1, p):
                    z.append(z[-1]+b-a[r])
                sources.append([r-p*z[r] for r in range(p)])
            highest = 0
            canonical = None
            for v in sources:
                assert P.held(v, p) and P.held(v, R)
                total = 0
                paid = []
                for h in word(p, R):
                    assert P.held(v, 2*h) and P.held(v, p*h)
                    v, count = P.complete(v, h)
                    assert count <= p*(p-1)//2
                    total += count
                    paid.append(count)
                assert P.held(v, 1)
                highest = max(highest, total/p)
                if canonical is None:
                    canonical = total/p
            print(dict(p=p, b=b, R=R, passes=len(word(p, R)),
                       canonical_per_key=canonical,max_sampled_per_key=highest,
                       per_logR=highest/(R.bit_length())), flush=True)


if __name__ == '__main__':
    run()
