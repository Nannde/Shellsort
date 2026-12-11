"""Fresh independent arithmetic and literal validation of LP1--LP3."""
from random import Random


def colors(m):
    if m == 1:
        return [0]
    half = colors(m // 2)
    return [2 * a for a in half] + [2 * a + 1 for a in half[::-1]]


def sparse(g):
    odd = g // (g & -g)
    residual = odd - 3
    return odd in (1, 3) or residual > 0 and residual & (residual - 1) == 0


def parent(g, h):
    scale = g & -g
    n = g // scale
    if scale >= h:
        return 3 * scale, (n - 3) * scale
    small = h // scale
    assert small >= 2 and n >= 2 * small and not sparse(g)
    r = small.bit_length() - 1
    highs = [j for j in range(r, n.bit_length()) if n >> j & 1]
    if len(highs) >= 2:
        j = next(j for j in highs if (n % (1 << j)).bit_count() % 2 == 0)
        a = n - (1 << j)
    else:
        k = highs[0]
        t = n - (1 << k)
        a = (1 << (k - 1)) + (t if t.bit_count() % 2 else 3)
    return scale * a, g - scale * a


def pass_sort(x, gap):
    work = 0
    for i in range(gap, len(x)):
        at = i
        while at >= gap and x[at-gap] > x[at]:
            x[at-gap], x[at] = x[at], x[at-gap]
            at -= gap
            work += 1
    return work


def source(n, c, rng):
    todo = set(range(n))
    x = [0] * n
    for rank in range(n):
        first = min(todo)
        i = rng.choice([i for i in todo if i < first + c])
        todo.remove(i)
        x[i] = rank
    return x


if __name__ == '__main__':
    certificates = 0
    for c in [1 << j for j in range(2, 13)]:
        order = colors(c)
        times = {g: i for i, g in enumerate(order)}
        for h in [1 << j for j in range(c.bit_length() - 1)]:
            for g in order:
                if not 2*h <= g < c or sparse(g):
                    continue
                a, b = parent(g, h)
                assert h <= a < g and h <= b < g
                assert times[a] < times[g]
                assert b % (2 * (g & -g)) == 0
                assert times[b] < times[g]
                certificates += 1
    rng = Random(19101961)
    histories = removed = shifts = 0
    for n in (17, 32, 63, 96):
        for c in (8, 16, 32, 64):
            for h in [1 << j for j in range(c.bit_length() - 1)]:
                for _ in range(3):
                    x = source(n, c, rng)
                    y = x[:]
                    for g in colors(c):
                        if not h <= g < c:
                            continue
                        scale = g & -g
                        anchors = [g]
                        if g == 3 * scale and 3*g < c:
                            while anchors[-1] * 3 < c:
                                anchors.append(anchors[-1] * 3)
                        before = x[:]
                        wx = sum(pass_sort(x, a) for a in anchors[::-1])
                        if g >= 2*h and not sparse(g):
                            assert x == before and wx == 0
                            removed += 1
                        else:
                            wy = sum(pass_sort(y, a) for a in anchors[::-1])
                            assert wx == wy
                        assert x == y
                        shifts += wx
                    assert all(x[i] < x[i+d] for d in range(h, n) for i in range(n-d))
                    histories += 1
    for g in (13, 17):
        assert not sparse(g)
        for b in (32, 64, 128, 256):
            assert not any(h <= g < 2*h for h in (b, b*b, b*b*b))
    print(dict(earlier_positive_parent_certificates=certificates,
               ordinary_compiled_histories=histories,
               deleted_literal_zero_passes=removed,
               retained_successful_shifts=shifts,
               exact_all_remaining_checkpoint_arrays=True))
