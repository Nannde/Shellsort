"""Fresh literal ordinary validation of the analytic oct19 tail-band result."""
from random import Random


def gray(n):
    if n == 1:
        return [0]
    child = gray(n // 2)
    return [2 * x for x in child] + [2 * x + 1 for x in child[::-1]]


def holds(x, g):
    return all(x[i] < x[i + g] for i in range(len(x) - g))


def tail_source(n, c, rng):
    # A genuine linear extension of the ordinary physical tail-c poset.
    remaining = set(range(n))
    out = [None] * n
    for rank in range(n):
        first = min(remaining)
        ready = sorted(i for i in remaining if i < first + c)
        chosen = rng.choice(ready)
        remaining.remove(chosen)
        out[chosen] = rank
    assert all(holds(out, g) for g in range(c, n))
    return out


def energy(x):
    return sum((value - i) ** 2 for i, value in enumerate(x))


def complete(x, g, h):
    w = thick = weighted = 0
    before = energy(x)
    for i in range(g, len(x)):
        j = i
        while j >= g and x[j - g] > x[j]:
            delta = x[j - g] - x[j]
            weighted += 2 * g * delta
            thick += delta >= h
            x[j - g], x[j] = x[j], x[j - g]
            w += 1
            j -= g
    assert energy(x) == before - weighted
    assert holds(x, g)
    return w, thick


if __name__ == '__main__':
    rng = Random(19101937)
    histories = passes = shifts = exceptional_shifts = 0
    compiled_passes = compiled_shifts = 0
    for n in (9, 17, 32, 63, 96, 128):
        for c in (4, 8, 16, 32, 64):
            for hlog in range(c.bit_length() - 1):
                h = 1 << hlog
                b = c // h
                word = [g for g in gray(c) if h <= g < c]
                for _ in range(5):
                    x = tail_source(n, c, rng)
                    y = x[:]
                    q0 = energy(x)
                    bad_bill = thick_bill = 0
                    compiled_bad = compiled_thick = compiled_total = thin_plain = 0
                    for g in word:
                        assert x == y
                        assert holds(x, 2 * g)
                        v = (g & -g).bit_length() - 1
                        exceptional = g == 3 * (1 << v) and 3 * g < c
                        if not exceptional:
                            assert holds(x, 3 * g)
                        w, thick = complete(x, g, h)
                        if exceptional:
                            assert w <= n * ((c - 1) // g)
                            bad_bill += w
                            chain = []
                            anchor = g
                            while anchor < c:
                                chain.append(anchor)
                                anchor *= 3
                            for anchor in chain[::-1]:
                                assert holds(y, 2 * anchor) and holds(y, 3 * anchor)
                                new_w, new_thick = complete(y, anchor, h)
                                assert new_w <= n // 2
                                compiled_bad += new_w
                                compiled_total += new_w
                                compiled_thick += new_thick
                                compiled_passes += 1
                        else:
                            assert w <= n // 2
                            thin_plain += w - thick
                            new_w, new_thick = complete(y, g, h)
                            assert (new_w, new_thick) == (w, thick)
                            compiled_total += new_w
                            compiled_thick += new_thick
                            compiled_passes += 1
                        assert x == y  # Exact original checkpoint, not only same orders.
                        assert all(holds(x, t) for t in range(c, n))
                        passes += 1
                        shifts += w
                        thick_bill += thick
                    assert all(holds(x, g) for g in range(h, n))
                    assert 3 * bad_bill <= 4 * n * b
                    assert 2 * h * h * thick_bill <= q0
                    assert 2 * h * h * compiled_thick <= q0
                    ceil_log3 = 0
                    power3 = 1
                    while power3 < b:
                        power3 *= 3
                        ceil_log3 += 1
                    pass_cap = (b.bit_length() - 1) * ceil_log3
                    assert 2 * compiled_bad <= n * pass_cap
                    assert 2 * compiled_total <= 2 * thin_plain + n * (b * b + pass_cap)
                    exceptional_shifts += bad_bill
                    compiled_shifts += compiled_total
                    histories += 1
    print(dict(histories=histories, literal_passes=passes,
               successful_shifts=shifts,
               paid_exceptional_shifts=exceptional_shifts,
               compiled_literal_passes=compiled_passes,
               compiled_successful_shifts=compiled_shifts,
               all_original_tail_parent_and_energy_checks=True))
