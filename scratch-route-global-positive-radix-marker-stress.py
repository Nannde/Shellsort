"""One common actual periodic source through every growing-radix pass."""
from importlib.util import spec_from_file_location, module_from_spec
from random import Random


spec = spec_from_file_location('P', 'scratch-route-global-positive-radix-window.py')
P = module_from_spec(spec)
spec.loader.exec_module(P)


def source(q, trial, rng):
    z = [0]*q
    if trial < 8:
        mass = 1
        while mass < q:
            z[((q-mass) if trial % 2 else mass) ^ (trial//2)] += mass
            mass *= 2
        z[trial//2] += 1
    else:
        support = rng.sample(range(q), rng.randrange(1, min(q, 20)))
        for _ in range(q):
            z[rng.choice(support)] += 1
    z[0] += 1
    a = [0]
    for r in range(1, q):
        a.append(a[-1]+1-z[r])
    chains, start = [], 0
    for r in range(1, q):
        if z[r]:
            chains.append(list(range(start, r)))
            start = r
    chains.append(list(range(start, q)))
    positions, sigma = [0]*len(chains), [0]*q
    for rank in range(q):
        ready = [j for j in range(len(chains)) if positions[j] < len(chains[j])]
        j = rng.choice(ready)
        sigma[chains[j][positions[j]]] = rank
        positions[j] += 1
    v = [sigma[r]-q*a[r] for r in range(q)]
    assert P.held(v, q) and P.held(v, q+1)
    return v


def run(trials=24):
    rng = Random(261018)
    for q, B in ((64, 8), (256, 4), (256, 16), (512, 8), (1024, 32)):
        compiled = P.build(q, q+1, B)
        best = None
        largest_marker = 0
        for trial in range(trials):
            v, total, marker = source(q, trial, rng), 0, [0]*q
            phase_rows = []
            for phase in compiled['phases']:
                local = [0]*q
                for g in compiled['word'][phase['start']:phase['end']]:
                    v, paid = P.complete(v, g, local)
                    total += paid
                marker = [x+y for x, y in zip(marker, local)]
                phase_rows.append(dict(d=phase['d'], density=sum(local)/q,
                                       max_actual_key=max(local)))
            assert sum(marker) == total
            largest_marker = max(largest_marker, max(marker))
            row = dict(trial=trial, density=total/q, phases=phase_rows)
            if best is None or row['density'] > best['density']:
                best = row
        print(dict(q=q, B=B, trials=trials, wholeword_max=best,
                   largest_actual_key_over_sources=largest_marker), flush=True)


if __name__ == '__main__':
    import sys
    run(int(sys.argv[1]) if len(sys.argv)>1 else 24)
