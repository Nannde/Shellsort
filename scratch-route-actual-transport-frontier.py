"""Coherent integer-frontier transport on one genuine ordinary history.

No registration, frozen import, or all-q fee claim.  The V law is a finite
uniform measure on nq atoms, rather than the Markov interpolation law.
"""
from itertools import permutations
from math import log


def affine(x, i):
    k, r = divmod(i, len(x))
    return x[r] + k * len(x)


def sorted_pass(x, g):
    y = list(x)
    dest = [None] * len(x)
    m = [0] * len(x)
    for r in range(min(g, len(x))):
        sites = list(range(r, len(x), g))
        ordered = sorted(sites, key=x.__getitem__)
        for i, j in zip(sites, ordered):
            y[i] = x[j]
            dest[j] = i
        for j in sites:
            m[j] = sum(x[i] > x[j] for i in sites if i < j)
    return tuple(y), tuple(dest), tuple(m)


def frontier(x, q, rank):
    n = len(x)
    ans = tuple(i for i in range(n + q)
                if affine(x, i-q) < rank <= affine(x, i))
    assert len(ans) == q
    return ans


def pass_couplings(x, q, g, force_charged=True):
    """Return one bijection per rank, preserving all actual endpoint keys.

    If both 2g- and 3g-order are held, also force every positively charged frontier
    to follow its real leftward key move. Remaining atoms are paired in
    increasing physical order inside each genuine g-chain.
    """
    n = len(x)
    assert all(x[i] < x[i+q] for i in range(n-q))
    y, dest, m = sorted_pass(x, g)
    matching = all(x[i] < x[i+k*g] for k in (2, 3) for i in range(n-k*g))
    if force_charged:
        assert matching and max(m, default=0) <= 1
    maps = []
    for rank in range(n):
        before, after = frontier(x, q, rank), frontier(y, q, rank)
        endpoint = x.index(rank)
        forced = {}
        for i in before:
            if i == endpoint or (force_charged and m[i % n]):
                copy, site = divmod(i, n)
                j = dest[site] + copy*n
                assert j in after
                assert (j-i) % g == 0
                if m[site]:
                    assert j == i-g
                forced[i] = j
        assert len(set(forced.values())) == len(forced)
        for residue in set(i % g for i in before + after):
            source = [i for i in before if i % g == residue and i not in forced]
            target = [j for j in after if j % g == residue and j not in forced.values()]
            assert len(source) == len(target)
            forced.update(zip(source, target))
        assert set(forced) == set(before)
        assert set(forced.values()) == set(after)
        assert forced[endpoint] == y.index(rank)
        maps.append(forced)
    return y, m, tuple(maps)


def wholeword(x, q, word, theta=2):
    n = len(x)
    tracks = {(rank, i): [i, 0] for rank in range(n)
              for i in frontier(x, q, rank)}
    endpoint = {(rank, x.index(rank)) for rank in range(n)}
    initial = tuple(x)
    W = 0
    for g in word:
        matching = all(x[i] < x[i+k*g] for k in (2, 3) for i in range(n-k*g))
        y, m, maps = pass_couplings(x, q, g, matching)
        W += sum(m)
        for atom, record in tracks.items():
            rank, _ = atom
            i, action = record
            record[:] = [maps[rank][i], action + m[i % n]]
        assert all(tracks[a][0] == y.index(a[0]) for a in endpoint)
        # Uniform V one-time marginals: count frontier atoms at each site.
        counts = [0]*n
        for i, action in tracks.values():
            counts[i % n] += 1
        assert counts == [affine(y, i)-affine(y, i-q) for i in range(n)]
        x = y
    endpoint_action = sum(tracks[a][1] for a in endpoint)
    assert endpoint_action == W
    moment = sum(theta**a for i, a in tracks.values()) / (n*q)
    assert W/n <= (log(q) + log(moment))/log(theta) + 1e-8
    return dict(input=initial, output=x, moves=W, atoms=n*q,
                endpoint_atoms=n, moment=moment,
                max_action=max(a for i, a in tracks.values()),
                scope='exact coherent coupling, not a uniform moment bound')


if __name__ == '__main__':
    checked = 0
    charged_passes = 0
    for n in range(3, 8):
        for q in range(2, min(n, 5)):
            for x in permutations(range(n)):
                if any(x[i] >= x[i+q] for i in range(n-q)):
                    continue
                wholeword(x, q, tuple(range(n-1, 0, -1)))
                checked += 1
                for g in range(1, n):
                    if all(x[i] < x[i+k*g] for k in (2, 3) for i in range(n-k*g)):
                        pass_couplings(x, q, g, True)
                        charged_passes += 1
        print(dict(n=n, histories=checked, charged_passes=charged_passes), flush=True)
    print(dict(status='PASS', histories=checked, charged_passes=charged_passes,
               scope='finite verification of exact identities only'), flush=True)
