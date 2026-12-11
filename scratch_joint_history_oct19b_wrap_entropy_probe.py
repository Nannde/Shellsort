"""Fresh exact finite probe for WE1/WE13; no old verifier imported."""
from collections import Counter
from itertools import product


def descendant(root, top, steps):
    g = top + root
    rows = []
    q = top
    for _ in range(steps):
        q //= 2
        residue = pow(3, -1, q) * (g % q) % q if q > 1 else 0
        child = q + residue
        digit, rem = divmod(3 * child - g, q)
        assert rem == 0 and 0 <= digit <= 3
        rows.append(digit)
        g = child
    return g, tuple(rows)


def check_reverse_laws():
    histories = 0
    for exponent in range(2, 12):
        top = 1 << exponent
        for steps in range(1, exponent):
            # Condition on every finer gap/digit; the coarser remaining
            # preimage choice has two consecutive, equally likely digits.
            fibers = {}
            for root in range(top):
                fine, rows = descendant(root, top, steps)
                for s in range(steps):
                    key = (s, fine, rows[s + 1:])
                    fibers.setdefault(key, Counter())[rows[s]] += 1
                histories += 1
            for counts in fibers.values():
                assert len(counts) == 2
                a, b = sorted(counts)
                assert b == a + 1 and counts[a] == counts[b]
    return histories


def check_fixed_sign_invariance():
    charts = 0
    for d in range(1, 8):
        vectors = list(product((0, 1), repeat=d))
        # Actual coherent wrap rows, including strongly dependent rows.
        top = 128
        roots = [(19 * i + 7) % top for i in range(d)]
        columns = [descendant(root, top, 4)[1] for root in roots]
        matrix = list(zip(*columns))
        unsigned = Counter(tuple(sum(row[i] * e[i] for i in range(d))
                                 for row in matrix) for e in vectors)
        for sigma in product((-1, 1), repeat=d):
            shift = tuple(sum(row[i] for i in range(d) if sigma[i] == -1)
                          for row in matrix)
            signed = Counter(tuple(sum(row[i] * sigma[i] * e[i]
                                       for i in range(d)) + shift[s]
                                   for s, row in enumerate(matrix))
                             for e in vectors)
            assert signed == unsigned
            charts += 1
    return charts


if __name__ == '__main__':
    print({'reverse_conditioned_histories': check_reverse_laws(),
           'adaptive_fixed_sign_charts': check_fixed_sign_invariance(),
           'terminal': 0})
