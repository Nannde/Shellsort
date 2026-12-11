"""Legacy block-additivity calibration ONLY.

The function dyadic_axis_source is not a general 3-sorted record-sum
witness; this script does not verify BA2. Use the corrected source/fee
audit verify_root_oct28_dual_axis_inverse_stitch.py.
"""
from random import Random


def insertion(x, g):
    w = c = s = 0
    for i in range(g, len(x)):
        key = x[i]
        j = i
        while j >= g:
            c += 1
            if x[j - g] < key:
                break
            x[j] = x[j - g]
            j -= g
            w += 1
        x[j] = key
    return w, c, max(0, len(x) - g)


def rank_source(raw):
    order = sorted(range(len(raw)), key=raw.__getitem__)
    rank = [0] * len(raw)
    for r, i in enumerate(order):
        rank[i] = r
    assert len(set(raw)) == len(raw)
    return rank


def ternary_axis_source(n):
    m = n // 2
    q = 1
    while 3 * q <= max(1, m):
        q *= 3
    j = (q - 1) // 2
    colors = [1] * j + [v for _ in range(m - j) for v in (0, 1)] + [0] * j
    if n % 2:
        colors.append(0)
    next_site = [0, 1]
    raw = [None] * n
    for r, color in enumerate(colors):
        raw[next_site[color]] = r
        next_site[color] += 2
    return list(raw), j


def dyadic_axis_source(n):
    g = 1 << ((max(2, n // 4)).bit_length() - 1)
    p = 1
    while p <= g:
        p *= 3
    d = 2 * g
    raw = [i - (p - 1) * ((pow(p, -1, d) * i) % d)
           for i in range(n)]
    return rank_source(raw), g


def pratt_word(n, rng, density=0.6):
    gaps = {1}
    a = 1
    while a < n:
        b = 1
        while a * b < n:
            if rng.random() < density or a * b == 1:
                gaps.add(a * b)
            b *= 3
        a *= 2
    out = list(gaps)
    rng.shuffle(out)
    out += [rng.choice(out) for _ in range(3)]
    return out


def run_word(x, word):
    total = [0, 0, 0]
    for g in word:
        vals = insertion(x, g)
        total = [a + b for a, b in zip(total, vals)]
    return tuple(total)


def check(n, rng):
    n3 = n // 2
    n2 = n - n3
    x3, j3 = ternary_axis_source(n3)
    x2, g2 = dyadic_axis_source(n2)
    stitched = x3 + [n3 + z for z in x2]
    word = pratt_word(n, rng)

    stitched_run = stitched[:]
    left_run = x3[:]
    right_run = x2[:]
    joint = run_word(stitched_run, word)
    left = run_word(left_run, word)
    right = run_word(right_run, word)
    assert stitched_run == list(range(n))
    assert left_run == list(range(n3))
    assert right_run == list(range(n2))
    assert joint[0] == left[0] + right[0]
    # Cross-block chains add only already-ordered comparisons/scans; they
    # cannot add successful moves.
    assert joint[1] >= left[1] + right[1]
    assert joint[2] >= left[2] + right[2]
    return dict(n=n, n3=n3, n2=n2, ternary_peak=j3,
                dyadic_gap=g2, passes=len(word), moves=joint[0],
                comparisons=joint[1], scans=joint[2],
                left_moves=left[0], right_moves=right[0])


def main():
    rng = Random(281030)
    rows = [check(n, rng) for n in [127, 256, 513, 1024, 2049, 4097]]
    print({"status": "PASS", "histories": len(rows), "rows": rows})


if __name__ == "__main__":
    main()
