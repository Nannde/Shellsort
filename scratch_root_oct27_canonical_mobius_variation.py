"""Exact interval-poset Mobius audit for canonical dyadic selection."""
import json


def canonical(b, a):
    length = a - b + 1
    if length == 1:
        return (b, a)
    k = max(0, length.bit_length() - 2)
    step = 1 << k
    start = ((b + step - 1) // step) * step
    assert start + step - 1 <= a
    return start, start + step - 1


def audit(n):
    intervals = [(b, a) for b in range(n) for a in range(b, n)]
    dyadic = []
    for k in range(n.bit_length()):
        step = 1 << k
        for start in range(0, n, step):
            if start + step <= n:
                dyadic.append((start, start + step - 1))
    max_l1 = 0
    max_atom = None
    max_nonzero = 0
    reconstruction = 0
    rows = []
    for atom in dyadic:
        coeff = {}
        for I in sorted(intervals, key=lambda z: (z[1] - z[0], z[0])):
            target = int(canonical(*I) == atom)
            sub = sum(v for E, v in coeff.items()
                      if I[0] <= E[0] and E[1] <= I[1] and E != I)
            coeff[I] = target - sub
        l1 = sum(abs(v) for v in coeff.values())
        nz = sum(v != 0 for v in coeff.values())
        max_l1 = max(max_l1, l1)
        max_nonzero = max(max_nonzero, nz)
        if l1 == max_l1:
            max_atom = atom
        for I in intervals:
            got = sum(v for E, v in coeff.items()
                      if I[0] <= E[0] and E[1] <= I[1])
            assert got == int(canonical(*I) == atom)
            reconstruction += 1
        if n <= 16:
            rows.append(dict(atom=atom, l1=l1, nonzero=nz))
    return dict(n=n, dyadic_atoms=len(dyadic), intervals=len(intervals),
                max_l1=max_l1, max_atom=max_atom,
                max_nonzero=max_nonzero, reconstruction_checks=reconstruction,
                rows=rows)


def main():
    results = [audit(n) for n in (4, 8, 16, 32, 64)]
    assert [r['max_l1'] for r in results] == [2, 4, 8, 16, 32]
    out = dict(scope='exact signed interval-poset reconstruction; no asymptotic claim',
               results=results)
    with open('scratch-root-oct27-canonical-mobius-variation-audit.json', 'w',
              encoding='utf-8') as f:
        json.dump(out, f, indent=2)
    print(json.dumps([{k: r[k] for k in ('n', 'max_l1', 'max_atom',
                                         'max_nonzero', 'reconstruction_checks')}
                      for r in results]))


if __name__ == '__main__':
    main()
