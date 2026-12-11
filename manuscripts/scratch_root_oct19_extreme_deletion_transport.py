"""Pure actual-run coupling. No writes, registered imports, or asymptotic claims."""


def coupled(word, values, removed):
    """Replace the largest key at removed by a new minimum, keeping all gates."""
    assert values[removed] == max(values)
    x = list(values)
    y = list(values)
    y[removed] = min(values) - 1
    wx = wy = positive = negative = 0
    nonempty = 1
    for i, j in word:
        xi, xj, yi, yj = x[i], x[j], y[i], y[j]
        sx, sy = xi > xj, yi > yj
        if sx != sy:
            assert (xi > yi) != (xj > yj)
            if xi > yi:
                assert yi < xj == yj < xi and sx and not sy
                positive += 1
            else:
                assert yj < xi == yi < xj and sy and not sx
                negative += 1
        if sx:
            x[i], x[j] = xj, xi
            wx += 1
        if sy:
            y[i], y[j] = yj, yi
            wy += 1
        assert all(a >= b for a, b in zip(x, y))
        intervals = sorted((b, a) for a, b in zip(x, y) if a > b)
        assert len(intervals) == nonempty + int(sx != sy)
        nonempty = len(intervals)
        assert all(u[1] == v[0] for u, v in zip(intervals, intervals[1:]))
        assert intervals[0][0] == min(values) - 1
        assert intervals[-1][1] == max(values)
    assert wx - wy == positive - negative
    assert positive + negative <= len(values) - 1
    return wx, wy, positive, negative


def peel(word, values, source_sites):
    """Exact ED3; all original physical coordinates stay available for geometry."""
    current_word = list(word)
    live = set(range(len(values)))
    total = 0
    original = None
    splits = []
    for z in sorted(live, key=values.__getitem__, reverse=True):
        if z in source_sites:
            # Relabel only the live coordinates for this literal coupling.
            sites = sorted(live)
            index = {site: k for k, site in enumerate(sites)}
            w = [(index[i], index[j]) for i, j in current_word]
            v = [values[i] for i in sites]
            a, b, p, q = coupled(w, v, index[z])
            if original is None:
                original = a
            total += p - q
            splits.append((z, p, q, a, b))
        live.remove(z)
        current_word = [(i, j) for i, j in current_word if z not in (i, j)]
    x = list(values)
    actual = 0
    for i, j in word:
        if x[i] > x[j]:
            x[i], x[j] = x[j], x[i]
            actual += 1
    assert total == actual
    return actual, splits
