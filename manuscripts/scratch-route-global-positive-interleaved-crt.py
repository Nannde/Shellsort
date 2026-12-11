"""Same-history interleaved odd CRT folds; no cheap common-layer claim."""
from importlib.util import module_from_spec, spec_from_file_location
from random import Random


def load(name, path):
    spec = spec_from_file_location(name, path)
    out = module_from_spec(spec)
    spec.loader.exec_module(out)
    return out


P = load('passes', 'scratch-route-global-positive-radix-window.py')


def build(primes, reverse=False):
    q = 1
    for p in primes:
        assert p % 2
        q *= p
    H = 1
    while H < max(primes)*(q+1):
        H *= 2
    result, levels = [], []
    while H:
        start = len(result)
        for p in sorted(primes, reverse=reverse):
            result.append((q//p)*H)
        levels.append((H, start, len(result)))
        H //= 2
    return q, result, levels


def run():
    rng = Random(261018933)
    for primes in ((3, 5), (3, 5, 7), (3, 5, 7, 11)):
        for reverse in (False, True):
            q, word, levels = build(primes, reverse)
            R = q+1
            highest, row = 0, []
            for trial in range(5):
                if trial == 0:
                    v = [-(q-1)*r for r in range(q)]
                else:
                    z = [0]*q
                    support = rng.sample(range(q), 3+trial)
                    for _ in range(q):
                        z[rng.choice(support)] += 1
                    a = [0]
                    for r in range(1, q):
                        a.append(a[-1]+1-z[r])
                    v = [r-q*a[r] for r in range(q)]
                assert P.held(v, q) and P.held(v, R)
                total, fees = 0, []
                for H, start, end in levels:
                    before = total
                    for g, p in zip(word[start:end], sorted(primes, reverse=reverse)):
                        assert P.held(v, 2*g) and P.held(v, p*g)
                        if P.held(v, g):
                            count = 0
                        else:
                            v, count = P.complete(v, g)
                        assert count <= q*(p-1)//2
                        total += count
                    fees.append((total-before)/q)
                assert all(P.held(v, q//p) for p in primes)
                if total/q > highest:
                    highest, row = total/q, fees
            print(dict(q=q, primes=primes, reverse=reverse, passes=len(word),
                       max_sampled_per_key=highest, hardest_layers=row), flush=True)


if __name__ == '__main__':
    run()
