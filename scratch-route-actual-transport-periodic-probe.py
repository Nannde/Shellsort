"""Actual affine matching prefix, q-periodic inputs; exploratory only."""
from random import Random
from math import ceil, log


def median(items):
    if not items:
        return ()
    k = len(items)//2
    return (items[k],)+median(items[:k])+median(items[k+1:])


def from_chips(z):
    q = len(z)
    assert min(z) >= 0 and sum(z) == q
    a = [0]
    for r in range(1, q):
        a.append(a[-1]+1-z[r])
    assert z[0] == 1+a[-1]-a[0]
    tau = sum(a)
    w = [i-q*a[i]+tau for i in range(q)]
    assert all(at(w, i) < at(w, i+q+1) for i in range(q))
    return w


def at(w, i):
    k, r = divmod(i, len(w))
    return w[r]+k*len(w)


def pass_word(w, g, positions, actions):
    q = len(w)
    assert all(at(w, i) < at(w, i+k*g) for k in (2, 3) for i in range(q))
    left = [at(w, i-g) > w[i] for i in range(q)]
    right = [w[i] > at(w, i+g) for i in range(q)]
    assert all(not (a and b) for a, b in zip(left, right))
    for key in range(q):
        residue = positions[key] % q
        if left[residue]:
            positions[key] -= g
            actions[key] += 1
        elif right[residue]:
            positions[key] += g
    out = [at(w, i-g) if left[i] else at(w, i+g) if right[i] else w[i]
           for i in range(q)]
    assert sorted(v % q for v in out) == list(range(q))
    assert sum(out) == q*(q-1)//2
    return out, sum(left)


def prefix(q, exponent=1.3, omit_held=True):
    c = q*(q-1)
    stop = ceil(q**exponent)
    bands = []
    while c > stop:
        h = max(stop, (c+1)//2)
        basis = tuple(g for g in range(h, h+q)
                      if not omit_held or (g < c and g//q < g % q))
        bands.append((h, median(basis)))
        c = h
    return bands


def run(q, trials=20, exponent=1.3, omit_held=True, support_sizes=None):
    rng = Random(173117+q)
    bands = prefix(q, exponent, omit_held)
    best_average = None
    best_key = None
    for trial in range(trials):
        z = [0]*q
        if support_sizes is not None:
            support_size = support_sizes[trial % len(support_sizes)]
            support = rng.sample(range(q), support_size)
            for _ in range(q):
                z[rng.choice(support)] += 1
        elif trial < min(q, trials//2):
            z[(trial*q)//max(1, trials//2)] = q
        else:
            support = rng.sample(range(q), rng.randrange(2, min(q, 12)+1))
            for _ in range(q):
                z[rng.choice(support)] += 1
        w = from_chips(z)
        positions = list(range(q))
        original = w[:]
        actions = [0]*q
        total = 0
        per_band = []
        for h, word in bands:
            previous = total
            for g in word:
                w, fee = pass_word(w, g, positions, actions)
                total += fee
            assert all(at(w, i) < at(w, i+g) for i in range(q)
                       for g in range(h, h+q))
            assert all(at(w, positions[k]) == original[k] for k in range(q))
            per_band.append((total-previous)/q)
        assert total == sum(actions)
        record = dict(trial=trial, average=total/q, max_key=max(actions),
                      band_densities=per_band, chips=z)
        if support_sizes is not None:
            print(dict(q=q, trial=trial, requested_support=support_size,
                       support=sum(v>0 for v in z), average=record['average'],
                       max_key=record['max_key'], bands=per_band,
                       scope='one actual affine sample; no asymptotic conclusion'), flush=True)
        if best_average is None or record['average'] > best_average['average']:
            best_average = record
        if best_key is None or record['max_key'] > best_key['max_key']:
            best_key = record
    print(dict(q=q, trials=trials, exponent=exponent, omit_held=omit_held, bands=len(bands),
               passes=sum(len(w) for h, w in bands),
               max_found_average=best_average['average'],
               average_over_logq=best_average['average']/log(q),
               max_found_key=best_key['max_key'],
               key_over_logq=best_key['max_key']/log(q),
               witness_bands=best_average['band_densities'],
               scope='actual q-periodic samples only, no all-input asymptotic bound'),
          flush=True)


def rankcycle_window(q):
    """q(q+1)-period affine bijection draining one whole chip pile at a time.

    Its legal q,q+1 rank path has counts a_r=r initially, then performs
    q+1 consecutive rank steps at each residue r=0,...,q-1.  This is
    deliberately outside the restricted period-q calibration family.
    """
    n = q*(q+1)
    w = [None]*n
    shift = q*(q-1)//2
    for r in range(q):
        for k in range(q+1):
            rank = (q+1)*r+k
            site = r+q*(r+k)
            copy, residue = divmod(site, n)
            assert w[residue] is None
            w[residue] = rank-copy*n+shift
    assert sum(w) == n*(n-1)//2
    assert sorted(x % n for x in w) == list(range(n))
    assert all(at(w, i) < at(w, i+g) for i in range(n) for g in (q, q+1))
    return w


def run_cycle(q, exponent=1.3, omit_held=True):
    w = rankcycle_window(q)
    n = len(w)
    original = w[:]
    positions, actions = list(range(n)), [0]*n
    bands = prefix(q, exponent, omit_held)
    total = 0
    densities, max_increment = [], []
    for h, word in bands:
        old_total, old_actions = total, actions[:]
        for g in word:
            w, fee = pass_word(w, g, positions, actions)
            total += fee
        assert all(at(w, positions[k]) == original[k] for k in range(n))
        densities.append((total-old_total)/n)
        max_increment.append(max(a-b for a, b in zip(actions, old_actions)))
    assert total == sum(actions)
    moment2 = sum(2**a for a in actions)/n
    print(dict(q=q, period=n, bands=len(bands), omit_held=omit_held,
               average=total/n, average_over_logq=total/n/log(q),
               max_key=max(actions), key_over_logq=max(actions)/log(q),
               log2_key_moment=log(moment2, 2),
               densities=densities, max_band_increment=max_increment,
               scope='one actual larger-period affine rankcycle only; no uniform bound'),
          flush=True)


def smooth_word(q, order='numeric'):
    cap = q*(q-1)
    values = set()
    a = 1
    while a < cap:
        b = a
        while b < cap:
            if b >= q:
                values.add(b)
            b *= 3
        a *= 2
    generators = []
    b = 1
    while True:
        a = 1
        while a*b < q:
            a *= 2
        generators.append((a, a*b))
        if a == 1:
            break
        b *= 3
    conductor = sum((old_a//a-1)*g
                    for (old_a, old_g), (a, g) in zip(generators, generators[1:]))-q+1
    if order == 'theta2':
        def weighted_degree(g):
            a = b = 0
            while g % 2 == 0:
                a += 1
                g //= 2
            while g % 3 == 0:
                b += 1
                g //= 3
            assert g == 1
            return a+2*b
        word = tuple(sorted(values, key=lambda g: (weighted_degree(g), g), reverse=True))
    elif order == 'numeric':
        word = tuple(sorted(values, reverse=True))
    else:
        visited, result = set(), []
        parents = (2, 3) if order == 'two-first' else (3, 2)
        def visit(g):
            if g >= cap or g in visited:
                return
            visited.add(g)
            for p in parents:
                visit(p*g)
            if g >= q:
                result.append(g)
        visit(1)
        word = tuple(result)
        assert set(word) == values
        where = {g: i for i, g in enumerate(word)}
        assert all(p*g >= cap or where[p*g] < i
                   for g, i in where.items() for p in (2, 3))
    return word, conductor


def run_cycle_numpy(q, exponent=1.35, clean=True, mode=None, transport=False):
    """Vectorized exact integer arithmetic for the larger-period rank cycle."""
    import numpy as np
    w = np.array(rankcycle_window(q), dtype=np.int64)
    n = len(w)
    ids = np.arange(n, dtype=np.int64)
    positions = ids.copy()
    original = w.copy()
    actions = np.zeros(n, dtype=np.int64)
    if mode in ('smooth', 'smooth-two-first', 'smooth-three-first', 'smooth-theta2'):
        order = 'numeric' if mode == 'smooth' else mode.removeprefix('smooth-')
        word, conductor = smooth_word(q, order)
        bands = [(conductor, word)]
    elif clean or mode in ('median-full', 'median-basis', 'bitreverse'):
        assert q & (q-1) == 0
        c, bands = q*q, []
        while c > q**exponent:
            h = c//2
            if mode == 'median-basis':
                word = median(tuple(g for g in range(h, h+q)
                                    if g < c and g//q < g % q))
            elif mode == 'bitreverse':
                bits = q.bit_length()-1
                residues = tuple(int(format(i, '0%db' % bits)[::-1], 2) for i in range(q))
                word = tuple(h+s for s in residues)
            else:
                word = tuple(h+s for s in median(tuple(range(q))))
            bands.append((h, word))
            c = h
        conductor = c
    else:
        bands = prefix(q, exponent, True)
        conductor = bands[-1][0] if bands else q*(q-1)
    total, densities, maxima = 0, [], []
    rigid_total = noise_total = noise_square = entropy_total = 0.0
    for h, word in bands:
        old_total, old_actions = total, actions.copy()
        for g in word:
            left = w[(ids-g) % n]+((ids-g)//n)*n
            right = w[(ids+g) % n]+((ids+g)//n)*n
            L, R = left > w, w > right
            assert not np.any(L & R)
            res = positions % n
            kl, kr = L[res], R[res]
            actions += kl
            positions += g*(kr.astype(np.int64)-kl.astype(np.int64))
            out = np.where(L, left, np.where(R, right, w))
            if transport:
                d = w[(ids+q) % n]+((ids+q)//n)*n-w
                e = out[(ids+q) % n]+((ids+q)//n)*n-out
                delta0 = w-right
                delta1 = delta0[(ids+q) % n]
                p = np.where((delta0 > 0) & (delta1 > 0), 1.0, 0.0)
                off = (delta0 > 0) & (delta1 < 0)
                on = (delta0 < 0) & (delta1 > 0)
                p[off] = delta0[off]/(delta0[off]-delta1[off])
                p[on] = delta1[on]/(delta1[on]-delta0[on])
                prev = p[(ids-g) % n]
                diag = 1-p-prev
                assert float(np.min(diag)) >= -1e-10
                mixed = diag*d+p*d[(ids+g) % n]+prev*d[(ids-g) % n]
                assert float(np.max(np.abs(mixed-e))) < 1e-7
                unit = d*(diag/e+p/e[(ids+g) % n]+prev/e[(ids-g) % n])
                rigid = float(np.sum(unit[L]))
                loss = float(np.sum(np.log(e/d)))
                actual = int(np.sum(L))
                noise = max(0.0, actual-rigid)
                assert noise*noise <= 2*n*max(0.0, loss)+1e-5
                rigid_total += rigid
                noise_total += noise
                noise_square += (noise/n)**2
                entropy_total += loss/n
            w = out
            total += int(np.sum(L))
        actual = w[positions % n]+(positions//n)*n
        assert np.array_equal(actual, original)
        if mode not in ('smooth', 'smooth-two-first', 'smooth-three-first', 'smooth-theta2'):
            for g in range(h, h+q):
                assert np.all(w < w[(ids+g) % n]+((ids+g)//n)*n)
        densities.append((total-old_total)/n)
        maxima.append(int(np.max(actions-old_actions)))
    assert int(np.sum(actions)) == total
    top = int(np.max(actions))
    logmoment = top+log(float(np.mean(np.exp2(actions-top))), 2)
    print(dict(q=q, period=n, bands=len(bands), exponent=exponent, clean=clean,
               mode=mode, passes=sum(len(word) for h, word in bands),
               conductor_bound=conductor,
               average=total/n, average_over_logq=total/n/log(q),
               max_key=top, key_over_logq=top/log(q),
               log2_key_moment=logmoment, densities=densities,
               max_band_increment=maxima,
               reverse_doob_rigid_per_key=rigid_total/n if transport else None,
               positive_noise_per_key=noise_total/n if transport else None,
               squared_noise_per_key=noise_square if transport else None,
               normalized_entropy_spend=entropy_total if transport else None,
               scope='exact integer actual affine history, one rankcycle input only'),
          flush=True)


if __name__ == '__main__':
    import sys
    qs = tuple(map(int, sys.argv[1:])) or (8, 16, 32, 64, 128)
    for q in qs:
        run(q)
